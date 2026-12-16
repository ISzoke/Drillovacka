"""
Tests for storing and reusing AI-generated exercises (api/generators/exercise_pool.py)
and the three generation endpoints that use it. Gemini is never called: the
generator functions are patched.

    docker exec be-web-1 python manage.py test api.test_exercise_pool
"""
import itertools
from unittest.mock import patch

from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from .generators import exercise_pool
from .models import (
    Answer, Example, GeneratedExercise, GeneratedTaskBatch, GenerationRequest,
    Student, Task, Teacher, TeacherGenerationEvent,
)

_counter = itertools.count(1)


def fake_ai(count, input_type='INLINE', task_name='AI sada', form='classic'):
    """Distinct exercises on every call, like a real AI answer."""
    examples = []
    for _ in range(count):
        n = next(_counter)
        examples.append({'example': f'{n} + 1', 'input_type': input_type, 'answer': str(n + 1)})
    return {'task_name': task_name, 'form': form, 'examples': examples}


@override_settings(AI_POOL_TARGET_FACTOR=3)
class ExercisePoolTests(TestCase):
    def setUp(self):
        self.req = exercise_pool.resolve_request(mode='teacher', description='Násobilka 7', language='sk', task_type='arithmetic')
        self.calls = 0

    def generate(self, count):
        self.calls += 1
        return fake_ai(count)

    def test_normalized_descriptions_share_a_request(self):
        other = exercise_pool.resolve_request(mode='teacher', description='  nasobilka   7! ', language='sk', task_type='arithmetic')
        self.assertEqual(other.pk, self.req.pk)

    def test_other_language_or_type_is_a_different_request(self):
        en = exercise_pool.resolve_request(mode='teacher', description='Násobilka 7', language='en', task_type='arithmetic')
        word = exercise_pool.resolve_request(mode='teacher', description='Násobilka 7', language='sk', task_type='word')
        self.assertEqual(len({self.req.pk, en.pk, word.pk}), 3)

    def test_generates_until_pool_is_big_enough_then_reuses(self):
        for _ in range(3):
            result = exercise_pool.take_or_generate(self.req, 10, self.generate)
            self.assertFalse(result.from_pool)
        self.assertEqual(self.calls, 3)
        self.assertEqual(self.req.exercises.count(), 30)

        result = exercise_pool.take_or_generate(self.req, 10, self.generate)
        self.assertTrue(result.from_pool)
        self.assertEqual(self.calls, 3)
        self.assertEqual(len(result.examples), 10)
        self.assertEqual(result.task_name, 'AI sada')
        self.assertTrue(all(ex['pool_exercise_id'] for ex in result.examples))

        self.req.refresh_from_db()
        self.assertEqual(self.req.ai_call_count, 3)
        self.assertEqual(self.req.pool_hit_count, 1)

    def test_excluded_exercises_are_not_served(self):
        for _ in range(3):
            exercise_pool.take_or_generate(self.req, 10, self.generate)
        seen = list(self.req.exercises.values_list('example', flat=True)[:25])
        # Only 5 unseen left, fewer than 10 → must call AI.
        result = exercise_pool.take_or_generate(self.req, 10, self.generate, exclude_texts=seen)
        self.assertFalse(result.from_pool)
        self.assertEqual(self.calls, 4)
        # Now 15 unseen → served from pool, none of them seen before.
        result = exercise_pool.take_or_generate(self.req, 10, self.generate, exclude_texts=seen)
        self.assertTrue(result.from_pool)
        self.assertFalse({ex['example'] for ex in result.examples} & set(seen))

    def test_fresh_always_calls_ai(self):
        for _ in range(4):
            exercise_pool.take_or_generate(self.req, 10, self.generate, fresh=True)
        self.assertEqual(self.calls, 4)

    def test_inactive_exercises_are_never_served(self):
        for _ in range(3):
            exercise_pool.take_or_generate(self.req, 10, self.generate)
        self.req.exercises.update(is_active=False)
        result = exercise_pool.take_or_generate(self.req, 10, self.generate)
        self.assertFalse(result.from_pool)

    def test_without_quota_serves_small_pool_or_nothing(self):
        exercise_pool.take_or_generate(self.req, 10, self.generate)
        result = exercise_pool.take_or_generate(self.req, 10, self.generate, allow_generate=False)
        self.assertTrue(result.from_pool)  # 10 stored, below the factor, but no AI allowed
        self.assertIsNone(exercise_pool.take_or_generate(self.req, 20, self.generate, allow_generate=False))
        self.assertEqual(self.calls, 1)

    def test_invalid_and_duplicate_ai_rows_are_dropped(self):
        def generate(count):
            return {'task_name': 'x', 'examples': [
                {'example': '1 + 1', 'input_type': 'inline', 'answer': '2'},
                {'example': '1 + 1', 'input_type': 'INLINE', 'answer': '2'},
                {'example': '', 'input_type': 'INLINE', 'answer': '3'},
                {'example': '2 + 2', 'input_type': 'INLINE', 'answer': ''},
                'garbage',
            ]}
        result = exercise_pool.take_or_generate(self.req, 5, generate)
        self.assertEqual(self.req.exercises.count(), 1)
        self.assertEqual(self.req.exercises.get().input_type, 'INLINE')
        self.assertEqual(len(result.examples), 2)  # same row returned twice is harmless


