#!/usr/bin/env python
"""TIER-C15 · Part D · D3 (monster-guard) and D4 (sunday, the repetition).

Contract: exchange/queue/2026-12-26_TC15_APOLLO.md (PART D, D3 and D4).  Run after the latch.  Nothing latched is
changed: the Part B library is imported, never edited.  Writes
    research_outputs/tierc15/MONSTER_GUARD.json      D3
    research_outputs/tierc15/SUNDAY.json             D4, the repetition (the test itself is D5's)

THE WALK (one change to BREAK, run once per idea).  ev = R.break_events(d, 20) on a tape (1 on an event bar).
Bars are walked in order from bar 0, keeping the changed setup's OWN wish.  An event at bar t is DROPPED when
<the test holds at bar t> AND the changed wish at bar t-1 is 0; every other event is kept; the changed wish is
R.hold(<kept events>, 18).  (With a hold of 18, the wish at t-1 is 0 exactly when no kept event lies in bars
t-18 … t-1; self_check() proves this shortcut against the literal bar-by-bar walk on all 47 tapes.)
  D3's test   (high[t] - low[t]) / close[t-1] > 0.30
  D4's test   the UTC weekday of the bar's close time (open_time + 4h) is W

THE STREAMS are the ruler's, scored as tierc15_streams.py scores SWEEP:
    P = R.Panel(<group's tapes>);  P.score("BREAK", warm=600, sig=<wishes per coin>)["net"];  R.daily;  R.sharpe.
Checked first, per group, or HALT: BREAK's own unchanged wish passed this way gives P.score("BREAK") bit for bit.
Intervals (I3): R.sharpe_ci(daily) and R.sharpe_diff_ci(<changed daily>, <original daily>) — 1,000 draws,
seed 20261225, 90 %.

THE REVIEWER'S FIGURES compared here are those printed in the contract's own text (D3, D4); nothing under
_reviewer_box/ is opened by this program.

Run:  ~/venvs/naiad/bin/python -B scripts/tierc15_guards.py [--out-dir DIR]
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc15_lib as L  # noqa: E402

R = L.R
HOLD = 18
WIDE = 0.30
WARM = L.WARM                                            # 600
GROUPS = (("17", "F17"), ("30", "N30"), ("47", "ALL47"))
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")      # weekday 0 … 6

# The reviewer's figures, as the contract's text prints them.
REV_D3 = {"events": 6826, "dropped": 25, "per_year": {"2021": 9, "2022": 1, "2023": 3, "2024": 11, "2026": 1},
          "open_a_trade": 24, "lower": 19, "mean": -11.51, "median": -10.89,
          "diff": {"17": (-0.017, -0.061, 0.015), "30": (0.027, 0.003, 0.057), "47": (0.007, -0.022, 0.032)}}
REV_D4 = {"Monday": (850, (-0.112, -0.264, 0.035), (-0.005, -0.123, 0.123)),
          "Tuesday": (576, (0.038, -0.098, 0.178), (0.045, -0.060, 0.163)),
          "Wednesday": (540, (-0.143, -0.298, 0.005), (-0.039, -0.181, 0.137)),
          "Thursday": (631, (-0.144, -0.250, -0.038), (-0.195, -0.307, -0.087)),
          "Friday": (613, (-0.067, -0.216, 0.106), (-0.057, -0.188, 0.072)),
          "Saturday": (539, (0.028, -0.067, 0.125), (-0.131, -0.254, -0.003)),
          "Sunday": (421, (0.072, -0.041, 0.216), (0.054, -0.042, 0.172))}


# ═════════════════════════════════════════════════════════ the walk
def walk(ev, test, also_inside: bool = False):
    """(kept events, dropped bars).  ev: 1 on an event bar; test: bool per bar.  An event at t is dropped when
    test[t] and the changed wish at t-1 is 0 (no kept event in t-18 … t-1).
    also_inside=True is the self-check's RED walk: it drops every event whose test holds, standing trade or not."""
    ev = np.asarray(ev, float)
    kept = np.zeros(len(ev))
    dropped, last = [], None
    for t in np.flatnonzero(ev != 0).tolist():
        flat = last is None or t - last > HOLD                  # wish[t-1] == 0
        if test[t] and (flat or also_inside):
            dropped.append(t)
            continue
        kept[t] = ev[t]
        last = t
    return kept, dropped


