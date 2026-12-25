#!/usr/bin/env python
"""TIER-C13 · PART B0 — the new sealed snapshot ~/.cache/naiad/snapshots/tc13_<YYYYMMDD>.

Whole fresh tapes (4h candles + funding) to the last closed 4h bar by the VENUE clock, for
  · OTHER12  (eleven Binance USDT-M contracts + MNT from Bybit, through the repo's own fetchers), and
  · the thirty new coins of B3, chosen mechanically and written to UNIVERSE_NEWCOINS.json first.
Then the seal (per-file sha256 + pin) and the prefix check against tc12_20261008: a revised bar is a
FINDING, not a halt.  Writes only the new snapshot directory and research_outputs/tierc13/.
Resumable: a tape already on disk to the pin is not fetched again; a sealed snapshot is only re-verified.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
os.environ["NAIAD_CACHE_DIR"] = str(SNAPS / "tc11_20260925")     # tierc11_data's import guard; never written here
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import tierc11_data as TD                                        # noqa: E402  (fetchers only)
import tierc13_ruler as R                                        # noqa: E402

ED = TD.ED
OUT = ROOT / "research_outputs" / "tierc13"
SEALED = SNAPS / "tc12_20261008"
MS_4H = 14_400_000
SEVENTEEN = {"BTC", "ETH", "SOL", "NEAR", "ZEC", "ENA", "PUMP", "HYPE", "MNT", "SUI", "LTC", "XMR", "BNB", "UNI",
             "PEPE", "DOGE", "BONK"}
PEGGED = {"USDC", "FDUSD", "TUSD", "USDP", "DAI", "BUSD", "USDE", "PAXG", "XAUT", "WBTC", "WETH", "STETH", "WSTETH"}
ONBOARD_MAX = int(datetime(2023, 12, 31, 23, 59, 59, 999000, tzinfo=timezone.utc).timestamp() * 1000)
Y24 = (int(datetime(2024, 1, 1, tzinfo=timezone.utc).timestamp() * 1000),
       int(datetime(2024, 12, 31, tzinfo=timezone.utc).timestamp() * 1000))
N_NEW = 30


def iso(ms):
    return datetime.fromtimestamp(int(ms) / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def say(*a):
    print(*a, flush=True)


def dump_once(obj, p: Path):
    if p.exists():
        raise SystemExit(f"HALT: {p} exists — write-once")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def binance_klines(sym, start, last_open):
    df = TD._retry(lambda: ED._fetch_rest_klines(sym, "4h", start, last_open), f"{sym} 4h")
    return df[(df.open_time >= start) & (df.open_time <= last_open)]


def binance_funding(sym, start, end):
    frames, cursor = [], start
    while cursor <= end:
        rows = TD._retry(lambda: ED._get(ED.REST_BASE + "/fapi/v1/fundingRate",
                                         params={"symbol": sym, "startTime": cursor, "endTime": end,
                                                 "limit": 1000}).json(), f"{sym} funding")
        if not rows:
            break
        d = pd.DataFrame(rows)
        frames.append(pd.DataFrame({"funding_time": d["fundingTime"].astype(np.int64),
                                    "funding_rate": d["fundingRate"].astype(np.float64)}))
        nxt = int(frames[-1].funding_time.iloc[-1]) + 1
        if nxt <= cursor:
            break
        cursor = nxt
        time.sleep(0.15)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(
        {"funding_time": pd.Series(dtype=np.int64), "funding_rate": pd.Series(dtype=np.float64)})


def save(df, p: Path, key: str):
    df = df.drop_duplicates(key, keep="last").sort_values(key).reset_index(drop=True)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    df.to_parquet(tmp, index=False)
    os.replace(tmp, p)
    return df


def fetch_coin(snap: Path, stem: str, start: int, pin_close: int) -> dict:
    """One coin's whole 4h tape and funding into the snapshot.  Returns {bars, gaps, ...}."""
    kp, fp = snap / "klines" / f"{stem}_4h.parquet", snap / "funding" / f"{stem}.parquet"
    last_open = pin_close - MS_4H
    bybit = stem.endswith("_BYBIT")
    sym = stem[:-6] if bybit else stem
    if kp.exists() and int(pd.read_parquet(kp, columns=["open_time"]).open_time.max()) == last_open and fp.exists():
        k = pd.read_parquet(kp)
    else:
        k = TD._retry(lambda: TD.bybit_klines(sym, "4h", start, last_open), f"{stem} 4h") if bybit \
            else binance_klines(sym, start, last_open)
        k = k[(k.open_time >= start) & (k.open_time <= last_open)]
        k = save(k[ED.KLINE_COLS].astype({"open_time": np.int64}), kp, "open_time")
        end = pin_close + 60_000
        f0 = int(k.open_time.iloc[0]) - 2 * 86_400_000
        f = TD._retry(lambda: TD.bybit_funding(sym, f0, end), f"{stem} funding") if bybit \
            else binance_funding(sym, f0, end)
        save(f[(f.funding_time <= end)][["funding_time", "funding_rate"]], fp, "funding_time")
        if not bybit:
            TD.binance_brake()
    ot = k.open_time.to_numpy(np.int64)
    gaps = int((np.diff(ot) != MS_4H).sum()) + int(ot[-1] != last_open)
    return {"bars": int(len(k)), "first": iso(ot[0]), "last": iso(ot[-1]), "gaps": gaps}


