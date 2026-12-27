#!/usr/bin/env python
"""TIER-C15 · B3 · the screens, rebuilt blind.

Contract: exchange/queue/2026-12-26_TC15_APOLLO.md (PART B, B3).  Written from the contract's text before anything
of the reviewer's is opened (I7).  Calls the gate's seal checks first (I5), then recomputes the ledger in memory
with the core library (scripts/tierc15_lib.py: L.build_ledger(); the written CSV is NOT read, so nothing here
depends on a file's order or on its rounding) and writes research_outputs/tierc15/parts/b3.json, rows SC1 … SC14.
A rerun writes the same bytes (I6): the only random draws are SC8's, seeded.

  ~/venvs/naiad/bin/python -B scripts/tierc15_screens.py [--out-dir DIR]     (DIR: a rerun copy for F-15-9)
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import tierc15_lib as L
import tierc15_gate as G
import tierc14_lib as T14L

R = L.R
SNAP_TC12 = L.SNAPS / "tc12_20261008"
SNAP_HL = L.SNAPS / "hl_20261225"
ETH5M = L.SNAPS / G.ETH5M[0]
BAR_1010 = int(pd.Timestamp("2025-10-10T20:00:00Z").value // 10**6)        # the open of SC4's bar, ms
Y2026 = int(pd.Timestamp("2026-01-01T00:00:00Z").value // 10**6)
BAR_ETH = int(pd.Timestamp("2020-03-13T00:00:00Z").value // 10**6)
SEED = R.SEED                                                               # 20261225, the ruler's own seed
DRAWS = 20_000
ODD_RANGE, ODD_GAP, ODD_WICK, BIG_CLOSE = 0.30, 0.03, 0.15, 0.25
BOXES = tuple(L.BOX_KIND)

READINGS = [
    "The ledger is recomputed in memory with L.build_ledger() (full-precision floats); LEDGER_TC15.csv is not read.",
    "Rows over trades are over CLOSED trades (the contract's rule) unless said; the open-included figure is under "
    "`other_readings` where it changes one.",
    "SC1: 'repeating the bar before' = open, high, low and close each equal to the bar before's own (the first bar "
    "of a tape has none before it); 'no volume' = volume == 0.",
    "SC2: 'over' is strict (range > 0.30, gap > 0.03, a wick > 0.15), each a fraction of the close before; a tape's "
    "first bar has no close before it and cannot be odd.  The at-or-over reading is under `other_readings`.",
    "SC3: 'moved more than 25 %' = |close / pc − 1| > 0.25, either direction.",
    "SC4: 'low at least 30 % under the open' = low / open − 1 <= −0.30 (the edge included); median over the coins "
    "that have the bar; the cell is read as six figures, the deepest's coin being the sixth (compared as text).",
    "SC5: 'has that bar's low as its bottom' = the box alive at bar a has box_bottom equal, as a float, to the low "
    "of the coin's bar opening 2025-10-10 20:00 UTC.  Tolerance 'exact; ±1; exact; ±0.5' read as: coins and trades "
    "exact, the sum ±1, BOX-EDGE's trades exact, mean bars ±0.5.",
    "SC6: a box = (coin, bottom, top); 'entered when older than 500 bars' = at least one closed trade entered in it "
    "with age (a − birth) > 500; 'top more than 3× bottom' = top > 3 × bottom, strict.  Other readings (box named "
    "by its birth bar; age >= 500 / >= 1000) under `other_readings`.",
    "SC7: BREAK's closed trades; the bar is the trade's bar a; 'passed 30 %' = (high − low) / pc > 0.30; losers = "
    "move <= 0.",
    "SC8–SC10: closed BREAK trades; weekday and year are the entry bell's, UTC; winners % = move > 0; the gap = "
    "mean swings of Sunday's trades minus mean swings of the other six days'.  SC9 'through 2024' = bell year "
    "<= 2024, 'from 2025' = bell year >= 2025.",
    f"SC8's chance: the distinct UTC dates of all closed BREAK entry bells; each draw takes, without replacement, as "
    f"many dates as there are distinct Sunday dates (numpy default_rng({SEED}), one permutation of the dates per draw, "
    f"its first k taken); statistic = mean swings of the trades on the drawn dates minus the mean of the rest; "
    f"{DRAWS} draws; chance = share of draws at or below the real gap.",
    "SC10: 'same bell' counts open trades too (B1's rule) while the trades counted are the closed ones; 'share %' is "
    "of the closed BREAK trades; 'distinct bells' are the distinct entry bells of the closed trades with a same "
    "bell of 20 or more.",
    "SC11: pd.read_parquet of <the coin's snapshot>/funding/<symbol>.parquet (fwd_20261225 for the home five, "
    "tc13_20261225 for the 42), every row counted as fetched (no de-duplication, no trimming to the tape); rate in "
    "per cent = funding_rate × 100; 'of half a per cent or more' = |rate %| >= 0.5; 'negative among' = rate < 0; "
    "BNB's share = its prints with rate == 0 over all its prints.",
    "SC12: R.load_coin on both snapshots; the bars both hold are matched by open time; two cells differ when "
    "|a − b| > 1e-9 × max(|a|, |b|); 'prices' = open, high, low, close; the bar's funding is the loader's f.  The "
    "signs of the seven wishes are compared at the same open time over the bars of the tape sealed on 8 October "
    "whose own bar number is at or past the setup's warm-up (600; TIDE 1,300); a bar counts once however many "
    "setups differ on it.  'Bars holding the changed prices' = a coin's bars with at least one changed price cell "
    "(bars are numbered on each coin's own tape); the other reading (distinct bar opening times, whatever the coin) "
    "is under `other_readings`.",
    "SC13: the 17 in the contract's order (the home five, then the twelve) against the markets in the contract's "
    "order; on each venue BREAK = R.hold(R.break_events(d, 20), 18), trades by B1's rule on the venue's own tape "
    "(warm-up 600 of its own bars), closed, bar a opening at or after 2026-01-01 00:00 UTC; entry gap in bps = "
    "|HL entry / Binance entry − 1| × 10,000; move gap = |HL move − Binance move| in per cent points; same length "
    "= the matched pairs with equal bars, over the matched pairs.",
    "SC14: the 48 five-minute bars opening 2020-03-13 00:00 … 03:55 UTC; the bar that prints the high is the one "
    "with the highest high; 'the three bars before and the three after' are its six neighbours; 'the other "
    "5-minute bars' are the 47 that are not it.",
]


def pct(x) -> float:
    return 100.0 * float(np.mean(x)) if len(x) else float("nan")


def mean(x) -> float:
    return float(np.mean(x)) if len(x) else float("nan")


# ═════════════════════════════════════════════════════════ SC1–SC4 · the bars
def bar_facts(T: dict) -> pd.DataFrame:
    """Every bar of the 47 tapes with the screen's quantities (NaN where a bar has no bar before it)."""
    out = []
    for s, d in T.items():
        o, h, l, c, v = (d[k].to_numpy(float) for k in ("open", "high", "low", "close", "volume"))
        pc = np.concatenate([[np.nan], c[:-1]])
        rep = np.zeros(len(d), bool)
        rep[1:] = (o[1:] == o[:-1]) & (h[1:] == h[:-1]) & (l[1:] == l[:-1]) & (c[1:] == c[:-1])
        out.append(pd.DataFrame({
            "symbol": s, "coin": L.short_name(s), "bar": np.arange(len(d)), "open_ms": d["open_time"].to_numpy(np.int64),
            "open": o, "high": h, "low": l, "close": c, "volume": v,
            "range": (h - l) / pc, "gap": np.abs(o / pc - 1),
            "wick_lo": (np.minimum(o, c) - l) / pc, "wick_hi": (h - np.maximum(o, c)) / pc,
            "cmove": np.abs(c / pc - 1), "repeat": rep}))
    return pd.concat(out, ignore_index=True)


