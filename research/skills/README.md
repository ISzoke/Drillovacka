# Math skills for Aritmation: analysis and skill-tree design

Status: draft v0.1, 2026-12-16. The machine-readable tree is in [`skill_tree.yaml`](skill_tree.yaml).
Check it with `python3 research/skills/validate_tree.py`.
The data model proposal is in [`data-model.md`](data-model.md), sources are in [`sources.md`](sources.md),
and curricula are in [`../curriculum/`](../curriculum/README.md).

## 1. What we need a "skill" to do

Aritmation is a **drill (practice) app**, not a teaching app. A skill tree has three jobs here:

1. **Selection.** It picks which examples to serve next: the right difficulty, interleaving, and review.
2. **Tracking.** It measures mastery per skill, so pupils, teachers and parents can see progress.
3. **Alignment.** It shows a teacher which curriculum outcome or grade a practice set covers.

Learning-science research has a name for the unit that does all three: the **knowledge component (KC)**.
A KC is a set of items that behave alike for a learner. Those items show the same error rate, follow
one learning curve, and transfer to each other (Koedinger et al., KLI framework). The leaves of our tree
should be KCs, not textbook chapter titles. One practical test: if pupils who can do 8 + 5 still often
fail 13 − 5, the two belong in **separate leaves**.

## 2. What the current app has (as of `main` 44044d9)

- `Skill` is an adjacency-list tree (`parent_skill`, `height`), with `skill_type` set to OPERATION,
  NUMBER_DOMAIN or TASK (plus EQUATION in the old seed). It also has symmetric `related_skills` and
  M2M `grade_levels`.
- There are two parallel generations of skills:
  - The **original thesis tree** (`be/db_init/seed.sql`, in Czech): Matematika → Aritmetika → Operace
    {Sčítání, Odčítání, Násobení, …} and Číselné obory {Do 10, Do 20, …}. An exercise combined one
    operation with one domain through `related_skills`.
  - The **grade-based leaves** (`setup_grade{1..9}_skills.py`, in Slovak): 49 flat skills such as
    "Sčítanie do 20 bez prechodu cez desiatku", all hung under "Operace".
- Skills are **identified by name**. The setup commands look them up with `name=…`, and the frontend
  translates them through `contentNameMaps.js`, keyed by the Czech/Slovak name. Renaming a skill or
  fixing a typo therefore breaks links and translations. Several names have no diacritics
  ("Delitelnost a prvocisla").
- Tagging already exists in three places: `Task.skills` (M2M), `Task.primary_skill` (1:1),
  `ExampleSkill` (per example) and `StudentExample.practiced_skills`. `SkillMastery` keeps an EWMA of
  accuracy and fluency per student and skill.
- Curriculum mapping covers only the grade (`GradeLevel` 1–9). `docs/grade_skill_plan_sk_cz.json` is
  an earlier informal plan.

The plumbing is already there. What's missing is a **stable identity** for skills, a **principled
granularity**, **prerequisite edges** and **curriculum references**.

## 3. Frameworks reviewed and what we take from each