def universe(snap: Path, pin_close: int) -> list:
    """The thirty, mechanically.  UNIVERSE_NEWCOINS.json is written before any signal is computed."""
    up = OUT / "UNIVERSE_NEWCOINS.json"
    if up.exists():
        return json.loads(up.read_text())["universe"]
    info = ED._get(ED.REST_BASE + "/fapi/v1/exchangeInfo").json()
    raw = json.dumps(info, sort_keys=True).encode()
    cand, drops = [], []
    for s in info["symbols"]:
        if not (s.get("contractType") == "PERPETUAL" and s.get("quoteAsset") == "USDT"
                and s.get("status") == "TRADING" and s.get("underlyingType") == "COIN"):
            continue
        if int(s["onboardDate"]) > ONBOARD_MAX:
            continue
        base = s["baseAsset"]
        coin = base.lstrip("0123456789") if base[:4] == "1000" else base
        if coin in SEVENTEEN or base in SEVENTEEN:
            drops.append({"symbol": s["symbol"], "why": f"a contract on {coin}, one of the seventeen"})
            continue
        if coin in PEGGED or base in PEGGED:
            drops.append({"symbol": s["symbol"], "why": f"pegged or wrapped base {base}"})
            continue
        cand.append({"symbol": s["symbol"], "base": base, "onboard_ms": int(s["onboardDate"]),
                     "onboard": iso(s["onboardDate"])})
    say(f"universe: {len(cand)} candidates after the mechanical filters; {len(drops)} dropped by name")
    for i, c in enumerate(cand):
        rows = TD._retry(lambda: ED._get(ED.REST_BASE + "/fapi/v1/klines",
                                         params={"symbol": c["symbol"], "interval": "1d", "startTime": Y24[0],
                                                 "endTime": Y24[1], "limit": 400}).json(), f"{c['symbol']} 1d")
        rows = [r for r in rows if Y24[0] <= int(r[0]) <= Y24[1]]
        c["quote_volume_2024"] = float(sum(float(r[7]) for r in rows))
        c["days_2024"] = len(rows)
        time.sleep(0.05)
        if i % 40 == 39:
            TD.binance_brake()
    cand.sort(key=lambda c: (-c["quote_volume_2024"], c["symbol"]))
    chosen = []
    for rank, c in enumerate(cand, 1):
        c["rank_2024_volume"] = rank
        if len(chosen) == N_NEW:
            continue
        first = TD._retry(lambda: ED._get(ED.REST_BASE + "/fapi/v1/klines",
                                          params={"symbol": c["symbol"], "interval": "4h", "startTime": 0,
                                                  "limit": 1}).json(), f"{c['symbol']} first")
        st = fetch_coin(snap, c["symbol"], int(first[0][0]), pin_close)
        c.update(st)
        if st["gaps"]:
            drops.append({"symbol": c["symbol"], "why": f"{st['gaps']} missing 4h bar(s); the next coin is taken",
                          "rank_2024_volume": rank})
            for p in (snap / "klines" / f"{c['symbol']}_4h.parquet", snap / "funding" / f"{c['symbol']}.parquet"):
                p.rename(p.with_name(p.name + ".dropped"))
            continue
        chosen.append(c["symbol"])
        say(f"  {len(chosen):>2} {c['symbol']:<14} rank {rank:>3} · 2024 volume {c['quote_volume_2024'] / 1e9:8.1f} bn"
            f" · {st['bars']} bars from {st['first']}")
    doc = {"rule": "Binance USDT-M exchangeInfo: PERPETUAL, quote USDT, TRADING, underlyingType COIN, onboardDate "
                   "<= 2023-12-31; minus the seventeen (with or without a 1000 prefix) and pegged or wrapped bases; "
                   "ranked by total quote volume over calendar 2024 from daily candles; top 30; a coin with a "
                   "missing 4h bar is dropped and the next taken",
           "exchange_info_sha256": hashlib.sha256(raw).hexdigest(), "pin": iso(pin_close),
           "n_candidates": len(cand), "universe": chosen,
           "chosen": [c for c in cand if c["symbol"] in chosen], "drops": drops,
           "ranked_not_taken": [{k: c[k] for k in ("symbol", "rank_2024_volume", "quote_volume_2024", "onboard")}
                                for c in cand if c["symbol"] not in chosen],
           "written": "before any signal or P&L was computed on these coins"}
    dump_once(doc, up)
    return chosen


