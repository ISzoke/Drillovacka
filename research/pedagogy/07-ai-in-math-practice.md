# 7. Generative AI in math practice

The research here is young and moving fast. Treat every number as provisional.

## 7.1 AI as an answer machine harms learning

The best evidence so far is a field RCT with about 1,000 high-school students in Turkey [S48]:
- **GPT Base** (a ChatGPT-like interface) improved scores during practice by 48 %, but when
  access was removed, those students scored **17 % worse** on the exam than students who
  never had it. Students used it to get answers.
- **GPT Tutor** (prompted to give hints, not answers, and given the correct solutions)
  improved practice scores by 127 % and largely avoided the harm on the exam.

The lesson matches the cognitive science in [01](01-practice-science.md): anything that
removes the retrieval effort removes the learning.

## 7.2 AI as support for human tutors

In an RCT with 900 tutors and 1,800 K-12 students, an AI that suggested to tutors how to
respond (hints, questions) raised the share of students mastering topics by about
4 percentage points overall and 9 points for students of lower-rated tutors [S66].
AI that improves the *quality of guidance* without giving answers looks promising.

## 7.3 AI for generating exercises

Aritmation already uses AI to generate exercises (`be/api/generators/`). Generation offline
or ahead of time carries none of the "answer machine" risk above, because the student never
talks to the model. The risks are about **quality**:
- Language models make arithmetic and reasoning mistakes, so generated answers must be
  checked independently (compute the answer with code, or check that it satisfies the
  equation), not trusted.
- Generated word problems can be ambiguous, culturally odd, or at the wrong reading level
  for the grade.
- Difficulty claimed by the generator ("grade 3, medium") is a guess until real student data
  exists.

**Storing generated exercises (Igi's first request) is also the right thing pedagogically.**
A stored item bank allows:
1. **Item statistics**: success rate and median time per item from real answers. This gives
   real difficulty (Elo/IRT, see [04](04-mastery-and-adaptivity.md)) and flags broken items
   (e.g. very low success with one popular wrong answer often means the key is wrong).
2. **Spaced review** of the *same skill with different items*, which needs a pool of
   equivalent items per skill.
3. **Review and curation** by teachers before items are widely used.
4. **De-duplication**: canonical form of the problem (e.g. normalised expression + numbers)
   so that the same exercise is not stored twice.
5. Lower cost and latency than calling the model each time.

## 7.4 Recommendations

| Use | Recommendation |
|---|---|
| Generating exercises | Yes. Store every generated item with its skill tags, grade, generator prompt/version, and a machine-verified answer. Reuse before generating new ones. |
| Verifying answers | Always with deterministic code (or by solving with a CAS), never by trusting the model. |
| Hints and explanations after errors | Possible later, but only in "tutor" mode: hints that do not reveal the answer, grounded in the stored correct solution [S48]. |
| Free chat with an AI during practice | Avoid. This is the condition that harmed exam performance [S48]. |
| Teacher-facing insights | Low risk and useful (Aritmation already has `student_insight_generator.py`). Keep them grounded in actual data. |
