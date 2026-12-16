# Math curricula: what's available, and how Aritmation maps to it

Status: draft, 2026-12-16. Sources with links are in [`sources.md`](sources.md).

**Goal (Igi, 2026-12-16): Aritmation is a fluency app, and the skill set must work across CZ, SK, England
and ideally the whole EU.** Czech is the primary curriculum.

- [`cz-vs-england.md`](cz-vs-england.md): Czech vs. England 2028, with evidence on Czech performance and
  the Hejný method.
- [`international-compatibility.md`](international-compatibility.md) and [`placement.yaml`](placement.yaml):
  how the tree fits the EU, USA and East Asia, per-country placement of the core fluency skills, and the
  notation profile.

## Short answer: is there an accessible, detailed definition per country?

| Country | Current official document | Granularity | Codes? | Machine-readable? | Status / dates |
|---|---|---|---|---|---|
| **Slovakia (new)** | ŠVP pre základné vzdelávanie (2023), Matematika a informatika, Príloha – vzdelávacie štandardy | By **cycle** (1.–3., 4.–5., 6.–9. ročník), 3 components × ~5 sub-areas, each with výkonové + obsahové štandardy | **No** | PDF only | Approved 31. 3. 2023, **mandatory from grade 1 in 2026/27**, rolling up |
| **Slovakia (old)** | iŠVP 2015, Matematika ISCED 1 / ISCED 2 (ŠPÚ) | **Per grade** (ročník), tematické celky with content and performance standards | No | PDF | Still used for grades that haven't moved to the new ŠVP |
| **Slovakia (exams)** | NIVaM: Testovanie 5, Testovanie 9 test specifications | 5 tested areas + cognitive levels | No | PDF | Annual |
| **Czechia (new)** | Revised RVP ZV (2025), Matematika a její aplikace | **32 outcomes**: 13 at end of grade 5, 19 at end of grade 9, in 5 strands | **Yes**, e.g. `MAT-MAT-001-ZV5-001` | Web portal (prohlednout.rvp.cz) + PDF. No public API found | Voluntary from 1. 9. 2025, **mandatory 1. 9. 2028** (grades 1 and 6), fully by 2032 |
| **Czechia (old)** | RVP ZV (2007, last amended 2021/2023) | Outcomes per period: end of grade 3, 5 and 9, plus a 2nd-stage curriculum (učivo) list | **Yes**, e.g. `M-3-1-01`, `M-5-1-01`, `M-9-1-01` | PDF | What most schools teach today, until 2028–2032 |
| **Czechia (exams)** | CERMAT Jednotná přijímací zkouška – specifikace požadavků (math) | Topic list with sub-items | Partial | PDF | Annual, relevant for grade 9 |
| **England** | National Curriculum 2014, mathematics programmes of study (KS1–KS4), plus DfE 2020 non-statutory guidance with **ready-to-progress criteria** | **Per year** (Y1–Y6), per key stage for KS3 | RtP criteria have codes, e.g. `3NF-2` | HTML on gov.uk; draft 2028 text on nationalcurriculum.uk | **Draft 2028 curriculum published 30 Nov 2026**, consultation to 7 Feb 2027, final summer 2027, taught from Sept 2028. See [`cz-vs-england.md`](cz-vs-england.md) |
| **USA** | Common Core State Standards for Mathematics (2010), adopted with edits by most states | **Per grade** K–8, high-school conceptual categories, a few hundred standards in clusters | **Yes**, e.g. `3.OA.C.7` | **Yes**: 1EdTech CASE, and the Learning Commons Knowledge Graph (open JSONL/API/MCP) with crosswalks, ~6,000 math learning components and the Coherence Map | Stable |

**Takeaway.**

- **Czechia** has the best *codes* for our purpose. The new RVP is short (32 outcomes), so it's too coarse
  for drill. Our leaves map **many-to-one** onto it, and the per-grade detail has to come from the
  school's ŠVP and textbooks.
- **Slovakia** has the most detailed *content* in the new ŠVP, but no codes and only cycle-level
  placement. We assign our own stable ids (`SK23-C1-CIS-3`), see `sk_svp_2023_mat.yaml`.
- **The US (CCSS)** is the only one with an open, machine-readable graph (standards, prerequisites,
  learning components, misconceptions). That makes it the best "reference spine" for cross-checking
  our prerequisites, even though our users aren't in the US.
- **England** is in transition: the draft 2028 curriculum is out for consultation. Its year-by-year
  statements and explicit fluency goals make it the most useful granularity reference for a fluency app.

## Files here

| File | Content | Provenance |
|---|---|---|
| [`cz_rvp_zv_2025_mat.yaml`](cz_rvp_zv_2025_mat.yaml) | All 32 CZ outcomes with official codes and Czech text, plus our EN paraphrase | Verbatim from prohlednout.rvp.cz |
| [`sk_svp_2023_mat.yaml`](sk_svp_2023_mat.yaml) | SK ŠVP 2023 content sub-areas per cycle with our ids | Condensed from the official PDF annex; ids are ours |
| [`../skills/skill_tree.yaml`](../skills/skill_tree.yaml) | Every leaf skill has `curr.cz`, `curr.sk`, `curr.ccss`, `curr.en` | See verification below |

