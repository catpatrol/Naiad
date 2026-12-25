#!/usr/bin/env python
"""TIER-C13 · PART B — new evidence under frozen rules.  ONE LOOK each, behind a latch file.

  --b2   the unseen OTHER12 bars (open >= 2026-10-08T20:00Z)   -> UNSEEN.json, UNSEEN.latch
  --b3   thirty new coins                                      -> NEWCOINS.json, NEWCOINS.latch
  --b4   the HOME5 trades for the operator's eye               -> TRADES_*.csv, TRADES_SUMMARY.json
Nothing is adjusted after a number is seen: every rule is tierc13_ruler's, the verdict rules are the
contract's, typed below before any of these numbers existed.  With a latch present, B2 and B3 refuse.
--out=<dir> and --rehearse are for the fixtures: a rehearsal reads SEALED data only, never the new bars.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc13_ruler as R                                  # noqa: E402
import tierc13_seals as SEALS                              # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research_outputs" / "tierc13"
UNSEEN_FROM_MS = 1_791_489_600_000                 # 2026-10-08T20:00:00Z — the first bar no analysis saw
Y2025 = R.STACK_CUT_MS
STREAMS = ("ALWAYS LONG", "NULL", "TREND BASE", "BREAK", "BREAK-LATE", "SPRING", "CARRY-FULL", "CARRY-TAILS",
           "CARRY-FULL stale", "CARRY-TAILS stale")
TOO_SHORT = "About eleven weeks: too short to prove anything, long enough to embarrass."
CAVEATS = [
    "The thirty are survivors still trading today, which flatters anything long — NULL shares that flattery, "
    "which is why EXCESS is the statistic.",
    "They were chosen by 2024 volume, which flatters breakouts before 2025 and nothing after — which is why "
    "BREAK's verdict rests on 2025 onward.",
    "Carry is long one coin against another, so the choice of coins does not lean on it the same way.",
]


def pin() -> dict:
    return json.loads((OUT / "data" / "AS_OF_PIN.json").read_text())


def verify_seal() -> Path:
    seal = json.loads((OUT / "data" / "SEAL.json").read_text())
    snap = R.SNAPS / seal["snapshot"]
    bad = SEALS.mismatches(snap.name, list(seal["files"]))
    if bad:
        raise SystemExit(f"HALT: {snap.name} fails its seal: {bad}")
    return snap


def latch_guard(name: str, out: Path):
    if (out / f"{name}.latch").exists():
        raise SystemExit(f"REFUSED: {name}.latch exists — {name}.json was written once and is not recomputed (I6)")


def write_latched(doc: dict, name: str, out: Path):
    h = R.dump(doc, out / f"{name}.json")
    (out / f"{name}.latch").write_text(f"{name}.json sha256 {h}\nwritten once; a second look is refused\n")
    print(f"{name}.json · sha256 {h} · latched")


# ═════════════════════════════════════════════════════════ B2
def b2(out: Path, rehearse: bool):
    latch_guard("UNSEEN", out)
    SEALS.require("tc12_20261008", R.OTHER12)
    sealed = R.Panel(R.load_panel(R.OTHER12, lambda s: "tc12_20261008"))
    if rehearse:                                   # sealed data only: the last 77 sealed days play the slice
        fresh, lo = sealed, int(sealed.grid[-1]) - 77 * R.MS_DAY
        names, snap_name = list(R.OTHER12), "tc12_20261008 (REHEARSAL — sealed bars, not the unseen ones)"
    else:
        snap = verify_seal()
        seal = json.loads((OUT / "data" / "SEAL.json").read_text())
        failed = {s for s, _ in seal["other12_failed"]}
        names = [s for s in R.OTHER12 if s not in failed]
        fresh, lo, snap_name = R.Panel(R.load_panel(names, lambda s: snap.name)), UNSEEN_FROM_MS, snap.name
        if failed:
            sealed = R.Panel(R.load_panel(names, lambda s: "tc12_20261008"))
    rows, dl, sd_sealed = {}, {}, {}
    for s in STREAMS:
        sc = fresh.score(s)
        x = R.daily(fresh, sc["net"], lo_ms=lo)
        g = R.daily(fresh, sc["gross"], lo_ms=lo)
        hist = R.daily(sealed, sealed.score(s)["net"], hi_ms=None if not rehearse else lo)
        sd = float(hist.std(ddof=0))
        dl[s], sd_sealed[s] = x, sd
        rows[s] = {"days": int(len(x)), "sum_daily_pnl": float(x.sum()), "sealed_daily_sd": sd,
                   "z": float(x.sum() / (sd * np.sqrt(len(x)))), "sharpe_of_slice": R.sharpe(x),
                   "gross_sum_daily_pnl": float(g.sum()), "gross_sharpe_of_slice": R.sharpe(g)}
    # the stack on the slice: each stream in units of its sealed pre-2025 daily sd, as in Part A
    hist = {s: R.daily(sealed, sealed.score(s)["net"]) for s in R.STACK_PARTS}
    common = pd.concat(hist, axis=1, join="inner")
    pre_sd = common[common.index < Y2025 // R.MS_DAY].std(ddof=0)
    st_hist = (common / pre_sd).sum(axis=1)
    st = (pd.concat({s: dl[s] for s in R.STACK_PARTS}, axis=1, join="inner") / pre_sd).sum(axis=1)
    rows["STACK"] = {"days": int(len(st)), "sum_daily_pnl": float(st.sum()), "sealed_daily_sd": float(st_hist.std(ddof=0)),
                     "z": float(st.sum() / (st_hist.std(ddof=0) * np.sqrt(len(st)))), "sharpe_of_slice": R.sharpe(st),
                     "unit": "sums of streams each divided by its sealed pre-2025 daily sd"}
    eb = R.excess(fresh, "BREAK", lo_ms=lo)
    b = fresh.signal("BREAK")
    new = 0
    for j, s in enumerate(fresh.names):
        v = b[s]
        t0 = fresh.coins[s].open_time.to_numpy()
        starts = (v != 0) & (np.concatenate([[0.0], v[:-1]]) == 0) & (np.arange(len(v)) >= R.WARM) & (t0 >= lo)
        new += int(starts.sum())
    doc = {"contract": "exchange/queue/2026-12-25_TC13_APOLLO.md", "part": "B2 — the unseen bars, ONE LOOK",
           "snapshot": snap_name, "coins": names, "scored_from": lo, "sentence": TOO_SHORT,
           "verdict": "none — by contract no verdict word attaches to this slice",
           "streams": rows,
           "break": {"new_holding_periods": new, "held_coin_bars": eb["held"],
                     "mean_net_pnl_per_held_coin_bar": eb["mean_held"],
                     "null_held_coin_bars": eb["held_null"], "null_mean_net_pnl_per_held_coin_bar": eb["mean_held_null"]}}
    write_latched(doc, "UNSEEN", out)


# ═════════════════════════════════════════════════════════ B3
def b3(out: Path, rehearse: bool):
    latch_guard("NEWCOINS", out)
    if rehearse:                                   # sealed data only: OTHER12 plays the thirty
        SEALS.require("tc12_20261008", R.OTHER12)
        names, snap_name = list(R.OTHER12), "tc12_20261008"
    else:
        snap = verify_seal()
        names, snap_name = json.loads((OUT / "UNIVERSE_NEWCOINS.json").read_text())["universe"], snap.name
    pn = R.Panel(R.load_panel(names, lambda s: snap_name))
    streams, dl = {}, {}
    for s in STREAMS:
        sc = pn.score(s)
        x, g = R.daily(pn, sc["net"]), R.daily(pn, sc["gross"])
        dl[s] = x
        streams[s] = {"sharpe": R.sharpe(x), "ci90": R.sharpe_ci(x), "gross_sharpe": R.sharpe(g), "days": int(len(x)),
                      "sharpe_to_2024": R.sharpe(x[x.index < Y2025 // R.MS_DAY]),
                      "sharpe_2025_on": R.sharpe(x[x.index >= Y2025 // R.MS_DAY])}
    ex = {}
    for s in ("BREAK", "BREAK-LATE"):
        ex[s] = {"whole_record": R.excess(pn, s), "to_2024": R.excess(pn, s, hi_ms=Y2025),
                 "from_2025": R.excess(pn, s, lo_ms=Y2025)}
    ex["SPRING-LONG-20"] = {"whole_record": R.excess(pn, "SPRING-LONG-20")}
    st = R.stack(dl)
    # the verdicts — rules declared in the contract before these numbers existed
    e25 = ex["BREAK"]["from_2025"]
    v_break = "SUPPORTED" if e25["ci90"][0] is not None and e25["ci90"][0] > 0 else \
        "REFUTED" if e25["excess"] <= 0 else "NOT SUPPORTED"
    cf, cs = streams["CARRY-FULL"], streams["CARRY-FULL stale"]
    v_carry = "SUPPORTED" if cf["ci90"][0] is not None and cf["ci90"][0] > 0 else \
        "REFUTED" if cf["sharpe"] <= 0 else "NOT SUPPORTED"
    if cf["sharpe"] > 0 and cs["sharpe"] <= 0:
        v_carry += " — ONLY IF ACTED ON WITHIN THE MINUTE"
    es = ex["SPRING-LONG-20"]["whole_record"]
    held = streams["SPRING"]["sharpe"] > 0 and es["ci90"][0] <= 0 <= es["ci90"][1]
    doc = {"contract": "exchange/queue/2026-12-25_TC13_APOLLO.md", "part": "B3 — thirty new coins, ONE LOOK",
           "snapshot": snap_name, "coins": names, "funding_rule": "canonical", "ranks": "within these coins only",
           "streams": streams, "excess": ex, "stack": st, "counts": R.counts(pn),
           "verdicts": {
               "BREAK": {"word": v_break, "rests_on": "EXCESS from 2025-01-01 onward",
                         "flattered_by_the_choice_of_coins": {"whole_record": ex["BREAK"]["whole_record"]["excess"],
                                                              "to_2024": ex["BREAK"]["to_2024"]["excess"]}},
               "CARRY-FULL": {"word": v_carry, "rests_on": "Sharpe on the whole record"},
               "SPRING": {"prediction_held": bool(held),
                          "prediction": "a positive stream whose entries are no better than the null"}},
           "caveats": CAVEATS}
    write_latched(doc, "NEWCOINS", out)


# ═════════════════════════════════════════════════════════ B4
def trades(d: pd.DataFrame, s: np.ndarray) -> list:
    """One row per holding period past warm-up: entry at the close of the event bar that opens it, exit
    at the close of its last HELD bar.  A bar is held when the signal was on at the bar before (the
    ruler's own rule), so a lone event is held for 18 bars after its own.  A period whose last held
    bar is not on the tape yet is not listed."""
    c = d.close.to_numpy()
    r = pd.Series(c).pct_change()
    vol = r.ewm(span=180, min_periods=30).std().to_numpy()
    on = s != 0
    start = np.flatnonzero(on & ~np.concatenate([[False], on[:-1]]))
    end = np.flatnonzero(on & ~np.concatenate([on[1:], [False]]))
    rows = []
    for a, b in zip(start, end):
        if a < R.WARM or b + 1 > len(c) - 1:
            continue
        b = b + 1                                   # the position decided at the last signal bar earns over this one
        mv = c[b] / c[a] - 1
        rows.append({"coin": d.attrs["sym"], "entry_time": R_iso(d.open_time.iloc[a] + R.MS_4H), "entry_px": c[a],
                     "exit_time": R_iso(d.open_time.iloc[b] + R.MS_4H), "exit_px": c[b], "bars": int(b - a),
                     "move_pct": 100 * mv, "move_over_vol_sqrt18": mv / (vol[a] * np.sqrt(18))})
    return rows


def R_iso(ms) -> str:
    return pd.Timestamp(int(ms), unit="ms", tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ")


def b4(out: Path):
    SEALS.require("fwd_20261225", R.HOME5)
    coins = R.load_panel(R.HOME5, R.sealed_snap)
    summary = {}
    for name, key in (("TRADES_BREAK_HOME5", "BREAK"), ("TRADES_SPRING_LONG20_HOME5", "SPRING-LONG-20")):
        rows = []
        for s, d in coins.items():
            rows += trades(d, R.coin_signals(d)[key])
        rows.sort(key=lambda r: (r["entry_time"], r["coin"]))
        with open(out / f"{name}.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        mv = np.sort(np.array([r["move_pct"] for r in rows]))[::-1]
        summary[key] = {"count": len(rows), "win_rate_pct": float(100 * (mv > 0).mean()), "mean_move_pct": float(mv.mean()),
                        "median_move_pct": float(np.median(mv)), "sum_move_pct": float(mv.sum()),
                        "sum_without_best": float(mv[1:].sum()), "sum_without_best_five": float(mv[5:].sum()),
                        "best_move_pct": float(mv[0]), "worst_move_pct": float(mv[-1]),
                        "mean_move_over_vol_sqrt18": float(np.mean([r["move_over_vol_sqrt18"] for r in rows])),
                        "csv_sha256": R.file_sha(out / f"{name}.csv"),
                        "note": "price moves of one unit, before costs and funding; a period restarted by a new "
                                "event is one trade; sealed HOME5 data"}
    R.dump(summary, out / "TRADES_SUMMARY.json")
    print(json.dumps(summary, indent=1))


def main(argv):
    out = Path(next((a.split("=", 1)[1] for a in argv if a.startswith("--out=")), OUT))
    out.mkdir(parents=True, exist_ok=True)
    reh = "--rehearse" in argv
    if "--b2" in argv:
        b2(out, reh)
    if "--b3" in argv:
        b3(out, reh)
    if "--b4" in argv:
        b4(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