def odd_flags(B: pd.DataFrame, strict: bool = True) -> tuple:
    gt = (lambda a, x: a > x) if strict else (lambda a, x: a >= x)
    by_range = gt(B["range"], ODD_RANGE).to_numpy()
    by_wick = (gt(B["wick_lo"], ODD_WICK) | gt(B["wick_hi"], ODD_WICK)).to_numpy()
    by_gap = gt(B["gap"], ODD_GAP).to_numpy()
    return by_range | by_wick | by_gap, by_range, by_wick, by_gap


# ═════════════════════════════════════════════════════════ SC8 · the chance
def sunday_gap(t: pd.DataFrame) -> float:
    sun = t["weekday"].to_numpy() == 6
    return mean(t["swings"].to_numpy()[sun]) - mean(t["swings"].to_numpy()[~sun])


def sunday_chance(t: pd.DataFrame) -> dict:
    g = t.groupby("date")["swings"].agg(["sum", "count"]).sort_index()
    wd = pd.to_datetime(g.index).weekday.to_numpy()
    s, n = g["sum"].to_numpy(float), g["count"].to_numpy(float)
    k, nd = int((wd == 6).sum()), len(g)
    S, N = s.sum(), n.sum()
    real = s[wd == 6].sum() / n[wd == 6].sum() - s[wd != 6].sum() / n[wd != 6].sum()
    rng = np.random.default_rng(SEED)
    stat = np.empty(DRAWS)
    for i in range(DRAWS):
        pick = rng.permutation(nd)[:k]
        a, b = s[pick].sum(), n[pick].sum()
        stat[i] = a / b - (S - a) / (N - b)
    return {"dates": nd, "sunday_dates": k, "draws": DRAWS, "seed": SEED, "real_gap": float(real),
            "at_or_below": int((stat <= real).sum()), "chance": float((stat <= real).mean()),
            "chance_strictly_below": float((stat < real).mean()),
            "draws_mean": float(stat.mean()), "draws_sd": float(stat.std())}


