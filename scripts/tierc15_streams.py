#!/usr/bin/env python
"""TIER-C15 · Part B · B4 — the streams and the two books.

Contract: exchange/queue/2026-12-26_TC15_APOLLO.md (PART B, B4).  Written from the contract's text before anything
of the reviewer's is opened (I7).  Writes research_outputs/tierc15/parts/b4.json: the 14 ST rows and the 3 BK rows.

THE STREAMS are the ruler's: P = R.Panel(<the group's tapes>), P.score(<name>)["net"], R.daily(P, net), R.sharpe.
  TIDE = the ruler's TREND BASE (its own warm-up, 1,300); BREAK, NULL, ALWAYS LONG, CARRY-FULL by their ruler names
  (warm-up 600; CARRY-FULL ranks within the panel being scored); SWEEP and the three box setups =
  P.score(<name>, warm=600, sig=<the wishes of B1, from tierc15_lib>).
  a year            the days of the daily series whose UTC date lies in that calendar year
  from 2025         R.daily(P, net, lo_ms) with lo_ms = 2025-01-01 00:00 UTC
  without its best month   the all-years daily series less the days of the calendar month with the largest sum
  at triple costs   THE RULER'S OWN ARITHMETIC WITH 15 bps: the ruler holds its cost in one module constant,
                    R.COST = 0.0005, read by R.coin_pnl at each call.  The file is not edited: for the length of one
                    P.score() call the attribute of the LOADED module is set to 0.0015 in this process's memory and
                    put back in a `finally` (triple_costs()).  Checked a second way on every stream: the 5 bps net
                    less 0.0010 x |p[t-1] - p[t-2]| from the score's own "pos" matrix; the two agree to 1e-12 or HALT.
  EXCESS            R.excess(P, "BREAK")["excess"]; "from 2025" passes the same lo_ms.

THE TWO BOOKS (T-1, T-2) on the home five, bell by bell, by the mixer's arithmetic (core/mixer.py as committed at
2635bf0, loaded by path; shares, band, warm-up from config/BOOKS.json; B and kappa from config/SIZING.json):
  at bar t, coin past warm-up:  f = wanted(shares, kappa, B, {TIDE, BREAK wishes of B1}, u, n), u = R.unit_size at t,
  n = the number of the five past warm-up at t; held moves to f only when trade(f, held, band, full_position(...));
  a coin not past warm-up holds 0.
  result[t+1] = SUM over the coins of held[t] x (r[t+1] - f_funding[t+1]) - 0.0005 x |held[t] - held[t-1]|
  daily = the sum per UTC day of a bar's open, every day from the day of the first bar at which a coin is past
  warm-up to the day of the last bar.  The books' own bookkeeping below is this tier's (nothing of the engine's
  ledger code, nothing of TIER-C13's).

Run:  ~/venvs/naiad/bin/python -B scripts/tierc15_streams.py [--out-dir DIR]
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import argparse
import contextlib
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc15_lib as L  # noqa: E402

R = L.R
ENGINE = L.OUT / "engine_2635bf0"
ENGINE_AT = "2635bf0"
LO_2025 = 1_735_689_600_000                       # 2025-01-01T00:00:00Z
YEARS = (2020, 2021, 2022, 2023, 2024, 2025, 2026)
TRIPLE = 0.0015
SIG_STREAMS = ("SWEEP", "BOX-WICK", "BOX-DEVIATION", "BOX-EDGE")        # scored with the wishes of B1
RULER_NAME = {"TIDE": "TREND BASE", "BREAK": "BREAK", "NULL": "NULL", "ALWAYS LONG": "ALWAYS LONG",
              "CARRY-FULL": "CARRY-FULL"}


# ═════════════════════════════════════════════════════════ the engine's files, as committed
def engine_files() -> dict:
    """The working copies of mixer.py, BOOKS.json, SIZING.json must be byte-equal to `git show 2635bf0:<path>`
    (a read: it writes nothing).  Returns path -> sha256.  HALT on a difference."""
    out = {}
    for rel in ("core/mixer.py", "config/BOOKS.json", "config/SIZING.json"):
        mine = (ENGINE / rel).read_bytes()
        com = subprocess.run(["git", "-C", str(Path.home() / "NaiadEngine"), "show", f"{ENGINE_AT}:{rel}"],
                             capture_output=True, check=True).stdout
        if mine != com:
            raise SystemExit(f"HALT: the working copy of {rel} is not the file committed at {ENGINE_AT}")
        out[rel] = hashlib.sha256(mine).hexdigest()
    return out


def load_mixer():
    spec = importlib.util.spec_from_file_location("tierc15_mixer_2635bf0", ENGINE / "core" / "mixer.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ═════════════════════════════════════════════════════════ the streams
@contextlib.contextmanager
def triple_costs():
    """The ruler's arithmetic with 15 bps for each change of position: the loaded module's constant, in memory, for
    the length of the block; the file on disk is never touched and the 5 bps come back whatever happens."""
    was = R.COST
    R.COST = TRIPLE
    try:
        yield
    finally:
        R.COST = was


def score(P, tp: dict, name: str) -> dict:
    if name in SIG_STREAMS:
        return P.score(name, warm=600, sig={s: L.wishes(d)[name] for s, d in tp.items()})
    return P.score(RULER_NAME[name])


def net_triple(P, tp: dict, name: str, sc5: dict) -> np.ndarray:
    """net at 15 bps by the ruler itself; asserted equal to the 5 bps net less 0.0010 x |change of position|."""
    with triple_costs():
        n3 = score(P, tp, name)["net"]
    if R.COST != 0.0005:
        raise SystemExit("HALT: the ruler's cost did not come back to 0.0005")
    pos = np.nan_to_num(sc5["pos"])                                   # p[t-1], placed on the grid
    prev = np.vstack([np.zeros((1, pos.shape[1])), pos[:-1]])         # p[t-2]
    other = sc5["net"] - (TRIPLE - 0.0005) * np.abs(pos - prev)
    both = ~np.isnan(n3)
    if (np.isnan(n3) != np.isnan(other)).any() or (both.any() and np.abs(n3[both] - other[both]).max() > 1e-12):
        raise SystemExit(f"HALT: {name}: the two ways to triple costs disagree")
    return n3


def years_of(idx) -> np.ndarray:
    return pd.to_datetime(np.asarray(idx, np.int64), unit="D").year.to_numpy()


def months_of(idx) -> np.ndarray:
    t = pd.to_datetime(np.asarray(idx, np.int64), unit="D")
    return (t.year * 12 + (t.month - 1)).to_numpy()


def without_best_month(d: pd.Series) -> tuple:
    """(the series less the days of the calendar month with the largest sum, that month as YYYY-MM)."""
    m = months_of(d.index)
    sums = pd.Series(d.to_numpy()).groupby(m).sum()
    best = int(sums.idxmax())
    return d[m != best], f"{best // 12}-{best % 12 + 1:02d}"


def year_sharpes(d: pd.Series) -> list:
    y = years_of(d.index)
    return [R.sharpe(d.to_numpy()[y == k]) for k in YEARS]


def stream_block(P, tp, name) -> dict:
    sc = score(P, tp, name)
    d = R.daily(P, sc["net"])
    d25 = R.daily(P, sc["net"], LO_2025)
    wb, best = without_best_month(d)
    d3 = R.daily(P, net_triple(P, tp, name, sc))
    # the other reading of "a year": R.daily on the year's own window (lo_ms, hi_ms)
    alt = []
    for k in YEARS:
        lo = int(pd.Timestamp(year=k, month=1, day=1).value // 1_000_000)
        hi = int(pd.Timestamp(year=k + 1, month=1, day=1).value // 1_000_000)
        alt.append(R.sharpe(R.daily(P, sc["net"], lo, hi)))
    return {"all": R.sharpe(d), "years": year_sharpes(d), "years_by_window": alt, "from2025": R.sharpe(d25),
            "without_best_month": R.sharpe(wb), "best_month": best, "triple": R.sharpe(d3), "days": int(len(d)),
            "first_day": str(pd.Timestamp(int(d.index[0]), unit="D").date()),
            "last_day": str(pd.Timestamp(int(d.index[-1]), unit="D").date()), "days_from2025": int(len(d25)),
            "daily": d}


# ═════════════════════════════════════════════════════════ the two books
def book_held(mx, book: dict, B: float, kappa: dict, tp: dict) -> dict:
    """The position held on the home five's common grid, bell by bell.  Returns grid, held (bars x coins),
    r - funding per coin on the grid, the first row at which a coin is past warm-up."""
    names = list(tp)
    shares, band, warm = book["shares"], float(book["band"]), int(book["warmup"])
    mx.check_shares(shares)
    lo = min(int(d.open_time.iloc[0]) for d in tp.values())
    hi = max(int(d.open_time.iloc[-1]) for d in tp.values())
    for s, d in tp.items():
        if int(d.open_time.iloc[-1]) != hi:
            raise SystemExit(f"HALT: {s} does not end with the others")
    grid = np.arange(lo, hi + L.MS_4H, L.MS_4H, dtype=np.int64)
    T, N = len(grid), len(names)
    row0 = [(int(tp[s].open_time.iloc[0]) - lo) // L.MS_4H for s in names]
    idx = np.full((T, N), -1, np.int64)
    for j, s in enumerate(names):
        idx[row0[j]:, j] = np.arange(len(tp[s]))
    past = idx >= warm
    n_past = past.sum(axis=1)
    w = {s: {k: L.wishes(tp[s])[k] for k in ("TIDE", "BREAK")} for s in names}
    u = {s: R.unit_size(tp[s].close.to_numpy()) for s in names}
    held = np.zeros((T, N))
    cur = [0.0] * N
    for t in range(T):
        n = int(n_past[t])
        for j, s in enumerate(names):
            if not past[t, j]:
                cur[j] = 0.0
                continue
            i = int(idx[t, j])
            wish = {k: float(w[s][k][i]) for k in w[s]}
            f = mx.wanted(shares, kappa, B, wish, float(u[s][i]), n)
            if mx.trade(f, cur[j], band, mx.full_position(shares, kappa, B, float(u[s][i]), n)):
                cur[j] = f
            held[t, j] = cur[j]
    rf = np.zeros((T, N))                                              # r[t] - f_funding[t] of the coin's bar at grid row t
    for j, s in enumerate(names):
        c = tp[s].close.to_numpy(float)
        r = np.zeros(len(c))
        r[1:] = c[1:] / c[:-1] - 1
        rf[row0[j]:, j] = r - tp[s]["f"].to_numpy(float)
    return {"grid": grid, "held": held, "rf": rf, "first": int(np.flatnonzero(n_past > 0)[0]),
            "changes": int((np.abs(np.diff(held, axis=0, prepend=0.0)) > 0).sum())}


def book_daily(bk: dict, cost: float) -> pd.Series:
    """result[t+1] = sum over the coins of held[t](r[t+1] - f[t+1]) - cost |held[t] - held[t-1]|; daily = the sum per
    UTC day of the bar's open, every day from the day of the first past-warm-up bar to the day of the last bar."""
    h = bk["held"]
    h1 = np.vstack([np.zeros((1, h.shape[1])), h[:-1]])               # held[t-1] at row t
    h2 = np.vstack([np.zeros((2, h.shape[1])), h[:-2]])               # held[t-2] at row t
    res = (h1 * bk["rf"] - cost * np.abs(h1 - h2)).sum(axis=1)        # the result AT row t (the contract's bar t+1)
    day = bk["grid"] // R.MS_DAY
    f = bk["first"]
    s = pd.Series(res[f:]).groupby(day[f:]).sum()
    return s.reindex(np.arange(day[f], day[-1] + 1), fill_value=0.0)


