#!/usr/bin/env python
"""TIER-C13 · the ruler and the setups, rebuilt from the contract's definitions alone.

Contract: exchange/queue/2026-12-25_TC13_APOLLO.md (PART A).  Written WITHOUT opening the reviewer's
code.  Every rule below is the contract's sentence turned into arithmetic; where the sentence leaves a
choice, the choice is named in READINGS and reported in the build document.

Closed bars only (I1): a signal at bar t is a function of bars <= t.  A position p[t] decided at the
close of bar t earns over bar t+1.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
MS_4H = 14_400_000
MS_DAY = 86_400_000
HOME5 = ("BTCUSDT", "ETHUSDT", "SOLUSDT", "NEARUSDT", "ZECUSDT")
OTHER12 = ("ENAUSDT", "PUMPUSDT", "HYPEUSDT", "MNTUSDT_BYBIT", "SUIUSDT", "LTCUSDT", "XMRUSDT", "BNBUSDT",
           "UNIUSDT", "1000PEPEUSDT", "DOGEUSDT", "1000BONKUSDT")
COST = 0.0005
WARM = 600
WARM_TREND = 1300
SEED = 20261225
DRAWS = 1000
BLOCK_DAYS = 30

READINGS = {
    "funding_on_boundary": "a print stamped exactly ON a boundary is 'within one minute after' it: it belongs "
                           "to the bar that ENDS there (0 <= stamp - boundary <= 60 s)",
    "funding_outside_tape": "a print that belongs to no bar of the coin's tape is dropped",
    "true_range_first_bar": "at a coin's first bar there is no previous close: true range = high - low",
    "windows": "a window of N prior bars needs all N bars; before that there is no event",
    "new_holding_period": "a bar where the signal is non-zero and was zero at the bar before",
    "counts": "events and holding periods are counted on bars past warm-up (index >= 600)",
    "carry_F": "F_k needs k bars of the coin's own tape; a bar with no print has f = 0",
    "carry_hold": "the value taken at the bar opening 20:00 UTC is held to the next such bar; a coin with no "
                  "value at that bar (not past warm-up, or fewer than 4 ranked) holds 0",
    "days": "a day is the UTC date of the bar's open; every day from the first scored bar to the last counts",
    "stack": "the four daily series on their common days, each divided by its own population sd over the "
             "common days before 2025-01-01, then added",
    "bootstrap": f"stationary block bootstrap over UTC days, mean block {BLOCK_DAYS} days, {DRAWS} draws, "
                 f"seed {SEED}; 90 % = the 5th and 95th percentiles",
}


# ═════════════════════════════════════════════════════════ data
def file_sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def bar_funding(open_ms: np.ndarray, ft: np.ndarray, fr: np.ndarray, rule: str = "canonical") -> np.ndarray:
    """f[t] = the sum of the funding prints of bar t.

    canonical: a print stamped within one minute after a boundary belongs to the bar ENDING there.
    reviewer:  the print belongs to the bar containing (funding_time - 2 ms)  [the defect under test].
    """
    ft = np.asarray(ft, np.int64)
    if rule == "canonical":
        b = ft // MS_4H * MS_4H
        owner_open = np.where(ft - b <= 60_000, b - MS_4H, b)
    elif rule == "reviewer":
        owner_open = (ft - 2) // MS_4H * MS_4H
    else:
        raise ValueError(rule)
    i = (owner_open - open_ms[0]) // MS_4H
    ok = (i >= 0) & (i < len(open_ms))
    f = np.zeros(len(open_ms))
    np.add.at(f, i[ok], np.asarray(fr, float)[ok])
    return f


def load_coin(snap: Path, sym: str, end_ms: int | None = None) -> pd.DataFrame:
    """One coin's 4h tape with both funding assignments.  Asserts no missing bar."""
    k = pd.read_parquet(Path(snap) / "klines" / f"{sym}_4h.parquet")
    k = k.sort_values("open_time").reset_index(drop=True)
    if end_ms is not None:
        k = k[k.open_time < end_ms].reset_index(drop=True)
    ot = k.open_time.to_numpy(np.int64)
    if len(ot) < 2 or (np.diff(ot) != MS_4H).any() or (ot % MS_4H).any():
        raise SystemExit(f"HALT: {sym} has a missing or off-grid 4h bar in {snap}")
    fp = Path(snap) / "funding" / f"{sym}.parquet"
    fd = pd.read_parquet(fp).sort_values("funding_time")
    for rule, col in (("canonical", "f"), ("reviewer", "f_rev")):
        k[col] = bar_funding(ot, fd.funding_time.to_numpy(), fd.funding_rate.to_numpy(), rule)
    k.attrs["sym"] = sym
    return k