| Framework | What it is | What Aritmation takes from it |
|---|---|---|
| **KLI / knowledge components** (Koedinger, Corbett, Perfetti 2012; DataShop) | Learning is the acquisition of KCs, and a KC model maps items to KCs (a Q-matrix) and is validated with learning curves | Leaves = KCs. Each example maps to 1–3 KCs. We'll validate the tree later on our own attempt logs (`ExampleAttempt`): a leaf with a flat or bumpy learning curve should be split |
| **Five strands of proficiency** (*Adding It Up*, NRC 2001) | Conceptual understanding, procedural fluency, strategic competence, adaptive reasoning, productive disposition | A drill app mainly trains **procedural fluency**. We label each leaf with a `knowledge_type` so we know which strand an exercise serves. The `proc.*` tags capture strategic and reasoning signals |
| **TIMSS 2023 framework** | Content domains (Number, Measurement & Geometry, Data at grade 4; Number, Algebra, Geometry, Data & Probability at grade 8) × cognitive domains (Knowing, Applying, Reasoning) | Our 9 strands map cleanly onto TIMSS content domains, which helps international comparison. The cognitive domain becomes an optional exercise attribute |
| **PISA 2022 framework** | Mathematical reasoning plus the formulate / employ / interpret cycle in real contexts | This is the reasoning behind the `prob.*` (word problem) strand and the `proc.representation.*` tags. Most drill items are "employ" |
| **US Common Core (CCSSM)** | Grade-by-grade standards with stable codes (e.g. `3.OA.C.7`) and 8 Standards for Mathematical Practice | It's the most granular widely-used code system, so we use it as a **reference column** (`curr.ccss`), not as the backbone |
| **Coherence Map** (Student Achievement Partners) | A directed "builds towards" graph between CCSS standards | This is the model for our `prereq` DAG. It's available as open data through Learning Commons |
| **Learning Commons Knowledge Graph** (CZI, 2025) | About 6,000 math **learning components** that decompose CCSS standards, plus crosswalks, the coherence map and the Eedi misconceptions graph, all as JSONL/API/MCP | It shows the grain size a modern skill graph uses. We can import CCSS-aligned components or misconceptions later. Our leaves are deliberately coarser (about 125), because a drill app needs enough examples per leaf |
| **Learning trajectories** (Clements & Sarama, LearningTrajectories.org) | Research-based developmental levels for early number (counting, subitising, add/sub strategies, …) | These justify the ordering in grades 1–3 (count → bonds to 10 → within 20 without bridging → bridging 10 → within 100), and the split by strategy level rather than only by number range |
| **Knowledge-space / adaptive systems** (ALEKS, Math Academy, Khan Academy) | Fine-grained prerequisite graphs drive "what's next". Math Academy adds hierarchical spaced repetition, where practising an advanced skill implicitly reviews its prerequisites | Our `prereq` edges allow "outer fringe" selection: skills whose prerequisites are mastered. Our SkillMastery can later give partial credit to prerequisites |
| **Eedi misconceptions** | Questions tagged with specific misconceptions via diagnostic distractors | The optional `misconceptions` field (typical wrong answer → misconception id) lets the answer checker say *why* an answer was wrong, not just that it was |
| **Arithmetic fluency review** (McNeil, Jordan, Viegut & Ansari, *PSPI* 2025) | Fluency = accurate, efficient, flexible fact use. Structured retrieval practice; brief timed practice only **after** accuracy is high | This supports splitting times tables by fact family, a `fluency_target_s` per leaf, and treating time as a separate dimension from accuracy (which `SkillMastery` already does) |

The pedagogy side (spacing, interleaving, feedback, timed practice, anxiety) is covered in depth in
[`../pedagogy/`](../pedagogy/). Its section 8.8 lists the per-skill fields the evidence supports.
They're adopted here as optional leaf fields.

## 4. Design of the tree

### 4.1 Shape

```
strand (9)  →  topic (≈35)  →  skill = leaf (≈125 content + 11 process)
num | add | mul | frac | pow | alg | meas | geo | data | prob   +   proc
```

- **Content strands** follow the arithmetic progression of the SK/CZ curricula, and they map onto TIMSS,
  CCSS and RVP domains. Addition/subtraction and multiplication/division get their own strands because
  they make up most of the drill volume in grades 1–5.
- **Leaves combine operation, number range and difficulty-defining variant.** For example,
  `add.within_20.bridge_10.sub` is subtraction within 20 that crosses ten. The old design kept
  "operation" and "number domain" in separate subtrees and combined them through `related_skills`. We
  fold them into one leaf because mastery isn't a sum of "subtraction" plus "within 20". Bridging ten is
  a distinct KC.
- **Word problems (`prob.*`) are a separate strand that describes problem *structure*** (change /
  combine / compare, equal groups, rate, multi-step). A word problem gets **two** tags: its arithmetic
  leaf and its structure leaf. That way "can compute 45 − 18 but fails *compare* problems" is visible.
- **Process / learning skills (`proc.*`)** are never the primary tag. They record *how* the item was
  solved or what it demands: fact retrieval vs. derived strategy vs. written algorithm, estimation,
  checking, multi-step planning, reading load, spoken vs. typed answer. These are the "learning skills
  with respect to math" from the brief, kept small on purpose so they can be tagged reliably.

### 4.2 Granularity rule

A topic becomes a separate leaf when **any** of these is true:

