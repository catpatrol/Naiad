#!/usr/bin/env python
"""TIER-C14 · the shared arithmetic.  Signals, units, the panel grid, the statistics and the bootstrap
are TC13's ruler, imported and never edited.  What is added here, and only here:

  load_hl     a Hyperliquid tape from the sealed snapshot.  A bar with no trade — absent from the
              venue's answer, or served by the venue with trades = 0 — is filled flat at the previous
              close with zero volume and COUNTED.  The tape begins at its first traded bar: the venue
              serves candles from before a market's first trade (999 each for XMR and ZEC), and they
              are not that market's bars.  Funding per bar = the sum of its hourly
              prints, TC13's canonical rule (a print within a minute after a boundary belongs to the
              bar that ends there).
  score       gross, funding and turnover per coin-bar, so that net = gross - funding - cost x turnover
              can be read at any cost (the ruler has 5 bps built in; at 5 bps the two agree to 1e-12).
  warm-up     a parameter (the ruler's 600 / 1,300 by default).
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R                                  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc14"
MS_4H, MS_DAY = R.MS_4H, R.MS_DAY
MAX_MISSING = 0.01
Y2026 = 1_767_225_600_000                                  # 2026-01-01T00:00:00Z
STREAM_BASE = {"TREND BASE long/short": "TREND BASE", "TREND BASE long/flat": "TREND BASE"}


def iso(ms):
    return pd.Timestamp(int(ms), unit="ms").strftime("%Y-%m-%dT%H:%M:%SZ")


def fname(market: str) -> str:
    return market.replace(":", "_")


def census_sha() -> str:
    p = OUT / "CENSUS.json"
    if not p.exists():
        raise SystemExit("HALT: research_outputs/tierc14/CENSUS.json is absent — the census comes first (I8)")
    return hashlib.sha256(p.read_bytes()).hexdigest()


def census() -> dict:
    census_sha()
    return json.loads((OUT / "CENSUS.json").read_text())


# ═════════════════════════════════════════════════════════ tapes
def flat_fill(k: pd.DataFrame, end_ms: int | None = None, upto_ms: int | None = None) -> tuple:
    """(the tape on a whole 4h grid, number of bars filled).  A missing bar: o=h=l=c=previous close, volume 0.
    upto_ms (the daily job): the grid runs to the bar closing there even if the venue's last bars had no trade."""
    k = k.sort_values("open_time").reset_index(drop=True)
    if end_ms is not None:
        k = k[k.open_time < end_ms].reset_index(drop=True)
    if (k.open_time % MS_4H).any():
        raise SystemExit("HALT: a bar does not open on a 4-hour UTC boundary")
    lead = 0
    if "trades" in k:                 # the venue SERVES a bar with no trade (trades = 0, volume = 0): it is missing
        traded = (k.trades > 0).to_numpy()
        if not traded.any():
            raise SystemExit("HALT: a tape with no traded bar")
        lead = int(np.argmax(traded))                       # bars served before the market's first trade
        k = k[traded].reset_index(drop=True)                # the tape begins at its first traded bar
    last = int(k.open_time.iloc[-1]) if upto_ms is None else max(int(k.open_time.iloc[-1]), int(upto_ms) - MS_4H)
    grid = np.arange(int(k.open_time.iloc[0]), last + MS_4H, MS_4H, dtype=np.int64)
    g = k.set_index("open_time").reindex(grid)
    miss = g.close.isna().to_numpy()
    c = g.close.ffill()
    for col in ("open", "high", "low"):
        g[col] = g[col].where(~miss, c)
    g["close"] = c
    g["volume"] = g.volume.fillna(0.0)
    if "trades" in g:
        g["trades"] = g.trades.fillna(0).astype(np.int64)
    g = g.rename_axis("open_time").reset_index()
    g["filled"] = miss
    g.attrs["bars_before_first_trade"] = lead
    return g, int(miss.sum())


def load_hl(snap: Path, market: str, end_ms: int | None = None, upto_ms: int | None = None) -> pd.DataFrame:
    k, n_miss = flat_fill(pd.read_parquet(Path(snap) / "klines" / f"{fname(market)}_4h.parquet"), end_ms, upto_ms)
    fd = pd.read_parquet(Path(snap) / "funding" / f"{fname(market)}.parquet").sort_values("funding_time")
    ot = k.open_time.to_numpy(np.int64)
    k["f"] = R.bar_funding(ot, fd.funding_time.to_numpy(), fd.funding_rate.to_numpy(), "canonical")
    k.attrs.update(sym=market, missing=n_miss, missing_share=n_miss / len(k),
                   bars_before_first_trade=k.attrs.get("bars_before_first_trade", 0),
                   funding_from=int(fd.funding_time.iloc[0]) if len(fd) else None, prints=int(len(fd)))
    return k


def load_hl_panel(snap: Path, markets, end_ms=None) -> tuple:
    """(tapes kept, [dropped rows]) — a market with more than 1 % of its bars missing is dropped and listed."""
    keep, dropped = {}, []
    for m in markets:
        d = load_hl(snap, m, end_ms)
        if d.attrs["missing_share"] > MAX_MISSING:
            dropped.append({"market": m, "bars": int(len(d)), "missing": d.attrs["missing"],
                            "bars_before_first_trade": d.attrs["bars_before_first_trade"],
                            "missing_share": d.attrs["missing_share"]})
        else:
            keep[m] = d
    return keep, dropped


