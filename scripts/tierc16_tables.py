#!/usr/bin/env python
"""TIER-C16 · the build document's tables, printed from the result files so that no figure is copied by hand.

    tierc16_tables.py toy | rows | words | rules"""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc16_toy as T  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc16"


def cell(v) -> str:
    return "none" if v is None else f"[{v[0]}, {v[1]}]" if isinstance(v, list) else v


def toy() -> list:
    res = T.compare(json.loads((OUT / "TOY.json").read_text()), T.answers())
    lists = [(k, s) for k, s in res if not k.startswith("TOY.")]
    figs = [(k[4:], s) for k, s in res if k.startswith("TOY.")]
    out = [f"Lists and counts, {sum(s for _, s in lists)} of {len(lists)} the same: "
           + " · ".join(f"`{k}`" + ("" if s else " **NOT THE SAME**") for k, s in lists) + "."]
    groups = {}
    for k, s in figs:
        g, leaf = k.rsplit(".", 1)
        groups.setdefault(g, []).append(leaf + ("" if s else " **NOT THE SAME**"))
    by_leaves = {}
    for g, leaves in groups.items():
        by_leaves.setdefault(" ".join(leaves), []).append(g)
    out.append(f"Figures `TOY.<id>`, {sum(s for _, s in figs)} of {len(figs)} the same: "
               + " · ".join(f"{', '.join(g)}: {leaves}" for leaves, g in by_leaves.items()) + ".")
    return out


def rows() -> list:
    c = json.loads((OUT / "COMPARISON.json").read_text())["rows"]
    out = ["| row | 17: his | mine | | 30: his | mine | |", "|---|---|---|---|---|---|---|"]
    for i in sorted({k.split(".", 1)[1] for k in c}):
        a, b = c[f"17.{i}"], c[f"30.{i}"]
        out.append(f"| {i} | " + " | ".join(f"{cell(x['reviewer'])} | {cell(x['mine'])} | {x['verdict'] if x['verdict'] == 'SAME' else '**DIFFERS**'}"
                                            for x in (a, b)) + " |")
    return out


def words() -> list:
    v = json.loads((OUT / "VERDICT.json").read_text())
    out = ["| cell | word | a17 | a30 | s17 | s30 |", "|---|---|---|---|---|---|"]
    return out + [f"| {k} | **{x['word']}** | " + " | ".join(cell(x[i]) for i in ("a17", "a30", "s17", "s30")) + " |" for k, x in v.items()]


def rules() -> list:
    c = json.loads((OUT / "RULES_CHECK.json").read_text())
    out = ["| | the reader, on the program as latched | the second program, on made-up tapes |", "|---|---|---|"]
    two = {x["section"]: x for x in c["twin"]["items"]}
    for x in c["reader"]["items"]:
        out.append(f"| {x['section']} | {x['verdict']} — {x['what_was_checked'].replace('|', '/')}{' ' + x['difference'].replace('|', '/') if x['difference'] else ''} | {two[x['section']]['verdict']} |")
    return out


if __name__ == "__main__":
    print("\n".join({"toy": toy, "rows": rows, "words": words, "rules": rules}[sys.argv[1]]()))
