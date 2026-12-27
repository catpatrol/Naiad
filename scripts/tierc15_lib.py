#!/usr/bin/env python
"""TIER-C15 · Part B · the library of the blind rebuild.

Contract: exchange/queue/2026-12-26_TC15_APOLLO.md (PART B, B1 and B2).  Written from the contract's text,
before anything of the reviewer's is opened (I7).  Imported from outside: the audited ruler R
(scripts/tierc13_ruler.py) and the box program BX as committed at 2635bf0 (a working copy, loaded by path),
both read-only.  Everything else here — SWEEP's events, the runs, the trades and their figures, the boxes,
the event bars — is this tier's own bookkeeping.

WHAT IS HERE (signatures)
  check_seals(groups=("HOME5","FORTYTWO")) -> list[str]     seals of the tapes read + the ruler's and BX's sha256
  short_name(symbol) -> str                                  symbol without USDT and without _BYBIT
  symbols(group="ALL47") -> tuple[str]                       HOME5 | OTHER12 | THIRTY | F17 | N30 | ALL47 | FORTYTWO
  snapshot_of(symbol) -> Path                                fwd_20261225 for the home five, tc13_20261225 otherwise
  group3(symbol) -> "home5"|"other12"|"thirty" ;  group2(symbol) -> "17"|"30"
  tapes(group="ALL47") -> dict symbol -> DataFrame           R.load_coin, cached per process, in symbols() order
  sweep_events(d) -> dict N -> array(+1/-1/0)                the swing-failure event of N in {20,55,120}
  sweep_wish(d) -> array                                     the plain average of the six held series
  wishes(d) -> dict setup -> array                           the seven wishes of B1 (cached per tape)
  warmup(setup) -> int                                       1,300 for TIDE, 600 otherwise
  returns(close) -> array r ;  volatility(close) -> array    r[t]=close[t]/close[t-1]-1 ; ewm(span=180,min_periods=30).std()
  runs(wish, warm) -> list[(a, b, e, is_open)]               the trade rule
  trades(d, wish, warm) -> list[dict]                        a trade's figures (fractions, not per cent)
  boxes(d) -> list[Box(birth, bottom, top, death)]           this tier's own boxes
  box_at(bxs, bar) -> Box|None ;  established(d) -> bool array
  event_bars(d) -> DataFrame                                 B2's event bars past warm-up
  coin_ledger(symbol) -> DataFrame ;  build_ledger() -> DataFrame   (every trade of the 47, same bell filled)
  read_ledger() -> DataFrame  /  read_events() -> DataFrame  the written CSV files, with year/weekday/hour added
  row(what, target, tolerance, mine, notes="") -> dict       a comparison row ;  write_part(stage, rows, readings, **extra)
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import importlib.util
import sys
from collections import namedtuple
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R  # noqa: E402
import tierc13_seals as S13  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc15"
PARTS = OUT / "parts"
LEDGER = OUT / "LEDGER_TC15.csv"
EVENTS = OUT / "SWEEP_EVENTS_TC15.csv"
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
SNAP_HOME = SNAPS / "fwd_20261225"
SNAP_42 = SNAPS / "tc13_20261225"
BX_PATH = OUT / "engine_2635bf0" / "setups" / "_box.py"
RULER_SHA = "b38210637491ba47b541d58e5684e5145898f4e11dba12af85e9ae59ad83609c"
BX_SHA = "404cd4a060a208140ac1cec17c68177305ac824fa377f3c89c70505e489bb821"
MS_4H = 14_400_000


def _sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _load_bx():
    got = _sha(BX_PATH)
    if got != BX_SHA:
        raise SystemExit(f"HALT: the box program's working copy has sha256 {got}, not {BX_SHA}")
    spec = importlib.util.spec_from_file_location("tierc15_bx_2635bf0", BX_PATH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


BX = _load_bx()

SETUPS = ("TIDE", "BREAK", "SWEEP", "BOX-WICK", "BOX-DEVIATION", "BOX-EDGE", "SPRING-LONG-20")
BOX_KIND = {"BOX-WICK": "WICK", "BOX-DEVIATION": "DEVIATION", "BOX-EDGE": "EDGE"}
FADES = ("SWEEP", "BOX-WICK", "BOX-DEVIATION", "BOX-EDGE")
WARM, WARM_TIDE = 600, 1300
SWEEP_N, SWEEP_H = (20, 55, 120), (6, 18)
BOX_LOOK, BOX_DIE = 55, 3

HOME5 = tuple(R.HOME5)
OTHER12 = tuple(R.OTHER12)


def warmup(setup: str) -> int:
    return WARM_TIDE if setup == "TIDE" else WARM


# ═════════════════════════════════════════════════════════ groups and tapes
def _forty_two() -> tuple:
    return tuple(sorted(p.name[:-len("_4h.parquet")] for p in (SNAP_42 / "klines").glob("*_4h.parquet")))


_GROUPS = {}


def symbols(group: str = "ALL47") -> tuple:
    """Symbols of a group, in this tier's fixed order: the home five, the twelve (the ruler's order), the thirty (sorted)."""
    if not _GROUPS:
        c42 = _forty_two()
        if len(c42) != 42 or set(OTHER12) - set(c42) or set(HOME5) & set(c42):
            raise SystemExit("HALT: tc13_20261225 is not the twelve plus thirty others")
        thirty = tuple(s for s in c42 if s not in OTHER12)
        _GROUPS.update({"HOME5": HOME5, "OTHER12": OTHER12, "THIRTY": thirty, "N30": thirty, "F17": HOME5 + OTHER12,
                        "ALL47": HOME5 + OTHER12 + thirty, "FORTYTWO": OTHER12 + thirty})
    return _GROUPS[group]


def short_name(symbol: str) -> str:
    return symbol.replace("_BYBIT", "").replace("USDT", "")


def snapshot_of(symbol: str) -> Path:
    return SNAP_HOME if symbol in HOME5 else SNAP_42


def group3(symbol: str) -> str:
    return "home5" if symbol in HOME5 else ("other12" if symbol in OTHER12 else "thirty")


def group2(symbol: str) -> str:
    return "30" if group3(symbol) == "thirty" else "17"


def check_seals(groups=("HOME5", "FORTYTWO")) -> list:
    """I5: the seals of exactly the tapes about to be read, and the two audited programs' hashes.  HALT on a failure."""
    out = []
    got = _sha(ROOT / "scripts" / "tierc13_ruler.py")
    if got != RULER_SHA:
        raise SystemExit(f"HALT: scripts/tierc13_ruler.py has sha256 {got}, not {RULER_SHA}")
    out.append(f"sha256 the ruler: {got}")
    out.append(f"sha256 the box program's working copy: {_sha(BX_PATH)}")
    for g in groups:
        snap = "fwd_20261225" if g == "HOME5" else "tc13_20261225"
        S13.require(snap, symbols(g))
        out.append(f"seal {snap}: 4h tapes and funding of {g} ({len(symbols(g))} coins) hold")
    return out