@override_settings(AI_POOL_TARGET_FACTOR=3)
class StudentGenerationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.student = Student.objects.create(username='ziak', passphrase='x', grade=3)

    def post(self, description='násobilka 7'):
        return self.client.post('/api/generate-examples/', {'student_id': self.student.id, 'description': description}, format='json')

    @patch('api.generators.ai_free_generator.generate_free', side_effect=lambda d, g: fake_ai(10, task_name='Násobilka'))
    def test_reuses_stored_exercises_and_never_repeats_for_the_student(self, gen):
        responses = [self.post() for _ in range(5)]
        self.assertTrue(all(r.status_code == 201 for r in responses), [r.data for r in responses])
        self.assertEqual([r.data['from_pool'] for r in responses], [False, False, False, False, False])
        # The student has seen everything so far, so each call needed new exercises.
        self.assertEqual(gen.call_count, 5)

        other = Student.objects.create(username='iny', passphrase='x', grade=3)
        r = self.client.post('/api/generate-examples/', {'student_id': other.id, 'description': 'Násobilka 7.'}, format='json')
        self.assertEqual(r.status_code, 201)
        self.assertTrue(r.data['from_pool'])
        self.assertEqual(gen.call_count, 5)
        task = Task.objects.get(id=r.data['task_id'])
        self.assertEqual(task.name, 'Násobilka')
        self.assertEqual(task.example_set.count(), 10)
        self.assertTrue(all(ex.generated_from_id for ex in task.example_set.all()))

        texts = list(Example.objects.filter(task__generated_batch__student=self.student).values_list('example', flat=True))
        self.assertEqual(len(texts), len(set(texts)))

    @patch('api.generators.ai_free_generator.generate_free', side_effect=lambda d, g: fake_ai(10))
    def test_pool_batches_do_not_use_the_daily_quota(self, gen):
        other = Student.objects.create(username='iny', passphrase='x', grade=3)
        for _ in range(3):
            self.client.post('/api/generate-examples/', {'student_id': other.id, 'description': 'n7'}, format='json')
        for _ in range(3):
            self.assertTrue(self.post('n7').data['from_pool'])
        self.assertEqual(GeneratedTaskBatch.objects.filter(student=self.student, from_pool=True).count(), 3)
        r = self.client.get('/api/generation-quota/', {'student_id': self.student.id})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data['used'], 0)

    @patch('api.views.DAILY_GENERATION_LIMIT', 1)
    @patch('api.generators.ai_free_generator.generate_free', side_effect=lambda d, g: fake_ai(10))
    def test_quota_used_up_and_nothing_stored_returns_429(self, gen):
        self.assertEqual(self.post('a').status_code, 201)
        r = self.post('b')
        self.assertEqual(r.status_code, 429)
        self.assertTrue(r.data['quota_exceeded'])
        self.assertEqual(gen.call_count, 1)


