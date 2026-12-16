# 1. The cognitive science of practice

Three findings from memory research are about as solid as anything in education:
**retrieval practice**, **spacing** and, for mathematics, **interleaving**. Dunlosky et al.'s
review of ten common study techniques rated only two as "high utility": practice testing
and distributed practice [S13]. The IES guide on organising instruction reaches the same
conclusions for schools [S15].

## 1.1 Retrieval practice (the testing effect)

**What it is.** Pulling an answer out of memory strengthens that memory more than
re-reading or re-watching. Answering a math problem is retrieval: of a fact (7 × 8), of a
procedure (column subtraction), or of a strategy choice (which method fits this problem).

**Evidence.**
- 222 classroom studies, 48,000+ students: quizzing beats non-quizzing and restudy controls,
  g ≈ 0.50, across subjects and ages, including mathematics [S3].
- Earlier meta-analysis of 272 effects: g ≈ 0.61 against non-testing, and it holds for
  transfer questions too, not only identical items [S4].
- Systematic review restricted to real schools: positive effects in the large majority of
  studies, from primary to university [S71].

**Conditions that matter.**
- Feedback after retrieval increases the benefit, especially when the answer was wrong [S3, S4].
- Benefit is larger with a delay between learning and testing; immediate drill on what was
  just shown is closer to copying than retrieval.
- Low stakes. The benefit comes from the act of retrieval, not from the grade.

**For Aritmation.** The core loop (problem → answer → check) already is retrieval practice.
The open questions are scheduling and selection, covered next.

## 1.2 Spacing (distributed practice)

**What it is.** Splitting practice of the same material into sessions separated by time,
instead of one long block.

**Evidence.**
- Synthesis of 317 experiments: spaced practice beats massed for long-term retention;
  the longer you want to remember, the longer the gaps should be [S5].
- Large study (1,350 people, retention intervals up to a year): the optimal gap is about
  10–20 % of the time until the test. For a test in a month, review after ~3–5 days;
  for a test in a year, after ~3–4 weeks [S6].
- Spacing retrieval episodes (not just study episodes): g ≈ 0.74 vs. massed retrieval [S7].
- Mathematics: in university precalculus, spacing the same retrieval questions across weeks
  produced better retention at the end of term and in the following calculus course than
  massed questions, at no extra time cost [S8].

**Why it works (short).** Each retrieval after some forgetting is harder and so more
effective; this is the "desirable difficulty" idea [S14]. Massed practice feels better and
produces higher scores during practice, which misleads both students and teachers into
preferring it.

**Algorithms.** Spaced-repetition schedulers model each item's memory strength and pick the
item that is about to be forgotten. Modern examples: Duolingo's half-life regression [S50]
and FSRS, the open-source scheduler used by Anki [S51]. They are built for vocabulary-like
items; mathematics is skill-based (many different items share one skill), so the scheduler
should run on **skills/subskills, not individual examples** (see [04](04-mastery-and-adaptivity.md)).

## 1.3 Interleaving (mixed practice)

**What it is.** Mixing different problem types within a practice set (A C B A B C …) instead
of blocking (A A A, B B B, C C C).

**Evidence in mathematics.**
- College students learning volumes of solids: blocked practice gave better practice scores
  but interleaved gave much better scores a week later [S9].
- Grade 7, 30 days later: interleaved 72 % vs. blocked 38 %, d ≈ 0.79 [S10].
- Pre-registered RCT in 54 grade-7 classes (787 students): d ≈ 0.83 on an unannounced test
  a month later [S11].
- Meta-analysis across domains: g ≈ 0.42 overall; effects are largest when categories are
  **similar and easily confused** (e.g. area vs. perimeter, ratio vs. difference problems,
  "+" vs "×" word problems); interleaving very different material helps less [S12].

**Why it works.** In blocked practice, the student knows the method before reading the
problem; the hard part, choosing the method, is never practised. Interleaving forces
discrimination between problem types.

**Caveats.** Interleaving is for problems the student can already solve individually. Right
after a new skill is introduced, a short blocked phase is fine. Interleaving also lowers
in-session accuracy, so UI and mastery logic must not punish it (see [05](05-motivation-gamification-anxiety.md)).

## 1.4 Desirable difficulties and the "performance vs. learning" gap

Conditions that make practice look worse in the moment (spacing, interleaving, retrieval
instead of re-reading, varied problem formats) often make long-term learning better [S14].
The consequence for an app is important: **in-session accuracy and speed are a poor
measure of learning.** A good design measures retention at the *next* encounter with a
skill, after a delay, and treats that as the real signal of mastery.

## 1.5 Summary table

| Principle | Strength of evidence | Main sources | Priority for Aritmation |
|---|---|---|---|
| Retrieval practice with feedback | Very strong (several MAs, classroom) | S3, S4, S71 | Already core |
| Spacing / spaced retrieval | Very strong | S5, S6, S7, S8 | **High: not implemented** |
| Interleaving of similar problem types | Strong in math (RCT + MA) | S9–S12 | **High: partly possible via mixed tasks** |
| Measure delayed retention, not in-session performance | Strong (theory + above) | S14 | Medium: affects analytics |
