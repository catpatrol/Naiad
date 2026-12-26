#!/usr/bin/env python
"""TIER-C14 · PART A — THE CENSUS: every perpetual on Hyperliquid, classed, before any signal (I8).

Stage 1 captures the venue's answers once into <snapshot>/census/ (write-once raw JSON).
Stage 2 builds research_outputs/tierc14/CENSUS.json from those files and the class table alone, so
a rerun is byte-identical.  CENSUS.json is written once.

Fees: no request returns a board's fee.  The official fees page gives the formula, and the venue
publishes its two inputs per market (growthMode, deployerFeeScale).  At the base tier, no referral,
no staking or aligned-collateral discount:
    taker = 0.045 % x scale x growth        maker = 0.015 % x scale x growth
    scale  = deployerFeeScale + 1 if deployerFeeScale < 1 else 2 x deployerFeeScale   (builder boards)
    growth = 0.1 where growthMode is enabled, else 1
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc14_classes as C                                # noqa: E402
import tierc14_hl as H                                     # noqa: E402

OUT = ROOT / "research_outputs" / "tierc14"
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
MS_4H = 14_400_000
FLOOR = 1_000_000.0
BASE_TAKER, BASE_MAKER = 0.00045, 0.00015
HOME5 = ("BTCUSDT", "ETHUSDT", "SOLUSDT", "NEARUSDT", "ZECUSDT")
OTHER12 = ("ENAUSDT", "PUMPUSDT", "HYPEUSDT", "MNTUSDT_BYBIT", "SUIUSDT", "LTCUSDT", "XMRUSDT", "BNBUSDT",
           "UNIUSDT", "1000PEPEUSDT", "DOGEUSDT", "1000BONKUSDT")
OUTSIDE_CLASSES = ("stock", "index-or-fund", "commodity", "currency", "rates")


def hl_name(binance_symbol: str) -> str:
    """The Binance base symbol, with 1000X read as kX."""
    base = binance_symbol.replace("_BYBIT", "")
    base = base[:-4] if base.endswith("USDT") else base
    return "k" + base[4:] if base.startswith("1000") else base


def iso(ms):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(ms) / 1000))


def capture(raw: Path) -> None:
    raw.mkdir(parents=True, exist_ok=True)

    def get(name, body):
        p = raw / f"{name}.json"
        if not p.exists():
            p.write_text(json.dumps(H.post(body), sort_keys=True))
        return json.loads(p.read_text())

    dexs = get("perpDexs", {"type": "perpDexs"})
    names = [""] + [d["name"] for d in dexs if d]
    metas = {n: get(f"metaAndAssetCtxs_{n or 'FIRST'}", {"type": "metaAndAssetCtxs", "dex": n}) for n in names}
    if not (raw / "CAPTURED_UTC.txt").exists():
        (raw / "CAPTURED_UTC.txt").write_text(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) + "\n")
    for n in names[1:]:
        get(f"perpDexLimits_{n}", {"type": "perpDexLimits", "dex": n})
    get("perpConciseAnnotations", {"type": "perpConciseAnnotations"})
    for n in names[1:]:
        for x in metas[n][0]["universe"]:
            if not x.get("isDelisted"):
                get("perpAnnotation_" + x["name"].replace(":", "_"), {"type": "perpAnnotation", "coin": x["name"]})


def fees(x: dict, first_board: bool) -> dict:
    if first_board:
        return {"taker": BASE_TAKER, "maker": BASE_MAKER, "basis": "the official fees page, base tier"}
    if x.get("deployerFeeScale") is None:
        return {"taker": None, "maker": None, "basis": "NOT ESTABLISHED"}
    s = float(x["deployerFeeScale"])
    scale = s + 1 if s < 1 else 2 * s
    g = 0.1 if x.get("growthMode") == "enabled" else 1.0
    return {"taker": round(BASE_TAKER * scale * g, 10), "maker": round(BASE_MAKER * scale * g, 10),
            "basis": "the official fee formula applied to the venue's own growthMode and deployerFeeScale; "
                     "base tier, no discount"}


def build(raw: Path, universe47: list) -> dict:
    load = lambda n: json.loads((raw / f"{n}.json").read_text())
    dexs = load("perpDexs")
    ann = dict(load("perpConciseAnnotations"))
    boards, markets = [], []
    for d in [None] + [d for d in dexs if d]:
        name = d["name"] if d else ""
        meta, ctxs = load(f"metaAndAssetCtxs_{name or 'FIRST'}")
        lim = load(f"perpDexLimits_{name}") if d else None
        per = lambda key: dict(d.get(key) or []) if d else {}
        oi_cap, mult, irate, clamp = (per("assetToStreamingOiCap"), per("assetToFundingMultiplier"),
                                      per("assetToFundingInterestRate"), per("assetToFundingClamp"))
        rows = []
        for x, c in zip(meta["universe"], ctxs):
            cls, plain = C.classify(x["name"], not d)
            px = float(c.get("markPx") or c.get("oraclePx") or 0)
            f = fees(x, not d)
            rows.append({
                "name": x["name"], "board": name or "(first board)", "delisted": bool(x.get("isDelisted", False)),
                "isolated_only": bool(x.get("onlyIsolated", False)) or x.get("marginMode") in ("strictIsolated", "noCross"),
                "margin_mode": x.get("marginMode"), "max_leverage": x.get("maxLeverage"),
                "volume_24h_usd": float(c["dayNtlVlm"]), "open_interest_usd": float(c["openInterest"]) * px,
                "funding_now_hourly": float(c["funding"]), "collateral_token": meta.get("collateralToken"),
                "open_interest_cap_usd": float(oi_cap[x["name"]]) if x["name"] in oi_cap else None,
                "funding_multiplier": float(mult[x["name"]]) if x["name"] in mult else None,
                "funding_interest_rate_8h": float(irate[x["name"]]) if x["name"] in irate else None,
                "funding_clamp": float(clamp[x["name"]]) if x["name"] in clamp else None,
                "growth_mode": x.get("growthMode"), "deployer_fee_scale": x.get("deployerFeeScale"),
                "taker_fee": f["taker"], "maker_fee": f["maker"],
                "class": cls, "underlying": plain,
                "deployer_category": (ann.get(x["name"]) or {}).get("category"),
            })
        markets += rows
        live = [r for r in rows if not r["delisted"]]
        tk = sorted({r["taker_fee"] for r in live if r["taker_fee"] is not None})
        boards.append({
            "board": name or "(first board)", "full_name": d["fullName"] if d else "Hyperliquid (validator-operated)",
            "deployer": d["deployer"] if d else None, "fee_recipient": d.get("feeRecipient") if d else None,
            "collateral_token": meta.get("collateralToken"), "markets": len(rows), "live": len(live),
            "volume_24h_usd": sum(r["volume_24h_usd"] for r in live),
            "taker_fee_range": [tk[0], tk[-1]] if tk else "NOT ESTABLISHED",
            "maker_fee_range": [round(tk[0] / 3, 10), round(tk[-1] / 3, 10)] if tk else "NOT ESTABLISHED",
            "fee_basis": fees(meta["universe"][0], not d)["basis"] if rows else "NOT ESTABLISHED",
            "board_open_interest_cap_usd": float(lim["totalOiCap"]) if lim and lim.get("totalOiCap") else None,
        })
    # ── one per underlying (builder boards): the larger 24h notional volume is kept
    best = {}
    for r in markets:
        if r["board"] == "(first board)" or r["delisted"]:
            continue
        k = (r["class"], r["underlying"])
        if k not in best or (r["volume_24h_usd"], r["name"]) > (best[k]["volume_24h_usd"], best[k]["name"]):
            best[k] = r
    home = {hl_name(s): s for s in universe47}
    listed_first = {r["name"]: r for r in markets if r["board"] == "(first board)"}
    for r in markets:
        first = r["board"] == "(first board)"
        r["duplicate_of"] = None
        if not first and not r["delisted"] and r["class"] not in ("unsure",):
            k = best[(r["class"], r["underlying"])]
            if k is not r:
                r["duplicate_of"] = k["name"]
        r["home_binance_symbol"] = home.get(r["name"]) if first else None
        kind = ("HOME" if first and r["name"] in home else
                "OUTSIDE" if (not first and r["class"] in OUTSIDE_CLASSES) else None)
        why = []
        if r["delisted"]:
            why.append("delisted")
        if r["duplicate_of"]:
            why.append(f"duplicate of {r['duplicate_of']}")
        if r["volume_24h_usd"] < FLOOR:
            why.append("24h volume under 1,000,000 USD")
        if kind is None:
            why.append("first board, not one of TC13's forty-seven" if first else f"class {r['class']}")
        r["kind"] = kind
        r["eligible"] = not why
        r["not_eligible_because"] = why
    skipped = [{"binance_symbol": s, "hyperliquid_name": n, "why": "the first board does not list it"}
               for n, s in sorted(home.items()) if n not in listed_first]
    skipped += [{"binance_symbol": s, "hyperliquid_name": n, "why": "listed on the first board but delisted"}
                for n, s in sorted(home.items()) if n in listed_first and listed_first[n]["delisted"]]
    by_class = {}
    for r in markets:
        b = by_class.setdefault(r["class"], {"markets": 0, "live": 0, "eligible": 0})
        b["markets"] += 1
        b["live"] += not r["delisted"]
        b["eligible"] += r["eligible"]
    seventeen = [hl_name(s) for s in HOME5 + OTHER12]
    return {
        "contract": "exchange/queue/2026-12-25_TC14_APOLLO.md", "part": "A",
        "captured_utc": (raw / "CAPTURED_UTC.txt").read_text().strip(),
        "source": H.URL, "request_types_used": H.REQUEST_TYPES,
        "request_types_checked_against": "hyperliquid.gitbook.io/hyperliquid-docs: for-developers/api/info-endpoint, "
                                         ".../info-endpoint/perpetuals, .../rate-limits-and-user-limits, trading/fees, "
                                         "trading/funding, for-developers/api/hip-3-deployer-actions",
        "floor_usd": FLOOR, "class_table": "scripts/tierc14_classes.py",
        "class_table_sha256": hashlib.sha256((ROOT / "scripts/tierc14_classes.py").read_bytes()).hexdigest(),
        "boards": boards, "by_class": by_class, "markets": markets,
        "eligible": {"HOME": sorted(r["name"] for r in markets if r["eligible"] and r["kind"] == "HOME"),
                     "OUTSIDE": sorted(r["name"] for r in markets if r["eligible"] and r["kind"] == "OUTSIDE")},
        "home_not_listed": skipped,
        "replay_seventeen": {"listed": [n for n in seventeen if n in listed_first and not listed_first[n]["delisted"]],
                             "not_listed": [n for n in seventeen if n not in listed_first or listed_first[n]["delisted"]],
                             "map": {hl_name(s): s for s in HOME5 + OTHER12}},
        "notes": {
            "open_interest_usd": "openInterest (contracts) x mark price at the capture",
            "one_per_underlying": "applied on builder boards among live markets of the same class and plain name; "
                                  "the first board is not compared with builder boards",
            "funds": "a leveraged or inverse fund share is its own underlying",
            "census_time": "24h volume is the venue's dayNtlVlm at the capture; one moment, not an average",
        },
    }


def census_sha() -> str:
    p = OUT / "CENSUS.json"
    if not p.exists():
        raise SystemExit("HALT: research_outputs/tierc14/CENSUS.json is absent — the census comes first (I8)")
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main(argv):
    raw = Path(next(a.split("=", 1)[1] for a in argv if a.startswith("--raw=")))
    out = Path(next((a.split("=", 1)[1] for a in argv if a.startswith("--out=")), OUT / "CENSUS.json"))
    if "--capture" in argv:
        capture(raw)
    uni = json.loads((ROOT / "research_outputs/tierc13/UNIVERSE_NEWCOINS.json").read_text())
    thirty = uni.get("thirty") or uni.get("universe") or uni.get("selected")
    thirty = [x["symbol"] if isinstance(x, dict) else x for x in thirty]
    assert len(thirty) == 30, len(thirty)
    doc = build(raw, list(HOME5 + OTHER12) + thirty)
    if out == OUT / "CENSUS.json" and out.exists():
        raise SystemExit("HALT: CENSUS.json exists — written once")
    txt = json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(txt, encoding="utf-8")
    print(f"CENSUS.json · {len(doc['markets'])} markets on {len(doc['boards'])} boards · eligible HOME "
          f"{len(doc['eligible']['HOME'])} OUTSIDE {len(doc['eligible']['OUTSIDE'])} · sha256 "
          f"{hashlib.sha256(txt.encode()).hexdigest()}")
    return doc


if __name__ == "__main__":
    main(sys.argv[1:])
