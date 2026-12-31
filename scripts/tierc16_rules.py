#!/usr/bin/env python
"""TIER-C16 · Part B · THE RULES, written from the contract's text alone (exchange/queue/2026-12-31_TC16_APOLLO.md).

One tape `d` is a DataFrame of closed 4-hour bars, oldest first, rows 0 … n-1, with the columns
open_time, open, high, low, close, f.  A wish w[t] is wanted from the close of row t and earns the return of t+1.
Everything named `ruler.` is the frozen ruler, called and never rewritten.

  B1  once(d)                           what is computed once per tape
  B2  money(d, w)                       (net with undefined = 0, held)
  B3  panel_days / figures of a panel   sharpe, per bar, and their intervals
  B4  events_table                      what follows an event
  B5  clock_wish                        the breakout trade by the clock
  B6  exit_wish                         E26, E89, ET
  B7  stop_wish                         ST1 … ST5 and NONE
  B8  r_trades                          the R of the breakout trade
  B9  walls                             the two walls
  B10 null_wish, core_wish, spring_wish
  B11 cascade                           two bases, three arms
  rows_of_panel                         the 153 rows of ROW_IDS.txt, as text"""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
import functools
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc13_ruler as ruler  # noqa: E402

WARM = 1300
H = 18
MS_4H = 14_400_000
MS_DAY = 86_400_000
PIVOT_SIDE = 5
RUNGS = ("NONE", "ST1", "ST2", "ST3", "ST4", "ST5")
EXITS = ("E26", "E89", "ET")
BASES = ("BREAK", "RUN")
ARMS = ("S", "P", "PG")
WALLS = (654, 1154)


# ═════════════════════════════════════════════════════════ B1 · once per tape
def average_range(d) -> np.ndarray:
    """ATR[t] = the mean of TR[t-19] … TR[t], row t included; not defined before row 19."""
    return ruler.true_range(d).rolling(20).mean().to_numpy()


def turned_true(x: np.ndarray) -> np.ndarray:
    """x[t] and not x[t-1]; false at row 0."""
    out = np.zeros(len(x), bool)
    out[1:] = x[1:] & ~x[:-1]
    return out


def pivot_lows(low: np.ndarray) -> np.ndarray:
    n, k = len(low), PIVOT_SIDE
    pl = np.zeros(n, bool)
    for p in range(k, n - k):                                   # k <= p <= n-1-k, that is 5 <= p <= n-6
        pl[p] = low[p] < low[p - k:p].min() and low[p] <= low[p + 1:p + k + 1].min()
    return pl


def last_pivots(pl: np.ndarray) -> np.ndarray:
    """lastpiv[t] = the largest p with pl[p] true and p <= t-5; -1 stands for NONE."""
    n, k = len(pl), PIVOT_SIDE
    out = np.full(n, -1, np.int64)
    last = -1
    for t in range(n):
        if t - k >= 0 and pl[t - k]:
            last = t - k
        out[t] = last
    return out


class Once:
    """Everything of B1 for one tape."""

    def __init__(self, d):
        self.d = d
        self.n = len(d)
        self.ot = d["open_time"].to_numpy(np.int64)
        self.open = d["open"].to_numpy(float)
        self.high = d["high"].to_numpy(float)
        self.low = d["low"].to_numpy(float)
        self.close = d["close"].to_numpy(float)
        self.ema12, self.ema26, self.ema89, self.ema316 = (ruler.ema(d["close"], k).to_numpy() for k in (12, 26, 89, 316))
        self.atr = average_range(d)
        self.month = np.nan_to_num(ruler.month(self.close), nan=0.0)
        self.strong = ruler.break_events(d, 20) > 0
        self.spring = ruler.spring_events(d, 20) > 0
        self.win = self.ema12 > self.ema89
        self.up26 = self.ema12 > self.ema26
        self.t89 = self.ema89 > self.ema316
        self.arm = turned_true(self.win)
        self.trigger = turned_true(self.up26) & self.win
        self.bell = turned_true(self.t89)
        self.ll20 = d["low"].rolling(20).min().shift(1).to_numpy()
        self.pl = pivot_lows(self.low)
        self.lastpiv = last_pivots(self.pl)