def load_panel(names, snap_of, end_ms=None) -> dict:
    return {s: load_coin(SNAPS / snap_of(s), s, end_ms) for s in names}


def sealed_snap(sym: str) -> str:
    return "fwd_20261225" if sym in HOME5 else "tc12_20261008"


# ═════════════════════════════════════════════════════════ per-coin pieces
def unit_size(close: np.ndarray) -> np.ndarray:
    r = pd.Series(close).pct_change()
    vol = r.ewm(span=180, min_periods=30).std()
    u = (0.01 / vol).clip(0.25, 4.0)
    return u.where(vol.notna(), 0.0).to_numpy()


def month(close: np.ndarray) -> np.ndarray:
    c = pd.Series(close)
    return np.sign(c / c.shift(180) - 1).to_numpy()          # NaN for the first 180 bars


def hold(event: np.ndarray, h: int) -> np.ndarray:
    """The sign of the most recent event while it is at most h-1 bars old, else 0."""
    n = len(event)
    idx = np.where(event != 0, np.arange(n), -1)
    last = np.maximum.accumulate(idx)
    age = np.arange(n) - last
    return np.where((last >= 0) & (age <= h - 1), event[np.maximum(last, 0)], 0.0)


def true_range(d: pd.DataFrame) -> pd.Series:
    pc = d.close.shift(1)
    return pd.concat([d.high - d.low, (d.high - pc).abs(), (d.low - pc).abs()], axis=1).max(axis=1)


def break_events(d: pd.DataFrame, n: int = 20) -> np.ndarray:
    m = month(d.close.to_numpy())
    hh = d.high.rolling(n).max().shift(1)
    atr = true_range(d).rolling(n).mean().shift(1)
    rng = d.high - d.low
    with np.errstate(invalid="ignore", divide="ignore"):
        pos = (d.close - d.low) / rng
    ev = (m > 0) & (d.close > hh) & (rng >= 1.5 * atr) & (pos >= 2 / 3)
    return ev.to_numpy().astype(float)


def spring_events(d: pd.DataFrame, n: int) -> np.ndarray:
    m = month(d.close.to_numpy())
    lo = d.low.rolling(n).min().shift(1)
    hi = d.high.rolling(n).max().shift(1)
    long_ev = ((m > 0) & (d.low < lo) & (d.close > lo)).to_numpy()
    short_ev = ((m < 0) & (d.high > hi) & (d.close < hi)).to_numpy()
    return long_ev.astype(float) - short_ev.astype(float)


def ema(x: pd.Series, n: int) -> pd.Series:
    return x.ewm(span=n, adjust=False).mean()


def donchian(d: pd.DataFrame, n: int) -> np.ndarray:
    up = (d.close > d.high.rolling(n).max().shift(1)).to_numpy()
    dn = (d.close < d.low.rolling(n).min().shift(1)).to_numpy()
    e = up.astype(float) - dn.astype(float)
    idx = np.where(e != 0, np.arange(len(e)), -1)
    last = np.maximum.accumulate(idx)
    return np.where(last >= 0, e[np.maximum(last, 0)], 0.0)


TREND_MOM = (6, 12, 24, 42, 84, 180, 360, 540)
TREND_PAIRS = ((9, 12),) + tuple((f, s) for f in (6, 12, 26, 50, 89) for s in (26, 50, 89, 200, 316, 423) if f < s)
TREND_PX = (26, 89, 200, 316)
TREND_DON = (20, 55, 120, 240, 480)


def trend_base(d: pd.DataFrame) -> np.ndarray:
    c = d.close
    sig = []
    for L in TREND_MOM:
        sig.append(np.nan_to_num(np.sign((c / c.shift(L) - 1).to_numpy()), nan=0.0))
    em = {n: ema(c, n) for n in {x for p in TREND_PAIRS for x in p} | set(TREND_PX)}
    for f, s in TREND_PAIRS:
        sig.append(np.sign((em[f] - em[s]).to_numpy()))
    for k in TREND_PX:
        sig.append(np.sign((c - em[k]).to_numpy()))
    for n in TREND_DON:
        sig.append(donchian(d, n))
    assert len(sig) == 42
    return np.mean(sig, axis=0)


def tide(d: pd.DataFrame) -> np.ndarray:
    c, e89, e316 = d.close, ema(d.close, 89), ema(d.close, 316)
    return (((e89 > e316) & (c > e316)).astype(float) - ((e89 < e316) & (c < e316)).astype(float)).to_numpy()