# ═════════════════════════════════════════════════════════ SC12 · two fetches of the twelve
def differs(a, b) -> np.ndarray:
    a, b = np.asarray(a, float), np.asarray(b, float)
    return np.abs(a - b) > 1e-9 * np.maximum(np.abs(a), np.abs(b))


def two_fetches() -> dict:
    cells = ("open", "high", "low", "close", "volume", "f")
    per, tot = {}, {k: 0 for k in cells}
    price_bars = sign_bars = sign_bars_all = common = 0
    changed, price_times = [], set()
    for s in L.OTHER12:
        old = R.load_coin(SNAP_TC12, s)                       # as sealed on 8 October
        new = L.tapes("OTHER12")[s]                           # as fetched on 25 December
        oo, on = old["open_time"].to_numpy(np.int64), new["open_time"].to_numpy(np.int64)
        both, io, inn = np.intersect1d(oo, on, return_indices=True)
        common += len(both)
        d = {k: differs(old[k].to_numpy()[io], new[k].to_numpy()[inn]) for k in cells}
        for k in cells:
            tot[k] += int(d[k].sum())
        pb = d["open"] | d["high"] | d["low"] | d["close"]
        price_bars += int(pb.sum())
        price_times |= set(int(x) for x in both[pb])
        anyc = pb | d["volume"] | d["f"]
        for j in np.flatnonzero(anyc):
            changed.append({"coin": L.short_name(s), "bar_open": L.iso(both[j]),
                            "cells": [k for k in cells if d[k][j]],
                            "old": [float(old[k].to_numpy()[io][j]) for k in cells if d[k][j]],
                            "new": [float(new[k].to_numpy()[inn][j]) for k in cells if d[k][j]]})
        wo, wn = L.wishes(old), L.wishes(new)
        dif = np.zeros(len(both), bool)
        dif_all = np.zeros(len(both), bool)
        for setup in L.SETUPS:
            so, sn = np.sign(np.nan_to_num(wo[setup]))[io], np.sign(np.nan_to_num(wn[setup]))[inn]
            dif |= (so != sn) & (io >= L.warmup(setup))
            dif_all |= so != sn
        sign_bars += int(dif.sum())
        sign_bars_all += int(dif_all.sum())
        per[L.short_name(s)] = {"bars_sealed": int(len(old)), "bars_fetched": int(len(new)), "bars_both": int(len(both)),
                                "sealed_only": int(len(old) - len(both)), "same_first_bar": bool(oo[0] == on[0]),
                                "cells": {k: int(d[k].sum()) for k in cells}, "price_bars": int(pb.sum()),
                                "sign_bars": int(dif.sum())}
    prices = tot["open"] + tot["high"] + tot["low"] + tot["close"]
    return {"all": prices + tot["volume"] + tot["f"], "volumes": tot["volume"], "prices": prices, "funding": tot["f"],
            "price_bars": price_bars, "price_bar_times": [L.iso(x) for x in sorted(price_times)], "sign_bars": sign_bars, "sign_bars_all_common_bars": sign_bars_all,
            "bars_both": common, "per_coin": per, "changed": changed}


