# Math pedagogy research: what the evidence says for a practice app

This folder collects the evidence base for how Aritmation should design **practice**
(drill, exercising, retrieval) in school mathematics, grades 1–9. Aritmation is mainly
a practice tool, not a teaching tool, so most of the material is about what makes
practice effective. A shorter section covers teaching approaches, for a possible
later "learning" feature.

Written December 2026. Every claim links to a source in [sources.md](sources.md),
cited as `[S12]` etc. Meta-analyses, systematic reviews and official practice guides
come first; single studies are used only where they are the best evidence available.

## Files

| File | What it covers |
|---|---|
| [01-practice-science.md](01-practice-science.md) | Retrieval practice, spacing, interleaving, desirable difficulties: the core cognitive science of practice |
| [02-fluency-and-understanding.md](02-fluency-and-understanding.md) | Procedural fluency vs. conceptual understanding, math facts, timed practice, strategies |
| [03-feedback-and-errors.md](03-feedback-and-errors.md) | What feedback helps, what feedback hurts, learning from errors |
| [04-mastery-and-adaptivity.md](04-mastery-and-adaptivity.md) | Mastery learning, intelligent tutoring, knowledge tracing (EMA, BKT, Elo, IRT, deep models), difficulty targeting |
| [05-motivation-gamification-anxiety.md](05-motivation-gamification-anxiety.md) | Gamification, rewards, competition, streaks, mindset, math anxiety |
| [06-teaching-approaches.md](06-teaching-approaches.md) | For a later learning feature: explicit instruction, worked examples, CPA / concreteness fading, number lines, problem solving, productive failure, Hejný method |
| [07-ai-in-math-practice.md](07-ai-in-math-practice.md) | What is known about generative AI in math learning, and how to use it for exercise generation safely |
| [08-implications-for-aritmation.md](08-implications-for-aritmation.md) | **Concrete design recommendations** mapped to current code (mastery.py, xp_service.py, duels, AI generation) |
| [sources.md](sources.md) | Full bibliography with links and an evidence-strength label for each source |

## The ten things that matter most

1. **Retrieval practice works, and Aritmation is a retrieval-practice machine.** Classroom
   quizzing beats restudy with a moderate effect (g ≈ 0.5) [S3, S4]. The app's core loop is
   already the right thing; the gains come from *what* gets practised *when*.
2. **Spacing is the biggest unused lever.** The same amount of practice spread over days
   beats massed practice, and spaced retrieval beats massed retrieval (g ≈ 0.7) [S5, S6, S7].
   Mathematics specifically benefits [S8]. Today `mastery.py` has no forgetting, so a skill
   mastered once stays "mastered" forever and is never scheduled for review.
3. **Interleave problem types after the first block.** Mixing types forces students to pick
   the strategy, not just execute it. In math RCTs the effect on a delayed test is large
   (d ≈ 0.8) [S9, S10, S11]. Blocked practice still has a place right after a new skill is introduced.
4. **Fluency and understanding grow together.** Practice is not the enemy of understanding;
   the relation is bidirectional [S16]. But drill on facts a child cannot yet derive
   with a strategy is premature [S1, S18].
5. **Short timed practice is recommended, with care.** The IES practice guide rates "regular
   brief timed activities" as strongly supported for students who struggle [S1]. Timing does
   not appear to *cause* anxiety in the few direct tests [S20], but time pressure lowers
   performance for anxious students [S19]. Make timing optional, self-referenced and low stakes.
6. **Feedback must be about the task, quick, and corrective.** Elaborated feedback beats
   right/wrong alone in computer environments [S24]; about a third of feedback interventions
   *hurt* performance, mostly the ones aimed at the self ("you're smart") or at comparison
   [S22, S23].
7. **Mastery learning plus a good, simple student model is enough.** The choice of mastery
   threshold and of data sources matters more than the modelling technique, and an
   exponential moving average is a solid criterion [S33, S34]. Aritmation's EWMA approach
   is in line with this evidence; it needs forgetting, per-item difficulty and a tuned threshold.
8. **Aim for a success rate of roughly 70–90 %.** Too easy is wasted time, too hard is
   frustrating. Theory and practice systems converge on targeting a mostly-correct but not
   trivial success rate [S38, S35].
9. **Gamification helps a little; competition is a double-edged sword.** Effects on learning are
   small to moderate and depend on design [S40]. Leaderboards and badges can lower intrinsic
   motivation and exam scores [S41]. Reward *mastery and effort against yourself*, not rank.
10. **Unguarded AI answers harm learning; guarded AI and AI-generated practice items are fine.**
    Students given plain GPT-4 did better during practice and 17 % worse on the exam; a
    tutor version with guardrails avoided the harm [S48]. Using AI *offline* to generate and
    verify exercises (then storing them) carries none of that risk.

## How to read effect sizes

Most sources report standardized effect sizes (Cohen's d, Hedges' g). Lab studies give
bigger numbers than school field trials. For field RCTs of education interventions,
Kraft [S2] suggests about 0.05 is small, 0.05–0.20 medium, and above 0.20 large.
A large-looking lab effect of 0.8 will usually shrink in a real classroom.

## Scope and companion work

- The **skill tree** and **curriculum mapping** are researched in a parallel effort that owns
  `/research/README.md`. This folder only covers pedagogy.
- Czech and Slovak context: the Czech adaptive practice system *Umíme to* (Masaryk
  University, Pelánek et al.) is the closest local analogue and is cited throughout [S33–S36].
