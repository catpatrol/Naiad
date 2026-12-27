#!/usr/bin/env python
"""TIER-C15 · B5 · the sealed eighteen — answered from this tier's own ledger and events file.

  ~/venvs/naiad/bin/python -B scripts/tierc15_sealed.py [--out-dir DIR]

Reads research_outputs/tierc15/LEDGER_TC15.csv and SWEEP_EVENTS_TC15.csv (as written by tierc15_ledger.py and
tierc15_events.py) and, for S14 only, the 47 sealed tapes (seals checked first).  Writes parts/b5.json:

  {"sealed": {"S1": {"question", "answer", "full_precision", "fingerprint_of_the_reviewers", "reading",
                     "other_reading"?, "rounding"?}, …}, "readings": […], "inputs": {…}, "check_sc2": {…}}

The form of an answer: a count is digits only; a figure has a minus sign where negative, a point and exactly the
decimals asked, rounded half away from zero on the decimal value of the full-precision figure.  Each decimal answer
carries its full-precision value and its distance from the nearest rounding edge, in units of the last digit asked
(0.5 = as far as can be, 0 = on the edge).

This program holds no salt and no answer of the reviewer's, hashes no candidate answer and compares nothing: the
fingerprints are copied from the contract's table beside each answer, for the reviewer to check.

Definitions (the contract's; the plainest reading, the other reading's figure kept beside it):
  closed = not open · a trade's year, weekday, hour = its entry bell's, UTC · the thirty = group3 `thirty` ·
  the 17 = group `17` · long/short = side +1/−1 · an ODD bar (B3): with pc the close before, range (high−low)/pc
  over 0.30, or gap |open/pc−1| over 0.03, or either wick (min(open,close)−low)/pc, (high−max(open,close))/pc over
  0.15; the first bar of a tape has no bar before and cannot be odd; all bars count, the warm-up included."""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import math
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np
import pandas as pd

import tierc15_lib as L

BELL_1011 = 1760140800000                    # 2025-10-11T00:00:00Z, the close of the bar that opened 2025-10-10 20:00

QUESTIONS = {
    "S1": ("BREAK trades, open ones included, on the thirty unseen coins, entered in 2023 (the UTC year of the entry bell): count",
           "4d59fc285146e21049575ec8489b6161bc8d0f41a60dd15132c001d5e58fc14f"),
    "S2": ("TIDE spells, open ones included, on SOL: count",
           "a89504f20a0d5720bff514d88c68f4e0ddd7a3262ed5c3e18b3a303559dee861"),
    "S3": ("SWEEP trades, open ones included, short, entered at the 12:00 UTC bell: count",
           "18a1e07585a2562215625e78b4f5ceaf311a9f183a8c267e58669df523471dbe"),
    "S4": ("closed BREAK trades on WLD: the sum of their moves, in per cent, two decimals",
           "15d6ac66ceb7e386a5fbf5395b3cbb0cdc95afd218730b455fbe14eb6aea3b70"),
    "S5": ("closed SPRING-LONG-20 trades entered in 2024: their mean move, in per cent, two decimals",
           "f38f9315ae44a25c6122976766c9e65904fd0e2c0949960035a1d9e983f29b69"),
    "S6": ("the longest closed BOX-WICK trade: its bars",
           "318f4bbd33754ccf723b3907d1aea7bc6393828512e32fcbda8cecbe4c3fcd21"),
    "S7": ("closed BREAK trades on the 17 with three or more events inside: count",
           "ecfd35f0d4a7831c78f1399b870deb14f9d4b2fff8a70f8340432494e152b07b"),
    "S8": ("swing-failure event bars on BTC, past warm-up, that swept all three look-backs: count",
           "13024b69860e088f41aa21a6fe57b46d4bbe4011d93bf84be9828ccd8f7704f5"),
    "S9": ("closed TIDE short spells: the median of their bars, one decimal",
           "c9939ac0d5bd625450f0b76f36638a39e20ad3b5912d24eab7c72d38778bdb39"),
    "S10": ("trades of all seven setups, open ones included, entered at the bell 2025-10-11 00:00 UTC (the close of the bar that opened 2025-10-10 20:00): count",
            "c504c7df3f88e4a1f56723a39aff745c1bf6c1aac0f64d5d2887ec0d3bd2ba5a"),
    "S11": ("closed BREAK trades on INJ: the mean of their worst points, in per cent, two decimals",
            "59d4ed6174be5bd96dae676ae7ba704608708fe29acc05b1efe6c9c1f2469822"),
    "S12": ("closed BOX-DEVIATION long trades on the thirty unseen coins: count",
            "4b599d018e6c4123b6c219fe7da4b9ce08fc1d24e09ebc43ae53626ba7c89fdc"),
    "S13": ("closed TIDE spells on BTC: the sum of their weighted results, in per cent, one decimal",
            "2e060bc976978b209736d3837de979490389640c628ab0cfaf96cf5ffd6d2458"),
    "S14": ("odd bars (SC2's three tests) on the 47 tapes whose bar opened in 2022: count",
            "6cc7f783138928733c63faaa6787d08a549a827903a6bd4a55463ca3ec23bdc5"),
    "S15": ("closed BREAK trades entered at a Sunday bell (UTC) in 2021: count",
            "d6dcada1276add138fa1c7690d5ae94c03815ea603197cf34074315518fa0d28"),
    "S16": ("closed BOX-EDGE short trades on the 17 entered in 2025: count",
            "6fb74e39a6a99424e1264b52cf922a9485b8c8ff64405dcec04fc3cb5fe302f0"),
    "S17": ("closed BREAK trades: the number of distinct entry bells among them",
            "fef78e6849eeccb1a89726ae2e3371d01261865562ecf46c99c2f1dfc0639f50"),
    "S18": ("closed SWEEP trades: the mean of their bars, two decimals",
            "4963f847c22c5f03e4672a936809ded04e35ae81733a52ca676a1d04d6ec0bf7"),
}
IDS = tuple(f"S{i}" for i in range(1, 19))


