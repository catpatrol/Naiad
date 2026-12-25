#!/usr/bin/env python
"""TIER-C13 · the fixtures F-13-1 .. F-13-9.  Transcript: research_outputs/tierc13/FIXTURES_TC13.txt.

Every fixture is first shown FAILING on a deliberate break (its RED leg); only then is its pass trusted.
Every leg runs; a fixture that raises is a failing fixture.  Exit code 0 only if all nine are GREEN.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R                                  # noqa: E402
import tierc13_seals as SEALS                              # noqa: E402

OUT = ROOT / "research_outputs" / "tierc13"
F1 = ROOT / "research_outputs" / "forward1"
PY = sys.executable
BASE = {  # recorded at the session's start, before any TIER-C13 write
    "forward_refresh.py": "d46dcbd316c0e33b07a09d5beaa5b3b3bfa024dbc8774d066cab3c52da250883",
    "LEDGER_FORWARD1 first 18 lines": "544d1b8d82ffdc3b40b8a2d7d03759736ff5cb4fc6b0f47a3a8b027dd11205c8",
}
LOG = []
ALL_STREAMS = ("ALWAYS LONG", "NULL", "TREND BASE", "BREAK", "BREAK-LATE", "SPRING", "SPRING-LONG-20", "TIDE",
               "CARRY-FULL", "CARRY-TAILS", "CARRY-FULL stale", "CARRY-TAILS stale")


def say(s=""):
    print(s, flush=True)
    LOG.append(s)


def sha_text(b: bytes) -> str:
    import hashlib
    return hashlib.sha256(b).hexdigest()


# ───────────────────────────────────────────── F-13-1
def peek_free(signal_fn, coins, picks) -> int:
    """Number of (coin, T) cuts where a signal on history cut at T differs from the full-history signal."""
    full = signal_fn(coins)
    bad = 0
    for sym, T in picks:
        t_ms = int(coins[sym].open_time.iloc[T])
        cut = {}
        for s, d in coins.items():
            c = d[d.open_time <= t_ms].reset_index(drop=True)
            if len(c) >= 2:
                c.attrs["sym"] = s
                cut[s] = c
        part = signal_fn(cut)
        same = all(np.array_equal(part[k][s], full[k][s][:len(cut[s])], equal_nan=True) for k in part for s in cut)
        bad += not same
    return bad


def honest(coins):
    pn = R.Panel(coins)
    out = {st: pn.signal(st) for st in ALL_STREAMS}
    out["unit"] = {s: R.unit_size(d.close.to_numpy()) for s, d in coins.items()}
    return out


def peeking(coins):
    """The break: a 'month' that reads close[t+1]."""
    out = {}
    for s, d in coins.items():
        c = d.close.shift(-1).fillna(d.close)
        out[s] = (np.nan_to_num(R.month(c.to_numpy())) > 0).astype(float)
    return {"NULL that peeks": out}


def f1():
    coins = R.load_panel(R.HOME5 + R.OTHER12, R.sealed_snap)
    rng = np.random.default_rng(R.SEED)
    picks = [(s, int(t)) for s, d in coins.items() for t in rng.integers(R.WARM + 50, len(d) - 1, size=3)]
    red = peek_free(peeking, coins, picks)
    say(f"  RED   a signal reading close[t+1]: {red} of {len(picks)} cuts differ -> the check FAILS it: {red > 0}")
    bad = peek_free(honest, coins, picks)
    say(f"  GREEN {len(ALL_STREAMS)} streams + the unit, 17 coins x 3 random bars = {len(picks)} cuts: {bad} differ")
    return red > 0 and bad == 0


# ───────────────────────────────────────────── F-13-2
def f2():
    want = {"ALL17": (173889, 2813, 1391, 33045, 87028, 3291, 3666), "HOME5": (70920, 1240, 596, 14379, 36052, 1289, 1467),
            "OTHER12": (102969, 1573, 795, 18666, 50976, 2002, 2199)}
    ok = True
    for name, names in (("ALL17", R.HOME5 + R.OTHER12), ("HOME5", R.HOME5), ("OTHER12", R.OTHER12)):
        pn = R.Panel(R.load_panel(names, R.sealed_snap))
        c = R.counts(pn)
        got = (c["coin_bars_past_warmup"], c["break_events"], c["break_new_holding_periods"], c["held_break"],
               c["held_null"], c["spring20_long_events"], c["spring20_short_events"])
        ok &= got == want[name]
        if name == "ALL17":
            ev21 = sum(int(R.break_events(d, 21)[R.WARM:].sum()) for d in pn.coins.values())
            sp21 = sum(int((R.spring_events(d, 21)[R.WARM:] > 0).sum()) for d in pn.coins.values())
            red = ev21 != want[name][1] and sp21 != want[name][5]
            say(f"  RED   N = 21: BREAK events {ev21} (target 2,813), SPRING long events {sp21} (target 3,291) -> "
                f"does not match: {red}")
            ok &= red
        say(f"  GREEN {name}: {got} == the contract's counts: {got == want[name]}")
    return ok


# ───────────────────────────────────────────── F-13-3
def f3():
    c = [100, 100, 100, 102, 101, 101, 101, 99, 100, 100, 100, 100]
    f = [0, 0, 0, 0.0001, 0, 0.0002, 0, 0.0003, -0.0001, 0, 0, 0]
    s = np.array([0, 0, 1, 1, 1, 0, -1, -1, 0, 0, 0, 0], float)
    hand = [0, 0, 0,
            (102 / 100 - 1) - 0.0001 - 0.0005,      # bar 3: long 1 from flat: the move, minus funding, minus 5 bps
            (101 / 102 - 1),                        # bar 4: long, no funding, no change
            -0.0002,                                # bar 5: long pays positive funding
            -0.0005,                                # bar 6: flat; closing the long cost 5 bps of its size
            -(99 / 101 - 1) + 0.0003 - 0.0005,      # bar 7: short 1: gains the fall, RECEIVES positive funding, 5 bps
            -(100 / 99 - 1) - 0.0001,               # bar 8: short pays negative funding
            -0.0005, 0, 0]                          # bar 9: closing the short cost 5 bps
    d = pd.DataFrame({"close": np.array(c, float), "f": np.array(f, float)})
    net, _g, _p = R.coin_pnl(d, s, "f", unit=1.0)
    flip = d.assign(f=-d.f)
    netf, _g, _p = R.coin_pnl(flip, s, "f", unit=1.0)
    red = not np.allclose(netf[1:], hand[1:], atol=1e-15)
    ok = np.allclose(net[1:], hand[1:], atol=1e-15)
    say(f"  RED   funding sign flipped: bar 5 gives {netf[5]:+.4f} against the hand's {hand[5]:+.4f} -> FAILS: {red}")
    say(f"  GREEN twelve-bar tape equals the hand calculation on every bar (sum {sum(hand):+.10f}): {ok}")
    return red and ok


# ───────────────────────────────────────────── F-13-4
def f4():
    opens = np.arange(6, dtype=np.int64) * R.MS_4H
    ft = np.array([3 * R.MS_4H + 5])                 # 5 ms after the boundary between bar 2 and bar 3
    canon = R.bar_funding(opens, ft, np.array([0.001]), "canonical")
    rev = R.bar_funding(opens, ft, np.array([0.001]), "reviewer")
    d = pd.DataFrame({"close": np.full(6, 100.0), "f": canon, "f_rev": rev})
    s = np.array([0, 1, 0, 0, 0, 0], float)          # long over bar 2 only: held INTO the boundary, flat after
    net, _g, _p = R.coin_pnl(d, s, "f", unit=1.0)
    netr, _g, _p = R.coin_pnl(d, s, "f_rev", unit=1.0)
    paid = lambda x: -(x[2] + 0.0005)                # funding paid over bar 2, net of the entry cost
    ok = canon[2] == 0.001 and abs(paid(net) - 0.001) < 1e-15
    red = rev[3] == 0.001 and abs(paid(netr)) < 1e-15
    say(f"  RED   the reviewer's (-2 ms) rule puts the print on bar {int(np.flatnonzero(rev)[0])}; the position held "
        f"into the instant pays {paid(netr):.4f} -> FAILS: {red}")
    say(f"  GREEN the canonical rule puts it on bar {int(np.flatnonzero(canon)[0])}; that position pays {paid(net):.4f}: {ok}")
    return red and ok


# ───────────────────────────────────────────── F-13-5
def f5():
    rec = OUT / "REPRODUCTION.json"
    tmp = OUT / "_rerun"
    r = subprocess.run([PY, "-B", str(ROOT / "scripts" / "tierc13_audit.py"), f"--out={tmp}"], capture_output=True, text=True)
    a, b = sha_text(rec.read_bytes()), sha_text((tmp / "REPRODUCTION.json").read_bytes())
    doc = json.loads((tmp / "REPRODUCTION.json").read_text())
    doc["readings"]["bootstrap"] += " "               # the break: one byte
    red = sha_text((json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n").encode()) != a
    shutil.rmtree(tmp)
    say(f"  RED   one byte changed in the rerun -> digests differ: {red}")
    say(f"  GREEN first  {a}")
    say(f"        second {b}  (rerun copy deleted: {not tmp.exists()})")
    return red and a == b and r.returncode == 0 and not tmp.exists()


# ───────────────────────────────────────────── F-13-6
def f6():
    ok = True
    with tempfile.TemporaryDirectory() as t:         # RED: without a latch the same command computes
        r = subprocess.run([PY, "-B", str(ROOT / "scripts" / "tierc13_evidence.py"), "--b2", "--rehearse", f"--out={t}"],
                           capture_output=True, text=True)
        red = r.returncode == 0 and (Path(t) / "UNSEEN.json").exists()
        say(f"  RED   no latch (a rehearsal on sealed bars, in a temp folder): it computes -> the latch is what refuses: {red}")
    for name, flag in (("UNSEEN", "--b2"), ("NEWCOINS", "--b3")):
        j, latch = OUT / f"{name}.json", OUT / f"{name}.latch"
        if not (j.exists() and latch.exists()):
            say(f"  NOT READY {name}: no latch yet")
            ok = False
            continue
        before = sha_text(j.read_bytes())
        r = subprocess.run([PY, "-B", str(ROOT / "scripts" / "tierc13_evidence.py"), flag], capture_output=True, text=True)
        last = (r.stdout + r.stderr).strip().splitlines()[-1]
        good = r.returncode != 0 and "REFUSED" in last and sha_text(j.read_bytes()) == before \
            and before in latch.read_text()
        say(f"  GREEN {name}: exit {r.returncode} · \"{last}\" · file unchanged and equal to its latch: {good}")
        ok &= good
    return red and ok


# ───────────────────────────────────────────── F-13-7
def f7():
    ok = True
    a = R.file_sha(ROOT / "scripts" / "forward_refresh.py")
    led = (F1 / "LEDGER_FORWARD1.jsonl").read_bytes().split(b"\n")
    b = sha_text(b"\n".join(led[:18]) + b"\n")
    red = sha_text(b"\n".join(led[:17]) + b"\n") != BASE["LEDGER_FORWARD1 first 18 lines"]
    say(f"  RED   one row fewer -> the ledger digest differs: {red}")
    g1 = a == BASE["forward_refresh.py"] and b == BASE["LEDGER_FORWARD1 first 18 lines"]
    say(f"  GREEN forward_refresh.py {a[:16]}… and the 18 existing rows {b[:16]}… equal the session-start digests: {g1}")
    ok &= red and g1
    led_s, spec = F1 / "LEDGER_SETUPS.jsonl", OUT / "SETUP_SPECS.json"
    if not (led_s.exists() and spec.exists()):
        say("  NOT READY forward_setups: no ledger or specs yet")
        return False
    before = sha_text(led_s.read_bytes())
    r = subprocess.run([PY, "-B", str(ROOT / "scripts" / "forward_setups.py")], capture_output=True, text=True)
    g2 = r.returncode == 0 and sha_text(led_s.read_bytes()) == before and "appended 0 row(s)" in r.stdout
    say(f"  GREEN a same-day rerun of forward_setups: exit {r.returncode} · \"{r.stdout.strip().splitlines()[-1]}\" · "
        f"ledger unchanged: {g2}")
    # the duplicate guard, exercised: a scratch ledger opened six days earlier, on a copy of the live folder
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        subprocess.run(["cp", "-c", "-R", str(Path.home() / ".cache/naiad/setups_live"), str(t / "live")], check=True)
        doc = json.loads(spec.read_text())
        doc["first_day_number"] -= 6
        doc["first_day"] = pd.Timestamp(doc["first_day_number"] * R.MS_DAY, unit="ms").strftime("%Y-%m-%d")
        (t / "specs.json").write_text(json.dumps(doc))
        env = dict(os.environ, NAIAD_SETUPS_SPECS=str(t / "specs.json"), NAIAD_SETUPS_LEDGER=str(t / "L.jsonl"),
                   NAIAD_SETUPS_STATUS=str(t / "S.md"), NAIAD_SETUPS_LIVE=str(t / "live"))
        run = lambda: subprocess.run([PY, "-B", str(ROOT / "scripts" / "forward_setups.py")], capture_output=True, text=True, env=env)
        n = lambda: len((t / "L.jsonl").read_text().splitlines())
        r1 = run(); n1 = n(); h1 = sha_text((t / "L.jsonl").read_bytes())
        r2 = run(); n2 = n(); h2 = sha_text((t / "L.jsonl").read_bytes())
        lines = (t / "L.jsonl").read_text().splitlines()
        (t / "L.jsonl").write_text("\n".join(lines[:-6]) + "\n")          # the break: one day's rows removed
        r3 = run(); n3 = n()
        red2 = r3.returncode == 0 and n3 == n1 and "appended 6 row(s)" in r3.stdout
        g3 = r1.returncode == 0 and n1 > 7 and r2.returncode == 0 and n2 == n1 and h1 == h2 and "appended 0 row(s)" in r2.stdout
        say(f"  RED   scratch ledger with its last day removed: the next run appends 6 again -> the rows are the guard: {red2}")
        say(f"  GREEN scratch ledger opened six days earlier: first run {n1 - 1} rows, rerun appends 0, same digest: {g3}")
        g2 = g2 and g3 and red2
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        doc = json.loads(spec.read_text())
        doc["streams"][2]["rule"]["hold_bars"] = 19                      # doctor the rule, keep the old sha
        (t / "a.json").write_text(json.dumps(doc))
        doc2 = json.loads(spec.read_text())
        doc2["streams"][2]["sha256"] = "0" * 64                          # doctor the sha itself
        (t / "b.json").write_text(json.dumps(doc2))
        shutil.copy(led_s, t / "L.jsonl")
        res = []
        for f in ("a.json", "b.json"):
            env = dict(os.environ, NAIAD_SETUPS_SPECS=str(t / f), NAIAD_SETUPS_LEDGER=str(t / "L.jsonl"),
                       NAIAD_SETUPS_STATUS=str(t / "S.md"))
            r = subprocess.run([PY, "-B", str(ROOT / "scripts" / "forward_setups.py")], capture_output=True, text=True, env=env)
            last = (r.stdout + r.stderr).strip().splitlines()[-1]
            res.append(r.returncode != 0 and "REFUSED" in last and sha_text((t / "L.jsonl").read_bytes()) == before)
            say(f"  GREEN doctored spec ({'rule changed' if f == 'a.json' else 'sha changed'}): exit {r.returncode} · \"{last}\": {res[-1]}")
    return ok and g2 and all(res)


# ───────────────────────────────────────────── F-13-8
verify = SEALS.mismatches


def f8():
    ok = True
    used = {"tc12_20261008": [f"{k}/{s}{x}" for s in R.OTHER12 for k, x in (("klines", "_4h.parquet"), ("funding", ".parquet"))],
            "fwd_20261225": [f"{k}/{s}{x}" for s in R.HOME5 for k, x in (("klines", "_4h.parquet"), ("funding", ".parquet"))]}
    with tempfile.TemporaryDirectory() as t:
        rel = used["tc12_20261008"][0]
        p = Path(t) / rel
        p.parent.mkdir(parents=True)
        raw = bytearray((R.SNAPS / "tc12_20261008" / rel).read_bytes())
        raw[len(raw) // 2] ^= 1
        p.write_bytes(raw)
        red = verify("tc12_20261008", [rel], Path(t)) == [rel]
        say(f"  RED   one bit flipped in a copy of {rel} -> the seal check FAILS it: {red}")
    for name, rels in used.items():
        bad = verify(name, rels)
        say(f"  GREEN {name}: {len(rels)} files read by TIER-C13, {len(rels) - len(bad)} match their seal")
        ok &= not bad
    sp = OUT / "data" / "SEAL.json"
    if not sp.exists():
        say("  NOT READY the new snapshot is not sealed yet")
        return False
    seal = json.loads(sp.read_text())
    bad = verify(seal["snapshot"], list(seal["files"]))
    on_disk = {p.relative_to(R.SNAPS / seal["snapshot"]).as_posix() for p in (R.SNAPS / seal["snapshot"]).rglob("*.parquet")}
    g = not bad and on_disk == set(seal["files"])
    say(f"  GREEN {seal['snapshot']}: sealed at pin {seal['pin']}, {len(seal['files'])} files, all match; no unsealed tape: {g}")
    pc = json.loads((OUT / "data" / "PREFIX_CHECK.json").read_text())
    rev = {s: {k: (v["revised"], v["missing_from_fresh"]) for k, v in r.items()} for s, r in pc.items()
           if any(v["revised"] or v["missing_from_fresh"] for v in r.values())}
    tot = sum(v["sealed_rows"] for r in pc.values() for v in r.values())
    say(f"  REPORT prefix check: {tot:,} sealed OTHER12 rows compared with the fresh fetch; "
        + ("every one reappears unchanged" if not rev else f"REVISED or missing (a finding, not a halt): {rev}"))
    return red and ok and g


# ───────────────────────────────────────────── F-13-9
def f9():
    d = json.loads((OUT / "REPRODUCTION.json").read_text())
    s = d["summary"]
    say(f"  REPORT {s['pass']} of {s['rows']} rows PASS; FAIL: {s['fail'] or 'none'}  (reported, never forced)")
    return True


def main():
    names = {"F-13-1 NO PEEKING": f1, "F-13-2 COUNTS": f2, "F-13-3 ARITHMETIC": f3, "F-13-4 FUNDING INSTANT": f4,
             "F-13-5 SAME TWICE": f5, "F-13-6 ONE LOOK": f6, "F-13-7 THE OLD BOOKS": f7, "F-13-8 SEALS": f8,
             "F-13-9 REPRODUCTION": f9}
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    say("TIER-C13 · FIXTURES · contract exchange/queue/2026-12-25_TC13_APOLLO.md")
    res = {}
    for name, fn in names.items():
        if only and not any(o in name for o in only):
            continue
        say(f"\n{name}")
        try:
            res[name] = bool(fn())
        except BaseException as e:                                       # a fixture that raises is a failing fixture
            say("  RAISED " + "".join(traceback.format_exception_only(type(e), e)).strip())
            res[name] = False
        say(f"  => {'GREEN' if res[name] else 'RED'}")
    say(f"\nSUMMARY {sum(res.values())}/{len(res)} GREEN · " + " · ".join(f"{k.split()[0]} {'GREEN' if v else 'RED'}" for k, v in res.items()))
    if not only:
        (OUT / "FIXTURES_TC13.txt").write_text("\n".join(LOG) + "\n", encoding="utf-8")
    return 0 if all(res.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
