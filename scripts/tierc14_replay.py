#!/usr/bin/env python
"""TIER-C14 · PART C — THE VENUE REPLAY: do Hyperliquid's crypto tapes tell Binance's story?

Panel: the coins of the seventeen the first board lists, on both venues.  Frozen TC13 rules on both
(warm-ups 600 and 1,300; 5 bps); each venue's signals come from that venue's own tape.
Window: bars opening from 2026-01-01T00:00Z to the earlier of the two pins.

Readings where the contract leaves a choice (all declared in the result file):
  · a coin-bar counts on BOTH venues or on neither: it must be past warm-up on each venue's own tape,
    so the two daily series average the same coins on the same bars;
  · Hyperliquid keeps only its most recent 5,000 bars, so a coin's bar number there starts later than
    its history; warm-up is counted on the tape as it is;
  · the Bybit tape stands in for Binance on MNT, as it did in TC13.
Usage: tierc14_replay.py [--out=<path>]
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
import tierc13_seals as SEALS13                            # noqa: E402
import tierc14_lib as L                                    # noqa: E402
import tierc14_tapes as T                                  # noqa: E402

STREAMS = ("ALWAYS LONG", "NULL", "TREND BASE", "BREAK", "CARRY-FULL")
COST = 0.0005
MAP_MIN = 0.9


def binance_snap(sym: str) -> str:
    return "fwd_20261225" if sym in R.HOME5 else "tc13_20261225"


def frame(pn: R.Panel, M: np.ndarray, names: dict) -> pd.DataFrame:
    return pd.DataFrame(M, index=pn.grid, columns=[names[s] for s in pn.names])


def daily_of(F: pd.DataFrame) -> pd.Series:
    live = F.notna()
    rows = live.any(axis=1)
    bar = (F.sum(axis=1) / live.sum(axis=1).clip(lower=1))[rows]
    s = bar.groupby(bar.index // L.MS_DAY).sum()
    return s.reindex(np.arange(s.index.min(), s.index.max() + 1), fill_value=0.0)


def map_check(b: pd.DataFrame, h: pd.DataFrame) -> dict:
    rb = pd.Series(b.close.to_numpy(), index=b.open_time).pct_change()
    rh = pd.Series(h.close.to_numpy(), index=h.open_time).pct_change()
    j = pd.concat([rb, rh], axis=1, join="inner").dropna()
    return {"common_bars": int(len(j)), "corr": float(j.iloc[:, 0].corr(j.iloc[:, 1])) if len(j) > 2 else None}


def run(pairs: dict, hl: dict, bn: dict, end_ms: int, lo_ms: int = L.Y2026) -> dict:
    """pairs: {hyperliquid name: binance symbol}; hl / bn: tapes keyed by their own names."""
    checks = {h: map_check(bn[b], hl[h]) for h, b in pairs.items()}
    wrong = sorted(h for h, c in checks.items() if c["corr"] is None or c["corr"] < MAP_MIN)
    keep = {h: b for h, b in pairs.items() if h not in wrong}
    pn_b = R.Panel({b: bn[b] for b in keep.values()})
    pn_h = R.Panel({h: hl[h] for h in keep})
    nb, nh = {b: h for h, b in keep.items()}, {h: h for h in keep}
    window = lambda F: F[(F.index >= lo_ms) & (F.index < end_ms)]
    # ── per coin
    coins = {}
    tb = {v: frame(pn, pn.place(pn.signal("TREND BASE")), n) for v, pn, n in (("b", pn_b, nb), ("h", pn_h, nh))}
    ix = {v: frame(pn, pn.idx.astype(float), n) for v, pn, n in (("b", pn_b, nb), ("h", pn_h, nh))}
    ev = {v: frame(pn, pn.place({s: R.break_events(d) for s, d in pn.coins.items()}), n)
          for v, pn, n in (("b", pn_b, nb), ("h", pn_h, nh))}
    fu = {v: frame(pn, pn.place({s: d["f"].to_numpy() for s, d in pn.coins.items()}), n)
          for v, pn, n in (("b", pn_b, nb), ("h", pn_h, nh))}
    for h, b in keep.items():
        j = pd.concat({k: window(x[h]) for k, x in (("tb_b", tb["b"]), ("tb_h", tb["h"]), ("i_b", ix["b"]),
                                                    ("i_h", ix["h"]), ("e_b", ev["b"]), ("e_h", ev["h"]),
                                                    ("f_b", fu["b"]), ("f_h", fu["h"]))}, axis=1, join="inner")
        t = j[(j.i_b >= R.WARM_TREND) & (j.i_h >= R.WARM_TREND)]
        e = j[(j.i_b >= R.WARM) & (j.i_h >= R.WARM)]
        rb = pd.Series(bn[b].close.to_numpy(), index=bn[b].open_time).pct_change()
        rh = pd.Series(hl[h].close.to_numpy(), index=hl[h].open_time).pct_change()
        rr = window(pd.concat([rb, rh], axis=1, join="inner").dropna())
        f = j[(j.i_b >= 0) & (j.i_h >= 0)]
        coins[h] = {
            "binance_symbol": b, "corr_4h_returns_all_common_bars": checks[h]["corr"],
            "common_bars": checks[h]["common_bars"],
            "corr_4h_returns_window": float(rr.iloc[:, 0].corr(rr.iloc[:, 1])) if len(rr) > 2 else None,
            "trend_bars_compared": int(len(t)),
            "trend_sign_agreement": float((np.sign(t.tb_b) == np.sign(t.tb_h)).mean()) if len(t) else None,
            "break_bars_compared": int(len(e)),
            "break_events_same_bar": int(((e.e_b > 0) & (e.e_h > 0)).sum()),
            "break_events_only_binance": int(((e.e_b > 0) & ~(e.e_h > 0)).sum()),
            "break_events_only_hyperliquid": int((~(e.e_b > 0) & (e.e_h > 0)).sum()),
            "funding_bps_per_day_binance": float(f.f_b.mean() * 6 * 1e4) if len(f) else None,
            "funding_bps_per_day_hyperliquid": float(f.f_h.mean() * 6 * 1e4) if len(f) else None,
            "funding_bps_per_day_difference_hl_minus_binance": float((f.f_h.mean() - f.f_b.mean()) * 6 * 1e4) if len(f) else None,
            "hyperliquid_bars": int(len(hl[h])), "hyperliquid_bars_filled_flat": int(hl[h].attrs.get("missing", 0)),
            "hyperliquid_bars_served_before_first_trade": int(hl[h].attrs.get("bars_before_first_trade", 0)),
            "hyperliquid_first_bar": L.iso(hl[h].open_time.iloc[0]), "binance_first_bar": L.iso(bn[b].open_time.iloc[0]),
        }
    # ── per stream
    streams = {}
    for st in STREAMS:
        sb, sh = L.score(pn_b, st), L.score(pn_h, st)
        parts = {}
        for key in ("net", "gross", "fund", "turn"):
            Fb = frame(pn_b, L.net(sb, COST) if key == "net" else sb[key], nb)
            Fh = frame(pn_h, L.net(sh, COST) if key == "net" else sh[key], nh)
            Fb, Fh = window(Fb).align(window(Fh), join="inner")
            both = Fb.notna() & Fh.notna()
            parts[key] = (daily_of(Fb.where(both)), daily_of(Fh.where(both)), int(both.to_numpy().sum()))
        Fb = window(frame(pn_b, sb["gross"] - COST * sb["turn"], nb))
        Fh = window(frame(pn_h, sh["gross"] - COST * sh["turn"], nh))
        Fb, Fh = Fb.align(Fh, join="inner")
        both = Fb.notna() & Fh.notna()
        xa, xb = daily_of(Fb.where(both)).align(daily_of(Fh.where(both)), join="inner")
        a, b_, n = parts["net"]
        a, b_ = a.align(b_, join="inner")
        ga, gb, _ = parts["gross"]
        streams[st] = {
            "binance": L.sharpe_row(a), "hyperliquid": L.sharpe_row(b_),
            "corr_daily": float(np.corrcoef(a, b_)[0, 1]) if len(a) > 2 and a.std() > 0 and b_.std() > 0 else None,
            "sharpe_difference_hl_minus_binance": R.sharpe(b_) - R.sharpe(a),
            "sharpe_difference_ci90": R.sharpe_diff_ci(b_.to_numpy(), a.to_numpy()) if len(a) > 2 else [None, None],
            "coin_bars_compared": n, "days": int(len(a)),
            "before_funding": {"sharpe_binance": R.sharpe(xa), "sharpe_hyperliquid": R.sharpe(xb),
                               "sharpe_difference_hl_minus_binance": R.sharpe(xb) - R.sharpe(xa),
                               "sharpe_difference_ci90": R.sharpe_diff_ci(xb.to_numpy(), xa.to_numpy()) if len(xa) > 2 else [None, None],
                               "meaning": "the same streams after cost but before funding"},
            "gross_sharpe_binance": R.sharpe(ga), "gross_sharpe_hyperliquid": R.sharpe(gb),
            "corr_daily_gross": float(np.corrcoef(*ga.align(gb, join="inner"))[0, 1]) if len(ga) > 2 and ga.std() > 0 and gb.std() > 0 else None,
            "funding_paid_bps_per_day_binance": float(parts["fund"][0].mean() * 1e4),
            "funding_paid_bps_per_day_hyperliquid": float(parts["fund"][1].mean() * 1e4),
            "turnover_per_day_binance": float(parts["turn"][0].mean()),
            "turnover_per_day_hyperliquid": float(parts["turn"][1].mean()),
        }
    def clean(st):
        s = streams[st]
        ci = s["sharpe_difference_ci90"]
        return {"corr_at_least_0.95": s["corr_daily"] is not None and s["corr_daily"] >= 0.95,
                "paired_interval_includes_zero": ci[0] is not None and ci[0] <= 0 <= ci[1]}
    tests = {st: clean(st) for st in ("TREND BASE", "BREAK")}
    same = all(all(v.values()) for v in tests.values())
    cause = []
    if not same:
        for st in ("TREND BASE", "BREAK"):
            s = streams[st]
            if not tests[st]["corr_at_least_0.95"]:
                cause.append(f"{st}: the daily series correlate {s['corr_daily']:.3f} (gross {s['corr_daily_gross']:.3f})")
            if not tests[st]["paired_interval_includes_zero"]:
                bf = s["before_funding"]
                gap, rest = s["sharpe_difference_hl_minus_binance"], bf["sharpe_difference_hl_minus_binance"]
                cause.append(
                    f"{st}: Hyperliquid's Sharpe is {gap:+.3f} against Binance's and the interval excludes zero. "
                    f"Of that gap {rest:+.3f} is there before funding (90 % {bf['sharpe_difference_ci90'][0]:+.3f} to "
                    f"{bf['sharpe_difference_ci90'][1]:+.3f}) — prices and events — and {gap - rest:+.3f} is funding: "
                    f"the stream paid {s['funding_paid_bps_per_day_hyperliquid']:+.2f} bps a day on Hyperliquid "
                    f"against {s['funding_paid_bps_per_day_binance']:+.2f} on Binance")
    return {"verdict": "SAME STORY" if same else "DIFFERENT STORY", "tests": tests, "cause": cause,
            "wrong_maps_dropped": [{"hyperliquid": h, "binance": pairs[h], **checks[h]} for h in wrong],
            "panel": sorted(keep), "coins": coins, "streams": streams,
            "window": {"from": L.iso(lo_ms), "to_pin": L.iso(end_ms)}}


def main(argv):
    out = Path(next((a.split("=", 1)[1] for a in argv if a.startswith("--out=")), L.OUT / "REPLAY.json"))
    cen = L.census()
    pairs = {h: b for h, b in cen["replay_seventeen"]["map"].items() if h in cen["replay_seventeen"]["listed"]}
    snap = T.require(list(pairs))
    for name in ("fwd_20261225", "tc13_20261225"):
        SEALS13.require(name, [b for b in pairs.values() if binance_snap(b) == name])
    pin_h = T.seal_doc()["pin_ms"]
    bn = {b: R.load_coin(R.SNAPS / binance_snap(b), b) for b in pairs.values()}
    pin_b = min(int(d.open_time.iloc[-1]) + L.MS_4H for d in bn.values())
    end = min(pin_h, pin_b)
    bn = {b: d[d.open_time < end].reset_index(drop=True) for b, d in bn.items()}
    hl = {h: L.load_hl(snap, h, end) for h in pairs}
    hl_all, dropped = L.load_hl_panel(snap, list(pairs), end)
    pairs = {h: b for h, b in pairs.items() if h in hl_all}                 # above 1 % missing: out of the panel
    doc = run(pairs, hl, bn, end)
    doc["dropped_for_missing_bars"] = dropped
    late = sorted(h for h in pairs if hl[h].attrs.get("bars_before_first_trade", 0) > 0)
    if late:                        # how much the two words lean on the coins Hyperliquid listed late
        alt = run({h: b for h, b in pairs.items() if h not in late}, hl, bn, end)
        doc["without_the_coins_listed_late_on_hyperliquid"] = {
            "coins_left_out": late, "verdict": alt["verdict"], "tests": alt["tests"],
            "streams": {st: {k: alt["streams"][st][k] for k in ("corr_daily", "sharpe_difference_hl_minus_binance",
                                                               "sharpe_difference_ci90")} for st in ("TREND BASE", "BREAK")},
            "why": "the venue served candles for these coins from before their first trade there; their tapes "
                   "begin at the first traded bar, so they pass warm-up late and weigh on the comparison unevenly"}
    doc.update({"contract": "exchange/queue/2026-12-25_TC14_APOLLO.md", "part": "C", "census_sha256": L.census_sha(),
                "pins": {"hyperliquid": L.iso(pin_h), "binance": L.iso(pin_b), "used": L.iso(end)},
                "not_listed_on_the_first_board": cen["replay_seventeen"]["not_listed"],
                "rules": {"cost": COST, "warmup": R.WARM, "warmup_trend": R.WARM_TREND,
                          "bootstrap": R.READINGS["bootstrap"]},
                "readings": {
                    "common_coin_bars": "a coin-bar is scored on both venues or on neither: past warm-up on each "
                                        "venue's own tape, inside the window",
                    "hyperliquid_history": "the venue serves only its most recent 5,000 4h bars; a coin's bar count "
                                           "there starts at the first bar served",
                    "mnt": "the Bybit tape stands in for Binance on MNT, as in TC13",
                    "funding_before_2025_12": "Hyperliquid funding was fetched from 2025-12-01 (or the 500th bar, or "
                                              "the market's first print); a tape begins at its first traded bar, so "
                                              "no scored bar lies before its funding",
                    "no_trade_bars": "a bar the venue serves with zero trades is a missing bar; bars served before "
                                     "a market's first trade are not part of its tape",
                    "map_check": "correlation of 4h returns on all common bars; below 0.9 the pair is dropped"}})
    sha = L.dump(doc, out)
    print(f"REPLAY.json · {doc['verdict']} · {len(doc['panel'])} coins · sha256 {sha}")
    return doc


if __name__ == "__main__":
    main(sys.argv[1:])