_TAPES = {}


def tapes(group: str = "ALL47") -> dict:
    """symbol -> the ruler's tape (R.load_coin), cached per process.  Call check_seals() before the first read."""
    out = {}
    for s in symbols(group):
        if s not in _TAPES:
            _TAPES[s] = R.load_coin(snapshot_of(s), s)
        out[s] = _TAPES[s]
    return out


# ═════════════════════════════════════════════════════════ the wishes
def sweep_events(d) -> dict:
    """N -> the swing-failure event of N at each bar: +1 `up` alone, -1 `down` alone, 0 when both or neither.
    LOW/HIGH = the lowest low / highest high of bars t-N … t-1; none for the first N bars."""
    lo, hi, c = d["low"], d["high"], d["close"]
    out = {}
    for n in SWEEP_N:
        LOW = lo.rolling(n).min().shift(1)
        HIGH = hi.rolling(n).max().shift(1)
        up = ((lo < LOW) & (c > LOW)).to_numpy()
        down = ((hi > HIGH) & (c < HIGH)).to_numpy()
        out[n] = np.where(up & ~down, 1.0, np.where(down & ~up, -1.0, 0.0))
    return out


def sweep_wish(d, events: dict | None = None) -> np.ndarray:
    ev = events or sweep_events(d)
    six = [R.hold(ev[n], h) for n in SWEEP_N for h in SWEEP_H]
    return np.mean(six, axis=0)


_WISH = {}


def wishes(d) -> dict:
    """The seven wishes of B1 on one tape, each known at the bar's close.  Cached by the tape's symbol when it has one."""
    key = (d.attrs.get("sym"), len(d), id(d))
    if key in _WISH:
        return _WISH[key]
    out = {
        "TIDE": np.nan_to_num(R.trend_base(d), nan=0.0),
        "BREAK": R.hold(R.break_events(d, 20), 18),
        "SWEEP": sweep_wish(d),
        "BOX-WICK": BX.run(d, "WICK")["sig"],
        "BOX-DEVIATION": BX.run(d, "DEVIATION")["sig"],
        "BOX-EDGE": BX.run(d, "EDGE")["sig"],
        "SPRING-LONG-20": R.hold(np.where(R.spring_events(d, 20) > 0, 1.0, 0.0), 18),
    }
    _WISH[key] = out
    return out


