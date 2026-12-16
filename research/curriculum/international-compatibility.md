# International compatibility of the skill tree (Europe, USA, Asia)

Status: research note, 2026-12-16. Machine-readable placement: [`placement.yaml`](placement.yaml).
Sources: [`sources.md`](sources.md), section "International compatibility".

**Product goal (Igi, 2026-12-16): Aritmation is about fluency.** The skill set has to work across
CZ, SK, England and ideally the whole EU. This note checks how far it also fits the USA and East Asia.

## Short answer

- **The fluency core is universal.** Every system we checked (CZ, SK, England, Germany, US Common Core,
  Singapore, Japan, China) drills the same things:
  - number bonds and add/subtract facts to 20
  - mental add/subtract to 100
  - the times tables and division facts
  - written algorithms
  - fraction, decimal and percent operations
  - integer operations and simple equations

  All of these already exist as leaves in [`skill_tree.yaml`](../skills/skill_tree.yaml). Only 4 small
  leaves were missing; they're now added.
- **What differs is *when*, *how far* and *how it's written*, not *what*.**
  1. **Timing.** East Asia expects fact fluency about **one year earlier** than Czechia (all tables by
     the end of grade 2 in Japan and China, grade 3 in CZ, the US and Singapore, grade 4 in Lower Saxony).
     England's year numbers are shifted by one against everyone else.
  2. **Range.** Tables go to **9×9** in Japan and China, **10×10** in CZ/SK/DE/US/SG, and **12×12** in
     England.
  3. **Notation.** Decimal comma vs point, `·` vs `×`, `:` vs `÷`, thousands separator, layout of
     written algorithms, and US customary units.
- **USA: very high compatibility.** Grade numbering matches CZ by age. Common Core has an explicit
  "required fluencies" list that maps one-to-one onto our add/mul leaves, and it's the only curriculum
  with an open machine-readable graph. Fractions and decimals come about 1–2 years earlier than in CZ.
- **Asia: high compatibility for content, stricter on speed and timing.** China even states speed
  targets (about 8–10 table facts per minute by the end of grade 2). Singapore, Japan and China put
  algebra and negative numbers *later* or at the same age as CZ, so the upper part of the tree fits as is.
- **Design consequence.** Keep skills country-neutral. Model "country" as a **profile**: placement by
  age, notation and number format, and a few region-only leaves. Never as separate skills.

## 1. Why the tree travels well

- Leaves are defined by **operation × number range × difficulty variant** (`add.within_20.bridge_10.sub`,
  `mul.tables.x7_x9`, `frac.fraction.add_sub_unlike`). That's the same unit every curriculum uses when
  it talks about fluency.
- Keys are language-neutral, with names in sk/cs/en. Adding de/fr/pl/ja is just more name columns.
- Grade is **not** part of a skill's identity. `grades` in the tree is only the typical Czech grade.
  Other countries go in [`placement.yaml`](placement.yaml).

## 2. Country by country

### USA (Common Core State Standards, still the basis in most states)

| Common Core "required fluency" | Our leaf |
|---|---|
| K: add/subtract within 5 | `add.within_10.*` (subset) |
| 1: add/subtract within 10 (1.OA.C.6) | `add.within_10.add`, `.sub` |
| 2: add/subtract within 20 from memory (2.OA.B.2), within 100 (2.NBT.B.5) | `add.within_20.*`, `add.within_100.*` |
| 3: multiply/divide within 100 from memory (3.OA.C.7), add/subtract within 1000 (3.NBT.A.2) | `mul.tables.*`, `mul.div_facts.*`, `add.within_1000.*` |
| 4: add/subtract within 1,000,000, standard algorithm (4.NBT.B.4) | `add.written.*` |
| 5: multi-digit multiplication (5.NBT.B.5) | `mul.extended.written_by_2digit` |
| 6: multi-digit division (6.NS.B.2), decimal operations (6.NS.B.3) | `mul.extended.written_div_by_2digit`, `frac.decimal.*` |
| 7: solve px + q = r, p(x + q) = r (7.EE.B.4a) | `alg.equation.two_step` |
| 8: simple 2×2 systems by inspection | `alg.equation.system` |

Compatibility is very high. The differences:

- US customary units. Added as the region-only leaf `meas.customary.convert`.
- Notation: decimal point, `×` and `÷`, comma thousands separator.
- Fractions come earlier: unlike denominators in grade 5, versus grade 6–7 in CZ.
- The standard written algorithm comes later (grade 4 vs CZ grade 3).
- Some states replaced Common Core with their own standards (e.g. Florida B.E.S.T., Texas TEKS), but
  the fluency sequence is very similar.
- The Learning Commons knowledge graph lets us verify every `ccss` code and prerequisite edge
  automatically.

### Singapore (MOE Primary Mathematics Syllabus 2021)

- The arithmetic order is the same as ours, a little earlier:
  - algorithms within 100 in P1
  - tables 2/3/4/5/10 in P2 and 6/7/8/9 in P3, with "mental calculation within the multiplication
    tables"
  - unlike fractions in P4
  - decimals to 3 places in P4
  - percent in P5
  - fraction division, ratio and simple linear equations in P6
- **No negative numbers in primary.**
- Strong emphasis on word problems with the **bar model**. Our `prob.*` structure leaves (part–whole,
  compare, equal groups) are exactly the schemas the bar model teaches.
- No timed targets in the syllabus. It says automaticity matters alongside understanding.

### Japan (Course of Study; 2008 teaching guide, 2017 revision keeps the arithmetic order)

- Facts are early: adding and subtracting with carrying in grade 1, and the **ku-ku (9×9) table in
  grade 2**. Division by 1-digit numbers comes in grade 3, and 3-digit × 2-digit also in grade 3.
- Decimals are introduced in grade 3. Like fractions in grade 4, unlike fractions in grade 5, percent
  in grade 5, and fraction × and ÷ in grade 6.
- Letters (simple algebra) in grade 6. **Negative numbers only from grade 7** (junior high).
- The soroban (abacus) is taught in grades 3–4. That's a tool, not a separate skill for us.
- The philosophy is "understanding first, then repeated practice to firmly establish calculation" in
  grades 1–4. That's compatible with fluency built through strategies.

### China (2022 compulsory-education standard; secondary source, not yet verified)

- The 9×9 table (口诀) in **grade 2**, with written multi-digit methods in grades 3–4.
- **Explicit speed targets** (oral calculation):
  - add/sub within 20 at about 8–10 items per minute by the end of grade 1 (schools often aim for 12–15)
  - table facts at 8–10 per minute by the end of grade 2
  - later, the same rates for decimals and fractions
- Linear equations and systems in grade 7.

### South Korea

- Only coarse data was available. Multiplication runs over grades 1–4, fraction and decimal operations
  in grades 5–6, and integers and equations in grades 7–9. That's the same sequence as Japan. No
  changes to the tree are needed.

### Europe

- **There's no EU curriculum.** Each country (and in Germany each Land) sets its own. The arithmetic
  core is shared. Timing varies by about ±1 year, and notation is mostly "continental": decimal comma,
  `·` or `:`, space or dot as thousands separator.
- **Germany (Lower Saxony 2024 draft).**
  - Small addition table to 20 "retrievable from memory" by the end of class 2. Core multiplication
    facts (×1, 2, 5, 10, squares) by the end of class 2. **All tables by the end of class 4.**
  - Written add/sub/mul required by the end of class 4. No fractions or decimals in primary.
  - German didactics (PIKAS/DZLM) builds automaticity from *core tasks* and *derived facts*
    (7·6 = 5·6 + 2·6). That's exactly our `strategy` field, plus the new `mul.tables.doubles_halves` leaf.
- **France.** New cycle 2 programmes (CP–CE2) apply from September 2025. They put strong weight on
  "automatismes" and mental calculation. Details not yet checked.
- **England** is covered in [`cz-vs-england.md`](cz-vs-england.md). Tables to 12×12 by Y4, checked
  nationally at 6 s per item. Added as the region-only leaf `mul.tables.x11_x12`.

## 3. Milestones by age (when fluency is expected)

Ages are at the end of the school year: grade N ends at about age N+6, and England's Year N at about
age N+5.

