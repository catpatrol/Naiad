#!/usr/bin/env python
"""TIER-C17 · Part G · ROWS.md: every one of the 2,017 rows, the reviewer's figure, the builder's, SAME or DIFFERS,
from COMPARISON.json."""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc17_rebuild as D  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc17"


def show(v) -> str:
    return "—" if v is None else (f"[{v[0]}, {v[1]}]" if isinstance(v, list) else v)


def main() -> int:
    C = json.loads((OUT / "COMPARISON.json").read_text())
    rows = C["rows"]
    out = ["# TIER-C17 · THE 2,017 ROWS", "",
           f"{C['line']}, {C['to_the_last_character']} of them to the last character. For each panel: the reviewer's figure, the "
           "builder's, the verdict. An interval is [low, high], 90 %. Every figure without an interval is a count or a description. "
           "All of it is hindsight on sealed tapes.", ""]
    ids = list(dict.fromkeys(k.split(".", 1)[1] for k in D.forms()))
    done = 0
    for title, kind, panels in (("The breakout trade (K rows)", "K", ("17", "30")), ("The book (B rows)", "B", ("17", "30", "5")),
                                ("Size (S rows)", "S", ("HOME",))):
        out += [f"## {title}", "", "| row | " + " | ".join(f"{p}: reviewer | {p}: builder | {p}: verdict" for p in panels) + " |",
                "|---" * (1 + 3 * len(panels)) + "|"]
        for i in (x for x in ids if x[0] == kind):
            cells = []
            for p in panels:
                r = rows[f"{p}.{i}"]
                cells += [show(r["reviewer"]), show(r["mine"]), r["verdict"]]
                done += 1
            out.append(f"| `{i}` | " + " | ".join(cells) + " |")
        out.append("")
    if done != 2017:
        raise SystemExit(f"ROWS.md would hold {done} rows, not 2017")
    (OUT / "ROWS.md").write_text("\n".join(out), encoding="utf-8")
    print(f"ROWS.md: {done} rows, {(OUT / 'ROWS.md').stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
