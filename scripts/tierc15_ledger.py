#!/usr/bin/env python
"""TIER-C15 · B1 · the ledger, rebuilt blind.

Checks the seals, builds every trade of the seven setups on the 47 tapes with this tier's own bookkeeping
(scripts/tierc15_lib.py), writes research_outputs/tierc15/LEDGER_TC15.csv and parts/b1.json (rows LG1 … LG19).
Reads nothing of the reviewer's.  A rerun writes the same bytes (I6).

  ~/venvs/naiad/bin/python -B scripts/tierc15_ledger.py [--out-dir DIR]     (DIR: a rerun copy for F-15-9)
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import sys
from pathlib import Path

import numpy as np

import tierc15_lib as L

READINGS = [
    "LG rows are over CLOSED trades unless the row says 'open ones included' (the contract's own rule); the other "
    "reading (open trades included) is given per row under `other_readings` where it changes a figure.",
    "winners % = 100 × (trades with move > 0) / trades; a move of exactly zero is a loser.",
    "LG10 tolerance '±0.02; ±0.1' is read as ±0.02 for the two means and ±0.1 for best and worst.",
    "LG12: n = the closed BREAK trades; shares are of the sum of all closed BREAK moves; 'the best five' and "
    "'the best ⌊n/20⌋' are removed from the mean's numerator and denominator both.",
    "LG13.x: 'worst point x % or more under the entry' = worst point <= −x per cent (the edge included); "
    "'ended higher' = move > 0.  Other reading (strictly under, < −x) under `other_readings`.",
    "LG14/LG15: a TIDE spell is a TIDE trade; 'lasting 6 bars or fewer' = bars <= 6; 'longer than 180 bars' = bars > 180; "
    "'the longest spell' is the longest CLOSED spell (the open-included figure is beside it).",
    "LG17: share % = ended-by-death trades over that setup's closed trades.  Ended by the death of its box = closed, "
    "the wish at bar e not of the opposite sign, and the box alive at bar a has its death bar <= e.",
    "LG18: 'lost more than 50 %' = move < −50 per cent; 'lost more than 100 %' = move < −100 per cent; the four fades "
    "= SWEEP, BOX-WICK, BOX-DEVIATION, BOX-EDGE.",
    "LG19: 'longer than 100 bars' = bars > 100; 'longer than 500 bars' = bars > 500.",
    "events inside is recorded for BREAK and SWEEP only (the contract defines it for those two); empty elsewhere.",
    "exit_time is the close time of bar e (its open + 4 h), like the entry bell; for an open trade it is the close "
    "time of the tape's last bar.",
]


def pct_win(m) -> float:
    return float(100.0 * np.mean(np.asarray(m) > 0)) if len(m) else float("nan")


def mean(x) -> float:
    return float(np.mean(x)) if len(x) else float("nan")


def cwmm(t):
    """count · winners % · mean move % · median move %"""
    return [int(len(t)), pct_win(t.move_pct), mean(t.move_pct), float(np.median(t.move_pct)) if len(t) else float("nan")]


def b1_rows(LG) -> tuple:
    rows, other = {}, {}
    closed = LG[LG.open == 0]
    by = {k: closed[closed.setup == k] for k in L.SETUPS}
    allby = {k: LG[LG.setup == k] for k in L.SETUPS}
    order = ("TIDE", "BREAK", "SWEEP", "BOX-WICK", "BOX-DEVIATION", "BOX-EDGE", "SPRING-LONG-20")
    rows["LG1"] = L.row("trades in the ledger, open ones included: all · TIDE · BREAK · SWEEP · BOX-WICK · BOX-DEVIATION · BOX-EDGE · SPRING-LONG-20",
                        [42352, 9943, 3443, 19223, 1918, 847, 3295, 3683], ["exact"] * 8,
                        [len(LG)] + [len(allby[k]) for k in order])
    rows["LG2"] = L.row("of them still open at the tape's end: all · the seven",
                        [92, 44, 4, 34, 2, 0, 7, 1], ["exact"] * 8,
                        [int(LG.open.sum())] + [int(allby[k].open.sum()) for k in order])
    tg = {"LG3": ("TIDE", [9899, 19.8, 1.63, -1.75]), "LG4": ("BREAK", [3439, 48.4, 2.97, -0.32]),
          "LG5": ("SWEEP", [19189, 60.4, -0.29, 1.44]), "LG6": ("BOX-WICK", [1916, 37.6, -0.49, -1.92]),
          "LG7": ("BOX-DEVIATION", [847, 38.7, -0.17, -1.73]), "LG8": ("BOX-EDGE", [3288, 43.6, -1.04, -3.82]),
          "LG9": ("SPRING-LONG-20", [3682, 55.4, 1.78, 0.89])}
    for rid, (k, target) in tg.items():
        rows[rid] = L.row(f"{k}, closed trades: count · winners % · mean move % · median move %", target,
                          ["exact", 0.1, 0.02, 0.02], cwmm(by[k]))
        other[rid] = {"open ones included": cwmm(allby[k])}
    B = by["BREAK"]
    m = B.move_pct.to_numpy()
    rows["LG10"] = L.row("BREAK: mean winner % · mean loser % (move <= 0) · best % · worst %", [12.84, -6.26, 390.8, -70.0],
                         [0.02, 0.02, 0.1, 0.1], [mean(m[m > 0]), mean(m[m <= 0]), float(m.max()), float(m.min())])
    ev = B.events_inside.astype(int)
    for rid, what, sel, target in (("LG11a", "one event inside", ev == 1, [1776, 26.4, -3.73, 18.0]),
                                   ("LG11b", "two inside", ev == 2, [795, 53.1, 1.07, 23.7]),
                                   ("LG11c", "three or four inside", (ev >= 3) & (ev <= 4), [645, 86.2, 11.40, 30.5]),
                                   ("LG11d", "five or more inside", ev >= 5, [223, 97.3, 38.74, 43.0])):
        t = B[sel.to_numpy()]
        rows[rid] = L.row(f"BREAK trades with {what}: count · winners % · mean move % · mean bars", target,
                          ["exact", 0.1, 0.02, 0.1], [int(len(t)), pct_win(t.move_pct), mean(t.move_pct), mean(t.bars)])
    other["LG11a"] = {"closed BREAK trades with no event inside (none can exist: bar a is an event)": int((ev == 0).sum())}
    s = np.sort(m)[::-1]
    n = len(s)
    k100, k20 = n // 100, n // 20
    rows["LG12"] = L.row("BREAK, sorted best first: share of the sum of moves by the best ⌊n/100⌋ % · by the best ⌊n/20⌋ % · mean without the best five % · mean without the best ⌊n/20⌋ %",
                         [40.3, 97.1, 2.58, 0.09], [0.2, 0.2, 0.02, 0.02],
                         [float(100 * s[:k100].sum() / s.sum()), float(100 * s[:k20].sum() / s.sum()), mean(s[5:]), mean(s[k20:])],
                         notes=f"n = {n}, ⌊n/100⌋ = {k100}, ⌊n/20⌋ = {k20}")
    wp = B.worst_pct.to_numpy()
    for x, target in ((2, [2805, 37.7, 0.22]), (5, [1901, 22.6, -3.14]), (12, [588, 10.4, -9.25]), (20, [155, 9.0, -15.07])):
        sel = wp <= -x
        rows[f"LG13.{x}"] = L.row(f"BREAK trades whose worst point was {x} % or more under the entry: count · of them ended higher % · their mean move %",
                                  target, ["exact", 0.1, 0.02], [int(sel.sum()), pct_win(m[sel]), mean(m[sel])])
        s2 = wp < -x
        other[f"LG13.{x}"] = {"strictly under (< −x)": [int(s2.sum()), pct_win(m[s2]), mean(m[s2])]}
    T = by["TIDE"]
    w = T.weighted_pct.to_numpy()
    rows["LG14"] = L.row("TIDE spells: share ending with a positive weighted result % · mean weighted result % · median bars · share lasting 6 bars or fewer %",
                         [12.4, 0.70, 8, 47.2], [0.1, 0.02, "exact", 0.1],
                         [float(100 * np.mean(w > 0)), mean(w), float(np.median(T.bars)), float(100 * np.mean(T.bars <= 6))])
    long180 = (T.bars > 180).to_numpy()
    rows["LG15"] = L.row("TIDE spells longer than 180 bars: count · their share of the sum of all weighted results % // the share of that sum brought by spells on the long side, of any length % // the longest spell, bars",
                         [724, 262.9, 93.6, 925], ["exact", 0.5, 0.5, "exact"],
                         [int(long180.sum()), float(100 * w[long180].sum() / w.sum()),
                          float(100 * w[(T.side > 0).to_numpy()].sum() / w.sum()), int(T.bars.max())])
    TA = allby["TIDE"]
    other["LG15"] = {"open ones included: count >180 · longest": [int((TA.bars > 180).sum()), int(TA.bars.max())],
                     "at least 180 bars (>= 180), closed: count": int((T.bars >= 180).sum())}
    other["LG14"] = {"fewer than 6 bars (< 6), closed: share %": float(100 * np.mean(T.bars < 6)),
                     "share of TIDE spells with move > 0 (LG3's winners), %": pct_win(T.move_pct)}
    for rid, k, target in (("LG16a", "SWEEP", [9916, 58.0, 0.27, 9273, 63.0, -0.89]),
                           ("LG16b", "BOX-WICK", [1118, 40.2, 0.20, 798, 34.0, -1.46]),
                           ("LG16c", "BOX-DEVIATION", [455, 41.1, 0.69, 392, 36.0, -1.17]),
                           ("LG16d", "BOX-EDGE", [1912, 46.8, -0.19, 1376, 39.2, -2.23])):
        lo, sh = by[k][by[k].side > 0], by[k][by[k].side < 0]
        rows[rid] = L.row(f"{k}: long trades count · winners % · mean move % // short trades count · winners % · mean move %",
                          target, ["exact", 0.1, 0.02] * 2,
                          [int(len(lo)), pct_win(lo.move_pct), mean(lo.move_pct), int(len(sh)), pct_win(sh.move_pct), mean(sh.move_pct)])
    for rid, k, target in (("LG17a", "BOX-WICK", [1141, 59.6, -5.87]), ("LG17b", "BOX-DEVIATION", [487, 57.5, -5.19]),
                           ("LG17c", "BOX-EDGE", [1854, 56.4, -11.59])):
        t = by[k]
        dd = t[t.ended_by_death.astype(int) == 1]
        rows[rid] = L.row(f"{k} trades ended by the death of their box: count · share % · mean move %", target,
                          ["exact", 0.1, 0.02], [int(len(dd)), float(100 * len(dd) / len(t)), mean(dd.move_pct)])
        other[rid] = {"closed trades whose wish at bar e is zero and whose box's death bar is exactly e": int((dd.box_death.astype(int) == dd.bar_e).sum()),
                      "closed trades whose box was already dead before bar e": int((dd.box_death.astype(int) < dd.bar_e).sum())}
    F = closed[closed.setup.isin(L.FADES)]
    sh, lo = F[F.side < 0], F[F.side > 0]
    rows["LG18"] = L.row("the four fades together, short trades: count · lost more than 50 % · lost more than 100 % · worst move % // worst long move %",
                         [11839, 115, 27, -287.9, -57.7], ["exact", "exact", "exact", 0.1, 0.1],
                         [int(len(sh)), int((sh.move_pct < -50).sum()), int((sh.move_pct < -100).sum()), float(sh.move_pct.min()), float(lo.move_pct.min())])
    FA = LG[LG.setup.isin(L.FADES)]
    other["LG18"] = {"open ones included: short count · < −50 · < −100 · worst short · worst long":
                     [int((FA.side < 0).sum()), int(((FA.side < 0) & (FA.move_pct < -50)).sum()), int(((FA.side < 0) & (FA.move_pct < -100)).sum()),
                      float(FA[FA.side < 0].move_pct.min()), float(FA[FA.side > 0].move_pct.min())],
                     "closed, <= −50 · <= −100": [int((sh.move_pct <= -50).sum()), int((sh.move_pct <= -100).sum())]}
    E = by["BOX-EDGE"]
    e100, e500 = E[E.bars > 100], E[E.bars > 500]
    rows["LG19"] = L.row("BOX-EDGE trades longer than 100 bars: count · their share of the sum of all BOX-EDGE moves % // longer than 500 bars: count · mean move %",
                         [309, 32.7, 22, -31.95], ["exact", 0.3, "exact", 0.05],
                         [int(len(e100)), float(100 * e100.move_pct.sum() / E.move_pct.sum()), int(len(e500)), mean(e500.move_pct)])
    other["LG19"] = {">= 100 bars: count · >= 500 bars: count": [int((E.bars >= 100).sum()), int((E.bars >= 500).sum())]}
    return rows, other


def main(argv) -> int:
    out_dir = Path(argv[argv.index("--out-dir") + 1]) if "--out-dir" in argv else None
    for line in L.check_seals():
        print(line)
    LG = L.build_ledger()
    path = L.LEDGER if out_dir is None else out_dir / L.LEDGER.name
    digest = L.write_csv(LG, path)
    print(f"{path.name}: {len(LG)} trades, sha256 {digest}")
    back = L.read_ledger(path)                        # the rows are computed from the file as written
    rows, other = b1_rows(back)
    extra = {"ledger": {"rows": int(len(LG)), "sha256": digest, "columns": list(L.LEDGER_COLUMNS)},
             "other_readings": other,
             "by_group": {k: {g: int(((back.setup == k) & (back.group == g)).sum()) for g in ("17", "30")} for k in L.SETUPS}}
    if out_dir is None:
        psha = L.write_part("b1", rows, READINGS, **extra)
    else:
        psha = L.R.dump({"rows": rows, "readings": READINGS, **extra}, out_dir / "b1.json")
    print(f"b1.json: sha256 {psha}")
    same = sum(r["verdict"] == "SAME" for r in rows.values())
    for rid, r in rows.items():
        print(f"{rid:8s} {r['verdict']:8s} mine {r['mine']}" + ("" if r["verdict"] == "SAME" else f"   target {r['target']}"))
    print(f"B1: {same} of {len(rows)} SAME")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