| Milestone | CZ | England | USA | Singapore | Japan | China | Germany (NDS) |
|---|---|---|---|---|---|---|---|
| Add/sub facts to 20 | 8 | 8 | 8 | 7 | 7 | 7 | 8 |
| All times tables | 9 (10×10) | 9 (12×12) | 9 | 9 | **8** (9×9) | **8** (9×9) | 10 |
| Long division (2-digit divisor) | 11 | 11 | 12 | – | 10 | 10 | ~11 |
| Unlike fractions ± | 13 | 11 | 11 | 10 | 11 | ~11 | ~12 |
| Decimals ± | 12 | 10 | 12 | 10 | 10 | ~10 | ~12 |
| Percent of a quantity | 13 | 11 | 12 | 11 | 11 | ~12 | ~13 |
| Two-step linear equation | 14 | 13 | 13 | 12 | 13 | 13 | ~13 |

Read: CZ is roughly on par with England, the US and Germany for whole-number facts. It's **later than
England and East Asia for fractions, decimals and percent** (by 1–3 years), and on par with the US and
Germany for decimals. East Asia is about a year ahead on facts.
The full per-leaf table, with estimates marked `~`, is in [`placement.yaml`](placement.yaml).

## 4. Notation and format profile (needed for a multi-country fluency app)

| | CZ, SK | DE | FR, PL | England | USA | SG, JP, CN, KR |
|---|---|---|---|---|---|---|
| Decimal separator | comma | comma | comma | point | point | point |
| Multiplication sign | `·` | `·` | `×` | `×` | `×` | `×` |
| Division sign | `:` | `:` | `:` | `÷` | `÷` | `÷` |
| Thousands separator | space | dot (or space) | space | comma | comma | comma |
| Times-table range | 10×10 | 10×10 | 10×10 | 12×12 | 10×10 | 9×9 (SG 10×10) |
| Units | metric | metric | metric | metric | **customary** + metric | metric |
| Written subtraction | decomposition | school chooses (incl. complementary method) | equal addition common | decomposition | decomposition | decomposition |
| Long division layout | `a : b = c` with remainders below | similar to CZ | "potence" | "bus stop" | bracket | bracket |

Some cells are from general knowledge rather than the cited documents. Check them before any UI uses
them. Number words also differ for **spoken answers** (German "einundzwanzig" says units before tens),
which matters for Aritmation's speech input.

Proposal: a `CountryProfile` (code, decimal separator, operator glyphs, thousands separator, table
range, unit system, written-method variants, placement table). It drives:

- display of generated examples
- the **answer parser**, which should accept both separators whatever the profile
- which region-only leaves appear (`regions` field)
- the "grade" shown to the pupil (from `placement.yaml`)

## 5. Fluency targets compared with national benchmarks

| Source | Speed expectation for facts |
|---|---|
| England MTC (end of Y4) | 6 s per item, 25 items, tables to 12×12 |
| China (end of grades 1–2) | 8–10 items per minute (about 6–7.5 s per item, written) |
| US, Germany, Singapore, Japan | "from memory" or "automatised", no timing |
| Our tree (`fluency_target_s`) | 3–4 s per fact |

Recommendation: show **two levels** per fact leaf, **"fluent" at ≤ 6 s**, the international benchmark,
and **"automatic" at ≤ 3 s**, the retrieval research and our current target. This keeps us comparable
with England and China, and it gives strong pupils a further goal.

## 6. Changes made to the tree in this step

- `regions` field added (validated). Omitted means universal.
- New leaves:
  - `mul.tables.doubles_halves` (universal; England Y2, German core tasks)
  - `mul.tables.x11_x12` (region `en`)
  - `frac.percent.equivalents` (universal fluency item: 1/2 = 0.5 = 50 %)
  - `meas.customary.convert` (region `us`)
- `placement.yaml` added for 37 core fluency leaves × 7 countries. The validator checks that its keys
  exist.

## 7. Caveats

- China comes from one secondary source and needs checking against the 2022 standard. Korea is coarse.
  France isn't checked yet. Japan is from the 2008 guide (the arithmetic order didn't change in 2017).
- Germany is one Land (Lower Saxony). Other Länder differ by up to a year.
- Czech placement is the typical textbook sequence, not a statutory requirement.
