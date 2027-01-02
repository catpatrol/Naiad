#!/usr/bin/env python
"""TIER-C17 · Part B · THE RULES, written from the contract's text alone (exchange/queue/2027-01-02_TC17_APOLLO.md).

One tape is a table of closed 4-hour bars, rows 0 … n-1, with open_time, open, high, low, close, f.  A wish w[t] is the
position wanted from the close of row t and earns the return of row t+1.  Everything named `ruler.` is the frozen ruler;
everything named `R16.` is TIER-C16's own latched program: both are called and never rewritten.

  B1  Tape                              what is computed once per tape
  B2  CELLS, walk, adj, cell_net        the breakout trade and its ends, the 44 cells, their money
  B3  book_wish, book_net               the book of a cell; BOOK = the book of CLOCK, CHECK = the book of PX_3_0
  B4  floor, floor_net                  the resting stop
  B6  whole_trail                       the trail on a whole position
  B7  long_only, short_only, regime, shocks, walled, shock_wish
  B8  net_cost_twice, max_dd_pct
  B9  size_of_legs, band_path, size_rows
  rows_K, rows_B, size_rows             Part D's rows as text;  lists_of_tape  Part C's lists"""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc16_rules as R16  # noqa: E402

ruler = R16.ruler
fig, pair, whole, share, mean = R16.fig, R16.pair, R16.whole, R16.share, R16.mean
WARM = R16.WARM                                                  # 1300
MS_4H = R16.MS_4H                                                # 14,400,000

# B3 · three constants, exactly
B = 0.011967068373961814
kT = 69.62780537321304
kB = 113.97478912509257

FLOORS = tuple((D, P) for D in (6, 8, 10, 12, 16) for P in (1, 6))
TRAILS = (3, 4, 5, 6, 8, 10, 12)
SHOCKS = (2, 3, 4)
ACCOUNTS = (200, 500, 1000, 1400, 2000, 3000)


# ═════════════════════════════════════════════════════════ B2 · the 44 cells, by their ids
def _cells() -> tuple:
    c = {f"PX_{K}_0": {"check": (K, 0)} for K in (2, 3, 4, 5, 6, 9)}
    c.update({f"PX_{K}_1": {"check": (K, 1)} for K in (3, 6, 9)})
    c.update({"CS_1p5": {"cstop": 1.5}, "CS_2": {"cstop": 2}, "CS_3": {"cstop": 3}})
    tp = {f"R_{a}_{b}": {"ratchet": (a, b)} for a, b in ((2, 0), (2, 1), (3, 0), (3, 1), (3, 2), (4, 2))}
    tp.update({f"TR_{m}": {"trail": m} for m in (2, 3, 4)})
    tp.update({f"TG_{g}": {"target": g} for g in (2, 3, 4, 6)})
    tp.update({f"HF_{g}": {"half": g} for g in (2, 3, 4)})
    with_check = {"C" + k: {**v, "check": (3, 0)} for k, v in tp.items()}
    return {**c, **tp, **with_check}, tuple(tp), tuple(with_check)


CELLS, PLAIN_TP, CHECK_TP = _cells()                             # 44 cells; sixteen of take-profit; the same with the check
TAKE_PROFIT = PLAIN_TP + CHECK_TP                                # the 32


# ═════════════════════════════════════════════════════════ B1 · once per tape
class Tape:
    def __init__(self, d, name: str):
        o = R16.Once(d)
        self.once, self.d, self.name, self.n, self.ot = o, d, name, o.n, o.ot
        self.open, self.high, self.low, self.close = o.open, o.high, o.low, o.close
        self.atr, self.strong, self.month = o.atr, o.strong, o.month
        self.u = ruler.unit_size(self.close)                     # B2: the closes as a plain array of numbers
        self.tide = np.nan_to_num(ruler.trend_base(d), nan=0.0)  # B3