def _sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def count_text(n) -> str:
    n = int(n)
    if n < 0:
        raise ValueError("a count below zero")
    return str(n)


def figure_text(x: float, decimals: int) -> tuple:
    """(the answer as text, the distance from the nearest rounding edge in units of the last digit).
    Half away from zero, on the decimal value of the float's shortest repr."""
    if not math.isfinite(x):
        raise ValueError("no figure")
    q = Decimal(1).scaleb(-decimals)
    v = Decimal(repr(float(x)))
    r = v.copy_abs().quantize(q, rounding=ROUND_HALF_UP)
    txt = format(r, "f")
    if v < 0 and r != 0:
        txt = "-" + txt
    scaled = v.copy_abs().scaleb(decimals)
    edge = abs(float(scaled - int(scaled)) - 0.5)
    return txt, edge


def fsum(s) -> float:
    return math.fsum(float(v) for v in s)


def fmean(s) -> float:
    s = [float(v) for v in s]
    return math.fsum(s) / len(s)


def odd_bars(tapes: dict) -> pd.DataFrame:
    """Every odd bar of the tapes given (B3's three tests), with the year of the bar's open and of its bell."""
    out = []
    for sym, d in tapes.items():
        o, h, lo, c = (d[k].to_numpy(float) for k in ("open", "high", "low", "close"))
        ot = d["open_time"].to_numpy(np.int64)
        pc = c[:-1]
        o, h, lo, c, ot = o[1:], h[1:], lo[1:], c[1:], ot[1:]
        by_range = (h - lo) / pc > 0.30
        by_gap = np.abs(o / pc - 1) > 0.03
        by_wick = ((np.minimum(o, c) - lo) / pc > 0.15) | ((h - np.maximum(o, c)) / pc > 0.15)
        t = np.flatnonzero(by_range | by_gap | by_wick)
        out.append(pd.DataFrame({"symbol": sym, "bar": t + 1, "open_ms": ot[t], "by_range": by_range[t],
                                 "by_wick": by_wick[t], "by_gap": by_gap[t]}))
    df = pd.concat(out, ignore_index=True)
    df["open_year"] = pd.to_datetime(df["open_ms"], unit="ms", utc=True).dt.year
    df["bell_year"] = pd.to_datetime(df["open_ms"] + L.MS_4H, unit="ms", utc=True).dt.year
    return df


