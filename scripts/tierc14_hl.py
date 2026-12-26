#!/usr/bin/env python
"""TIER-C14 · the Hyperliquid public client: POST https://api.hyperliquid.xyz/info, no key.

Throttle (Part B): the documented limit is 1,200 weight a minute for REST; this client stays under
1,000 in ANY rolling 60 seconds, across processes (one lock file, one log).  Weights, from the
official page "rate limits and user limits": every documented info request used here weighs 20;
candleSnapshot adds 1 per 60 candles returned, fundingHistory 1 per 20 rows.  The weight is RESERVED
at its maximum before the request (5,000 candles -> 104; 500 funding rows -> 45) and that reserved
figure is what the log records, so the log is an upper bound.  HTTP 429: wait a minute, resume.
"""
from __future__ import annotations

import fcntl
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

URL = os.environ.get("NAIAD_HL_URL", "https://api.hyperliquid.xyz/info")     # the override exists for fixture F-14-10
LIMIT = 900             # the contract says "under 1,000"; margin for the clock
LOG = Path(os.environ.get("NAIAD_HL_THROTTLE", str(Path.home() / ".cache" / "naiad" / "hl_throttle.jsonl")))
RESERVE = {"candleSnapshot": 20 + 84, "fundingHistory": 20 + 25}
REQUEST_TYPES = {
    "perpDexs": "the builder boards: name, full name, deployer, fee recipient, open-interest caps, funding multipliers",
    "metaAndAssetCtxs": "one board's markets and their live context (24h notional volume, open interest, funding)",
    "perpDexLimits": "one builder board's open-interest caps",
    "perpConciseAnnotations": "the deployers' own category and keywords per market",
    "perpAnnotation": "the deployer's own description of one market",
    "candleSnapshot": "candles; only the most recent 5,000 of an interval are available",
    "fundingHistory": "hourly funding prints, 500 rows a request, paged by startTime",
}
DEADLINE = None            # a time.time() value; past it every call raises TimeoutError (the daily job's 30 minutes)


class Stalled(TimeoutError):
    pass


def _reserve(weight: int, kind: str) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    while True:
        if DEADLINE is not None and time.time() > DEADLINE:
            raise Stalled("the Hyperliquid fetch passed its time limit")
        with open(LOG, "a+") as fh:
            fcntl.flock(fh, fcntl.LOCK_EX)
            fh.seek(0)
            now = time.time()
            recent = []
            for line in fh.readlines()[-400:]:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if r["t"] > now - 60:
                    recent.append(r)
            used = sum(r["w"] for r in recent)
            if used + weight <= LIMIT:
                fh.write(json.dumps({"t": round(now, 3), "w": weight, "type": kind}) + "\n")
                fh.flush()
                return
            need, wait = used + weight - LIMIT, 1.0
            for r in sorted(recent, key=lambda r: r["t"]):
                need -= r["w"]
                if need <= 0:
                    wait = r["t"] + 60.05 - now
                    break
        time.sleep(max(wait, 0.2))


def post(body: dict, timeout: float = 30.0, reserve: int | None = None):
    """reserve: the weight to book when the size of the answer is known to be small (the daily job)."""
    kind = body["type"]
    data = json.dumps(body).encode()
    tries = 0
    while True:
        _reserve(reserve or RESERVE.get(kind, 20), kind)
        if DEADLINE is not None:
            timeout = max(1.0, min(timeout, DEADLINE - time.time()))
        req = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json",
                                                              "User-Agent": "research-client"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 429:
                if DEADLINE is not None and time.time() + 60 > DEADLINE:
                    raise Stalled("HTTP 429 and no time left")
                time.sleep(60)
                continue
            tries += 1
            if tries >= 4:
                raise RuntimeError(f"failed after {tries} attempts: {kind}: HTTP {e.code}")
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            tries += 1
            if tries >= 4:
                raise RuntimeError(f"failed after {tries} attempts: {kind}: {e}")
        time.sleep(2 * tries)


def candles(coin: str, start_ms: int, end_ms: int) -> list:
    """Rows {t, o, h, l, c, v, n} of every 4h candle opening in [start_ms, end_ms]."""
    n = max(0, (int(end_ms) - int(start_ms)) // 14_400_000 + 1)
    return post({"type": "candleSnapshot", "req": {"coin": coin, "interval": "4h", "startTime": int(start_ms),
                                                   "endTime": int(end_ms)}}, reserve=20 + min(84, -(-n // 60)))


def funding(coin: str, start_ms: int, end_ms: int) -> list:
    """Every hourly print stamped in [start_ms, end_ms], paged 500 at a time."""
    out, cur = [], int(start_ms)
    while cur <= end_ms:
        n = min(500, max(0, (int(end_ms) - cur) // 3_600_000 + 1))
        rows = post({"type": "fundingHistory", "coin": coin, "startTime": cur, "endTime": int(end_ms)},
                    reserve=20 + -(-n // 20))
        if not rows:
            break
        out += rows
        nxt = int(rows[-1]["time"]) + 1
        if len(rows) < 500 or nxt <= cur:
            break
        cur = nxt
    return out


def max_minute(log: Path = LOG) -> tuple:
    """(the largest weight in any rolling 60 seconds, number of requests) of a throttle log."""
    rows = [json.loads(x) for x in Path(log).read_text().splitlines() if x.strip()]
    best, j, run = 0, 0, 0
    for i, r in enumerate(rows):
        run += r["w"]
        while rows[j]["t"] <= r["t"] - 60:
            run -= rows[j]["w"]
            j += 1
        best = max(best, run)
    return best, len(rows)
