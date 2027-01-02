#!/usr/bin/env python
"""TIER-C17 · Part E · THE COMPARISON.  Refuses to run before the latch, or if a latched file changed.  Asserts the
sha256 of the reviewer's answers, compares the 2,017 rows (a figure within one unit of its last printed decimal, a
count and a symbol exactly) and writes COMPARISON.json.  The causes of the rows that differ are in CAUSES, found by
hand and written beside the row; REBUILD.json is never changed."""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc17_latch as LT  # noqa: E402
import tierc17_toy as T  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc17"
AFTER = ROOT / "_reviewer_box" / "tc17_2027-01-02" / "after_the_latch"
REVIEWER_SHA = "894d7a06a97ede09ffbedd441898b6c63f806a8c8fee0e4ffc3ff86282761422"

# row id -> {"cause": …, "whose": …, "corrected": …}; only rows that differ
CAUSES: dict = {}


def reviewer() -> dict:
    if not LT.LATCH.exists():
        raise SystemExit("REFUSED: no latch; the reviewer's answers are not opened before it")
    bad = LT.broken()
    if bad:
        raise SystemExit(f"REFUSED: latched files changed: {bad}")
    b = (AFTER / "REVIEWER_TC17.json").read_bytes()
    if hashlib.sha256(b).hexdigest() != REVIEWER_SHA:
        print(f"found sha256 {hashlib.sha256(b).hexdigest()}")
        raise SystemExit("HALT: the reviewer's answers are not the ones sealed")
    return json.loads(b)


def main() -> int:
    his, mine = reviewer(), json.loads((OUT / "REBUILD.json").read_text())
    rows = {}
    for k in sorted(set(mine) | set(his)):
        a, b = mine.get(k), his.get(k)
        same = a is not None and b is not None and T.same_row(a, b)
        rows[k] = {"mine": a, "reviewer": b, "verdict": "SAME" if same else "DIFFERS", "to_the_last_character": a == b}
        if not same:
            rows[k].update(CAUSES.get(k, {}))
    n = sum(r["verdict"] == "SAME" for r in rows.values())
    doc = {"what": "TIER-C17 · Part E · the reviewer's 2,017 rows against the rebuild's", "line": f"REBUILD: {n} of 2017 SAME",
           "reviewer_sha256": REVIEWER_SHA, "to_the_last_character": sum(r["to_the_last_character"] for r in rows.values()),
           "rows": rows}
    (OUT / "COMPARISON.json").write_text(T.text_of(doc), encoding="utf-8")
    print(doc["line"], f"· {doc['to_the_last_character']} to the last character · keys in one only: {len(set(mine) ^ set(his))}")
    for k, r in rows.items():
        if r["verdict"] == "DIFFERS":
            print(f"DIFFERS {k}: mine {r['mine']} | reviewer {r['reviewer']} | {r.get('cause', 'CAUSE NOT YET FOUND')}")
        elif not r["to_the_last_character"]:
            print(f"within one unit {k}: mine {r['mine']} | reviewer {r['reviewer']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
