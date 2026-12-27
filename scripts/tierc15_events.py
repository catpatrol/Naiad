#!/usr/bin/env python
"""TIER-C15 · B2 · every swing failure, rebuilt blind.

Checks the seals, lists every event bar past warm-up on the 47 tapes (scripts/tierc15_lib.event_bars), writes
research_outputs/tierc15/SWEEP_EVENTS_TC15.csv and parts/b2.json (rows EV1, EV2a–EV2d).
Reads nothing of the reviewer's.  A rerun writes the same bytes (I6).

  ~/venvs/naiad/bin/python -B scripts/tierc15_events.py [--out-dir DIR]

Columns of the CSV: coin (short name) · symbol · group (17/30) · bar (number on the coin's own tape) · open_ms,
open_time (the bar's open, UTC) · bell_time (its close, UTC) · e20, e55, e120 (the event of each look-back: 1, −1, 0)
· swept (the look-backs with a non-zero event, joined by '+') · side (1 long, −1 short, 0 = NO SIDE: they cancel)
· month_up (1 when close[t] > close[t−180]) · move18_pct (side × (close[t+18]/close[t] − 1) × 100; empty when
fewer than 18 bars follow, or when the bar has no side).
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import tierc15_lib as L

READINGS = [
    "An event bar is a bar t >= 600 with a non-zero event on at least one of the look-backs 20, 55, 120.",
    "side = the sign of the SUM of the three events; a bar whose events cancel has NO SIDE (side 0), is counted in "
    "EV1's 'all' and 'with no side', and belongs to none of EV2a–EV2d; its move is left empty.",
    "EV2's count is of every event bar of that side and month, those with fewer than 18 bars after them included "
    "('counted and has no move'); the mean is over the bars that have a move.  The other reading (count only the bars "
    "that have a move) is under `other_readings`.",
    "'month not up' = close[t] <= close[t−180] (t >= 600, so the month always exists).",
    "'swept the 20-bar level only' = a non-zero event on N = 20 and zero on 55 and 120.",
]
COLUMNS = ("coin", "symbol", "group", "bar", "open_ms", "open_time", "bell_time", "e20", "e55", "e120", "swept", "side",
           "month_up", "move18_pct")


def build() -> pd.DataFrame:
    parts = []
    for s, d in L.tapes("ALL47").items():
        e = L.event_bars(d)
        sw = [("20" if a else "") + ("+55" if b else "") + ("+120" if c else "") for a, b, c in zip(e.e20, e.e55, e.e120)]
        parts.append(pd.DataFrame({
            "coin": L.short_name(s), "symbol": s, "group": L.group2(s), "bar": e.bar, "open_ms": e.open_ms,
            "open_time": [L.iso(x) for x in e.open_ms], "bell_time": [L.iso(x + L.MS_4H) for x in e.open_ms],
            "e20": e.e20, "e55": e.e55, "e120": e.e120, "swept": [x.lstrip("+") for x in sw], "side": e.side,
            "month_up": e.month_up, "move18_pct": 100 * e.move18}))
    return pd.concat(parts, ignore_index=True)[list(COLUMNS)]


def b2_rows(E) -> tuple:
    rows, other = {}, {}
    rows["EV1"] = L.row("swing-failure event bars past warm-up, 47 coins: all · swept the 20-bar level only · swept all three · with no side",
                        [54441, 27248, 14086, 2], ["exact"] * 4,
                        [int(len(E)), int((E.swept == "20").sum()), int((E.swept == "20+55+120").sum()), int((E.side == 0).sum())])
    ns = E[E.side == 0]
    other["EV1"] = {"the bars with no side (coin, open time, e20, e55, e120)":
                    [[r.coin, r.open_time, int(r.e20), int(r.e55), int(r.e120)] for r in ns.itertuples()]}
    for rid, what, side, up, target in (("EV2a", "long, month up", 1, 1, [9211, 1.46]), ("EV2b", "long, month not up", 1, 0, [18044, 0.13]),
                                        ("EV2c", "short, month not up", -1, 0, [11944, 0.29]), ("EV2d", "short, month up", -1, 1, [15240, -1.65])):
        t = E[(E.side == side) & (E.month_up == up)]
        mv = t.move18_pct.dropna()
        rows[rid] = L.row(f"event bars, {what}: count · mean move over the next 18 bars in the fade's direction %", target,
                          ["exact", 0.02], [int(len(t)), float(mv.mean())], notes=f"{len(mv)} of them have 18 bars after and a move")
        other[rid] = {"count of the bars that have a move": int(len(mv))}
    return rows, other


def main(argv) -> int:
    out_dir = Path(argv[argv.index("--out-dir") + 1]) if "--out-dir" in argv else None
    for line in L.check_seals():
        print(line)
    E = build()
    path = L.EVENTS if out_dir is None else out_dir / L.EVENTS.name
    digest = L.write_csv(E, path)
    print(f"{path.name}: {len(E)} event bars, sha256 {digest}")
    back = L.read_events(path)
    rows, other = b2_rows(back)
    extra = {"events": {"rows": int(len(E)), "sha256": digest, "columns": list(COLUMNS)}, "other_readings": other,
             "by_coin_all_three": {c: int(n) for c, n in back[back.swept == "20+55+120"].groupby("coin").size().items()}}
    if out_dir is None:
        psha = L.write_part("b2", rows, READINGS, **extra)
    else:
        psha = L.R.dump({"rows": rows, "readings": READINGS, **extra}, out_dir / "b2.json")
    print(f"b2.json: sha256 {psha}")
    for rid, r in rows.items():
        print(f"{rid:6s} {r['verdict']:8s} mine {r['mine']}" + ("" if r["verdict"] == "SAME" else f"   target {r['target']}"))
    print(f"B2: {sum(r['verdict'] == 'SAME' for r in rows.values())} of {len(rows)} SAME")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
