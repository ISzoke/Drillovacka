# Research

Background research for Aritmation, a math **fluency** app for primary and lower-secondary pupils.
Czech curriculum first, with a skill set meant to work across CZ, SK, England and the EU. Learning
features may come later. Each folder has its own README and `sources.md` with links.

| Folder | What it answers | Key files |
|---|---|---|
| [`skills/`](skills/README.md) | Which math skills and sub-skills exist, how fine to split them, how to tag each exercise and track mastery | [`skill_tree.yaml`](skills/skill_tree.yaml) (machine-readable tree, 140 leaf skills), [`data-model.md`](skills/data-model.md) (DB proposal and migration), `validate_tree.py` |
| [`curriculum/`](curriculum/README.md) | Which official curricula exist (CZ is the focus; England, US Common Core and parked SK for reference), how our skills map to them, a deep CZ vs. England 2028 comparison ([`cz-vs-england.md`](curriculum/cz-vs-england.md)), and compatibility with the EU, USA and Asia including per-country placement of fluency skills ([`international-compatibility.md`](curriculum/international-compatibility.md), [`placement.yaml`](curriculum/placement.yaml)) | [`cz_rvp_zv_2025_mat.yaml`](curriculum/cz_rvp_zv_2025_mat.yaml) (all 32 CZ outcomes with codes), [`sk_svp_2023_mat.yaml`](curriculum/sk_svp_2023_mat.yaml) |
| [`competition/`](competition/README.md) | Which apps already train arithmetic fluency (XtraMath, Times Tables Rock Stars, Reflex, Umíme to, ANTON, open-source tools…), who can use them for free, and where a free, ad-free CZ/SK/EN fluency tool fits | comparison tables, what to borrow, what to avoid, how free tools fund themselves |
| [`pedagogy/`](pedagogy/) | State of the art in math pedagogy and what it implies for a drill app (spacing, interleaving, retrieval, feedback, timed practice, motivation) | see its README (separate PR) |

## Conventions

- Markdown for analysis, YAML for anything code will read later.
- Every claim that comes from outside links to a source in the folder's `sources.md`.
- Skill `key`s in `skills/skill_tree.yaml` are stable identifiers. Rename names freely, never keys.
- Run `python3 research/skills/validate_tree.py` after editing the tree.
