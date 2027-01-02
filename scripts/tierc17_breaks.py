#!/usr/bin/env python
"""TIER-C17 · the deliberate breaks of the red legs.  Each takes the text of scripts/tierc17_rules.py, changes the
one thing named, and loads the result as a separate module; the program itself is never touched.  A break whose
text is not found exactly once raises: a red leg that breaks nothing would prove nothing."""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import sys
import types
from pathlib import Path

SRC = Path(__file__).resolve().parent / "tierc17_rules.py"


def _once(src: str, old: str, new: str) -> str:
    if src.count(old) != 1:
        raise RuntimeError(f"the break's text is found {src.count(old)} times, not once: {old[:60]!r}")
    return src.replace(old, new)


# ── F-17-3
def check_at_every_row(src):
    """The check asked at every row from entry + K on, not at that row alone."""
    return _once(src, "t == entry + check[0] and", "t >= entry + check[0] and")


def stop_before_clock(src):
    """End (c), the closing stop, tested before end (a), the clock."""
    stop = ("        elif cstop is not None and close[t] < close[entry] - cstop * atr[entry]:\n"
            "            name = \"stop\"\n")
    src = _once(src, stop, "")
    return _once(src, "        if t - last >= 18:\n            name = \"clock\"\n",
                 stop.replace("elif", "if", 1) + "        elif t - last >= 18:\n            name = \"clock\"\n")


def floor_moved_every_close(src):
    """B4's step 1 without the "an ATR or more" test: the stop is moved at every close."""
    return _once(src, "abs(ideal - rest) >= atr[t - 1]", "True")


def floor_ideal_from_row_t(src):
    """B4's `ideal` taken from row t, not row t-1."""
    return _once(src, "ideal = close[t - 1] - s * D * atr[t - 1]", "ideal = close[t] - s * D * atr[t]")


def ratchet_armed_by_high(src):
    """The ratchet armed by the row's `high`, not its close."""
    return _once(src, "ratchet is not None and close[t] >= close[entry] + ratchet[0]", "ratchet is not None and high[t] >= close[entry] + ratchet[0]")


def trail_no_way_back(src):
    """B6 with no way back in on a new best close."""
    return _once(src, "            if s * (close[t] - ext) > 0:                         # a new best close: back in\n", "            if False:\n")


# ── F-17-4
def floor_money_left_out(src):
    """The stopped rows' money left out."""
    return _once(src, "net[t] += held[t] * (rs - (T.close[t] / T.close[t - 1] - 1))", "pass")


def band_over_every_row(src):
    """The band path's adjustments counted over every row, not the kept rows."""
    return _once(src, "kept = (T.ot >= t0) & (T.ot <= t1)", "kept = np.ones(T.n, bool)")


def adj_left_out(src):
    """ADJ left out."""
    return _once(src, "out[t] = c[\"q\"][t] * T.u[t - 1]", "out[t] = 0.0 * T.u[t - 1]")


def shock_row_unwalled(src):
    """The shock's own row left unwalled."""
    return _once(src, 'np.searchsorted(tau, T.ot, side="right") >', 'np.searchsorted(tau, T.ot, side="left") >')


# ── F-17-5
def strong_one_late(src):
    """Every strong bar taken one bar late."""
    return _once(src, "self.atr, self.strong, self.month = o.atr, o.strong, o.month",
                 "self.atr, self.strong, self.month = o.atr, np.concatenate([[False], o.strong[:-1]]), o.month")


BREAKS = {f.__name__: f for f in (check_at_every_row, stop_before_clock, floor_moved_every_close, floor_ideal_from_row_t,
                                  ratchet_armed_by_high, trail_no_way_back, floor_money_left_out, band_over_every_row,
                                  adj_left_out, shock_row_unwalled, strong_one_late)}


def broken(name: str):
    src = BREAKS[name](SRC.read_text(encoding="utf-8"))
    m = types.ModuleType(f"tierc17_rules_broken_{name}")
    m.__file__ = str(SRC)
    sys.modules[m.__name__] = m
    exec(compile(src, f"<{name}>", "exec"), m.__dict__)
    return m