# ═════════════════════════════════════════════════════════ SC13 · two venues
def break_2026(d) -> pd.DataFrame:
    w = R.hold(R.break_events(d, 20), 18)
    ot = d["open_time"].to_numpy(np.int64)
    rows = [{"bell": t["entry_bell_ms"], "entry": t["entry"], "move": 100 * t["move"], "bars": t["bars"], "open": t["open"]}
            for t in L.trades(d, w, L.WARM) if ot[t["a"]] >= Y2026]
    return pd.DataFrame(rows, columns=["bell", "entry", "move", "bars", "open"])


def two_venues() -> dict:
    T = L.tapes("F17")
    pairs, per = [], {}
    nb = nh = ob = oh = 0
    for s, m in zip(L.symbols("F17"), G.HL17):
        h = T14L.load_hl(SNAP_HL, m)
        b_all, h_all = break_2026(T[s]), break_2026(h)
        ob, oh = ob + int(b_all["open"].sum()), oh + int(h_all["open"].sum())
        b, hh = b_all[~b_all["open"].astype(bool)], h_all[~h_all["open"].astype(bool)]
        j = b.merge(hh, on="bell", suffixes=("_b", "_h"))
        nb, nh = nb + len(b), nh + len(hh)
        for r in j.itertuples():
            pairs.append((L.short_name(s), r.bell, r.entry_h / r.entry_b - 1, r.move_h - r.move_b, r.bars_h == r.bars_b))
        per[L.short_name(s)] = {"market": m, "hl_bars": int(len(h)), "hl_first_bar": L.iso(h["open_time"].iloc[0]),
                                "hl_filled_bars": int(h.attrs.get("missing", 0)), "binance": int(len(b)),
                                "hyperliquid": int(len(hh)), "both": int(len(j))}
    P = pd.DataFrame(pairs, columns=["coin", "bell", "entry_gap", "move_gap", "same_len"])
    return {"both": len(P), "binance_only": nb - len(P), "hl_only": nh - len(P),
            "entry_bps": float(np.median(np.abs(P["entry_gap"])) * 1e4), "move_gap": float(np.median(np.abs(P["move_gap"]))),
            "same_len": pct(P["same_len"]), "per_coin": per, "open_binance": ob, "open_hyperliquid": oh,
            "mean_signed_entry_bps": float(P["entry_gap"].mean() * 1e4), "mean_signed_move_gap": float(P["move_gap"].mean())}