# ═════════════════════════════════════════════════════════ scoring at any cost
def stream_signal(pn: R.Panel, stream: str) -> dict:
    if stream == "TREND BASE long/flat":
        return {s: np.maximum(v, 0.0) for s, v in pn.signal("TREND BASE").items()}
    return pn.signal(STREAM_BASE.get(stream, stream))


def default_warm(stream: str) -> int:
    return R.WARM_TREND if STREAM_BASE.get(stream, stream) == "TREND BASE" else R.WARM


def score(pn: R.Panel, stream: str, warm: int | None = None, sig: dict | None = None) -> dict:
    """Matrices on the panel grid, NaN where a coin is not past warm-up: gross, fund, turn; plus held, past, unit."""
    warm = default_warm(stream) if warm is None else warm
    sig = sig or stream_signal(pn, stream)
    g, f, t, u = {}, {}, {}, {}
    for s, d in pn.coins.items():
        c = d.close.to_numpy()
        r = np.empty(len(c))
        r[0] = np.nan
        r[1:] = c[1:] / c[:-1] - 1
        unit = R.unit_size(c)
        p = np.nan_to_num(sig[s]) * unit
        p1 = np.concatenate([[0.0], p[:-1]])
        p2 = np.concatenate([[0.0, 0.0], p[:-2]])
        g[s], f[s], t[s], u[s] = p1 * r, p1 * d[pn.fcol].to_numpy(), np.abs(p1 - p2), unit
    past = pn.idx >= warm
    held = past & (np.nan_to_num(pn.place({s: np.concatenate([[0.0], np.nan_to_num(v[:-1])])
                                           for s, v in sig.items()})) != 0)
    m = lambda x: np.where(past, pn.place(x), np.nan)
    return {"gross": m(g), "fund": m(f), "turn": m(t), "held": held, "past": past, "unit": m(u), "warm": warm}


def net(sc: dict, cost) -> np.ndarray:
    """cost: one number, or one per column of the panel (a market's own cost)."""
    return sc["gross"] - sc["fund"] - np.asarray(cost, float) * sc["turn"]


def daily(pn: R.Panel, M: np.ndarray, lo_ms=None, hi_ms=None) -> pd.Series:
    return R.daily(pn, M, lo_ms, hi_ms)


def excess(pn: R.Panel, net_a: np.ndarray, held_a: np.ndarray, net_b: np.ndarray, held_b: np.ndarray,
           warm: int, lo_ms=None, hi_ms=None, seed: int = R.SEED, drop_days=None) -> dict:
    """RA(stream) - RA(NULL) over held coin-bars, x sqrt(2190), with the paired day-resampled interval —
    the ruler's own excess(), with the two score matrices passed in so that any cost can be read."""
    a = R.held_stats(pn, {"held": held_a, "net": net_a}, lo_ms, hi_ms)
    b = R.held_stats(pn, {"held": held_b, "net": net_b}, lo_ms, hi_ms)
    rows = (pn.idx >= warm).any(axis=1)
    if lo_ms is not None:
        rows &= pn.grid >= lo_ms
    if hi_ms is not None:
        rows &= pn.grid < hi_ms
    if not rows.any():
        return {"excess": None, "ci90": [None, None], "ra": None, "ra_null": None, "held": 0, "held_null": 0, "days": 0}
    g = pn.grid[rows]
    days = np.arange(g[0] // MS_DAY, g[-1] // MS_DAY + 1)
    if drop_days is not None:
        days = days[~np.isin(days, drop_days)]
    A = a.reindex(days, fill_value=0).to_numpy(float)
    B = b.reindex(days, fill_value=0).to_numpy(float)
    ra_a, ra_b = R.ra_of(*A.sum(axis=0)), R.ra_of(*B.sum(axis=0))
    out = {"ra": ra_a, "ra_null": ra_b, "excess": ra_a - ra_b, "held": int(A[:, 0].sum()),
           "held_null": int(B[:, 0].sum()), "days": int(len(days)),
           "mean_held_bps": float(A[:, 1].sum() / max(A[:, 0].sum(), 1) * 1e4),
           "mean_held_null_bps": float(B[:, 1].sum() / max(B[:, 0].sum(), 1) * 1e4)}
    if len(days) >= 2:
        ix = R.boot_index(len(days), seed=seed)
        sa, sb = A[ix].sum(axis=1), B[ix].sum(axis=1)
        out["ci90"] = R.ci([R.ra_of(*x) - R.ra_of(*y) for x, y in zip(sa, sb)])
    else:
        out["ci90"] = [None, None]
    return out


def sharpe_row(x: pd.Series) -> dict:
    x = np.asarray(x, float)
    return {"sharpe": R.sharpe(x), "ci90": R.sharpe_ci(x), "days": int(len(x)), "sd_daily": float(x.std()) if len(x) else None,
            "mean_daily_bps": float(x.mean() * 1e4) if len(x) else None}


def dump(obj, path: Path) -> str:
    return R.dump(obj, path)
