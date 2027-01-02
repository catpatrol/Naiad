#!/usr/bin/env python
"""TIER-C17 · Part D · THE 2,017 ROWS, blind.  Refuses to start before the toy is GREEN.  Verifies the seals, loads the
47 tapes as TIER-C16's rebuild loaded them (the home five from fwd_20261225, the other 42 from tc13_20261225, the
ruler's loader, its canonical funding rule), holds each against its line of TAPES.txt (HALT on the first that is not
the tape meant), and writes every row as text.  The work is six jobs that do not depend on each other, shared by three
worker processes (the contract allows four at once); the rows are merged and sorted, so a rerun is byte-identical.

    tierc17_rebuild.py [--out FILE]"""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc17_gate as G  # noqa: E402
import tierc17_rules as B  # noqa: E402
import tierc17_toy as T  # noqa: E402

OUT = G.OUT
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"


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


def hold_the_tapes() -> None:
    """HALT unless the 47 tapes are the tapes meant, in the order meant."""
    lines = tape_lines()
    if len(lines) != 47 or [x["panel"] for x in lines] != ["17"] * 17 + ["30"] * 30 or \
            [x["symbol"] for x in lines[:5]] != list(B.ruler.HOME5):
        raise SystemExit("HALT: TAPES.txt does not name 17 and 30 tapes, the home five first")
    for ln in lines:
        bad = tape_faults(load(ln["symbol"]), ln)
        if bad:
            raise SystemExit("HALT: not the tape meant — " + "; ".join(bad))


SLICES = {"17": slice(0, 17), "30": slice(17, 47), "5": slice(0, 5), "HOME": slice(0, 5)}
JOBS = (("30", "B"), ("17", "B"), ("30", "K"), ("17", "K"), ("5", "B"), ("HOME", "S"))
WORKERS = 3


def tapes_of(panel: str) -> tuple:
    """(the panel's tapes in the order of TAPES.txt, the lead tape: the first line's, for every panel)."""
    lines = tape_lines()
    lead = B.Tape(load(lines[0]["symbol"]), lines[0]["symbol"])
    mine = lines[SLICES[panel]]
    return [lead if x["symbol"] == lead.name else B.Tape(load(x["symbol"]), x["symbol"]) for x in mine], lead


def job(panel: str, kind: str) -> dict:
    t, lead = tapes_of(panel)
    rows = B.size_rows(t) if kind == "S" else (B.rows_K if kind == "K" else B.rows_B)(B.Panel(t, lead))
    return {f"{panel}.{k}": v for k, v in rows.items()}


def forms() -> dict:
    """row key -> its form, from ROW_IDS.txt: K and B on 17 and 30, B on 5, S on HOME (S.<TAPE> once a tape)."""
    ids = dict(ln.split("\t") for ln in (G.LOOK / "ROW_IDS.txt").read_text().splitlines() if ln and not ln.startswith("#"))
    home = [x["symbol"] for x in tape_lines()[:5]]
    out = {}
    for k, v in ids.items():
        if k[0] == "K":
            out.update({f"{p}.{k}": v for p in ("17", "30")})
        elif k[0] == "B":
            out.update({f"{p}.{k}": v for p in ("17", "30", "5")})
        elif "<TAPE>" in k:
            out.update({f"HOME.{k.replace('<TAPE>', s)}": v for s in home})
        else:
            out[f"HOME.{k}"] = v
    return out


def form_faults(rows: dict) -> list:
    """Every key missing, unasked for, or not in the form ROW_IDS.txt gives."""
    f, names = forms(), {x["symbol"] for x in tape_lines()}
    bad = [f"missing key {k}" for k in sorted(set(f) - set(rows))] + [f"key not asked for {k}" for k in sorted(set(rows) - set(f))]
    for k in sorted(set(f) & set(rows)):
        v, form = rows[k], f[k]
        if form == "a whole number":
            ok = isinstance(v, str) and re.fullmatch(r"\d+", v)
        elif form.startswith("the symbol"):
            ok = v in names or v == "none"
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
    if "--out" not in argv and (OUT / "REBUILD.latch").exists():
        raise SystemExit("REFUSED: the latch is written; REBUILD.json does not change after it")
    G.wait_for_quiet()
    toy = json.loads((OUT / "TOY.json").read_text())
    if not all(s for _, s in T.compare(toy, T.answers())):
        raise SystemExit("REFUSED: the toy is not GREEN")
    for line in G.check():
        print(line)
    hold_the_tapes()
    print("the 47 tapes agree with TAPES.txt: bars, both times, both sums to nine digits", flush=True)
    rows = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        for (p, kind), r in zip(JOBS, pool.map(job, *zip(*JOBS))):
            rows.update(r)
            print(f"{p}.{kind}: {len(r)} rows", flush=True)
    bad = form_faults(rows)
    if bad or len(rows) != 2017:
        raise SystemExit(f"PART D FAILED: {len(rows)} rows; " + "; ".join(bad[:10]))
    dest.write_text(T.text_of(rows), encoding="utf-8")
    print(f"{len(rows)} rows written to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