# ═════════════════════════════════════════════════════════ B2 · the money of one tape
def money(d, w) -> tuple:
    net, _gross, held = ruler.coin_pnl(d, w)
    return np.nan_to_num(net, nan=0.0), held


# ═════════════════════════════════════════════════════════ B3 · the panel's arithmetic
def panel_days(tapes: list, wishes: list, nets: list, warm: int = WARM) -> dict:
    """x, num, den per UTC day, from the first counted day to the last.  tapes: list of Once."""
    lo = min(int(o.ot[0]) for o in tapes)
    hi = max(int(o.ot[-1]) for o in tapes)
    T = (hi - lo) // MS_4H + 1
    s, u, live = np.zeros(T), np.zeros(T), np.zeros(T, np.int64)
    for o, w, net in zip(tapes, wishes, nets):
        if o.n <= warm:
            continue
        g = (o.ot[warm:] - lo) // MS_4H                          # every row at the grid time of its own open_time
        np.add.at(s, g, net[warm:])
        np.add.at(u, g, np.abs(w[warm - 1:o.n - 1]))             # u[t] = |w[t-1]|
        np.add.at(live, g, 1)
    counted = live >= 1
    day = (lo + np.arange(T, dtype=np.int64) * MS_4H) // MS_DAY
    first, last = int(day[counted].min()), int(day[counted].max())
    b, m = day[counted] - first, last - first + 1
    return {"x": np.bincount(b, weights=s[counted] / live[counted], minlength=m),
            "num": np.bincount(b, weights=s[counted], minlength=m),
            "den": np.bincount(b, weights=u[counted], minlength=m)}


@functools.lru_cache(maxsize=8)
def draws_of(n_days: int) -> np.ndarray:
    return ruler.boot_index(n_days)


def per_bar(p: dict) -> float:
    den = p["den"].sum()
    return float(10_000 * p["num"].sum() / den) if den > 0 else float("nan")


def ratio_diff_ci(numA, denA, numB, denB, scale: float) -> list:
    """The interval of (sum numA / sum denA) - (sum numB / sum denB) over the ruler's draws."""
    ix = draws_of(len(numA))
    with np.errstate(invalid="ignore", divide="ignore"):
        v = numA[ix].sum(axis=1) / denA[ix].sum(axis=1) - numB[ix].sum(axis=1) / denB[ix].sum(axis=1)
    return ruler.ci(scale * v)


def per_bar_diff_ci(A: dict, B: dict) -> list:
    return ratio_diff_ci(A["num"], A["den"], B["num"], B["den"], 10_000)


# ═════════════════════════════════════════════════════════ B4 · what follows an event
def events_table(tapes: list, events: list) -> dict:
    """num and den per bucket of 24 hours counted from the panel's earliest open_time."""
    lo = min(int(o.ot[0]) for o in tapes)
    hi = max(int(o.ot[-1]) for o in tapes)
    nd = (hi - lo) // MS_DAY + 1
    num, den = np.zeros(nd), np.zeros(nd)
    for o, ev in zip(tapes, events):
        i = np.flatnonzero(ev)
        i = i[(i >= WARM) & (i <= o.n - 19)]
        v = (o.close[i + H] - o.close[i]) / o.atr[i]
        b = (o.ot[i] - lo) // MS_DAY
        num += np.bincount(b, weights=v, minlength=nd)
        den += np.bincount(b, minlength=nd)
    return {"num": num, "den": den}