1. Research or our own data shows a clearly different error rate or speed (bridging ten, ×7/×9 vs. ×2/×5,
   unlike vs. like denominators).
2. It needs a different **strategy** (make-ten vs. count-on; written algorithm vs. mental).
3. The curricula place it in a **different grade**.
4. Teachers would want to **assign it on its own**.

A leaf should be able to hold at least ~30 distinct generated examples. Otherwise it's too fine for drill
and should be a variant parameter on the example instead.

### 4.3 Example attributes, not skills

These describe an *example*, not a skill, so they belong on `Example` / `Task` and shouldn't add leaves.

| Attribute | Values | Already in the DB? |
|---|---|---|
| answer format | typed number, spoken, multiple choice, fraction, expression | `Example.input_type` |
| unknown position | result (`a+b=?`), change (`a+?=c`), start (`?+b=c`) | no (proposed `meta`) |
| representation | symbolic, word problem, picture/number line | `Task.form` (classic / word-problem) |
| context | pure math / real-life | no |
| cognitive demand (TIMSS) | knowing / applying / reasoning | no |
| difficulty | 1–5 within a leaf | no (AI generator takes grade) |

### 4.4 Prerequisites (DAG)

Each leaf lists `prereq` leaves. Selection and mastery logic can then:

- unlock a leaf only once its prerequisites reach a threshold ("outer fringe")
- explain a failure ("struggles with long division; written subtraction mastery is 0.4")
- spread review credit downward (practising `frac.fraction.add_sub_unlike` implicitly practises
  `num.divisibility.lcm`)

The validator checks that every prerequisite exists, is a leaf, and that there are no cycles.

## 5. Tagging rules for exercises

1. Every example has **exactly one primary content leaf** (weight 1.0). That's the skill the item is
   *about*, and the one that gets full mastery credit.
2. It can have **0–2 secondary content leaves** (weight 0.3–0.5) when the item clearly also exercises
   them, e.g. a percent word problem → `frac.percent.of_quantity` (primary) + `prob.multi_step`.
3. It can have **0–3 `proc.*` tags** (weight 0, informational only, used for diagnostics, not mastery).
4. Tags live on the **example**, not only on the task. Tasks inherit the union of their examples' leaves.
   This works for mixed-review sets like "Testovanie 9", which become tasks rather than skills.
5. AI-generated examples are tagged **at generation time**. The prompt includes the target leaf key, its
   name, its variants and its misconceptions, and the generator returns the key with each example. A
   cheap check runs afterwards: deterministic generators re-derive the leaf from the expression, e.g.
   operands ≤ 20 and crossing ten → `bridge_10`.

## 6. Mastery and progress

- Keep the existing EWMA `SkillMastery`, now **per leaf**.
- Roll it up to topics and strands as a **weighted mean over leaves with evidence**. Report coverage
  separately ("Multiplication: 0.72 mastery, 6/9 skills practised"), so an untouched leaf doesn't count
  as zero.
- A curriculum view is the same roll-up grouped by `curr.sk` / `curr.cz` reference. For example, "RVP
  ZV5-001: 14 linked skills, 11 mastered".
- Later we can validate the tree on our own data with learning curves per leaf. Error rate should drop
  smoothly with practice opportunities; if it doesn't, the leaf mixes several KCs. DataShop-style
  analysis can run on `ExampleAttempt` without any model change.

## 7. Known gaps and decisions still open

- **Geometry construction, shape recognition and spatial reasoning** (7 of the 32 CZ RVP 2025 outcomes)
  have no leaves. They don't fit typed or spoken numeric answers. The tree marks this explicitly, and
  they can be added when picture-based exercises exist.
- **CCSS and England references** were assigned from domain knowledge and need a verification pass.
  The Learning Commons API can automate it, see `../curriculum/README.md`. CZ codes are verbatim from the
  official portal. SK ids are ours, because the SK document has no codes.
- **Grades** in the tree describe typical first focus in SK/CZ schools. The old (still-taught) iŠVP 2015
  and RVP ZV ordering differ in places (e.g. when the times tables are finished). Per-country,
  per-grade placement belongs in the curriculum mapping table, not in the tree.
- Strategy and misconception ids are filled for a sample of about 20 leaves to show the format.
