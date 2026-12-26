#!/usr/bin/env python
"""TIER-C14 · PART D — THE SLEEPING MARKETS (no P&L).

WEEKEND bars open Saturday 00:00Z through Sunday 16:00Z (11 of a week's 42).
REOPENING bars open Sunday 20:00Z and Monday 00:00Z (2 of 42).
Per OUTSIDE class, pooled over its eligible markets: the median true range of weekend bars over the
median of all other bars (true range as a share of the previous close, so markets can be pooled);
the weekend's share of notional volume; the share of BREAK's events (frozen rule) on a reopening bar.
The crypto row (the replay coins on Hyperliquid) is a control, not asked for by the contract.
Usage: tierc14_sleeping.py [--out=<path>]
"""
from __future__ import annotations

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

CLASSES = (("STOCKS", "stock"), ("INDICES-AND-FUNDS", "index-or-fund"), ("COMMODITIES", "commodity"),
           ("CURRENCIES", "currency"), ("RATES", "rates"))


def flags(open_ms: np.ndarray) -> tuple:
    t = pd.to_datetime(open_ms, unit="ms")
    wd, hr = t.weekday.to_numpy(), t.hour.to_numpy()
    weekend = (wd == 5) | ((wd == 6) & (hr <= 16))
    reopen = ((wd == 6) & (hr == 20)) | ((wd == 0) & (hr == 0))
    return weekend, reopen


def one(tapes: dict) -> dict:
    if not tapes:
        return {"markets": 0, "sentence": "No eligible market in this class at the census."}
    tr_w, tr_o, vol_w, vol_all, ev_all, ev_re, bars, bars_w = [], [], 0.0, 0.0, 0, 0, 0, 0
    per = {}
    for m, d in tapes.items():
        weekend, reopen = flags(d.open_time.to_numpy())
        pc = d.close.shift(1)
        tr = (R.true_range(d) / pc).to_numpy()
        ok = ~np.isnan(tr)
        tr_w.append(tr[ok & weekend])
        tr_o.append(tr[ok & ~weekend])
        ntl = (d.volume * d.close).to_numpy()
        vol_w += float(ntl[weekend].sum())
        vol_all += float(ntl.sum())
        ev = R.break_events(d) > 0
        ev_all += int(ev.sum())
        ev_re += int((ev & reopen).sum())
        bars += len(d)
        bars_w += int(weekend.sum())
        mw, mo = np.median(tr[ok & weekend]) if (ok & weekend).any() else np.nan, np.median(tr[ok & ~weekend])
        per[m] = {"bars": int(len(d)), "true_range_ratio": float(mw / mo) if mo > 0 else None,
                  "weekend_volume_share": float(ntl[weekend].sum() / ntl.sum()) if ntl.sum() > 0 else None,
                  "break_events": int(ev.sum()), "break_events_on_reopening": int((ev & reopen).sum())}
    w, o = np.concatenate(tr_w), np.concatenate(tr_o)
    ratio = float(np.median(w) / np.median(o)) if len(w) and np.median(o) > 0 else None
    share = ev_re / ev_all if ev_all else None
    if share is None:
        s = "BREAK has made no event here yet."
    elif share >= 0.5:
        s = f"Yes: {share:.0%} of BREAK's {ev_all} events fall on a reopening bar, against 4.8 % by chance."
    elif share >= 2 * 2 / 42:
        s = (f"Not mostly, but the reopening is over-represented: {share:.0%} of BREAK's {ev_all} events against "
             "4.8 % by chance.")
    else:
        s = f"No: {share:.0%} of BREAK's {ev_all} events fall on a reopening bar, against 4.8 % by chance."
    return {"markets": len(tapes), "bars": bars, "weekend_bars": bars_w,
            "median_true_range_weekend_over_other": ratio,
            "median_true_range_weekend_pct": float(np.median(w) * 100) if len(w) else None,
            "median_true_range_other_pct": float(np.median(o) * 100) if len(o) else None,
            "weekend_share_of_volume": vol_w / vol_all if vol_all > 0 else None,
            "weekend_share_of_bars": bars_w / bars if bars else None,
            "break_events": ev_all, "break_events_on_reopening_bars": ev_re,
            "share_of_break_events_on_reopening": share, "by_chance": 2 / 42,
            "sentence": s, "by_market": per}


def main(argv):
    out = Path(next((a.split("=", 1)[1] for a in argv if a.startswith("--out=")), L.OUT / "SLEEPING.json"))
    cen = L.census()
    cls = {m["name"]: m["class"] for m in cen["markets"]}
    outside = cen["eligible"]["OUTSIDE"]
    replay = cen["replay_seventeen"]["listed"]
    snap = T.require(outside + replay)
    pin = T.seal_doc()["pin_ms"]
    tapes, dropped = L.load_hl_panel(snap, outside, pin)
    doc = {"contract": "exchange/queue/2026-12-25_TC14_APOLLO.md", "part": "D", "census_sha256": L.census_sha(),
           "pin": L.iso(pin), "dropped_for_missing_bars": dropped, "classes": {},
           "definitions": {"weekend": "bars opening Saturday 00:00Z through Sunday 16:00Z",
                           "reopening": "the bars opening Sunday 20:00Z and Monday 00:00Z",
                           "true_range": "true range as a share of the previous close, pooled over markets",
                           "volume": "notional: contracts x close", "break_events": "every event the frozen rule "
                           "makes on the tape (the rule itself needs 180 prior bars); no P&L is computed"}}
    for name, c in CLASSES:
        doc["classes"][name] = one({m: d for m, d in tapes.items() if cls[m] == c})
    doc["classes"]["OUTSIDE"] = one(tapes)
    ctl, _ = L.load_hl_panel(snap, replay, pin)
    doc["control_crypto_replay_coins"] = one(ctl)
    sha = L.dump(doc, out)
    print(f"SLEEPING.json · sha256 {sha}")
    for k, v in doc["classes"].items():
        print(f"  {k}: {v['sentence']}")
    return doc


if __name__ == "__main__":
    main(sys.argv[1:])
