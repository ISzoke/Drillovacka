# Competitor analysis: math fluency tools

Which apps already help children become fluent in arithmetic, how they work, who can use them for
free, and where Aritmation fits. Written December 2026. Sources are in [sources.md](sources.md) as
`[C1]` etc.

**The lens.** Aritmation is a **help tool for kids, parents and teachers**, focused on **fluency**
(fast, accurate recall and calculation), free, without ads, and funded by donations. So this is not
a market analysis. Prices are listed only to show **who is locked out** (a family without money, a
teacher whose school will not buy a licence). Funding models are listed to show **what keeps a free
tool alive without ads**.

## Summary

1. **Fluency tools are plentiful in English, scarce in Czech and Slovak.** The best-known
   fluency-first products are English-only: XtraMath, Times Tables Rock Stars and NumBots, Reflex,
   Rocket Math, Hit the Button, 1-Minute Maths [C1–C16]. In Czech and Slovak we found no tool
   built around fact fluency. There are broad practice platforms (Umíme to / Vieme to, Matika.in,
   Škola s nadhledem, Khanova škola) and small single-topic apps [C32–C43, C48].
2. **"Free, no ads, for teachers with a whole class" is rare, and getting rarer.** Most fluency
   tools charge per school (TTRS £116.80/yr, NumBots £102.20/yr, Sumdog from £210 per class,
   Reflex on quote) [C8, C9, C13, C19]. Even XtraMath, a nonprofit, now lists a free plan of
   1 account and 3 students, where an older page listed 50 students; a class now costs $80/yr
   [C2, C3]. The truly free ones are either not fluency-focused (Khan Academy, Zearn, Matika.in)
   or have no class features (1-Minute Maths, GCompris) [C16, C25, C44, C48].
