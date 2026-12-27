#!/usr/bin/env python
"""TIER-C15 · Part D5 · THE FORWARD JUDGE — frozen on 2026-12-27; its sha256 is in DECLARED_TC15.json.

Contract: exchange/queue/2026-12-26_TC15_APOLLO.md (D4 "The test, declared", D5, I9, F-15-8).

THE TEST.  The Record found that a BREAK trade entered at a bell on a Sunday (UTC) is worth 0.43 swings less
than one entered on another day.  Whether that gap persists is judged ONCE, on bars that did not exist when
this file was written: BREAK's closed trades (B1's rule, plain BREAK) on the 47 coins, entered at or after
THE STARTING BELL 2026-12-28 00:00 UTC.

WHAT THE JUDGE DOES, in order
  1. THE DECLARATION.  It reads the declaration and the sidecar that holds the declaration's sha256, and refuses
     (REFUSED, nothing written) when: the declaration's sha256 is not the sidecar's (or not --expect-sha256, when
     given); the declaration is not, byte for byte, the one THIS program writes from its own constants and from
     the sha256 it finds now of itself, of scripts/tierc15_lib.py, of the ruler and of the other programs it
     imports.  So a changed threshold, a changed judge, a changed library or a changed ruler is each refused,
     and the difference is named.
  2. ONE LOOK.  If the latch file or the verdict file exists it refuses: the test has been judged.
  3. THE TAPES.  The tape of a symbol is <snapshot>/klines/<symbol>_4h.parquet.  The home five (the first five
     symbols) are read in --home and the other 42 in --others, when those are given; a symbol not placed so
     must lie in exactly one of --snapshots; --tape SYMBOL=path names one file outright.  The judge writes
     each file's sha256 into its answer and uses the tape from its first bar to its own last bar.  Sealing the snapshots and checking the seals is
     the gate of the contract that runs the judge; a snapshot holds closed bars only.
  4. THE SAMPLE.  wish = R.hold(R.break_events(tape, 20), 18); trades = tierc15_lib.trades(tape, wish, 600).
     A trade is in the sample when its entry bell (the close of its bar a) is at or after the starting bell and
     it is closed.  A trade still open at its tape's end is not counted — except on a tape whose last bar is
     more than 42 bars before the latest last bar of the 47 (a market that stopped trading): there it counts as
     closed at that tape's last close, and the answer names the coin.  Sunday = the entry bell's UTC weekday.
  5. DUE?  Due when sixty Sunday trades are in the sample, or when the latest last bar of the 47 closes on or
     after 2027-12-28 00:00 UTC.  Not due: the answer is NOT DUE with the two counts and NO result — no mean,
     no gap, no chance is computed.
  6. THE VERDICT, once.  gap = mean swings of the Sunday trades − mean swings of the others.  chance = SC8's,
     on the sample: the distinct UTC dates of the entry bells; each of 10,000 draws (numpy default_rng(20261226),
     one permutation of the dates per draw, the first k taken) takes without replacement as many dates as there
     are distinct Sunday dates; statistic = mean swings of the trades of the drawn dates − mean of the rest;
     chance = the share of draws at or below the real gap.
         fewer than thirty Sunday trades (possible only at the last date)        TOO FEW
         gap <= −0.21 and chance <= 0.10                                          CONFIRMED
         gap > −0.10                                                              REFUTED
         otherwise                                                                UNDECIDED
     Every word closes the test.  The latch is written first (exclusive create; it holds the verdict's sha256),
     then the verdict file.

USE
  tierc15_forward.py judge [--home <dir>] [--others <dir>] [--snapshots <dir> …] [--tape SYMBOL=<file> …]
                           [--answer <file>]
                           [--declaration <file>] [--sidecar <file>] [--verdict <file>] [--latch <file>]
                           [--expect-sha256 <the declaration's sha256, from the published commit>]
  tierc15_forward.py declare [--declaration <file>] [--sidecar <file>]     (2026-12-27, before 18:00 UTC; once)
  exit codes: 0 NOT DUE or JUDGED · 2 REFUSED (declaration, programs, tapes) · 3 REFUSED (already judged)

A later contract: seal the snapshots and check the seals in its own gate; set TC15_OPENLOG to a log of its own
(scripts/tierc15_audit.py, imported first by this program and by the library, appends every opened path to
research_outputs/tierc15/OPENED_PATHS_D.txt otherwise); verify the four fingerprints against the commit that
published the declaration (see `HOW_TO_VERIFY` below) and pass the declaration's as --expect-sha256.

Nothing here reads a clock but `declare`, which only refuses a declaration written at or after 18:00 UTC of
2026-12-27 (the starting bell would then be another).  No answer holds a wall-clock time or an absolute path.
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R  # noqa: E402
import tierc15_lib as L  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc15"
DECLARATION = OUT / "DECLARED_TC15.json"
SIDECAR = OUT / "DECLARED_TC15.sha256"
VERDICT = OUT / "FORWARD_VERDICT.json"
LATCH = OUT / "FORWARD.latch"

# ═════════════════════════════════════════════════════════ the rule's constants (each is in the declaration)
MS_4H = 14_400_000
START_BELL_MS = 1_798_416_000_000            # 2026-12-28T00:00:00Z
LAST_DATE_MS = 1_829_952_000_000             # 2027-12-28T00:00:00Z
DECLARE_BEFORE_MS = 1_798_394_400_000        # 2026-12-27T18:00:00Z
GAP_CONFIRMED = -0.21                        # at or below: CONFIRMED (with the chance)
CHANCE_CONFIRMED = 0.10                      # at or below
GAP_REFUTED = -0.10                          # above: REFUTED
SUNDAYS_TO_JUDGE = 60
SUNDAYS_TOO_FEW = 30                         # fewer than this at the last date: TOO FEW
CHANCE_DRAWS = 10_000
CHANCE_SEED = 20261226
STOPPED_BARS = 42                            # a tape ending MORE than this many bars before the latest has stopped
BREAK_N, BREAK_HOLD, BREAK_WARM = 20, 18, 600
SUNDAY = 6                                   # pandas weekday: Monday 0 … Sunday 6

SYMBOLS = (
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "NEARUSDT", "ZECUSDT",
    "ENAUSDT", "PUMPUSDT", "HYPEUSDT", "MNTUSDT_BYBIT", "SUIUSDT", "LTCUSDT", "XMRUSDT", "BNBUSDT", "UNIUSDT",
    "1000PEPEUSDT", "DOGEUSDT", "1000BONKUSDT",
    "1000FLOKIUSDT", "1000SATSUSDT", "1000SHIBUSDT", "AAVEUSDT", "ADAUSDT", "APEUSDT", "APTUSDT", "ARBUSDT",
    "AVAXUSDT", "BCHUSDT", "CRVUSDT", "DOTUSDT", "ENSUSDT", "ETCUSDT", "FETUSDT", "FILUSDT", "GALAUSDT",
    "HBARUSDT", "INJUSDT", "LINKUSDT", "OPUSDT", "ORDIUSDT", "PEOPLEUSDT", "SEIUSDT", "STXUSDT", "TIAUSDT",
    "TRBUSDT", "WLDUSDT", "XLMUSDT", "XRPUSDT",
)

# the programs whose sha256 the declaration holds: this judge, the library, the ruler — and what they import
PROGRAMS = (
    "scripts/tierc15_forward.py",
    "scripts/tierc15_lib.py",
    "scripts/tierc13_ruler.py",
    "scripts/tierc15_audit.py",
    "scripts/tierc13_seals.py",
    "research_outputs/tierc15/engine_2635bf0/setups/_box.py",
)

RULE_IN_WORDS = (
    "THE QUESTION: the Record's SC8 found, in hindsight, that a BREAK trade entered at a bell on a Sunday (UTC) is "
    "worth 0.43 swings less than one entered on another day. Does the gap persist on bars that did not exist "
    "when this was declared?",
    "THE STARTING BELL is 2026-12-28 00:00 UTC. This declaration was written on 2026-12-27 before 18:00 UTC; no "
    "bar that closes after 2026-12-25 20:00 UTC is in any snapshot its contract read.",
    "THE SAMPLE: BREAK's closed trades (TIER-C15 B1's trade rule on the wish R.hold(R.break_events(tape, 20), 18), "
    "warm-up 600 bars, plain BREAK) on the 47 coins named here, whose entry bell (the close of the trade's first "
    "bar) is at or after the starting bell. Each tape is used from its first bar to its own last bar.",
    "OPEN TRADES: a trade still open at its tape's end is not counted, except on a tape whose last bar is more "
    "than 42 bars before the latest last bar of the 47 (a market that stopped trading): there it counts as closed "
    "at that tape's last close, and the answer names the coin.",
    "THE MEASURE: the gap = the mean swings of the trades whose entry bell falls on a Sunday (UTC) minus the mean "
    "swings of the others. swings = the trade's move divided by (the ruler's volatility at the entry bar times "
    "the square root of 18).",
    "JUDGED ONCE: on the first snapshots in which sixty such Sunday trades are closed, or the first whose last "
    "bar (the latest of the 47) closes on or after 2027-12-28 00:00 UTC, whichever comes first. Before that the "
    "judge answers NOT DUE with the two counts and no result.",
    "THE CHANCE (SC8's, on the sample): take the distinct UTC dates of the entry bells; each of 10,000 draws "
    "(numpy default_rng(20261226); one permutation of the dates per draw, its first k taken) takes without "
    "replacement as many dates as there are distinct Sunday dates; the statistic is the mean swings of the trades "
    "entered on the drawn dates minus the mean of the rest; the chance is the share of draws at or below the gap.",
    "THE VERDICT: CONFIRMED if the gap is at or below -0.21 (half the Record's) AND the chance is at or below "
    "0.10; REFUTED if the gap is above -0.10; otherwise UNDECIDED, and closed all the same; with fewer than "
    "thirty Sunday trades at the last date, TOO FEW, closed.",
    "WHAT FOLLOWS: on CONFIRMED the reviewer may propose a paper variant of BREAK without Sunday entries; nothing "
    "follows by itself. The judge refuses a second judgment (its latch) and any declaration but this one.",
)

HOW_TO_VERIFY = (
    "The declaration holds the judge's sha256, so the judge cannot hold the declaration's: the declaration's "
    "sha256 is in the sidecar research_outputs/tierc15/DECLARED_TC15.sha256, written in the same act.",
    "The judge does not trust the sidecar alone: it writes the declaration again from its own constants and from "
    "the sha256 it finds now of the programs listed, and refuses unless the file is that text byte for byte.",
    "The date-stamp is the public commit that first holds both files. A later contract's gate takes that commit "
    "<c> and asserts, for scripts/tierc15_forward.py, scripts/tierc15_lib.py, scripts/tierc13_ruler.py and "
    "research_outputs/tierc15/DECLARED_TC15.json alike: `git show <c>:<path> | shasum -a 256` equals `shasum -a "
    "256 <path>`; that the first three are the values under programs_sha256 here; that the fourth is the "
    "sidecar's; and that the commit's date is before the starting bell. It then passes the declaration's sha256 "
    "to the judge as --expect-sha256.",
)


# ═════════════════════════════════════════════════════════ small things
def sha_file(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def iso(ms) -> str:
    return pd.Timestamp(int(ms), unit="ms").strftime("%Y-%m-%dT%H:%M:%SZ")


def canonical(obj) -> bytes:
    """Sorted keys, indent 1, '\\n' at the end; a float that is not finite is null (the ruler's dump, in memory)."""
    def clean(o):
        if isinstance(o, dict):
            return {str(k): clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [clean(v) for v in o]
        if isinstance(o, (np.bool_, bool)):
            return bool(o)
        if isinstance(o, np.integer):
            return int(o)
        if isinstance(o, (np.floating, float)):
            return None if not np.isfinite(o) else float(o)
        return o
    return (json.dumps(clean(obj), indent=1, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


class Refused(Exception):
    """An expected refusal: the judge answers REFUSED and writes nothing."""
    def __init__(self, why: str, code: int = 2):
        super().__init__(why)
        self.why, self.code = why, code


# ═════════════════════════════════════════════════════════ the declaration
def programs_sha256() -> dict:
    return {p: sha_file(ROOT / p) for p in PROGRAMS}


def declaration_object() -> dict:
    """The declaration, from this program's constants and the programs as they are on disk now."""
    return {
        "name": "DECLARED_TC15 — the one forward test of TIER-C15 (sunday)",
        "contract": "exchange/queue/2026-12-26_TC15_APOLLO.md, Part D4 (The test, declared) and D5",
        "declared": "2026-12-27, before 18:00 UTC; the public commit that first holds this file is the date-stamp",
        "rule_in_words": list(RULE_IN_WORDS),
        "starting_bell": iso(START_BELL_MS),
        "starting_bell_ms": START_BELL_MS,
        "thresholds": {
            "confirmed_gap_at_or_below": GAP_CONFIRMED,
            "confirmed_chance_at_or_below": CHANCE_CONFIRMED,
            "refuted_gap_above": GAP_REFUTED,
            "sunday_trades_closed_to_judge": SUNDAYS_TO_JUDGE,
            "too_few_sunday_trades_below": SUNDAYS_TOO_FEW,
            "chance_draws": CHANCE_DRAWS,
            "chance_seed": CHANCE_SEED,
            "last_date": iso(LAST_DATE_MS),
            "last_date_ms": LAST_DATE_MS,
            "stopped_tape_more_than_bars": STOPPED_BARS,
        },
        "sample": {
            "setup": "BREAK (plain)",
            "wish": f"R.hold(R.break_events(tape, {BREAK_N}), {BREAK_HOLD})",
            "trade_rule": "scripts/tierc15_lib.py: trades(tape, wish, warm-up)",
            "warm_up_bars": BREAK_WARM,
            "bar": "4h",
            "sunday": "the UTC weekday of the entry bell = the close time of the trade's first bar",
            "tape_file": "<snapshot>/klines/<symbol>_4h.parquet",
        },
        "symbols": list(SYMBOLS),
        "symbols_count": len(SYMBOLS),
        "programs_sha256": programs_sha256(),
        "judge": "scripts/tierc15_forward.py",
        "sidecar": "research_outputs/tierc15/DECLARED_TC15.sha256",
        "verdict_default": "research_outputs/tierc15/FORWARD_VERDICT.json",
        "latch_default": "research_outputs/tierc15/FORWARD.latch",
        "how_to_verify": list(HOW_TO_VERIFY),
    }


def declaration_bytes() -> bytes:
    return canonical(declaration_object())


def _differences(a, b, at="") -> list:
    """Where two parsed JSON values differ, as paths."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{at}/{k}")
            else:
                out += _differences(a[k], b[k], f"{at}/{k}")
        return out
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += _differences(x, y, f"{at}[{i}]")
        return out
    return [] if (a == b and type(a) is type(b)) else [at or "/"]


def check_declaration(declaration, sidecar, expect_sha256=None) -> str:
    """The declaration's sha256, or Refused."""
    declaration, sidecar = Path(declaration), Path(sidecar)
    if not declaration.is_file():
        raise Refused(f"no declaration at {declaration.name}")
    if not sidecar.is_file():
        raise Refused(f"no sidecar at {sidecar.name}: the declaration's recorded sha256 is missing")
    raw = declaration.read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    words = sidecar.read_text(encoding="utf-8").split()
    recorded = words[0] if words else ""
    if got != recorded:
        raise Refused(f"the declaration's sha256 is {got}, not the one recorded ({recorded or 'nothing'})")
    if expect_sha256 is not None and got != expect_sha256:
        raise Refused(f"the declaration's sha256 is {got}, not the one expected ({expect_sha256})")
    mine = declaration_bytes()
    if raw != mine:
        try:
            diff = _differences(json.loads(raw.decode("utf-8")), json.loads(mine.decode("utf-8")))
        except Exception:
            diff = ["not JSON"]
        raise Refused("the declaration is not the one this judge and these programs make: "
                      + (", ".join(diff[:12]) if diff else "the bytes differ, the values do not"))
    return got


def declare(declaration=DECLARATION, sidecar=SIDECAR, now_ms=None) -> dict:
    """Write the declaration and its sidecar, once, before 2026-12-27 18:00 UTC."""
    declaration, sidecar = Path(declaration), Path(sidecar)
    now_ms = int(time.time() * 1000) if now_ms is None else int(now_ms)
    if now_ms >= DECLARE_BEFORE_MS:
        raise Refused("it is 2026-12-27 18:00 UTC or later: the starting bell of this judge no longer holds")
    if declaration.exists() or sidecar.exists():
        raise Refused("a declaration or its sidecar is already written")
    raw = declaration_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    declaration.parent.mkdir(parents=True, exist_ok=True)
    with open(declaration, "xb") as f:
        f.write(raw)
    with open(sidecar, "x", encoding="utf-8") as f:
        f.write(f"{sha}  {declaration.name}\n")
    return {"status": "DECLARED", "declaration_sha256": sha, "programs_sha256": programs_sha256()}


# ═════════════════════════════════════════════════════════ the tapes
def find_tapes(snapshots=(), tapes=None, home=None, others=None) -> dict:
    """symbol -> the one file that holds its 4h tape.  --tape names win; then --home for the home five and
    --others for the 42; else exactly one of --snapshots must hold it."""
    tapes = dict(tapes or {})
    unknown = sorted(set(tapes) - set(SYMBOLS))
    if unknown:
        raise Refused(f"--tape names a symbol that is not one of the 47: {', '.join(unknown)}")
    out, missing, twice = {}, [], []
    for s in SYMBOLS:
        if s in tapes:
            p = Path(tapes[s])
            if not p.is_file():
                missing.append(s)
            out[s] = p
            continue
        place = home if s in SYMBOLS[:5] else others
        held = [Path(d) / "klines" / f"{s}_4h.parquet" for d in ([place] if place is not None else snapshots)]
        held = [p for p in held if p.is_file()]
        if not held:
            missing.append(s)
        elif len(held) > 1:
            twice.append(s)
        else:
            out[s] = held[0]
    if missing:
        raise Refused(f"no tape for {len(missing)} of the 47: {', '.join(missing)}")
    if twice:
        raise Refused(f"more than one snapshot holds the tape of: {', '.join(twice)} (name it with --tape)")
    return out


def load_tape(path, symbol: str) -> pd.DataFrame:
    """The 4h tape as the ruler reads it (sorted by open time; no missing or off-grid bar), without the funding."""
    k = pd.read_parquet(path)
    need = ("open_time", "high", "low", "close")
    if any(c not in k.columns for c in need):
        raise Refused(f"{symbol}: the tape lacks one of {', '.join(need)}")
    k = k.sort_values("open_time").reset_index(drop=True)
    ot = k["open_time"].to_numpy(np.int64)
    if len(ot) < 2 or (np.diff(ot) != MS_4H).any() or (ot % MS_4H).any():
        raise Refused(f"{symbol}: a missing, repeated or off-grid 4h bar in its tape")
    k.attrs["sym"] = symbol
    return k


def tape_label(path) -> str:
    """<snapshot>/klines/<file> — never an absolute path."""
    p = Path(path)
    return "/".join(p.parts[-3:]) if len(p.parts) >= 3 else p.name


def break_trades(d: pd.DataFrame) -> list:
    """Every BREAK trade of one tape by B1's rule (the library's), open ones included."""
    wish = R.hold(R.break_events(d, BREAK_N), BREAK_HOLD)
    return L.trades(d, wish, BREAK_WARM)


# ═════════════════════════════════════════════════════════ the sample
def sample(files: dict) -> dict:
    """Read the 47 tapes; return the tapes' table and the trades of the sample (counted or not)."""
    table, per = {}, {}
    for s in SYMBOLS:
        sha = sha_file(files[s])
        d = load_tape(files[s], s)
        ot = d["open_time"].to_numpy(np.int64)
        table[s] = {"file": tape_label(files[s]), "sha256": sha, "bars": int(len(d)),
                    "first_bar_opens": iso(ot[0]), "last_bar_opens": iso(ot[-1]),
                    "last_bar_closes": iso(ot[-1] + MS_4H), "last_bar_closes_ms": int(ot[-1] + MS_4H)}
        per[s] = (d, break_trades(d))
    latest = max(t["last_bar_closes_ms"] for t in table.values())
    rows, stopped, open_not_counted = [], [], []
    for s in SYMBOLS:
        d, trs = per[s]
        behind = int((latest - table[s]["last_bar_closes_ms"]) // MS_4H)
        has_stopped = behind > STOPPED_BARS
        table[s]["bars_behind_the_latest"] = behind
        table[s]["stopped"] = bool(has_stopped)
        table[s]["warm_up_ends_at_bell"] = iso(int(d["open_time"].iloc[min(BREAK_WARM, len(d) - 1)]) + MS_4H) \
            if len(d) > BREAK_WARM else None
        n_sun = n_oth = 0
        for t in trs:
            if t["entry_bell_ms"] < START_BELL_MS:
                continue
            sunday = int(pd.Timestamp(t["entry_bell_ms"], unit="ms").weekday() == SUNDAY)
            if t["open"] and not has_stopped:
                open_not_counted.append({"symbol": s, "entry_bell": iso(t["entry_bell_ms"]), "sunday": sunday})
                continue
            rows.append({"symbol": s, "entry_bell_ms": int(t["entry_bell_ms"]), "entry_bell": iso(t["entry_bell_ms"]),
                         "date": pd.Timestamp(t["entry_bell_ms"], unit="ms").strftime("%Y-%m-%d"),
                         "exit_ms": int(t["exit_ms"]), "exit_time": iso(t["exit_ms"]), "sunday": sunday,
                         "bars": int(t["bars"]), "entry": t["entry"], "exit": t["exit"],
                         "move_pct": 100 * t["move"], "swings": t["swings"],
                         "counted_open_on_a_stopped_tape": int(bool(t["open"]))})
            n_sun += sunday
            n_oth += 1 - sunday
        table[s]["sunday_trades_closed"] = n_sun
        table[s]["other_trades_closed"] = n_oth
        if has_stopped:
            stopped.append({"symbol": s, "last_bar_closes": table[s]["last_bar_closes"], "bars_behind_the_latest": behind,
                            "open_trades_counted_as_closed": int(sum(r["counted_open_on_a_stopped_tape"]
                                                                     for r in rows if r["symbol"] == s))})
    return {"tapes": table, "latest_ms": int(latest), "rows": rows, "stopped": stopped,
            "open_not_counted": open_not_counted}


# ═════════════════════════════════════════════════════════ the figures and the word
def chance_of(rows: list, draws: int = CHANCE_DRAWS, seed: int = CHANCE_SEED) -> dict:
    """SC8's chance on the sample — the rebuild's construction (tierc15_screens.sunday_chance), declared draws and seed."""
    df = pd.DataFrame({"date": [r["date"] for r in rows], "swings": [r["swings"] for r in rows]})
    g = df.groupby("date")["swings"].agg(["sum", "count"]).sort_index()
    wd = pd.to_datetime(g.index).weekday.to_numpy()
    s, n = g["sum"].to_numpy(float), g["count"].to_numpy(float)
    k, nd = int((wd == SUNDAY).sum()), len(g)
    out = {"dates": nd, "sunday_dates": k, "draws": draws, "seed": seed}
    if k == 0 or k == nd:
        out.update({"chance": None, "at_or_below": None, "why_none": "no Sunday date, or no other date"})
        return out
    S, N = s.sum(), n.sum()
    real = s[wd == SUNDAY].sum() / n[wd == SUNDAY].sum() - s[wd != SUNDAY].sum() / n[wd != SUNDAY].sum()
    rng = np.random.default_rng(seed)
    stat = np.empty(draws)
    for i in range(draws):
        pick = rng.permutation(nd)[:k]
        a, b = s[pick].sum(), n[pick].sum()
        stat[i] = a / b - (S - a) / (N - b)
    out.update({"real_gap": float(real), "at_or_below": int((stat <= real).sum()),
                "chance": float((stat <= real).mean()), "chance_strictly_below": float((stat < real).mean()),
                "draws_mean": float(stat.mean()), "draws_sd": float(stat.std())})
    return out


def word_of(n_sunday: int, gap, chance) -> str:
    """The declared rule.  gap or chance None = it cannot be computed (no trades on one side)."""
    if n_sunday < SUNDAYS_TOO_FEW:
        return "TOO FEW"
    if gap is None:
        return "UNDECIDED"
    if gap <= GAP_CONFIRMED and chance is not None and chance <= CHANCE_CONFIRMED:
        return "CONFIRMED"
    if gap > GAP_REFUTED:
        return "REFUTED"
    return "UNDECIDED"


def figures(rows: list) -> dict:
    """Every figure the rule uses, on a list of sample rows (trades whose swings is not a number are named and left out)."""
    bad = [r for r in rows if r["swings"] is None or not np.isfinite(r["swings"])]
    rows = [r for r in rows if not (r["swings"] is None or not np.isfinite(r["swings"]))]
    sun = np.array([r["swings"] for r in rows if r["sunday"]], float)
    oth = np.array([r["swings"] for r in rows if not r["sunday"]], float)
    ms = float(sun.mean()) if len(sun) else None
    mo = float(oth.mean()) if len(oth) else None
    gap = (ms - mo) if (ms is not None and mo is not None) else None
    ch = chance_of(rows) if rows else {"chance": None, "dates": 0, "sunday_dates": 0,
                                       "draws": CHANCE_DRAWS, "seed": CHANCE_SEED}
    win = lambda sel: (100.0 * float(np.mean([r["move_pct"] > 0 for r in sel])) if sel else None)  # noqa: E731
    return {"sunday_trades": int(len(sun)), "other_trades": int(len(oth)),
            "mean_swings_sunday": ms, "mean_swings_other": mo, "gap": gap, "chance": ch,
            "winners_pct_sunday": win([r for r in rows if r["sunday"]]),
            "winners_pct_other": win([r for r in rows if not r["sunday"]]),
            "trades_without_swings_left_out": [{"symbol": r["symbol"], "entry_bell": r["entry_bell"]} for r in bad],
            "word": word_of(int(len(sun)), gap, ch.get("chance"))}


def versions() -> dict:
    return {"python": ".".join(str(v) for v in sys.version_info[:3]), "numpy": np.__version__, "pandas": pd.__version__}


# ═════════════════════════════════════════════════════════ the judge
def judge(snapshots=(), tapes=None, declaration=DECLARATION, sidecar=SIDECAR, verdict=VERDICT, latch=LATCH,
          answer=None, expect_sha256=None, home=None, others=None) -> dict:
    """One call of the judge.  Returns its answer; a refusal is an answer too (status REFUSED), never a raise."""
    try:
        return _judge(snapshots, tapes, Path(declaration), Path(sidecar), Path(verdict), Path(latch), answer,
                      expect_sha256, home, others)
    except Refused as e:
        return {"status": "REFUSED", "why": e.why, "code": e.code,
                "line": f"REFUSED · {e.why} · nothing written"}


def _judge(snapshots, tapes, declaration, sidecar, verdict, latch, answer, expect_sha256, home, others) -> dict:
    decl_sha = check_declaration(declaration, sidecar, expect_sha256)
    if latch.exists() or verdict.exists():
        raise Refused(f"the forward test has been judged ({latch.name if latch.exists() else verdict.name} exists): "
                      "one look, no second judgment", code=3)
    sm = sample(find_tapes(snapshots, tapes, home, others))
    rows = sm["rows"]
    n_sun = int(sum(r["sunday"] for r in rows))
    n_oth = int(len(rows) - n_sun)
    by_sixty = n_sun >= SUNDAYS_TO_JUDGE
    by_date = sm["latest_ms"] >= LAST_DATE_MS
    base = {
        "test": "DECLARED_TC15 (sunday)",
        "declaration_sha256": decl_sha,
        "programs_sha256": programs_sha256(),
        "versions": versions(),
        "starting_bell": iso(START_BELL_MS),
        "latest_last_bar_closes": iso(sm["latest_ms"]),
        "tapes": sm["tapes"],
        "sunday_trades_closed": n_sun,
        "other_trades_closed": n_oth,
        "stopped_tapes": sm["stopped"],
        "open_trades_not_counted": len(sm["open_not_counted"]),
        "condition": {"sixty_sunday_trades_closed": bool(by_sixty), "last_date_reached": bool(by_date),
                      "sunday_trades_closed_to_judge": SUNDAYS_TO_JUDGE, "last_date": iso(LAST_DATE_MS)},
    }
    if not (by_sixty or by_date):
        out = dict(base)
        out["status"] = "NOT DUE"
        out["result"] = None
        out["line"] = (f"NOT DUE · Sunday trades closed: {n_sun} · other trades closed: {n_oth} · no result "
                       f"(due at {SUNDAYS_TO_JUDGE} Sunday trades closed, or when the last bar closes on or after "
                       f"{iso(LAST_DATE_MS)}; the latest last bar closes {iso(sm['latest_ms'])})")
        if answer is not None:
            Path(answer).parent.mkdir(parents=True, exist_ok=True)
            Path(answer).write_bytes(canonical(out))
        return out

    fg = figures(rows)
    # the other reading, beside (it decides nothing): the sample as it stood at the bell where the sixtieth
    # Sunday trade closed — the trades closed at or before that bell
    other = None
    if by_sixty:
        ex = sorted(r["exit_ms"] for r in rows if r["sunday"])
        cut = ex[SUNDAYS_TO_JUDGE - 1]
        early = figures([r for r in rows if r["exit_ms"] <= cut])
        other = {"reading": "the sample as it stood at the bell where the sixtieth Sunday trade closed "
                            "(trades closed at or before it); beside the verdict, it decides nothing",
                 "at_bell": iso(cut), **{k: early[k] for k in ("sunday_trades", "other_trades", "mean_swings_sunday",
                                                               "mean_swings_other", "gap", "chance", "word")}}
    out = dict(base)
    out.update({
        "status": "JUDGED",
        "due_by": ("SIXTY SUNDAY TRADES CLOSED" if by_sixty else "THE LAST DATE")
                  + (" AND THE LAST DATE" if by_sixty and by_date else ""),
        "verdict": fg["word"],
        "closed": True,
        "result": {k: fg[k] for k in ("sunday_trades", "other_trades", "mean_swings_sunday", "mean_swings_other",
                                      "gap", "chance", "winners_pct_sunday", "winners_pct_other",
                                      "trades_without_swings_left_out")},
        "thresholds": declaration_object()["thresholds"],
        "open_trades_not_counted_list": sm["open_not_counted"],
        "other_reading": other,
        "trades": rows,
    })
    gap_txt = "none" if fg["gap"] is None else f"{fg['gap']:.6f}"
    ch = fg["chance"].get("chance")
    out["line"] = (f"JUDGED · {fg['word']} · gap {gap_txt} · chance {'none' if ch is None else f'{ch:.4f}'} · "
                   f"Sunday trades closed: {n_sun} · other trades closed: {n_oth} · due by {out['due_by']} · closed")
    raw = canonical(out)
    vsha = hashlib.sha256(raw).hexdigest()
    latch.parent.mkdir(parents=True, exist_ok=True)
    verdict.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(str(latch), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    except FileExistsError:
        raise Refused("the forward test has been judged (the latch exists): one look, no second judgment", code=3)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(f"FORWARD TEST DECLARED_TC15 JUDGED ONCE\nverdict {fg['word']}\nverdict_sha256 {vsha}\n"
                f"declaration_sha256 {decl_sha}\nlatest_last_bar_closes {iso(sm['latest_ms'])}\n")
    with open(verdict, "xb") as f:
        f.write(raw)
    out["verdict_sha256"] = vsha
    return out


# ═════════════════════════════════════════════════════════ F-15-8 (the legs live beside, so this file stays frozen)
def fixture_8(say) -> bool:
    """F-15-8 ONE LOOK FORWARD — scripts/tierc15_forward_fixture.py holds the legs; a fixture that raises fails."""
    try:
        import tierc15_forward_fixture as F
        return bool(F.fixture_8(say))
    except Exception as e:                                     # never raise for a failure
        say(f"F-15-8 FAIL: the fixture raised {type(e).__name__}: {e}")
        return False


# ═════════════════════════════════════════════════════════ command line
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="TIER-C15 · the forward judge (frozen 2026-12-27)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("judge")
    j.add_argument("--home", default=None, help="the snapshot that holds the home five")
    j.add_argument("--others", default=None, help="the snapshot that holds the other 42")
    j.add_argument("--snapshots", nargs="*", default=[], help="snapshot folders; each tape is <dir>/klines/<symbol>_4h.parquet")
    j.add_argument("--tape", action="append", default=[], metavar="SYMBOL=FILE")
    j.add_argument("--answer", default=None, help="where a NOT DUE answer is written (optional)")
    j.add_argument("--declaration", default=str(DECLARATION))
    j.add_argument("--sidecar", default=str(SIDECAR))
    j.add_argument("--verdict", default=str(VERDICT))
    j.add_argument("--latch", default=str(LATCH))
    j.add_argument("--expect-sha256", default=None)
    d = sub.add_parser("declare")
    d.add_argument("--declaration", default=str(DECLARATION))
    d.add_argument("--sidecar", default=str(SIDECAR))
    a = ap.parse_args(argv)
    if a.cmd == "declare":
        try:
            r = declare(a.declaration, a.sidecar)
        except Refused as e:
            print(f"REFUSED · {e.why}")
            return e.code
        print(f"DECLARED · sha256 {r['declaration_sha256']}")
        for p, s in r["programs_sha256"].items():
            print(f"  {s}  {p}")
        return 0
    tapes = {}
    for t in a.tape:
        if "=" not in t:
            print(f"REFUSED · --tape wants SYMBOL=FILE, not {t}")
            return 2
        k, v = t.split("=", 1)
        tapes[k] = v
    r = judge(a.snapshots, tapes, a.declaration, a.sidecar, a.verdict, a.latch, a.answer, a.expect_sha256,
              a.home, a.others)
    print(r["line"])
    for s in r.get("stopped_tapes", []):
        print(f"  stopped: {s['symbol']} (last bar closes {s['last_bar_closes']}, {s['bars_behind_the_latest']} bars "
              f"behind; open trades counted as closed: {s['open_trades_counted_as_closed']})")
    return int(r.get("code", 0))


if __name__ == "__main__":
    sys.exit(main())