# ═════════════════════════════════════════════════════════ B5 · the breakout trade by the clock
def clock_wish(o: Once) -> tuple:
    """(wK, closed trades [(entry, the row it ended)])."""
    w, closed = np.zeros(o.n), []
    in_trade, entry, last = False, -1, -1
    strong = o.strong.tolist()
    for t in range(o.n):
        if in_trade:
            if strong[t]:
                last = t
            if t - last >= 18:
                w[t] = 0.0
                in_trade = False
                closed.append((entry, t))
            else:
                w[t] = 1.0
        elif strong[t]:
            in_trade, entry, last = True, t, t
            w[t] = 1.0
    return w, closed


# ═════════════════════════════════════════════════════════ B6 · three other exits
def exit_wish(o: Once, kind: str) -> tuple:
    w, closed = np.zeros(o.n), []
    in_trade, entry, mx = False, -1, 0.0
    strong, close, atr = o.strong.tolist(), o.close.tolist(), o.atr.tolist()
    up26, win = o.up26.tolist(), o.win.tolist()
    for t in range(o.n):
        if in_trade:
            mx = max(mx, close[t])                               # the highest close from the entry row to t
            age = t - entry
            if kind == "E26":
                ends = age >= 6 and not up26[t]
            elif kind == "E89":
                ends = age >= 6 and not win[t]
            elif kind == "ET":
                ends = close[t] < mx - 3 * atr[t]
            else:
                raise ValueError(kind)
            if ends:
                in_trade = False
                closed.append((entry, t))
            else:
                w[t] = 1.0
        elif strong[t]:
            in_trade, entry, mx = True, t, close[t]
            w[t] = 1.0
    return w, closed


# ═════════════════════════════════════════════════════════ B7 · a resting stop on the breakout trade
def stop_wish(o: Once, rung: str) -> dict:
    """w; stopped [(t, rs)] on the whole tape; new trades counted from WARM; their distances."""
    n = o.n
    w = np.zeros(n)
    last, dead, stop = float("-inf"), False, float("-inf")
    counted, distances, stopped = 0, [], []
    strong = o.strong.tolist()
    op, low, close, atr, ll20 = o.open.tolist(), o.low.tolist(), o.close.tolist(), o.atr.tolist(), o.ll20.tolist()
    for t in range(n):
        if strong[t]:
            if t - last > 17 or dead:
                dead = False
                if rung == "ST1":
                    stop = low[t]
                elif rung == "ST2":
                    stop = ll20[t]
                elif rung == "ST3":
                    stop = close[t] - 4 * atr[t]
                elif rung == "ST4":
                    stop = close[t] - 6 * atr[t]
                elif rung == "ST5":
                    stop = close[t] - 8 * atr[t]
                elif rung == "NONE":
                    stop = float("-inf")                         # a stop that can never be touched
                else:
                    raise ValueError(rung)
                if t >= WARM:
                    counted += 1
                    if rung != "NONE":
                        distances.append((close[t] - stop) / atr[t])
                last = t
                w[t] = 1.0
                continue
            last = t                                             # the clock starts again; the stop stays; go on to B
        if t - last <= 17 and not dead:
            if low[t] <= stop and w[t - 1] > 0:
                fill = min(stop, op[t]) * 0.995
                stopped.append((t, fill / close[t - 1] - 1))
                dead = True
                w[t] = 0.0
            else:
                w[t] = 1.0
        else:
            w[t] = 0.0
    return {"w": w, "stopped": stopped, "trades": counted, "distances": distances}


def stop_money(o: Once, s: dict) -> np.ndarray:
    """B7's money: the ruler's, and on every stopped row from WARM on the fill in place of the close."""
    net, held = money(o.d, s["w"])
    net = net.copy()
    for t, rs in s["stopped"]:
        if t >= WARM:
            net[t] += held[t] * (rs - (o.close[t] / o.close[t - 1] - 1))
    return net


