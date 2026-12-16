# Data model proposal: skill tree, exercise tagging, curriculum mapping

Status: proposal only. No migration in this PR. It builds on the existing models in `be/api/models.py`.

## Goals

1. Skills get a **stable, language-neutral identity** (`key`). Names become translations.
2. The tree in `research/skills/skill_tree.yaml` (later moved to `be/api/data/`) is the **source of
   truth**. A management command syncs it into the DB idempotently, replacing the nine
   `setup_grade*_skills.py` scripts.
3. Examples carry **weighted** skill tags. Mastery is tracked on leaves and rolled up.
4. Curriculum frameworks are **data**, not code. Adding England or Common Core later means a new YAML
   file, not a migration.

## Proposed changes

```python
class Skill(models.Model):
    key          = models.SlugField(max_length=120, unique=True, null=True)  # 'add.within_20.bridge_10.sub'; null only during migration
    kind         = models.CharField(max_length=10, choices=[('strand','strand'),('topic','topic'),('skill','skill')], default='skill')
    name         = models.CharField(max_length=255)              # keep: default-language name (sk), used by admin
    name_i18n    = models.JSONField(default=dict, blank=True)    # {"sk": "...", "cs": "...", "en": "..."}
    parent_skill = ...                                            # keep (tree)
    height       = ...                                            # keep
    knowledge_type   = models.CharField(max_length=20, blank=True, default='')  # fact_retrieval|procedural|conceptual|strategic|problem_solving
    fluency_target_ms = models.IntegerField(null=True, blank=True)
    attributes   = models.JSONField(default=dict, blank=True)    # strategy, confusable_with, misconceptions … (free-form, from YAML)
    sort_order   = models.IntegerField(default=0)
    deleted      = ...                                            # keep (soft delete; never hard-delete a key)
    # skill_type, related_skills: deprecated after migration (kept read-only until FE stops using them)

class SkillPrerequisite(models.Model):          # DAG edges, separate from the tree
    skill        = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='prereq_edges')
    prerequisite = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='unlocks_edges')
    class Meta: unique_together = ('skill', 'prerequisite')

class ExampleSkill(models.Model):               # exists today; add role + weight
    example = ...; skill = ...
    role    = models.CharField(max_length=10, choices=[('primary','primary'),('secondary','secondary'),('process','process')], default='primary')
    weight  = models.FloatField(default=1.0)     # primary 1.0, secondary 0.3–0.5, process 0
    source  = models.CharField(max_length=10, default='manual')   # manual | generator | ai | rule
    class Meta: unique_together = ('example', 'skill')

class CurriculumFramework(models.Model):        # 'cz_rvp_zv_2025', 'sk_svp_2023', 'ccss', 'en_nc_2014', 'cz_rvp_zv_2021', 'sk_isvp_2015'
    key = models.SlugField(unique=True); country = models.CharField(max_length=2)
    name_i18n = models.JSONField(default=dict); valid_from = models.DateField(null=True); source_url = models.URLField()

class CurriculumItem(models.Model):             # one outcome / standard / content sub-area
    framework = models.ForeignKey(CurriculumFramework, on_delete=models.CASCADE, related_name='items')
    code      = models.CharField(max_length=64)  # 'MAT-MAT-001-ZV5-001', '3.OA.C.7', 'SK23-C1-CIS-3'
    grade_from = models.IntegerField(null=True); grade_to = models.IntegerField(null=True)
    text_i18n = models.JSONField(default=dict)
    parent    = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE)
    class Meta: unique_together = ('framework', 'code')

class SkillCurriculumItem(models.Model):        # many-to-many with a strength
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    item  = models.ForeignKey(CurriculumItem, on_delete=models.CASCADE)
    strength = models.CharField(max_length=8, choices=[('full','full'),('partial','partial')], default='partial')
```

`GradeLevel` and `Skill.grade_levels` stay. Grade is what pupils and teachers pick in the UI.
Long-term, "grade" could be derived from the chosen country's framework (`CurriculumItem.grade_from/to`),
so that a Czech and a Slovak pupil in grade 3 can see slightly different skill sets.

## i18n

- FE: `t('skills.' + key)`, with skill names moved from `contentNameMaps.js` into the locale files as
  `skills.<key>`, generated from the YAML by a small script. Locale files need flat keys, so
  dots in the key become nested objects or are escaped, whichever the i18n setup prefers.
- BE: `name_i18n[lang]` for API responses and PDFs, falling back to `name`.
- This also fixes the gap noted in project memory: skill names are translated by DB name today.

## Migration path (each step shippable on its own)

1. **Add fields.** Add nullable `Skill.key`, `kind`, `name_i18n`, `attributes`, plus the new tables.
   No behaviour change.
2. **Sync command.** Add `sync_skill_tree --apply`. It reads the YAML, upserts by `key`, and sets parent,
   names, attributes, grades, prerequisites and curriculum links. For existing rows it matches by
   `legacy` name first, so current IDs (and all `SkillMastery` / `StudentExample` history) are
   **preserved**, not recreated. It runs in dry-run mode by default, like the current setup scripts.
3. **Split and merge.** Where one legacy skill maps to several new leaves (e.g. "Malá násobilka II" →
   `mul.tables.x6_x8` + `mul.tables.x7_x9`), keep the legacy row as the *first* leaf, create the
   others, and re-tag examples by rule (parse the expression). Where several legacy skills map to one
   leaf (e.g. "Násobilka do 10×10" and "Malá násobilka II"), merge mastery by taking the row with more
   evidence. "Testovanie 9 – …" become tasks whose examples are tagged with real leaves.
4. **Re-tag examples.** A deterministic tagger covers the arithmetic leaves (operands, operation,
   bridging, unknown position). The AI is used once to propose tags for word problems, and an admin
   reviews them in a small admin view.
5. **Switch readers.** FE uses `key`, generators and the AI prompt use `key`, and mastery roll-up uses
   the tree. Deprecate `skill_type`/`related_skills` and delete the `setup_grade*` scripts.
6. **Curricula.** Load `research/curriculum/*.yaml` through `load_curriculum`. The teacher UI adds a
   "curriculum coverage" view.

## Interaction with other work

- **Stored AI exercises (PR #17).** `GeneratedExercise.skills` is a plain M2M to `Skill` by id, so it
  survives the migration unchanged. If weights are wanted there too, swap it for a through table like
  `ExampleSkill` in a small follow-up. The generation prompt should pass the target leaf `key` so that
  stored exercises are tagged reliably and can be reused by skill.
- **Pedagogy (PR #18).** The `knowledge_type`, `fluency_target`, `strategy`, `confusable_with` and
  `misconceptions` fields come from `research/pedagogy/08-implications-for-aritmation.md` §8.8.
  `confusable_with` is what an interleaving scheduler would use.
