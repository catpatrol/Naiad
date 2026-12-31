#!/usr/bin/env python
"""TIER-C16 · Part F · THE SIX WORDS, from the rebuild's own latched rows, by the contract's rule and nothing else."""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc16_latch as LT  # noqa: E402
import tierc16_toy as T  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc16"


def word(a17, a30, s17, s30) -> str:
    """Intervals as [low, high] of numbers.  EARNS and STRUCK cannot both hold: each needs what the other forbids."""
    if a17[0] > 0 and a30[0] > 0 and s17[1] >= 0 and s30[1] >= 0:
        return "EARNS A PAPER BOOK"
    if s17[1] < 0 or s30[1] < 0 or (a17[1] < 0 and a30[1] < 0):
        return "STRUCK"
    return "NOT SHOWN"


def main() -> int:
    if LT.broken():
        raise SystemExit("REFUSED: a latched file changed")
    R = json.loads((OUT / "REBUILD.json").read_text())
    out = {}
    for b in ("BREAK", "RUN"):
        for a in ("S", "P", "PG"):
            iv = {"a17": R[f"17.C.{b}.{a}.add_minus_base_perbar"], "a30": R[f"30.C.{b}.{a}.add_minus_base_perbar"],
                  "s17": R[f"17.C.{b}.{a}.pyr_minus_base"], "s30": R[f"30.C.{b}.{a}.pyr_minus_base"]}
            n = {k: [float(x) if x != "none" else float("nan") for x in v] for k, v in iv.items()}
            out[f"{b}·{a}"] = {"word": word(**n), **iv}
    (OUT / "VERDICT.json").write_text(T.text_of(out), encoding="utf-8")
    for k, v in out.items():
        print(f"{k}: {v['word']}  a17 {v['a17']} a30 {v['a30']} s17 {v['s17']} s30 {v['s30']}")
    print(" · ".join(f"{k} {v['word']}" for k, v in out.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
