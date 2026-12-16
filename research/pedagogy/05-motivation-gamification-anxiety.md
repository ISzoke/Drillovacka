# 5. Motivation, gamification and math anxiety

Aritmation already has XP, levels, streaks, badges, leaderboards, duels, tug-of-war and
live quizzes. This chapter is about which of those the evidence supports and how to tune them.

## 5.1 Gamification: modest benefit, design-dependent

- Meta-analysis of gamification in learning [S40]: positive effects on **cognitive**
  (g ≈ 0.49), **motivational** (g ≈ 0.36) and **behavioural** (g ≈ 0.25) outcomes. Only the
  cognitive effect held up in the most rigorous studies. Moderator analyses hinted that
  game fiction (a story) and combining competition with collaboration helped behavioural
  outcomes, but these subgroups were small.
- A semester-long classroom study with leaderboards and badges found **lower** intrinsic
  motivation, satisfaction and final exam scores in the gamified section, plausibly through
  social comparison [S41].
- Expected, tangible rewards for doing a task tend to lower intrinsic motivation for that
  task; informational, unexpected or competence-signalling rewards do much less harm [S42].

**Reading.** Game elements are not neutral. Points that track *learning* and *effort*
support motivation. Rewards that track *rank* or reward behaviour unrelated to learning
(clicking fast, doing many easy items) can backfire.

## 5.2 Competition

Competition motivates students who expect to win and demotivates those who expect to lose,
who are usually the ones who need practice most [S41, S22]. Designs that keep the fun but
limit the damage:
- Match opponents of similar level (Elo-style matchmaking) in duels.
- Team or class goals rather than individual rankings (the IES guide suggests group "meet or
  beat" goals to reduce individual pressure [S1]).
- Leaderboards that are local (friends, class), relative (most improved), or opt-in, not a
  single global top-N.
- Reward accuracy and progress, not only speed.

## 5.3 Streaks and habits

Streaks build the daily habit that spacing needs (see [01](01-practice-science.md)).
There is little direct research on streaks in math learning. Known risks come from product
experience rather than studies: anxiety about losing a streak and "streak-saving" with
trivial activity. Mitigations: count a day only if real practice happened (e.g. a few
spaced-review items), allow streak freezes, and avoid punishing a missed day.

## 5.4 Math anxiety

- Meta-analysis of 747 effects: math anxiety and math achievement correlate at r ≈ −0.28,
  stable across ages; the relation is likely bidirectional (low skill raises anxiety, anxiety
  lowers performance) [S43].
- Promising interventions include building skill (success reduces anxiety), reappraisal
  ("the racing heart helps you focus"), expressive writing before tests, and reducing
  evaluative pressure [S44].
- Time pressure hurts anxious students' performance more than others' [S19]. Direct
  evidence that timing *causes* anxiety is weak [S20] (see [02](02-fluency-and-understanding.md)).

**For a practice app.** Private practice with a high success rate and no public comparison
is about the lowest-anxiety form of math there is. Keep it that way: timers optional or
hidden, no public display of errors, mistakes framed as normal.

## 5.5 Growth mindset messages

Two 2023 meta-analyses of growth mindset interventions reached different conclusions:
one found effects near zero after correcting for study quality and bias [S45]; the other
found small effects that are larger for at-risk students and when implemented well [S46].
A large U.S. RCT found a small grade improvement among lower-achieving students [S47].
Conclusion: do not build features around mindset slogans. Plain, task-focused feedback
on effort and strategy ("you practised 3 days in a row and your 7× table got faster") is
cheap and consistent with this evidence.

## 5.6 Summary for Aritmation's existing features

| Feature | Evidence says | Suggested tuning |
|---|---|---|
| XP for correct answers | OK as progress signal | Give XP for **mastery gained** and for **spaced review**, not only volume; do not reward guessing |
| XP multiplier 1.5× for higher-grade tasks | Can push students to too-hard work | Reward success at the right difficulty (near target success rate) instead |
| Levels, badges | Small positive if tied to competence | Badges for mastery, consistency, improvement; avoid badges for raw count only |
| Streaks | Support spacing habit | Require meaningful practice; allow freezes |
| Global leaderboards | Risky for weaker students | Class-only, most-improved, or opt-in |
| Duels / tug-of-war / quizzes | Fun, social; competition risks | Level-matched pairing; team modes; private results for the losing side |
| Voice bonus | Neutral for learning | Fine as an accessibility incentive |