def prefix_check(snap: Path) -> dict:
    """Every sealed OTHER12 bar and funding print must reappear unchanged — and nothing new may appear
    inside the sealed range.  Every revised row is listed, not a sample."""
    out = {}
    for s in R.OTHER12:
        row = {}
        for rel, key in ((f"klines/{s}_4h.parquet", "open_time"), (f"funding/{s}.parquet", "funding_time")):
            old = pd.read_parquet(SEALED / rel).sort_values(key).reset_index(drop=True)
            new = pd.read_parquet(snap / rel).sort_values(key).reset_index(drop=True)
            m = old.merge(new, on=key, how="left", suffixes=("", "_new"), indicator=True)
            cols = [c for c in old.columns if c != key]
            both = m[m["_merge"] == "both"]
            diff = np.zeros(len(both), bool)
            for c in cols:
                diff |= both[c].to_numpy(float) != both[c + "_new"].to_numpy(float)
            inside = new[(new[key] <= old[key].max()) & ~new[key].isin(old[key])]
            first_bar = int(pd.read_parquet(SEALED / f"klines/{s}_4h.parquet", columns=["open_time"]).open_time.min())
            row[key] = {"sealed_rows": int(len(old)), "fresh_rows": int(len(new)),
                        "missing_from_fresh": int((m["_merge"] == "left_only").sum()), "revised": int(diff.sum()),
                        "revised_rows": [{key: iso(r[key]), **{c: [float(r[c]), float(r[c + "_new"]),
                                                                  float(r[c + "_new"] / r[c] - 1) if r[c] else None]
                                                               for c in cols if r[c] != r[c + "_new"]}}
                                         for _, r in both[diff].iterrows()],
                        "fresh_rows_inside_the_sealed_range_not_in_the_seal": [iso(x) for x in inside[key]],
                        "of_those_before_the_first_bar": int((inside[key] < first_bar).sum()),
                        "revised_fields_are": "[sealed, fresh, relative change]"}
        out[s] = row
    return out