# ═════════════════════════════════════════════════════════ B2 · the breakout trade and its ends
def walk(T: Tape, cell: dict) -> dict:
    """w, q, rs, and the closed trades [(entry, end row, name, MOVE, reached)].  `cell` = {} is the clock alone."""
    n = T.n
    check, cstop, ratchet = cell.get("check"), cell.get("cstop"), cell.get("ratchet")
    trail, target, half = cell.get("trail"), cell.get("target"), cell.get("half")
    g = target if target is not None else half
    w, q, rs, closed = np.zeros(n), np.zeros(n), np.zeros(n), []
    strong, atr = T.strong.tolist(), T.atr.tolist()
    op, high, close = T.open.tolist(), T.high.tolist(), T.close.tolist()
    in_trade = False
    entry = last = -1
    took = armed = reached = False
    mx = level = hmove = 0.0
    for t in range(n):
        if not in_trade:
            if strong[t]:
                in_trade, entry, last = True, t, t
                took = armed = reached = False
                mx = close[t]
                if g is not None:
                    level = close[t] + g * atr[t]
                w[t] = 1.0
            continue
        # -- 1. THE TARGET
        if target is not None and high[t] >= level:
            fill = max(level, op[t])
            q[t], rs[t] = 1.0, fill / close[t - 1] - 1
            closed.append((entry, t, "target", (fill - close[entry]) / atr[entry], reached))
            in_trade = False
            continue
        # -- 2. THE HALF
        if half is not None and not took and high[t] >= level:
            fill = max(level, op[t])
            q[t], rs[t] = 0.5, fill / close[t - 1] - 1
            took = True
            hmove = (fill - close[entry]) / atr[entry]
        # -- 3. WHAT THE CLOSE CHANGES
        if strong[t]:
            last = t
        mx = max(mx, close[t])
        if close[t] >= close[entry] + 2 * atr[entry]:
            reached = True
        if ratchet is not None and close[t] >= close[entry] + ratchet[0] * atr[entry]:
            armed = True
        # -- 4. THE ENDS ON THE CLOSE
        name = None
        if t - last >= 18:
            name = "clock"
        elif check is not None and t == entry + check[0] and close[t] < close[entry] + check[1] * atr[entry]:
            name = "check"
        elif cstop is not None and close[t] < close[entry] - cstop * atr[entry]:
            name = "stop"
        elif ratchet is not None and armed and close[t] < close[entry] + ratchet[1] * atr[entry]:
            name = "ratchet"
        elif trail is not None and close[t] < mx - trail * atr[t]:
            name = "trail"
        if name is not None:
            move = (close[t] - close[entry]) / atr[entry]
            if took:
                move = 0.5 * hmove + 0.5 * move
            closed.append((entry, t, name, move, reached))
            in_trade = False
            continue
        # -- 5. THE WISH
        w[t] = 0.5 if took else 1.0
    return {"w": w, "q": q, "rs": rs, "closed": closed}


def adj(T: Tape, c: dict) -> np.ndarray:
    """ADJ[t]: what the share sold inside row t earned more or less than the close of row t; 0 before WARM."""
    out = np.zeros(T.n)
    for t in np.flatnonzero(c["q"] > 0).tolist():
        if t >= WARM:
            out[t] = c["q"][t] * T.u[t - 1] * (c["rs"][t] - (T.close[t] / T.close[t - 1] - 1))
    return out


def cell_net(T: Tape, c: dict) -> np.ndarray:
    return R16.money(T.d, c["w"])[0] + adj(T, c)


# ═════════════════════════════════════════════════════════ B3 · the book
def book_wish(T: Tape, c: dict) -> np.ndarray:
    return B * (0.6 * kT * T.tide + 0.4 * kB * c["w"])


def book_net(T: Tape, c: dict) -> np.ndarray:
    return R16.money(T.d, book_wish(T, c))[0] + B * 0.4 * kB * adj(T, c)


# ═════════════════════════════════════════════════════════ B4 · the floor
def sign(v: float) -> int:
    return 1 if v > 0 else (-1 if v < 0 else 0)