def coin_signals(d: pd.DataFrame, break_n: int = 20) -> dict:
    """Every per-coin signal of the contract.  Keys are stream names."""
    m = month(d.close.to_numpy())
    brk = hold(break_events(d, break_n), 18)
    six = [hold(spring_events(d, n), h) for n in (20, 55, 120) for h in (6, 18)]
    ev20 = spring_events(d, 20)
    out = {
        "ALWAYS LONG": np.ones(len(d)),
        "NULL": (m > 0).astype(float),
        "TREND BASE": trend_base(d),
        "BREAK": brk,
        "BREAK-LATE": np.concatenate([[0.0], brk[:-1]]),
        "SPRING": np.mean(six, axis=0),
        "SPRING-LONG-20": hold(np.where(ev20 > 0, 1.0, 0.0), 18),
        "TIDE": tide(d),
    }
    return out


def coin_pnl(d: pd.DataFrame, s: np.ndarray, fcol: str = "f", unit=None) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(net, gross, position held) per bar.  net[t] = p[t-1](r[t]-f[t]) - 0.0005|p[t-1]-p[t-2]|.
    `unit` overrides the volatility unit (the hand-made tape of F-13-3 is too short to have one)."""
    c = d.close.to_numpy()
    r = np.empty(len(c))
    r[0] = np.nan
    r[1:] = c[1:] / c[:-1] - 1
    p = np.nan_to_num(s) * (unit_size(c) if unit is None else unit)
    p1 = np.concatenate([[0.0], p[:-1]])
    p2 = np.concatenate([[0.0, 0.0], p[:-2]])
    gross = p1 * r
    net = p1 * (r - d[fcol].to_numpy()) - COST * np.abs(p1 - p2)
    return net, gross, p1


# ═════════════════════════════════════════════════════════ the panel
class Panel:
    """Coins on one 4h grid.  Matrices are (bars of the grid) x (coins); NaN / -1 where a coin has no bar."""

    def __init__(self, coins: dict, fcol: str = "f"):
        self.names = list(coins)
        self.coins = coins
        self.fcol = fcol
        lo = min(int(d.open_time.iloc[0]) for d in coins.values())
        hi = max(int(d.open_time.iloc[-1]) for d in coins.values())
        self.grid = np.arange(lo, hi + MS_4H, MS_4H, dtype=np.int64)
        T, N = len(self.grid), len(coins)
        self.idx = np.full((T, N), -1, np.int64)
        self.row0 = {}
        for j, (s, d) in enumerate(coins.items()):
            a = (int(d.open_time.iloc[0]) - lo) // MS_4H
            self.row0[s] = a
            self.idx[a:a + len(d), j] = np.arange(len(d))
        self.day = self.grid // MS_DAY
        self._sig = {s: coin_signals(d) for s, d in coins.items()}
        self._carry = {}

    def place(self, per_coin: dict) -> np.ndarray:
        M = np.full(self.idx.shape, np.nan)
        for j, s in enumerate(self.names):
            v = per_coin[s]
            M[self.row0[s]:self.row0[s] + len(v), j] = v
        return M

    # ── carry: cross-sectional, ranked within THIS panel
    def carry(self, tails: bool, stale: bool) -> dict:
        key = (tails, stale)
        if key in self._carry:
            return self._carry[key]
        past = self.idx >= WARM
        parts = []
        for k in (6, 18, 42):
            F = self.place({s: pd.Series(d[self.fcol]).rolling(k).mean().shift(1 if stale else 0).to_numpy()
                            for s, d in self.coins.items()})
            F = np.where(past, F, np.nan)
            n = np.sum(~np.isnan(F), axis=1, keepdims=True)
            rank = pd.DataFrame(F).rank(axis=1, method="average").to_numpy()
            with np.errstate(invalid="ignore", divide="ignore"):
                score = 2 * (rank - 1) / (n - 1) - 1
            parts.append(np.where(n >= 4, -score, np.nan))
        raw = np.mean(parts, axis=0)                       # NaN if any of the three is missing
        if tails:
            raw = np.where(np.isnan(raw), np.nan, np.where(np.abs(raw) >= 0.5, np.sign(raw), 0.0))
        at20 = (self.grid % MS_DAY) == 20 * 3_600_000
        out = {}
        for j, s in enumerate(self.names):
            a, L = self.row0[s], len(self.coins[s])
            v, take = raw[a:a + L, j], at20[a:a + L]
            src = np.where(take, np.arange(L), -1)
            last = np.maximum.accumulate(src)
            out[s] = np.where(last >= 0, np.nan_to_num(v[np.maximum(last, 0)]), 0.0)
        self._carry[key] = out
        return out

    def signal(self, stream: str) -> dict:
        if stream.startswith("CARRY"):
            return self.carry("TAILS" in stream, "stale" in stream)
        return {s: self._sig[s][stream] for s in self.names}

    def score(self, stream: str, warm: int | None = None, sig: dict | None = None) -> dict:
        """Per-bar matrices of one stream: net, gross, held flag, past-warm-up flag."""
        warm = (WARM_TREND if stream == "TREND BASE" else WARM) if warm is None else warm
        sig = sig or self.signal(stream)
        net, gross, pos = {}, {}, {}
        for s, d in self.coins.items():
            net[s], gross[s], pos[s] = coin_pnl(d, sig[s], self.fcol)
        past = self.idx >= warm
        return {"net": np.where(past, self.place(net), np.nan), "gross": np.where(past, self.place(gross), np.nan),
                "held": past & (np.nan_to_num(self.place({s: np.concatenate([[0.0], np.nan_to_num(v[:-1])])
                                                           for s, v in sig.items()})) != 0),
                "past": past, "pos": self.place(pos)}


# ═════════════════════════════════════════════════════════ statistics
def daily(panel: Panel, M: np.ndarray, lo_ms: int | None = None, hi_ms: int | None = None) -> pd.Series:
    """Panel mean per bar over the coins past warm-up, summed per UTC day of the bar's open."""
    live = ~np.isnan(M)
    rows = live.any(axis=1)
    if lo_ms is not None:
        rows &= panel.grid >= lo_ms
    if hi_ms is not None:
        rows &= panel.grid < hi_ms
    if not rows.any():
        return pd.Series(dtype=float)
    with np.errstate(invalid="ignore"):
        bar = np.nansum(M, axis=1) / np.maximum(live.sum(axis=1), 1)
    s = pd.Series(bar[rows]).groupby(panel.day[rows]).sum()
    return s.reindex(np.arange(s.index.min(), s.index.max() + 1), fill_value=0.0)


