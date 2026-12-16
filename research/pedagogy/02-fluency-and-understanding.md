# 2. Fluency and understanding

## 2.1 What "being good at math" means

The U.S. National Research Council's *Adding It Up* describes five intertwined strands of
mathematical proficiency [S17]:

1. **Conceptual understanding**: knowing why, and how ideas relate.
2. **Procedural fluency**: carrying out procedures accurately, efficiently and flexibly.
3. **Strategic competence**: formulating and representing problems, choosing a method.
4. **Adaptive reasoning**: explaining and justifying.
5. **Productive disposition**: seeing math as sensible and oneself as capable.

A practice app mostly trains strand 2, can train strand 3 well (through interleaving and
word problems), and influences strand 5 through its design. Strands 1 and 4 need
explanations, representations and talk; they belong to a later "learning" feature
([06](06-teaching-approaches.md)). This list is a useful **dimension for the skill tree**:
the same topic (fractions) can be tagged as conceptual, procedural or strategic.

## 2.2 Fluency and understanding support each other

The old "drill vs. understanding" debate is not supported by the evidence. Longitudinal and
experimental studies show the relation runs **both ways**: conceptual knowledge helps
procedures, and practising procedures improves conceptual knowledge [S16]. The U.S. National
Mathematics Advisory Panel came to the same conclusion: fluency, conceptual understanding
and problem solving are mutually reinforcing, and automatic recall of basic facts is a
prerequisite for later topics such as fractions and algebra [S68].

What practice does need is the **right order** for each child.

## 2.3 How children learn basic facts

Baroody describes three phases for basic number combinations (e.g. 8 + 7, 6 × 7) [S18]:

1. **Counting strategies** (count all, count on).
2. **Reasoning strategies** (derived facts: 8 + 7 = 8 + 8 − 1; 6 × 7 = 5 × 7 + 7).
3. **Mastery**: fast, accurate retrieval from memory.

Practice for speed (phase 3) works best once the child has a reliable strategy (phase 2).
Speed drills on facts a child can only reach by slow counting mostly rehearse counting
under pressure. The IES guide says the same: students should already be competent with
the efficient strategy before timed practice starts [S1].

**Implication for skills.** For early arithmetic it is worth tagging exercises by *fact
family* and *strategy* (doubles, near doubles, make ten, ×5/×10 bridges, commutativity),
not only by operation and number range. This gives the skill tree finer and more useful
subskills.

## 2.4 Timed practice: what the evidence says

This is the most contested topic for a drill app, so the evidence is listed in full.

**For brief timed practice**
- IES practice guide (2021), recommendation 6: "regularly include timed activities as one way
  to build fluency in mathematics", evidence rated **strong**. Details: 1–5 minutes; start
  with easy items and widen; students chart their own scores; "meet or beat" personal or
  group goals; immediate correction with the efficient strategy [S1].
- Meta-analysis of basic-fact fluency interventions: drill-and-practice components are
  effective, especially when combined with other supports such as modelling and
  self-management [S21].

**Concerns**
- Time pressure changes strategy choice and lowers performance, especially for students
  with high math anxiety or low working memory [S19].
- Boaler argues that timed tests are a source of math anxiety [S70]. This is an advocacy
  piece; it cites correlational and neuroscience work but no direct test.
- The first direct test of overt vs. covert timing (grades 4–5, n = 113) found **no
  difference** in self-reported anxiety; difficulty of the items mattered more than the
  timer [S20]. Small sample, one study.

**Balanced reading.** Short, low-stakes timed practice on facts that the child can already
derive is supported. Public, high-stakes, comparative timing is not supported and is a
plausible risk for anxious children. Self-referenced goals ("beat your own record") are
what the IES guide recommends.

## 2.5 Measuring fluency

Fluency has two parts: **accuracy** and **speed** (with accuracy first). Practical points
from adaptive practice research:
- Response time is informative only for correct answers, and needs to be normalised per
  item or skill because items differ in how long they take ("time intensity") [S34].
- A fixed seconds-per-item threshold is unfair across grades, input methods (voice vs.
  keyboard) and item lengths. Compare against the median time for *that item* (or that
  skill + format).
- Accuracy should dominate the mastery decision; speed is a secondary signal of automaticity.

Aritmation's `mastery.py` already does most of this: accuracy and fluency are tracked
separately, fluency is updated only on solved examples, and times are compared to a median
per skill. The gaps are listed in [08](08-implications-for-aritmation.md).

## 2.6 Summary

| Finding | Strength | Sources |
|---|---|---|
| Procedural and conceptual knowledge reinforce each other | Strong (review of longitudinal + experimental work) | S16, S68 |
| Fact fluency is a prerequisite for later math | Strong (panel consensus) | S68, S1 |
| Strategy first, speed second | Strong (consensus + guide) | S18, S1 |
| Brief, self-referenced timed practice builds fluency | Strong for struggling students | S1, S21 |
| Time pressure hurts anxious students' performance | Moderate | S19 |
| Timing *causes* anxiety | Not supported by the little direct evidence | S20 vs. S70 |
