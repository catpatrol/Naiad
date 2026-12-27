#!/usr/bin/env python
"""TIER-C15 · Part D2 · box-twin — a box drawn from closes.

Contract: exchange/queue/2026-12-26_TC15_APOLLO.md (PART D, D2; fixture F-15-6).  Run after the latch.

THE TWIN is the box program (research_outputs/tierc15/engine_2635bf0/setups/_box.py as committed at 2635bf0,
sha256 404cd4a0…) with ONE change: a box's bottom and top are the lowest and the highest CLOSE of the 55 bars
before its birth, where the program takes the lowest low and the highest high.  Nothing else changes — not the
three entries (BOX-WICK still tests the bar's low and high against the box), not the death by three closes, not
a constant.  The copy stands below between the two marker lines, byte for byte the program but for the lines
of the change; `run(..., twin=False)` undoes the change and gives the program's `sig` bit for bit (fixture_6).

Writes research_outputs/tierc15/BOX_TWIN.json (or <--out-dir>/BOX_TWIN.json): for each of the three setups,
original beside twin, on the 17 and on the 30 — the stream's Sharpe with its interval, twin minus original with
its paired interval, trades, closed trades, winners, mean move, trades ended by the death of their box, the
share of trades in a box whose top is more than twice its bottom, BOX-EDGE's trades longer than 100 bars — and
the cascade table; then the comparison with the reviewer's figures (the contract's text only) and the word.

Run:  ~/venvs/naiad/bin/python -B scripts/tierc15_boxtwin.py [--out-dir DIR]
      ~/venvs/naiad/bin/python -B scripts/tierc15_boxtwin.py --fixture        (F-15-6 alone, to the screen)
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)

# >>>>> THE COPY BEGINS (setups/_box.py at 2635bf0; the lines of the one change carry the word `twin` or `blo_`)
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


def run(d, kind: str, warm: int = 600, arm=None, die: bool = False, twin: bool = True) -> dict:
    hi_, lo_, c_ = d.high.to_numpy(float), d.low.to_numpy(float), d.close.to_numpy(float)
    blo_, bhi_ = (c_, c_) if twin else (lo_, hi_)      # THE ONE CHANGE: a box is drawn from closes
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
                lo, hi = blo_[i - LOOK:i].min(), bhi_[i - LOOK:i].max()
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
                        lo, hi, live = blo_[i - LOOK:i].min(), bhi_[i - LOOK:i].max(), True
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
# <<<<< THE COPY ENDS


# ═════════════════════════════════════════════════════════ Part D2 — this tier's own code from here on
import argparse  # noqa: E402
import difflib  # noqa: E402
import hashlib  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc15_lib as L  # noqa: E402

R = L.R
KINDS = ("WICK", "DEVIATION", "EDGE")
BOX_SETUPS = ("BOX-WICK", "BOX-DEVIATION", "BOX-EDGE")
GROUPS = (("17", "F17"), ("30", "N30"))
CASCADE_OPEN = "2025-10-10 20:00"                          # the bar opening 2025-10-10 20:00 UTC
CASCADE_MS = int(pd.Timestamp(CASCADE_OPEN).value // 1_000_000)
_BEGIN, _END = "# >>>>> " + "THE COPY BEGINS", "# <<<<< " + "THE COPY ENDS"

# the one change, line for line: (the program's line, the twin's line); an empty first member = a line added
ONE_CHANGE = (
    ("def run(d, kind: str, warm: int = 600, arm=None, die: bool = False) -> dict:",
     "def run(d, kind: str, warm: int = 600, arm=None, die: bool = False, twin: bool = True) -> dict:"),
    ("",
     "    blo_, bhi_ = (c_, c_) if twin else (lo_, hi_)      # THE ONE CHANGE: a box is drawn from closes"),
    ("                lo, hi = lo_[i - LOOK:i].min(), hi_[i - LOOK:i].max()",
     "                lo, hi = blo_[i - LOOK:i].min(), bhi_[i - LOOK:i].max()"),
    ("                        lo, hi, live = lo_[i - LOOK:i].min(), hi_[i - LOOK:i].max(), True",
     "                        lo, hi, live = blo_[i - LOOK:i].min(), bhi_[i - LOOK:i].max(), True"),
)

# the reviewer's figures, from the contract's text (D2): twin minus original, its paired interval, trades original → twin
REVIEWER = {
    ("BOX-WICK", "17"): (-0.064, -0.689, 0.435, 704, 859), ("BOX-WICK", "30"): (-0.224, -0.711, 0.284, 1214, 1458),
    ("BOX-DEVIATION", "17"): (0.310, -0.607, 0.918, 307, 403), ("BOX-DEVIATION", "30"): (-0.205, -0.875, 0.494, 540, 634),
    ("BOX-EDGE", "17"): (0.048, -0.506, 0.565, 1233, 1332), ("BOX-EDGE", "30"): (-0.378, -0.769, -0.032, 2062, 2319),
}
REVIEWER_TWIN_SHARPE = {"BOX-WICK": (-0.817, -0.694), "BOX-DEVIATION": (-0.270, -0.460), "BOX-EDGE": (-0.749, -1.022)}


# ═════════════════════════════════════════════════════════ the copy, read as text
def copy_text(path=None) -> str:
    """The lines of this file between the two marker lines: the copy of the box program."""
    lines = Path(path or __file__).read_text(encoding="utf-8").split("\n")
    a = [i for i, x in enumerate(lines) if x.startswith(_BEGIN)]
    b = [i for i, x in enumerate(lines) if x.startswith(_END)]
    if len(a) != 1 or len(b) != 1 or b[0] <= a[0]:
        raise ValueError("the copy's two marker lines are not found once each, in order")
    return "\n".join(lines[a[0] + 1:b[0]]) + "\n"


def diff_lines(program: str, copy: str) -> tuple:
    """(lines only in the program, lines only in the copy), in file order, by difflib with no context."""
    minus, plus = [], []
    for x in difflib.unified_diff(program.split("\n"), copy.split("\n"), lineterm="", n=0):
        if x.startswith("---") or x.startswith("+++") or x.startswith("@@"):
            continue
        (minus if x[0] == "-" else plus).append(x[1:])
    return minus, plus


def only_the_change(program: str, copy: str) -> bool:
    minus, plus = diff_lines(program, copy)
    return minus == [a for a, _ in ONE_CHANGE if a] and plus == [b for _, b in ONE_CHANGE]


def undone_text(copy: str) -> str:
    """The copy with the lines of the change put back, as text: it must be the program byte for byte."""
    out = []
    for x in copy.split("\n"):
        hit = [a for a, b in ONE_CHANGE if b == x]
        if hit:
            if hit[0]:
                out.append(hit[0])
        else:
            out.append(x)
    return "\n".join(out)


# ═════════════════════════════════════════════════════════ the two programs on the 47 tapes
_SIG = {}


def sigs(symbol: str, d) -> dict:
    """{"original": {setup: sig}, "twin": {setup: sig}, "twin_est": established of the twin} — cached per symbol."""
    if symbol not in _SIG:
        tw = {k: run(d, k) for k in KINDS}                                   # the change on (the default)
        _SIG[symbol] = {"original": {s: L.BX.run(d, L.BOX_KIND[s])["sig"] for s in BOX_SETUPS},
                        "twin": {s: tw[L.BOX_KIND[s]]["sig"] for s in BOX_SETUPS},
                        "twin_est": tw["WICK"]["established"]}
    return _SIG[symbol]


def box_trades(symbol: str, d, sig, bxs: list) -> list:
    """B1's trades of one box wish on one tape, each with the box alive at its entry bar (bxs: the boxes kept the
    way the library keeps them) and whether it ended by the death of that box (B1's rule, word for word)."""
    out = []
    for t in L.trades(d, sig, L.WARM):
        bx = L.box_at(bxs, t["a"])
        if bx is None:
            raise SystemExit(f"HALT: {symbol}: a box trade at bar {t['a']} has no box alive")
        ended = None
        if not t["open"]:
            opposite = np.sign(sig[t["e"]]) == -t["side"]
            ended = bool((not opposite) and bx.death is not None and bx.death <= t["e"])
        out.append({"open": t["open"], "bars": t["bars"], "move": t["move"], "ended": ended,
                    "wide": bool(bx.top > 2 * bx.bottom), "age": t["a"] - bx.birth})
    return out


def pct(a, b):
    return 100.0 * a / b if b else None


def trade_figures(setup: str, tr: list) -> dict:
    closed = [t for t in tr if not t["open"]]
    mv = np.array([t["move"] for t in closed], float)
    o = {"trades": len(tr), "open": len(tr) - len(closed), "closed": len(closed),
         "winners": int((mv > 0).sum()), "winners_pct": pct(int((mv > 0).sum()), len(closed)),
         "mean_move_pct": float(100 * mv.mean()) if len(mv) else None,
         "ended_by_death": sum(1 for t in closed if t["ended"]),
         "ended_by_death_pct_of_closed": pct(sum(1 for t in closed if t["ended"]), len(closed)),
         "wide_box_trades": sum(1 for t in tr if t["wide"]),
         "wide_box_share_pct": pct(sum(1 for t in tr if t["wide"]), len(tr)),
         "wide_box_closed_trades": sum(1 for t in closed if t["wide"]),
         "wide_box_share_pct_of_closed": pct(sum(1 for t in closed if t["wide"]), len(closed)),
         "youngest_box_age_at_entry": min((t["age"] for t in tr), default=None)}
    if setup == "BOX-EDGE":
        o["longer_than_100_bars"] = sum(1 for t in tr if t["bars"] > 100)
        o["longer_than_100_bars_closed"] = sum(1 for t in closed if t["bars"] > 100)
        o["longest_bars"] = max((t["bars"] for t in tr), default=None)
    return o


def compute() -> dict:
    seals = L.check_seals()
    T = L.tapes("ALL47")
    ledger = L.read_ledger()
    checks = {"tapes": len(T), "twin_undone_equals_program": 0, "twin_established_equals_close_drawn_boxes": 0,
              "original_trades_equal_the_latched_ledger": 0}
    wick_box, close_box = {}, {}
    for s, d in T.items():
        sg = sigs(s, d)
        for k in KINDS:                                                       # the change undone = the program
            a, b = run(d, k, twin=False), L.BX.run(d, k)
            if not all(np.array_equal(a[x], b[x]) for x in ("sig", "birth", "established")):
                raise SystemExit(f"HALT: {s} {k}: the twin with its change undone is not the program")
            checks["twin_undone_equals_program"] += 1
        wick_box[s], close_box[s] = L.boxes(d), L.boxes(d, "closes")
        if not np.array_equal(sg["twin_est"], L.established(d, close_box[s])):
            raise SystemExit(f"HALT: {s}: the twin's established is not that of the boxes kept from closes")
        checks["twin_established_equals_close_drawn_boxes"] += 1

    setups = {}
    for setup in BOX_SETUPS:
        setups[setup] = {}
        for g, gname in GROUPS:
            tp = L.tapes(gname)
            P = R.Panel(tp)
            cell, dl = {}, {}
            for which, bxs in (("original", wick_box), ("twin", close_box)):
                sc = P.score(setup, warm=L.WARM, sig={s: sigs(s, d)[which][setup] for s, d in tp.items()})
                dl[which] = R.daily(P, sc["net"])
                tr = [t for s, d in tp.items() for t in box_trades(s, d, sigs(s, d)[which][setup], bxs[s])]
                cell[which] = {"sharpe": R.sharpe(dl[which]), "interval": R.sharpe_ci(dl[which]),
                               "days": int(len(dl[which]))}
                cell[which].update(trade_figures(setup, tr))
            if not dl["twin"].index.equals(dl["original"].index):
                raise SystemExit(f"HALT: {setup} {g}: the two daily series are not on the same days")
            lg = ledger[(ledger.setup == setup) & (ledger.group == g)]
            o = cell["original"]
            if (len(lg), int((lg.open == 0).sum()), int(lg.ended_by_death.fillna(0).sum())) != (
                    o["trades"], o["closed"], o["ended_by_death"]):
                raise SystemExit(f"HALT: {setup} {g}: the original's trades are not the latched ledger's")
            checks["original_trades_equal_the_latched_ledger"] += 1
            cell["twin_minus_original"] = cell["twin"]["sharpe"] - cell["original"]["sharpe"]
            cell["paired_interval"] = R.sharpe_diff_ci(dl["twin"].to_numpy(), dl["original"].to_numpy())
            cell["first_day"] = str(pd.Timestamp(int(dl["twin"].index[0]), unit="D").date())
            cell["last_day"] = str(pd.Timestamp(int(dl["twin"].index[-1]), unit="D").date())
            setups[setup][g] = cell

    # ── the cascade
    rows, n_bar, n_box, n_same, n_same_orig, n_orig_box, n_at_or_after_same = [], 0, 0, 0, 0, 0, 0
    for s, d in T.items():
        ot = d["open_time"].to_numpy(np.int64)
        hit = np.flatnonzero(ot == CASCADE_MS)
        r = {"coin": L.short_name(s), "symbol": s, "group": L.group2(s), "bar": None, "low": None, "close": None,
             "twin_box_birth": None, "twin_box_birth_open": None, "twin_box_bottom": None, "twin_box_top": None,
             "bottom_is_the_low": None, "bottom_over_low_pct": None,
             "program_box_birth": None, "program_box_bottom": None, "program_bottom_is_the_low": None}
        if len(hit):
            i = int(hit[0])
            n_bar += 1
            low = float(d["low"].iloc[i])
            r.update(bar=i, low=low, close=float(d["close"].iloc[i]))
            nxt = next((b for b in close_box[s] if b.birth > i), None)
            if nxt is not None:
                n_box += 1
                same = bool(nxt.bottom == low)
                n_same += same
                r.update(twin_box_birth=nxt.birth, twin_box_birth_open=L.iso(ot[nxt.birth]), twin_box_bottom=nxt.bottom,
                         twin_box_top=nxt.top, bottom_is_the_low=same, bottom_over_low_pct=100 * (nxt.bottom / low - 1))
            at = next((b for b in close_box[s] if b.birth >= i), None)       # the other reading: born at or after
            n_at_or_after_same += bool(at is not None and at.bottom == low)
            po = next((b for b in wick_box[s] if b.birth > i), None)
            if po is not None:
                n_orig_box += 1
                n_same_orig += bool(po.bottom == low)
                r.update(program_box_birth=po.birth, program_box_bottom=po.bottom,
                         program_bottom_is_the_low=bool(po.bottom == low))
        rows.append(r)
    cascade = {"bar_opening": CASCADE_OPEN + " UTC", "tapes": len(T), "tapes_with_the_bar": n_bar,
               "tapes_with_a_twin_box_born_after": n_box, "twin_bottom_is_the_bars_low": n_same,
               "twin_bottom_is_the_bars_low_born_at_or_after": n_at_or_after_same,
               "tapes_with_a_program_box_born_after": n_orig_box, "program_bottom_is_the_bars_low": n_same_orig,
               "rows": rows}

    # ── beside the reviewer's figures
    compare = {}
    for setup in BOX_SETUPS:
        for g, _ in GROUPS:
            c = setups[setup][g]
            compare[f"D2 {setup} {g}"] = L.row(
                f"{setup}, the {g}: twin minus original · paired interval low · high · trades original · twin",
                REVIEWER[(setup, g)], [0.005, 0.01, 0.01, "exact", 1],
                [c["twin_minus_original"], c["paired_interval"][0], c["paired_interval"][1],
                 c["original"]["trades"], c["twin"]["trades"]])
        compare[f"D2 {setup} twin Sharpe"] = L.row(
            f"{setup}: the twin's own Sharpe, the 17 · the 30", REVIEWER_TWIN_SHARPE[setup], [0.005, 0.005],
            [setups[setup]["17"]["twin"]["sharpe"], setups[setup]["30"]["twin"]["sharpe"]])
    compare["D2 cascade"] = L.row(
        "tapes (of 47) whose first twin box born after the cascade bar has that bar's low for its bottom",
        [0], ["exact"], [n_same])

    # ── the word, by the contract's rule
    both_up = [s for s in BOX_SETUPS if all(setups[s][g]["twin_minus_original"] > 0 for g, _ in GROUPS)]
    wholly_above = [f"{s} {g}" for s in both_up for g, _ in GROUPS
                    if setups[s][g]["paired_interval"][0] is not None and setups[s][g]["paired_interval"][0] > 0]
    word = "PROMISING" if len(both_up) >= 2 and len(wholly_above) >= 1 else "NO BETTER"

    readings = [
        "THE ONE CHANGE touches both places where the program draws a channel of 55 bars: the mechanical box (the "
        "only one run here) and the called box that names no bounds (arm=..., never run here). BOX-WICK's entry "
        "still tests the bar's LOW and HIGH against the box, as the contract says (not the three entries).",
        "Trades are B1's (tierc15_lib.trades, warm-up 600), open ones included; winners and mean move are over "
        "closed trades, before costs and funding. Ended by the death of its box: B1's rule on closed trades, the "
        "twin's boxes kept by tierc15_lib.boxes(d, 'closes') and shown equal to the twin's own `established`.",
        "The share of trades in a box whose top is more than twice its bottom is over all trades, open ones "
        "included (wide_box_share_pct); the other reading, over closed trades, is beside it "
        "(wide_box_share_pct_of_closed). BOX-EDGE's trades longer than 100 bars: bars > 100, open ones included "
        "(longer_than_100_bars); closed ones alone beside it.",
        "The cascade: 'born after the bar' is read as a birth bar later than that bar; the other reading (born at "
        "or after) is counted beside it. A tape without that bar, or without a twin box born after it, has nulls.",
        "Intervals: R.sharpe_ci on the stream's daily series; paired = R.sharpe_diff_ci(twin daily, original daily) "
        "(1,000 draws, seed 20261225, 90 %). Hindsight, a description; nothing is tuned.",
    ]
    return {"contract": "exchange/queue/2026-12-26_TC15_APOLLO.md · PART D · D2 box-twin",
            "the_change": "a box's bottom and top are the lowest and the highest CLOSE of the 55 bars before its "
                          "birth (the program: the lowest low and the highest high); nothing else",
            "program_sha256": L.BX_SHA, "twin_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "seals": seals, "checks": checks, "setups": setups, "cascade": cascade, "compare": compare,
            "rule": {"setups_with_twin_minus_original_above_zero_on_both_groups": both_up,
                     "of_those_paired_intervals_wholly_above_zero": wholly_above},
            "word": word, "readings": readings}


# ═════════════════════════════════════════════════════════ F-15-6 THE TWIN IS ONE CHANGE
def fixture_6(say) -> bool:
    """With its change undone the twin gives the program's sig bit for bit on all 47 tapes and three kinds; the
    copy differs from the program's source in the lines of the one change only.  Two red legs, shown failing:
    the twin with the change ON, and a doctored copy carrying a second change (DIE_AT 3 -> 4) with the first undone.
    Reads only; writes nothing."""
    try:
        L.check_seals()
        T = L.tapes("ALL47")
        program = L.BX_PATH.read_text(encoding="utf-8")
        copy = copy_text()
        prog = {(s, k): L.BX.run(d, k) for s, d in T.items() for k in KINDS}
        cells = len(prog)

        def differing(fn, **kw) -> int:
            return sum(1 for (s, k), b in prog.items() if not np.array_equal(fn(T[s], k, **kw)["sig"], b["sig"]))

        # red 1: the change left on — the bit-for-bit test must fail
        red1 = differing(run, twin=True)
        ok_red1 = red1 > 0
        say(f"F-15-6 red 1 (the twin with its change ON against the program): sig differs on {red1} of {cells} "
            f"tape-kinds -> the test {'FAILS as it should' if ok_red1 else 'DID NOT FAIL'}")
        # red 2: a second change smuggled into the copy — caught twice, by the sig and by the diff
        doctored = copy.replace("LOOK, EST_AGE, DIE_AT = 55, 55, 3", "LOOK, EST_AGE, DIE_AT = 55, 55, 4")
        ns = {}
        exec(compile(doctored, "<the copy, doctored: DIE_AT 4>", "exec"), ns)
        red2 = differing(ns["run"], twin=False)
        red2_diff = not only_the_change(program, doctored)
        ok_red2 = doctored != copy and red2 > 0 and red2_diff
        say(f"F-15-6 red 2 (a copy with a second change, DIE_AT 4, the first undone): sig differs on {red2} of "
            f"{cells} tape-kinds; the diff names a line outside the one change: {red2_diff} -> "
            f"{'FAILS as it should' if ok_red2 else 'DID NOT FAIL'}")
        # green 1: the change undone, bit for bit
        bad = [(s, k) for (s, k), b in prog.items()
               if not all(np.array_equal(run(T[s], k, twin=False)[x], b[x]) for x in ("sig", "birth", "established"))]
        ok_bits = cells == 141 and not bad
        say(f"F-15-6 the change undone: sig (and birth, established) bit for bit on {cells - len(bad)} of {cells} "
            f"tape-kinds (47 tapes x 3 kinds) -> {'PASS' if ok_bits else 'FAIL ' + str(bad[:5])}")
        # green 2: the diff of the copy against the program's source
        minus, plus = diff_lines(program, copy)
        for x in minus:
            say(f"F-15-6 diff  - {x}")
        for x in plus:
            say(f"F-15-6 diff  + {x}")
        ok_diff = only_the_change(program, copy)
        sha_undone = hashlib.sha256(undone_text(copy).encode("utf-8")).hexdigest()
        ok_sha = sha_undone == L.BX_SHA == hashlib.sha256(program.encode("utf-8")).hexdigest()
        say(f"F-15-6 the diff: {len(minus)} lines of the program replaced by {len(plus)} of the twin, all of them the "
            f"declared lines of the one change: {ok_diff}; the copy with those lines put back has the program's "
            f"sha256 ({sha_undone[:8]}…): {ok_sha} -> {'PASS' if ok_diff and ok_sha else 'FAIL'}")
        ok = ok_red1 and ok_red2 and ok_bits and ok_diff and ok_sha
        say(f"F-15-6 THE TWIN IS ONE CHANGE: {'PASS' if ok else 'FAIL'}")
        return bool(ok)
    except Exception as e:                                                   # a fixture that raises is a failing fixture
        say(f"F-15-6 THE TWIN IS ONE CHANGE: FAIL (raised {type(e).__name__}: {e})")
        return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=str(L.OUT))
    ap.add_argument("--fixture", action="store_true")
    a = ap.parse_args()
    if a.fixture:
        return 0 if fixture_6(print) else 1
    res = compute()
    sha = R.dump(res, Path(a.out_dir) / "BOX_TWIN.json")
    for setup in BOX_SETUPS:
        for g, _ in GROUPS:
            c = res["setups"][setup][g]
            print(f"{setup:14s} the {g}: original {c['original']['sharpe']:+.3f}  twin {c['twin']['sharpe']:+.3f}  "
                  f"twin-original {c['twin_minus_original']:+.3f} [{c['paired_interval'][0]:+.3f}, "
                  f"{c['paired_interval'][1]:+.3f}]  trades {c['original']['trades']} -> {c['twin']['trades']}  "
                  f"{res['compare'][f'D2 {setup} {g}']['verdict']}")
        print(f"{setup:14s} the twin's own Sharpes: {res['compare'][f'D2 {setup} twin Sharpe']['verdict']}")
    cs = res["cascade"]
    print(f"cascade: {cs['twin_bottom_is_the_bars_low']} of {cs['tapes']} tapes ({cs['tapes_with_the_bar']} have the "
          f"bar, {cs['tapes_with_a_twin_box_born_after']} a twin box born after) — {res['compare']['D2 cascade']['verdict']}")
    print(f"box-twin: {res['word']}")
    print(f"BOX_TWIN.json sha256 {sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