def answers(G: pd.DataFrame, E: pd.DataFrame, odd: pd.DataFrame) -> tuple:
    closed = G[G["open"] == 0]
    opened = pd.to_datetime(G["entry_bell_ms"] - L.MS_4H, unit="ms", utc=True)      # the open of bar a
    G = G.assign(open_year=opened.dt.year, open_weekday=opened.dt.weekday)
    closed = G[G["open"] == 0]
    A, readings = {}, []

    def put(sid, kind, value, reading, other=None, decimals=None):
        q, fp = QUESTIONS[sid]
        rec = {"question": q, "fingerprint_of_the_reviewers": fp, "reading": reading}
        if kind == "count":
            rec["answer"] = count_text(value)
            rec["full_precision"] = int(value)
        else:
            txt, edge = figure_text(value, decimals)
            rec["answer"] = txt
            rec["full_precision"] = float(value)
            rec["rounding"] = {"decimals": decimals, "distance_from_the_nearest_edge_in_last_digits": round(edge, 6),
                               "rule": "half away from zero on the decimal value"}
        if other:
            rec["other_reading"] = other
            readings.append(f"{sid}: {reading}; the other reading — " +
                            "; ".join(f"{k}: {v}" for k, v in other.items()))
        A[sid] = rec

    def sel(df, **kw):
        m = np.ones(len(df), bool)
        for k, v in kw.items():
            m &= (df[k] == v).to_numpy()
        return df[m]

    # S1
    put("S1", "count", len(sel(G, setup="BREAK", group3="thirty", year=2023)),
        "the entry bell's UTC year is 2023, open trades included",
        {"bar a opened in 2023 (not its bell)": count_text(len(sel(G, setup="BREAK", group3="thirty", open_year=2023)))})
    # S2
    put("S2", "count", len(sel(G, setup="TIDE", coin="SOL")),
        "every TIDE trade of the ledger on SOL (runs from the 1,300-bar warm-up on), open included",
        {"closed only": count_text(len(sel(closed, setup="TIDE", coin="SOL")))})
    # S3
    put("S3", "count", len(sel(G, setup="SWEEP", side=-1, hour=12)),
        "side −1 and the entry bell at 12:00 UTC (bar a opened 08:00), open included",
        {"bar a opened at 12:00 UTC (bell 16:00)": count_text(len(sel(G, setup="SWEEP", side=-1, hour=16)))})
    # S4
    put("S4", "figure", fsum(sel(closed, setup="BREAK", coin="WLD")["move_pct"]),
        "the plain sum of the moves, before costs, of the closed BREAK trades on WLD",
        {"open ones included": figure_text(fsum(sel(G, setup="BREAK", coin="WLD")["move_pct"]), 2)[0],
         "trades (closed)": count_text(len(sel(closed, setup="BREAK", coin="WLD")))}, decimals=2)
    # S5
    put("S5", "figure", fmean(sel(closed, setup="SPRING-LONG-20", year=2024)["move_pct"]),
        "mean over trades, all 47 coins, the entry bell's UTC year 2024",
        {"bar a opened in 2024": figure_text(fmean(sel(closed, setup="SPRING-LONG-20", open_year=2024)["move_pct"]), 2)[0],
         "trades (by the bell)": count_text(len(sel(closed, setup="SPRING-LONG-20", year=2024)))}, decimals=2)
    # S6
    put("S6", "count", sel(closed, setup="BOX-WICK")["bars"].max(),
        "bars = e − a of the closed BOX-WICK trade with the most bars",
        {"open ones included": count_text(sel(G, setup="BOX-WICK")["bars"].max())})
    # S7
    b17 = sel(closed, setup="BREAK", group="17")
    put("S7", "count", int((b17["events_inside"] >= 3).sum()),
        "events inside (BREAK-event bars among a … b) at least 3, the 17, closed",
        {"more than three": count_text(int((b17["events_inside"] > 3).sum()))})
    # S8
    btc = sel(E, coin="BTC")
    nz = (btc[["e20", "e55", "e120"]] != 0).all(axis=1)
    one_side = nz & (btc[["e20", "e55", "e120"]].abs().sum(axis=1) == btc[["e20", "e55", "e120"]].sum(axis=1).abs())
    put("S8", "count", int(nz.sum()),
        "bars from bar 600 on where each of the three look-backs has a non-zero event",
        {"all three non-zero and on one side": count_text(int(one_side.sum())),
         "event bars on BTC in all": count_text(len(btc))})
    # S9
    ts = sel(closed, setup="TIDE", side=-1)
    put("S9", "figure", float(np.median(ts["bars"].to_numpy(float))),
        "the median of bars over closed TIDE trades with side −1, all 47 coins",
        {"open ones included": figure_text(float(np.median(sel(G, setup="TIDE", side=-1)["bars"].to_numpy(float))), 1)[0],
         "spells (closed)": count_text(len(ts))}, decimals=1)
    # S10
    at = sel(G, entry_bell_ms=BELL_1011)
    put("S10", "count", len(at),
        "every row of the ledger whose entry bell is 2025-10-11T00:00:00Z, the seven setups, open included",
        {"by setup": " · ".join(f"{s} {int((at['setup'] == s).sum())}" for s in L.SETUPS),
         "distinct coins": count_text(at["coin"].nunique())})
    # S11
    put("S11", "figure", fmean(sel(closed, setup="BREAK", coin="INJ")["worst_pct"]),
        "mean over trades of the worst point (zero or below), closed BREAK trades on INJ",
        {"open ones included": figure_text(fmean(sel(G, setup="BREAK", coin="INJ")["worst_pct"]), 2)[0],
         "trades (closed)": count_text(len(sel(closed, setup="BREAK", coin="INJ")))}, decimals=2)
    # S12
    put("S12", "count", len(sel(closed, setup="BOX-DEVIATION", side=1, group3="thirty")),
        "side +1, the thirty, closed",
        {"open ones included": count_text(len(sel(G, setup="BOX-DEVIATION", side=1, group3="thirty")))})
    # S13
    put("S13", "figure", fsum(sel(closed, setup="TIDE", coin="BTC")["weighted_pct"]),
        "the plain sum of the weighted results (Σ wish[j] × r[j+1], before costs) of closed TIDE trades on BTC",
        {"open ones included": figure_text(fsum(sel(G, setup="TIDE", coin="BTC")["weighted_pct"]), 1)[0],
         "the sum of their moves instead": figure_text(fsum(sel(closed, setup="TIDE", coin="BTC")["move_pct"]), 1)[0]},
        decimals=1)
    # S14
    put("S14", "count", int((odd["open_year"] == 2022).sum()),
        "odd bars whose open time is in UTC 2022, all bars of the 47 tapes (warm-up included)",
        {"the bar's bell in 2022": count_text(int((odd["bell_year"] == 2022).sum()))})
    # S15
    put("S15", "count", len(sel(closed, setup="BREAK", weekday=6, year=2021)),
        "the entry bell falls on a Sunday (UTC) and in 2021, all 47 coins, closed",
        {"bar a opened on a Sunday in 2021": count_text(len(sel(closed, setup="BREAK", open_weekday=6, open_year=2021)))})
    # S16
    put("S16", "count", len(sel(closed, setup="BOX-EDGE", side=-1, group="17", year=2025)),
        "side −1, the 17, the entry bell's UTC year 2025, closed",
        {"bar a opened in 2025": count_text(len(sel(closed, setup="BOX-EDGE", side=-1, group="17", open_year=2025)))})
    # S17
    put("S17", "count", sel(closed, setup="BREAK")["entry_bell_ms"].nunique(),
        "distinct entry-bell times among closed BREAK trades of the 47 coins",
        {"open ones included": count_text(sel(G, setup="BREAK")["entry_bell_ms"].nunique()),
         "distinct UTC dates of those bells": count_text(sel(closed, setup="BREAK")["date"].nunique())})
    # S18
    put("S18", "figure", fmean(sel(closed, setup="SWEEP")["bars"]),
        "mean of bars = e − a over closed SWEEP trades, all 47 coins",
        {"open ones included": figure_text(fmean(sel(G, setup="SWEEP")["bars"]), 2)[0],
         "trades (closed)": count_text(len(sel(closed, setup="SWEEP")))}, decimals=2)
    return {k: A[k] for k in IDS}, readings