@override_settings(AI_POOL_TARGET_FACTOR=3)
class TeacherGenerationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.teacher = Teacher.objects.create(email='t@example.com', password='x', first_name='T', last_name='T')

    def preview(self, **extra):
        body = {'teacher_id': self.teacher.id, 'type': 'arithmetic', 'count': 5, 'description': 'sčítanie do 20', 'language': 'cs'}
        body.update(extra)
        return self.client.post('/api/teacher/generate-task/', body, format='json')

    @patch('api.generators.teacher_generator.generate_teacher_task', side_effect=lambda t, c, d, l: fake_ai(c))
    def test_preview_reuses_pool_and_does_not_use_quota(self, gen):
        flags = [self.preview().data['from_pool'] for _ in range(5)]
        self.assertEqual(flags, [False, False, False, True, True])
        self.assertEqual(gen.call_count, 3)
        self.assertEqual(TeacherGenerationEvent.objects.filter(teacher=self.teacher).count(), 3)

        self.assertFalse(self.preview(fresh=True).data['from_pool'])
        self.assertEqual(gen.call_count, 4)

    @patch('api.generators.teacher_generator.generate_teacher_task', side_effect=lambda t, c, d, l: fake_ai(c))
    def test_mix_uses_one_pool_per_segment(self, gen):
        segments = [{'type': 'arithmetic', 'count': 2}, {'type': 'word', 'count': 3}]
        for _ in range(3):
            r = self.preview(type='mix', segments=segments)
            self.assertEqual(len(r.data['examples']), 5)
        r = self.preview(type='mix', segments=segments)
        self.assertTrue(r.data['from_pool'])
        self.assertEqual(gen.call_count, 6)
        self.assertEqual(GenerationRequest.objects.filter(mode='teacher').count(), 2)

    @patch('api.generators.teacher_generator.generate_teacher_task', side_effect=lambda t, c, d, l: fake_ai(c))
    def test_save_links_unedited_examples_to_the_pool(self, gen):
        examples = self.preview().data['examples']
        examples[1]['answer'] = 'edited'
        r = self.client.post('/api/teacher/save-task/', {
            'teacher_id': self.teacher.id, 'task_name': 'Sada', 'examples': examples,
        }, format='json')
        self.assertEqual(r.status_code, 201)
        saved = list(Task.objects.get(id=r.data['task_id']).example_set.order_by('id'))
        self.assertEqual(saved[0].generated_from_id, examples[0]['pool_exercise_id'])
        self.assertIsNone(saved[1].generated_from_id)

    @patch('api.generators.teacher_generator.generate_teacher_task_more',
           side_effect=lambda ref, c, d, ft, l: {'examples': fake_ai(c)['examples']})
    def test_generate_more_skips_examples_already_in_the_sada(self, gen):
        task = Task.objects.create(name='Sada', owner_teacher=self.teacher)
        url = f'/api/teacher/tasks/{task.id}/generate-more/'
        body = {'teacher_id': self.teacher.id, 'description': 'ďalšie', 'count': 2}
        for _ in range(3):
            self.client.post(url, body, format='json')
        # Put 5 of the 6 stored exercises into the sada: only 1 unseen left → AI again.
        for row in GeneratedExercise.objects.all()[:5]:
            ex = Example.objects.create(example=row.example, input_type=row.input_type, task=task)
            Answer.objects.create(example=ex, answer=row.answer)
        r = self.client.post(url, body, format='json')
        self.assertFalse(r.data['from_pool'])
        self.assertEqual(gen.call_count, 4)
