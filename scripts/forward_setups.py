#!/usr/bin/env python
"""TIER-C13 · PART C — paper books for the setups.  A daily job of scripts/daily_routine.py.

Separate from forward_refresh.py and the four card books: this job never reads or writes them.
  · keeps its own ROLLING data folder ~/.cache/naiad/setups_live/ (4h candles + funding of the sixteen
    Binance contracts, refreshed in place — NOT a sealed snapshot);
  · appends to research_outputs/forward1/LEDGER_SETUPS.jsonl one row per stream per newly CLOSED UTC
    day: day, pin, stream, spec sha, P&L, positions at the pin, sha256 of the tapes read;
  · writes exchange/status/FORWARD_SETUPS.md.
It refuses to run on a spec whose sha does not match, and never rewrites a row (hash chain, forward_log).
No keys, no orders: a paper book is arithmetic on public candles.

  forward_setups.py                 the daily run
  forward_setups.py --make-specs    write research_outputs/tierc13/SETUP_SPECS.json once (the builder's act)
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import shutil
import sys
import time

sys.dont_write_bytecode = True     # this job writes three places only; no caches beside the code
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import forward_log as FL                                   # noqa: E402
import tierc13_ruler as R                                  # noqa: E402
from engine import data as ED                              # noqa: E402  (public REST fetchers only)

LIVE = Path(os.environ.get("NAIAD_SETUPS_LIVE", Path.home() / ".cache" / "naiad" / "setups_live"))
SPECS = Path(os.environ.get("NAIAD_SETUPS_SPECS", ROOT / "research_outputs" / "tierc13" / "SETUP_SPECS.json"))
LEDGER = Path(os.environ.get("NAIAD_SETUPS_LEDGER", ROOT / "research_outputs" / "forward1" / "LEDGER_SETUPS.jsonl"))
STATUS_MD = Path(os.environ.get("NAIAD_SETUPS_STATUS", ROOT / "exchange" / "status" / "FORWARD_SETUPS.md"))
RULER = ROOT / "scripts" / "tierc13_ruler.py"
SIXTEEN = R.HOME5 + tuple(s for s in R.OTHER12 if not s.endswith("_BYBIT"))
STREAMS = ("TREND BASE long/short", "TREND BASE long/flat", "BREAK", "SPRING", "CARRY-FULL", "CARRY-TAILS")
MS_4H, MS_DAY = R.MS_4H, R.MS_DAY
SETTLE_MS = 600_000            # a day is scored only 10 minutes after it ends: its last funding print is out


def halt(msg):
    print(f"HALT: {msg}", flush=True)
    raise SystemExit(1)


def iso(ms):
    return datetime.fromtimestamp(int(ms) / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def day_str(day: int) -> str:
    return iso(day * MS_DAY)[:10]


def entry_sha(e: dict) -> str:
    body = {k: v for k, v in e.items() if k != "sha256"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


# ═════════════════════════════════════════════════════════ the streams
def stream_signal(pn: R.Panel, stream: str) -> tuple[str, dict]:
    """(the ruler's name for warm-up, per-coin signal) of one paper stream."""
    if stream == "TREND BASE long/short":
        return "TREND BASE", pn.signal("TREND BASE")
    if stream == "TREND BASE long/flat":
        return "TREND BASE", {s: np.maximum(v, 0.0) for s, v in pn.signal("TREND BASE").items()}
    return stream, pn.signal(stream)


def stream_daily(pn: R.Panel, stream: str) -> tuple[pd.Series, dict]:
    base, sig = stream_signal(pn, stream)
    sc = pn.score(base, sig=sig)
    pos = {s: float(np.nan_to_num(sig[s][-1]) * R.unit_size(pn.coins[s].close.to_numpy())[-1]) for s in pn.names}
    return R.daily(pn, sc["net"]), pos


RULES = {
    "TREND BASE long/short": {"signal": "the plain average of 42 trend signals", "momentum_lookbacks": list(R.TREND_MOM),
                              "ema_pairs": [list(p) for p in R.TREND_PAIRS], "close_vs_ema": list(R.TREND_PX),
                              "donchian": list(R.TREND_DON), "warmup_bars": R.WARM_TREND},
    "TREND BASE long/flat": {"signal": "TREND BASE long/short with negative values set to zero",
                             "warmup_bars": R.WARM_TREND},
    "BREAK": {"signal": "long only; event: month up AND close above the highest high of the prior 20 bars AND "
                        "range >= 1.5 x mean true range of the prior 20 bars AND close in the top third of the bar",
              "lookback": 20, "range_multiple": 1.5, "close_position_min": "2/3", "month_bars": 180, "hold_bars": 18,
              "warmup_bars": R.WARM},
    "SPRING": {"signal": "the plain average of six: N in {20,55,120} x hold in {6,18}; long event: month up AND low "
                         "below the prior N-bar low AND close back above it; short event mirrored",
               "lookbacks": [20, 55, 120], "hold_bars": [6, 18], "month_bars": 180, "warmup_bars": R.WARM},
    "CARRY-FULL": {"signal": "minus the mean rank score of mean funding over 6, 18 and 42 bars, ranked within the "
                             "sixteen; taken at the bar opening 20:00 UTC and held to the next",
                   "funding_windows": [6, 18, 42], "min_ranked": 4, "warmup_bars": R.WARM},
    "CARRY-TAILS": {"signal": "sign of CARRY-FULL's raw value where its size is at least 0.5, else 0; same clock",
                    "funding_windows": [6, 18, 42], "threshold": 0.5, "min_ranked": 4, "warmup_bars": R.WARM},
}


def make_specs(session_pin_ms: int, unverified: tuple = ()) -> None:
    """The rules as data, with each stream's daily sd on the SEALED history of the sixteen."""
    if SPECS.exists():
        halt(f"{SPECS} exists — the specs are written once")
    seal13 = json.loads((ROOT / "research_outputs" / "tierc13" / "data" / "SEAL.json").read_text())
    pn = R.Panel(R.load_panel(SIXTEEN, R.sealed_snap))
    streams = []
    for st in STREAMS:
        if st in unverified:
            continue
        x, _ = stream_daily(pn, st)
        e = {"stream": st, "rule": RULES[st], "universe": list(SIXTEEN), "ranks_within": "the sixteen",
             "ruler": {"unit": "clip(0.01 / ewm(span=180, min_periods=30).std of returns, 0.25, 4.0)",
                       "cost_per_unit_turnover": R.COST, "funding": "canonical: a print within one minute after a "
                       "boundary belongs to the bar ending there"},
             "sealed_history": {"daily_sd": float(x.std(ddof=0)), "sharpe": R.sharpe(x), "days": int(len(x)),
                                "data": "HOME5 from fwd_20261225, the eleven from tc12_20261008"}}
        e["sha256"] = entry_sha(e)
        streams.append(e)
    first_day = session_pin_ms // MS_DAY + 1
    doc = {"contract": "exchange/queue/2026-12-25_TC13_APOLLO.md", "part": "C1",
           "session_pin": iso(session_pin_ms), "first_day": day_str(first_day), "first_day_number": int(first_day),
           "ruler_sha256": R.file_sha(RULER), "streams": streams, "not_given_a_book": list(unverified),
           "seed": {"HOME5": "fwd_20261225", "the_eleven": seal13["snapshot"],
                    "note": "the live folder is seeded once from these sealed tapes, then refreshed in place"}}
    SPECS.write_text(json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"SETUP_SPECS.json · {len(streams)} streams · first day {doc['first_day']}")


def load_specs() -> dict:
    spec = json.loads(SPECS.read_text(encoding="utf-8"))
    for e in spec["streams"]:
        if entry_sha(e) != e["sha256"]:
            halt(f"REFUSED: the spec of {e['stream']} does not match its sha256")
        if e["rule"] != RULES[e["stream"]]:
            halt(f"REFUSED: the spec of {e['stream']} is not the rule this code runs")
    if R.file_sha(RULER) != spec["ruler_sha256"]:
        halt("REFUSED: scripts/tierc13_ruler.py is not the ruler the specs were written under")
    if day_str(int(spec["first_day_number"])) != spec["first_day"]:
        halt("REFUSED: the specs' first day and its day number disagree")
    return spec


# ═════════════════════════════════════════════════════════ the rolling data
def refresh(spec: dict, close: int) -> str:
    """Seed once from the sealed tapes, then extend each tape in place to the pin.  Returns the tapes' digest."""
    h = hashlib.sha256()
    state_p = LIVE / "STATE.json"
    state = json.loads(state_p.read_text()) if state_p.exists() else {}
    for s in SIXTEEN:
        kp, fp = LIVE / "klines" / f"{s}_4h.parquet", LIVE / "funding" / f"{s}.parquet"
        for p in (kp, fp):                         # the tapes must be exactly as the last run left them
            if p.exists() and p.name in state and R.file_sha(p) != state[p.name]:
                halt(f"{p.name} in the live folder changed since the last run — repair or re-seed it by hand")
        if not kp.exists() or not fp.exists():
            src = R.SNAPS / (spec["seed"]["HOME5"] if s in R.HOME5 else spec["seed"]["the_eleven"])
            for a, b in ((src / "klines" / kp.name, kp), (src / "funding" / fp.name, fp)):
                b.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(a, b)
        k = pd.read_parquet(kp)
        last = int(k.open_time.max())
        if last < close - MS_4H:
            new = ED._fetch_rest_klines(s, "4h", last + MS_4H, close - MS_4H)
            new = new[(new.open_time > last) & (new.open_time <= close - MS_4H)]
            k = pd.concat([k, new[ED.KLINE_COLS]], ignore_index=True).drop_duplicates("open_time").sort_values("open_time")
            k["open_time"] = k["open_time"].astype(np.int64)
            o = k.open_time.to_numpy(np.int64)
            if o[-1] != close - MS_4H or (np.diff(o) != MS_4H).any():      # never save a tape with a hole
                halt(f"{s}: the venue returned a 4h tape that is not whole to the pin {iso(close)}; nothing saved")
            tmp = kp.with_name(kp.name + ".tmp")
            k.reset_index(drop=True).to_parquet(tmp, index=False)
            os.replace(tmp, kp)
        f = pd.read_parquet(fp)
        cursor, end, frames = int(f.funding_time.max()) + 1, close + 60_000, [f]
        while cursor <= end:
            rows = ED._get(ED.REST_BASE + "/fapi/v1/fundingRate",
                           params={"symbol": s, "startTime": cursor, "endTime": end, "limit": 1000}).json()
            if not rows:
                break
            d = pd.DataFrame(rows)
            frames.append(pd.DataFrame({"funding_time": d["fundingTime"].astype(np.int64),
                                        "funding_rate": d["fundingRate"].astype(np.float64)}))
            cursor = int(frames[-1].funding_time.iloc[-1]) + 1
            time.sleep(0.1)
        if len(frames) > 1:
            f = pd.concat(frames, ignore_index=True).drop_duplicates("funding_time").sort_values("funding_time")
            tmp = fp.with_name(fp.name + ".tmp")
            f.reset_index(drop=True).to_parquet(tmp, index=False)
            os.replace(tmp, fp)
        ot = pd.read_parquet(kp, columns=["open_time"]).open_time.to_numpy(np.int64)
        if ot[-1] != close - MS_4H or (np.diff(ot) != MS_4H).any():
            halt(f"{s}: the live tape is not whole to the pin {iso(close)}")
        gap = close - int(pd.read_parquet(fp, columns=["funding_time"]).funding_time.max())
        if gap > 8 * 3_600_000 + 60_000:
            halt(f"{s}: no funding print in the {gap // 3_600_000} hours before the pin")
        for p in (kp, fp):
            state[p.name] = R.file_sha(p)
            h.update(state[p.name].encode())
    tmp = state_p.with_name("STATE.json.tmp")
    tmp.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")
    os.replace(tmp, state_p)
    return h.hexdigest()


def settled(day: int) -> bool:
    """Day D can be scored only when every coin's funding print for the instant D ends is on tape: the
    position held into 00:00 pays it, and it belongs to D's last bar."""
    edge = (day + 1) * MS_DAY
    for s in SIXTEEN:
        ft = pd.read_parquet(LIVE / "funding" / f"{s}.parquet", columns=["funding_time"]).funding_time
        if int(ft.max()) < edge:
            return False
    return True


# ═════════════════════════════════════════════════════════ the ledger
def chained(body: dict, prev: str) -> dict:
    e = dict(body, prev_sha256=prev)
    e["entry_sha256"] = FL.chain_hash(e, prev)
    return e


def append(bodies: list) -> None:
    for b in bodies:
        FL.append_entry(chained(b, FL.last_sha(LEDGER)), LEDGER)


def run() -> int:
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with open(LEDGER.with_name(".setups.lock"), "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            halt("another forward_setups is running")
        return _run()


def _run() -> int:
    spec = load_specs()
    shas = {e["stream"]: e["sha256"] for e in spec["streams"]}
    server = int(ED._get(ED.REST_BASE + "/fapi/v1/time").json()["serverTime"])
    close = server // MS_4H * MS_4H
    genesis = {"kind": "genesis", "ledger": "LEDGER_SETUPS", "contract": spec["contract"], "streams": shas,
               "first_day": spec["first_day"], "ruler_sha256": spec["ruler_sha256"], "paper": True,
               "law": "one row per stream per closed UTC day; a row is never rewritten"}
    if not LEDGER.exists():
        append([genesis])
    v = FL.verify_chain(LEDGER)
    if not v["ok"]:
        halt(f"the ledger's chain is broken at line {v['first_bad_line']}: {v['reason']}")
    lines = FL.read_lines(LEDGER)
    g0 = {k: lines[0].get(k) for k in genesis}
    if g0 != genesis:
        halt("REFUSED: the specs are not the ones this ledger was opened under")
    done = {(x["stream"], x["day"]) for x in lines if x["kind"] == "row"}
    last_full = min(close, server - SETTLE_MS) // MS_DAY - 1          # the newest UTC day wholly closed and settled
    first = int(spec["first_day_number"])
    if day_str(first) != lines[0]["first_day"]:
        halt("REFUSED: the first day is not the one this ledger was opened under")
    digest = refresh(spec, close)
    while last_full >= first and not settled(last_full):
        print(f"  {day_str(last_full)} is not settled yet (a funding print for its last instant is missing): "
              "left for the next run", flush=True)
        last_full -= 1
    pn = R.Panel(R.load_panel(SIXTEEN, lambda s: LIVE))
    bodies, cum = [], {}
    for st in shas:
        x, pos = stream_daily(pn, st)
        for day in range(first, last_full + 1):
            if (st, day_str(day)) in done:
                continue
            bodies.append({"kind": "row", "day": day_str(day), "pin": iso(close), "stream": st, "spec_sha256": shas[st],
                           "pnl": float(x.get(day, 0.0)), "positions_at_pin": {k: round(v, 6) for k, v in pos.items()},
                           "tapes_sha256": digest})
    bodies.sort(key=lambda b: (b["day"], STREAMS.index(b["stream"])))
    append(bodies)
    v = FL.verify_chain(LEDGER)
    if not v["ok"]:
        halt(f"the ledger's chain is broken at line {v['first_bad_line']}: {v['reason']}")
    rows = [x for x in FL.read_lines(LEDGER) if x["kind"] == "row"]
    days = sorted({x["day"] for x in rows})
    sd = {e["stream"]: e["sealed_history"]["daily_sd"] for e in spec["streams"]}
    L = ["# FORWARD SETUPS — paper books, not trades", "",
         f"pin: {iso(close)} · first day {spec['first_day']} · days elapsed: {len(days)}"
         + (f" (through {days[-1]})" if days else ""),
         f"generated: {iso(time.time() * 1000)}", "",
         "Paper only: no keys, no orders. Sixteen Binance contracts. Nothing here is scored; a few days of P&L "
         "say nothing about a rule.", "",
         "Cumulative P&L is in units of the stream's own daily sd on the sealed history: +1.0 is one ordinary "
         "day's swing.", "",
         "| stream | days | cumulative P&L (sd units) | last day (sd units) | positions held at the pin |", "|---|---:|---:|---:|---|"]
    for st in shas:
        mine = [x for x in rows if x["stream"] == st]
        tot = sum(x["pnl"] for x in mine) / sd[st]
        last = mine[-1]["pnl"] / sd[st] if mine else None
        _x, pos = stream_daily(pn, st)
        held = sum(1 for p in pos.values() if abs(p) > 1e-9)
        L.append(f"| {st} | {len(mine)} | {tot:+.2f} | " + ("—" if last is None else f"{last:+.2f}")
                 + f" | {held} of {len(pos)} |")
    if spec["not_given_a_book"]:
        L += ["", "No book (unverified in the audit): " + ", ".join(spec["not_given_a_book"]) + "."]
    L += ["", f"- ledger `research_outputs/forward1/LEDGER_SETUPS.jsonl` · {v['checked']} lines · head `{v['head'][:16]}…`",
          "- rules `research_outputs/tierc13/SETUP_SPECS.json` · a changed rule makes this job refuse to run"]
    STATUS_MD.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATUS_MD.with_name(STATUS_MD.name + ".tmp")
    tmp.write_text("\n".join(L) + "\n", encoding="utf-8")
    os.replace(tmp, STATUS_MD)
    print(f"forward_setups · pin {iso(close)} · appended {len(bodies)} row(s) · days elapsed {len(days)} · "
          f"ledger lines {v['checked']}", flush=True)
    return 0


if __name__ == "__main__":
    if "--make-specs" in sys.argv:
        pin = json.loads((ROOT / "research_outputs" / "tierc13" / "data" / "AS_OF_PIN.json").read_text())
        un = tuple(a.split("=", 1)[1] for a in sys.argv if a.startswith("--unverified="))
        make_specs(int(pin["as_of_last_closed_4h_close_ms"]), un)
        raise SystemExit(0)
    raise SystemExit(run())