def self_check():
    """The form of an answer, by hand."""
    cases = [(0.125, 2, "0.13"), (-0.125, 2, "-0.13"), (2.5, 0, "3"), (-8.744, 2, "-8.74"), (8.0, 1, "8.0"),
             (-0.001, 2, "0.00"), (20.795, 2, "20.80"), (1.005, 2, "1.01"), (233.85, 1, "233.9")]
    for x, d, want in cases:
        got = figure_text(x, d)[0]
        if got != want:
            raise SystemExit(f"HALT: figure_text({x!r}, {d}) gives {got}, not {want}")
    if abs(figure_text(0.125, 2)[1]) > 1e-9 or abs(figure_text(0.12, 2)[1] - 0.5) > 1e-9:
        raise SystemExit("HALT: the distance from a rounding edge is wrong")
    if count_text(np.int64(1234)) != "1234":
        raise SystemExit("HALT: count_text")


def main(argv) -> int:
    out_dir = Path(argv[argv.index("--out-dir") + 1]) if "--out-dir" in argv else None
    self_check()
    for line in L.check_seals():
        print(line)
    for p in (L.LEDGER, L.EVENTS):
        if not p.exists():
            raise SystemExit(f"HALT: {p} is missing — run tierc15_ledger.py and tierc15_events.py first")
    G, E = L.read_ledger(), L.read_events()
    if tuple(sorted(set(G["setup"]))) != tuple(sorted(L.SETUPS)):
        raise SystemExit("HALT: the ledger does not hold exactly the seven setups")
    if G["symbol"].nunique() != 47:
        raise SystemExit("HALT: the ledger does not hold 47 coins")
    odd = odd_bars(L.tapes("ALL47"))
    A, readings = answers(G, E, odd)
    if tuple(A) != IDS:
        raise SystemExit("HALT: not eighteen answers")
    readings = ["a count is every row of the ledger that fits; 'closed' = not open; year, weekday and hour are the "
                "entry bell's (UTC); the thirty = the tapes of tc13_20261225 that are not OTHER12",
                "no answer of the reviewer's and no salt was read or hashed by this program; the fingerprints are "
                "the contract's, copied"] + readings
    extra = {
        "sealed": A,
        "inputs": {"LEDGER_TC15.csv": _sha(L.LEDGER), "SWEEP_EVENTS_TC15.csv": _sha(L.EVENTS),
                   "ledger_rows": int(len(G)), "event_rows": int(len(E))},
        "check_sc2": {"what": "odd bars on the 47 tapes: all · by range · by wick · by gap (the contract's SC2 "
                              "prints 621 · 446 · 415 · 3; a check of this program's three tests, not a row)",
                      "mine": [int(len(odd)), int(odd["by_range"].sum()), int(odd["by_wick"].sum()),
                               int(odd["by_gap"].sum())],
                      "by_open_year": {str(int(y)): int(n) for y, n in sorted(odd["open_year"].value_counts().items())}},
    }
    obj = {"rows": {}, "readings": readings}
    obj.update(extra)
    path = (out_dir or L.PARTS) / "b5.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    sha = L.R.dump(obj, path)
    print(f"{'id':4} {'answer':>10}  full precision            edge")
    for k in IDS:
        r = A[k]
        edge = r.get("rounding", {}).get("distance_from_the_nearest_edge_in_last_digits", "")
        print(f"{k:4} {r['answer']:>10}  {r['full_precision']!r:24} {edge}")
    print("check_sc2", extra["check_sc2"]["mine"])
    print(f"wrote {path}  sha256 {sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
