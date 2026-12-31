#!/usr/bin/env python
"""TIER-C16 · the deliberate breaks of the red legs.  Each takes the text of scripts/tierc16_rules.py, changes the
one thing named, and loads the result as a separate module; the program itself is never touched.  A break whose
text is not found exactly once raises: a red leg that breaks nothing would prove nothing."""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
import sys
import types
from pathlib import Path

SRC = Path(__file__).resolve().parent / "tierc16_rules.py"


def _once(src: str, old: str, new: str) -> str:
    if src.count(old) != 1:
        raise RuntimeError(f"the break's text is found {src.count(old)} times, not once: {old[:60]!r}")
    return src.replace(old, new)


def atr_without_row_t(src):
    return _once(src, ".rolling(20).mean().to_numpy()", ".rolling(20).mean().shift(1).to_numpy()")


def pivot_four_a_side(src):
    return _once(src, "PIVOT_SIDE = 5\n", "PIVOT_SIDE = 4\n")


def _blocks(src):
    m = ["        # -- 1. THE END\n", "        # -- 2. THE GATE\n", "        # -- 3. THE EVENT\n",
         "        # -- 4. THE ADD\n", "        # -- 5. THE WISHES\n"]
    for x in m:
        if src.count(x) != 1:
            raise RuntimeError(f"marker {x.strip()!r} is found {src.count(x)} times")
    at = [src.index(x) for x in m]
    return src[:at[0]], [src[a:b] for a, b in zip(at, at[1:])], src[at[4]:]


def event_before_end(src):
    """Step 3 of B11 run before step 1 (order 3, 1, 2, 4, 5), and nothing else."""
    head, (s1, s2, s3, s4), tail = _blocks(src)
    return head + s3 + s1 + s2 + s4 + tail


def event_and_add_before_end(src):
    """Steps 3 and 4 of B11 run before step 1 (order 3, 4, 1, 2, 5)."""
    head, (s1, s2, s3, s4), tail = _blocks(src)
    return head + s3 + s4 + s1 + s2 + tail


def den_in_rows_held(src):
    return _once(src, "np.abs(w[warm - 1:o.n - 1])", "(np.abs(w[warm - 1:o.n - 1]) > 0)")


BREAKS = {f.__name__: f for f in (atr_without_row_t, pivot_four_a_side, event_before_end, event_and_add_before_end,
                                  den_in_rows_held)}


def broken(name: str):
    src = BREAKS[name](SRC.read_text(encoding="utf-8"))
    m = types.ModuleType(f"tierc16_rules_broken_{name}")
    m.__file__ = str(SRC)
    sys.modules[m.__name__] = m
    exec(compile(src, f"<{name}>", "exec"), m.__dict__)
    return m