# ═════════════════════════════════════════════════════════ B8 · the R of the breakout trade
def r_trades(o: Once) -> list:
    """[(entry, exit row, R, reached, stopped, risk / ATR[entry])]"""
    n, out = o.n, []
    strong = o.strong.tolist()
    op, low, close, atr, ll20 = o.open.tolist(), o.low.tolist(), o.close.tolist(), o.atr.tolist(), o.ll20.tolist()
    t = WARM
    while t < n:
        if not strong[t]:
            t += 1
            continue
        entry, stop, last, reached = t, ll20[t], t, False
        risk = close[t] - stop
        u, ex, stopped = t + 1, None, False
        while u < n:
            if low[u] <= stop:
                ex, stopped = min(stop, op[u]) * 0.995, True
                break
            if strong[u]:
                last = u
            if close[u] >= close[entry] + 2 * atr[entry]:
                reached = True
            if u - last >= 18:
                ex = close[u]
                break
            u += 1
        if ex is None:                                           # the tape ended before an exit
            break
        out.append((entry, u, (ex - close[entry]) / risk, reached, stopped, risk / atr[entry]))
        t = u + 1 if stopped else u
    return out


# ═════════════════════════════════════════════════════════ B9 · the walls
def wall(o: Once, L: int) -> np.ndarray:
    e = ruler.ema(o.d["close"], L).to_numpy()
    out = np.zeros(o.n, bool)
    out[1:] = (o.month[1:] > 0) & (o.low[1:] <= e[1:]) & (o.close[1:] > e[1:]) & (o.close[:-1] > e[:-1])
    return out


def wall_warm(L: int) -> int:
    return max(1300, 3 * L)


def held_event(ev: np.ndarray) -> np.ndarray:
    return ruler.hold(np.where(ev, 1.0, 0.0), 18)


# ═════════════════════════════════════════════════════════ B10 · the other wishes
def null_wish(o: Once) -> np.ndarray:
    return np.where(o.month > 0, 1.0, 0.0)


def core_wish(o: Once) -> np.ndarray:
    return np.where(o.win & (o.month > 0), 1.0, 0.0)


def spring_wish(o: Once) -> np.ndarray:
    return held_event(o.spring)


# ═════════════════════════════════════════════════════════ B11 · the cascade
def cascade(o: Once, base: str, arm: str) -> dict:
    """wb, wa, closed trades [(entry, end row, adds, [add rows])]."""
    n = o.n
    wb, wa, closed = np.zeros(n), np.zeros(n), []
    strong, month, lastpiv = o.strong.tolist(), o.month.tolist(), o.lastpiv.tolist()
    high, low, close = o.high.tolist(), o.low.tolist(), o.close.tolist()
    atr, ema12 = o.atr.tolist(), o.ema12.tolist()
    pocket = arm in ("P", "PG")

    def leglow(tH):
        p = lastpiv[tH]
        return None if p < 0 else min(low[p:tH + 1])

    in_trade = False
    entry = last = adds = tH = tb = -1
    gate = touched = void = spent = False
    Hh, L, add_rows = 0.0, None, []
    for t in range(n):
        if not in_trade:
            begins = strong[t] if base == "BREAK" else (month[t] > 0 and t >= 1 and month[t - 1] <= 0)
            if begins:
                in_trade, entry, last, adds, gate, add_rows = True, t, t, 0, False, []
                wb[t], wa[t] = 1.0, 0.0
                if pocket:
                    Hh, tH, L = high[t], t, leglow(t)
                    touched = void = spent = False
            continue
        # -- 1. THE END
        if base == "BREAK":
            if strong[t]:
                last = t
            ends = t - last >= 18
        else:
            ends = month[t] <= 0
        if ends:
            closed.append((entry, t, adds, add_rows))
            in_trade = False
            continue                                             # wb and wa stay 0 on the end row
        # -- 2. THE GATE
        if close[t] >= close[entry] + 2 * atr[entry]:
            gate = True
        # -- 3. THE EVENT
        ev = False
        if arm == "S":
            ev = close[t] >= close[entry] + (2 if adds == 0 else 4) * atr[entry]
        else:
            if high[t] > Hh:
                Hh, tH, L = high[t], t, leglow(t)
                touched = void = spent = False
                ev = False
            elif L is not None and not spent and not void and Hh - L >= 2 * atr[tH]:
                size = Hh - L
                if close[t] < Hh - 0.786 * size:
                    void = True
                    ev = False
                else:
                    if low[t] <= Hh - 0.618 * size:
                        touched, tb = True, t
                    ev = touched and t - tb <= 6 and close[t] > ema12[t]
            else:
                ev = False
            if arm == "PG" and not gate:
                ev = False
        # -- 4. THE ADD
        if ev and adds < 2:
            adds += 1
            add_rows.append(t)
            if pocket:
                spent = True
        # -- 5. THE WISHES
        wb[t] = 1.0
        wa[t] = 0.5 * adds
    return {"wb": wb, "wa": wa, "closed": closed}


