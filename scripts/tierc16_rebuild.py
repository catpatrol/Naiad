#!/usr/bin/env python
"""TIER-C16 · Part D · THE 306 ROWS, blind.  Verifies the seals, loads the 47 tapes as TIER-C15's rebuild loaded them
(the home five from fwd_20261225, the other 42 from tc13_20261225, the ruler's loader, its canonical funding rule),
holds each against its line of TAPES.txt (HALT on the first that is not the tape meant), and writes the 153 rows of
each panel as text.

    tierc16_rebuild.py [--out FILE]"""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc16_gate as G  # noqa: E402
import tierc16_rules as B  # noqa: E402
import tierc16_toy as T  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc16"
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
PANELS = ("17", "30")


def wait_for_quiet() -> None:
    """No heavy computation from two minutes before a four-hour UTC close to five minutes after it."""
    while True:
        s = time.time() % 14_400
        if 300 <= s < 14_400 - 120:
            return
        time.sleep(5)


def tape_lines() -> list:
    out = []
    for ln in (G.LOOK / "TAPES.txt").read_text().splitlines():
        if ln and not ln.startswith("#"):
            s, p, n, a, z, c, f = ln.split("\t")
            out.append({"symbol": s, "panel": p, "bars": int(n), "first": int(a), "last": int(z), "close": c, "f": f})
    return out


def load(symbol: str):
    snap = "fwd_20261225" if symbol in B.ruler.HOME5 else "tc13_20261225"
    return B.ruler.load_coin(SNAPS / snap, symbol)


def tape_faults(d, line: dict) -> list:
    """What of a tape is not what its line of TAPES.txt says; empty when it is the tape meant."""
    ot = d["open_time"].to_numpy(np.int64)
    got = {"bars": len(d), "first": int(ot[0]), "last": int(ot[-1]), "close": f"{float(d['close'].sum()):.9g}",
           "f": f"{float(d['f'].sum()):.9g}"}
    bad = [k for k in ("bars", "first", "last") if got[k] != line[k]]
    bad += [k for k in ("close", "f") if float(got[k]) != float(line[k])]
    return [f"{line['symbol']}: {k} is {got[k]}, TAPES.txt says {line[k]}" for k in bad]


def panels() -> dict:
    """panel -> [Once], in the order of TAPES.txt.  HALT on a tape that is not the tape meant."""
    lines = tape_lines()
    if len(lines) != 47 or [sum(x["panel"] == p for x in lines) for p in PANELS] != [17, 30]:
        raise SystemExit("HALT: TAPES.txt does not name 17 and 30 tapes")
    out = {p: [] for p in PANELS}
    for ln in lines:
        d = load(ln["symbol"])
        bad = tape_faults(d, ln)
        if bad:
            raise SystemExit("HALT: not the tape meant — " + "; ".join(bad))
        out[ln["panel"]].append(B.Once(d))
    return out


def forms() -> dict:
    """row id -> its form, from ROW_IDS.txt."""
    return dict(ln.split("\t") for ln in (G.LOOK / "ROW_IDS.txt").read_text().splitlines() if ln and not ln.startswith("#"))


def form_faults(rows: dict) -> list:
    """Every key missing, unasked for, or not in the form ROW_IDS.txt gives."""
    f = {f"{p}.{k}": v for p in PANELS for k, v in forms().items()}
    bad = [f"missing key {k}" for k in sorted(set(f) - set(rows))] + [f"key not asked for {k}" for k in sorted(set(rows) - set(f))]
    for k in sorted(set(f) & set(rows)):
        v, form = rows[k], f[k]
        if form == "a whole number":
            ok = isinstance(v, str) and re.fullmatch(r"\d+", v)
        else:
            dec = int(re.search(r"(\d) decimals", form).group(1))
            one = rf"-?\d+\.\d{{{dec}}}|none"
            if form.startswith("two figures"):
                ok = isinstance(v, list) and len(v) == 2 and all(isinstance(x, str) and re.fullmatch(one, x) for x in v)
            else:
                ok = isinstance(v, str) and re.fullmatch(one, v)
        if not ok:
            bad.append(f"{k} is {v!r}, not {form}")
    return bad


def main(argv) -> int:
    dest = Path(argv[argv.index("--out") + 1]) if "--out" in argv else OUT / "REBUILD.json"
    if "--out" not in argv and G.OUT.joinpath("REBUILD.latch").exists():
        raise SystemExit("REFUSED: the latch is written; REBUILD.json does not change after it")
    wait_for_quiet()
    for line in G.check():
        print(line)
    P = panels()
    print("the 47 tapes agree with TAPES.txt: bars, both times, both sums to nine digits")
    rows = {}
    for p in PANELS:
        rows.update({f"{p}.{k}": v for k, v in B.rows_of_panel(P[p]).items()})
    bad = form_faults(rows)
    if bad:
        raise SystemExit("PART D FAILED: " + "; ".join(bad[:10]))
    dest.write_text(T.text_of(rows), encoding="utf-8")
    print(f"{len(rows)} rows written to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