# ═════════════════════════════════════════════════════════ the trade rule
def returns(close) -> np.ndarray:
    c = np.asarray(close, float)
    r = np.full(len(c), np.nan)
    r[1:] = c[1:] / c[:-1] - 1
    return r


def volatility(close) -> np.ndarray:
    """The ruler's own volatility: the series r under ewm(span=180, min_periods=30).std()."""
    return pd.Series(np.asarray(close, float)).pct_change().ewm(span=180, min_periods=30).std().to_numpy()


def runs(wish, warm: int) -> list:
    """The trade rule.  x = the sign of the wish.  A RUN = a longest stretch a … b of one non-zero x.
    A run is a trade when a >= warm.  e = b + 1; if b is the last bar the trade is open and e = b;
    a run that is the last bar alone is dropped.  Returns [(a, b, e, is_open)], in order."""
    x = np.sign(np.nan_to_num(np.asarray(wish, float)))
    n = len(x)
    if n == 0:
        return []
    prev = np.concatenate([[0.0], x[:-1]])
    nxt = np.concatenate([x[1:], [0.0]])
    starts = np.flatnonzero((x != 0) & (x != prev))
    ends = np.flatnonzero((x != 0) & (x != nxt))
    out = []
    for a, b in zip(starts.tolist(), ends.tolist()):
        if a < warm:
            continue
        if b == n - 1:
            if a == b:
                continue
            out.append((a, b, b, True))
        else:
            out.append((a, b, b + 1, False))
    return out


def trades(d, wish, warm: int) -> list:
    """Every trade of one wish on one tape, with its figures (fractions: multiply by 100 for per cent).
    d needs the columns open_time, high, low, close."""
    c = d["close"].to_numpy(float)
    hi = d["high"].to_numpy(float)
    lo = d["low"].to_numpy(float)
    ot = d["open_time"].to_numpy(np.int64)
    w = np.nan_to_num(np.asarray(wish, float))
    r = returns(c)
    vol = volatility(c)
    out = []
    for a, b, e, is_open in runs(w, warm):
        side = int(np.sign(w[a]))
        move = side * (c[e] / c[a] - 1)
        weighted = float(np.sum(w[a:e] * r[a + 1:e + 1]))            # j = a … e-1 of wish[j] × r[j+1]
        x = lo[a + 1:e + 1].min() if side > 0 else hi[a + 1:e + 1].max()
        worst = min(0.0, side * (x / c[a] - 1))
        v = vol[a]
        out.append({"a": a, "b": b, "e": e, "open": is_open, "side": side, "bars": e - a,
                    "entry_bell_ms": int(ot[a]) + MS_4H, "exit_ms": int(ot[e]) + MS_4H,
                    "entry": float(c[a]), "exit": float(c[e]), "move": float(move), "weighted": weighted,
                    "worst": float(worst), "swings": float(move / (v * np.sqrt(18))) if np.isfinite(v) and v > 0 else float("nan")})
    return out


# ═════════════════════════════════════════════════════════ the boxes (this tier's own)
Box = namedtuple("Box", "birth bottom top death")          # death = the bar where the counter reaches 3, or None


def boxes(d, bounds: str = "wicks") -> list:
    """The first box is born at bar 55; a box born at bar i has the lowest low and the highest high of bars
    i-55 … i-1; from its birth bar on a counter counts consecutive closes outside it (either side; a close
    inside sets it to 0); the box dies at the bar where the counter reaches 3; the next is born the bar after.
    bounds="closes" draws bottom and top from closes instead (F-15-5's red leg only)."""
    c = d["close"].to_numpy(float)
    lo = d["low"].to_numpy(float) if bounds == "wicks" else c
    hi = d["high"].to_numpy(float) if bounds == "wicks" else c
    n = len(c)
    out, i = [], BOX_LOOK
    while i < n:
        bottom, top = float(lo[i - BOX_LOOK:i].min()), float(hi[i - BOX_LOOK:i].max())
        outside = (c[i:] > top) | (c[i:] < bottom)
        three = outside[2:] & outside[1:-1] & outside[:-2]            # three closes outside in a row, ending at k+2
        death = i + 2 + int(np.argmax(three)) if three.any() else None
        out.append(Box(i, bottom, top, death))
        if death is None:
            break
        i = death + 1
    return out


def box_at(bxs: list, bar: int):
    """The box alive at a bar (birth <= bar, and not yet dead or dying exactly there), or None."""
    for bx in bxs:
        if bx.birth <= bar and (bx.death is None or bar <= bx.death):
            return bx
    return None


