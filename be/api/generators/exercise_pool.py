"""
Exercise pool: store AI-generated exercises and reuse them.

Every Gemini answer is stored as GeneratedExercise rows under a
GenerationRequest, keyed by the normalized request parameters. The next
request with the same key is served from storage instead of calling Gemini
again, as soon as the pool is big enough to give variety.

Reuse policy (see take_or_generate):
- Serve `count` random exercises from the pool, without calling AI, when the
  pool has at least AI_POOL_TARGET_FACTOR x count active exercises and at
  least `count` of them are not in `exclude_texts` (for example exercises the
  student already got for this request).
- Otherwise call AI, store the new exercises and return them. So the first
  few identical requests still grow the pool, and later ones are free.
- `fresh=True` always calls AI (still stored).
- `allow_generate=False` (daily AI quota used up) serves from the pool
  whenever it has `count` unseen exercises, ignoring the target factor, and
  returns None otherwise.
"""

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass, field

from django.conf import settings
from django.db import IntegrityError, transaction
from django.db.models import F

from ..models import GeneratedExercise, GenerationRequest

DEFAULT_POOL_TARGET_FACTOR = 3
MAX_FIELD_LEN = 255


def pool_target_factor() -> int:
    return int(getattr(settings, 'AI_POOL_TARGET_FACTOR', DEFAULT_POOL_TARGET_FACTOR))


def normalize_description(text: str) -> str:
    """Lowercase, strip diacritics, collapse whitespace and trim edge punctuation,
    so trivially different wordings of the same request share one pool."""
    text = unicodedata.normalize('NFKD', text or '')
    text = ''.join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r'\s+', ' ', text.lower()).strip()
    return text.strip(' .,!?;:"\'')


def request_key(mode, task_type, grade, language, normalized_description, reference_task_id=None) -> str:
    payload = json.dumps(
        [mode, task_type or '', grade, language, normalized_description, reference_task_id],
        ensure_ascii=False,
    )
    return hashlib.sha256(payload.encode('utf-8')).hexdigest()


def resolve_request(*, mode, description, language='sk', task_type='', grade=None, reference_task=None) -> GenerationRequest:
    """Get or create the GenerationRequest for these parameters."""
    normalized = normalize_description(description)
    key = request_key(mode, task_type, grade, language, normalized,
                      reference_task.id if reference_task else None)
    defaults = {
        'mode': mode,
        'task_type': task_type or '',
        'grade': grade,
        'language': language,
        'description': description,
        'normalized_description': normalized,
        'reference_task': reference_task,
    }
    try:
        req, _ = GenerationRequest.objects.get_or_create(key=key, defaults=defaults)
    except IntegrityError:  # created concurrently by another request
        req = GenerationRequest.objects.get(key=key)
    return req


@dataclass
class PoolResult:
    task_name: str
    form: str
    examples: list = field(default_factory=list)
    from_pool: bool = False
    request: GenerationRequest = None

    def as_dict(self):
        return {'task_name': self.task_name, 'form': self.form, 'examples': self.examples}


def _clean_examples(examples):
    cleaned = []
    for ex in examples or []:
        if not isinstance(ex, dict):
            continue
        text = str(ex.get('example', '')).strip()[:MAX_FIELD_LEN]
        answer = str(ex.get('answer', '')).strip()[:MAX_FIELD_LEN]
        input_type = str(ex.get('input_type', 'INLINE')).strip().upper()[:20] or 'INLINE'
        if text and answer:
            cleaned.append({'example': text, 'input_type': input_type, 'answer': answer})
    return cleaned


def _store(req, data):
    """Store a Gemini answer in the pool. Returns the example dicts with pool ids."""
    stored = []
    with transaction.atomic():
        for ex in _clean_examples(data.get('examples')):
            row, _ = GeneratedExercise.objects.get_or_create(
                request=req, example=ex['example'], answer=ex['answer'],
                defaults={'input_type': ex['input_type'], 'language': req.language, 'grade': req.grade},
            )
            stored.append(row)
        updates = {'ai_call_count': F('ai_call_count') + 1}
        if not req.task_name and data.get('task_name'):
            updates['task_name'] = str(data['task_name'])[:MAX_FIELD_LEN]
            req.task_name = updates['task_name']
        if data.get('form') and req.form != data['form']:
            updates['form'] = data['form']
            req.form = data['form']
        GenerationRequest.objects.filter(pk=req.pk).update(**updates)
        GeneratedExercise.objects.filter(pk__in=[r.pk for r in stored]).update(times_served=F('times_served') + 1)
    return [r.as_dict() for r in stored]


def take_or_generate(req, count, generate, *, exclude_texts=(), fresh=False, allow_generate=True):
    """
    Return a PoolResult with `count` exercises for `req`, from the pool when the
    policy allows, otherwise from `generate(count)` (a Gemini call returning
    {'task_name', 'form', 'examples'}). Returns None only when
    allow_generate=False and the pool cannot serve the request.
    Exceptions from `generate` propagate unchanged.
    """
    exclude_texts = set(exclude_texts or ())
    active = req.exercises.filter(is_active=True)

    if not fresh:
        available = active.exclude(example__in=exclude_texts) if exclude_texts else active
        n_available = available.count()
        big_enough = active.count() >= count * pool_target_factor()
        if n_available >= count and (big_enough or not allow_generate):
            picked = list(available.order_by('?')[:count])
            with transaction.atomic():
                GeneratedExercise.objects.filter(pk__in=[p.pk for p in picked]).update(times_served=F('times_served') + 1)
                GenerationRequest.objects.filter(pk=req.pk).update(pool_hit_count=F('pool_hit_count') + 1)
            return PoolResult(
                task_name=req.task_name, form=req.form or 'classic',
                examples=[p.as_dict() for p in picked], from_pool=True, request=req,
            )

    if not allow_generate:
        return None

    data = generate(count)
    examples = _store(req, data)
    return PoolResult(
        task_name=data.get('task_name') or req.task_name,
        form=data.get('form') or req.form or 'classic',
        examples=examples, from_pool=False, request=req,
    )