# ═════════════════════════════════════════════════════════ the figures as text
def fig(v, k: int) -> str:
    return "none" if v is None or not np.isfinite(v) else f"{v:.{k}f}"


def pair(v, k: int) -> list:
    return [fig(v[0], k), fig(v[1], k)]


def whole(v) -> str:
    return str(int(v))


def share(a, b) -> float:
    return 100 * a / b if b else float("nan")


def middle(v) -> float:
    return float(np.median(v)) if len(v) else float("nan")


def mean(v) -> float:
    return float(np.mean(v)) if len(v) else float("nan")


# ═════════════════════════════════════════════════════════ the 153 rows of a panel
def rows_of_panel(tapes: list) -> dict:
    """Part D's table, R1 … R9 and C, for a list of Once.  Keys as in ROW_IDS.txt, values as text."""
    out = {}

    def days(wishes, warm=WARM):
        return panel_days(tapes, wishes, [money(o.d, w)[0] for o, w in zip(tapes, wishes)], warm)

    # R1 · NULL
    null_w = [null_wish(o) for o in tapes]
    N = days(null_w)
    out["R1.sharpe"] = fig(ruler.sharpe(N["x"]), 2)
    out["R1.ci"] = pair(ruler.sharpe_ci(N["x"]), 2)
    out["R1.perbar"] = fig(per_bar(N), 2)

    # R2 · the breakout trade by the clock
    ck = [clock_wish(o) for o in tapes]
    K = days([w for w, _ in ck])
    moves = np.array([o.close[b] / o.close[a] - 1 for o, (_, tr) in zip(tapes, ck) for a, b in tr if a >= WARM])
    out["R2.sharpe"] = fig(ruler.sharpe(K["x"]), 2)
    out["R2.ci"] = pair(ruler.sharpe_ci(K["x"]), 2)
    out["R2.perbar"] = fig(per_bar(K), 2)
    out["R2.perbar_minus_null"] = pair(per_bar_diff_ci(K, N), 2)
    out["R2.trades"] = whole(len(moves))
    out["R2.winners_pct"] = fig(share((moves > 0).sum(), len(moves)), 1)
    out["R2.mean_pct"] = fig(100 * mean(moves), 2)
    out["R2.median_pct"] = fig(100 * middle(moves), 2)

    # R3 · what follows an event
    ev = {"UPMONTH": [o.month > 0 for o in tapes], "ARM": [o.arm for o in tapes],
          "TRIGGER": [o.trigger & (o.month > 0) for o in tapes], "BELL": [o.bell for o in tapes],
          "BREAK": [o.strong for o in tapes]}
    tab = {k: events_table(tapes, v) for k, v in ev.items()}
    U = tab["UPMONTH"]
    for k, e in tab.items():
        cnt = e["den"].sum()
        out[f"R3.{k}.n"] = whole(cnt)
        out[f"R3.{k}.mean"] = fig(e["num"].sum() / cnt if cnt else float("nan"), 3)
        if k != "UPMONTH":
            out[f"R3.{k}.minus_upmonth"] = pair(ratio_diff_ci(e["num"], e["den"], U["num"], U["den"], 1.0), 3)

    # R4 · CORE
    C = days([core_wish(o) for o in tapes])
    out["R4.sharpe"] = fig(ruler.sharpe(C["x"]), 2)
    out["R4.ci"] = pair(ruler.sharpe_ci(C["x"]), 2)
    out["R4.perbar"] = fig(per_bar(C), 2)
    out["R4.perbar_minus_null"] = pair(per_bar_diff_ci(C, N), 2)

    # R5 · three other exits
    for k in EXITS:
        ex = [exit_wish(o, k) for o in tapes]
        E = days([w for w, _ in ex])
        out[f"R5.{k}.sharpe"] = fig(ruler.sharpe(E["x"]), 2)
        out[f"R5.{k}.minus_clock"] = pair(ruler.sharpe_diff_ci(E["x"], K["x"]), 2)
        out[f"R5.{k}.trades"] = whole(sum(a >= WARM for _, tr in ex for a, _ in tr))

    # R6 · a resting stop
    none_x = None
    for r in RUNGS:                                              # NONE is the first
        st = [stop_wish(o, r) for o in tapes]
        S = panel_days(tapes, [s["w"] for s in st], [stop_money(o, s) for o, s in zip(tapes, st)])
        out[f"R6.{r}.sharpe"] = fig(ruler.sharpe(S["x"]), 2)
        if r == "NONE":
            none_x = S["x"]
            continue
        trades = sum(s["trades"] for s in st)
        stopped = sum(t >= WARM for s in st for t, _ in s["stopped"])
        out[f"R6.{r}.minus_nostop"] = pair(ruler.sharpe_diff_ci(S["x"], none_x), 2)
        out[f"R6.{r}.trades"] = whole(trades)
        out[f"R6.{r}.stopped"] = whole(stopped)
        out[f"R6.{r}.hit_pct"] = fig(share(stopped, trades), 1)
        out[f"R6.{r}.dist_atr_median"] = fig(middle([x for s in st for x in s["distances"]]), 2)

    # R7 · the R of the breakout trade
    rt = [x for o in tapes for x in r_trades(o)]
    for k, sel in (("all", rt), ("reached", [x for x in rt if x[3]]), ("never", [x for x in rt if not x[3]])):
        Rv = np.array([x[2] for x in sel])
        out[f"R7.{k}.n"] = whole(len(Rv))
        out[f"R7.{k}.mean_R"] = fig(mean(Rv), 2)
        out[f"R7.{k}.median_R"] = fig(middle(Rv), 2)
        out[f"R7.{k}.winners_pct"] = fig(share((Rv > 0).sum(), len(Rv)), 1)
        out[f"R7.{k}.le_minus1R_pct"] = fig(share((Rv <= -1).sum(), len(Rv)), 1)
    out["R7.share_reached_pct"] = fig(share(sum(x[3] for x in rt), len(rt)), 1)
    out["R7.risk_atr_median"] = fig(middle([x[5] for x in rt]), 2)

    # R8 · the walls
    for L in WALLS:
        W = wall_warm(L)
        on = [i for i, o in enumerate(tapes) if o.n > W]
        out[f"R8.{L}.coins"] = whole(len(on))
        wl = [wall(o, L) for o in tapes]
        out[f"R8.{L}.events"] = whole(sum(int(wl[i][W:].sum()) for i in on))
        if on:
            A, B = days([held_event(x) for x in wl], W), days(null_w, W)
            pa, pb, iv = per_bar(A), per_bar(B), per_bar_diff_ci(A, B)
        else:
            pa, pb, iv = float("nan"), float("nan"), [None, None]
        out[f"R8.{L}.perbar"] = fig(pa, 2)
        out[f"R8.{L}.null_perbar"] = fig(pb, 2)
        out[f"R8.{L}.minus_null"] = pair(iv, 2)

    # R9 · SPRING
    G = days([spring_wish(o) for o in tapes])
    out["R9.sharpe"] = fig(ruler.sharpe(G["x"]), 2)
    out["R9.perbar"] = fig(per_bar(G), 2)
    out["R9.perbar_minus_null"] = pair(per_bar_diff_ci(G, N), 2)

    # C · the cascade
    for b in BASES:
        for a in ARMS:
            cs = [cascade(o, b, a) for o in tapes]
            B_ = days([c["wb"] for c in cs])
            P_ = days([c["wb"] + c["wa"] for c in cs])
            A_ = days([c["wa"] for c in cs])
            tr = [x for c in cs for x in c["closed"] if x[0] >= WARM]
            k = f"C.{b}.{a}."
            out[k + "base_sharpe"] = fig(ruler.sharpe(B_["x"]), 2)
            out[k + "pyr_sharpe"] = fig(ruler.sharpe(P_["x"]), 2)
            out[k + "pyr_minus_base"] = pair(ruler.sharpe_diff_ci(P_["x"], B_["x"]), 2)
            out[k + "base_perbar"] = fig(per_bar(B_), 2)
            out[k + "add_perbar"] = fig(per_bar(A_), 2)
            out[k + "add_minus_base_perbar"] = pair(per_bar_diff_ci(A_, B_), 2)
            out[k + "trades"] = whole(len(tr))
            out[k + "adds"] = whole(sum(x[2] for x in tr))
            out[k + "with_add_pct"] = fig(share(sum(x[2] >= 1 for x in tr), len(tr)), 1)
    return out