def established(d, bxs: list | None = None) -> np.ndarray:
    """True on a bar when its box is 55 bars old or more and does not die there."""
    est = np.zeros(len(d), bool)
    for bx in (boxes(d) if bxs is None else bxs):
        end = len(d) if bx.death is None else bx.death
        est[bx.birth + BOX_LOOK:end] = True
    return est


# ═════════════════════════════════════════════════════════ B2 · the event bars
def iso(ms) -> str:
    return pd.Timestamp(int(ms), unit="ms").strftime("%Y-%m-%dT%H:%M:%SZ")


def event_bars(d, warm: int = WARM) -> pd.DataFrame:
    """Every bar t >= warm on which at least one look-back has a non-zero event.
    side = the sign of the sum of the three events (0 = they cancel: NO SIDE); month_up = close[t] > close[t-180];
    move18 = side × (close[t+18]/close[t] − 1) as a fraction, NaN with fewer than 18 bars after or with no side."""
    ev = sweep_events(d)
    c = d["close"].to_numpy(float)
    ot = d["open_time"].to_numpy(np.int64)
    n = len(c)
    e = np.stack([ev[k] for k in SWEEP_N], axis=1)
    t = np.flatnonzero((e != 0).any(axis=1) & (np.arange(n) >= warm))
    side = np.sign(e[t].sum(axis=1)).astype(int)
    up = np.zeros(len(t), bool)
    ok = t >= 180
    up[ok] = c[t[ok]] > c[t[ok] - 180]
    mv = np.full(len(t), np.nan)
    has = (t + 18 <= n - 1) & (side != 0)
    mv[has] = side[has] * (c[t[has] + 18] / c[t[has]] - 1)
    return pd.DataFrame({"bar": t, "open_ms": ot[t], "e20": e[t, 0].astype(int), "e55": e[t, 1].astype(int),
                         "e120": e[t, 2].astype(int), "side": side, "month_up": up.astype(int), "move18": mv,
                         "has18": (t + 18 <= n - 1).astype(int)})


# ═════════════════════════════════════════════════════════ the ledger
LEDGER_COLUMNS = ("setup", "coin", "symbol", "group", "group3", "side", "bar_a", "bar_b", "bar_e", "entry_bell_ms",
                  "entry_bell", "exit_ms", "exit_time", "entry", "exit", "open", "bars", "move_pct", "weighted_pct",
                  "worst_pct", "swings", "events_inside", "same_bell", "box_birth", "box_bottom", "box_top", "box_age",
                  "box_death", "ended_by_death")


def coin_ledger(symbol: str, d=None, w: dict | None = None) -> pd.DataFrame:
    """Every trade of the seven setups on one tape (same_bell left 0: it needs all 47)."""
    d = tapes("ALL47")[symbol] if d is None else d
    w = wishes(d) if w is None else w
    brk_ev = R.break_events(d, 20) != 0
    sw = sweep_events(d)
    sw_any = (sw[20] != 0) | (sw[55] != 0) | (sw[120] != 0)
    bxs = boxes(d)
    rows = []
    for setup in SETUPS:
        wish = w[setup]
        for t in trades(d, wish, warmup(setup)):
            a, b, e = t["a"], t["b"], t["e"]
            ev = ""
            if setup == "BREAK":
                ev = int(brk_ev[a:b + 1].sum())
            elif setup == "SWEEP":
                ev = int(sw_any[a:b + 1].sum())
            bb = bt = bage = bbirth = bdeath = ended = ""
            if setup in BOX_KIND:
                bx = box_at(bxs, a)
                if bx is None:
                    raise SystemExit(f"HALT: {symbol} {setup} trade at bar {a} has no box alive")
                bbirth, bb, bt, bage = bx.birth, bx.bottom, bx.top, a - bx.birth
                bdeath = "" if bx.death is None else bx.death
                if not t["open"]:
                    opposite = np.sign(wish[e]) == -t["side"]
                    ended = int((not opposite) and bx.death is not None and bx.death <= e)
            rows.append((setup, short_name(symbol), symbol, group2(symbol), group3(symbol), t["side"], a, b, e,
                         t["entry_bell_ms"], iso(t["entry_bell_ms"]), t["exit_ms"], iso(t["exit_ms"]), t["entry"],
                         t["exit"], int(t["open"]), t["bars"], 100 * t["move"], 100 * t["weighted"], 100 * t["worst"],
                         t["swings"], ev, 0, bbirth, bb, bt, bage, bdeath, ended))
    return pd.DataFrame(rows, columns=list(LEDGER_COLUMNS))