def floor(T: Tape, w: np.ndarray, D: float, P: int) -> dict:
    """The wish actually held, and the stopped rows [(t, side, rs)] of the whole tape."""
    n = T.n
    held = np.zeros(n)
    held[0] = w[0]
    rest, side, until, stopped = None, 0, 0, []
    op, high, low, close, atr, want = (x.tolist() for x in (T.open, T.high, T.low, T.close, T.atr, w))
    for t in range(1, n):
        # -- 1. WHERE THE STOP RESTS after the close of row t-1
        s = sign(held[t - 1])
        if s == 0 or atr[t - 1] != atr[t - 1]:
            rest, side = None, 0
        else:
            ideal = close[t - 1] - s * D * atr[t - 1]
            if rest is None or side != s or abs(ideal - rest) >= atr[t - 1]:
                rest = ideal
            side = s
        # -- 2. IS IT TOUCHED in row t
        if rest is not None:
            fill = None
            if side == 1 and low[t] <= rest:
                fill = min(rest, op[t]) * 0.995
            elif side == -1 and high[t] >= rest:
                fill = max(rest, op[t]) * 1.005
            if fill is not None:
                stopped.append((t, side, fill / close[t - 1] - 1))
                until = t + P
                rest, side = None, 0
        # -- 3. THE WISH
        held[t] = 0.0 if t < until else want[t]
    return {"w": held, "stopped": stopped}


def floor_net(T: Tape, f: dict) -> np.ndarray:
    net, held = R16.money(T.d, f["w"])
    net = net.copy()
    for t, _side, rs in f["stopped"]:
        if t >= WARM:
            net[t] += held[t] * (rs - (T.close[t] / T.close[t - 1] - 1))
    return net


# ═════════════════════════════════════════════════════════ B6 · the trail on a whole position
def whole_trail(T: Tape, w: np.ndarray, m: float) -> dict:
    """The wish actually held, and the EXITS [(t, side)] of the whole tape."""
    n = T.n
    held, exits = np.zeros(n), []
    side, out, ext = 0, False, 0.0
    close, atr, want = T.close.tolist(), T.atr.tolist(), w.tolist()
    for t in range(n):
        s = sign(want[t])
        if s == 0:
            side, out = 0, False
            continue
        if s != side:                                            # a RUN begins
            side, ext, out = s, close[t], False
            held[t] = want[t]
            continue
        if out:
            if s * (close[t] - ext) > 0:                         # a new best close: back in
                out, ext = False, close[t]
                held[t] = want[t]
            continue
        if s * (close[t] - ext) > 0:
            ext = close[t]
        if atr[t] == atr[t] and s * (ext - close[t]) > m * atr[t]:
            out = True
            exits.append((t, s))
        else:
            held[t] = want[t]
    return {"w": held, "exits": exits}


# ═════════════════════════════════════════════════════════ B7 · long-only, and three market-wide rules
def long_only(w: np.ndarray) -> np.ndarray:
    return np.maximum(w, 0.0)


def short_only(w: np.ndarray) -> np.ndarray:
    return np.minimum(w, 0.0)


def from_lead(T: Tape, lead: Tape, v: np.ndarray) -> np.ndarray:
    """A value of the lead on this tape's rows, by open_time; 0 where the lead has no such row."""
    i = np.searchsorted(lead.ot, T.ot)
    i = np.minimum(i, lead.n - 1)
    return np.where(lead.ot[i] == T.ot, v[i], 0.0)


def regime(T: Tape, lead: Tape, w: np.ndarray, kind: str) -> np.ndarray:
    if kind == "REG_M":
        v = lead.month
    elif kind == "REG_T":
        v = np.sign(lead.tide)
    else:
        raise ValueError(kind)
    g = from_lead(T, lead, v)
    return np.where(g > 0, np.maximum(w, 0.0), np.where(g < 0, np.minimum(w, 0.0), 0.0))


