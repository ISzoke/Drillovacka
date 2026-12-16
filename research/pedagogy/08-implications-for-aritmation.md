# 8. Implications for Aritmation

Concrete recommendations, ordered by expected benefit for effort. Each links to the
evidence in the earlier chapters. Code references are to `main` as of 2026-12-16.

## 8.1 What Aritmation already does well

- **Retrieval practice with immediate feedback and retries** is the core loop ([01](01-practice-science.md), [03](03-feedback-and-errors.md)).
- **Separate accuracy and fluency tracking** with an EWMA (`be/api/mastery.py`). This is the
  approach recommended by the mastery-criteria research from Masaryk University [S33, S34].
- **Fluency compared to a median time per skill**, updated only on solved items ([02](02-fluency-and-understanding.md)).
- **Teacher dashboards and per-skill analytics**, which ASSISTments showed to be part of what
  makes simple practice systems effective [S49].
- **Voice input**, which lowers the barrier for young children who type slowly.

## 8.2 Priority 1: spaced review (forgetting)

**Gap.** `SkillMastery` has no notion of time. A skill mastered in September stays at the
same mastery in June, and nothing brings it back for review. Spacing is one of the two
best-supported techniques in the whole learning literature [S5–S8, S13].

**Recommendation.**
1. Store `last_practiced_at` per student × skill (or use `updated_at`).
2. Apply a decay when reading mastery, e.g.
   `effective = mastery × 2^(−days_since / half_life)`, where `half_life` grows each time
   the skill is successfully retrieved after a gap (as in half-life regression [S50] or FSRS
   [S51], but at **skill** level).
3. Add a **"Review" practice mode** (or mix into every session ~20–30 % review items) that
   picks skills whose effective mastery has fallen below a threshold, oldest first.
4. Start simple: fixed expanding intervals (1, 3, 7, 14, 30, 60 days) after mastery; tune later
   from data.

## 8.3 Priority 2: interleaved sessions

**Gap.** Practice is organised by task (one task = one skill), which is blocked practice.

**Recommendation.**
- After a student reaches a basic level on two or more related skills, offer **mixed sets**
  that interleave them, with priority on *confusable* pairs: + vs −, × vs ÷, area vs
  perimeter, "how many more" vs "how many together", fraction of a number vs fraction
  comparison [S12].
- Keep a short blocked phase when a skill is new [S9–S11].
- The skill tree needs `confusable_with` (or reuse `related_skills`) links to drive this.
- Mixed sets have lower accuracy; mastery and XP must not penalise them (see 8.6).

## 8.4 Priority 3: store and calibrate the item bank

This coincides with Igi's request to store AI-generated exercises ([07](07-ai-in-math-practice.md)).
- Store every generated example with: skill tags (primary + secondary), grade, generator
  version and prompt, machine-verified answer, and a canonical form for de-duplication.
- Track per-item success rate and median time; compute an **Elo difficulty** per item
  (one extra float, updated after each answer) [S35].
- Flag items whose statistics look wrong (e.g. very hard item where many students give the
  same "wrong" answer: often a wrong key).
- Select items so that the expected success rate for new material is about **75–85 %** [S38, S35].

## 8.5 Priority 4: tune the mastery model

`mastery.py` today: `final = (0.65·A + 0.35·F) × n/(n+4)`, α_A = 0.10, α_F = 0.08,
fluency floor 0.20.

| Issue | Why it matters | Suggestion |
|---|---|---|
| Confidence multiplied into mastery | Mixes "how good" with "how sure"; a student with 8 perfect answers shows only ~0.67 × raw | Report mastery and confidence separately; require a minimum count before declaring mastery |
| Fluency always weighs 35 % | For word problems or multi-step tasks, speed is not the goal; a perfectly accurate slow student is capped at ~0.72 | Make the fluency weight a per-skill property (high for basic facts, low or zero for problem solving) |
| Median time per skill, not per item | Items differ in length; voice vs. typing differ | Median per item (or per skill × input method) once enough data exists [S34] |
| No forgetting | See 8.2 | Decay on read |
| No explicit mastery threshold | Threshold choice matters more than the model [S33, S34] | Define e.g. "mastered" = A ≥ 0.85 with ≥ 10 answers, then tune with real data |
| Two parallel models (EWMA in `mastery.py`, Beta(2,2) in `views.py` analytics) | Teachers can see inconsistent numbers | Use one model as the source of truth |
| Delayed retention not used | In-session performance overstates learning [S14] | Weight first-try correctness on the first item of a skill in a new session more heavily |

## 8.6 Priority 5: gamification adjustments

([05](05-motivation-gamification-anxiety.md))
- Give XP for **mastery gains and spaced review**, not just correct answers; remove incentives
  for farming easy items.
- Replace the 1.5× XP for higher-grade tasks with a bonus for working **at the right
  difficulty** (in the 75–85 % zone), so students are not pushed to tasks they cannot do.
- Leaderboards: class-level, "most improved" or opt-in; avoid a single global ranking.
- Duels: match players by rating; offer team modes; keep the loser's details private.
- Streaks: a day counts only with real practice; allow a freeze.
- Timers: optional, with "beat your own record" framing; never show other students' times
  for the same item [S1, S19, S20].

## 8.7 Priority 6: better feedback

([03](03-feedback-and-errors.md))
- For generated exercises, also generate and store **common wrong answers with the
  misconception** they indicate; show a one-line targeted hint when a student gives one.
- After the final failed attempt, show the correct answer (and the method in one line).
- Re-insert a missed skill (with a new item) later in the same session and again the next day.

## 8.8 Skill tree requirements that come from pedagogy

For the parallel skill-tree work (`/research/skills/`), the pedagogy research suggests these
fields per skill:

| Field | Used for | Evidence |
|---|---|---|
| `prerequisites` | Recommending going back; ordering | [04](04-mastery-and-adaptivity.md) |
| `confusable_with` | Interleaving | [01](01-practice-science.md), S12 |
| `knowledge_type`: conceptual / procedural / fact-retrieval / strategic / problem-solving | Choosing practice mode and fluency weight | S17, S16 |
| `fluency_target` (median seconds or "not timed") | Fluency weight and timed practice | S1, S18 |
| `strategy` for basic facts (doubles, make ten, ×5 bridge …) | Fine-grained fact practice | S18 |
| `misconceptions` (list with typical wrong answers) | Targeted feedback | S27 |
| `representation` (symbolic, number line, picture, word problem) | Variety and concreteness fading | S56, S1 |
| `grade` + curriculum codes (SK / CZ / other) | Curriculum mapping | parallel work |

## 8.9 What to measure (so the app can learn)

- **Delayed retention**: success on the first item of a skill in a new session, by days since last practice.
- **Success rate per student** on new vs. review material (target ~75–85 % for new).
- **Item difficulty and anomalies** in the stored item bank.
- **Time to mastery** per skill (helps find badly designed skills or items).
- A/B tests are possible once there is traffic: interleaved vs. blocked sets, review share,
  XP rules. Use delayed-retention outcomes, not in-session scores.

## 8.10 What not to do

- Do not let an AI chat give answers during practice [S48].
- Do not rely on in-session accuracy as proof of learning [S14].
- Do not make timing public or high-stakes [S19].
- Do not build features around mindset slogans or praise of ability [S22, S45].
- Do not chase deep knowledge tracing before the domain model and item tagging are good [S36].