## Coverage of the current tree (from `validate_tree.py`)

- 94 of 125 content leaves link to at least one CZ RVP 2025 outcome. The remaining leaves are mostly early
  number facts and process skills, which the new RVP only covers through the broad `ZV5-001`.
- 25 of 32 CZ outcomes are covered. The 7 not covered are shape recognition and construction, spatial
  orientation, composing solids, loci and random experiments. None of them fit a typed or spoken numeric
  drill yet.

## Mapping current app skills (production DB) to the new tree

The mapping is stored in each leaf's `legacy:` field. This summary is per grade, as the setup scripts
define it today:

| Grade | Current skill (DB name) | New leaf key(s) |
|---|---|---|
| 1 | Porovnávanie čísel < > = | `num.compare.within_20` |
| 1 | Sčítanie do 10 / Odčítanie do 10 | `add.within_10.add` / `add.within_10.sub` |
| 1 | Sčítanie/Odčítanie do 20 bez prechodu cez desiatku | `add.within_20.no_bridge` |
| 1 | Doplňovanie čísla (7 + ? = 10) | `add.within_10.missing`, `num.place_value.bonds_10` |
| 2 | Sčítanie do 100 bez prechodu cez desiatku | `add.within_100.no_bridge` |
| 2 | Sčítanie do 100 s prechodom; Odčítanie do 100 | `add.within_100.bridge_10` |
| 2 | Doplňovanie do 100 | `add.within_100.complement` |
| 3 | Malá násobilka I / II | `mul.tables.x2_x5_x10`, `mul.tables.x3_x4` / `mul.tables.x6_x8`, `mul.tables.x7_x9` |
| 3 | Malé delenie I / II | `mul.div_facts.easy` / `mul.div_facts.hard` |
| 3 | Doplňovanie násobenia a delenia | `mul.div_facts.missing` |
| 3 | Sčítanie / Odčítanie do 1000 | `add.within_1000.mental` / `add.within_1000.mental_sub` |
| 3 | Prevody jednotiek dĺžky I | `meas.length.convert_basic` |
| 4 | Násobilka do 10×10 | `mul.tables.all` |
| 4 | Násobenie dvojciferným číslom | `mul.extended.written_by_2digit` |
| 4 | Delenie jednociferným číslom | `mul.extended.written_div_by_1digit` |
| 4 | Sčítanie / Odčítanie do 10 000 | `add.written.add` / `add.written.sub` |
| 4 | Prevody jednotiek dĺžky II | `meas.length.convert_all` |
| 5 | Násobenie / Delenie viacmiestnych čísel | `mul.extended.written_by_2digit` / `mul.extended.written_div_by_2digit` |
| 5 | Zaokrúhľovanie čísel | `num.round.to_10_100`, `num.round.large_and_decimal` |
| 5 | Poradie operácií | `mul.order_of_operations.basic`, `.brackets` |
| 5 | Prevody času | `meas.time.convert` |
| 6 | Prirodzene cisla do milionov | `num.place_value.large`, `num.compare.large` |
| 6 | Delitelnost a prvocisla; Rozklad na prvocinitele; NSD; NSN | `num.divisibility.*` |
| 6 | Desatinne cisla | `frac.decimal.place_value`, `.add_sub`, `.mul_div` |
| 6 | Zlomky + a − / Zlomky * a : | `frac.fraction.add_sub_like`, `.add_sub_unlike` / `.multiply`, `.divide` |
| 7 | Pomery; Priama / Nepriama umernost | `alg.ratio.ratio`, `.direct`, `.inverse` |
| 7 | Zlomky – pokrocile operacie | `frac.fraction.add_sub_unlike`, `.mixed_ops` |
| 7 | Plosne, kubicke a litrove prevody | `meas.area_volume_units.area`, `.volume` |
| 7 | Jednoducha praca s neznamou | `alg.equation.one_step` |
| 8 | Rovnice | `alg.equation.two_step`, `.linear_both_sides` |
| 8 | Mocniny a odmocniny | `pow.square`, `pow.square_root` |
| 8 | Percenta | `frac.percent.of_quantity`, `.find_base_rate` |
| 8 | Pytagorova veta | `geo.pythagoras.*` |
| 9 | Testovanie 9 – Priklady / Slovne ulohy | *collections* → tasks whose examples carry real leaves |

## Verification still needed

- **CZ codes:** verbatim, no action needed.
- **SK ids:** ours. Re-check the sub-area wording against the PDF annex when the curriculum loader is
  built, and add the výkonové štandardy text if teachers want it shown.
- **CCSS codes** were assigned from domain knowledge. Verify them automatically against the Learning
  Commons Knowledge Graph (`academic-standards` dataset, open licence) before showing them to users.
  That dataset also gives the Coherence Map edges, which we can use to cross-check our `prereq` edges.
- **England** refs are year plus ready-to-progress code where known. Verify them against the DfE 2020
  guidance, and expect to redo them when the 2028 curriculum is published.
- **Old RVP ZV codes (`M-5-1-01` …)** and **iŠVP 2015 per-grade topics** aren't loaded yet. They matter
  because they're what most classrooms use until 2028 (CZ) and for older grades (SK). That's a
  sensible next step if teachers ask for "which grade is this in *my* school".