def shocks(lead: Tape, k: float) -> tuple:
    """(the rows of the DOWN shocks, the rows of the UP shocks) of the lead tape."""
    c, a = lead.close, lead.atr
    step, before = c[1:] - c[:-1], a[:-1]
    row = np.arange(1, lead.n)
    with np.errstate(invalid="ignore"):
        down = (row >= 20) & (step <= -k * before)
        up = (row >= 20) & (step >= k * before)
    return row[down], row[up]


def walled(T: Tape, lead: Tape, rows: np.ndarray) -> np.ndarray:
    """True where T's open_time lies in [tau, tau + 6 x 14,400,000) for the open_time tau of some shock row."""
    tau = lead.ot[rows]
    return np.searchsorted(tau, T.ot, side="right") > np.searchsorted(tau, T.ot - 6 * MS_4H, side="right")


def shock_wish(T: Tape, lead: Tape, w: np.ndarray, k: float) -> np.ndarray:
    down, up = shocks(lead, k)
    no_long, no_short = walled(T, lead, down), walled(T, lead, up)
    return np.where((no_long & (w > 0)) | (no_short & (w < 0)), 0.0, w)


# ═════════════════════════════════════════════════════════ B8 · two more figures of a wish
def net_cost_twice(T: Tape, w: np.ndarray) -> np.ndarray:
    net, held = R16.money(T.d, w)
    before = np.concatenate([[0.0], held[:-1]])
    out = net.copy()
    out[WARM:] = net[WARM:] - 0.0005 * np.abs(held[WARM:] - before[WARM:])
    return out


def max_dd_pct(x: np.ndarray) -> float:
    c = np.cumsum(x)
    return float(100 * (np.maximum.accumulate(c) - c).max())


def worst_day_pct(x: np.ndarray) -> float:
    return float(100 * x.min())


def worst_week_pct(x: np.ndarray) -> float:
    return float(100 * pd.Series(x).rolling(7).sum().min())


# ═════════════════════════════════════════════════════════ a panel: a list of tapes, with what is computed once for it
def panel_x(tapes: list, wishes: list, nets: list) -> np.ndarray:
    """B3 of TIER-C16, steps 1 to 4: one figure a UTC day."""
    return R16.panel_days(tapes, wishes, nets)["x"]


def trade_figures(closed: list) -> dict:
    """The ten, over [(entry, end, name, MOVE, reached)] already counted from WARM."""
    a = np.array([c[3] for c in closed], float)
    bars = np.array([c[1] - c[0] for c in closed], float)
    gave = sum(1 for c in closed if c[4] and c[3] < 0)
    n, lose = len(a), a < 0
    return {"trades": whole(n),
            "winners_pct": fig(share((a > 0).sum(), n), 1),
            "mean_atr": fig(mean(a), 2),
            "mean_loser_atr": fig(mean(a[lose]), 2),
            "le_minus2_pct": fig(share((a <= -2).sum(), n), 1),
            "le_minus3_pct": fig(share((a <= -3).sum(), n), 1),
            "bars_in_losers": fig(mean(bars[lose]), 1),
            "p5_atr": fig(float(np.percentile(a, 5)) if n else None, 2),
            "worst_atr": fig(float(a.min()) if n else None, 2),
            "gave_back_pct": fig(share(gave, n), 1)}


def leave_one_out(tapes: list, wA: list, nA: list, wB: list, nB: list) -> tuple:
    """(the lowest low end of Sharpe A minus Sharpe B with one tape left out, that tape's name); the earlier if equal."""
    best, name = None, None
    if len(tapes) > 1:
        for j in range(len(tapes)):
            keep = [i for i in range(len(tapes)) if i != j]
            P = [tapes[i] for i in keep]
            low = ruler.sharpe_diff_ci(panel_x(P, [wA[i] for i in keep], [nA[i] for i in keep]),
                                       panel_x(P, [wB[i] for i in keep], [nB[i] for i in keep]))[0]
            if low is not None and (best is None or low < best):
                best, name = low, tapes[j].name
    return best, name