def sharpe(x, per_year: float = 365.0) -> float:
    x = np.asarray(x, float)
    sd = x.std()
    return float(x.mean() / sd * np.sqrt(per_year)) if len(x) > 1 and sd > 0 else float("nan")


def held_stats(panel: Panel, sc: dict, lo_ms=None, hi_ms=None) -> pd.DataFrame:
    """Per UTC day: n, sum, sum of squares of the net P&L over held coin-bars."""
    h = sc["held"] & ~np.isnan(sc["net"])
    if lo_ms is not None:
        h = h & (panel.grid >= lo_ms)[:, None]
    if hi_ms is not None:
        h = h & (panel.grid < hi_ms)[:, None]
    v = np.where(h, sc["net"], 0.0)
    df = pd.DataFrame({"n": h.sum(axis=1), "s": v.sum(axis=1), "q": (v * v).sum(axis=1)}).groupby(panel.day).sum()
    return df


def ra_of(n, s, q) -> float:
    if n < 2:
        return float("nan")
    mean = s / n
    var = q / n - mean * mean
    return float(mean / np.sqrt(var) * np.sqrt(2190)) if var > 0 else float("nan")


def ra(df: pd.DataFrame) -> float:
    return ra_of(df.n.sum(), df.s.sum(), df.q.sum())


def boot_index(n_days: int, draws: int = DRAWS, block: int = BLOCK_DAYS, seed: int = SEED) -> np.ndarray:
    """Stationary bootstrap (Politis-Romano): draws x n_days day indices, geometric blocks, circular."""
    rng = np.random.default_rng(seed)
    start = rng.integers(0, n_days, size=(draws, n_days))
    new = rng.random((draws, n_days)) < 1.0 / block
    new[:, 0] = True
    pos = np.arange(n_days)[None, :]
    last_new = np.maximum.accumulate(np.where(new, pos, 0), axis=1)
    base = np.take_along_axis(start, last_new, axis=1)
    return (base + pos - last_new) % n_days


def ci(draws) -> list:
    d = np.asarray(draws, float)
    d = d[np.isfinite(d)]
    return [float(np.percentile(d, 5)), float(np.percentile(d, 95))] if len(d) else [None, None]