def walk_literal(ev, test):
    """The contract's sentence, bar by bar: the wish is rebuilt as the walk goes and read at t-1."""
    ev = np.asarray(ev, float)
    n = len(ev)
    kept, wish = np.zeros(n), np.zeros(n)
    dropped, age = [], None                                     # age of the last kept event at the bar just done
    for t in range(n):
        prev = wish[t - 1] if t else 0.0
        if ev[t] != 0:
            if test[t] and prev == 0:
                dropped.append(t)
            else:
                kept[t] = ev[t]
                age = -1
        if age is not None:
            age += 1
            wish[t] = 1.0 if age <= HOLD - 1 else 0.0
    return kept, dropped, wish


def wide_test(d) -> tuple:
    """(test, range as a fraction of the close before).  No close before bar 0: no test there."""
    c = d["close"].to_numpy(float)
    rng = (d["high"] - d["low"]).to_numpy(float)
    frac = np.full(len(c), np.nan)
    frac[1:] = rng[1:] / c[:-1]
    with np.errstate(invalid="ignore"):
        return frac > WIDE, frac


def close_weekday(d) -> np.ndarray:
    """UTC weekday of each bar's close time (open_time + 4h): Monday 0 … Sunday 6."""
    t = d["open_time"].to_numpy(np.int64) + L.MS_4H
    return ((t // 86_400_000 + 3) % 7).astype(int)              # 1970-01-01 was a Thursday (3)


def open_weekday(d) -> np.ndarray:
    return ((d["open_time"].to_numpy(np.int64) // 86_400_000 + 3) % 7).astype(int)


# ═════════════════════════════════════════════════════════ scoring
def group_tapes(T: dict) -> dict:
    return {g: {s: T[s] for s in L.symbols(key)} for g, key in GROUPS}


def daily_of(P, sig: dict) -> pd.Series:
    return R.daily(P, P.score("BREAK", warm=WARM, sig=sig)["net"])


def same_matrix(a, b) -> bool:
    a, b = np.asarray(a), np.asarray(b)
    return a.shape == b.shape and bool(np.array_equal(a, b, equal_nan=True))


def check_own_wish(P, tp: dict, wish: dict) -> dict:
    """BREAK's own unchanged wish through P.score(..., warm=600, sig=...) must be P.score("BREAK") bit for bit."""
    a = P.score("BREAK")
    b = P.score("BREAK", warm=WARM, sig={s: wish[s] for s in tp})
    out = {k: same_matrix(a[k], b[k]) for k in ("net", "gross", "held", "past", "pos")}
    out["wish_is_the_rulers"] = all(bool(np.array_equal(wish[s], P.signal("BREAK")[s])) for s in tp)
    da, db = R.daily(P, a["net"]), R.daily(P, b["net"])
    out["daily"] = bool(da.index.equals(db.index) and np.array_equal(da.to_numpy(), db.to_numpy()))
    return out


def trade_figures(T: dict, wish: dict, syms) -> dict:
    """Closed trades (B1's rule, warm-up 600), winners, mean move, and the worst trade by its move."""
    rows = []
    for s in syms:
        d = T[s]
        for t in L.trades(d, wish[s], WARM):
            rows.append((s, t))
    closed = [(s, t) for s, t in rows if not t["open"]]
    mv = np.array([t["move"] for _, t in closed])
    s, w = min(closed, key=lambda st: (st[1]["move"], st[0], st[1]["a"]))
    s2, w2 = min(closed, key=lambda st: (st[1]["worst"], st[0], st[1]["a"]))
    return {"trades_open_included": len(rows), "closed": len(closed), "winners": int((mv > 0).sum()),
            "mean_move_pct": float(100 * mv.mean()), "median_move_pct": float(100 * np.median(mv)),
            "worst_trade": {"coin": L.short_name(s), "bar_a": w["a"], "entry_bell": L.iso(w["entry_bell_ms"]),
                            "exit_time": L.iso(w["exit_ms"]), "bars": w["bars"], "move_pct": 100 * w["move"],
                            "worst_point_pct": 100 * w["worst"]},
            "deepest_worst_point": {"coin": L.short_name(s2), "bar_a": w2["a"], "entry_bell": L.iso(w2["entry_bell_ms"]),
                                    "bars": w2["bars"], "move_pct": 100 * w2["move"], "worst_point_pct": 100 * w2["worst"]}}


def diff_block(d_new: pd.Series, d_old: pd.Series) -> dict:
    if not d_new.index.equals(d_old.index):
        raise SystemExit("HALT: the changed stream and the original do not share their days")
    return {"sharpe": R.sharpe(d_new), "sharpe_ci": R.sharpe_ci(d_new),
            "minus_break": R.sharpe(d_new) - R.sharpe(d_old), "minus_break_ci": R.sharpe_diff_ci(d_new, d_old)}


def trio(target, mine_diff, mine_ci, what) -> dict:
    return L.row(what, list(target), [0.005, 0.01, 0.01], [mine_diff, mine_ci[0], mine_ci[1]])


# ═════════════════════════════════════════════════════════ the shared base
def base():
    seals = L.check_seals(("HOME5", "FORTYTWO"))
    T = L.tapes("ALL47")
    ev = {s: R.break_events(d, 20) for s, d in T.items()}
    wish = {s: R.hold(ev[s], HOLD) for s in T}
    for s, d in T.items():
        if not np.array_equal(wish[s], L.wishes(d)["BREAK"]):
            raise SystemExit(f"HALT: {s}: R.hold(R.break_events) is not the library's BREAK wish")
    gt = group_tapes(T)
    P = {g: R.Panel(tp) for g, tp in gt.items()}
    own = {g: check_own_wish(P[g], gt[g], wish) for g in P}
    if not all(all(v.values()) for v in own.values()):
        raise SystemExit(f"HALT: BREAK's own wish passed as sig does not reproduce P.score('BREAK'): {own}")
    d0 = {g: R.daily(P[g], P[g].score("BREAK")["net"]) for g in P}
    return {"seals": seals, "T": T, "ev": ev, "wish": wish, "gt": gt, "P": P, "own": own, "d0": d0}


# ═════════════════════════════════════════════════════════ D3
def d3(B: dict) -> dict:
    T, ev, wish, gt, P, d0 = B["T"], B["ev"], B["wish"], B["gt"], B["P"], B["d0"]
    wish_g, events, in_warm, wide_events = {}, [], 0, 0
    n_events = n_events_all = 0
    for s, d in T.items():
        test, frac = wide_test(d)
        kept, dropped = walk(ev[s], test)
        wish_g[s] = R.hold(kept, HOLD)
        n_events += int((ev[s][WARM:] != 0).sum())
        n_events_all += int((ev[s] != 0).sum())
        wide_events += int(((ev[s] != 0) & test)[WARM:].sum())
        c = d["close"].to_numpy(float)
        ot = d["open_time"].to_numpy(np.int64)
        starts = {t["a"]: t for t in L.trades(d, wish[s], WARM)}
        for t in dropped:
            if t < WARM:
                in_warm += 1
                continue
            mv = float(100 * (c[t + 18] / c[t] - 1)) if t + 18 <= len(c) - 1 else None
            tr = starts.get(t)
            events.append({
                "coin": L.short_name(s), "symbol": s, "group": L.group2(s), "bar": int(t),
                "bar_open": L.iso(ot[t]), "bar_close": L.iso(ot[t] + L.MS_4H),
                "year_of_close": int(pd.Timestamp(int(ot[t] + L.MS_4H), unit="ms").year),
                "year_of_open": int(pd.Timestamp(int(ot[t]), unit="ms").year),
                "range_of_close_before": float(frac[t]), "close_before": float(c[t - 1]),
                "high": float(d["high"].iloc[t]), "low": float(d["low"].iloc[t]), "close": float(c[t]),
                "move_18_bars_pct": mv,
                "break_wish_before": float(wish[s][t - 1]),
                "opens_a_trade_in_break": bool(tr is not None),
                "break_trade": None if tr is None else {"bars": tr["bars"], "move_pct": 100 * tr["move"],
                                                        "worst_point_pct": 100 * tr["worst"], "open": bool(tr["open"])},
            })
    mv = np.array([e["move_18_bars_pct"] for e in events if e["move_18_bars_pct"] is not None])
    per_year = {}
    per_year_open = {}
    for e in events:
        per_year[str(e["year_of_close"])] = per_year.get(str(e["year_of_close"]), 0) + 1
        per_year_open[str(e["year_of_open"])] = per_year_open.get(str(e["year_of_open"]), 0) + 1
    opens = sum(e["opens_a_trade_in_break"] for e in events)
    flat_before = sum(e["break_wish_before"] == 0 for e in events)

    groups = {}
    for g, key in GROUPS:
        syms = L.symbols(key)
        dg = daily_of(P[g], {s: wish_g[s] for s in syms})
        blk = diff_block(dg, d0[g])
        groups[g] = {
            "BREAK": {"sharpe": R.sharpe(d0[g]), "sharpe_ci": R.sharpe_ci(d0[g]), **trade_figures(T, wish, syms)},
            "BREAK-G": {"sharpe": blk["sharpe"], "sharpe_ci": blk["sharpe_ci"], **trade_figures(T, wish_g, syms)},
            "BREAK-G_minus_BREAK": blk["minus_break"], "paired_ci": blk["minus_break_ci"],
            "days": int(len(dg)), "days_that_differ": int((dg.to_numpy() != d0[g].to_numpy()).sum()),
            "dropped_past_warmup": sum(e["symbol"] in syms for e in events),
        }
    d17, d30 = groups["17"]["BREAK-G_minus_BREAK"], groups["30"]["BREAK-G_minus_BREAK"]
    c17, c30 = groups["17"]["paired_ci"], groups["30"]["paired_ci"]
    if d17 > 0.05 and d30 > 0.05 and c17[0] > 0 and c30[0] > 0:
        word = "HELPS"
    elif d17 < -0.05 or d30 < -0.05:
        word = "HURTS"
    else:
        word = "INSURANCE ONLY"

    years = sorted(set(REV_D3["per_year"]) | set(per_year))
    rows = {
        "D3-1 events past warm-up": L.row("BREAK events past warm-up on the 47 tapes", [REV_D3["events"]], ["exact"], [n_events]),
        "D3-2 dropped": L.row("events dropped past warm-up", [REV_D3["dropped"]], ["exact"], [len(events)]),
        "D3-3 per year": L.row("dropped per year (the year of the bar's close) " + " ".join(years),
                               [REV_D3["per_year"].get(y, 0) for y in years], ["exact"] * len(years),
                               [per_year.get(y, 0) for y in years]),
        "D3-4 open a trade": L.row("of the dropped, open a trade in BREAK", [REV_D3["open_a_trade"]], ["exact"], [opens]),
        "D3-5 lower 18 bars later": L.row("stood lower 18 bars later · mean % · median %",
                                          [REV_D3["lower"], REV_D3["mean"], REV_D3["median"]], ["exact", 0.02, 0.02],
                                          [int((mv < 0).sum()), float(mv.mean()), float(np.median(mv))]),
    }
    for g, _ in GROUPS:
        rows[f"D3-6 BREAK-G minus BREAK, the {g}"] = trio(REV_D3["diff"][g], groups[g]["BREAK-G_minus_BREAK"],
                                                         groups[g]["paired_ci"], f"BREAK-G minus BREAK · its paired interval, the {g}")
    same = sum(r["verdict"] == "SAME" for r in rows.values())
    return {
        "what": "D3 monster-guard: BREAK-G = BREAK, but an event on a bar whose range is over 0.30 of the close before does not OPEN a trade",
        "word": word,
        "rule": "HELPS if BREAK-G minus BREAK is above +0.05 on the 17 and on the 30 and both paired intervals lie wholly above zero; HURTS if below -0.05 on either; otherwise INSURANCE ONLY",
        "against_the_reviewer": f"{same} of {len(rows)} SAME",
        "rows": rows,
        "break_events_past_warmup_47": n_events,
        "break_events_all_bars_47": n_events_all,
        "wide_bar_events_past_warmup_47": wide_events,
        "dropped_past_warmup": len(events),
        "dropped_inside_warmup": in_warm,
        "dropped_per_year_of_close": per_year,
        "dropped_per_year_of_open": per_year_open,
        "dropped_that_open_a_trade_in_break": opens,
        "dropped_with_break_flat_the_bar_before": flat_before,
        "dropped_with_18_bars_after": int(len(mv)),
        "dropped_lower_18_bars_later": int((mv < 0).sum()),
        "dropped_move_18_mean_pct": float(mv.mean()),
        "dropped_move_18_median_pct": float(np.median(mv)),
        "dropped_events": events,
        "groups": groups,
        "own_wish_reproduces_the_ruler": B["own"],
        "seals": B["seals"],
        "readings": [
            "The walk starts at bar 0 of each tape, so an event dropped inside the warm-up changes the wish that the walk carries into bar 600; such drops are counted apart (dropped_inside_warmup) and are not in the 'past warm-up' figures.",
            "'Range over 0.30 of the close before' = (high[t] - low[t]) / close[t-1] > 0.30, strictly.",
            "'Past warm-up' = the event's bar number is 600 or more.",
            "'Opens a trade in BREAK' = the bar is the entry bar a of a trade of plain BREAK by B1's rule (warm-up 600, an open trade counts). The other reading — plain BREAK's wish is 0 at the bar before — is dropped_with_break_flat_the_bar_before.",
            "A dropped event's year is the year of its bar's close (the bell a trade would enter on); the count by the bar's open is beside it (dropped_per_year_of_open).",
            "'Stood lower' = close[t+18] < close[t]; mean and median are over the dropped events that have 18 bars after them.",
            "'The worst trade' = the closed trade with the lowest move (before costs and funding); the closed trade with the deepest worst point is beside it (deepest_worst_point).",
            "Closed trades, winners and moves are B1's rule applied to each wish with warm-up 600 (L.trades).",
            "wide_bar_events_past_warmup_47 counts every BREAK event past warm-up on a bar over 0.30, dropped or not: the ones not dropped fell inside a standing BREAK-G trade.",
        ],
    }


# ═════════════════════════════════════════════════════════ D4
def d4(B: dict) -> dict:
    T, ev, gt, P, d0 = B["T"], B["ev"], B["gt"], B["P"], B["d0"]
    wd = {s: close_weekday(d) for s, d in T.items()}
    wd_open = {s: open_weekday(d) for s, d in T.items()}
    days, rows, differs = {}, {}, []
    for k, name in enumerate(DAYS):
        wish_w, refused, refused_warm, on_day, per_group = {}, 0, 0, 0, {"17": 0, "30": 0}
        refused_open_reading = 0
        for s in T:
            kept, dropped = walk(ev[s], wd[s] == k)
            wish_w[s] = R.hold(kept, HOLD)
            past = [t for t in dropped if t >= WARM]
            refused += len(past)
            refused_warm += len(dropped) - len(past)
            per_group[L.group2(s)] += len(past)
            on_day += int(((ev[s] != 0) & (wd[s] == k))[WARM:].sum())
            _, dr2 = walk(ev[s], wd_open[s] == k)
            refused_open_reading += sum(t >= WARM for t in dr2)
        blk = {}
        for g in ("17", "30"):
            dw = daily_of(P[g], {s: wish_w[s] for s in gt[g]})
            blk[g] = diff_block(dw, d0[g])
        days[name] = {
            "refused_past_warmup_47": refused, "refused_past_warmup_by_group": per_group,
            "refused_inside_warmup": refused_warm, "events_on_the_day_past_warmup_47": on_day,
            "kept_inside_a_standing_trade": on_day - refused,
            "refused_if_the_weekday_were_the_bars_open": refused_open_reading,
            "17": blk["17"], "30": blk["30"],
        }
        n, a17, a30 = REV_D4[name]
        r = L.row(f"{name}: refused · the 17: BREAK-W minus BREAK, its paired interval · the 30: the same",
                  [n, *a17, *a30], ["exact", 0.005, 0.01, 0.01, 0.005, 0.01, 0.01],
                  [refused, blk["17"]["minus_break"], *blk["17"]["minus_break_ci"],
                   blk["30"]["minus_break"], *blk["30"]["minus_break_ci"]])
        rows[f"D4-{k + 1} {name}"] = r
        if r["verdict"] != "SAME":
            labels = ("refused", "17 change", "17 low end", "17 high end", "30 change", "30 low end", "30 high end")
            tol = r["tolerance"]
            bad = [labels[i] for i, dd in enumerate(r["difference"])
                   if dd is None or (dd != 0 if tol[i] == "exact" else abs(dd) > tol[i] + 1e-9)]
            differs.append(f"{name} ({', '.join(bad)})")
    word = "AS THE REVIEWER FOUND" if not differs else "DIFFERS: " + "; ".join(differs)
    best17 = max(DAYS, key=lambda n: days[n]["17"]["minus_break"])
    best30 = max(DAYS, key=lambda n: days[n]["30"]["minus_break"])
    return {
        "what": "D4 sunday, the repetition: for each weekday W, BREAK-W = BREAK, but an event on a bar whose close time falls on W (UTC) does not OPEN a trade",
        "word": word,
        "against_the_reviewer": f"{sum(r['verdict'] == 'SAME' for r in rows.values())} of {len(rows)} SAME",
        "rows": rows,
        "days": days,
        "break": {g: {"sharpe": R.sharpe(d0[g]), "sharpe_ci": R.sharpe_ci(d0[g]), "days": int(len(d0[g]))} for g in ("17", "30")},
        "best_day_to_skip": {"17": best17, "30": best30},
        "break_events_past_warmup_47": int(sum((e[WARM:] != 0).sum() for e in ev.values())),
        "own_wish_reproduces_the_ruler": B["own"],
        "seals": B["seals"],
        "readings": [
            "A bar's close time is its open_time + 4h; a bar opening Saturday 20:00 UTC closes on Sunday 00:00 and is a Sunday bar. The count with the weekday of the bar's OPEN in its place is beside each day (refused_if_the_weekday_were_the_bars_open); no stream is scored on that reading.",
            "The walk is D3's: an event on W is refused only when BREAK-W's own wish is 0 at the bar before; an event on W inside a standing BREAK-W trade is kept and renews it (kept_inside_a_standing_trade).",
            "The walk starts at bar 0; refusals inside the warm-up are counted apart.",
            "Seven weekdays are seven separate single changes, each scored once; the seven refused counts do not add to all events.",
        ],
    }


# ═════════════════════════════════════════════════════════ the self-check
def self_check(say, B: dict | None = None) -> bool:
    """Writes no file.  Legs: (1) a hand-made walk; (2) the shortcut walk = the literal bar-by-bar walk on all 47,
    for the guard and for Sunday; (3) a test that never holds gives BREAK's own wish; (4) BREAK's own wish as sig
    reproduces P.score('BREAK'); RED: a walk that drops every wide-bar event, also inside a standing trade, gives
    another count and another wish."""
    ok = True
    try:
        # (1) by hand: events at 5, 10, 30, 40, 70; the test holds at 5, 10, 40, 70.
        ev = np.zeros(100)
        ev[[5, 10, 30, 40, 70]] = 1
        test = np.zeros(100, bool)
        test[[5, 10, 40, 70]] = True
        kept, dropped = walk(ev, test)
        # 5: flat, dropped. 10: flat (5 was dropped), dropped. 30: kept (no test). 40: test, but the wish stands
        # (30 … 47), kept, renews to 57. 70: flat since 58, dropped.
        hand = dropped == [5, 10, 70] and np.flatnonzero(kept).tolist() == [30, 40]
        w = R.hold(kept, HOLD)
        hand &= np.flatnonzero(w).tolist() == list(range(30, 58))
        say(f"guards self-check 1 · the walk by hand: dropped {dropped}, kept {np.flatnonzero(kept).tolist()}, "
            f"wish held bars {int(np.flatnonzero(w)[0])}…{int(np.flatnonzero(w)[-1])} — {'PASS' if hand else 'FAIL'}")
        ok &= bool(hand)
        _, red = walk(ev, test, also_inside=True)
        red_fails = red != [5, 10, 70]
        say(f"guards self-check 1 RED · dropping inside a standing trade too gives {red}, not [5, 10, 70] — "
            f"{'the red leg FAILS as it must' if red_fails else 'RED LEG DID NOT FAIL'}")
        ok &= bool(red_fails)

        B = B or base()
        T, evs, wish = B["T"], B["ev"], B["wish"]
        # (2) shortcut = literal, all 47, both tests
        bad = []
        for s, d in T.items():
            for label, test in (("wide", wide_test(d)[0]), ("sunday", close_weekday(d) == 6)):
                k1, d1 = walk(evs[s], test)
                k2, d2, w2 = walk_literal(evs[s], test)
                if d1 != d2 or not np.array_equal(k1, k2) or not np.array_equal(R.hold(k1, HOLD), w2):
                    bad.append(f"{s}/{label}")
        say(f"guards self-check 2 · the walk equals the literal bar-by-bar walk on 47 tapes x 2 tests: "
            f"{'PASS' if not bad else 'FAIL ' + ' '.join(bad)}")
        ok &= not bad
        # (3) a test that never holds
        never = all(np.array_equal(R.hold(walk(evs[s], np.zeros(len(evs[s]), bool))[0], HOLD), wish[s]) for s in T)
        say(f"guards self-check 3 · a test that never holds gives BREAK's own wish on all 47: {'PASS' if never else 'FAIL'}")
        ok &= bool(never)
        # (4) own wish as sig
        own = all(all(v.values()) for v in B["own"].values())
        say(f"guards self-check 4 · BREAK's own wish passed as sig reproduces P.score('BREAK') bit for bit "
            f"(net, gross, held, past, pos, daily) on the 17, the 30, all 47: {'PASS' if own else 'FAIL'}")
        ok &= bool(own)
        # RED on the real tapes
        n_rule = n_red = 0
        wish_differs = 0
        for s, d in T.items():
            test = wide_test(d)[0]
            k1, d1 = walk(evs[s], test)
            k2, d2 = walk(evs[s], test, also_inside=True)
            n_rule += sum(t >= WARM for t in d1)
            n_red += sum(t >= WARM for t in d2)
            wish_differs += int(not np.array_equal(R.hold(k1, HOLD), R.hold(k2, HOLD)))
        red_fails = n_red != n_rule
        say(f"guards self-check RED · on the 47 tapes the rule drops {n_rule} wide-bar events past warm-up; a walk that "
            f"drops them inside a standing trade too drops {n_red} (the wish differs on {wish_differs} tapes) — "
            f"{'the red leg FAILS as it must' if red_fails else 'RED LEG DID NOT FAIL'}")
        ok &= bool(red_fails)
    except Exception as e:                                       # a check that raises is a failing check
        say(f"guards self-check RAISED: {type(e).__name__}: {e}")
        return False
    say(f"guards self-check: {'PASS' if ok else 'FAIL'}")
    return bool(ok)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=None, help="write the two result files here instead (rerun copies)")
    ap.add_argument("--self-check", action="store_true", help="run the self-check only; write nothing")
    a = ap.parse_args()
    B = base()
    if a.self_check:
        return 0 if self_check(print, B) else 1
    out = Path(a.out_dir) if a.out_dir else L.OUT
    if not self_check(print, B):
        raise SystemExit("HALT: the guards' self-check fails; nothing written")
    m = d3(B)
    sha = R.dump(m, out / "MONSTER_GUARD.json")
    print(f"MONSTER_GUARD.json sha256 {sha}")
    print(f"monster-guard: {m['word']} · {m['against_the_reviewer']} · events {m['break_events_past_warmup_47']} · "
          f"dropped {m['dropped_past_warmup']} · open a trade {m['dropped_that_open_a_trade_in_break']} · "
          f"lower {m['dropped_lower_18_bars_later']} · mean {m['dropped_move_18_mean_pct']:.2f} · median {m['dropped_move_18_median_pct']:.2f}")
    for g, _ in GROUPS:
        x = m["groups"][g]
        print(f"  the {g}: BREAK {x['BREAK']['sharpe']:.4f} · BREAK-G {x['BREAK-G']['sharpe']:.4f} · diff "
              f"{x['BREAK-G_minus_BREAK']:+.4f} [{x['paired_ci'][0]:.4f}, {x['paired_ci'][1]:.4f}] · closed "
              f"{x['BREAK']['closed']} -> {x['BREAK-G']['closed']}")
    for k, r in m["rows"].items():
        print(f"  {k}: {r['verdict']} mine {r['mine']} target {r['target']}")
    s = d4(B)
    sha = R.dump(s, out / "SUNDAY.json")
    print(f"SUNDAY.json sha256 {sha}")
    print(f"sunday: {s['word']} · {s['against_the_reviewer']}")
    for k, r in s["rows"].items():
        print(f"  {k}: {r['verdict']} mine {[round(v, 4) if isinstance(v, float) else v for v in r['mine']]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