class Panel:
    def __init__(self, tapes: list, lead: Tape):
        self.tapes, self.lead, self._walks = tapes, lead, {}

    def walks(self, cell_id: str) -> list:
        """The cell walked on every tape, once; CLOCK is the cell with no end but the clock."""
        if cell_id not in self._walks:
            cell = {} if cell_id == "CLOCK" else CELLS[cell_id]
            self._walks[cell_id] = [walk(T, cell) for T in self.tapes]
        return self._walks[cell_id]

    def x(self, wishes: list, nets: list | None = None) -> np.ndarray:
        nets = [R16.money(T.d, w)[0] for T, w in zip(self.tapes, wishes)] if nets is None else nets
        return panel_x(self.tapes, wishes, nets)


# ═════════════════════════════════════════════════════════ Part D · the 587 K rows of a panel
def rows_K(P: Panel) -> dict:
    out = {}

    def of_cell(cid):
        ws = P.walks(cid)
        nets = [cell_net(T, c) for T, c in zip(P.tapes, ws)]
        counted = [c for w in ws for c in w["closed"] if c[0] >= WARM]
        return [w["w"] for w in ws], nets, P.x([w["w"] for w in ws], nets), counted

    wC, nC, xC, closed = of_cell("CLOCK")
    out["K.CLOCK.sharpe"] = fig(ruler.sharpe(xC), 2)
    out.update({f"K.CLOCK.{k}": v for k, v in trade_figures(closed).items()})
    for cid in CELLS:
        wA, nA, xA, closed = of_cell(cid)
        k = f"K.{cid}."
        out[k + "sharpe"] = fig(ruler.sharpe(xA), 2)
        out[k + "minus_clock"] = pair(ruler.sharpe_diff_ci(xA, xC), 2)
        out[k + "cut_pct"] = fig(share(sum(c[2] != "clock" for c in closed), len(closed)), 1)
        out.update({k + f: v for f, v in trade_figures(closed).items()})
        if cid == "PX_3_0":
            hf = len(xA) // 2
            out[k + "minus_clock_first_half"] = pair(ruler.sharpe_diff_ci(xA[:hf], xC[:hf]), 2)
            out[k + "minus_clock_second_half"] = pair(ruler.sharpe_diff_ci(xA[hf:], xC[hf:]), 2)
            low, name = leave_one_out(P.tapes, wA, nA, wC, nC)
            out[k + "loo_lowest_low"] = fig(low, 2)
            out[k + "loo_tape"] = "none" if name is None else name
    return out


