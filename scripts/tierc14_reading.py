#!/usr/bin/env python
"""TIER-C14 · PART E — THE FIRST READING: the frozen rules on Hyperliquid's stocks, indices and funds,
commodities, currencies and rates.  ONE LOOK: READING.json is written once, then READING.latch; with
the latch present this script refuses to recompute.

Two declared departures from the TC13 ruler, and no others:
  (i)  warm-up is bars 0-599 for every stream, TREND BASE included;
  (ii) the headline cost is 10 bps per change of position, with 5 and 15 bps beside every number.
A short record may refute; it may not support.  The word SUPPORTED does not appear in this part.
Usage: tierc14_reading.py            the one look
       tierc14_reading.py --rehearse --out=<path>   the same code on the crypto replay coins (not the look)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R                                  # noqa: E402
import tierc14_lib as L                                    # noqa: E402
import tierc14_tapes as T                                  # noqa: E402

WARM = 600
COSTS = {"5bps": 0.0005, "10bps": 0.0010, "15bps": 0.0015}
HEAD = "10bps"
STREAMS = ("ALWAYS LONG", "NULL", "TREND BASE", "BREAK", "BREAK-LATE")
PANELS = (("STOCKS", "stock"), ("INDICES-AND-FUNDS", "index-or-fund"), ("COMMODITIES", "commodity"),
          ("CURRENCIES", "currency"), ("RATES", "rates"))
CAVEATS = ["Under a year of bars, and one regime.",
           "The list is the fashion of 2026: these names were listed because they had already run.",
           "These contracts trade while their underlying is shut.",
           "Fees and depth are not yet measured."]
LATCH = L.OUT / "READING.latch"


def month_key(days: np.ndarray) -> np.ndarray:
    return pd.to_datetime(days * L.MS_DAY, unit="ms").strftime("%Y-%m").to_numpy()


def panel_reading(tapes: dict) -> dict:
    past_names = [m for m, d in tapes.items() if len(d) > WARM]
    out = {"markets": len(tapes), "markets_past_warmup": len(past_names), "members": sorted(tapes),
           "members_past_warmup": sorted(past_names)}
    if not past_names:
        out["note"] = "no market of this panel is past warm-up (600 bars): nothing to score"
        return out
    pn = R.Panel(tapes)
    sc = {st: L.score(pn, st, warm=WARM) for st in STREAMS}
    names = list(STREAMS)
    if len(past_names) >= 8:
        sc["CARRY-FULL"] = L.score(pn, "CARRY-FULL", warm=WARM)
        names.append("CARRY-FULL")
    else:
        out["carry_full"] = f"not computed: {len(past_names)} markets past warm-up, eight are needed"
    streams = {}
    for st in names:
        row = {}
        for k, c in COSTS.items():
            row[k] = L.sharpe_row(L.daily(pn, L.net(sc[st], c)))
        g = L.daily(pn, sc[st]["gross"])
        row["gross"] = {"sharpe": R.sharpe(g), "mean_daily_bps": float(g.mean() * 1e4)}
        row["funding_paid_bps_per_day"] = float(L.daily(pn, sc[st]["fund"]).mean() * 1e4)
        row["turnover_per_day"] = float(L.daily(pn, sc[st]["turn"]).mean())
        streams[st] = row
    out["streams"] = streams
    past = pn.idx >= WARM
    grid_days = pn.grid[past.any(axis=1)] // L.MS_DAY
    out["counts"] = {"markets_past_warmup": len(past_names), "days": int(grid_days.max() - grid_days.min() + 1),
                     "first_scored_day": L.iso(int(grid_days.min()) * L.MS_DAY)[:10],
                     "last_scored_day": L.iso(int(grid_days.max()) * L.MS_DAY)[:10],
                     "coin_bars_past_warmup": int(past.sum())}
    ev = new = 0
    for s, d in pn.coins.items():
        p = np.arange(len(d)) >= WARM
        b = pn.signal("BREAK")[s]
        ev += int(R.break_events(d)[p].sum())
        new += int(((b != 0) & (np.concatenate([[0.0], b[:-1]]) == 0))[p].sum())
    out["counts"].update({"break_events": ev, "break_new_holding_periods": new,
                          "held_break": int(sc["BREAK"]["held"].sum()), "held_null": int(sc["NULL"]["held"].sum())})
    ex = {}
    for st in ("BREAK", "BREAK-LATE"):
        ex[st] = {k: L.excess(pn, L.net(sc[st], c), sc[st]["held"], L.net(sc["NULL"], c), sc["NULL"]["held"], WARM)
                  for k, c in COSTS.items()}
    out["excess"] = ex
    # ── BREAK without its best calendar month
    c = COSTS[HEAD]
    x = L.daily(pn, L.net(sc["BREAK"], c))
    mk = month_key(x.index.to_numpy())
    by = pd.Series(x.to_numpy()).groupby(mk).sum()
    best = by.idxmax()
    drop = x.index.to_numpy()[mk == best]
    e2 = L.excess(pn, L.net(sc["BREAK"], c), sc["BREAK"]["held"], L.net(sc["NULL"], c), sc["NULL"]["held"], WARM,
                  drop_days=drop)
    out["break_without_best_month"] = {"month_removed": str(best), "its_share_of_total_pnl": float(by.max() / x.sum()) if x.sum() else None,
                                       "sharpe": R.sharpe(x[mk != best]), "sharpe_with_it": R.sharpe(x),
                                       "excess": e2["excess"], "excess_ci90": e2["ci90"]}
    # ── leave one market out
    nb, nn = L.net(sc["BREAK"], c), L.net(sc["NULL"], c)
    loo = {}
    for j, s in enumerate(pn.names):
        if s not in past_names:
            continue
        ha, hb = sc["BREAK"]["held"].copy(), sc["NULL"]["held"].copy()
        ha[:, j] = False
        hb[:, j] = False
        a, b = R.held_stats(pn, {"held": ha, "net": nb}), R.held_stats(pn, {"held": hb, "net": nn})
        loo[s] = R.ra(a) - R.ra(b)
    v = [x for x in loo.values() if x is not None and np.isfinite(x)]
    out["break_excess_leave_one_out"] = {"min": min(v) if v else None, "max": max(v) if v else None,
                                         "min_without": min(loo, key=lambda k: loo[k] if np.isfinite(loo[k]) else 9e9) if v else None,
                                         "max_without": max(loo, key=lambda k: loo[k] if np.isfinite(loo[k]) else -9e9) if v else None,
                                         "each": loo}
    u = sc["BREAK"]["unit"]
    out["unit_at_cap_4_share_of_coin_bars"] = float((u[past] >= 4.0 - 1e-12).mean())
    out["unit_at_floor_025_share_of_coin_bars"] = float((u[past] <= 0.25 + 1e-12).mean())
    # ── verdict words: a short record may refute, never support
    n = out["counts"]["days"]
    tail = f"SHORT RECORD: {n} days, one regime"
    if len(past_names) >= 10:
        e = ex["BREAK"][HEAD]["excess"]
        t = streams["TREND BASE"][HEAD]["sharpe"]
        out["verdict"] = {"BREAK": ("REFUTED" if e is None or not e > 0 else "NOT REFUTED") + " · " + tail,
                          "TREND BASE": ("REFUTED" if t is None or not t > 0 else "NOT REFUTED") + " · " + tail}
    else:
        out["verdict"] = {"none": f"no word: {len(past_names)} markets past warm-up, ten are needed · {tail}"}
    return out


def weekly(pn: R.Panel, M: np.ndarray, end_ms: int) -> pd.DataFrame:
    """Complete 7-day weeks from 2026-01-01: one column per market, NaN where a week is not fully scored."""
    rows = (pn.grid >= L.Y2026) & (pn.grid < end_ms)
    wk = (pn.grid[rows] - L.Y2026) // (7 * L.MS_DAY)
    df = pd.DataFrame(M[rows], columns=pn.names)
    s, n = df.groupby(wk).sum(min_count=1), df.notna().groupby(wk).sum()
    return s.where(n == 42)


def bets(W: pd.DataFrame, pairs=None) -> dict:
    keep = [c for c in W.columns if W[c].notna().sum() >= 26]
    W = W[keep]
    cs, skipped = [], 0
    for i, a in enumerate(keep):
        for b in keep[i + 1:]:
            if pairs is not None and (a, b) not in pairs and (b, a) not in pairs:
                continue
            j = W[[a, b]].dropna()
            if len(j) < 26 or j[a].std() == 0 or j[b].std() == 0:
                skipped += 1
                continue
            cs.append(float(j[a].corr(j[b])))
    n = len(keep)
    rho = float(np.mean(cs)) if cs else None
    return {"markets_with_26_weeks": n, "pairs": len(cs), "pairs_skipped_under_26_common_weeks": skipped,
            "mean_pairwise_correlation": rho,
            "separate_bets": float(n / (1 + (n - 1) * rho)) if rho is not None and n > 0 else (float(n) if n == 1 else None),
            "members": keep}


def whole_board(out_tapes: dict, crypto_tapes: dict, end_ms: int) -> dict:
    res = {}
    Ws = {}
    for key, tapes, cost in (("crypto", crypto_tapes, COSTS["5bps"]), ("outside", out_tapes, COSTS[HEAD])):
        if not tapes:
            Ws[key] = pd.DataFrame()
            continue
        pn = R.Panel(tapes)
        Ws[key] = weekly(pn, L.net(L.score(pn, "TREND BASE", warm=WARM), cost), end_ms)
    res["crypto"] = bets(Ws["crypto"]) if len(Ws["crypto"].columns) else None
    res["outside"] = bets(Ws["outside"]) if len(Ws["outside"].columns) else None
    both = pd.concat([Ws["crypto"], Ws["outside"]], axis=1)
    res["all_together"] = bets(both) if len(both.columns) else None
    cross = {(a, b) for a in Ws["crypto"].columns for b in Ws["outside"].columns}
    x = bets(both, cross) if cross else None
    res["crypto_against_outside_pairs_only"] = None if x is None else {
        "pairs": x["pairs"], "mean_pairwise_correlation": x["mean_pairwise_correlation"]}
    res["definition"] = ("weekly TREND BASE net P&L per market at its own headline cost (crypto on Hyperliquid tapes "
                         "5 bps; outside 10 bps), warm-up 600, complete 7-day weeks from 2026-01-01, markets with at "
                         "least 26 such weeks; a pair is correlated on its common weeks and needs 26 of them; "
                         "separate bets = N / (1 + (N - 1) x mean pairwise correlation)")
    return res


def compute(outside: list, replay: list, cls: dict, snap: Path, pin: int) -> dict:
    tapes, dropped = L.load_hl_panel(snap, outside, pin)
    crypto, dropped_c = L.load_hl_panel(snap, replay, pin)
    doc = {"dropped_for_missing_bars": dropped + dropped_c, "panels": {}}
    for name, c in PANELS:
        t = {m: d for m, d in tapes.items() if cls[m] == c}
        doc["panels"][name] = panel_reading(t) if t else {"markets": 0, "markets_past_warmup": 0,
                                                          "note": "no eligible market in this class at the census"}
    doc["panels"]["OUTSIDE"] = panel_reading(tapes) if tapes else {"markets": 0, "markets_past_warmup": 0}
    doc["whole_board"] = whole_board(tapes, crypto, pin)
    doc["tapes"] = {m: {"bars": int(len(d)), "filled_flat": int(d.attrs["missing"]), "first_bar": L.iso(d.open_time.iloc[0]),
                        "funding_from": L.iso(d.attrs["funding_from"]) if d.attrs["funding_from"] else None,
                        "prints": d.attrs["prints"]} for m, d in sorted({**tapes, **crypto}.items())}
    return doc


def main(argv):
    rehearse = "--rehearse" in argv
    out = Path(next((a.split("=", 1)[1] for a in argv if a.startswith("--out=")), L.OUT / "READING.json"))
    cen = L.census()
    if not rehearse and (LATCH.exists() or out.exists()):
        print("REFUSED: READING.latch exists — Part E is one look and is not recomputed")
        raise SystemExit(3)
    if rehearse and out.resolve() == (L.OUT / "READING.json").resolve():
        raise SystemExit("HALT: a rehearsal never writes READING.json")
    cls = {m["name"]: m["class"] for m in cen["markets"]}
    outside, replay = cen["eligible"]["OUTSIDE"], cen["replay_seventeen"]["listed"]
    pin = T.seal_doc()["pin_ms"]
    if rehearse:                    # the replay coins play the outside markets; classes dealt round-robin
        snap = T.require(replay)
        fake = sorted(replay)
        cls = {m: PANELS[i % 3][1] for i, m in enumerate(fake[5:])}
        doc = compute(fake[5:], fake[:5], cls, snap, pin)
        doc["rehearsal"] = "NOT the reading: crypto coins standing in, to exercise the code"
    else:
        snap = T.require(outside + replay)
        doc = compute(outside, replay, cls, snap, pin)
    doc.update({"contract": "exchange/queue/2026-12-25_TC14_APOLLO.md", "part": "E", "census_sha256": L.census_sha(),
                "pin": L.iso(pin), "caveats": CAVEATS,
                "departures_from_the_tc13_ruler": ["warm-up is bars 0-599 for every stream, TREND BASE included",
                                                   "the headline cost is 10 bps per change of position; 5 and 15 bps beside it"],
                "rules": {"warmup": WARM, "headline_cost": COSTS[HEAD], "bootstrap": R.READINGS["bootstrap"],
                          "verdict": "for OUTSIDE and each class with at least ten markets past warm-up: BREAK is "
                                     "REFUTED if its EXCESS at 10 bps is <= 0, else NOT REFUTED; TREND BASE is REFUTED "
                                     "if its Sharpe at 10 bps is <= 0, else NOT REFUTED",
                          "best_month": "the calendar month with the largest sum of BREAK's daily net P&L at 10 bps",
                          "leave_one_out": "BREAK's EXCESS at 10 bps with one market's held coin-bars removed from "
                                           "both BREAK and NULL"}})
    sha = L.dump(doc, out)
    if not rehearse:
        LATCH.write_text(json.dumps({"latched": "READING.json", "sha256": sha, "census_sha256": L.census_sha(),
                                     "rule": "one look; never recomputed"}, indent=1, sort_keys=True) + "\n")
    print(f"{'REHEARSAL' if rehearse else 'READING.json'} · sha256 {sha}")
    return doc


if __name__ == "__main__":
    main(sys.argv[1:])