def clock_sharpe(tapes: list, warm: int) -> float:
    """R2's sharpe at another warm-up (the open figures of F-16-5)."""
    w = [clock_wish(o)[0] for o in tapes]
    return ruler.sharpe(panel_days(tapes, w, [money(o.d, x)[0] for o, x in zip(tapes, w)], warm)["x"])


# ═════════════════════════════════════════════════════════ the toy's lists
def lists_of_tape(o: Once) -> dict:
    """Part C's lists and counts on one whole tape, no warm-up, under the keys of TOY_ANSWERS.json."""
    def rows(x):
        return np.flatnonzero(x).tolist()

    out = {"bars": o.n, "strong_bars": rows(o.strong), "arm_up": rows(o.arm),
           "trigger_month_up": rows(o.trigger & (o.month > 0)), "bell_up": rows(o.bell), "spring": rows(o.spring),
           "pivot_lows": rows(o.pl), "up_month_bars": int((o.month > 0).sum()), "core_bars": int(core_wish(o).sum())}
    for L in WALLS:
        out[f"wall_{L}"] = rows(wall(o, L))
    out["trades_K18"] = [list(x) for x in clock_wish(o)[1]]
    for k in EXITS:
        out[f"trades_{k}"] = [list(x) for x in exit_wish(o, k)[1]]
    for r in RUNGS:
        if r != "NONE":
            s = stop_wish(o, r)
            out[f"stops_{r}"] = {"trades_from_warm": s["trades"], "stopped": [[t, f"{v:.6f}"] for t, v in s["stopped"]],
                                 "held_bars": int(s["w"].sum())}
    out["r_table"] = [[a, u, f"{R:.6f}", bool(re), bool(st)] for a, u, R, re, st, _ in r_trades(o)]
    for b in BASES:
        for a in ARMS:
            cl = cascade(o, b, a)["closed"]
            out[f"cascade_{b}_{a}"] = [[x[0], x[1], x[2], x[3]] for x in cl if x[2] >= 1]
        out[f"cascade_{b}_trades"] = len(cl)
    return out