# ═════════════════════════════════════════════════════════ Part D · the 266 B rows of a panel
def rows_B(P: Panel) -> dict:
    out, tapes, lead = {}, P.tapes, P.lead

    def s(x):
        return fig(ruler.sharpe(x), 2)

    def minus(a, b):
        return pair(ruler.sharpe_diff_ci(a, b), 2)

    def falls(k, x):
        out[k + "worst_day_pct"] = fig(worst_day_pct(x), 2)
        out[k + "worst_week_pct"] = fig(worst_week_pct(x), 2)
        out[k + "max_dd_pct"] = fig(max_dd_pct(x), 2)

    # BOOK and CHECK
    wBOOK = [book_wish(T, c) for T, c in zip(tapes, P.walks("CLOCK"))]
    wCHECK = [book_wish(T, c) for T, c in zip(tapes, P.walks("PX_3_0"))]
    xBOOK, xCHECK = P.x(wBOOK), P.x(wCHECK)
    x2BOOK = P.x(wBOOK, [net_cost_twice(T, w) for T, w in zip(tapes, wBOOK)])
    x2CHECK = P.x(wCHECK, [net_cost_twice(T, w) for T, w in zip(tapes, wCHECK)])
    out["B.BOOK.sharpe"] = s(xBOOK)
    out["B.BOOK.ci"] = pair(ruler.sharpe_ci(xBOOK), 2)
    falls("B.BOOK.", xBOOK)
    out["B.BOOK.sharpe_cost2x"] = s(x2BOOK)
    out["B.CHECK.sharpe"] = s(xCHECK)
    out["B.CHECK.minus_book"] = minus(xCHECK, xBOOK)
    falls("B.CHECK.", xCHECK)
    out["B.CHECK.sharpe_cost2x"] = s(x2CHECK)
    out["B.CHECK.minus_book_cost2x"] = minus(x2CHECK, x2BOOK)

    # the ten floors
    span = sum(T.n - WARM for T in tapes if T.n > WARM) / 2191.5
    for D, pause in FLOORS:
        fl = [floor(T, w, D, pause) for T, w in zip(tapes, wCHECK)]
        x = P.x([f["w"] for f in fl], [floor_net(T, f) for T, f in zip(tapes, fl)])
        k = f"B.F{D}_P{pause}."
        sides = [side for f in fl for t, side, _ in f["stopped"] if t >= WARM]
        out[k + "sharpe"] = s(x)
        out[k + "minus_check"] = minus(x, xCHECK)
        out[k + "stopped_long"] = whole(sides.count(1))
        out[k + "stopped_short"] = whole(sides.count(-1))
        out[k + "fired_per_coin_year"] = fig(len(sides) / span, 2)
        falls(k, x)

    # the book of each of the 32 take-profit cells
    for cid in TAKE_PROFIT:
        ws = P.walks(cid)
        x = P.x([book_wish(T, c) for T, c in zip(tapes, ws)], [book_net(T, c) for T, c in zip(tapes, ws)])
        k = f"B.{cid}."
        out[k + "sharpe"] = s(x)
        out[k + "minus_book"] = minus(x, xBOOK)
        if cid in CHECK_TP:
            out[k + "minus_check"] = minus(x, xCHECK)

    # the trail on a whole position
    for m in TRAILS:
        tr = [whole_trail(T, w, m) for T, w in zip(tapes, wBOOK)]
        x = P.x([r["w"] for r in tr])
        k = f"B.BT{m}."
        on = sum(int((w[WARM:] != 0).sum()) for w in wBOOK)
        flat = sum(int(((w[WARM:] != 0) & (r["w"][WARM:] == 0)).sum()) for w, r in zip(wBOOK, tr))
        out[k + "sharpe"] = s(x)
        out[k + "minus_book"] = minus(x, xBOOK)
        out[k + "exits"] = whole(sum(t >= WARM for r in tr for t, _ in r["exits"]))
        out[k + "flat_pct"] = fig(share(flat, on), 1)
        falls(k, x)
        x = P.x([whole_trail(T, w, m)["w"] for T, w in zip(tapes, wCHECK)])
        k = f"B.CBT{m}."
        out[k + "sharpe"] = s(x)
        out[k + "minus_check"] = minus(x, xCHECK)
        out[k + "max_dd_pct"] = fig(max_dd_pct(x), 2)

    # long-only, short-only
    x = P.x([long_only(w) for w in wBOOK])
    out["B.LONG.sharpe"] = s(x)
    out["B.LONG.minus_book"] = minus(x, xBOOK)
    falls("B.LONG.", x)
    x = P.x([short_only(w) for w in wBOOK])
    out["B.SHORT.sharpe"] = s(x)
    out["B.SHORT.ci"] = pair(ruler.sharpe_ci(x), 2)

    # the market-wide rules
    for kind in ("REG_M", "REG_T"):
        x = P.x([regime(T, lead, w, kind) for T, w in zip(tapes, wBOOK)])
        out[f"B.{kind}.sharpe"] = s(x)
        out[f"B.{kind}.minus_book"] = minus(x, xBOOK)
    for h in SHOCKS:
        x = P.x([shock_wish(T, lead, w, h) for T, w in zip(tapes, wBOOK)])
        down, up = shocks(lead, h)
        k = f"B.SH{h}."
        out[k + "sharpe"] = s(x)
        out[k + "minus_book"] = minus(x, xBOOK)
        out[k + "down_shocks"] = whole((down >= WARM).sum())
        out[k + "up_shocks"] = whole((up >= WARM).sum())
    return out


