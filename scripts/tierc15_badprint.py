#!/usr/bin/env python
"""TIER-C15 · Part D1 · bad-print — the one false price.

Contract: exchange/queue/2026-12-26_TC15_APOLLO.md (PART D, D1; fixture F-15-7).  Run after the latch.
Writes research_outputs/tierc15/BAD_PRINT.json.  Nothing latched is touched: Part B's programs are imported.

THE CORRECTED TAPE is the sealed 4h tape of ETHUSDT (fwd_20261225) with ONE cell changed, in memory: the high of
the bar that opens 2020-03-13 00:00 UTC (bar 641), 323.00 -> the highest high of that bar's other 5-minute bars,
recomputed here from the sealed 5-minute tape exactly as SC14 does (140.00).  The snapshot is not written.
ONE declared change, run once (I8): no parameter is added or searched.

WHAT IS RUN, sealed beside corrected
  (i)   SWEEP's swing-failure events of the three look-backs (L.sweep_events) and BREAK's events (R.break_events)
  (ii)  the seven wishes (L.wishes), bar by bar; TIDE's wish is the ruler's trend base
  (iii) ETH's ledger (L.coin_ledger) and ETH's boxes (L.boxes)
  (iv)  the seven setups' streams on the home five, the 17 and all 47: P = R.Panel(tapes), P.score, R.daily,
        R.sharpe, as tierc15_streams.py does (TIDE = the ruler's TREND BASE, warm-up 1,300; BREAK and
        SPRING-LONG-20 by their ruler names, warm-up 600; SWEEP and the boxes with the wishes of B1, warm-up 600);
        the paired interval R.sharpe_diff_ci(<corrected daily>, <sealed daily>) beside each difference.
Each sub-claim of the reviewer's four findings is its own row: CONFIRMED or REFUTED, with this program's figure.
Word: AS THE REVIEWER FOUND, or DIFFERS: <which>.

Run:  ~/venvs/naiad/bin/python -B scripts/tierc15_badprint.py [--out-dir DIR]
fixture_7(say) -> bool is F-15-7 (THE CORRECTED TAPE), called by scripts/tierc15_fixtures.py; it writes nothing.
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc15_lib as L  # noqa: E402
import tierc15_gate as G  # noqa: E402
import tierc15_streams as ST  # noqa: E402

R = L.R
SYM = "ETHUSDT"
BAR_MS = int(pd.Timestamp("2020-03-13T00:00:00Z").value // 10**6)
BAR_NO = 641
TAPE_REL = f"klines/{SYM}_4h.parquet"
TAPE_FILE = L.SNAP_HOME / TAPE_REL
ETH5M = L.SNAPS / G.ETH5M[0]
GROUPS = (("home5", "HOME5"), ("17", "F17"), ("47", "ALL47"))
TAPE_COLUMNS_NUMERIC = None            # every column of the loader's tape is compared (see cells_changed)
FIGS = ("bar_a", "bar_b", "bar_e", "side", "open", "bars", "entry", "exit", "move_pct", "weighted_pct", "worst_pct",
        "swings", "events_inside", "entry_bell", "exit_time")
BOXCOLS = ("box_birth", "box_bottom", "box_top", "box_age", "box_death", "ended_by_death")

# the reviewer's findings, as the contract lists them (D1 (i)–(iv))
REV_SEALED_ONLY = [("BOX-EDGE", 1, "2020-03-28T00:00:00Z"), ("BOX-EDGE", -1, "2020-07-24T00:00:00Z"),
                   ("BOX-WICK", -1, "2020-07-27T08:00:00Z"), ("BOX-DEVIATION", -1, "2020-07-27T08:00:00Z")]
REV_CORRECTED_ONLY = [("BOX-EDGE", -1, "2020-04-30T04:00:00Z"), ("BOX-EDGE", -1, "2020-05-29T00:00:00Z"),
                      ("BOX-WICK", -1, "2020-06-02T00:00:00Z"), ("BOX-DEVIATION", -1, "2020-06-02T16:00:00Z")]
REV_EDGE_332 = ("BOX-EDGE", -1, "2020-05-29T00:00:00Z", 332)
REV_BOTH = {"setup": "SWEEP", "side": 1, "bell": "2020-03-08T20:00:00Z", "sealed": [36, -40.33], "corrected": [44, -42.55]}
REV_BOX = {"birth": "2020-03-16T16:00:00Z", "sealed": [84.23, 323.00, "2020-07-31T00:00:00Z"],
           "corrected": [84.23, 251.80, "2020-07-23T04:00:00Z"]}
REV_SHARPE = {  # corrected minus sealed: home five · the 17 · all 47
    "TIDE": [0.000, 0.000, 0.000], "BREAK": [0.000, 0.000, 0.000], "SPRING-LONG-20": [0.000, 0.000, 0.000],
    "SWEEP": [0.002, 0.002, 0.002], "BOX-WICK": [0.026, 0.018, 0.012], "BOX-DEVIATION": [-0.005, -0.005, -0.002],
    "BOX-EDGE": [-0.009, -0.016, -0.015]}
TOL_SHARPE, TOL_PCT = 0.005, 0.02

READINGS = [
    "The corrected value is recomputed from the sealed 5-minute tape (the 48 bars opening 2020-03-13 00:00 … 03:55 "
    "UTC; the bar with the highest high is set aside; the highest high of the other 47) and is not hard-coded.",
    "(i) 'no other event changes' is checked on EVERY bar of the tape, warm-up included, on each of the three "
    "look-backs separately; 'sweeps both sides' = on the sealed tape both conditions hold (low < LOW and close > LOW; "
    "high > HIGH and close < HIGH) on each look-back, so the event is 0.",
    "(ii) 'past warm-up' = bar number >= 600 (TIDE >= 1,300); TIDE's wish is the ruler's trend base with NaN as 0; a "
    "bar 'changes' when the two wishes differ at all (not only in sign).  All seven wishes are compared; the four "
    "fades' counts are given beside.",
    "(iii) a trade is named by (setup, side, bar a); 'on both with other figures' = the same name with any of bar b, "
    "bar e, bars, entry, exit, move, weighted result, worst point, swings or events inside different (floats to "
    "1e-12).  The box columns of a box trade are compared separately and listed if they alone differ.  A bell is the "
    "close time of bar a (B1's rule); a box's birth and death are given as their bars' OPEN times, as the contract "
    "words them.  Trades are counted open ones included.",
    "(iv) the difference is taken at full precision and compared with the reviewer's three-decimal figure, ±0.005; "
    "the other reading (each Sharpe rounded to three decimals first, then subtracted) is beside it.  The paired "
    "interval is R.sharpe_diff_ci(<corrected daily>, <sealed daily>): 1,000 draws, seed 20261225, 90 %.",
    "SPRING-LONG-20's stream is P.score('SPRING-LONG-20') (the ruler's own name, warm-up 600); its wish equals "
    "L.wishes' bar for bar (checked, HALT otherwise).",
    "Percentages (a trade's move) are compared ±0.02; prices to the cent; counts, bars and dates exactly.",
]


# ═════════════════════════════════════════════════════════ the corrected tape
def sha_file(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def sc14() -> dict:
    """SC14 again, from the sealed 5-minute tape: the 48 bars of the 4h bar; the one printing the high; the highest
    high of the other 47 (the corrected value)."""
    k = pd.read_parquet(ETH5M).sort_values("open_time").reset_index(drop=True)
    ot = k["open_time"].to_numpy(np.int64)
    w = k[(ot >= BAR_MS) & (ot < BAR_MS + L.MS_4H)].reset_index(drop=True)
    hi = w["high"].to_numpy(float)
    i = int(np.argmax(hi))
    rest = np.delete(hi, i)
    return {"bars": int(len(w)), "printing_bar": pd.Timestamp(int(w["open_time"].iloc[i]), unit="ms").strftime("%H:%M"),
            "its_high": float(hi[i]), "bars_at_that_high": int((hi == hi[i]).sum()),
            "highest_high_of_the_others": float(rest.max())}


def corrected_tape(d: pd.DataFrame, value: float) -> pd.DataFrame:
    """A copy of the sealed tape with the one cell changed.  The sealed frame (and the file) is not touched."""
    t = np.flatnonzero(d["open_time"].to_numpy(np.int64) == BAR_MS)
    if len(t) != 1 or int(t[0]) != BAR_NO:
        raise SystemExit(f"HALT: the bar opening 2020-03-13 00:00 UTC is not bar {BAR_NO} of {SYM}")
    c = d.copy(deep=True)
    c.attrs = dict(d.attrs)
    c.loc[BAR_NO, "high"] = float(value)
    return c


def cells_changed(a: pd.DataFrame, b: pd.DataFrame) -> list:
    """Every cell in which two tapes differ: [(bar, open time, column, sealed value, other value)].  All columns of
    the loader's tape are compared (prices, volume, funding and the rest); NaN equals NaN; a different shape or
    column list is itself a difference."""
    if list(a.columns) != list(b.columns) or len(a) != len(b):
        return [(-1, "", "shape", f"{len(a)} x {list(a.columns)}", f"{len(b)} x {list(b.columns)}")]
    out = []
    ot = a["open_time"].to_numpy(np.int64)
    for col in a.columns:
        x, y = a[col].to_numpy(), b[col].to_numpy()
        if x.dtype.kind in "fiu" and y.dtype.kind in "fiu":
            xf, yf = x.astype(float), y.astype(float)
            ne = ~((xf == yf) | (np.isnan(xf) & np.isnan(yf)))
        else:
            ne = np.array([not (p == q or (p != p and q != q)) for p, q in zip(x.tolist(), y.tolist())], bool)
        for t in np.flatnonzero(ne).tolist():
            out.append((int(t), L.iso(ot[t]), str(col), _py(x[t]), _py(y[t])))
    return sorted(out)


def _py(v):
    if isinstance(v, (np.floating, float)):
        return float(v)
    if isinstance(v, (np.integer, int)):
        return int(v)
    return str(v)


def one_cell(sealed: pd.DataFrame, other: pd.DataFrame, value: float) -> tuple:
    """(holds, the changed cells).  Holds when the two tapes differ in exactly one cell — the high of bar 641 —
    and its new value is `value`."""
    ch = cells_changed(sealed, other)
    ok = len(ch) == 1 and ch[0][0] == BAR_NO and ch[0][2] == "high" and ch[0][4] == float(value)
    return ok, ch


# ═════════════════════════════════════════════════════════ (i) events
def both_sides(d) -> dict:
    """On bar 641, per look-back: does it sweep the low and reclaim (up), sweep the high and reject (down)."""
    lo, hi, c = d["low"], d["high"], d["close"]
    out = {}
    for n in L.SWEEP_N:
        LOW, HIGH = lo.rolling(n).min().shift(1), hi.rolling(n).max().shift(1)
        out[str(n)] = {"up": bool((lo < LOW)[BAR_NO] and (c > LOW)[BAR_NO]),
                       "down": bool((hi > HIGH)[BAR_NO] and (c < HIGH)[BAR_NO]),
                       "LOW": float(LOW[BAR_NO]), "HIGH": float(HIGH[BAR_NO])}
    return out


def events_part(ds, dc) -> dict:
    es, ec = L.sweep_events(ds), L.sweep_events(dc)
    ot = ds["open_time"].to_numpy(np.int64)
    changed = {str(n): [int(t) for t in np.flatnonzero(es[n] != ec[n])] for n in L.SWEEP_N}
    others = sorted({t for v in changed.values() for t in v if t != BAR_NO})
    bs, bc = R.break_events(ds, 20), R.break_events(dc, 20)
    brk = [int(t) for t in np.flatnonzero(bs != bc)]
    return {"bar": BAR_NO, "bar_open": L.iso(ot[BAR_NO]),
            "sealed_events_20_55_120": [int(es[n][BAR_NO]) for n in L.SWEEP_N],
            "corrected_events_20_55_120": [int(ec[n][BAR_NO]) for n in L.SWEEP_N],
            "sealed_conditions": both_sides(ds), "corrected_conditions": both_sides(dc),
            "bars_with_a_changed_event_by_lookback": changed,
            "other_bars_with_a_changed_event": [{"bar": t, "open": L.iso(ot[t])} for t in others],
            "break_events_changed": [{"bar": t, "open": L.iso(ot[t])} for t in brk],
            "break_events_sealed": int((bs != 0).sum()), "break_events_corrected": int((bc != 0).sum()),
            "sweep_event_bars_any_lookback_sealed": int(((es[20] != 0) | (es[55] != 0) | (es[120] != 0)).sum()),
            "sweep_event_bars_any_lookback_corrected": int(((ec[20] != 0) | (ec[55] != 0) | (ec[120] != 0)).sum())}


# ═════════════════════════════════════════════════════════ (ii) wishes
def wishes_part(ds, dc) -> dict:
    ws, wc = L.wishes(ds), L.wishes(dc)
    ot = ds["open_time"].to_numpy(np.int64)
    out = {}
    for k in L.SETUPS:
        a, b = np.nan_to_num(np.asarray(ws[k], float)), np.nan_to_num(np.asarray(wc[k], float))
        t = np.flatnonzero(a != b)
        warm = L.warmup(k)
        sg = np.flatnonzero(np.sign(a) != np.sign(b))
        out[k] = {"warmup": warm, "bars_changed": int(len(t)), "bars_changed_past_warmup": int((t >= warm).sum()),
                  "bars_changed_inside_warmup": int((t < warm).sum()),
                  "bars_changed_in_sign": int(len(sg)), "bars_changed_in_sign_past_warmup": int((sg >= warm).sum()),
                  "first_changed_bar": int(t[0]) if len(t) else None, "last_changed_bar": int(t[-1]) if len(t) else None,
                  "first_changed_open": L.iso(ot[t[0]]) if len(t) else None,
                  "last_changed_open": L.iso(ot[t[-1]]) if len(t) else None}
        if k == "TIDE":
            out[k]["changed_bars"] = [int(x) for x in t]
    return out


# ═════════════════════════════════════════════════════════ (iii) the ledger and the box
def _same(x, y) -> bool:
    if isinstance(x, str) or isinstance(y, str):
        return str(x) == str(y)
    x, y = float(x), float(y)
    if np.isnan(x) and np.isnan(y):
        return True
    return abs(x - y) <= 1e-12 * max(1.0, abs(x), abs(y))


def _trade(r, ot) -> dict:
    d = {"setup": r["setup"], "side": int(r["side"]), "bell": r["entry_bell"], "exit_time": r["exit_time"],
         "bar_a": int(r["bar_a"]), "bar_b": int(r["bar_b"]), "bar_e": int(r["bar_e"]), "open": int(r["open"]),
         "bars": int(r["bars"]), "entry": float(r["entry"]), "exit": float(r["exit"]), "move_pct": float(r["move_pct"]),
         "weighted_pct": float(r["weighted_pct"]), "worst_pct": float(r["worst_pct"])}
    if r["setup"] in L.BOX_KIND:
        d.update({"box_birth_bar": int(r["box_birth"]), "box_birth_open": L.iso(ot[int(r["box_birth"])]),
                  "box_bottom": float(r["box_bottom"]), "box_top": float(r["box_top"]),
                  "box_death_open": None if r["box_death"] == "" else L.iso(ot[int(r["box_death"])]),
                  "ended_by_death": None if r["ended_by_death"] == "" else int(r["ended_by_death"])})
    return d


def ledger_part(ds, dc) -> dict:
    ot = ds["open_time"].to_numpy(np.int64)
    ls, lc = L.coin_ledger(SYM, ds, L.wishes(ds)), L.coin_ledger(SYM, dc, L.wishes(dc))
    key = lambda r: (r["setup"], int(r["side"]), int(r["bar_a"]))  # noqa: E731
    S = {key(r): r for r in ls.to_dict("records")}
    C = {key(r): r for r in lc.to_dict("records")}
    if len(S) != len(ls) or len(C) != len(lc):
        raise SystemExit("HALT: (setup, side, bar a) does not name a trade uniquely")
    order = lambda k: (L.SETUPS.index(k[0]), k[2])  # noqa: E731
    only_s = sorted(set(S) - set(C), key=lambda k: (k[2], order(k)))
    only_c = sorted(set(C) - set(S), key=lambda k: (k[2], order(k)))
    other, box_only = [], []
    for k in sorted(set(S) & set(C), key=order):
        if not all(_same(S[k][f], C[k][f]) for f in FIGS):
            other.append({"sealed": _trade(S[k], ot), "corrected": _trade(C[k], ot),
                          "figures_that_differ": [f for f in FIGS if not _same(S[k][f], C[k][f])]})
        elif not all(_same(S[k][f], C[k][f]) for f in BOXCOLS):
            box_only.append({"sealed": _trade(S[k], ot), "corrected": _trade(C[k], ot),
                             "box_columns_that_differ": [f for f in BOXCOLS if not _same(S[k][f], C[k][f])]})
    by = lambda df: {k: int((df["setup"] == k).sum()) for k in L.SETUPS}  # noqa: E731

    def boxes(d):
        return [{"birth_bar": b.birth, "birth_open": L.iso(ot[b.birth]), "bottom": b.bottom, "top": b.top,
                 "death_bar": b.death, "death_open": None if b.death is None else L.iso(ot[b.death])} for b in L.boxes(d)]
    bs, bc = boxes(ds), boxes(dc)
    birth = REV_BOX["birth"]
    the_s = [b for b in bs if b["birth_open"] == birth]
    the_c = [b for b in bc if b["birth_open"] == birth]
    ks = {(b["birth_bar"], b["bottom"], b["top"], b["death_bar"]) for b in bs}
    kc = {(b["birth_bar"], b["bottom"], b["top"], b["death_bar"]) for b in bc}
    # the latched ledger's ETH rows against the sealed ledger rebuilt here (a read of LEDGER_TC15.csv)
    led = L.read_ledger()
    e = led[led["symbol"] == SYM]
    latched = {(r.setup, int(r.side), int(r.bar_a), int(r.bar_e)) for r in e.itertuples()}
    mine = {(r["setup"], int(r["side"]), int(r["bar_a"]), int(r["bar_e"])) for r in ls.to_dict("records")}
    return {"trades_sealed": int(len(ls)), "trades_corrected": int(len(lc)),
            "trades_by_setup_sealed": by(ls), "trades_by_setup_corrected": by(lc),
            "open_trades_sealed": int(ls["open"].sum()), "open_trades_corrected": int(lc["open"].sum()),
            "sealed_only": [_trade(S[k], ot) for k in only_s], "corrected_only": [_trade(C[k], ot) for k in only_c],
            "on_both_with_other_figures": other, "on_both_with_only_box_columns_different": box_only,
            "the_box_sealed": the_s[0] if the_s else None, "the_box_corrected": the_c[0] if the_c else None,
            "boxes_sealed": len(bs), "boxes_corrected": len(bc),
            "boxes_on_the_sealed_tape_only": [b for b in bs if (b["birth_bar"], b["bottom"], b["top"], b["death_bar"]) not in kc],
            "boxes_on_the_corrected_tape_only": [b for b in bc if (b["birth_bar"], b["bottom"], b["top"], b["death_bar"]) not in ks],
            "latched_ledger_eth_rows": int(len(e)),
            "latched_ledger_eth_rows_equal_the_sealed_ledger_here": bool(latched == mine)}


# ═════════════════════════════════════════════════════════ (iv) the streams
def score(P, tp: dict, name: str) -> dict:
    if name == "SPRING-LONG-20":
        for s, d in tp.items():
            if not np.array_equal(P.signal(name)[s], L.wishes(d)[name]):
                raise SystemExit(f"HALT: {s}: the ruler's SPRING-LONG-20 is not B1's wish")
        return P.score(name)
    return ST.score(P, tp, name)


def streams_part(T: dict, dc) -> dict:
    out = {}
    for label, g in GROUPS:
        ts = {s: T[s] for s in L.symbols(g)}
        tc = {s: (dc if s == SYM else d) for s, d in ts.items()}
        Ps, Pc = R.Panel(ts), R.Panel(tc)
        for name in L.SETUPS:
            a = R.daily(Ps, score(Ps, ts, name)["net"])
            b = R.daily(Pc, score(Pc, tc, name)["net"])
            if not a.index.equals(b.index):
                raise SystemExit(f"HALT: {name} {label}: the two daily series do not cover the same days")
            sa, sb = R.sharpe(a), R.sharpe(b)
            x, y = a.to_numpy(), b.to_numpy()
            dif = np.flatnonzero(x != y)
            idx = a.index.to_numpy()
            out.setdefault(name, {})[label] = {
                "sealed": sa, "corrected": sb, "corrected_minus_sealed": sb - sa,
                "difference_of_rounded": round(round(sb, 3) - round(sa, 3), 3),
                "paired_interval": R.sharpe_diff_ci(y, x) if len(dif) else [0.0, 0.0],
                "sealed_interval": R.sharpe_ci(x), "corrected_interval": R.sharpe_ci(y),
                "days": int(len(a)), "days_that_differ": int(len(dif)),
                "first_day_that_differs": str(pd.Timestamp(int(idx[dif[0]]), unit="D").date()) if len(dif) else None,
                "last_day_that_differs": str(pd.Timestamp(int(idx[dif[-1]]), unit="D").date()) if len(dif) else None}
    return out


# ═════════════════════════════════════════════════════════ the claims
def claim(cid: str, text: str, reviewer, mine, ok: bool) -> dict:
    return {"id": cid, "claim": text, "reviewer": reviewer, "mine": mine, "verdict": "CONFIRMED" if ok else "REFUTED"}


def _names(trs) -> list:
    return sorted((t["setup"], t["side"], t["bell"]) for t in trs)


def claims(ev, wi, le, st) -> list:
    c = []
    # (i)
    c.append(claim("i.a", "the corrected bar is an event bar, long, on all three look-backs", [1, 1, 1],
                   ev["corrected_events_20_55_120"], ev["corrected_events_20_55_120"] == [1, 1, 1]))
    both = all(v["up"] and v["down"] for v in ev["sealed_conditions"].values())
    c.append(claim("i.b", "on the sealed tape the bar sweeps both sides and is none", {"events": [0, 0, 0], "both sides": True},
                   {"events": ev["sealed_events_20_55_120"], "both sides on each look-back": both,
                    "conditions": ev["sealed_conditions"]},
                   ev["sealed_events_20_55_120"] == [0, 0, 0] and both))
    c.append(claim("i.c", "no other event of the three look-backs changes", 0,
                   len(ev["other_bars_with_a_changed_event"]), len(ev["other_bars_with_a_changed_event"]) == 0))
    c.append(claim("i.d", "no BREAK event changes", 0, len(ev["break_events_changed"]), len(ev["break_events_changed"]) == 0))
    # (ii)
    for k, tag in (("TIDE", "ii.a"), ("BREAK", "ii.b"), ("SPRING-LONG-20", "ii.c")):
        c.append(claim(tag, f"{k}'s wish does not change on any bar past its warm-up", 0,
                       wi[k]["bars_changed_past_warmup"], wi[k]["bars_changed_past_warmup"] == 0))
    t = wi["TIDE"]
    c.append(claim("ii.d", "the trend base changes on 16 bars, all inside its warm-up", {"bars": 16, "past warm-up": 0},
                   {"bars": t["bars_changed"], "past warm-up": t["bars_changed_past_warmup"],
                    "first bar": t["first_changed_bar"], "last bar": t["last_changed_bar"], "warm-up": t["warmup"]},
                   t["bars_changed"] == 16 and t["bars_changed_past_warmup"] == 0))
    # (iii)
    c.append(claim("iii.a", "ETH's ledger has 1,340 trades on either tape", [1340, 1340],
                   [le["trades_sealed"], le["trades_corrected"]], le["trades_sealed"] == 1340 and le["trades_corrected"] == 1340))
    so, co = le["sealed_only"], le["corrected_only"]
    bx_s, bx_c = le["the_box_sealed"], le["the_box_corrected"]
    in_box = all(t.get("box_birth_open") == REV_BOX["birth"] for t in so)
    c.append(claim("iii.b", "four trades are on the sealed tape only — the four trades of the box born at the bar "
                   "opening 2020-03-16 16:00: BOX-EDGE long at the bell 2020-03-28 00:00, BOX-EDGE short 2020-07-24 "
                   "00:00, BOX-WICK short and BOX-DEVIATION short 2020-07-27 08:00",
                   [list(x) for x in sorted(REV_SEALED_ONLY)],
                   {"trades": [[t["setup"], t["side"], t["bell"], t["bars"], round(t["move_pct"], 4)] for t in so],
                    "all in the box born at that bar": in_box,
                    "trades entered in that box on the sealed tape": le["trades_in_the_box_sealed"]},
                   _names(so) == sorted(REV_SEALED_ONLY) and in_box and le["trades_in_the_box_sealed"] == 4))
    e332 = [t for t in co if (t["setup"], t["side"], t["bell"]) == REV_EDGE_332[:3]]
    in_box_c = all(t.get("box_birth_open") == REV_BOX["birth"] for t in co)
    c.append(claim("iii.c", "four trades are on the corrected tape only: BOX-EDGE short 2020-04-30 04:00, BOX-EDGE "
                   "short 2020-05-29 00:00 (332 bars), BOX-WICK short 2020-06-02 00:00, BOX-DEVIATION short 2020-06-02 16:00",
                   {"trades": [list(x) for x in sorted(REV_CORRECTED_ONLY)], "bars of BOX-EDGE short 2020-05-29": 332},
                   {"trades": [[t["setup"], t["side"], t["bell"], t["bars"], round(t["move_pct"], 4)] for t in co],
                    "bars of BOX-EDGE short 2020-05-29": e332[0]["bars"] if e332 else None,
                    "all in the box born at that bar": in_box_c},
                   _names(co) == sorted(REV_CORRECTED_ONLY) and bool(e332) and e332[0]["bars"] == 332))
    ob = le["on_both_with_other_figures"]
    one = ob[0] if len(ob) == 1 else None
    ok = bool(one) and (one["sealed"]["setup"], one["sealed"]["side"], one["sealed"]["bell"]) == \
        (REV_BOTH["setup"], REV_BOTH["side"], REV_BOTH["bell"]) and \
        one["sealed"]["bars"] == REV_BOTH["sealed"][0] and one["corrected"]["bars"] == REV_BOTH["corrected"][0] and \
        abs(one["sealed"]["move_pct"] - REV_BOTH["sealed"][1]) <= TOL_PCT + 1e-9 and \
        abs(one["corrected"]["move_pct"] - REV_BOTH["corrected"][1]) <= TOL_PCT + 1e-9
    c.append(claim("iii.d", "one trade is on both with other figures: the SWEEP long of 2020-03-08 20:00 — 36 bars and "
                   "−40.33 % sealed, 44 bars and −42.55 % corrected", REV_BOTH,
                   {"count": len(ob), "trades": [{"setup": o["sealed"]["setup"], "side": o["sealed"]["side"],
                                                  "bell": o["sealed"]["bell"],
                                                  "sealed": [o["sealed"]["bars"], o["sealed"]["move_pct"]],
                                                  "corrected": [o["corrected"]["bars"], o["corrected"]["move_pct"]]} for o in ob],
                    "on both with only box columns different": len(le["on_both_with_only_box_columns_different"])}, ok))

    def box_ok(b, want):
        return bool(b) and round(b["bottom"], 2) == want[0] and round(b["top"], 2) == want[1] and b["death_open"] == want[2]

    def box_fig(b):
        return None if not b else [b["bottom"], b["top"], b["death_open"]]
    c.append(claim("iii.e", "on the sealed tape the box born at the bar opening 2020-03-16 16:00 is 84.23 to 323.00 and "
                   "dies at the bar opening 2020-07-31 00:00", REV_BOX["sealed"], box_fig(bx_s), box_ok(bx_s, REV_BOX["sealed"])))
    c.append(claim("iii.f", "on the corrected tape that box is 84.23 to 251.80 and dies at the bar opening 2020-07-23 04:00",
                   REV_BOX["corrected"], box_fig(bx_c), box_ok(bx_c, REV_BOX["corrected"])))
    # (iv)
    for n, name in enumerate(("TIDE", "BREAK", "SPRING-LONG-20", "SWEEP", "BOX-WICK", "BOX-DEVIATION", "BOX-EDGE")):
        mine = [st[name][label]["corrected_minus_sealed"] for label, _ in GROUPS]
        ok = all(abs(m - t) <= TOL_SHARPE + 1e-9 for m, t in zip(mine, REV_SHARPE[name]))
        c.append(claim(f"iv.{'abcdefg'[n]}", f"{name}: Sharpe, corrected minus sealed, on the home five · the 17 · all 47 "
                       "(±0.005)", REV_SHARPE[name], mine, ok))
    return c


# ═════════════════════════════════════════════════════════ main
def bell_guard() -> None:
    """Start nothing heavy from two minutes before to five minutes after a four-hour UTC close: wait it out."""
    while True:
        s = int(time.time()) % 14_400
        if s >= 14_400 - 120:
            time.sleep(14_400 - s + 300)
        elif s < 300:
            time.sleep(300 - s)
        else:
            return


def build() -> dict:
    gate = G.check()                                           # I5: every seal and hash, before any read
    seals = L.check_seals(("HOME5", "FORTYTWO"))
    sha_before = sha_file(TAPE_FILE)
    T = L.tapes("ALL47")
    ds = T[SYM]
    s14 = sc14()
    value = s14["highest_high_of_the_others"]
    dc = corrected_tape(ds, value)
    holds, cells = one_cell(ds, dc, value)
    if not holds:
        raise SystemExit(f"HALT: the corrected tape is not the sealed one with one cell changed: {cells}")
    ev = events_part(ds, dc)
    wi = wishes_part(ds, dc)
    le = ledger_part(ds, dc)
    # how many trades were entered in the box on each tape (for iii.b's 'the four trades of the box')
    for tag, d in (("sealed", ds), ("corrected", dc)):
        led = L.coin_ledger(SYM, d, L.wishes(d))
        bx = le[f"the_box_{tag}"]
        le[f"trades_in_the_box_{tag}"] = int((led["box_birth"] == bx["birth_bar"]).sum()) if bx else None
    st = streams_part(T, dc)
    sha_after = sha_file(TAPE_FILE)
    if sha_after != sha_before or float(ds["high"].iloc[BAR_NO]) != 323.0:
        raise SystemExit("HALT: the sealed tape changed")
    cl = claims(ev, wi, le, st)
    refuted = [c["id"] for c in cl if c["verdict"] != "CONFIRMED"]
    return {
        "part": "D1 bad-print",
        "word": "AS THE REVIEWER FOUND" if not refuted else "DIFFERS: " + ", ".join(refuted),
        "claims": cl, "claims_confirmed": len(cl) - len(refuted), "claims_in_all": len(cl),
        "the_change": {"symbol": SYM, "snapshot": "fwd_20261225", "bar": BAR_NO, "bar_open": L.iso(BAR_MS),
                       "column": "high", "sealed_value": float(ds["high"].iloc[BAR_NO]), "corrected_value": value,
                       "sealed_bar": {k: float(ds[k].iloc[BAR_NO]) for k in ("open", "high", "low", "close")},
                       "cells_that_differ": [list(x) for x in cells], "sc14": s14,
                       "sealed_file": f"fwd_20261225/{TAPE_REL}", "sealed_file_sha256_before": sha_before,
                       "sealed_file_sha256_after": sha_after, "built": "in memory; the snapshot is not written"},
        "events": ev, "wishes": wi, "ledger": le, "streams": st,
        "readings": READINGS, "seals": gate + seals,
        "note": "Hindsight on bars both programs have seen: a description, never evidence for adopting anything.  "
                "Whatever the word, no tape in service changes.",
    }


def main(argv) -> int:
    out_dir = Path(argv[argv.index("--out-dir") + 1]) if "--out-dir" in argv else L.OUT
    bell_guard()
    obj = build()
    digest = R.dump(obj, out_dir / "BAD_PRINT.json")
    for c in obj["claims"]:
        print(f"{c['id']:6s} {c['verdict']:9s} {c['claim'][:90]}")
    print(f"bad-print: {obj['word']}  ({obj['claims_confirmed']} of {obj['claims_in_all']} sub-claims confirmed)")
    print(f"BAD_PRINT.json sha256 {digest}")
    return 0


# ═════════════════════════════════════════════════════════ F-15-7 · THE CORRECTED TAPE
def fixture_7(say) -> bool:
    """F-15-7: the corrected tape differs from the sealed tape in one cell, and that cell's new value is SC14's last
    figure; the sealed file's sha256 is unchanged.  Red legs: a tape with a second changed cell is refused and the
    second cell is named; a tape whose one cell holds another value is refused.  Writes nothing; never raises."""
    ok = True

    def leg(name: str, fn) -> bool:
        try:
            good, text = fn()
        except BaseException as e:                              # a leg that raises is a failing leg
            good, text = False, f"raised {type(e).__name__}: {e}"
        say(f"F-15-7 {name}: {'holds' if good else 'FAILS'} — {text}")
        return bool(good)

    st = {}

    def seals():
        L.check_seals(("HOME5",))
        got = sha_file(ETH5M)
        st["before"] = sha_file(TAPE_FILE)
        want = L.S13.seal_map("fwd_20261225").get(TAPE_REL)
        st["want"] = want
        return got == G.ETH5M[1] and st["before"] == want, \
            f"seal of fwd_20261225 holds; the 5-minute tape's sha256 is the gate's ({got[:16]}…); {TAPE_REL} is {st['before']}, the seal's own"
    ok &= leg("seals first", seals)

    def figure():
        s = sc14()
        st["value"] = s["highest_high_of_the_others"]
        import tierc15_screens as SC                             # the latched SC14, for a second reading of the same figure
        theirs = SC.ether_bar()["rest_high"]
        return s["bars"] == 48 and s["bars_at_that_high"] == 1 and st["value"] == theirs, \
            (f"SC14's last figure recomputed from the 5-minute tape: {s['bars']} bars, the bar at {s['printing_bar']} prints "
             f"{s['its_high']:.2f}, the highest high of the other 47 is {st['value']:.2f}; tierc15_screens.ether_bar() gives {theirs:.2f}")
    ok &= leg("SC14's last figure", figure)

    def build_it():
        st["ds"] = L.tapes("HOME5")[SYM]
        st["dc"] = corrected_tape(st["ds"], st["value"])
        return st["dc"] is not st["ds"], f"the corrected tape built in memory from the sealed one ({len(st['ds'])} bars, {len(st['ds'].columns)} columns)"
    ok &= leg("built in memory", build_it)

    def red_second():
        bad = st["dc"].copy(deep=True)
        bad.loc[BAR_NO + 1, "close"] = float(bad.loc[BAR_NO + 1, "close"]) + 0.01
        good, ch = one_cell(st["ds"], bad, st["value"])
        second = [x for x in ch if not (x[0] == BAR_NO and x[2] == "high")]
        named = len(second) == 1 and second[0][0] == BAR_NO + 1 and second[0][2] == "close"
        return (not good) and named, \
            (f"RED LEG: a tape with a second cell changed is refused ({len(ch)} cells differ) and the second is named: "
             f"bar {second[0][0]} opening {second[0][1]}, {second[0][2]}, {second[0][3]} -> {second[0][4]}" if second
             else "RED LEG: the second changed cell was not found")
    ok &= leg("red: a second changed cell", red_second)

    def red_value():
        bad = corrected_tape(st["ds"], st["value"] + 1.0)
        good, ch = one_cell(st["ds"], bad, st["value"])
        return (not good) and len(ch) == 1, \
            f"RED LEG: a tape whose one cell holds {st['value'] + 1.0:.2f}, not SC14's {st['value']:.2f}, is refused"
    ok &= leg("red: another value", red_value)

    def red_none():
        good, ch = one_cell(st["ds"], st["ds"], st["value"])
        return (not good) and len(ch) == 0, "RED LEG: the sealed tape itself (no cell changed) is refused"
    ok &= leg("red: no cell changed", red_none)

    def one():
        good, ch = one_cell(st["ds"], st["dc"], st["value"])
        x = ch[0] if ch else None
        return good, (f"{len(ch)} cell differs over every column of the tape: {SYM} bar {x[0]} opening {x[1]}, {x[2]}, "
                      f"{x[3]:.2f} -> {x[4]:.2f}, and {x[4]:.2f} is SC14's last figure" if x else "no cell differs")
    ok &= leg("one cell, SC14's value", one)

    def untouched():
        after = sha_file(TAPE_FILE)
        fresh = R.load_coin(L.SNAP_HOME, SYM)
        mem = float(st["ds"]["high"].iloc[BAR_NO])
        return after == st["before"] == st["want"] and mem == 323.0 and len(cells_changed(fresh, st["ds"])) == 0, \
            (f"the sealed file's sha256 is unchanged ({after}); the sealed tape in memory still holds {mem:.2f}; a fresh "
             f"load of the file equals it cell for cell")
    ok &= leg("the sealed file unchanged", untouched)

    say(f"F-15-7 THE CORRECTED TAPE: {'PASS' if ok else 'FAIL'}")
    return bool(ok)


if __name__ == "__main__":
    if "--fixture" in sys.argv:
        raise SystemExit(0 if fixture_7(print) else 1)
    raise SystemExit(main(sys.argv))
