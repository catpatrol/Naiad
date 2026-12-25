#!/usr/bin/env python
"""TIER-C13 · PART A — the blind reproduction.  Writes research_outputs/tierc13/REPRODUCTION.json.

Reads the sealed snapshots only.  Does not open the reviewer's code or numbers: the targets below are
the contract's own table, typed from exchange/queue/2026-12-25_TC13_APOLLO.md.
Usage: tierc13_audit.py [--out=<dir>]   (a second run into another dir must be byte-identical, F-13-5)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc13_ruler as R                                  # noqa: E402
import tierc13_seals as SEALS                              # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research_outputs" / "tierc13"
PANELS = {"ALL17": R.HOME5 + R.OTHER12, "HOME5": R.HOME5, "OTHER12": R.OTHER12}
STREAMS = ("ALWAYS LONG", "NULL", "TREND BASE", "BREAK", "BREAK-LATE", "SPRING", "CARRY-FULL", "CARRY-TAILS",
           "CARRY-FULL stale", "CARRY-TAILS stale")
T = {  # row: (ALL17, HOME5, OTHER12), tolerance
    "sharpe ALWAYS LONG": ((0.74, 0.78, 0.88), 0.03), "sharpe NULL": ((1.36, 1.55, 1.05), 0.03),
    "sharpe TREND BASE": ((0.96, 1.11, 0.55), 0.03), "sharpe BREAK": ((1.74, 1.70, 1.54), 0.03),
    "sharpe BREAK-LATE": ((1.58, 1.58, 1.40), 0.03), "sharpe SPRING": ((0.71, 0.85, 0.33), 0.03),
    "sharpe CARRY-FULL": ((1.02, 0.76, 0.48), 0.03), "sharpe CARRY-TAILS": ((0.92, 0.75, 0.48), 0.03),
    "sharpe CARRY-FULL stale": ((0.79, 0.66, 0.31), 0.03), "sharpe CARRY-TAILS stale": ((1.12, 0.87, 0.73), 0.03),
    "RA BREAK": ((2.32, 2.63, 2.10), 0.03), "RA NULL": ((1.28, 1.66, 1.03), 0.03),
    "EXCESS BREAK": ((1.04, 0.97, 1.07), 0.05), "EXCESS BREAK-LATE": ((0.87, 0.80, 0.90), 0.05),
    "sharpe STACK": ((2.07, 1.99, 1.39), 0.03), "STACK minus TREND BASE": ((1.11, 0.88, 0.83), 0.03),
    "count coin-bars past warm-up": ((173889, 70920, 102969), 0), "count BREAK events": ((2813, 1240, 1573), 0),
    "count BREAK new holding periods": ((1391, 596, 795), 0),
    "count held coin-bars BREAK": ((33045, 14379, 18666), 0), "count held coin-bars NULL": ((87028, 36052, 50976), 0),
    "count SPRING N=20 long events": ((3291, 1289, 2002), 0), "count SPRING N=20 short events": ((3666, 1467, 2199), 0),
    "defective funding: sharpe CARRY-FULL": ((0.90, 0.69, 0.36), 0.03),
    "defective funding: sharpe CARRY-TAILS": ((1.08, 0.86, 0.53), 0.03),
}


def row(panel, name, target, got, tol):
    d = None if got is None or not np.isfinite(got) else float(got) - target
    return {"panel": panel, "row": name, "target": target, "builder": got, "difference": d, "tolerance": tol,
            "result": "PASS" if d is not None and abs(d) <= tol + 1e-12 else "FAIL"}


def table() -> tuple[list, dict]:
    rows, extra = [], {}
    for i, (pname, names) in enumerate(PANELS.items()):
        coins = R.load_panel(names, R.sealed_snap)
        pn, pr = R.Panel(coins, "f"), R.Panel(coins, "f_rev")
        dl = {s: R.daily(pn, pn.score(s)["net"]) for s in STREAMS}
        got = {f"sharpe {s}": R.sharpe(dl[s]) for s in STREAMS}
        eb, el, es = R.excess(pn, "BREAK"), R.excess(pn, "BREAK-LATE"), R.excess(pn, "SPRING-LONG-20")
        st, c = R.stack(dl), R.counts(pn)
        got.update({"RA BREAK": eb["ra"], "RA NULL": eb["ra_null"], "EXCESS BREAK": eb["excess"],
                    "EXCESS BREAK-LATE": el["excess"], "sharpe STACK": st["sharpe"],
                    "STACK minus TREND BASE": st["minus_trend"],
                    "count coin-bars past warm-up": c["coin_bars_past_warmup"], "count BREAK events": c["break_events"],
                    "count BREAK new holding periods": c["break_new_holding_periods"],
                    "count held coin-bars BREAK": c["held_break"], "count held coin-bars NULL": c["held_null"],
                    "count SPRING N=20 long events": c["spring20_long_events"],
                    "count SPRING N=20 short events": c["spring20_short_events"]})
        rev = {s: R.sharpe(R.daily(pr, pr.score(s)["net"])) for s in STREAMS}
        got["defective funding: sharpe CARRY-FULL"] = rev["CARRY-FULL"]
        got["defective funding: sharpe CARRY-TAILS"] = rev["CARRY-TAILS"]
        for name, (tg, tol) in T.items():
            rows.append(row(pname, name, tg[i], got[name], tol))
        extra[pname] = {
            "days": {s: int(len(dl[s])) for s in STREAMS},
            "gross_sharpe": {s: R.sharpe(R.daily(pn, pn.score(s)["gross"])) for s in STREAMS},
            "sharpe_ci90": {s: R.sharpe_ci(dl[s]) for s in STREAMS},
            "excess_ci90": {"BREAK": eb["ci90"], "BREAK-LATE": el["ci90"], "SPRING-LONG-20": es["ci90"]},
            "excess_spring_long_20": es["excess"], "stack": st,
            "funding_rule_moves_sharpe_by": {s: rev[s] - got[f"sharpe {s}"] for s in STREAMS},
        }
    return rows, extra


def bench() -> tuple[list, dict]:
    """The morning's bench: HOME5, warm-up 1,300, bar-level panel series, Sharpe x sqrt(2190)."""
    coins = R.load_panel(R.HOME5, R.sealed_snap)
    pn = R.Panel(coins)
    rows, info = [], {}

    def bar_sharpe(M, lo=None, hi=None):
        live = ~np.isnan(M)
        keep = live.any(axis=1)
        if lo is not None:
            keep &= (pn.grid >= lo) & (pn.grid <= hi)
        x = np.nansum(M, axis=1)[keep] / live.sum(axis=1)[keep]
        return R.sharpe(x, 2190.0)

    sc = {s: pn.score(s, warm=R.WARM_TREND) for s in ("TIDE", "TREND BASE", "ALWAYS LONG")}
    for name, s, tg in (("bench sharpe TIDE", "TIDE", 0.97), ("bench sharpe 42-signal average", "TREND BASE", 1.12),
                        ("bench sharpe ALWAYS LONG", "ALWAYS LONG", 0.82)):
        rows.append(row("HOME5", name, tg, bar_sharpe(sc[s]["net"]), 0.05))

    # the card, from the certified journal
    j = pd.read_csv(ROOT / "research_outputs" / "tierc9" / "trade_journal_control.csv")
    lo = int(pd.Timestamp("2020-04-12T12:00Z").timestamp() * 1000) - R.MS_4H      # opens of the window's bars
    hi = int(pd.Timestamp("2026-08-22T00:00Z").timestamp() * 1000) - R.MS_4H
    card = np.zeros(pn.idx.shape, bool)
    mtm = np.zeros(pn.idx.shape)
    px_ok = 0
    for _, t in j.iterrows():
        col = pn.names.index(t.asset)
        d = coins[t.asset]
        e = int((t.entry_ms - d.open_time.iloc[0]) // R.MS_4H)
        x = int((t.exit_ms - d.open_time.iloc[0]) // R.MS_4H)
        px_ok += bool(abs(d.close.iloc[e] - t.entry_px) <= 1e-9 * max(1.0, abs(t.entry_px)))
        a = pn.row0[t.asset]
        card[a + e + 1:a + x + 1, col] = True
        sgn = 1.0 if t.direction == "long" else -1.0
        c = d.close.to_numpy()
        got = 0.0
        for b in range(e + 1, x):
            v = sgn * (c[b] - c[b - 1]) / t.r_dist
            mtm[a + b, col] += v
            got += v
        # the exit bar earns its own move plus the remainder, so the campaign sums to net_r exactly
        mtm[a + max(x, e), col] += t.net_r - got
    win = ((pn.grid >= lo) & (pn.grid <= hi))[:, None] & (pn.idx >= R.WARM_TREND)
    tide = sc["TIDE"]
    n = int(win.sum())
    tide_on = tide["held"] & win
    tnet = np.where(win, np.nan_to_num(tide["net"]), 0.0)
    rows += [
        row("HOME5", "card: journal entry bar close equals entry_px (of 196)", 196, px_ok, 0),
        row("HOME5", "card holds a position, % of coin-bars", 5.9, 100.0 * (card & win).sum() / n, 0.3),
        row("HOME5", "TIDE non-zero, % of coin-bars", 86.6, 100.0 * tide_on.sum() / n, 0.5),
        row("HOME5", "TIDE P&L on coin-bars where the card holds nothing, %", 92.4,
            100.0 * tnet[~card].sum() / tnet.sum(), 2.0),
        row("HOME5", "TIDE sharpe on the window", 0.90, bar_sharpe(np.where(win, tide["net"], np.nan), lo, hi), 0.05),
    ]
    alive = np.where(win, mtm, np.nan)
    rows.append(row("HOME5", "card marked to market in R, sharpe (best effort)", 0.26, bar_sharpe(alive, lo, hi), 0.08))
    info = {"coin_bars_in_window": n, "card_sum_net_r_journal": float(j.net_r.sum()),
            "card_mtm_sum_all_bars": float(mtm.sum()), "card_mtm_sum_in_window_past_warmup": float(np.nansum(alive)),
            "campaigns": int(len(j)), "window_open_ms": [lo, hi],
            "card_reading": "the panel mean is over the coins past the 1,300-bar warm-up at that bar; a campaign's "
                            "bars before a coin's warm-up are outside the series"}
    return rows, info


def stamps() -> dict:
    tot = np.zeros(3, np.int64)
    hr = np.zeros(3, np.int64)
    n = 0
    for s in R.HOME5 + R.OTHER12:
        ft = pd.read_parquet(R.SNAPS / R.sealed_snap(s) / "funding" / f"{s}.parquet").funding_time.to_numpy(np.int64)
        for acc, mod in ((tot, R.MS_4H), (hr, 3_600_000)):
            off = ft % mod
            acc += [(off == 0).sum(), (off == 1).sum(), (off >= 2).sum()]
        n += len(ft)
    return {"prints": int(n), "vs_4h_boundary": {"exact": int(tot[0]), "plus_1ms": int(tot[1]), "plus_2ms_or_more": int(tot[2])},
            "vs_hour_mark": {"exact": int(hr[0]), "plus_1ms": int(hr[1]), "plus_2ms_or_more": int(hr[2])},
            "contract_says": {"prints": 100893, "exact": 57946, "plus_1ms": 11242, "plus_2ms_or_more": 31705}}


def main(argv):
    out = Path(next((a.split("=", 1)[1] for a in argv if a.startswith("--out=")), OUT))
    SEALS.require("fwd_20261225", R.HOME5)                 # I5: verified before the first read
    SEALS.require("tc12_20261008", R.OTHER12)
    rows, extra = table()
    brows, binfo = bench()
    rows += brows
    doc = {"contract": "exchange/queue/2026-12-25_TC13_APOLLO.md", "part": "A — blind reproduction",
           "sealed": {"HOME5": "fwd_20261225", "OTHER12": "tc12_20261008"}, "readings": R.READINGS,
           "rows": rows, "panels": extra, "bench": binfo, "funding_stamps": stamps(),
           "summary": {"rows": len(rows), "pass": sum(r["result"] == "PASS" for r in rows),
                       "fail": [f'{r["panel"]} · {r["row"]}' for r in rows if r["result"] == "FAIL"]}}
    h = R.dump(doc, out / "REPRODUCTION.json")
    print(f"REPRODUCTION.json · {doc['summary']['pass']}/{len(rows)} PASS · sha256 {h}")
    for r in rows:
        if r["result"] == "FAIL" or r["panel"] == "HOME5" and ("bench" in r["row"] or "card" in r["row"] or "TIDE" in r["row"]):
            print(f"  {r['result']} {r['panel']} · {r['row']}: target {r['target']} builder {r['builder']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