# ═════════════════════════════════════════════════════════ B9 · size, for a list of tapes
def size_of_legs(T: Tape) -> dict:
    i = np.flatnonzero(T.strong)
    i = i[i >= WARM]
    leg = 100 * B * 0.4 * kB * T.u[i] / 5
    per = leg * T.atr[i] / T.close[i]
    some = len(i) > 0
    return {"leg_pct_median": fig(float(np.median(leg)) if some else None, 2),
            "pct_per_atr_median": fig(float(np.median(per)) if some else None, 3),
            "pct_per_atr_p90": fig(float(np.percentile(per, 90)) if some else None, 3)}


def band_path(T: Tape, wb: np.ndarray, t0: int, t1: int) -> list:
    """The sizes of the adjustments of one tape over its kept rows."""
    f = np.nan_to_num(B * (0.6 * kT * T.tide + 0.4 * kB * wb) * T.u / 5, nan=0.0)
    full = np.nan_to_num(B * (0.6 * kT + 0.4 * kB) * T.u / 5, nan=0.0)
    kept = (T.ot >= t0) & (T.ot <= t1)
    h, sizes = 0.0, []
    for ft, whole_ft in zip(f[kept].tolist(), full[kept].tolist()):
        before = h
        if abs(ft - h) >= 0.1 * whole_ft:
            h = ft
        if h != before:
            sizes.append(abs(h - before))
    return sizes


def size_rows(tapes: list) -> dict:
    out = {}
    for T in tapes:
        out.update({f"S.{T.name}.{k}": v for k, v in size_of_legs(T).items()})
    t0 = max(int(T.ot[WARM]) for T in tapes)
    t1 = min(int(T.ot[-1]) for T in tapes)
    years = (t1 - t0) / (365.25 * 86_400_000)
    for book, cell in (("BOOK", {}), ("CHECK", CELLS["PX_3_0"])):
        size = np.array([z for T in tapes for z in band_path(T, walk(T, cell)["w"], t0, t1)], float)
        turnover = size.sum() / years
        k = f"S.{book}."
        out[k + "adjustments_per_year"] = fig(len(size) / years, 1)
        out[k + "turnover_x_per_year"] = fig(turnover, 1)
        out[k + "fees_pct_per_year"] = fig(100 * 0.00045 * turnover, 2)
        for A in ACCOUNTS:
            under = size * A < 10
            out[k + f"A{A}.under_min_pct"] = fig(share(under.sum(), len(size)), 1)
            out[k + f"A{A}.under_min_turnover_pct"] = fig(share(size[under].sum(), size.sum()), 1)
    return out


# ═════════════════════════════════════════════════════════ Part C · the toy's lists, on one whole tape, no warm-up
def lists_of_tape(T: Tape) -> dict:
    side = {1: "long", -1: "short"}
    out = {"bars": T.n, "strong_bars": np.flatnonzero(T.strong).tolist()}
    walks = {cid: walk(T, cell) for cid, cell in {"CLOCK": {}, **CELLS}.items()}
    for cid, c in walks.items():
        out[f"trades_{cid}"] = [[a, b, name] for a, b, name, _, _ in c["closed"]]
        if "HF_" in cid:
            out[f"taken_{cid}"] = np.flatnonzero(c["q"] == 0.5).tolist()
    wBOOK, wCHECK = book_wish(T, walks["CLOCK"]), book_wish(T, walks["PX_3_0"])
    for D, P in FLOORS:
        out[f"floor_F{D}_P{P}"] = [[t, side[s], f"{rs:.6f}"] for t, s, rs in floor(T, wCHECK, D, P)["stopped"]]
    for m in TRAILS:
        out[f"bt_{m}"] = [[t, side[s]] for t, s in whole_trail(T, wBOOK, m)["exits"]]
    for k in SHOCKS:
        down, up = shocks(T, k)
        out[f"shock_down_{k}"], out[f"shock_up_{k}"] = down.tolist(), up.tolist()
    return out
