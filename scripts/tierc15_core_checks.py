#!/usr/bin/env python
"""TIER-C15 · the core's own checks (the stuff of F-15-2, F-15-3, F-15-4, F-15-5), each with its red leg.

  ~/venvs/naiad/bin/python -B scripts/tierc15_core_checks.py        prints one line per leg; exit 0 only if all hold

Writes nothing (but the log of opened paths).  A leg that raises is a failing leg.

F-15-2 · THE HAND-MADE TAPE (40 bars, warm-up 10).  close = 100 everywhere but the bars named; high = close + 1,
low = close − 1 but the three named.
  bars 8…12  wish +1          begins inside the warm-up and outlasts it                     -> no trade
  bars 14…16 wish +1          a restart on the same side after the zero at 13               -> trade A
        close 14:100 15:110 16:99 17:121 · low[16] = 90
        A: a 14, b 16, e 17 · entry 100 · exit 121 · bars 3 · move +21/100
           weighted = 1/10 − 1/10 + 2/9 = 2/9 · worst = 90/100 − 1 = −1/10
  bars 18…20 wish +1, 21…23 wish −1   a turn of sign                                        -> trades B and C
        close 18:200 19:210 20:220 21:180 22:171 23:189 24:162 · low[21] = 170 · high[23] = 198
        B: a 18, b 20, e 21 · long · entry 200 · exit 180 · bars 3 · move −1/10
           weighted = 1/20 + 1/21 − 2/11 · worst = 170/200 − 1 = −3/20
        C: a 21, b 23, e 24 · short · entry 180 · exit 162 · bars 3 · move +1/10
           weighted = −(−1/20) − (2/19) − (−1/7) = 1/20 − 2/19 + 1/7 · worst = −(198/180 − 1) = −1/10
  bars 26…29 wish 0.5, 1, 0.25, 0.5   a wish that changes size inside a run                 -> trade D
        close 26:100 27:120 28:90 29:99 30:110
        D: a 26, b 29, e 30 · long · entry 100 · exit 110 · bars 4 · move +1/10
           weighted = 0.5×1/5 + 1×(−1/4) + 0.25×1/10 + 0.5×1/9 = −5/72 · worst = 89/100 − 1 = −11/100 (low[28] = 89)
  bars 36…39 wish −1          reaches the last bar                                          -> trade E, OPEN, e = b = 39
        close 36:50 37:55 38:45 39:40
        E: a 36, b 39, e 39 · short · entry 50 · exit 40 · bars 3 · move +1/5
           weighted = −1/10 + 2/11 + 1/9 · worst = −(56/50 − 1) = −3/25 (high[37] = 56)
  second wish: zero everywhere but bar 39 (+1): the last bar alone                          -> dropped, no trade

F-15-4 · THE HAND-MADE SWEEP TAPE (130 bars): high 101, low 99, close 100 everywhere but:
  bar 30  low 98            a swept low reclaimed; only N = 20 has a level yet        -> e20 = +1
  bar 34  low 97            under the 20-bar low (98, bar 30), closed back above       -> e20 = +1: RENEWED (age 4 < 6)
  bar 60  high 103          a swept high rejected; N = 20 and 55 (120 has no level)    -> e20 = e55 = −1
  bar 90  low 96, high 104  does both on N = 20 (99/101) and on N = 55 (99/103)        -> NO EVENT
  bar 125 low 95            under 99 (N = 20) and under 96 (N = 55, 120: bar 90)       -> e20 = e55 = e120 = +1
  held: N20 h6 +1 on 30…39, −1 on 60…65, +1 on 125…129 · N20 h18 +1 on 30…51, −1 on 60…77, +1 on 125…129
        N55 h6 −1 on 60…65, +1 on 125…129 · N55 h18 −1 on 60…77, +1 on 125…129 · N120 h6 and h18 +1 on 125…129
  the wish: 1/3 on 30…39 · 1/6 on 40…51 · −2/3 on 60…65 · −1/3 on 66…77 · 1 on 125…129 · 0 elsewhere
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import sys
from fractions import Fraction as Fr

import numpy as np
import pandas as pd

import tierc15_lib as L

RESULTS = []


def leg(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))


def guarded(fn):
    try:
        fn()
    except BaseException as ex:                                  # a leg that raises is a failing leg
        leg(fn.__name__, False, f"raised {type(ex).__name__}: {ex}")


# ───────────────────────────────────────────────────────── F-15-2
def hand_tape():
    c = np.full(40, 100.0)
    for t, v in {14: 100, 15: 110, 16: 99, 17: 121, 18: 200, 19: 210, 20: 220, 21: 180, 22: 171, 23: 189, 24: 162,
                 26: 100, 27: 120, 28: 90, 29: 99, 30: 110, 36: 50, 37: 55, 38: 45, 39: 40}.items():
        c[t] = v
    hi, lo = c + 1, c - 1
    lo[16], lo[21], hi[23] = 90, 170, 198
    d = pd.DataFrame({"open_time": np.arange(40, dtype=np.int64) * L.MS_4H, "open": c, "high": hi, "low": lo, "close": c})
    w = np.zeros(40)
    w[8:13] = 1
    w[14:17] = 1
    w[18:21] = 1
    w[21:24] = -1
    w[26:30] = [0.5, 1.0, 0.25, 0.5]
    w[36:40] = -1
    return d, w


HAND = [  # a, b, e, open, side, entry, exit, bars, move, weighted, worst
    (14, 16, 17, False, 1, 100, 121, 3, Fr(21, 100), Fr(2, 9), Fr(-1, 10)),
    (18, 20, 21, False, 1, 200, 180, 3, Fr(-1, 10), Fr(1, 20) + Fr(1, 21) - Fr(2, 11), Fr(-3, 20)),
    (21, 23, 24, False, -1, 180, 162, 3, Fr(1, 10), Fr(1, 20) - Fr(2, 19) + Fr(1, 7), Fr(-1, 10)),
    (26, 29, 30, False, 1, 100, 110, 4, Fr(1, 10), Fr(-5, 72), Fr(-11, 100)),
    (36, 39, 39, True, -1, 50, 40, 3, Fr(1, 5), Fr(-1, 10) + Fr(2, 11) + Fr(1, 9), Fr(-3, 25)),
]


def _equal_hand(tr) -> str:
    if len(tr) != len(HAND):
        return f"{len(tr)} trades, the hand has {len(HAND)}"
    for t, h in zip(tr, HAND):
        a, b, e, op, side, en, ex, bars, mv, wt, wp = h
        if (t["a"], t["b"], t["e"], t["open"], t["side"], t["bars"]) != (a, b, e, op, side, bars):
            return f"trade at bar {a}: got a,b,e,open,side,bars = {(t['a'], t['b'], t['e'], t['open'], t['side'], t['bars'])}"
        for k, v in (("entry", en), ("exit", ex), ("move", mv), ("weighted", wt), ("worst", wp)):
            if abs(t[k] - float(v)) > 1e-12:
                return f"trade at bar {a}: {k} {t[k]!r}, the hand has {float(v)!r}"
        if t["entry_bell_ms"] != (a + 1) * L.MS_4H or t["exit_ms"] != (e + 1) * L.MS_4H:
            return f"trade at bar {a}: bell or exit time"
    return ""


def f2_trade_rule():
    d, w = hand_tape()
    tr = L.trades(d, w, 10)
    why = _equal_hand(tr)
    leg("F-15-2 the trade rule, by hand (five trades: A, B, C, D, E open; the warm-up run gives none)", why == "", why)
    w2 = np.zeros(40)
    w2[39] = 1
    leg("F-15-2 a run that is the last bar alone is dropped", L.trades(d, w2, 10) == [] and L.runs(w2, 10) == [])
    leg("F-15-2 a run beginning inside the warm-up is no trade however long", L.runs(np.ones(40), 10) == []
        and L.runs(np.ones(40), 0) == [(0, 39, 39, True)])
    # red leg: the exit taken at bar b in place of b + 1
    c = d.close.to_numpy()
    red = [dict(t, e=t["b"], exit=float(c[t["b"]]), bars=t["b"] - t["a"], move=t["side"] * (c[t["b"]] / c[t["a"]] - 1)) for t in tr]
    leg("F-15-2 red leg: an exit taken at bar b fails", _equal_hand(red) != "", _equal_hand(red))


def f2b_runs_against_a_plain_loop():
    """The vectorised runs() against a bar-by-bar loop written apart, on all 47 tapes and seven wishes."""
    bad = n = 0
    for s, d in L.tapes().items():
        for k, wish in L.wishes(d).items():
            x = np.sign(wish)
            warm, out, a = L.warmup(k), [], None
            for t in range(len(x)):
                if a is not None and x[t] != x[a]:
                    if a >= warm:
                        out.append((a, t - 1, t, False))
                    a = None
                if a is None and x[t] != 0:
                    a = t
            if a is not None and a >= warm and a < len(x) - 1:
                out.append((a, len(x) - 1, len(x) - 1, True))
            got = L.runs(wish, warm)
            n += len(got)
            bad += got != out
    leg(f"the trade rule against a plain loop, 47 tapes × 7 wishes ({n} trades)", bad == 0, f"{bad} series differ" if bad else "")


# ───────────────────────────────────────────────────────── F-15-3
KNOWN = (("BREAK", "TRADES_BREAK_HOME5.csv", 596, "fc7383fe167bc4ee1b97735340bb7b7a1f76e2d766932fc164973fa6bd6261c7"),
         ("SPRING-LONG-20", "TRADES_SPRING_LONG20_HOME5.csv", 580, "3d304d4614885dca5294fb348372e9ecd23aa3f14e4e39f395e968bf4ab2a9d2"))


def _known_diff(ref: pd.DataFrame, mine: list, bars_plus: int = 0) -> str:
    if len(ref) != len(mine):
        return f"{len(mine)} trades, the file has {len(ref)}"
    key = {(s, L.iso(t["entry_bell_ms"])): t for s, t in mine}
    for r in ref.itertuples():
        t = key.get((r.coin, r.entry_time))
        if t is None:
            return f"{r.coin} {r.entry_time}: not in the new ledger"
        if t["entry"] != r.entry_px or t["exit"] != r.exit_px or L.iso(t["exit_ms"]) != r.exit_time:
            return f"{r.coin} {r.entry_time}: entry/exit {t['entry']}/{t['exit']}/{L.iso(t['exit_ms'])} against {r.entry_px}/{r.exit_px}/{r.exit_time}"
        if t["bars"] + bars_plus != r.bars:
            return f"{r.coin} {r.entry_time}: bars {t['bars'] + bars_plus} against {r.bars}"
        if abs(100 * t["move"] - r.move_pct) > 1e-9 or abs(t["swings"] - r.move_over_vol_sqrt18) > 1e-9:
            return f"{r.coin} {r.entry_time}: move {100 * t['move']!r} against {r.move_pct!r}"
    return ""


def f3_known_ledgers():
    T = L.tapes("HOME5")
    for setup, fname, nrows, sha in KNOWN:
        p = L.ROOT / "research_outputs" / "tierc13" / fname
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        ref = pd.read_csv(p)
        leg(f"F-15-3 {fname}: sha256 as pinned, {nrows} rows", got == sha and len(ref) == nrows, "" if got == sha else got)
        mine = [(s, t) for s, d in T.items() for t in L.trades(d, L.wishes(d)[setup], 600) if not t["open"]]
        opens = sum(t["open"] for s, d in T.items() for t in L.trades(d, L.wishes(d)[setup], 600))
        why = _known_diff(ref, mine)
        leg(f"F-15-3 {setup} on the home five: row for row (time, entry, exit, bars, move, swings); {opens} open trade(s) of mine beside the file",
            why == "", why)
        red = _known_diff(ref, mine, bars_plus=1)
        leg(f"F-15-3 {setup} red leg: the entry bar counted among the bars held fails", red != "", red)


# ───────────────────────────────────────────────────────── F-15-4
def sweep_tape():
    n = 130
    hi, lo, c = np.full(n, 101.0), np.full(n, 99.0), np.full(n, 100.0)
    lo[30], lo[34], hi[60], lo[90], hi[90], lo[125] = 98, 97, 103, 96, 104, 95
    return pd.DataFrame({"open_time": np.arange(n, dtype=np.int64) * L.MS_4H, "open": c, "high": hi, "low": lo, "close": c})


def _span(n, *spans):
    v = np.zeros(n)
    for a, b, x in spans:
        v[a:b + 1] = x
    return v


def f4_sweep():
    d = sweep_tape()
    ev = L.sweep_events(d)
    hand_ev = {20: _span(130, (30, 30, 1), (34, 34, 1), (60, 60, -1), (125, 125, 1)),
               55: _span(130, (60, 60, -1), (125, 125, 1)), 120: _span(130, (125, 125, 1))}
    leg("F-15-4 the events of 20, 55, 120 on the hand-made tape", all((ev[k] == hand_ev[k]).all() for k in (20, 55, 120)),
        "; ".join(f"N={k}: {np.flatnonzero(ev[k]).tolist()}" for k in (20, 55, 120)))
    hand_held = {(20, 6): _span(130, (30, 39, 1), (60, 65, -1), (125, 129, 1)), (20, 18): _span(130, (30, 51, 1), (60, 77, -1), (125, 129, 1)),
                 (55, 6): _span(130, (60, 65, -1), (125, 129, 1)), (55, 18): _span(130, (60, 77, -1), (125, 129, 1)),
                 (120, 6): _span(130, (125, 129, 1)), (120, 18): _span(130, (125, 129, 1))}
    held = {(n, h): L.R.hold(ev[n], h) for n in L.SWEEP_N for h in L.SWEEP_H}
    leg("F-15-4 the six held signals", all((held[k] == hand_held[k]).all() for k in hand_held))
    hand_wish = _span(130, (30, 39, 1 / 3), (40, 51, 1 / 6), (60, 65, -2 / 3), (66, 77, -1 / 3), (125, 129, 1.0))
    wish = L.sweep_wish(d)
    leg("F-15-4 their average, the wish", bool(np.allclose(wish, hand_wish, atol=1e-15)) and bool(((wish == 0) == (hand_wish == 0)).all()))
    eb = L.event_bars(d, warm=0)
    leg("F-15-4 the event bars: 30, 34, 60, 125 and not 90", eb.bar.tolist() == [30, 34, 60, 125] and eb.side.tolist() == [1, 1, -1, 1])
    # red leg: a bar that does both, counted as an event (`up` wins)
    red = {}
    for n in L.SWEEP_N:
        LOW, HIGH = d.low.rolling(n).min().shift(1), d.high.rolling(n).max().shift(1)
        up, down = ((d.low < LOW) & (d.close > LOW)).to_numpy(), ((d.high > HIGH) & (d.close < HIGH)).to_numpy()
        red[n] = np.where(up, 1.0, np.where(down, -1.0, 0.0))
    leg("F-15-4 red leg: a bar that does both, counted as an event, fails",
        not all((red[k] == hand_ev[k]).all() for k in (20, 55, 120)), f"bar 90: {[float(red[k][90]) for k in (20, 55, 120)]}")


def f4b_no_side():
    """A bar on which the look-backs point opposite ways has no side and no move."""
    n = 200
    hi, lo, c = np.full(n, 101.0), np.full(n, 99.0), np.full(n, 100.0)
    lo[100] = 90                       # an old deep low: inside the 55 and 120 windows at bar 150, outside the 20
    lo[150], hi[150] = 98, 102         # N=20: under 99 and over 101 -> both -> 0;  N=55/120: LOW 90 not swept, HIGH 101 swept -> −1
    lo[160], hi[160], c[160] = 98, 104, 100   # N=20: LOW 98? (bar 150 in window: low 98) not under; HIGH 102 swept -> −1 ; same on 55, 120
    d = pd.DataFrame({"open_time": np.arange(n, dtype=np.int64) * L.MS_4H, "open": c, "high": hi, "low": lo, "close": c})
    ev = L.sweep_events(d)
    # make two look-backs cancel by hand: +1 on 20, −1 on 55, 0 on 120
    e = L.event_bars(d, warm=0)
    ok1 = [int(ev[k][150]) for k in (20, 55, 120)] == [0, -1, -1]
    fake = {20: np.zeros(n), 55: np.zeros(n), 120: np.zeros(n)}
    fake[20][170], fake[55][170] = 1, -1
    orig = L.sweep_events
    try:
        L.sweep_events = lambda _d: fake
        z = L.event_bars(d, warm=0)
    finally:
        L.sweep_events = orig
    leg("B2 a bar whose look-backs cancel has no side and no move; one that does both on one look-back only counts by the others",
        ok1 and 150 in e.bar.tolist() and z.side.tolist() == [0] and bool(np.isnan(z.move18.iloc[0])) and z.has18.tolist() == [1])


# ───────────────────────────────────────────────────────── F-15-5
def f5_boxes():
    bad, red_same, nb, nbars = [], [], 0, 0
    for s, d in L.tapes().items():
        mine = L.established(d)
        nb += len(L.boxes(d))
        nbars += len(d)
        for kind in ("WICK", "DEVIATION", "EDGE"):
            if not (L.BX.run(d, kind)["established"] == mine).all():
                bad.append(f"{s}/{kind}")
        if (L.BX.run(d, "WICK")["established"] == L.established(d, L.boxes(d, "closes"))).all():
            red_same.append(s)
    leg(f"F-15-5 the boxes are the program's: `established` bar for bar, 47 tapes × 3 kinds ({nb} boxes, {nbars} bars)", not bad, ", ".join(bad))
    leg("F-15-5 red leg: boxes drawn from closes do not (on every tape)", not red_same, "same on " + ", ".join(red_same) if red_same else "")


def f5b_box_by_hand():
    """A hand-made box: 60 quiet bars in 99…101, then closes 102, 102, 100, 102, 103, 104 from bar 60."""
    n = 130
    hi, lo, c = np.full(n, 101.0), np.full(n, 99.0), np.full(n, 100.0)
    for t, v in {60: 102, 61: 102, 62: 100, 63: 102, 64: 103, 65: 104}.items():
        c[t], hi[t] = v, v + 1
    d = pd.DataFrame({"open_time": np.arange(n, dtype=np.int64) * L.MS_4H, "open": c, "high": hi, "low": lo, "close": c})
    b = L.boxes(d)
    ok = (b[0] == L.Box(55, 99.0, 101.0, 65) and b[1].birth == 66 and b[1].bottom == 99.0 and b[1].top == 105.0 and b[1].death is None
          and len(b) == 2 and L.box_at(b, 65) == b[0] and L.box_at(b, 66) == b[1] and L.box_at(b, 54) is None)
    est = L.established(d)
    leg("the box by hand: born 55, two closes outside then one inside resets, dies at the third in a row (bar 65), next born at 66, established from 121",
        ok and est[:121].sum() == 0 and est[121:].all(), str(b))


# ───────────────────────────────────────────────────────── the written ledger
def ledger_sanity():
    if not L.LEDGER.exists():
        leg("the written ledger's own consistency", False, "LEDGER_TC15.csv is not written yet")
        return
    G = L.read_ledger()
    T = L.tapes()
    ok_len = bool(((G.bar_e - G.bar_a) == G.bars).all() and (G[G.open == 0].bar_e == G[G.open == 0].bar_b + 1).all()
                  and (G[G.open == 1].bar_e == G[G.open == 1].bar_b).all() and (G.bars >= 1).all())
    last = G.symbol.map({s: len(d) - 1 for s, d in T.items()})
    ok_open = bool(((G.bar_b == last) == (G.open == 1)).all())
    ok_warm = bool((G.bar_a >= G.setup.map(L.warmup)).all())
    g = G.sort_values(["setup", "symbol", "bar_a"])
    nxt = g.groupby(["setup", "symbol"]).bar_a.shift(-1)
    ok_order = bool((nxt.isna() | (nxt > g.bar_b)).all())
    brk = G[G.setup == "BREAK"]
    ok_ev = bool((brk.events_inside >= 1).all())      # SWEEP: a run can begin when an opposing hold lapses, with no event inside
    sw0 = int((G[G.setup == "SWEEP"].events_inside == 0).sum())
    bx = G[G.setup.isin(list(L.BOX_KIND))]
    ok_box = bool((bx.box_age >= 55).all() and (bx.box_bottom < bx.box_top).all()
                  and ((bx.ended_by_death == 1) == ((bx.open == 0) & (bx.box_death == bx.bar_e))).all())
    ok_bell = bool((G.same_bell >= 1).all() and (G.same_bell <= 47).all() and (G.entry_bell_ms % L.MS_4H == 0).all())
    ok_spring = bool((G[G.setup.isin(["BREAK", "SPRING-LONG-20"])].side == 1).all())
    leg("the written ledger: bars = e − a; e = b + 1 closed, e = b open; open ⇔ b is the tape's last bar; a ≥ warm-up; no two trades of a setup overlap on a coin",
        ok_len and ok_open and ok_warm and ok_order)
    leg(f"the written ledger: every BREAK trade holds ≥ 1 event ({sw0} SWEEP trades hold none: a fact, not a fault); box trades enter a box ≥ 55 bars old; ended-by-death ⇔ closed and the box's death bar is e; BREAK and SPRING are long only",
        ok_ev and ok_box and ok_bell and ok_spring)
    # prices against the tapes, every row
    bad = 0
    for s, d in T.items():
        r = G[G.symbol == s]
        c = d.close.to_numpy()
        bad += int((np.abs(c[r.bar_a.to_numpy()] - r.entry.to_numpy()) > 1e-12 * c[r.bar_a.to_numpy()]).sum())
        bad += int((np.abs(c[r.bar_e.to_numpy()] - r.exit.to_numpy()) > 1e-12 * c[r.bar_e.to_numpy()]).sum())
        bad += int((d.open_time.to_numpy()[r.bar_a.to_numpy()] + L.MS_4H != r.entry_bell_ms.to_numpy()).sum())
    leg("the written ledger: every entry, exit and bell read back from its tape", bad == 0, f"{bad} cells" if bad else "")


def main() -> int:
    for line in L.check_seals():
        print(line)
    for fn in (f2_trade_rule, f2b_runs_against_a_plain_loop, f3_known_ledgers, f4_sweep, f4b_no_side, f5_boxes, f5b_box_by_hand, ledger_sanity):
        guarded(fn)
    print(f"CORE CHECKS: {sum(RESULTS)} of {len(RESULTS)} legs hold")
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