3. **The closest Czech competitor is Umíme to (Umíme matiku).** It is research-based (Masaryk
   University's Adaptive Learning group), used by 1,000+ schools, has speed games and class
   multiplayer, and no ads. But it covers every subject, fluency is not its central measure, and
   unlimited practice needs a paid licence (about 31–80 Kč per pupil per year for schools; a family
   licence for families) [C32–C36]. We see it as a **neighbour more than a rival**: a teacher can
   use Umíme for topic practice and Aritmation for daily fluency. Igi used it at home and found
   it too complex for fluency (see [first-hand experience](#first-hand-experience-igi-december-2026)).
4. **Matika.in is the nearest Czech tool in spirit (inspiration, not a template).** It is run by a
   nonprofit association (Matika.in z.s.), funded by donations and sponsors, free, covers grades
   1–9 in ten languages including Slovak, has a parent and teacher login and a print page per
   grade [C48–C50]. It is a broad practice site built on Hejný-style task environments
   (pyramids, snakes, buses), not a fluency tool with speed measurement, and it does have a
   leaderboard, badges and a virtual-pet shop.
5. **ANTON shows a free, ad-free model can reach millions in Europe**, but it has no Czech or Slovak
   and is not fluency-focused [C27, C28].
6. **Aritmation's open spot:** free, ad-free, open-source (GPLv3), fluency-first, in Czech, Slovak
   and English, with something for each audience: practice and voice answers for kids, printable
   sheets for parents, classes and live class games (tug of war, duels, quiz) for teachers. Nobody
   we found combines these.
7. **The main gaps against the best fluency tools** are measurable speed (per-fact time targets and
   a quick check), spaced daily review, a parent progress view, and early-number fluency
   (subitising, bonds to 10). See [what to borrow](#what-to-borrow).
8. **The main risk for a donation-funded tool is running cost.** Voice answers use Azure Speech and
   AI exercises use Gemini, which are both paid per use. Number facts need no AI at all, so most of
   the app can run on cheap procedural generation.

## First-hand experience (Igi, December 2026)

Igi used two Czech tools with their own children:

- **Umíme to** felt like a mess: too many levels and ladders and too many kinds of achievements.
  There was some fluency practice, but it was too complex to use simply. The feature Igi missed
  most was simple: **generate many exercises and print them**.
- **Matika.in** was a bit better. Checked on 17 December 2026 [C46–C50]:
  - Run by **Matika.in z.s.**, a registered nonprofit association (IČ 04929012), since at least
    2015. Funded by **donations** to the association's account, with past support from Raiffeisen
    Bank and Nadace ČEZ (2016). No price, premium tier or ads mentioned.
  - Grades 1–9, 20–50 task types per grade, many of them Hejný environments (pyramids, snakes,
    buses, tiles, stepping), plus word problems and games (against "Matěj", races, mazes).
  - **A print page per grade** ("Tisk úloh") where you choose how many tasks of each type to
    print. This is the feature Igi missed in Umíme.
  - Ten languages: Czech, Slovak, Ukrainian, English, Italian, Hungarian, German, French, Polish,
    Russian.
  - Accounts, a teacher and parent login, badges, a leaderboard ("Žebříček těch nejlepších"), and
    virtual pets bought in a shop on the sister site zlatka.in.
  - No timer or speed measure was visible on the pages we read; it is about practice, not fluency.

  Igi's stance: Matika.in is **inspiration and a reason to do things differently, not something
  to copy**. Useful as proof that a donation-funded Czech nonprofit can run a free practice site
  with printing. Where Aritmation deliberately differs: fluency with measured speed instead of
  broad practice, voice answers, own progress instead of a leaderboard, no virtual shop, live
  class games and open source.

This turns into product rules for Aritmation:

| Rule (Igi) | Aritmation today (`main`, 44044d9) | What it means |
|---|---|---|
| **Only a donate button.** No ads, no paid tiers. | No ads and no paid tiers. No donate button yet. | Add one donate link on adult pages (parent, teacher, footer), never inside a child's practice. |
| **Pupils see their own progress; ranking is not the point.** | A leaderboard page and a by-grade leaderboard exist (`/leaderboard`, `gamification/leaderboard/`), alongside progress pages (`/progress`). | Take the leaderboard out of the main navigation, or make it opt-in per class by the teacher and off by default. Show personal progress instead: "your time on ×7 went from 5.1 s to 2.8 s", facts mastered this week. |
| **Voice input,** so fluency is not limited by typing speed. | Voice answers exist (Azure Speech over a WebSocket). | Keep it as a core feature. Typing speed is a real confound for young children, so a fluency time measured by voice is fairer. Control the per-use cost (see below). |
| **Keep it simple.** | XP, badges, streaks, leaderboards, duels, tug of war, quiz. | Few reward types, one clear progress view. Avoid Umíme-style ladders of levels and many achievement kinds. |
| **Generate many exercises and print them.** | Teacher print takes 3–30 items per section; the parent sheet takes up to 20 items from a task's stored examples. | A procedural fact-sheet generator for any fluency skill: any number of items, several pages, mixed skills, answer key, no login needed. Number facts need no AI, so this is cheap. |

## Comparison

Legend: ✔ yes, ~ partly, ✘ no, ? not verified. "Family cost" and "Teacher cost" mean what a
family or a single teacher with a class pays for full use.

### Fluency-first tools

| Tool (who runs it) | What it drills | Speed model | Adaptive | Kids / parents / teachers | Family cost | Teacher cost | Ads or upsell to kids | CZ / SK | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| **XtraMath** (US nonprofit, since 2007) [C1–C7] | +, −, ×, ÷ facts | Aim to answer in about 3 s | ✔ spaced repetition; fluency score 100 unlocks the next operation | ✔ / ✔ reports / ✔ classes | Free for up to 3 children; Pro $6/yr | Free for 3 students; $80/yr for 50 | ✘ ads; game unlocked only after daily practice | ? (Spanish, French, German, Korean, Japanese and more; Czech not seen) | Vendor claims; 6.2 M students |
| **Times Tables Rock Stars** (Maths Circle, UK) [C8, C10] | × and ÷ to 12×12 | Speed-based play; "Soundcheck" mimics England's Multiplication Tables Check (6 s per item) | ✔ (adjusts every 60 s of play) | ✔ / via school / ✔ | Via school or family plan | £116.80/yr per school | ✘ ads, ✘ in-game purchases, ✘ chat | ✘ | No formal effectiveness study [C10] |
| **NumBots** (Maths Circle, UK) [C9] | Subitising, number bonds, + and − | ? | ? | ✔ / ✔ / ✔ | £7.20/yr | £102.20/yr per school | ✘ | ✘ | ? |
| **Reflex** (ExploreLearning, US) [C12, C13] | +, −, ×, ÷ facts by fact family | Fast-paced decision games | ✔ | ✔ / home licence / ✔ | Paid (home licence) | On quote, minimum 10 seats | ✘ | ✘ | Vendor-cited studies, ESSA claim |
| **Rocket Math** (US) [C14] | +, −, ×, ÷, fractions in small fact sets | Daily 1-minute timed tests | ~ fixed sequence, mastery gate | ✔ / ✔ / ✔ | Paid | Paid | ✘ (sells merchandise) | ✘ | Own research page |
| **Hit the Button** (Topmarks, UK) [C15] | Bonds, tables, doubles and halves, square numbers | Rounds against the clock | ✘ | ✔ / ✘ / ✘ | Web free; app has paid extras | Free web | ? | ✘ | ? |
| **1-Minute Maths** (White Rose, UK) [C16] | +, −, ×, ÷, subitising (87 topics) | One-minute tasks | ✘ | ✔ / ✘ / ✘ | Free | Free (no class view) | ? | ✘ | ? |
| **Mastering Number** (NCETM, UK government-funded) [C17, C18] | Early number facts, Reception–Year 2 | Short daily sessions (classroom programme, not an app) | n/a | teachers | n/a | Free to schools | n/a | ✘ | EEF trial running 2025–26 |
| **Sumdog** (UK) [C19, C20] | Numeracy "Fluency Booster" plus games | Timed games, contests | ✔ | ✔ / ~ / ✔ | ? | From £210 per class per year | Virtual rewards | ✘ | Vendor-run Scotland study |
| **Blitzrechnen** (Klett, DE) [C29, C30] | 10 core "flash calculation" exercises per grade, grades 1–4, with a test and a "Blitzrechen-Pass" for each | Understanding first, then automation; a short daily ritual | ~ levels | ✔ / ✔ / school version | €2.99 per grade | School version | ✘ | ✘ (German) | Concept from PIKAS; app rated 2.4/5 |

### Broad platforms that include fluency practice

| Tool (who runs it) | Fluency coverage | Family cost | Teacher cost | Ads or upsell to kids | CZ / SK | Note |
|---|---|---|---|---|---|---|
| **Umíme matiku / Vieme matiku** (Umíme to s.r.o., Brno, with FI MU) [C32–C37] | Arithmetic in grades 1–9 with "Na rychlost" speed games (Roboti, Střílečka, Příšerky) and class multiplayer | Family licence (paid); content browsable free | 31–80 Kč per pupil per year (school licence) | ✘ ads | ✔ / ✔ (Vieme to) | Strongest local platform; research-based adaptivity |
| **ANTON** (solocode GmbH, Berlin) [C27, C28] | Math grades 1–8 among many subjects | Free; optional ANTON Plus | Free | ✘ ads; Plus offered in-app | ✘ / ✘ | Best example of a free, ad-free European model |
| **Khan Academy / Khanova škola** (US nonprofit; CZ civic association) [C26] | Mastery exercises, not speed | Free | Free | ✘ | ✔ (partly translated) / ~ | Learning, not fluency |
| **Zearn** (US nonprofit) [C25] | Lessons, not a fluency drill | Free (donation-funded) | Free; school accounts on quote | ✘ | ✘ | US curriculum only |
| **Prodigy** (Prodigy Education, Canada) [C21, C22] | Math RPG game, little pure fluency | Free with membership up to $107.40/yr | Free in school | **✔ upsell to children**; 2021 FTC complaint | ✘ | What to avoid |
| **Duolingo Math** (Duolingo) [C23, C24] | Arithmetic to grade 8 inside the Duolingo app | Free with energy limits; Super $12.99/month | ? | **✔ ads** in free tier | ? | Strong habit loop, ad-funded |
| **Matific** (Australia) [C31] | Activities and quizzes | Paid | Paid | ? | ✔ / ✔ | Commercial CZ/SK presence |
| **Škola s nadhledem** (Fraus) [C39] | Practice tied to Fraus textbooks | ? | ? | ? | ✔ / ✘ | Publisher platform |
| **Matika.in** (Matika.in z.s., nonprofit) [C46–C50] | Grades 1–9 practice built on Hejný environments, games, print page per grade; no speed measure seen | Free | Free (teacher and parent login) | ✘ ads seen; virtual-pet shop on sister site; leaderboard and badges | ✔ / ✔ (10 languages) | Inspiration, not a template: shows a donation-funded Czech nonprofit can run a free site. Igi found it better than Umíme |
| **Small CZ app-store apps** (Hravá násobilka, Počítání pro prvňáky, Matika na doma, Školáček EDU) [C40–C43] | One topic or one grade | Free to 249 Kč | ✘ class features | ✘ (no ads or no data collection stated) | ✔ / ✘ | Shows demand; one developer each |

### Free and open-source

| Tool | Fluency coverage | Class features | CZ / SK | Status |
|---|---|---|---|---|
| **GCompris** (KDE, AGPL-3.0) [C44] | Some arithmetic games (table memory, balance, change giving) for ages 2–10 | No class or progress view found | ✔ / ✔ | Active, donation- and volunteer-funded |
| **Tux, of Math Command** (GPL) [C45] | Arcade-style +, −, ×, ÷ and factoring | ✘ | community translations | Last release 2013; JS rewrite 2022 |
| **MatMat** (FI MU research system) [C37] | Adaptive arithmetic for children | ✘ | ✔ / ✘ | Older research system, possibly offline |

## What each audience can get for free today (CZ/SK)

| Audience | Best free option today | What is missing |
|---|---|---|
| **Kid** practising at home | Khanova škola (learning), Umíme browsing (limited), small apps, GCompris | Daily fluency practice in their language that adapts and shows progress |
| **Parent** | Printed worksheets, small apps | A simple view of "which facts my child knows fast, which not", without buying a licence |
| **Teacher** | Umíme trial; free English tools if the class can use English | A free class tool for daily fluency with class games and a per-pupil fact report, in CZ/SK |

## Where Aritmation stands

Checked against `main` (44044d9) and the research in this repo.

**Already there:** practice without login (anonymous sessions), voice answers (Azure Speech over a
WebSocket), per-skill mastery with an accuracy and a fluency part (`be/api/mastery.py`), XP, badges,
streaks and leaderboards, duels, team tug of war and a live class quiz, teacher classrooms with
assignments and printable tests, a parent print sheet (`ParentPrintView`), AI-generated exercises
(Gemini, with a generation quota), Czech, Slovak and English, GPLv3.

**Against Igi's rules:** the leaderboards and the number of reward types go further than wanted,
there is no donate button yet, and printing is capped at 20–30 items from stored examples. See
[first-hand experience](#first-hand-experience-igi-december-2026).

**What nobody else combines:** free and ad-free, in Czech and Slovak, fluency-first, with class
games for teachers and printouts for parents, voice answers, and open source.

## What to borrow

| From | Idea | Why it fits Aritmation | Status in Aritmation |
|---|---|---|---|
| XtraMath, Reflex, TTRS | **Per-fact response time with a target** (XtraMath about 3 s; England's check 6 s) | Fluency has to be measured as speed, not only accuracy | Mastery has a fluency part, but no per-skill target is shown. The tree proposes `fluency_target_s` and two levels: fluent ≤ 6 s, automatic ≤ 3 s |
| XtraMath, Rocket Math | **Short daily session** (5–15 minutes), then stop | Habits beat marathons; matches spacing research (pedagogy 01) | Not a mode yet |
| XtraMath | **Spaced repetition per fact** | Facts are forgotten; review keeps them fast | No forgetting in `mastery.py` (pedagogy 08) |
| XtraMath, Reflex, TTRS Soundcheck | **Quick check**: a 1–2 minute timed check per skill, used for placement and to show progress | Gives kid, parent and teacher one clear number | Missing |
| Reflex, Blitzrechnen | **Fact families and strategy before speed**: practise 7+8, 8+7, 15−8, 15−7 together; drill only facts the child can already derive | Supported by research (pedagogy 02); prevents rote guessing | The tree has `strategy` and `confusable_with`; not used by the app yet |
| Blitzrechnen (PIKAS) | **A short, fixed list of "core automatic skills" per grade**, practised as a short daily ritual, automated only after understanding [C30] | Clear goal for teachers and parents ("by the end of grade 2: these 10"). PIKAS warns that automating too early can feed arithmetic difficulties | `placement.yaml` already says when each fluency skill should be automatic; could be shown as a per-grade checklist |
| NumBots, 1-Minute Maths, Mastering Number | **Early number fluency**: subitising, bonds to 10, doubles | Biggest gap in CZ tools; the base for all later fluency | Bonds to 10 and doubles are in the tree; **subitising is missing** |
| XtraMath | **Reward after practice, not instead of it** (game unlocked when the daily set is done) | Keeps practice the main thing | Duels and tug of war are separate modes |
| TTRS | **Team and class competitions** without chat, ads or purchases | Teachers love them; team format reduces individual pressure | Tug of war is team-based, a good fit |
| XtraMath "Knowledge Commons" | **Open skill graph mapped to curricula as a public good** | Aritmation's skill tree with RVP/ŠVP codes could be the open Czech/Slovak version | `research/skills/skill_tree.yaml` already exists |

## What to avoid

- **Upselling to children.** Prodigy's in-game membership ads drew an FTC complaint [C21, C22].
  Aritmation's donation button should be for adults (the parent and teacher pages), never inside a
  child's practice flow.
- **Ads.** Duolingo's free tier and many app-store drills rely on them [C23]. Igi's rule: no ads.
- **Rank-based pressure.** TTRS has no published effectiveness study [C10]. Our pedagogy research
  finds competition double-edged and timing harmful mainly for anxious children (pedagogy 02, 05).
  Keep leaderboards optional, prefer team play and "beat your own time".
- **Breadth before depth.** Umíme to, ANTON and Matific cover everything. Aritmation wins only by
  being the best at fluency, not by adding subjects.

## Running a free tool: what the free ones live on

| Tool | How it stays free |
|---|---|
| Matika.in | Nonprofit association (z.s.); donations and sponsors (Raiffeisen Bank, Nadace ČEZ) [C49] |
| XtraMath | Nonprofit; earned revenue from Pro plans; never took venture capital [C2, C4] |
| Khan Academy, Zearn | Nonprofits funded by philanthropy and donations; Zearn also sells school accounts [C25, C26] |
| ANTON | Free core; optional ANTON Plus; early EU support [C27, C28] |
| GCompris | Volunteers, donations and supporting memberships under KDE [C44] |
| Mastering Number | Government-funded programme [C17] |

For Aritmation this means: keep fixed costs small (one server), keep variable costs near zero, and
take donations from adults. Concretely:

- **Number facts need no AI.** Generate them procedurally and keep Gemini for word problems and
  teacher requests. Stored AI exercises (PR #17) also cut repeated calls.
- **Voice answers cost money per minute** (Azure Speech). Options: a daily cap per child, the
  browser's own speech recognition where it works (the AI request sheet already uses it), or
  on-device recognition later. Children's voice data is personal data, so any provider choice is
  also a privacy choice.
- **Anonymous practice is a privacy advantage** over tools that need accounts. Keep it.

## Caveats

- Prices and free-plan limits come from vendor pages on one day (December 2026) and change often.
- We did not test the apps hands-on. Speed models and features come from vendor pages and reviews.
- Most effectiveness claims are vendor-run. The only independent evaluation in sight is the EEF
  trial of Mastering Number, which has not reported yet [C18].
- The Czech app-store survey is a sample, not a census. There may be Czech tools that do not show
  up in search.