# ═════════════════════════════════════════════════════════ SC14 · one bar of Ether
def ether_bar() -> dict:
    k = pd.read_parquet(ETH5M).sort_values("open_time").reset_index(drop=True)
    ot = k["open_time"].to_numpy(np.int64)
    w = k[(ot >= BAR_ETH) & (ot < BAR_ETH + L.MS_4H)].reset_index(drop=True)
    hi, lo = w["high"].to_numpy(float), w["low"].to_numpy(float)
    i = int(np.argmax(hi))
    near = [j for j in range(i - 3, i + 4) if j != i and 0 <= j < len(w)]
    rest = [j for j in range(len(w)) if j != i]
    return {"bars": int(len(w)), "index": i, "ties_for_high": int((hi == hi[i]).sum()),
            "time": pd.Timestamp(int(w["open_time"].iloc[i]), unit="ms").strftime("%H:%M"),
            "high": float(hi[i]), "near_low": float(lo[near].min()), "near_high": float(hi[near].max()),
            "rest_high": float(hi[rest].max()), "neighbours": len(near),
            "bar_open": float(w["open"].iloc[i]), "bar_low": float(lo[i]), "bar_close": float(w["close"].iloc[i]),
            "four_hour_high_without_it": float(hi[rest].max())}


# ═════════════════════════════════════════════════════════ main
def main(argv) -> int:
    out_dir = Path(argv[argv.index("--out-dir") + 1]) if "--out-dir" in argv else None
    for line in G.check():                                   # I5: every seal and hash, before any read
        print(line)
    for line in L.check_seals():
        print(line)
    T = L.tapes("ALL47")
    rows, other = {}, {}

    # ── SC1–SC3
    B = bar_facts(T)
    rows["SC1"] = L.row("bars on the 47 tapes · bars with no volume · bars repeating the bar before (open, high, low, "
                        "close all equal) · bars with high = low", [529882, 0, 7, 1], ["exact"] * 4,
                        [len(B), int((B["volume"] == 0).sum()), int(B["repeat"].sum()), int((B["high"] == B["low"]).sum())])
    odd, by_r, by_w, by_g = odd_flags(B)
    rows["SC2"] = L.row("odd bars (range > 30 %, or a wick > 15 %, or an opening gap > 3 %, each of the close before): "
                        "all · by range · by wick · by gap", [621, 446, 415, 3], ["exact"] * 4,
                        [int(odd.sum()), int(by_r.sum()), int(by_w.sum()), int(by_g.sum())])
    o2 = odd_flags(B, strict=False)
    other["SC2 at-or-over (>=)"] = [int(x.sum()) for x in o2]
    big = (B["cmove"] > BIG_CLOSE).to_numpy()
    rows["SC3"] = L.row("bars whose close moved more than 25 % from the close before: all · of them not among the odd bars",
                        [125, 10], ["exact"] * 2, [int(big.sum()), int((big & ~odd).sum())])
    other["SC3 at-or-over (>= 25 %)"] = [int((B["cmove"] >= BIG_CLOSE).sum()), int(((B["cmove"] >= BIG_CLOSE).to_numpy() & ~odd).sum())]
    odd_by_year = B[odd].assign(year=pd.to_datetime(B.loc[odd, "open_ms"], unit="ms").dt.year).groupby("year").size()

    # ── SC4
    X = B[B["open_ms"] == BAR_1010].copy()
    X["drop"] = 100 * (X["low"] / X["open"] - 1)
    deep = X.sort_values(["drop", "coin"]).iloc[0]
    rows["SC4"] = L.row("the bar opening 2025-10-10 20:00 UTC: coins that have it · low at least 30 % under the open · "
                        "at least 50 % · median low against open % · deepest % and its coin",
                        [47, 43, 36, -66.1, -87.6, "ORDI"], ["exact", "exact", "exact", 0.1, 0.1, "exact"],
                        [len(X), int((X["drop"] <= -30).sum()), int((X["drop"] <= -50).sum()), float(X["drop"].median()),
                         float(deep["drop"]), str(deep["coin"])])
    other["SC4 strictly under (<)"] = [int((X["drop"] < -30).sum()), int((X["drop"] < -50).sum())]
    low1010 = dict(zip(X["symbol"], X["low"]))

    # ── the ledger, recomputed
    LG = L._when(L.build_ledger(), "entry_bell_ms")
    closed = LG[LG["open"] == 0]
    bx = closed[closed["setup"].isin(BOXES)].copy()
    bx_all = LG[LG["setup"].isin(BOXES)].copy()

    # ── SC5
    def sc5(t):
        hit = t[t["box_bottom"].astype(float).to_numpy() == t["symbol"].map(low1010).astype(float).to_numpy()]
        e = hit[hit["setup"] == "BOX-EDGE"]
        return [int(hit["symbol"].nunique()), len(hit), float(hit["move_pct"].sum()), len(e), mean(e["bars"])], hit
    m5, hit5 = sc5(bx)
    rows["SC5"] = L.row("closed box trades (three setups) whose box has that bar's low as its bottom: coins · trades · "
                        "sum of their moves % // BOX-EDGE among them: trades · mean bars",
                        [39, 157, -198.5, 91, 272.4], ["exact", "exact", 1, "exact", 0.5], m5)
    other["SC5 open trades included"] = sc5(bx_all)[0]
    sc5_by_setup = {k: int((hit5["setup"] == k).sum()) for k in BOXES}

    # ── SC6
    def sc6(t, key, strict=True):
        g = t.groupby(key).agg(age=("box_age", "max"), bottom=("box_bottom", "first"), top=("box_top", "first"))
        over = (lambda x: g["age"] > x) if strict else (lambda x: g["age"] >= x)
        return [len(g), int(over(500).sum()), int(over(1000).sum()), int((g["top"] > 3 * g["bottom"]).sum()),
                pct(t["box_top"].to_numpy(float) > 2 * t["box_bottom"].to_numpy(float))]
    for c in ("box_age", "box_bottom", "box_top", "box_birth"):
        bx[c] = bx[c].astype(float)
        bx_all[c] = bx_all[c].astype(float)
    rows["SC6"] = L.row("distinct boxes (a box is its coin, bottom and top) in which a closed trade was entered · of "
                        "them, boxes entered when older than 500 bars · than 1,000 · boxes with top more than 3× bottom "
                        "// share of closed box trades in a box with top more than 2× bottom %",
                        [1904, 154, 47, 76, 14.4], ["exact"] * 4 + [0.1], sc6(bx, ["symbol", "box_bottom", "box_top"]))
    other["SC6 a box named by coin and birth bar"] = sc6(bx, ["symbol", "box_birth"])
    other["SC6 age >= 500 / >= 1000"] = sc6(bx, ["symbol", "box_bottom", "box_top"], strict=False)
    other["SC6 open trades included"] = sc6(bx_all, ["symbol", "box_bottom", "box_top"])

    # ── SC7
    rng_a = B.set_index(["symbol", "bar"])["range"]

    def sc7(t):
        r = rng_a.reindex(pd.MultiIndex.from_arrays([t["symbol"], t["bar_a"]])).to_numpy()
        wide = r > ODD_RANGE
        return [int(wide.sum()), int((t["move_pct"].to_numpy()[wide] <= 0).sum()), mean(t["move_pct"].to_numpy()[wide]),
                mean(t["move_pct"].to_numpy()[~wide])]
    brk = closed[closed["setup"] == "BREAK"]
    brk_all = LG[LG["setup"] == "BREAK"]
    rows["SC7"] = L.row("BREAK trades entered at the close of a bar whose range (high − low) passed 30 % of the close "
                        "before: count · losers among them · mean move % // all other BREAK trades: mean move %",
                        [24, 18, -10.10, 3.07], ["exact", "exact", 0.02, 0.02], sc7(brk))
    other["SC7 open trades included"] = sc7(brk_all)

    # ── SC8
    def sc8(t):
        sun = t["weekday"].to_numpy() == 6
        mv, sw = t["move_pct"].to_numpy(), t["swings"].to_numpy()
        return [int(sun.sum()), pct(mv[sun] > 0), mean(sw[sun]), pct(mv[~sun] > 0), mean(sw[~sun])]
    rows["SC8"] = L.row("BREAK trades entered at a bell on a Sunday (UTC): count · winners % · mean swings // on the "
                        "other six days: winners % · mean swings", [361, 35.2, -0.008, 49.9, 0.423],
                        ["exact", 0.1, 0.005, 0.1, 0.005], sc8(brk))
    other["SC8 open trades included"] = sc8(brk_all)
    chance = sunday_chance(brk)
    chance["between_0.002_and_0.008"] = bool(0.002 <= chance["chance"] <= 0.008)
    chance["the_reviewers_reading"] = 0.004
    rows["SC8"]["notes"] = (f"the chance (reported, not a target): {chance['chance']:.5f} "
                            f"({chance['at_or_below']} of {DRAWS} draws at or below the real gap {chance['real_gap']:.6f}); "
                            f"{'inside' if chance['between_0.002_and_0.008'] else 'OUTSIDE'} 0.002–0.008")
    by_weekday = {str(k): [int(len(v)), pct(v["move_pct"] > 0), mean(v["swings"])] for k, v in brk.groupby("weekday")}

    # ── SC9
    rows["SC9"] = L.row("the same gap (Sunday minus the other days, mean swings) on the 17 · on the 30 · entered through "
                        "2024 · entered from 2025", [-0.426, -0.443, -0.294, -0.838], [0.005] * 4,
                        [sunday_gap(brk[brk["group"] == "17"]), sunday_gap(brk[brk["group"] == "30"]),
                         sunday_gap(brk[brk["year"] <= 2024]), sunday_gap(brk[brk["year"] >= 2025])])
    other["SC9 open trades included"] = [sunday_gap(brk_all[brk_all["group"] == "17"]), sunday_gap(brk_all[brk_all["group"] == "30"]),
                                         sunday_gap(brk_all[brk_all["year"] <= 2024]), sunday_gap(brk_all[brk_all["year"] >= 2025])]

    # ── SC10
    def sc10(t, col="same_bell"):
        one = t[col].to_numpy() == 1
        mv, sw = t["move_pct"].to_numpy(), t["swings"].to_numpy()
        many = t[t[col] >= 20]
        return [pct(one), pct(mv[one] > 0), mean(sw[one]), pct(mv[~one] > 0), mean(sw[~one]), len(many),
                int(many["entry_bell_ms"].nunique())]
    rows["SC10"] = L.row("BREAK trades alone at their bell (same bell = 1): share % · winners % · mean swings // not "
                         "alone: winners % · mean swings // with a same bell of 20 or more: trades · distinct bells",
                         [40.4, 44.3, 0.194, 51.1, 0.502, 92, 4], [0.1, 0.1, 0.005, 0.1, 0.005, "exact", "exact"], sc10(brk))
    b2 = brk.copy()
    b2["same_bell_closed"] = b2.groupby("entry_bell_ms")["symbol"].transform("count")
    other["SC10 same bell counted over closed trades only"] = sc10(b2, "same_bell_closed")
    other["SC10 open trades included"] = sc10(brk_all)
    many = brk[brk["same_bell"] >= 20]
    bells20 = {L.iso(k): int(len(v)) for k, v in many.groupby("entry_bell_ms")}

    # ── SC11
    n_all = n_half = n_one = n_neg = 0
    bnb = [0, 0]
    per_f = {}
    for s in L.symbols("ALL47"):
        fd = pd.read_parquet(L.snapshot_of(s) / "funding" / f"{s}.parquet")
        p = fd["funding_rate"].to_numpy(float) * 100
        half = np.abs(p) >= 0.5
        n_all, n_half, n_one, n_neg = n_all + len(p), n_half + int(half.sum()), n_one + int((np.abs(p) >= 1).sum()), n_neg + int((half & (p < 0)).sum())
        if half.any():
            per_f[L.short_name(s)] = int(half.sum())
        if s == "BNBUSDT":
            bnb = [int((p == 0).sum()), len(p)]
    rows["SC11"] = L.row("funding prints on the 47 tapes · of half a per cent or more · of 1 % or more · negative among "
                         "the half-per-cent ones // BNB's prints that are exactly zero %",
                         [288485, 262, 70, 253, 49.9], ["exact"] * 4 + [0.1],
                         [n_all, n_half, n_one, n_neg, 100.0 * bnb[0] / bnb[1]])

    # ── SC12
    tf = two_fetches()
    rows["SC12"] = L.row("cells that differ between the twelve as sealed on 8 October and as fetched on 25 December, on "
                         "the bars both hold: all · volumes · prices · bars holding the changed prices // bars on which "
                         "any of the seven setups' position sign differs", [36, 30, 6, 1, 0], ["exact"] * 5,
                         [tf["all"], tf["volumes"], tf["prices"], tf["price_bars"], tf["sign_bars"]],
                         notes=f"funding cells that differ: {tf['funding']}; bars both hold: {tf['bars_both']}.  'bars holding "
                               f"the changed prices' is counted as a coin's bars (a bar belongs to one coin's tape): "
                               f"{tf['price_bars']}.  The other reading, distinct bar opening times across the twelve: "
                               f"{len(tf['price_bar_times'])} ({', '.join(tf['price_bar_times'])}).  The reading written before "
                               f"the target was looked at is kept (I8).")
    other["SC12 bars holding the changed prices = distinct bar opening times across the twelve"] = [len(tf["price_bar_times"])]
    other["SC12 signs compared over every common bar (warm-up included)"] = [tf["sign_bars_all_common_bars"]]

    # ── SC13
    tv = two_venues()
    rows["SC13"] = L.row("BREAK on the 17 in 2026, Binance against Hyperliquid, closed trades matched by coin and entry "
                         "bell: on both · Binance only · Hyperliquid only // median absolute entry-price gap, bps · "
                         "median absolute move gap % · same length %", [243, 16, 18, 5.5, 0.06, 95.1],
                         ["exact", "exact", "exact", 0.2, 0.01, 0.5],
                         [tv["both"], tv["binance_only"], tv["hl_only"], tv["entry_bps"], tv["move_gap"], tv["same_len"]])

    # ── SC14
    eb = ether_bar()
    rows["SC14"] = L.row("Ether, the 4-hour bar opening 2020-03-13 00:00 UTC, read on the 5-minute tape: the bar that "
                         "prints the high (open time) · that high · lowest low and highest high of the three bars before "
                         "and the three after · the highest high of the 4-hour bar's other 5-minute bars",
                         ["02:35", 323.00, 89.00, 120.00, 140.00], ["exact"] * 5,
                         [eb["time"], eb["high"], eb["near_low"], eb["near_high"], eb["rest_high"]])

    extra = {
        "other_readings": other,
        "sc2_odd_bars_by_year_of_open": {str(int(k)): int(v) for k, v in odd_by_year.items()},
        "sc4_per_coin_low_against_open_pct": {r.coin: float(r.drop) for r in X.sort_values("coin").itertuples()},
        "sc5_trades_by_setup": sc5_by_setup,
        "sc5_coins": sorted(hit5["coin"].unique().tolist()),
        "sc8_chance": chance,
        "sc8_by_weekday_count_winners_swings": by_weekday,
        "sc10_bells_of_20_or_more": bells20,
        "sc11_half_per_cent_prints_by_coin": per_f,
        "sc11_bnb_zero_prints_of_all": bnb,
        "sc12": {k: v for k, v in tf.items()},
        "sc13": tv,
        "sc14": eb,
        "ledger_source": "L.build_ledger() recomputed in memory; closed BREAK trades used: %d" % len(brk),
    }
    if out_dir is None:
        sha = L.write_part("b3", rows, READINGS, **extra)
        where = L.PARTS / "b3.json"
    else:
        obj = {"rows": rows, "readings": READINGS}
        obj.update(extra)
        where = out_dir / "b3.json"
        sha = R.dump(obj, where)
    for k, v in rows.items():
        print(f"{k:5s} {v['verdict']:8s} mine {v['mine']}  target {v['target']}")
    print(f"SC8 chance {chance['chance']:.5f}  between 0.002 and 0.008: {chance['between_0.002_and_0.008']}")
    print(f"{sum(v['verdict'] == 'SAME' for v in rows.values())} of {len(rows)} SAME")
    print(f"wrote {where}  sha256 {sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