def build_ledger() -> pd.DataFrame:
    """The whole ledger: setups in SETUPS order, coins in symbols('ALL47') order, trades by bar a; same bell filled."""
    T = tapes("ALL47")
    per = {s: coin_ledger(s, d) for s, d in T.items()}
    L = pd.concat([per[s][per[s].setup == k] for k in SETUPS for s in T], ignore_index=True)
    L["same_bell"] = L.groupby(["setup", "entry_bell_ms"])["symbol"].transform("count").astype(int)
    return L


def _g(v, digits: int) -> str:
    if isinstance(v, str):
        return v
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    if v is None or not np.isfinite(v):
        return ""
    return f"%.{digits}g" % float(v)


FLOAT_DIGITS = {"entry": 15, "exit": 15, "box_bottom": 15, "box_top": 15, "move_pct": 12, "weighted_pct": 12,
                "worst_pct": 12, "swings": 12, "move18_pct": 12}


def write_csv(df: pd.DataFrame, path: Path) -> str:
    """Deterministic CSV (I6): fixed column order, '\\n' ends, floats as %.12g (prices %.15g).  Returns its sha256."""
    cols = list(df.columns)
    lines = [",".join(cols)]
    arrs = [df[c].tolist() for c in cols]
    digs = [FLOAT_DIGITS.get(c, 12) for c in cols]
    for i in range(len(df)):
        lines.append(",".join(_g(arrs[j][i], digs[j]) for j in range(len(cols))))
    txt = "\n".join(lines) + "\n"
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(txt.encode("utf-8"))
    return hashlib.sha256(txt.encode("utf-8")).hexdigest()


def _when(df: pd.DataFrame, col: str) -> pd.DataFrame:
    ts = pd.to_datetime(df[col], unit="ms", utc=True)
    df["year"], df["weekday"], df["hour"] = ts.dt.year, ts.dt.weekday, ts.dt.hour       # weekday: Monday 0 … Sunday 6
    df["date"] = ts.dt.strftime("%Y-%m-%d")
    return df


def read_ledger(path: Path | None = None) -> pd.DataFrame:
    """LEDGER_TC15.csv as written, plus year / weekday (Mon 0 … Sun 6) / hour / date of the entry bell (UTC)."""
    df = pd.read_csv(path or LEDGER, dtype={"group": str, "coin": str, "symbol": str})
    return _when(df, "entry_bell_ms")


def read_events(path: Path | None = None) -> pd.DataFrame:
    """SWEEP_EVENTS_TC15.csv as written, plus year / weekday / hour / date of the bar's OPEN (UTC)."""
    df = pd.read_csv(path or EVENTS, dtype={"group": str, "coin": str, "symbol": str, "swept": str})
    return _when(df, "open_ms")


# ═════════════════════════════════════════════════════════ comparison rows
def row(what: str, target, tolerance, mine, notes: str = "") -> dict:
    """One row of a part: figures in the cell's order.  tolerance: "exact" or a number, per figure.
    SAME = every figure inside its tolerance (exact = equal; ±x = |mine − target| <= x + 1e-9); text compares as text."""
    target, tolerance, mine = list(target), list(tolerance), list(mine)
    if not (len(target) == len(tolerance) == len(mine)):
        raise ValueError(f"{what}: {len(target)} targets, {len(tolerance)} tolerances, {len(mine)} figures")
    diff, same = [], True
    for t, tol, m in zip(target, tolerance, mine):
        if isinstance(m, (np.integer,)):
            m = int(m)
        if isinstance(t, str) or isinstance(m, str) or m is None:
            diff.append(None)
            same &= (str(t) == str(m))
            continue
        m = float(m) if not isinstance(m, int) else m
        if isinstance(m, float) and not np.isfinite(m):
            diff.append(None)
            same = False
            continue
        dd = m - t
        diff.append(dd)
        same &= (dd == 0) if tol == "exact" else (abs(dd) <= float(tol) + 1e-9)
    clean = [int(m) if isinstance(m, (int, np.integer)) else (m if isinstance(m, str) or m is None else float(m)) for m in mine]
    return {"what": what, "target": target, "tolerance": tolerance, "mine": clean, "difference": diff,
            "verdict": "SAME" if same else "DIFFERS", "notes": notes}


def write_part(stage: str, rows: dict, readings: list, **extra) -> str:
    """research_outputs/tierc15/parts/<stage>.json, canonical (the ruler's dump: sorted keys).  Returns its sha256."""
    obj = {"rows": rows, "readings": list(readings)}
    obj.update(extra)
    return R.dump(obj, PARTS / f"{stage}.json")
