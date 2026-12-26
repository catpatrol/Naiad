#!/usr/bin/env python
"""TIER-C14 · PART F — forward_breadth: PAPER books, not trades.  No keys, no orders, no wallet.

  F1  Binance, forty-six coins (TC13's sixteen and its thirty): TREND BASE long/short, TREND BASE
      long/flat, BREAK, CARRY-FULL ranked within the forty-six.  TC13's rules and cost (5 bps).
  F2  Hyperliquid, the universe frozen at the census: HL-HOME, HL-STOCKS, HL-INDICES-AND-FUNDS,
      HL-COMMODITIES, HL-CURRENCIES, HL-RATES, HL-OUTSIDE.  Warm-up 600 for every stream; a market
      enters its panel's book on the day it passes warm-up.  5 bps on the first board, 10 bps on
      builder boards.

One row per stream per closed UTC day in research_outputs/forward1/LEDGER_BREADTH.jsonl (hash-chained):
gross P&L, funding, turnover, and net at the stream's cost — so any other cost can be applied later:
net(c) = gross - funding - c x turnover.  A row is never rewritten.  A changed spec is refused.

F1 and F2 are independent: each has its own rolling folder under ~/.cache/naiad/breadth_live/ and its
own try; a failed Hyperliquid fetch does not stop the Binance rows.  The whole job gives up after 30
minutes and says so.  It never touches TC13's job, its specs, its live folder or its ledger.

Usage: forward_breadth.py            the daily run
       forward_breadth.py --make-specs
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import shutil
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import forward_log as FL                                   # noqa: E402
import tierc13_ruler as R                                  # noqa: E402
import tierc14_hl as H                                     # noqa: E402
import tierc14_lib as L                                    # noqa: E402
from engine import data as ED                              # noqa: E402  (public REST fetchers only)

LIVE = Path(os.environ.get("NAIAD_BREADTH_LIVE", Path.home() / ".cache" / "naiad" / "breadth_live"))
SPECS = Path(os.environ.get("NAIAD_BREADTH_SPECS", ROOT / "research_outputs" / "tierc14" / "SPECS_BREADTH.json"))
LEDGER = Path(os.environ.get("NAIAD_BREADTH_LEDGER", ROOT / "research_outputs" / "forward1" / "LEDGER_BREADTH.jsonl"))
STATUS_MD = Path(os.environ.get("NAIAD_BREADTH_STATUS", ROOT / "exchange" / "status" / "FORWARD_BREADTH.md"))
TIME_LIMIT = float(os.environ.get("NAIAD_BREADTH_TIME_LIMIT", 1800))
PINNED = {"ruler_sha256": ROOT / "scripts" / "tierc13_ruler.py", "lib_sha256": ROOT / "scripts" / "tierc14_lib.py"}
MS_4H, MS_DAY = R.MS_4H, R.MS_DAY
SETTLE_MS = 600_000
F1_STREAMS = ("TREND BASE long/short", "TREND BASE long/flat", "BREAK", "CARRY-FULL")
F2_PANELS = (("HL-HOME", None), ("HL-STOCKS", "stock"), ("HL-INDICES-AND-FUNDS", "index-or-fund"),
             ("HL-COMMODITIES", "commodity"), ("HL-CURRENCIES", "currency"), ("HL-RATES", "rates"),
             ("HL-OUTSIDE", "*"))
READING_PANEL = {"HL-STOCKS": "STOCKS", "HL-INDICES-AND-FUNDS": "INDICES-AND-FUNDS", "HL-COMMODITIES": "COMMODITIES",
                 "HL-CURRENCIES": "CURRENCIES", "HL-RATES": "RATES", "HL-OUTSIDE": "OUTSIDE"}
READING_STREAM = {"TREND BASE long/short": "TREND BASE", "BREAK": "BREAK", "CARRY-FULL": "CARRY-FULL"}
RULES = {
    "TREND BASE long/short": "the plain average of TC13's 42 trend signals",
    "TREND BASE long/flat": "TREND BASE long/short with negative values set to zero",
    "BREAK": "TC13's BREAK: long only; month up AND close above the highest high of the prior 20 bars AND range >= "
             "1.5 x mean true range of the prior 20 bars AND close in the top third of the bar; held 18 bars",
    "CARRY-FULL": "TC13's CARRY-FULL: minus the mean rank score of mean funding over 6, 18 and 42 bars, ranked "
                  "within the panel; taken at the bar opening 20:00 UTC and held to the next",
}


class PartFailed(Exception):
    pass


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


def key_of(e: dict) -> str:
    return f"{e['panel']} · {e['stream']}"


# ═════════════════════════════════════════════════════════ specs
def binance_seed(sym: str) -> str:
    return "fwd_20261225" if sym in R.HOME5 else "tc13_20261225"


def make_specs(remake: bool = False) -> None:
    rows = [x for x in FL.read_lines(LEDGER) if x.get("kind") == "row"] if LEDGER.exists() else []
    if SPECS.exists() and not (remake and not rows):
        halt(f"{SPECS} exists — the specs are written once (they can be remade only before the first row exists)")
    if remake and LEDGER.exists():
        LEDGER.write_text("")              # the opening line is rewritten by the next run under the new specs
        LEDGER.unlink()
    import tierc13_seals as SEALS13
    import tierc14_tapes as T
    cen = L.census()
    seal = T.seal_doc()
    pin = seal["pin_ms"]
    first_day = pin // MS_DAY + 1
    uni = json.loads((ROOT / "research_outputs/tierc13/UNIVERSE_NEWCOINS.json").read_text())["universe"]
    thirty = [x["symbol"] if isinstance(x, dict) else x for x in uni]
    sixteen = list(R.HOME5) + [s for s in R.OTHER12 if not s.endswith("_BYBIT")]
    forty_six = sixteen + thirty
    assert len(forty_six) == 46 and len(set(forty_six)) == 46
    for name in ("fwd_20261225", "tc13_20261225"):
        SEALS13.require(name, [s for s in forty_six if binance_seed(s) == name])
    pn = R.Panel({s: R.load_coin(R.SNAPS / binance_seed(s), s) for s in forty_six})
    streams = []
    for st in F1_STREAMS:
        warm = L.default_warm(st)
        x = L.daily(pn, L.net(L.score(pn, st, warm=warm), R.COST))
        streams.append({"book": "F1", "venue": "Binance USDT-M", "panel": "BINANCE-46", "stream": st,
                        "rule": RULES[st], "members": forty_six, "cost": R.COST, "warmup_bars": warm,
                        "history": {"daily_sd": float(x.std()), "sharpe": R.sharpe(x), "days": int(len(x)),
                                    "source": "sealed history: the home five from fwd_20261225, forty-one from "
                                              "tc13_20261225"}})
    reading = json.loads((L.OUT / "READING.json").read_text())
    cls = {m["name"]: m["class"] for m in cen["markets"]}
    fee = {m["name"]: m["taker_fee"] for m in cen["markets"]}
    dropped = {d["market"] for d in reading["dropped_for_missing_bars"]}
    home = [m for m in cen["eligible"]["HOME"]]
    snap = T.require(home)
    home_kept, home_drop = L.load_hl_panel(snap, home, pin)
    outside = [m for m in cen["eligible"]["OUTSIDE"] if m not in dropped]
    for panel, c in F2_PANELS:
        members = sorted(home_kept) if c is None else sorted(m for m in outside if c == "*" or cls[m] == c)
        cost = R.COST if c is None else 0.0010
        names = ["TREND BASE long/short", "TREND BASE long/flat", "BREAK"] + (["CARRY-FULL"] if len(members) >= 8 else [])
        for st in names:
            hist = None
            rp = reading["panels"].get(READING_PANEL.get(panel, ""), {})
            row = (rp.get("streams") or {}).get(READING_STREAM.get(st, ""), {}).get("10bps")
            if row and row.get("sd_daily"):
                hist = {"daily_sd": row["sd_daily"], "sharpe": row["sharpe"], "days": row["days"],
                        "source": "the first reading (READING.json), 10 bps, warm-up 600"}
            streams.append({"book": "F2", "venue": "Hyperliquid", "panel": panel, "stream": st, "rule": RULES[st],
                            "members": members, "cost": cost, "warmup_bars": 600, "history": hist})
    for e in streams:
        e["sha256"] = entry_sha(e)
    doc = {"contract": "exchange/queue/2026-12-25_TC14_APOLLO.md", "part": "F",
           "session_pin": iso(pin), "first_day": day_str(first_day), "first_day_number": int(first_day),
           "census_sha256": L.census_sha(), "streams": streams,
           "seed": {"binance": {"home_five": "fwd_20261225", "the_rest": "tc13_20261225"}, "hyperliquid": seal["snapshot"]},
           "universe": "frozen at the census; a new listing waits for a new census",
           "costs": {"binance_and_first_board": R.COST, "builder_boards": 0.0010,
                     "census_taker_fee_of_members": {m: fee[m] for m in sorted(set(outside) | set(home_kept))},
                     "note": "the 10 bps is the Part E headline; the census found 9 bps to take where growth mode "
                             "is off and 0.9 bps where it is on, before spread and slippage"},
           "not_in_a_panel": {"dropped_for_missing_bars": sorted(dropped) + [d["market"] for d in home_drop],
                              "empty_panels": sorted({p for p, c in F2_PANELS
                                                      if not [e for e in streams if e["panel"] == p and e["members"]]})},
           "ledger_row": "gross, funding, turnover are the panel mean per bar over markets past warm-up, summed "
                         "over the UTC day; net = gross - funding - cost x turnover"}
    for k, p in PINNED.items():
        doc[k] = R.file_sha(p)
    SPECS.write_text(json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"SPECS_BREADTH.json · {len(streams)} streams · first day {doc['first_day']}")


def load_specs() -> dict:
    spec = json.loads(SPECS.read_text(encoding="utf-8"))
    for e in spec["streams"]:
        if entry_sha(e) != e["sha256"]:
            halt(f"REFUSED: the spec of {key_of(e)} does not match its sha256")
        if e["rule"] != RULES.get(e["stream"]):
            halt(f"REFUSED: the spec of {key_of(e)} is not the rule this code runs")
    for k, p in PINNED.items():
        if R.file_sha(p) != spec[k]:
            halt(f"REFUSED: {p.relative_to(ROOT)} is not the file the specs were written under")
    if day_str(int(spec["first_day_number"])) != spec["first_day"]:
        halt("REFUSED: the specs' first day and its day number disagree")
    return spec


# ═════════════════════════════════════════════════════════ rolling data
class State:
    def __init__(self, folder: Path):
        self.p = folder / "STATE.json"
        self.d = json.loads(self.p.read_text()) if self.p.exists() else {}

    def check(self, p: Path):
        if p.exists() and p.name in self.d and R.file_sha(p) != self.d[p.name]:
            raise PartFailed(f"{p.name} in the live folder changed since the last run — repair or re-seed it by hand")

    def note(self, p: Path) -> str:
        self.d[p.name] = R.file_sha(p)
        return self.d[p.name]

    def put(self, df: pd.DataFrame, p: Path):
        """Save a tape and record its sha256 in the same step: a run that dies later leaves a folder that
        still describes itself, so one outage does not lock the book out for good."""
        save(df, p)
        self.note(p)
        self.save()

    def save(self):
        self.p.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.p.with_name("STATE.json.tmp")
        tmp.write_text(json.dumps(self.d, indent=1, sort_keys=True) + "\n")
        os.replace(tmp, self.p)


def save(df: pd.DataFrame, p: Path):
    tmp = p.with_name(p.name + ".tmp")
    df.reset_index(drop=True).to_parquet(tmp, index=False)
    os.replace(tmp, p)


def seed(src: Path, dst: Path, want: str | None = None):
    """Copy one sealed tape into the rolling folder — after checking it against its seal (I5)."""
    if not dst.exists():
        if want is not None and R.file_sha(src) != want:
            raise PartFailed(f"the sealed tape {src.parent.parent.name}/{src.parent.name}/{src.name} fails its seal; not seeded")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        dst.chmod(0o644)


_SEALS = {}


def seals(name: str) -> dict:
    """{relative path: sha256} of a sealed snapshot, from the seal on record in the repo."""
    if name not in _SEALS:
        if name.startswith("hl_"):
            d = json.loads((ROOT / "research_outputs/tierc14/data/SEAL.json").read_text())
            if d["snapshot"] != name:
                raise PartFailed(f"no seal on record for {name}")
            _SEALS[name] = {k: v["sha256"] for k, v in d["files"].items()}
        else:
            import tierc13_seals as SEALS13
            _SEALS[name] = SEALS13.seal_map(name)
    return _SEALS[name]


def refresh_binance(spec: dict, members: list, close: int) -> str:
    folder, st, h = LIVE / "binance", State(LIVE / "binance"), hashlib.sha256()
    for s in members:
        if time.time() > DEADLINE:
            raise PartFailed("the time limit passed during the Binance refresh")
        kp, fp = folder / "klines" / f"{s}_4h.parquet", folder / "funding" / f"{s}.parquet"
        st.check(kp), st.check(fp)
        src = R.SNAPS / (spec["seed"]["binance"]["home_five"] if s in R.HOME5 else spec["seed"]["binance"]["the_rest"])
        sm = seals(src.name)
        seed(src / "klines" / kp.name, kp, sm[f"klines/{kp.name}"]), seed(src / "funding" / fp.name, fp, sm[f"funding/{fp.name}"])
        k = pd.read_parquet(kp)
        last = int(k.open_time.max())
        if last < close - MS_4H:
            new = ED._fetch_rest_klines(s, "4h", last + MS_4H, close - MS_4H)
            new = new[(new.open_time > last) & (new.open_time <= close - MS_4H)]
            k = pd.concat([k, new[ED.KLINE_COLS]], ignore_index=True).drop_duplicates("open_time").sort_values("open_time")
            k["open_time"] = k["open_time"].astype(np.int64)
            o = k.open_time.to_numpy(np.int64)
            if o[-1] != close - MS_4H or (np.diff(o) != MS_4H).any():
                raise PartFailed(f"{s}: Binance returned a 4h tape that is not whole to the pin {iso(close)}; nothing saved")
            save(k, kp)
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
            st.put(pd.concat(frames, ignore_index=True).drop_duplicates("funding_time").sort_values("funding_time"), fp)
        ot = pd.read_parquet(kp, columns=["open_time"]).open_time.to_numpy(np.int64)
        if ot[-1] != close - MS_4H or (np.diff(ot) != MS_4H).any():
            raise PartFailed(f"{s}: the live Binance tape is not whole to the pin {iso(close)}")
        h.update(st.note(kp).encode()), h.update(st.note(fp).encode())
    st.save()
    return h.hexdigest()


def refresh_hl(spec: dict, members: list, close: int) -> str:
    folder, st, h = LIVE / "hl", State(LIVE / "hl"), hashlib.sha256()
    src = R.SNAPS / spec["seed"]["hyperliquid"]
    for m in members:
        kp, fp = folder / "klines" / f"{L.fname(m)}_4h.parquet", folder / "funding" / f"{L.fname(m)}.parquet"
        st.check(kp), st.check(fp)
        sm = seals(src.name)
        seed(src / "klines" / kp.name, kp, sm[f"klines/{kp.name}"]), seed(src / "funding" / fp.name, fp, sm[f"funding/{fp.name}"])
        k = pd.read_parquet(kp)
        last = int(k.open_time.max())
        if last < close - MS_4H:
            rows = [r for r in H.candles(m, last + MS_4H, close - 1) if last < int(r["t"]) < close]
            if rows:
                new = pd.DataFrame({"open_time": [int(r["t"]) for r in rows],
                                    "open": [float(r["o"]) for r in rows], "high": [float(r["h"]) for r in rows],
                                    "low": [float(r["l"]) for r in rows], "close": [float(r["c"]) for r in rows],
                                    "volume": [float(r["v"]) for r in rows], "trades": [int(r["n"]) for r in rows]})
                if (new.open_time % MS_4H).any():
                    raise PartFailed(f"{m}: a bar that does not open on a 4-hour UTC boundary")
                st.put(pd.concat([k, new], ignore_index=True).drop_duplicates("open_time").sort_values("open_time"), kp)
        f = pd.read_parquet(fp)
        start = int(f.funding_time.max()) + 1 if len(f) else close - 8 * MS_DAY
        if start <= close:                         # a print stamped at or after the pin: nothing is owed yet
            rows = H.funding(m, start, close + 60_000)
            if rows:
                new = pd.DataFrame({"funding_time": [int(r["time"]) for r in rows],
                                    "funding_rate": [float(r["fundingRate"]) for r in rows],
                                    "premium": [float(r["premium"]) for r in rows]})
                st.put(pd.concat([f, new], ignore_index=True).drop_duplicates("funding_time").sort_values("funding_time"), fp)
        h.update(st.note(kp).encode()), h.update(st.note(fp).encode())
    st.save()
    return h.hexdigest()


STALL_DAYS = 2          # a panel this many closed days behind is a failure the run reports, not a quiet wait


def barred(folder: Path, names: list, day: int) -> list:
    """The members whose tape AS FETCHED has no row for the day's last bar.  The venue serves a bar with no
    trade as a row (trades = 0), so a bar with no row was not answered — it is never read as 'did not move'."""
    want = (day + 1) * MS_DAY - MS_4H
    out = []
    for n in names:
        ot = pd.read_parquet(folder / "klines" / f"{n}_4h.parquet", columns=["open_time"]).open_time
        if not len(ot) or int(ot.max()) < want:
            out.append(n)
    return out


def settled(folder: Path, names: list, day: int) -> list:
    """The members whose funding print for the instant the day ends is not on tape yet."""
    edge = (day + 1) * MS_DAY
    out = []
    for n in names:
        ft = pd.read_parquet(folder / "funding" / f"{n}.parquet", columns=["funding_time"]).funding_time
        if not len(ft) or int(ft.max()) < edge:
            out.append(n)
    return out


# ═════════════════════════════════════════════════════════ rows
def panel_rows(pn: R.Panel, entries: list, first: int, last_full: int, done: set, close: int, digest: str) -> list:
    bodies = []
    for e in entries:
        sc = L.score(pn, e["stream"], warm=e["warmup_bars"])
        g, f, t = (L.daily(pn, sc[k]) for k in ("gross", "fund", "turn"))
        n = pd.Series(sc["past"].sum(axis=1)).groupby(pn.day).max()
        for day in range(first, last_full + 1):
            if (key_of(e), day_str(day)) in done:
                continue
            gg, ff, tt = float(g.get(day, 0.0)), float(f.get(day, 0.0)), float(t.get(day, 0.0))
            bodies.append({"kind": "row", "day": day_str(day), "pin": iso(close), "book": e["book"], "panel": e["panel"],
                           "stream": e["stream"], "key": key_of(e), "spec_sha256": e["sha256"], "gross": gg,
                           "funding": ff, "turnover": tt, "cost": e["cost"], "net": gg - ff - e["cost"] * tt,
                           "markets_past_warmup": int(n.get(day, 0)), "tapes_sha256": digest})
    return bodies


def part_f1(spec: dict, done: set) -> tuple:
    entries = [e for e in spec["streams"] if e["book"] == "F1"]
    members = entries[0]["members"]
    server = int(ED._get(ED.REST_BASE + "/fapi/v1/time").json()["serverTime"])
    close = server // MS_4H * MS_4H
    first = int(spec["first_day_number"])
    last_full = min(close, server - SETTLE_MS) // MS_DAY - 1
    digest = refresh_binance(spec, members, close)
    notes = []
    while last_full >= first and settled(LIVE / "binance", members, last_full):
        notes.append(f"{day_str(last_full)} not settled on Binance")
        last_full -= 1
    pn = R.Panel({s: R.load_coin(LIVE / "binance", s) for s in members})
    return panel_rows(pn, entries, first, last_full, done, close, digest), close, notes


def part_f2(spec: dict, done: set) -> tuple:
    entries = [e for e in spec["streams"] if e["book"] == "F2" and e["members"]]
    members = sorted({m for e in entries for m in e["members"]})
    now = int(time.time() * 1000)
    probe = H.post({"type": "candleSnapshot", "req": {"coin": "BTC", "interval": "4h", "startTime": now - 2 * MS_DAY,
                                                      "endTime": now + MS_DAY}}, reserve=21)
    close = max(int(r["t"]) for r in probe)
    first = int(spec["first_day_number"])
    digest = refresh_hl(spec, members, close)
    bodies, notes, stalled = [], [], []
    for panel in dict.fromkeys(e["panel"] for e in entries):
        es = [e for e in entries if e["panel"] == panel]
        mem = es[0]["members"]
        due = last_full = min(close, now - SETTLE_MS) // MS_DAY - 1
        while last_full >= first:
            names = [L.fname(m) for m in mem]
            late, bare = settled(LIVE / "hl", names, last_full), barred(LIVE / "hl", names, last_full)
            if not late and not bare:
                break
            what = "; ".join(x for x in (late and f"a funding print of {', '.join(late[:3])}",
                                         bare and f"the day's last bar of {', '.join(bare[:3])}") if x)
            notes.append(f"{panel}: {day_str(last_full)} waits on {what}")
            if due - last_full + 1 >= STALL_DAYS and not any(s.startswith(panel + " ") for s in stalled):
                stalled.append(f"{panel} has no row since {day_str(last_full - 1)}: still waiting on {what} "
                               f"(delisted or suspended? the frozen universe has no rule for it — a ruling is owed)")
            last_full -= 1
        pn = R.Panel({m: L.load_hl(LIVE / "hl", m, close, upto_ms=close) for m in mem})
        bodies += panel_rows(pn, es, first, last_full, done, close, digest)
    return bodies, close, notes, stalled


# ═════════════════════════════════════════════════════════ the ledger and the run
def chained(body: dict, prev: str) -> dict:
    e = dict(body, prev_sha256=prev)
    e["entry_sha256"] = FL.chain_hash(e, prev)
    return e


def append(bodies: list) -> None:
    for b in bodies:
        FL.append_entry(chained(b, FL.last_sha(LEDGER)), LEDGER)


def verify():
    try:
        v = FL.verify_chain(LEDGER)
    except ValueError as e:
        halt(f"the ledger cannot be read: {e}")
    if not v["ok"]:
        halt(f"the ledger's chain is broken at line {v['first_bad_line']}: {v['reason']}")
    return v


def status(spec: dict, pins: dict, results: dict, v: dict, minutes: float) -> None:
    rows = [x for x in FL.read_lines(LEDGER) if x["kind"] == "row"]
    days = sorted({x["day"] for x in rows})
    T = ["# FORWARD BREADTH — paper books, not trades", "",
         f"first day {spec['first_day']} · days elapsed: {len(days)}" + (f" (through {days[-1]})" if days else ""),
         f"generated: {iso(time.time() * 1000)} · this run took {minutes:.1f} minutes", "",
         "Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of "
         f"{spec['session_pin'][:10]}; a new listing waits for a new census. A few days of P&L say nothing about a rule.", ""]
    for part, name in (("F1", "Binance, forty-six coins"), ("F2", "Hyperliquid, class by class")):
        r = results.get(part, {})
        T += [f"## {name}", "",
              (f"this run: {r.get('line', 'not run')}" + (f" · pin {iso(pins[part])}" if part in pins else "")), ""]
        if r.get("notes"):
            T += ["waiting: " + "; ".join(r["notes"][:6]), ""]
        T += ["| panel | stream | markets | days | cumulative P&L | last day | unit |", "|---|---|---:|---:|---:|---:|---|"]
        for e in spec["streams"]:
            if e["book"] != part:
                continue
            mine = [x for x in rows if x["key"] == key_of(e)]
            if not e["members"]:
                continue
            sd = (e["history"] or {}).get("daily_sd")
            scale, unit = (1 / sd, "its own daily sd") if sd else (1e4, "raw, in bps of a unit")
            tot = sum(x["net"] for x in mine) * scale
            last = mine[-1]["net"] * scale if mine else None
            fmt = "{:+.2f}" if sd else "{:+.1f}"
            T.append(f"| {e['panel']} | {e['stream']} | {len(e['members'])} | {len(mine)} | {fmt.format(tot)} | "
                     + ("—" if last is None else fmt.format(last)) + f" | {unit} |")
        T.append("")
    empty = spec["not_in_a_panel"]["empty_panels"]
    if empty:
        T += ["No book (no eligible market at the census): " + ", ".join(empty) + ".", ""]
    T += ["Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is "
          "shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the "
          "P&L is raw and says so.", "",
          f"- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · {v['checked']} lines · head `{v['head'][:16]}…`",
          "- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run",
          "- each row carries gross, funding and turnover, so any other cost can be applied later"]
    STATUS_MD.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATUS_MD.with_name(STATUS_MD.name + ".tmp")
    tmp.write_text("\n".join(T) + "\n", encoding="utf-8")
    os.replace(tmp, STATUS_MD)


DEADLINE = 0.0


def run() -> int:
    LIVE.mkdir(parents=True, exist_ok=True)
    with open(LIVE / ".lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            halt("another forward_breadth is running")
        return _run()


def _run() -> int:
    global DEADLINE
    t0 = time.time()
    DEADLINE = t0 + TIME_LIMIT
    H.DEADLINE = DEADLINE
    spec = load_specs()
    shas = {key_of(e): e["sha256"] for e in spec["streams"]}
    genesis = {"kind": "genesis", "ledger": "LEDGER_BREADTH", "contract": spec["contract"], "streams": shas,
               "first_day": spec["first_day"], "census_sha256": spec["census_sha256"], "paper": True,
               "ruler_sha256": spec["ruler_sha256"], "lib_sha256": spec["lib_sha256"],
               "law": "one row per stream per closed UTC day; a row is never rewritten"}
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    if not LEDGER.exists():
        append([genesis])
    verify()
    lines = FL.read_lines(LEDGER)
    if {k: lines[0].get(k) for k in genesis} != genesis:
        halt("REFUSED: the specs are not the ones this ledger was opened under")
    order = {key_of(e): i for i, e in enumerate(spec["streams"])}
    results, pins, failed = {}, {}, []
    for part, fn in (("F1", part_f1), ("F2", part_f2)):
        done = {(x["key"], x["day"]) for x in FL.read_lines(LEDGER) if x["kind"] == "row"}
        try:
            got = fn(spec, done)
            bodies, close, notes, stalled = got[0], got[1], got[2], (got[3] if len(got) > 3 else [])
            bodies.sort(key=lambda b: (b["day"], order[b["key"]]))
            append(bodies)
            pins[part] = close
            results[part] = {"line": f"appended {len(bodies)} row(s)", "notes": notes}
            if stalled:
                failed.append(part)
                results[part]["line"] += " · STALLED: " + "; ".join(stalled)[:400]
        except H.Stalled as e:
            failed.append(part)
            lim = f"{TIME_LIMIT / 60:.0f}-minute" if TIME_LIMIT >= 60 else f"{TIME_LIMIT:.0f}-second"
            results[part] = {"line": f"GAVE UP at the {lim} limit ({e}); no row written"}
        except (PartFailed, RuntimeError, OSError, ValueError, KeyError) as e:
            failed.append(part)
            results[part] = {"line": f"FAILED: {type(e).__name__}: {str(e)[:160]}; no row written"}
        except SystemExit as e:
            failed.append(part)
            results[part] = {"line": f"FAILED: {str(e)[:160]}; no row written"}
    v = verify()
    status(spec, pins, results, v, (time.time() - t0) / 60)
    days = sorted({x["day"] for x in FL.read_lines(LEDGER) if x["kind"] == "row"})
    print(f"forward_breadth · Binance: {results['F1']['line']} · Hyperliquid: {results['F2']['line']} · days elapsed "
          f"{len(days)} · ledger lines {v['checked']} · {(time.time() - t0) / 60:.1f} min", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    if "--make-specs" in sys.argv:
        make_specs("--remake-before-first-row" in sys.argv)
        raise SystemExit(0)
    raise SystemExit(run())