def main():
    pin_p, seal_p = OUT / "data" / "AS_OF_PIN.json", OUT / "data" / "SEAL.json"
    if pin_p.exists():
        pin = json.loads(pin_p.read_text())
    else:
        server = int(ED._get(ED.REST_BASE + "/fapi/v1/time").json()["serverTime"])
        close = server // MS_4H * MS_4H
        pin = {"as_of_last_closed_4h_close_ms": close, "as_of_last_closed_4h": iso(close),
               "venue_server_time_ms": server, "venue_server_time": iso(server),
               "snapshot": "tc13_" + iso(close)[:10].replace("-", ""),
               "law": "the latest 4h bar closed by the venue clock at step start; write-once"}
        dump_once(pin, pin_p)
    close = int(pin["as_of_last_closed_4h_close_ms"])
    snap = SNAPS / pin["snapshot"]
    say(f"PIN {pin['as_of_last_closed_4h']} · {snap}")
    if not seal_p.exists():
        snap.mkdir(exist_ok=True)
        failed = []
        for s in R.OTHER12:
            start = int(pd.read_parquet(SEALED / "klines" / f"{s}_4h.parquet", columns=["open_time"]).open_time.min())
            try:
                st = fetch_coin(snap, s, start, close)
                say(f"  {s:<14} {st['bars']} bars · {st['first']} -> {st['last']} · gaps {st['gaps']}")
                if st["gaps"]:
                    failed.append([s, f"{st['gaps']} missing bar(s)"])
            except Exception as e:                                   # the Bybit leg may fail: B2 runs on eleven
                if not s.endswith("_BYBIT"):
                    raise
                failed.append([s, f"{type(e).__name__}: {e}"])
                say(f"  {s}: FETCH FAILED — {e}")
        uni = universe(snap, close)
        files = {}
        for p in sorted(snap.rglob("*.parquet")):
            rel = p.relative_to(snap).as_posix()
            key = "open_time" if rel.startswith("klines/") else "funding_time"
            t = pd.read_parquet(p, columns=[key])[key]
            files[rel] = {"sha256": R.file_sha(p), "bytes": p.stat().st_size, "rows": int(len(t)),
                          "first": iso(t.min()), "last": iso(t.max())}
        seal = {"snapshot": pin["snapshot"], "pin": pin["as_of_last_closed_4h"], "files": files,
                "other12_failed": failed, "universe_newcoins": uni}
        (snap / "MANIFEST.json").write_text(json.dumps(seal, indent=1, sort_keys=True) + "\n")
        dump_once(seal, seal_p)
    seal = json.loads(seal_p.read_text())
    bad = [rel for rel, m in seal["files"].items() if R.file_sha(snap / rel) != m["sha256"]]
    extra = sorted(set(p.relative_to(snap).as_posix() for p in snap.rglob("*.parquet")) ^ set(seal["files"]))
    if bad or extra:
        raise SystemExit(f"HALT: {snap.name} does not match its seal: {bad + extra}")
    pc = prefix_check(snap) if not seal["other12_failed"] else {"skipped": seal["other12_failed"]}
    (OUT / "data" / "PREFIX_CHECK.json").write_text(json.dumps(pc, indent=1, sort_keys=True) + "\n")
    rev = {s: {k: v["revised"] + v["missing_from_fresh"] for k, v in r.items()} for s, r in pc.items()
           if isinstance(r, dict) and any(v["revised"] + v["missing_from_fresh"] for v in r.values())}
    say(f"SEALED {snap.name} · {len(seal['files'])} files verified · prefix check: "
        + ("every sealed OTHER12 bar and print reappears unchanged" if not rev else f"REVISED (a finding): {rev}"))


if __name__ == "__main__":
    main()
