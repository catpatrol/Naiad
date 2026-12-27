"""The box (per coin, one at a time) and the three setups that trade it.

Mechanical box.  With no live box, at the first bar that has 55 earlier bars: box = [lowest low, highest
high] of those 55.  Each bar: out = +1 if close > box high, -1 if close < box low, else 0; a counter of
consecutive bars with out != 0; the box DIES when the counter reaches 3; age = bars since the birth bar;
ESTABLISHED = age >= 55 and not dying on this bar; pos = (close - low) / (high - low).  After a death the
next bar gives birth to a new box.  A missing close kills the box and flattens.

Order within a bar: exits, then entries.  Exit for an open position: its age counts up by one; it closes
if the box dies, or it is long and pos >= 0.5, or short and pos <= 0.5, or its age reaches 18 (BOX-EDGE:
28, its age set back to 0 on every bar it is again in its zone).  Entries only when ESTABLISHED and the
coin is past warm-up; a new entry sets the position's age to 0.

Called box (R-OPERATOR).  `arm` is a tuple of windows (first bar open, end bar open, low, high): the box is
alive on the bars inside a window, with the bounds the call names (or, when it names none, the channel of
the 55 bars before the window's first bar); it is ESTABLISHED from its first bar; "the box dies" reads "the
call ends".  With die=True (the twin streams) it also dies on three closes in a row outside it, and stays
dead to the window's end.
"""
import numpy as np

HOLD = {"WICK": 18, "DEVIATION": 18, "EDGE": 28}
LOOK, EST_AGE, DIE_AT = 55, 55, 3


def run(d, kind: str, warm: int = 600, arm=None, die: bool = False) -> dict:
    hi_, lo_, c_ = d.high.to_numpy(float), d.low.to_numpy(float), d.close.to_numpy(float)
    ot = d.open_time.to_numpy(np.int64)
    filled = d.filled.to_numpy(bool) if "filled" in d else np.zeros(len(d), bool)
    n, hold = len(d), HOLD[kind]
    sig, birth, est_a = np.zeros(n), np.zeros(n, np.int64), np.zeros(n, bool)
    live, lo, hi, born, cnt, prev_out = False, 0.0, 0.0, 0, 0, 0
    p, page, pb = 0, 0, 0
    win, dead_in_win = None, False
    for i in range(n):
        c = c_[i]
        missing = bool(filled[i]) or not np.isfinite(c)
        swapped = False
        if arm is None:
            if not live and i >= LOOK and not missing:
                lo, hi = lo_[i - LOOK:i].min(), hi_[i - LOOK:i].max()
                live, born, cnt, prev_out = True, i, 0, 0
        else:
            w = next((x for x in arm if x[0] <= ot[i] < x[1]), None)
            if w is not win:
                swapped = p != 0                           # the call that opened this position has ended
                win, dead_in_win, live = w, False, False
                if w is not None:
                    if w[2] is not None:
                        lo, hi, live = float(w[2]), float(w[3]), True
                    elif i >= LOOK:
                        lo, hi, live = lo_[i - LOOK:i].min(), hi_[i - LOOK:i].max(), True
                    born, cnt, prev_out = i, 0, 0
            if dead_in_win:
                live = False
        if live and missing:
            live = False
            dead_in_win = True
        out, dying, est, pos = 0, False, False, np.nan
        if live:
            out = 1 if c > hi else (-1 if c < lo else 0)
            cnt = cnt + 1 if out else 0
            dying = cnt >= DIE_AT and (arm is None or die)
            est = (not dying) and (arm is not None or i - born >= EST_AGE)
            pos = (c - lo) / (hi - lo) if hi > lo else np.nan
        # ── exits
        if p:
            page += 1
            if kind == "EDGE" and live and out == 0 and ((p > 0 and pos <= 0.2) or (p < 0 and pos >= 0.8)):
                page = 0
            if swapped or (not live) or dying or (p > 0 and pos >= 0.5) or (p < 0 and pos <= 0.5) or page >= hold:
                p = 0
        # ── entries
        if est and i >= warm:
            e = 0
            if kind == "WICK":
                if lo_[i] < lo and out == 0 and not hi_[i] > hi:
                    e = 1
                elif hi_[i] > hi and out == 0 and not lo_[i] < lo:
                    e = -1
            elif kind == "DEVIATION":
                if out == 0 and prev_out == -1:
                    e = 1
                elif out == 0 and prev_out == 1:
                    e = -1
            else:
                if out == 0 and pos <= 0.2:
                    e = 1
                elif out == 0 and pos >= 0.8:
                    e = -1
            if e:
                p, page, pb = e, 0, int(ot[i])
        sig[i], birth[i], est_a[i] = p, (pb if p else 0), est
        prev_out = out
        if dying:
            live = False
            if arm is not None:
                dead_in_win = True
    return {"sig": sig, "birth": birth, "established": est_a}


def module(kind: str, name: str, rule: str):
    """The three BOX attachments share this machine and differ in their entry test."""
    from . import _std

    def series(d, arm=None, die=False):
        r = run(d, kind, 600, arm, die)
        return r["sig"], r["birth"]

    def wishes(tape, bell, arm=None, die=False):
        out = {}
        for coin, d in tape.items():
            if len(d):
                w, b = series(d, None if arm is None else arm.get(coin, ()), die)
                out[coin] = (float(w[-1]), int(b[-1]))
        return out

    return series, wishes
