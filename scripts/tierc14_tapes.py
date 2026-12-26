#!/usr/bin/env python
"""TIER-C14 · PART B — THE TAPES: ~/.cache/naiad/snapshots/hl_<YYYYMMDD>/, sealed.

Pin = the last closed 4h bar by the venue's clock (the open time of the venue's newest, still-open
BTC candle).  One file per market; a finished file is never fetched again, so an interrupted fetch
resumes.  Files are stored AS FETCHED (a bar with no trade is simply absent); the flat fill happens
at load and is counted there (tierc14_lib.load_hl).

  candles  every ELIGIBLE market and every coin of the replay seventeen the first board lists,
           from its first available bar to the pin (the venue keeps the most recent 5,000 bars).
  funding  OUTSIDE markets with more than 600 bars: from their 500th bar;
           the replay coins: from the later of their 500th bar and 2025-12-01;
           every other market: the last 8 days.
Usage: tierc14_tapes.py --pin | --fetch | --seal | --verify
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc14_hl as H                                     # noqa: E402

OUT = ROOT / "research_outputs" / "tierc14"
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
MS_4H, MS_DAY = 14_400_000, 86_400_000
DEC1 = 1_764_547_200_000                                   # 2025-12-01T00:00:00Z


def iso(ms):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(ms) / 1000))


def say(*a):
    print(*a, flush=True)


def fname(market: str) -> str:
    return market.replace(":", "_")


def pin_file() -> Path:
    return OUT / "data" / "AS_OF_PIN.json"


def make_pin() -> dict:
    p = pin_file()
    if p.exists():
        return json.loads(p.read_text())
    now = int(time.time() * 1000)
    rows = H.post({"type": "candleSnapshot", "req": {"coin": "BTC", "interval": "4h", "startTime": now - 3 * MS_DAY,
                                                     "endTime": now + MS_DAY}})
    newest = max(int(r["t"]) for r in rows)
    doc = {"pin_ms": newest, "pin": iso(newest), "meaning": "the last bar read opens 4 hours before the pin and "
           "closed at it; taken as the open time of the venue's newest BTC 4h candle",
           "snapshot": "hl_" + iso(newest)[:10].replace("-", ""), "local_clock_at_pin_request": iso(now)}
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    return doc


def plan() -> tuple:
    census = json.loads((OUT / "CENSUS.json").read_text())
    replay = list(census["replay_seventeen"]["listed"])
    out = {m: "OUTSIDE" for m in census["eligible"]["OUTSIDE"]}
    out.update({m: "HOME" for m in census["eligible"]["HOME"]})
    for m in replay:
        out[m] = "REPLAY"
    return out, census


def atomic(df: pd.DataFrame, p: Path) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    df.to_parquet(tmp, index=False)
    os.replace(tmp, p)


def fetch() -> None:
    pin = make_pin()
    snap, P = SNAPS / pin["snapshot"], pin["pin_ms"]
    if (snap / "MANIFEST.json").exists():
        raise SystemExit(f"HALT: {snap.name} is sealed — it is never written again")
    kinds, _ = plan()
    log = []
    for i, m in enumerate(sorted(kinds)):
        kp = snap / "klines" / f"{fname(m)}_4h.parquet"
        if not kp.exists():
            rows = [r for r in H.candles(m, 0, P - 1) if int(r["t"]) < P]
            k = pd.DataFrame({"open_time": [int(r["t"]) for r in rows],
                              "open": [float(r["o"]) for r in rows], "high": [float(r["h"]) for r in rows],
                              "low": [float(r["l"]) for r in rows], "close": [float(r["c"]) for r in rows],
                              "volume": [float(r["v"]) for r in rows], "trades": [int(r["n"]) for r in rows]})
            k = k.drop_duplicates("open_time").sort_values("open_time").reset_index(drop=True)
            if len(k) == 0 or (k.open_time % MS_4H).any():
                raise SystemExit(f"HALT: {m}: no candle, or a bar that does not open on a 4-hour UTC boundary")
            atomic(k, kp)
        say(f"candles {i + 1}/{len(kinds)} {m}")
    for i, m in enumerate(sorted(kinds, key=lambda m: (kinds[m] != "REPLAY", m))):
        fp = snap / "funding" / f"{fname(m)}.parquet"
        if fp.exists():
            continue
        ot = pd.read_parquet(snap / "klines" / f"{fname(m)}_4h.parquet", columns=["open_time"]).open_time
        first, bars = int(ot.iloc[0]), int((int(ot.iloc[-1]) - int(ot.iloc[0])) // MS_4H + 1)
        bar500 = first + 499 * MS_4H
        if kinds[m] == "REPLAY":
            start, why = max(bar500, DEC1), "replay: the later of the 500th bar and 2025-12-01"
        elif kinds[m] == "OUTSIDE" and bars > 600:
            start, why = bar500, "outside, more than 600 bars: from the 500th bar"
        else:
            start, why = P - 8 * MS_DAY, "the last 8 days"
        rows = H.funding(m, start, P + 60_000)
        f = pd.DataFrame({"funding_time": [int(r["time"]) for r in rows],
                          "funding_rate": [float(r["fundingRate"]) for r in rows],
                          "premium": [float(r["premium"]) for r in rows]},
                         columns=["funding_time", "funding_rate", "premium"])
        f = f.astype({"funding_time": np.int64, "funding_rate": float, "premium": float})
        f = f.drop_duplicates("funding_time").sort_values("funding_time").reset_index(drop=True)
        atomic(f, fp)
        (snap / "funding" / f"{fname(m)}.plan.json").write_text(json.dumps(
            {"market": m, "kind": kinds[m], "bars_on_the_grid": bars, "from": iso(start), "rule": why,
             "rows": int(len(f))}, sort_keys=True) + "\n")
        say(f"funding {i + 1}/{len(kinds)} {m} {len(f)} rows from {iso(start)}")
    say("FETCH COMPLETE")


def tree(snap: Path) -> list:
    return sorted(p.relative_to(snap).as_posix() for p in snap.rglob("*")
                  if p.is_file() and p.name not in ("MANIFEST.json",) and not p.name.endswith(".tmp"))


def seal() -> None:
    pin = make_pin()
    snap = SNAPS / pin["snapshot"]
    sp = OUT / "data" / "SEAL.json"
    if sp.exists():
        raise SystemExit("HALT: the snapshot is already sealed")
    kinds, census = plan()
    for m in kinds:
        for rel in (f"klines/{fname(m)}_4h.parquet", f"funding/{fname(m)}.parquet"):
            if not (snap / rel).exists():
                raise SystemExit(f"HALT: {rel} is missing — the fetch is not complete")
    rows = [json.loads(x) for x in H.LOG.read_text().splitlines() if x.strip()]
    (snap / "FETCH_LOG.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
    files = {rel: {"sha256": hashlib.sha256((snap / rel).read_bytes()).hexdigest(), "bytes": (snap / rel).stat().st_size}
             for rel in tree(snap)}
    doc = {"snapshot": snap.name, "pin": pin["pin"], "pin_ms": pin["pin_ms"], "files": files,
           "markets": {m: kinds[m] for m in sorted(kinds)},
           "census_sha256": hashlib.sha256((OUT / "CENSUS.json").read_bytes()).hexdigest()}
    sp.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    shutil.copyfile(sp, snap / "MANIFEST.json")
    for p in snap.rglob("*"):
        if p.is_file():
            p.chmod(0o444)
    best, n = H.max_minute(snap / "FETCH_LOG.jsonl")
    say(f"SEALED {snap.name} · {len(files)} files · pin {pin['pin']} · {n} requests · busiest minute {best} weight")


def seal_doc() -> dict:
    sp = OUT / "data" / "SEAL.json"
    if not sp.exists():
        raise SystemExit("HALT: the Hyperliquid snapshot has no seal on record")
    return json.loads(sp.read_text())


def mismatches(rels=None, root: Path | None = None) -> list:
    d = seal_doc()
    root = root or SNAPS / d["snapshot"]
    rels = list(d["files"]) if rels is None else rels
    return [r for r in rels if r not in d["files"] or
            hashlib.sha256((root / r).read_bytes()).hexdigest() != d["files"][r]["sha256"]]


def require(markets) -> Path:
    """I5: every tape about to be read matches its seal, else HALT.  Returns the snapshot's path."""
    d = seal_doc()
    rels = [f"{k}/{fname(m)}{x}" for m in markets for k, x in (("klines", "_4h.parquet"), ("funding", ".parquet"))]
    bad = mismatches(rels)
    if bad:
        raise SystemExit(f"HALT: sealed snapshot {d['snapshot']} fails its seal on {bad[:5]}")
    return SNAPS / d["snapshot"]


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--pin" in a:
        print(json.dumps(make_pin()))
    if "--fetch" in a:
        fetch()
    if "--seal" in a:
        seal()
    if "--verify" in a:
        bad = mismatches()
        print(f"{seal_doc()['snapshot']}: {len(seal_doc()['files'])} files, {len(bad)} failing their seal")
        sys.exit(1 if bad else 0)
