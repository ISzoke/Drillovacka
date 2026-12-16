# 4. Mastery learning, tutoring systems and adaptive practice

## 4.1 Mastery learning

**Idea.** Students move on from a unit only after demonstrating mastery (typically 80–90 %
correct), with corrective practice for those who have not reached it. Time varies, the
expected level does not.

**Evidence.**
- Bloom reported that one-to-one tutoring with mastery gave a 2-sigma advantage over
  conventional teaching, and group mastery learning about 1 sigma [S28]. The 2-sigma number
  comes from small studies and is not replicated at scale, but it set the agenda for
  adaptive systems.
- Meta-analysis of 108 controlled studies of mastery learning programs: average effect ≈ 0.5,
  larger for weaker students and with higher mastery thresholds [S29].

## 4.2 Intelligent tutoring and adaptive practice systems

- VanLehn: step-based tutoring systems (feedback on every step of a solution) reach
  d ≈ 0.76, close to human tutors (d ≈ 0.79); answer-based systems (feedback on the final
  answer only, which is what a drill app is) reach about d ≈ 0.31 [S30].
- Kulik and Fletcher, 50 controlled evaluations: median effect ≈ 0.66, much smaller on
  standardised tests than on tests aligned to the system [S31].
- Carnegie Learning's Cognitive Tutor for algebra is the most studied math ITS, built on
  knowledge tracing [S32].
- ASSISTments, a fairly simple online math homework system (immediate feedback, hints,
  teacher reports) improved grade-7 achievement in a 43-school RCT, g ≈ 0.18, which is large
  for a field trial [S49, S2]. It shows that simple, well-designed practice plus teacher
  data can move real scores.

**Takeaway.** An answer-based practice app is not an ITS and should not expect ITS-sized
effects. The evidence still supports: immediate feedback, adaptivity, mastery criteria,
and teacher-facing reports.

## 4.3 Modelling what a student knows

A *learner model* estimates, per student and skill, how likely the student is to answer
correctly. The main families, from simple to complex:

| Model | What it does | Pros | Cons | Refs |
|---|---|---|---|---|
| **Moving average / EMA** (what Aritmation uses) | Weighted average of recent correctness | Simple, transparent, robust, no training | No notion of item difficulty or forgetting | S33, S34 |
| **N consecutive correct** | Mastery after N right answers in a row | Very simple, used by Khan Academy-like systems | Noisy; ignores speed and difficulty | S33 |
| **Bayesian Knowledge Tracing (BKT)** | Hidden "known / not known" state with learn, guess, slip probabilities | Classic, interpretable | Needs fitting per skill; binary knowledge | S37 |
| **Elo / IRT-style** | Student skill and item difficulty updated after each answer, like chess ratings | Gives **item difficulty** for free; easy to run online; good for selecting items | One number per skill; must handle multi-skill items | S35 |
| **Logistic models (PFA, AFM)** | Regression on counts of past successes and failures per skill | Handles items with several skills | Needs fitting | S52 |
| **Deep knowledge tracing** (RNN/transformer) | Neural sequence model of all past answers | Best prediction accuracy on large datasets | Opaque, data-hungry, small real-world gains | S39, S52 |
| **Memory models** (half-life regression, FSRS) | Probability of recall decaying over time since last practice | Models **forgetting** and schedules reviews | Designed for item-level flashcards | S50, S51 |

**What matters most.** Řihák and Pelánek compared mastery criteria on simulated and real data
from the Czech adaptive systems (*Umíme to*). Their conclusion: the **choice of data used
and the threshold** matter more than which model you use, and a simple exponential moving
average is a good mastery criterion. They also extend EMA to account for item time
intensity [S33, S34]. Pelánek's 2025 review argues that the hard part of adaptive learning
is not the algorithm but the domain model (good skills and item tagging), data quality,
and the many small design trade-offs [S36].

For Aritmation this is good news: the existing EWMA is a sound base. The improvements with
the best evidence-to-effort ratio are: **(1)** add forgetting/time decay, **(2)** estimate
per-item difficulty (Elo), **(3)** tune the mastery threshold and the number of answers
needed using real data, **(4)** improve the skill tagging of exercises. See
[08](08-implications-for-aritmation.md).

## 4.4 How hard should practice be?

- Theory: for gradient-based learners, the optimal training error rate is about 15 %, i.e.
  ~85 % success [S38]. This is a model result, not a classroom finding, but it agrees with
  practical experience.
- Adaptive practice systems typically target a success rate around 70–85 % and adjust item
  difficulty with an Elo-style estimate [S35].
- Too easy (95 %+) wastes time and is boring; too hard (< 60 %) is frustrating and leads to
  guessing and quitting.
- Mastery learning means you *also* need some easy, previously mastered items for spaced
  review. Those raise the average success rate; that is fine.

A reasonable target for Aritmation: **new material at ~75–85 % success, review material
higher**. Measure actual success rates per student and adjust.

## 4.5 Skills, prerequisites and the domain model

Adaptive practice depends on a good **domain model**: which skills exist, which exercises
practise which skills, and which skills are prerequisites of others [S36]. Practical rules
that come from this literature:
- Tag each exercise with one *primary* skill and optionally a few secondary skills. Models
  work best when the primary skill carries most of the credit.
- Keep skills at a grain where a student can master one in a few sessions. Too coarse
  ("fractions") hides problems; too fine (one skill per item) leaves too little data per
  skill.
- Prerequisite links let the system recommend going back ("practise 'make ten' first")
  instead of repeating a failing skill.

The skill tree itself is researched in `/research/skills/` (parallel work).
