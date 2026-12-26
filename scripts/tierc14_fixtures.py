#!/usr/bin/env python
"""TIER-C14 · the fixtures F-14-1 .. F-14-10.  Transcript: research_outputs/tierc14/FIXTURES_TC14.txt.

Every fixture is first shown FAILING on a deliberate break (its RED leg); only then is its pass trusted.
Every leg runs; a fixture that raises is a failing fixture.  Exit code 0 only if all ten are GREEN.
"""
from __future__ import annotations

import hashlib
import json
import os
import socket
import subprocess
import sys
import tempfile
import threading
import time
import traceback
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R                                  # noqa: E402
import tierc14_hl as H                                     # noqa: E402
import tierc14_lib as L                                    # noqa: E402
import tierc14_tapes as T                                  # noqa: E402
import tierc14_replay as RP                                # noqa: E402
import tierc13_seals as SEALS13                            # noqa: E402

OUT = ROOT / "research_outputs" / "tierc14"
PY = sys.executable
START = "7e0bc3a"        # HEAD at the gate of this session
LOG = []


def say(s=""):
    print(s, flush=True)
    LOG.append(s)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_show(path: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{START}:{path}"], capture_output=True, check=True).stdout


def sub(code: str, env=None, timeout=1200):
    return subprocess.run([PY, "-B", "-c", code], capture_output=True, text=True, cwd=ROOT,
                          env=dict(os.environ, **(env or {})), timeout=timeout)


def last(r) -> str:
    return ((r.stdout or "").strip().splitlines() or (r.stderr or "").strip().splitlines() or ["(no output)"])[-1][:230]


# ───────────────────────────────────────────── F-14-1
def f1():
    ok = True
    for path in ("scripts/tierc13_ruler.py", "scripts/forward_setups.py", "research_outputs/tierc13/SETUP_SPECS.json"):
        a, b = sha(git_show(path)), sha((ROOT / path).read_bytes())
        ok &= a == b
        say(f"  GREEN {path}: {b[:16]}… now, {a[:16]}… at the gate ({START}): {a == b}")
    for path in ("research_outputs/forward1/LEDGER_FORWARD1.jsonl", "research_outputs/forward1/LEDGER_SETUPS.jsonl"):
        old = git_show(path)
        n = len(old.splitlines())
        now = b"".join((ROOT / path).read_bytes().splitlines(keepends=True)[:n])
        ok &= old == now
        say(f"  GREEN {path}: its {n} row(s) at the gate are the first {n} now, byte for byte: {old == now} "
            f"({sha(old)[:16]}…)")
    rep = {r["row"]: r["builder"] for r in json.loads((ROOT / "research_outputs/tierc13/REPRODUCTION.json").read_text())["rows"]
           if r["panel"] == "ALL17"}
    for name in ("fwd_20261225", "tc13_20261225"):         # I5: the seal before the read
        SEALS13.require(name, [c for c in R.HOME5 + R.OTHER12 if RP.binance_snap(c) == name])
    pn = R.Panel(R.load_panel(R.HOME5 + R.OTHER12, R.sealed_snap))
    sc = {st: L.score(pn, st) for st in ("TREND BASE", "BREAK", "CARRY-FULL", "NULL")}
    got = {f"sharpe {st}": R.sharpe(L.daily(pn, L.net(sc[st], 0.0005))) for st in ("TREND BASE", "BREAK", "CARRY-FULL")}
    got["EXCESS BREAK"] = L.excess(pn, L.net(sc["BREAK"], 0.0005), sc["BREAK"]["held"], L.net(sc["NULL"], 0.0005),
                                   sc["NULL"]["held"], R.WARM)["excess"]
    for k, v in got.items():
        d = abs(v - rep[k])
        ok &= d < 1e-9
        say(f"  GREEN {k} on the sealed seventeen through TC14's code: {v:.9f} against TC13's {rep[k]:.9f} (off by {d:.1e})")
    wrong = R.sharpe(L.daily(pn, L.net(L.score(pn, "TREND BASE", warm=600), 0.0005)))
    red = abs(wrong - rep["sharpe TREND BASE"]) > 1e-3
    say(f"  RED   warm-up 600 for TREND BASE gives {wrong:.6f}, not {rep['sharpe TREND BASE']:.6f}: {red}")
    return ok and red


# ───────────────────────────────────────────── F-14-2
def f2():
    c = sha((OUT / "CENSUS.json").read_bytes())
    res = []
    with tempfile.TemporaryDirectory() as t:
        for mod in ("tierc14_replay", "tierc14_reading", "tierc14_sleeping"):
            r = sub(f"import sys; sys.path.insert(0,'scripts'); from pathlib import Path; import tierc14_lib as L; "
                    f"L.OUT=Path(r'{t}'); import {mod} as M; M.main([r'--out={t}/x.json'])")
            red = r.returncode != 0 and "census comes first" in (r.stdout + r.stderr) and not (Path(t) / "x.json").exists()
            res.append(red)
            say(f"  RED   {mod} with no CENSUS.json: exit {r.returncode} · \"{last(r) if r.stdout.strip() else (r.stderr.strip().splitlines() or [''])[-1][:200]}\": {red}")
    g = []
    for f in ("REPLAY.json", "SLEEPING.json", "READING.json"):
        same = json.loads((OUT / f).read_text())["census_sha256"] == c
        g.append(same)
        say(f"  GREEN {f} carries the census sha256 {c[:16]}…: {same}")
    born = (OUT / "CENSUS.json").stat().st_mtime
    first_tape = min(p.stat().st_mtime for p in (R.SNAPS / T.seal_doc()["snapshot"] / "klines").glob("*.parquet"))
    g.append(born < first_tape)
    say(f"  GREEN CENSUS.json was written before the first Hyperliquid tape existed on disk: {born < first_tape}")
    return all(res) and all(g)


# ───────────────────────────────────────────── F-14-3
def f3():
    picks = ["xyz:NVDA", "xyz:GOLD", "BTC"]
    snap = T.require(picks)
    pin = T.seal_doc()["pin_ms"]
    coins = {m: L.load_hl(snap, m, pin) for m in picks}

    def honest(cs):
        pn = R.Panel(cs)
        out = {st: L.stream_signal(pn, st) for st in ("ALWAYS LONG", "NULL", "TREND BASE", "TREND BASE long/flat",
                                                      "BREAK", "BREAK-LATE", "CARRY-FULL")}
        out["unit"] = {s: R.unit_size(d.close.to_numpy()) for s, d in cs.items()}
        return out

    def peeking(cs):
        out = honest(cs)
        out["NULL"] = {s: (np.sign(np.append(d.close.to_numpy()[1:], np.nan) / d.close.shift(180).to_numpy() - 1) > 0).astype(float)
                       for s, d in cs.items()}
        return out

    def bad(fn):
        full, n = fn(coins), 0
        rng = np.random.default_rng(14)
        for m in picks:
            for Tcut in rng.integers(700, len(coins[m]) - 2, size=4):
                t_ms = int(coins[m].open_time.iloc[Tcut])
                cut = {s: d[d.open_time <= t_ms].reset_index(drop=True) for s, d in coins.items()}
                cut = {s: d for s, d in cut.items() if len(d) >= 2}
                part = fn(cut)
                n += not all(np.array_equal(part[k][s], full[k][s][:len(cut[s])], equal_nan=True) for k in part for s in cut)
        return n
    r, g = bad(peeking), bad(honest)
    say(f"  RED   a 'month' that reads the next close: {r} of 12 cuts differ from the full-history signal: {r > 0}")
    say(f"  GREEN every signal and the unit on {', '.join(picks)}: {g} of 12 cuts differ: {g == 0}")
    return r > 0 and g == 0


# ───────────────────────────────────────────── F-14-4
def f4():
    H1 = 3_600_000
    opens = np.arange(3, dtype=np.int64) * L.MS_4H                       # bars opening 00:00, 04:00, 08:00
    stamps = np.array([h * H1 + 37 for h in range(1, 13)], dtype=np.int64)   # hourly prints, 37 ms after the hour
    rates = np.array([1e-5 * h for h in range(1, 13)])
    want = [sum(rates[0:4]), sum(rates[4:8]), sum(rates[8:12])]          # the print at 04:00:00.037 ends bar 0
    got = R.bar_funding(opens, stamps, rates, "canonical")
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "klines").mkdir(), (t / "funding").mkdir()
        pd.DataFrame({"open_time": opens, "open": 1.0, "high": 1.0, "low": 1.0, "close": 1.0, "volume": 1.0,
                      "trades": 1}).to_parquet(t / "klines" / "HAND_4h.parquet", index=False)
        pd.DataFrame({"funding_time": stamps, "funding_rate": rates, "premium": 0.0}).to_parquet(t / "funding" / "HAND.parquet", index=False)
        via = L.load_hl(t, "HAND")["f"].to_numpy()
    nxt = np.zeros(3)
    np.add.at(nxt, np.minimum(stamps // L.MS_4H, 2), np.where(stamps // L.MS_4H <= 2, rates, 0.0))
    red = not np.allclose(nxt, want, atol=1e-15)
    g = np.allclose(got, want, atol=1e-15) and np.allclose(via, want, atol=1e-15)
    say(f"  RED   the boundary print given to the next bar: {np.round(nxt * 1e5, 6).tolist()} is not {np.round(np.array(want) * 1e5, 6).tolist()}: {red}")
    say(f"  GREEN twelve hourly prints on three bars, summed per bar, the boundary print to the bar that ends there: "
        f"{np.round(via * 1e5, 6).tolist()} (x1e-5): {g}")
    return red and g


# ───────────────────────────────────────────── F-14-5
def f5():
    snap = T.require(["BTC", "ETH"])
    pin = T.seal_doc()["pin_ms"]
    hl = {m: L.load_hl(snap, m, pin) for m in ("BTC", "ETH")}
    SEALS13.require("fwd_20261225", ["BTCUSDT"])
    bn = {"BTCUSDT": R.load_coin(R.SNAPS / "fwd_20261225", "BTCUSDT")}
    wrong, right = RP.map_check(bn["BTCUSDT"], hl["ETH"]), RP.map_check(bn["BTCUSDT"], hl["BTC"])
    red = wrong["corr"] < RP.MAP_MIN
    g = right["corr"] >= RP.MAP_MIN
    say(f"  RED   Binance BTC against Hyperliquid ETH: correlation {wrong['corr']:.3f} on {wrong['common_bars']} bars — "
        f"below 0.9, a wrong map: {red}")
    say(f"  GREEN Binance BTC against Hyperliquid BTC: correlation {right['corr']:.4f}: {g}")
    rep = json.loads((OUT / "REPLAY.json").read_text())
    say(f"  REPORT pairs dropped by the check in the replay: {[w['hyperliquid'] for w in rep['wrong_maps_dropped']] or 'none'}")
    return red and g


# ───────────────────────────────────────────── F-14-6
def f6():
    before = sha((OUT / "READING.json").read_bytes())
    r = subprocess.run([PY, "-B", str(ROOT / "scripts" / "tierc14_reading.py")], capture_output=True, text=True)
    same = sha((OUT / "READING.json").read_bytes()) == before
    g = r.returncode == 3 and "REFUSED" in r.stdout and same
    latch = json.loads((OUT / "READING.latch").read_text())
    g2 = latch["sha256"] == before
    with tempfile.TemporaryDirectory() as t:
        code = ("import sys, shutil; sys.path.insert(0,'scripts'); from pathlib import Path; import tierc14_lib as L; "
                f"t=Path(r'{t}'); (t/'data').mkdir(exist_ok=True); "
                "[shutil.copyfile(L.OUT/x, t/x) for x in ('CENSUS.json','data/SEAL.json')]; L.OUT=t; "
                "import tierc14_reading as M; M.compute=lambda *a, **k: {'panels': {}, 'recomputed': True}; "
                "M.T.seal_doc=lambda: {'pin_ms': 0, 'snapshot': 'x'}; M.T.require=lambda m: Path('.'); M.main([])")
        r2 = sub(code)
        red = r2.returncode == 0 and (Path(t) / "READING.json").exists()
        say(f"  RED   the same script in a scratch folder with no latch goes ahead and computes (a stub): {red}")
        r3 = sub(code)
        g3 = r3.returncode == 3 and "REFUSED" in r3.stdout
        say(f"  GREEN and refuses there too once its latch exists: exit {r3.returncode}: {g3}")
    say(f"  GREEN with READING.latch present: exit {r.returncode} · \"{last(r)}\" · READING.json unchanged "
        f"({before[:16]}…): {g}")
    say(f"  GREEN the latch names the file's sha256: {g2}")
    return red and g and g2 and g3


# ───────────────────────────────────────────── F-14-7
def f7():
    def tape(n, holes):
        o = np.arange(n, dtype=np.int64) * L.MS_4H
        k = pd.DataFrame({"open_time": o, "open": 100.0 + np.arange(n), "high": 101.0 + np.arange(n),
                          "low": 99.0 + np.arange(n), "close": 100.5 + np.arange(n), "volume": 5.0, "trades": 3})
        return k.drop(index=holes).reset_index(drop=True)
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "klines").mkdir(), (t / "funding").mkdir()
        for name, k in (("ONEHOLE", tape(400, [200])), ("MANYHOLES", tape(400, [50, 51, 120, 200, 310])), ("WHOLE", tape(400, []))):
            k.to_parquet(t / "klines" / f"{name}_4h.parquet", index=False)
            pd.DataFrame({"funding_time": np.array([], np.int64), "funding_rate": np.array([], float),
                          "premium": np.array([], float)}).to_parquet(t / "funding" / f"{name}.parquet", index=False)
        keep, dropped = L.load_hl_panel(t, ["ONEHOLE", "MANYHOLES", "WHOLE"])
        d = keep["ONEHOLE"]
        row = d.iloc[200]
        flat = row.open == row.high == row.low == row.close == d.close.iloc[199] and row.volume == 0 and bool(row.filled)
        g = flat and d.attrs["missing"] == 1 and len(d) == 400 and "WHOLE" in keep and keep["WHOLE"].attrs["missing"] == 0
        red = [x["market"] for x in dropped] == ["MANYHOLES"] and "MANYHOLES" not in keep
        try:
            raw = tape(400, [200])
            ok_raw = not (np.diff(raw.open_time.to_numpy()) != L.MS_4H).any()
        except Exception:
            ok_raw = False
        say(f"  RED   the unfilled tape has a gap the ruler would halt on: {not ok_raw}")
        say(f"  RED   a tape with 5 of 400 bars missing (1.25 %) is dropped and listed: {red} {dropped}")
        say(f"  GREEN a tape with 1 of 400 missing: the hole is o=h=l=c={row.close} (the previous close), volume 0, "
            f"counted 1: {g}")
    snap_drops = json.loads((OUT / "READING.json").read_text())["dropped_for_missing_bars"]
    say(f"  REPORT markets dropped from the real panels for missing bars: {[x['market'] for x in snap_drops] or 'none'}")
    pin = T.seal_doc()["pin_ms"]
    xs = T.require(["XMR", "xyz:USAR"])
    raw = pd.read_parquet(xs / "klines" / "XMR_4h.parquet")
    x, u = L.load_hl(xs, "XMR", pin), L.load_hl(xs, "xyz:USAR", pin)
    lead = int((raw.trades == 0).sum())
    z = (int(x.open_time.iloc[0]) == int(raw[raw.trades > 0].open_time.iloc[0]) and x.attrs["bars_before_first_trade"] == lead
         and lead > 0 and u.attrs["missing"] > 0 and bool((u[u.filled].volume == 0).all()))
    say(f"  GREEN a bar the venue serves with zero trades is a missing bar: XMR's {lead} candles from before its first "
        f"trade are not in its tape (it begins {L.iso(int(x.open_time.iloc[0]))}); xyz:USAR's {u.attrs['missing']} "
        f"tradeless bars are counted ({u.attrs['missing_share'] * 100:.2f} %): {z}")
    return (not ok_raw) and red and g and z


# ───────────────────────────────────────────── F-14-8
def f8():
    d = T.seal_doc()
    snap = R.SNAPS / d["snapshot"]
    bad = T.mismatches()
    extra = sorted(set(T.tree(snap)) ^ set(d["files"]))
    rel = "klines/BTC_4h.parquet"
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / rel
        p.parent.mkdir(parents=True)
        b = bytearray((snap / rel).read_bytes())
        b[len(b) // 2] ^= 1
        p.write_bytes(bytes(b))
        red = T.mismatches([rel], Path(t)) == [rel]
        lg = Path(t) / "log.jsonl"
        lg.write_text("".join(json.dumps({"t": 1000.0 + i, "w": 104, "type": "candleSnapshot"}) + "\n" for i in range(11)))
        red2 = H.max_minute(lg)[0] > 1000
    best, n = H.max_minute(snap / "FETCH_LOG.jsonl")
    readers = {}
    for f in ("tierc14_replay.py", "tierc14_sleeping.py", "tierc14_reading.py"):
        src = (ROOT / "scripts" / f).read_text()
        readers[f] = "T.require(" in src and src.index("T.require(") < src.index("load_hl")if "load_hl(" in src[src.index("def main"):] else "T.require(" in src
    g = not bad and not extra and best <= 1000 and all(readers.values())
    say(f"  RED   one bit flipped in a copy of {rel}: the seal check fails it: {red}")
    say(f"  RED   a made-up log with 1,144 weight in one minute is caught: {red2}")
    say(f"  GREEN {d['snapshot']}: {len(d['files'])} files, {len(bad)} fail their seal, {len(extra)} unsealed or missing")
    say(f"  GREEN every result script calls the seal check before it loads a tape: {readers}")
    say(f"  GREEN the fetch log: {n} requests, the busiest rolling minute carried {best} weight (reserved, an upper "
        f"bound) — not above 1,000: {best <= 1000}")
    return red and red2 and g


# ───────────────────────────────────────────── F-14-9
def f9():
    ok = True
    with tempfile.TemporaryDirectory() as t:
        snap = R.SNAPS / T.seal_doc()["snapshot"]
        jobs = (("CENSUS.json", ["tierc14_census.py", f"--raw={snap / 'census'}", f"--out={t}/CENSUS.json"]),
                ("REPLAY.json", ["tierc14_replay.py", f"--out={t}/REPLAY.json"]),
                ("SLEEPING.json", ["tierc14_sleeping.py", f"--out={t}/SLEEPING.json"]))
        for name, cmd in jobs:
            r = subprocess.run([PY, "-B", str(ROOT / "scripts" / cmd[0])] + cmd[1:], capture_output=True, text=True)
            a, b = sha((OUT / name).read_bytes()), sha((Path(t) / name).read_bytes()) if (Path(t) / name).exists() else "absent"
            ok &= a == b
            say(f"  GREEN {name}: first {a} · rerun {b} · identical: {a == b}")
            (Path(t) / name).unlink(missing_ok=True)
        a = (OUT / "REPLAY.json").read_bytes()
        red = sha(a) != sha(a.replace(b"SAME STORY", b"SAME STORX").replace(b"DIFFERENT STORY", b"DIFFERENT STORX"))
        say(f"  RED   one letter changed in a copy changes the digest: {red}")
        say("  NOTE  READING.json is not rerun: it is one look behind its latch (F-14-6). The rerun copies are deleted.")
    return ok and red


# ───────────────────────────────────────────── F-14-10
class Blackhole:
    """A local port that accepts a connection and never answers."""
    def __enter__(self):
        self.s = socket.socket()
        self.s.bind(("127.0.0.1", 0))
        self.s.listen(50)
        self.port = self.s.getsockname()[1]
        self.conns = []
        self.go = True
        def loop():
            while self.go:
                try:
                    self.conns.append(self.s.accept()[0])
                except OSError:
                    return
        threading.Thread(target=loop, daemon=True).start()
        return self

    def __exit__(self, *a):
        self.go = False
        self.s.close()
        for c in self.conns:
            c.close()


def f10():
    spec = ROOT / "research_outputs" / "tierc14" / "SPECS_BREADTH.json"
    job = str(ROOT / "scripts" / "forward_breadth.py")
    res = {}
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        doc = json.loads(spec.read_text())
        doc["first_day_number"] -= 5
        doc["first_day"] = pd.Timestamp(doc["first_day_number"] * R.MS_DAY, unit="ms").strftime("%Y-%m-%d")
        (t / "specs.json").write_text(json.dumps(doc))
        env = lambda led, **k: dict(os.environ, NAIAD_BREADTH_SPECS=str(t / "specs.json"), NAIAD_BREADTH_LEDGER=str(t / led),
                                    NAIAD_BREADTH_STATUS=str(t / "S.md"), NAIAD_BREADTH_LIVE=str(t / "live"),
                                    NAIAD_HL_THROTTLE=str(H.LOG), **k)
        run = lambda e: subprocess.run([PY, "-B", job], capture_output=True, text=True, env=e, timeout=2400)
        rows = lambda led: [json.loads(x) for x in (t / led).read_text().splitlines()][1:]
        r1 = run(env("A.jsonl"))
        a1 = rows("A.jsonl")
        h1 = sha((t / "A.jsonl").read_bytes())
        r2 = run(env("A.jsonl"))
        h2 = sha((t / "A.jsonl").read_bytes())
        n1 = sum(x["book"] == "F1" for x in a1)
        n2 = sum(x["book"] == "F2" for x in a1)
        arith = all(abs(x["net"] - (x["gross"] - x["funding"] - x["cost"] * x["turnover"])) < 1e-15 for x in a1)
        res["rerun"] = r1.returncode == 0 and n1 > 0 and n2 > 0 and r2.returncode == 0 and h1 == h2 and arith
        say(f"  GREEN scratch books opened five days earlier: first run exit {r1.returncode}, {n1} Binance rows and {n2} "
            f"Hyperliquid rows; every row's net = gross - funding - cost x turnover: {arith}")
        say(f"        \"{last(r1)}\"")
        say(f"  GREEN a same-day rerun appends nothing (digest {h1[:16]}… twice): {r2.returncode == 0 and h1 == h2}")
        mid = [x for x in (t / "A.jsonl").read_text().splitlines() if json.loads(x).get("day") != a1[0]["day"]]
        (t / "M.jsonl").write_text("\n".join(mid) + "\n")
        rm = run(env("M.jsonl"))
        res["torn"] = rm.returncode == 1 and "chain is broken" in rm.stdout
        say(f"  GREEN rows cut out of the middle of the ledger: exit {rm.returncode} · \"{last(rm)}\": {res['torn']}")
        lines = (t / "A.jsonl").read_text().splitlines()
        cut = list(lines)                     # the trailing block of the last day (a cut inside the chain would halt)
        while json.loads(cut[-1]).get("day") == a1[-1]["day"]:
            cut.pop()
        (t / "B.jsonl").write_text("\n".join(cut) + "\n")
        r3 = run(env("B.jsonl"))
        again = len((t / "B.jsonl").read_text().splitlines())
        res["red_rows"] = r3.returncode == 0 and again == len(lines) and len(cut) < len(lines)
        say(f"  RED   with the last day's rows removed the next run writes them again ({len(lines) - len(cut)} rows): "
            f"the rows are the guard: {res['red_rows']}")
        bad = json.loads((t / "specs.json").read_text())
        bad["streams"][2]["warmup_bars"] = 599
        (t / "bad.json").write_text(json.dumps(bad))
        r4 = run(dict(env("A.jsonl"), NAIAD_BREADTH_SPECS=str(t / "bad.json")))
        res["doctored"] = r4.returncode == 1 and "REFUSED" in r4.stdout and sha((t / "A.jsonl").read_bytes()) == h1
        say(f"  GREEN a doctored spec (one warm-up changed): exit {r4.returncode} · \"{last(r4)}\": {res['doctored']}")
        r5 = run(env("C.jsonl", NAIAD_HL_URL="http://127.0.0.1:9/info"))
        c = rows("C.jsonl") if (t / "C.jsonl").exists() else []
        res["hl_fails"] = (r5.returncode == 1 and sum(x["book"] == "F1" for x in c) == n1 and not any(x["book"] == "F2" for x in c)
                           and "Hyperliquid: FAILED" in r5.stdout)
        say(f"  GREEN with the Hyperliquid address made unreachable: exit {r5.returncode}, {len(c)} Binance rows written, "
            f"no Hyperliquid row: {res['hl_fails']}")
        say(f"        \"{last(r5)}\"")
        with Blackhole() as bh:
            t0 = time.time()
            r6 = run(env("C.jsonl", NAIAD_HL_URL=f"http://127.0.0.1:{bh.port}/info", NAIAD_BREADTH_TIME_LIMIT="25"))
            took = time.time() - t0
        res["stall"] = r6.returncode == 1 and "GAVE UP" in r6.stdout and took < 90
        say(f"  GREEN with a Hyperliquid that accepts the call and never answers, limit 25 s: ended after {took:.0f} s, "
            f"exit {r6.returncode}: {res['stall']}")
        say(f"        \"{last(r6)}\"")
    import daily_routine as DR
    reg = json.loads((ROOT / "scripts" / "routine_jobs.json").read_text())
    ids = [j["id"] for j in reg["jobs"]]
    order = ids.index("forward_setups") < ids.index("forward_breadth") < ids.index("forward_commit")
    notreq = not next(j for j in reg["jobs"] if j["id"] == "forward_breadth")["required"]
    say(f"  GREEN the routine's registry: forward_setups, then forward_breadth (not required), then forward_commit: "
        f"{order and notreq} — a not-required job that fails does not stop the jobs after it")
    before = {p: sha((ROOT / p).read_bytes()) for p in ("scripts/forward_setups.py", "scripts/tierc13_ruler.py",
                                                         "research_outputs/tierc13/SETUP_SPECS.json")}
    led = ROOT / "research_outputs/forward1/LEDGER_SETUPS.jsonl"
    n0 = len(led.read_text().splitlines())
    head0 = sha(led.read_bytes())
    r7 = subprocess.run([PY, "-B", str(ROOT / "scripts" / "forward_setups.py")], capture_output=True, text=True, timeout=900)
    res["tc13"] = (r7.returncode == 0 and all(sha((ROOT / p).read_bytes()) == v for p, v in before.items())
                   and head0 == sha(b"".join(led.read_bytes().splitlines(keepends=True)[:n0])))
    say(f"  GREEN TC13's job beside it: exit {r7.returncode} · \"{last(r7)}\" · its code and specs unchanged: {res['tc13']}")
    res["order"] = order and notreq
    return all(res.values())


def main():
    names = {"F-14-1 THE OLD RULER": f1, "F-14-2 CENSUS FIRST": f2, "F-14-3 NO PEEKING": f3, "F-14-4 HOURLY FUNDING": f4,
             "F-14-5 THE MAP": f5, "F-14-6 ONE LOOK": f6, "F-14-7 FLAT FILL": f7, "F-14-8 SEALS AND THROTTLE": f8,
             "F-14-9 SAME TWICE": f9, "F-14-10 THE JOB": f10}
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    say("TIER-C14 · FIXTURES · contract exchange/queue/2026-12-25_TC14_APOLLO.md")
    res = {}
    for name, fn in names.items():
        if only and not any(name.startswith(o) for o in only):
            continue
        say(f"\n{name}")
        try:
            res[name] = bool(fn())
        except BaseException as e:                                       # a fixture that raises is a failing fixture
            say("  RAISED " + "".join(traceback.format_exception_only(type(e), e)).strip()[:600])
            res[name] = False
        say(f"  => {'GREEN' if res[name] else 'RED'}")
    say(f"\nSUMMARY {sum(res.values())}/{len(res)} GREEN · " + " · ".join(f"{k.split()[0]} {'GREEN' if v else 'RED'}" for k, v in res.items()))
    if not only:
        (OUT / "FIXTURES_TC14.txt").write_text("\n".join(LOG) + "\n", encoding="utf-8")
    return 0 if all(res.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