def sharpe_ci(x, seed: int = SEED) -> list:
    x = np.asarray(x, float)
    if len(x) < 2:
        return [None, None]
    b = x[boot_index(len(x), seed=seed)]
    sd = b.std(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return ci(b.mean(axis=1) / sd * np.sqrt(365))


def sharpe_diff_ci(a, b, seed: int = SEED) -> list:
    a, b = np.asarray(a, float), np.asarray(b, float)
    ix = boot_index(len(a), seed=seed)
    A, B = a[ix], b[ix]
    with np.errstate(invalid="ignore", divide="ignore"):
        return ci((A.mean(axis=1) / A.std(axis=1) - B.mean(axis=1) / B.std(axis=1)) * np.sqrt(365))


def excess(panel: Panel, stream: str, lo_ms=None, hi_ms=None, null: str = "NULL", seed: int = SEED,
           sc: dict | None = None) -> dict:
    """RA(stream) - RA(NULL) over held coin-bars, with the paired day-resampled interval."""
    a = held_stats(panel, sc or panel.score(stream), lo_ms, hi_ms)
    b = held_stats(panel, panel.score(null), lo_ms, hi_ms)
    rows = (panel.idx >= WARM).any(axis=1)                 # the scored bars of the window fix its days
    if lo_ms is not None:
        rows &= panel.grid >= lo_ms
    if hi_ms is not None:
        rows &= panel.grid < hi_ms
    g = panel.grid[rows]
    days = np.arange(g[0] // MS_DAY, g[-1] // MS_DAY + 1)
    A = a.reindex(days, fill_value=0).to_numpy(float)
    B = b.reindex(days, fill_value=0).to_numpy(float)
    ix = boot_index(len(days), seed=seed)
    sa, sb = A[ix].sum(axis=1), B[ix].sum(axis=1)
    d = [ra_of(*x) - ra_of(*y) for x, y in zip(sa, sb)]
    ra_a, ra_b = ra_of(*A.sum(axis=0)), ra_of(*B.sum(axis=0))
    return {"ra": ra_a, "ra_null": ra_b, "excess": ra_a - ra_b, "ci90": ci(d), "held": int(A[:, 0].sum()),
            "held_null": int(B[:, 0].sum()), "mean_held": float(A[:, 1].sum() / max(A[:, 0].sum(), 1)),
            "mean_held_null": float(B[:, 1].sum() / max(B[:, 0].sum(), 1)), "days": int(len(days))}


STACK_PARTS = ("TREND BASE", "CARRY-FULL", "SPRING", "BREAK")
STACK_CUT_MS = 1_735_689_600_000          # 2025-01-01T00:00:00Z


def stack(dailies: dict, parts=STACK_PARTS) -> dict:
    df = pd.concat({k: dailies[k] for k in parts}, axis=1, join="inner")
    pre = df[df.index < STACK_CUT_MS // MS_DAY]
    st = (df / pre.std(ddof=0)).sum(axis=1)
    tb = df["TREND BASE"]
    return {"sharpe": sharpe(st), "ci90": sharpe_ci(st), "minus_trend": sharpe(st) - sharpe(tb),
            "minus_trend_ci90": sharpe_diff_ci(st, tb), "days": int(len(df)), "days_before_2025": int(len(pre)),
            "trend_on_common_days": sharpe(tb)}


def counts(panel: Panel) -> dict:
    """The count rows of the targets table, on bars past warm-up."""
    ev = br_new = 0
    sl = ss = 0
    for s, d in panel.coins.items():
        past = np.arange(len(d)) >= WARM
        e = break_events(d)
        b = panel._sig[s]["BREAK"]
        ev += int(e[past].sum())
        br_new += int(((b != 0) & (np.concatenate([[0.0], b[:-1]]) == 0))[past].sum())
        sp = spring_events(d, 20)
        sl += int((sp > 0)[past].sum())
        ss += int((sp < 0)[past].sum())
    return {"coin_bars_past_warmup": int((panel.idx >= WARM).sum()), "break_events": ev,
            "break_new_holding_periods": br_new, "spring20_long_events": sl, "spring20_short_events": ss,
            "held_break": int(panel.score("BREAK")["held"].sum()), "held_null": int(panel.score("NULL")["held"].sum())}


def dump(obj, path: Path) -> str:
    """Canonical JSON (sorted keys, fixed float repr) — reruns are byte-identical.  Returns its sha256."""
    def clean(o):
        if isinstance(o, dict):
            return {str(k): clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [clean(v) for v in o]
        if isinstance(o, (np.floating, float)):
            return None if not np.isfinite(o) else float(o)
        if isinstance(o, np.integer):
            return int(o)
        if isinstance(o, np.bool_):
            return bool(o)
        return o
    txt = json.dumps(clean(obj), indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(txt, encoding="utf-8")
    return hashlib.sha256(txt.encode()).hexdigest()
