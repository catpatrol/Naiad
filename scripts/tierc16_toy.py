#!/usr/bin/env python
"""TIER-C16 · Part C · THE TOY.  Writes TOY.json from this tier's own rules and compares it key by key with the open
answers.  A list or a count must be equal exactly; a figure within one unit of its last printed decimal.

    tierc16_toy.py [--out FILE]     exit 0 only if every key is the same"""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc16_rules as B  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc16"
LOOK = ROOT / "_reviewer_box" / "tc16_2026-12-31" / "look"


def toy_tape():
    return pd.read_csv(LOOK / "TOY_TAPE.csv")


def answers() -> dict:
    return json.loads((LOOK / "TOY_ANSWERS.json").read_text())


def compute(rules=B) -> dict:
    o = rules.Once(toy_tape())
    out = rules.lists_of_tape(o)
    out["figures"] = {f"TOY.{k}": v for k, v in rules.rows_of_panel([o]).items()}
    return out


def text_of(doc) -> str:
    """Canonical JSON: sorted keys, one key a line at the first levels; reruns are byte-identical."""
    return json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def same_text(a, b) -> bool:
    """One printed figure against another: whole numbers exactly, decimals within one unit of the last place."""
    if a == b:
        return True
    if not isinstance(a, str) or not isinstance(b, str) or "." not in a or "." not in b:
        return False
    try:
        x, y = Decimal(a), Decimal(b)
    except InvalidOperation:
        return False
    return x.as_tuple().exponent == y.as_tuple().exponent and abs(x - y) <= Decimal(1).scaleb(x.as_tuple().exponent)


def same_row(a, b) -> bool:
    if isinstance(a, list) or isinstance(b, list):
        return isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and all(map(same_text, a, b))
    return same_text(a, b)


def compare(mine: dict, theirs: dict) -> list:
    """[(key, same)] for every key of either, `figures` row by row."""
    out = []
    for k in sorted(set(mine) | set(theirs)):
        if k == "figures":
            continue
        out.append((k, k in mine and k in theirs and mine[k] == theirs[k]))
    fm, ft = mine.get("figures", {}), theirs.get("figures", {})
    for k in sorted(set(fm) | set(ft)):
        out.append((k, k in fm and k in ft and same_row(fm[k], ft[k])))
    return out


def main(argv) -> int:
    dest = Path(argv[argv.index("--out") + 1]) if "--out" in argv else OUT / "TOY.json"
    doc = compute()
    dest.write_text(text_of(doc), encoding="utf-8")
    theirs = answers()
    res = compare(json.loads(text_of(doc)), theirs)
    bad = [k for k, s in res if not s]
    exact = sum(json.dumps(doc["figures"][k]) == json.dumps(theirs["figures"].get(k)) for k in doc["figures"])
    lists = [r for r in res if not r[0].startswith("TOY.")]
    print(f"lists and counts: {sum(s for _, s in lists)} of {len(lists)} equal; "
          f"figures: {sum(s for k, s in res if k.startswith('TOY.'))} of {len(res) - len(lists)} same, "
          f"{exact} of them to the last character")
    for k in bad:
        a = doc["figures"].get(k) if k.startswith("TOY.") else doc.get(k)
        b = theirs["figures"].get(k) if k.startswith("TOY.") else theirs.get(k)
        print(f"DIFFERS {k}: mine {str(a)[:300]} | theirs {str(b)[:300]}")
    print("TOY: GREEN" if not bad else f"TOY: NOT YET, {len(bad)} key(s) differ")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