def deepest_loss(d, zero_start: bool = False) -> float:
    cs = np.cumsum(np.asarray(d, float))
    top = np.maximum.accumulate(cs)
    if zero_start:
        top = np.maximum(top, 0.0)
    return float((top - cs).max())


def longest_under(d, zero_start: bool = False) -> int:
    cs = np.cumsum(np.asarray(d, float))
    top = np.maximum.accumulate(cs)
    if zero_start:
        top = np.maximum(top, 0.0)
    best = run = 0
    for under in (cs < top).tolist():
        run = run + 1 if under else 0
        best = max(best, run)
    return int(best)


def swing(d) -> float:
    return float(np.asarray(d, float).std() * np.sqrt(365))           # the population sd


def weeks_positive(d: pd.Series) -> tuple:
    wk = (np.asarray(d.index, np.int64) + 3) // 7                     # day 0 = Thursday 1970-01-01; Monday starts a week
    s = pd.Series(d.to_numpy()).groupby(wk).sum()
    return float((s > 0).mean() * 100), int(len(s))


def months_positive(d: pd.Series) -> tuple:
    s = pd.Series(d.to_numpy()).groupby(months_of(d.index)).sum()
    return float((s > 0).mean() * 100), int(len(s))


def book_figures(d: pd.Series, d3: pd.Series) -> dict:
    wp, wn = weeks_positive(d)
    mp, mn = months_positive(d)
    wb, best = without_best_month(d)
    return {"sharpe": R.sharpe(d), "swing_pct": swing(d) * 100, "deepest_pct": deepest_loss(d) * 100,
            "longest_under": longest_under(d), "weeks_pct": wp, "weeks": wn, "months_pct": mp, "months": mn,
            "without_best_month": R.sharpe(wb), "best_month": best, "triple": R.sharpe(d3),
            "deepest_pct_zero_start": deepest_loss(d, True) * 100, "longest_under_zero_start": longest_under(d, True),
            "sum_pct": float(d.sum() * 100)}


