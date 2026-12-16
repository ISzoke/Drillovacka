#!/usr/bin/env python3
"""Validate research/skills/skill_tree.yaml and print a short summary.

Checks: unique keys, key prefix matches parent, all prereqs exist and are leaves,
prerequisite graph is acyclic, every node has sk/cs/en names, every CZ code exists
in the curriculum file, every SK id exists in the SK curriculum file, and lists
legacy DB skill names that are not mapped yet.

Usage:  python3 research/skills/validate_tree.py
Needs:  PyYAML (already a transitive dependency in most Python setups; pip install pyyaml)
"""
import pathlib
import re
import sys

import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CMD_DIR = ROOT / "be" / "api" / "management" / "commands"


def walk(nodes, parent=None, out=None):
    out = [] if out is None else out
    for n in nodes:
        n["_parent"] = parent
        out.append(n)
        walk(n.get("children", []), n, out)
    return out


def legacy_names():
    names = set()
    for f in sorted(CMD_DIR.glob("setup_grade*_skills.py")):
        names.update(re.findall(r'"name":\s*"([^"]+)"', f.read_text(encoding="utf-8")))
    return names


def main():
    tree = yaml.safe_load((HERE / "skill_tree.yaml").read_text(encoding="utf-8"))
    cz = yaml.safe_load((ROOT / "research/curriculum/cz_rvp_zv_2025_mat.yaml").read_text(encoding="utf-8"))
    sk = yaml.safe_load((ROOT / "research/curriculum/sk_svp_2023_mat.yaml").read_text(encoding="utf-8"))
    cz_codes = {o["code"] for o in cz["outcomes"]}
    sk_ids = {i["id"] for i in sk["items"]}

    nodes = walk(tree["roots"])
    errors = []
    by_key = {}
    for n in nodes:
        k = n.get("key")
        if not k:
            errors.append(f"node without key: {n}")
            continue
        if k in by_key:
            errors.append(f"duplicate key {k}")
        by_key[k] = n
        p = n["_parent"]
        if p and not k.startswith(p["key"] + "."):
            errors.append(f"{k}: key must start with parent key {p['key']}.")
        for lang in ("sk", "cs", "en"):
            if not n.get("name", {}).get(lang):
                errors.append(f"{k}: missing name.{lang}")
        kind = n.get("kind")
        if kind == "skill" and n.get("children"):
            errors.append(f"{k}: a skill (leaf) cannot have children")
        if kind != "skill" and not n.get("children"):
            errors.append(f"{k}: {kind} without children")
        for code in n.get("curr", {}).get("cz", []):
            if code not in cz_codes:
                errors.append(f"{k}: unknown CZ code {code}")
        for sid in n.get("curr", {}).get("sk", []):
            if sid not in sk_ids:
                errors.append(f"{k}: unknown SK id {sid}")

    leaves = {k for k, n in by_key.items() if n.get("kind") == "skill"}
    for k in leaves:
        for p in by_key[k].get("prereq", []) or []:
            if p not in by_key:
                errors.append(f"{k}: prereq {p} does not exist")
            elif p not in leaves:
                errors.append(f"{k}: prereq {p} is not a leaf skill")

    # cycle check (DFS)
    state = {}

    def visit(k, stack):
        if state.get(k) == 1:
            errors.append("prereq cycle: " + " -> ".join(stack + [k]))
            return
        if state.get(k) == 2:
            return
        state[k] = 1
        for p in by_key.get(k, {}).get("prereq", []) or []:
            if p in by_key:
                visit(p, stack + [k])
        state[k] = 2

    for k in leaves:
        visit(k, [])

    regions_ok = {"cz", "sk", "en", "us", "sg", "jp", "cn", "kr", "de", "fr", "pl"}
    for k, n in by_key.items():
        for r in n.get("regions", []) or []:
            if r not in regions_ok:
                errors.append(f"{k}: unknown region {r}")
    placement_file = ROOT / "research/curriculum/placement.yaml"
    if placement_file.exists():
        placement = yaml.safe_load(placement_file.read_text(encoding="utf-8")).get("placement", {})
        for k in placement:
            if k not in leaves:
                errors.append(f"placement.yaml: {k} is not a leaf skill")
        print(f"leaves with per-country placement: {len(placement)}")

    mapped = set(tree.get("legacy_collections", []))
    for n in nodes:
        mapped.update(n.get("legacy", []) or [])
    unmapped = sorted(legacy_names() - mapped)

    content_leaves = [k for k in leaves if not k.startswith("proc.")]
    with_cz = [k for k in content_leaves if by_key[k].get("curr", {}).get("cz")]
    used_cz = {c for k in leaves for c in by_key[k].get("curr", {}).get("cz", [])}
    print(f"nodes: {len(nodes)}  leaf skills: {len(leaves)} (content {len(content_leaves)}, process {len(leaves) - len(content_leaves)})")
    print(f"content leaves with a CZ RVP 2025 ref: {len(with_cz)}/{len(content_leaves)}")
    print(f"CZ RVP 2025 outcomes covered: {len(used_cz)}/{len(cz_codes)}; not covered: {sorted(cz_codes - used_cz)}")
    print(f"legacy DB skill names not mapped: {unmapped}")
    if errors:
        print("\nERRORS:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