# ═════════════════════════════════════════════════════════ main
def main(out_dir: str | None = None) -> str:
    seals = L.check_seals(("HOME5", "FORTYTWO"))
    eng = engine_files()
    groups = {"F17": L.tapes("F17"), "N30": L.tapes("N30"), "ALL47": L.tapes("ALL47"), "HOME5": L.tapes("HOME5")}
    P = {g: R.Panel(tp) for g, tp in groups.items()}
    rows, other, figures = {}, {}, {"streams": {}, "books": {}}

    def blk(g, name):
        b = stream_block(P[g], groups[g], name)
        figures["streams"][f"{name} {g}"] = {k: v for k, v in b.items() if k != "daily"}
        return b

    # ── the four long rows
    targets_long = {
        "ST BREAK F17": ("BREAK", "F17", [1.74, 1.44, 3.39, 1.06, 1.51, 2.46, 1.83, 1.63, 1.71, 1.68, 1.57]),
        "ST BREAK N30": ("BREAK", "N30", [1.61, 2.21, 2.55, 0.31, 3.01, 1.52, 0.82, 0.53, 0.66, 1.59, 1.48]),
        "ST TIDE F17": ("TIDE", "F17", [0.95, 1.52, 1.52, 0.43, 0.32, 1.24, 0.59, 1.19, 0.91, 0.83, 0.64]),
        "ST TIDE N30": ("TIDE", "N30", [0.73, 0.63, 1.16, 0.69, 1.20, 0.96, 0.06, 0.53, 0.30, 0.65, 0.48]),
    }
    blocks = {}
    for rid, (name, g, tgt) in targets_long.items():
        b = blocks[(name, g)] = blk(g, name)
        mine = [b["all"]] + b["years"] + [b["from2025"], b["without_best_month"], b["triple"]]
        grp = "the 17" if g == "F17" else "the 30"
        rows[rid] = L.row(f"{name}, {grp}: Sharpe all years · 2020 … 2026 · from 2025 · without its best month · "
                          "at triple costs", tgt, [0.02] * 11, mine,
                          f"best month dropped: {b['best_month']}; daily series {b['first_day']} … {b['last_day']} "
                          f"({b['days']} days)")
        other[rid] = {"years by R.daily(P, net, <year start>, <year end>)": b["years_by_window"]}

    # ── the short rows
    targets_short = {
        "ST SWEEP": ("SWEEP", [-0.73, -0.86, -0.54, 0.02]),
        "ST BOX-WICK": ("BOX-WICK", [-0.75, -0.47, -0.57, -0.63]),
        "ST BOX-DEVIATION": ("BOX-DEVIATION", [-0.58, -0.25, 0.38, -1.06]),
        "ST BOX-EDGE": ("BOX-EDGE", [-0.80, -0.64, -1.09, -1.05]),
        "ST NULL": ("NULL", [1.35, 0.91, 0.59, -0.42]),
        "ST ALWAYS LONG": ("ALWAYS LONG", [0.76, 0.37, -0.01, -0.70]),
        "ST CARRY-FULL": ("CARRY-FULL", [0.94, 1.50, 0.24, 1.22]),
    }
    for rid, (name, tgt) in targets_short.items():
        a, b = blk("F17", name), blk("N30", name)
        rows[rid] = L.row(f"{name}: Sharpe all years, the 17 · the 30 // from 2025, the 17 · the 30", tgt, [0.02] * 4,
                          [a["all"], b["all"], a["from2025"], b["from2025"]])

    c47 = blk("ALL47", "CARRY-FULL")
    rows["ST CARRY-47"] = L.row("CARRY-FULL ranked across all 47: Sharpe all years · 2026 · at triple costs",
                                [1.78, -0.12, 0.71], [0.02] * 3, [c47["all"], c47["years"][YEARS.index(2026)], c47["triple"]],
                                f"daily series {c47['first_day']} … {c47['last_day']} ({c47['days']} days)")
    other["ST CARRY-47"] = {"2026 by R.daily(P, net, 2026-01-01, 2027-01-01)": c47["years_by_window"][YEARS.index(2026)]}

    for rid, g, tgt in (("ST EXCESS F17", "F17", [1.03, 1.76]), ("ST EXCESS N30", "N30", [1.13, 1.51])):
        e_all, e_25 = R.excess(P[g], "BREAK"), R.excess(P[g], "BREAK", LO_2025)
        figures["streams"][f"EXCESS {g}"] = {"all": e_all, "from2025": e_25}
        grp = "the 17" if g == "F17" else "the 30"
        rows[rid] = L.row(f"EXCESS of BREAK over the null, {grp}: all years · from 2025", tgt, [0.05] * 2,
                          [e_all["excess"], e_25["excess"]],
                          f"RA BREAK {e_all['ra']:.4f} − RA NULL {e_all['ra_null']:.4f}; from 2025 "
                          f"{e_25['ra']:.4f} − {e_25['ra_null']:.4f}")

    # ── the two books
    mx = load_mixer()
    books = json.loads((ENGINE / "config" / "BOOKS.json").read_text(encoding="utf-8"))
    sizing = json.loads((ENGINE / "config" / "SIZING.json").read_text(encoding="utf-8"))
    if abs(books["cost_per_change"] - 0.0005) > 0:
        raise SystemExit("HALT: BOOKS.json's cost per change is not 0.0005")
    home = groups["HOME5"]
    fig, dser = {}, {}
    for name in ("T-1", "T-2"):
        bk = books["books"][name]
        if [L.short_name(s) for s in home] != bk["coins"] or bk["band"] != 0.1 or bk["warmup"] != 1300:
            raise SystemExit(f"HALT: book {name} is not the home five with band 0.1 and warm-up 1,300")
        h = book_held(mx, bk, float(sizing["B"][name]), sizing["kappa"], home)
        d, d3 = book_daily(h, 0.0005), book_daily(h, TRIPLE)
        dser[name] = d
        fig[name] = book_figures(d, d3)
        fig[name].update({"days": int(len(d)), "first_day": str(pd.Timestamp(int(d.index[0]), unit="D").date()),
                          "last_day": str(pd.Timestamp(int(d.index[-1]), unit="D").date()),
                          "changes_of_position": h["changes"], "shares": bk["shares"], "B": float(sizing["B"][name])})
    days = dser["T-1"].index
    if not days.equals(dser["T-2"].index):
        raise SystemExit("HALT: the two books do not share their days")
    hold_own = R.daily(P["HOME5"], P["HOME5"].score("ALWAYS LONG", 1300)["net"])
    hold = hold_own.reindex(days, fill_value=0.0)
    scale = swing(dser["T-1"]) / swing(hold)
    hf = {"sharpe": R.sharpe(hold), "swing_pct": swing(hold) * 100, "deepest_pct_own_swing": deepest_loss(hold) * 100,
          "scale_to_T1": scale, "deepest_pct_at_T1_swing": deepest_loss(hold * scale) * 100,
          "longest_under": longest_under(hold), "longest_under_zero_start": longest_under(hold, True),
          "deepest_pct_at_T1_swing_zero_start": deepest_loss(hold * scale, True) * 100,
          "days_of_its_own": int(len(hold_own)), "days_lacking": int(len(days.difference(hold_own.index))),
          "days_outside_the_books": int(len(hold_own.index.difference(days)))}
    fig["HOLD"] = hf
    figures["books"] = fig
    figures["kappa"] = sizing["kappa"]
    t1, t2 = fig["T-1"], fig["T-2"]
    span = f"days {t1['first_day']} … {t1['last_day']} ({t1['days']} days)"
    rows["BK1"] = L.row("books T-1 · T-2 on the home five: Sharpe · yearly swing % · deepest loss from a high % · "
                        "longest stretch under a high, days",
                        [1.156, 19.9, 16.0, 301, 1.601, 19.8, 17.4, 241], [0.005, 0.1, 0.1, "exact"] * 2,
                        [t1["sharpe"], t1["swing_pct"], t1["deepest_pct"], t1["longest_under"],
                         t2["sharpe"], t2["swing_pct"], t2["deepest_pct"], t2["longest_under"]], span)
    rows["BK2"] = L.row("T-1 · T-2: weeks (Monday to Sunday) with a positive sum, % of all weeks · weeks · months "
                        "positive, % of all months · months · Sharpe without the best month · Sharpe at triple costs",
                        [42.5, 351, 56.8, 81, 1.05, 0.96, 45.6, 351, 59.3, 81, 1.49, 1.44],
                        [0.1, "exact", 0.1, "exact", 0.02, 0.02] * 2,
                        [t1["weeks_pct"], t1["weeks"], t1["months_pct"], t1["months"], t1["without_best_month"], t1["triple"],
                         t2["weeks_pct"], t2["weeks"], t2["months_pct"], t2["months"], t2["without_best_month"], t2["triple"]],
                        f"best month dropped: T-1 {t1['best_month']}, T-2 {t2['best_month']}; the counts of weeks and "
                        "months ('of 351', 'of 81') are compared exactly")
    rows["BK3"] = L.row("HOLD (the ruler's ALWAYS LONG on the home five, warm-up 1,300, on the books' days): Sharpe · "
                        "deepest loss from a high at T-1's yearly swing % · longest stretch under a high, days // "
                        "T-1 minus HOLD · T-2 minus HOLD · T-2 minus T-1 (Sharpes)",
                        [0.809, 39.8, 837, 0.35, 0.79, 0.44], [0.005, 0.2, "exact", 0.01, 0.01, 0.01],
                        [hf["sharpe"], hf["deepest_pct_at_T1_swing"], hf["longest_under"],
                         t1["sharpe"] - hf["sharpe"], t2["sharpe"] - hf["sharpe"], t2["sharpe"] - t1["sharpe"]],
                        f"HOLD's own yearly swing {hf['swing_pct']:.2f} %, scaled by {scale:.4f}; HOLD lacks "
                        f"{hf['days_lacking']} of the books' days")
    other["BK1"] = {"running maximum started at 0 (deepest %, longest days), T-1 · T-2":
                    [t1["deepest_pct_zero_start"], t1["longest_under_zero_start"],
                     t2["deepest_pct_zero_start"], t2["longest_under_zero_start"]]}
    other["BK3"] = {"running maximum started at 0 (deepest % at T-1's swing, longest days)":
                    [hf["deepest_pct_at_T1_swing_zero_start"], hf["longest_under_zero_start"]],
                    "HOLD's deepest loss at its own swing %": hf["deepest_pct_own_swing"]}

    readings = [
        "TIDE's stream is P.score('TREND BASE') at the ruler's own warm-up for it (1,300); BREAK, NULL, ALWAYS LONG and "
        "CARRY-FULL are P.score(<name>) at the ruler's 600; SWEEP and the boxes are P.score(<name>, warm=600, sig=wishes of B1).",
        "A year's Sharpe = R.sharpe over the days of the all-years daily series dated in that year; the other reading "
        "(R.daily on the year's own window) is in other_readings.",
        "'Without its best month' drops the days of the one calendar month whose sum of daily results is the largest "
        "(the days leave the series; they are not set to 0).",
        "'At triple costs': the ruler's constant COST is set to 0.0015 in the loaded module for one P.score() call and "
        "restored (the file is not edited); checked against net − 0.0010 × |p[t−1] − p[t−2]| from the score's pos matrix.",
        "CARRY-47 is P.score('CARRY-FULL') on a panel of all 47 tapes; its 2026 is the 2026 days of that daily series.",
        "The books: a coin past warm-up is one whose own bar number is 1,300 or more; n counts such coins among the five "
        "at that bell; the held position before the first bell is 0; the cost of the first move is charged.",
        "The running maximum is that of the cumulative sum itself (no 0 before the first day); the reading with a 0 "
        "start is in other_readings.",
        "A week is Monday to Sunday UTC; the first and the last week are counted though partial; a week or month is "
        "positive when its sum is above zero.",
        "The counts 'of 351' and 'of 81' in BK2 are taken as figures of the cell and compared exactly.",
        "BK3's differences of Sharpes are taken at full precision, not from the rounded figures.",
        "HOLD is scaled (by T-1's yearly swing over its own) for its deepest loss alone; its Sharpe and its longest "
        "stretch are of the unscaled series (scaling changes neither).",
    ]
    obj = {"rows": rows, "readings": readings, "other_readings": other, "figures": figures, "seals": seals,
           "engine_files_sha256": eng}
    path = (Path(out_dir) if out_dir else L.PARTS) / "b4.json"
    sha = R.dump(obj, path)
    for rid, r in rows.items():
        print(f"{rid:18s} {r['verdict']:8s} " + " ".join("%.4f" % m if isinstance(m, float) else str(m) for m in r["mine"]))
    print(f"SAME {sum(r['verdict'] == 'SAME' for r in rows.values())} of {len(rows)} · {path} sha256 {sha}")
    return sha


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=None)
    main(ap.parse_args().out_dir)
