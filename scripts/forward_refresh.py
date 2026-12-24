#!/usr/bin/env python
"""FORWARD-1 · forward_refresh — ride the four frozen books over the bars no rule has seen.

Contract: the FORWARD-1 paste (operator-ratified 2026-12-24), steps 4-6.  Executor HEPHAESTUS.
A daily job of scripts/daily_routine.py; no arguments = the whole refresh:

  --stage=snapshot  pin = the latest CLOSED 4h bar by the VENUE clock (write-once per UTC date);
                    ~/.cache/naiad/snapshots/fwd_<YYYYMMDD> = APFS clone of tc12_20261008, five home
                    assets' 4h + funding extended by REST to the pin (tierc11_data's extend_klines /
                    extend_funding, re-pointed at the clone); F2: old prefixes identical.
  --stage=ride      the vendored TC11-X books (scripts/vendor_tc11x) on that snapshot: F1 and F4 at
                    TC11's pin, then the ride at the new pin; closed campaigns appended once to
                    LEDGER_FORWARD1.jsonl through forward_log; the CSVs; exchange/status/FORWARD.md.

WRITES ONLY: research_outputs/forward1/, the snapshot directory, exchange/status/FORWARD.md.
NOTHING IS SCORED: every tally is UNSCORED until its own book holds n >= the spec's n_min.
Openings, boundaries, cuts, quantiles and n_min are READ from BOOK_SPEC_COMBINED.json, never typed.
Any failed fixture exits non-zero and leaves the previous FORWARD.md in place, except F4: it halts
the fourth book only, so the other three are written, and the job then still exits non-zero.
"""
from __future__ import annotations

import csv
import fcntl
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
SOURCE = SNAPS / "tc12_20261008"
TC11_SNAP = SNAPS / "tc11_20260925"          # the vendored shim proves itself here before re-binding
OUT = ROOT / "research_outputs" / "forward1"
LEDGER = OUT / "LEDGER_FORWARD1.jsonl"
STATUS_MD = ROOT / "exchange" / "status" / "FORWARD.md"
SPEC = ROOT / "research_outputs" / "tierc12" / "forward" / "BOOK_SPEC_COMBINED.json"
T12_LEDGER = ROOT / "research_outputs" / "tierc12" / "forward" / "FORWARD_LEDGER.jsonl"
FREEZE4 = ROOT / "research_outputs" / "tierc12" / "forward" / "BOOK4_FREEZE.json"
T11_LEDGER = ROOT / "research_outputs" / "tierc11" / "forward" / "FORWARD_LEDGER.jsonl"
VENDOR = ROOT / "scripts" / "vendor_tc11x"
HOME5 = ("BTCUSDT", "ETHUSDT", "SOLUSDT", "NEARUSDT", "ZECUSDT")
MS_4H = 14_400_000
CONTROL = {"n": 200, "net_r": 40.807566}      # F1, the paste
GATE = {"kept": 110, "refused": 90}           # F4, the paste
FORWARD_MAX_B = 8192                          # F7
CSV_COLS = ("asset", "entry", "exit", "direction", "r_dist", "mfe_r", "mae_r", "bars", "exit_reason",
            "net_r", "entered_after_unseen_boundary", "entry_open_ms", "exit_open_ms")


def halt(msg: str):
    print(f"HALT: {msg}", flush=True)
    raise SystemExit(1)


def iso(ms: int) -> str:
    return datetime.fromtimestamp(int(ms) / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write_atomic(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, p)


def rec_dir(name: str) -> Path:
    return OUT / "snapshots" / name


def scope() -> list[str]:
    return [f"klines/{s}_4h.parquet" for s in HOME5] + [f"funding/{s}.parquet" for s in HOME5]


# ═════════════════════════════════════════════════════════ STEP 4 · THE SNAPSHOT
def stage_snapshot() -> str:
    """Pin, clone, extend, prove.  Returns the snapshot's name.  A sealed snapshot is re-verified,
    never extended again; an unsealed one (an interrupted run) resumes from each file's own edge."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import tierc11_data as TD                  # guarded: NAIAD_CACHE_DIR must name tc11_20260925 here
    ED, pd, np = TD.ED, TD.pd, TD.np

    server = int(ED._get(ED.REST_BASE + "/fapi/v1/time").json()["serverTime"])
    close = server // MS_4H * MS_4H
    name = "fwd_" + iso(close)[:10].replace("-", "")
    snap, rec = SNAPS / name, rec_dir(name)
    pin_p, seal_p = rec / "AS_OF_PIN.json", rec / "SEAL.json"
    if pin_p.exists():
        pin = json.loads(pin_p.read_text())
        print(f"pin re-read (write-once): {pin['as_of_last_closed_4h']} · {name}")
    else:
        if snap.exists():
            halt(f"{snap} exists without a pin record — refusing to adopt it")
        row = TD._venue_4h_row(close - MS_4H)
        if int(row[6]) != close - 1 or int(row[6]) >= server:
            halt(f"the bar opening {iso(close - MS_4H)} is not closed by the venue clock {iso(server)}")
        pin = {"as_of_last_closed_4h_close_ms": close, "as_of_last_closed_4h": iso(close),
               "as_of_last_closed_4h_open_ms": close - MS_4H, "venue_server_time_ms": server,
               "venue_server_time": iso(server), "venue_kline_of_pinned_bar": row,
               "snapshot": name, "cloned_from": SOURCE.name,
               "law": "the latest 4h bar closed by the venue clock at step start; write-once per UTC date"}
        TD._dump_once(pin, pin_p)
        print(f"PIN {pin['as_of_last_closed_4h']} (venue clock {iso(server)}) · {name}")
    close = int(pin["as_of_last_closed_4h_close_ms"])

    if not snap.exists():
        part = snap.with_name(snap.name + ".cloning")
        if part.exists():
            halt(f"{part} is left from an interrupted clone — remove it by hand, then re-run")
        subprocess.run(["cp", "-c", "-R", "-p", str(SOURCE), str(part)], check=True)   # -c: clonefile
        os.replace(part, snap)

    # every write below goes through engine.data, whose cache_dir() reads the env on each call
    TD.SNAPSHOT = snap
    os.environ["NAIAD_CACHE_DIR"] = str(snap)
    TD._assert_bound()

    pre = {"files": {}}
    for rel in scope():
        col, cols = (("open_time", TD.KLINE_COLS) if rel.startswith("klines/")
                     else ("funding_time", TD.FUNDING_COLS))
        d = pd.read_parquet(SOURCE / rel).sort_values(col)
        pre["files"][rel] = {"file_sha256": sha(SOURCE / rel), "rows": int(len(d)),
                             "last_ms": int(d[col].max()), "content_sha": TD.frame_sha(d, cols)}
    if not seal_p.exists():
        with TD.CallLog(rec, "fetch"):
            for s in HOME5:
                a = {"stem": s, "symbol": s, "venue": "BINANCE_USDTM"}
                r = TD.extend_klines(a, "4h", pin, rec, pre)
                if not r["complete"]:
                    halt(f"{s} 4h: edge {iso(r['edge'])} is short of {iso(r['target'])}")
                first = int(pd.read_parquet(TD.kline_path(s, "4h"), columns=["open_time"]).open_time.min())
                TD.extend_funding(a, pin, first, rec)

    # F2 · PREFIX, on every tape of the snapshot
    bad = [r["file"] for r in TD.verify_prefixes(pre) if not r["ok"]]
    src = sorted(p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob("*.parquet"))
    got = sorted(p.relative_to(snap).as_posix() for p in snap.rglob("*.parquet"))
    bad += sorted(set(src) ^ set(got))
    bad += [rel for rel in src if rel not in pre["files"] and sha(SOURCE / rel) != sha(snap / rel)]
    if bad:
        halt(f"F2 PREFIX: {name} differs from {SOURCE.name} on {bad}")
    files = {}
    for rel in scope():
        kl = rel.startswith("klines/")
        d = pd.read_parquet(snap / rel)
        t = d["open_time" if kl else "funding_time"].to_numpy(np.int64)
        new = t[t > pre["files"][rel]["last_ms"]]
        edge = np.concatenate([[pre["files"][rel]["last_ms"]], new])
        if kl and (int(t[-1]) != close - MS_4H or (np.diff(edge) != MS_4H).any()):
            halt(f"{rel}: the appended bars are not contiguous to the pin")
        # funding settles at most 8h apart on these five; a wider hole is a missing print
        if not kl and ((np.diff(edge) > 8 * 3_600_000 + 60_000).any() or close - int(t[-1]) > 8 * 3_600_000):
            halt(f"{rel}: a funding print is missing between {iso(edge[0])} and the pin")
        files[rel] = {"sha256": sha(snap / rel), "rows": int(len(d)), "rows_added": int(len(new)),
                      "last": iso(t[-1])}
    if seal_p.exists():
        if json.loads(seal_p.read_text())["files"] != files:
            halt(f"{name} moved after it was sealed")
    else:
        TD._dump_once({"snapshot": name, "pin": pin["as_of_last_closed_4h"], "files": files,
                       "tapes_identical_to_source": len(src) - len(files),
                       "tapes_extended_prefix_identical": len(files)}, seal_p)
    n4 = files["klines/BTCUSDT_4h.parquet"]["rows_added"]
    print(f"F2 PREFIX PASS · {len(src) - len(files)} tapes byte-identical, {len(files)} extended with "
          f"identical prefixes · +{n4} 4h bars per asset")
    return name


# ═════════════════════════════════════════════════════════ STEP 5 · THE RIDE
def load_vendored():
    """The four vendored modules, each from its own FILE: scripts/ also gains tc11x_*.py when the
    operator merges tierc11x, and a path search would then find the wrong copy."""
    orig = {ln.split()[1].rsplit("/", 1)[-1]: ln.split()[0]
            for ln in (VENDOR / "SHA256_ORIGINAL.txt").read_text().splitlines()}
    mods = {}
    for n in ("tc11x_data", "tc11x_env", "tc11x_books", "tc11x_forward"):
        p = VENDOR / f"{n}.py"
        txt = p.read_text(encoding="utf-8")          # undo the declared path hunks -> X's own bytes
        back = txt.replace("\nROOT = Path(__file__).resolve().parents[2]\n",
                           "\nROOT = Path(__file__).resolve().parents[1]\n", 1).replace(
            '\nOUT = Path(__file__).resolve().parent / "records" / "tierc11x"\n',
            '\nOUT = ROOT / "research_outputs" / "tierc11x"\n', 1)
        if hashlib.sha256(back.encode("utf-8")).hexdigest() != orig[f"{n}.py"]:
            halt(f"vendored {n}.py is not X's file plus the declared path hunks")
        sp = importlib.util.spec_from_file_location(n, p)
        m = importlib.util.module_from_spec(sp)
        sys.modules[n] = m
        sp.loader.exec_module(m)
        mods[n] = m
    return mods["tc11x_env"], mods["tc11x_books"], mods["tc11x_forward"]


def rebind(E, B, F, snap: Path, pin_file: Path, pin_ms: int) -> None:
    """Point the proven shim at the new snapshot and pin.  The shim has just asserted itself on
    TC11's; no bar has been read, so no memo can hold the old tape — asserted here."""
    memos = {"T5._FRAMES": E.T5._FRAMES, "T8._SERIES": E.T8._SERIES, "T9._RA": E.T9._RA,
             "T6._WALL": E.T6._WALL, "LAB._TIDE": E.LAB._TIDE, "TP._OPEN": E.TP._OPEN}
    held = [k for k, v in memos.items() if v]
    if held:
        halt(f"REBIND: bar memos already filled: {held}")
    old = str(E.SNAPSHOT)
    os.environ["NAIAD_CACHE_DIR"] = str(snap)
    mods = [m for _n, m in E._estate_modules()] + [E, B, F]
    for m in mods:
        for k, v in list(vars(m).items()):
            if isinstance(v, Path) and str(v).startswith(old):
                setattr(m, k, Path(str(snap) + str(v)[len(old):]))
    E.TP._SUB.clear()
    E.TP.AS_OF_PIN = pin_file
    for m in (E, B, F):
        m.PIN_MS, m.PIN_ISO = pin_ms, iso(pin_ms)
    left = [f"{m.__name__}.{k}" for m in mods for k, v in vars(m).items()
            if isinstance(v, Path) and str(v).startswith(old)]
    if left or E.TP.stage_d_pin() != pin_ms or E.TP.substrate()["substrate"] != snap.name:
        halt(f"REBIND: not wholly on {snap.name} (left: {left})")


def ride(B, F, pin_ms: int) -> tuple[dict, dict]:
    """F.ride_at (the vendored F-CTRL path), plus mae_r off the same Trade objects."""
    kept, ov, o9 = {}, B.v6_book, B.trg912_book
    B.v6_book = lambda lo, hi: kept.setdefault("v6", ov(lo, hi))
    B.trg912_book = lambda lo, hi: kept.setdefault("trg912", o9(lo, hi))
    try:
        R = F.ride_at(pin_ms)
    finally:
        B.v6_book, B.trg912_book = ov, o9
    mae = {b: {(str(t.symbol), int(t.entry_ms)): float(t.mae_r) for t in kept[b]} for b in kept}
    return R, mae


def refused_by(spec: dict, r: dict) -> list[str]:
    """Which clauses of the fourth book's gate refuse a v6 row: OLD and/or stale, from the spec."""
    g = spec["books"]["gated-v6-combined"]["gate"]["components"]
    col = f"tide_trailing_edge_q{round(100 * max(g['old']['band_quantiles']))}"
    if r[col] is None or r["tide_band"] is None:
        halt(f"GATE: {r['symbol']} {iso(r['entry_ms'])} has no trailing edge — the gate cannot decide")
    old = float(r["tide_streak_entry"]) >= float(r[col])
    if old != (r["tide_band"] == g["old"]["code"]):
        halt(f"GATE: the {col} test and band {r['tide_band']} disagree at {r['symbol']} {iso(r['entry_ms'])}")
    return ["OLD"] * old + ["stale"] * (int(r["lag"]) >= int(g["stale"]["cut"]["value"]))


def tally(rows: list[dict], T5, seed: int) -> dict:
    v = [float(r["net_r"]) for r in rows]
    if not v:
        return {"n": 0}
    out = {"n": len(v), "sum": sum(v), "mean": sum(v) / len(v), "strip_best_sum": sum(v) - max(v),
           "n_assets": len({r["symbol"] for r in rows})}
    if len(v) >= 5:
        ci = T5._ci_from(T5.cluster_boot(v, [r["symbol"] for r in rows], seed=seed), out["mean"])
        out["ci90"] = [ci["lo"], ci["hi"]]
    return out


def stage_ride(name: str) -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    snap, rec = SNAPS / name, rec_dir(name)
    pin_file = rec / "AS_OF_PIN.json"
    pin = int(json.loads(pin_file.read_text())["as_of_last_closed_4h_close_ms"])
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    order, opening, n_min = spec["book_order"], int(spec["opening"]["ms"]), int(spec["n_min"])
    b4 = order[-1]
    tc11_pin = int(spec["scored_window_end_ms"])
    bound = {b: (int(spec["flags"]["step_q"]["instant_ms"]) if b == b4 else tc11_pin) for b in order}
    drift = [p for p, s in spec["path_modules"].items() if sha(ROOT / p) != s]
    if drift:
        halt(f"the frozen books' code moved: {drift}")

    # read before the vendored shim arms its hook, which (rightly, for X) admits no TC11 ledger read
    t11 = T11_LEDGER.read_bytes()
    if hashlib.sha256(t11).hexdigest() != spec["ancestors"]["tc11_ledger"]["sha256"]:
        halt("TC11's forward ledger is not the file the spec cites")
    tc11_head = json.loads(t11.decode("utf-8").splitlines()[-1])["line_sha256"]

    E, B, F = load_vendored()
    FL = F.FL
    rebind(E, B, F, snap, pin_file, pin)
    if tuple(order[:3]) != F.BOOK_ORDER or tuple(E.CLASSIC5) != HOME5:
        halt("the vendored books or panel are not the spec's")
    fx = [f"as_of_last_closed_4h: {iso(pin)} · snapshot {name}"]

    # F1 · CONTROL and F4 · GATE, on the NEW tape cut back to TC11's pin
    C, _ = ride(B, F, tc11_pin)
    base = C["rows"]["v6"]
    # TC11 filed its journal at 6 dp per row and 40.807566 is the sum of those rows; at full float the
    # same book sums to 40.807565.  The book shas below are the exact test (repr of every net_r).
    n, s = len(base), round(sum(round(r["net_r"], 6) for r in base.values()), 6)
    want = json.loads((VENDOR / "records/tierc11x/forward/BOOK_SPECS.json").read_text())["x_found_books"]["book_sha"]
    same = all(C["book_sha"][k] == want[k] for k in ("v6", "trg912"))
    ok = n == CONTROL["n"] and s == CONTROL["net_r"] and same
    fx.append(f"F1 CONTROL {'PASS' if ok else 'HALT'} · v6 at {iso(tc11_pin)}: n {n}, sum net_r {s:.6f} · "
              f"book shas (v6, trg912) equal TC11-X's: {same}")
    print(fx[-1])
    if not ok:
        halt("F1 CONTROL: the v6 ride does not reproduce TC11")
    ref = [k for k, r in base.items() if refused_by(spec, r)]
    kept_r = sum(r["net_r"] for k, r in base.items() if k not in set(ref))
    gate_ok = len(ref) == GATE["refused"] and n - len(ref) == GATE["kept"]
    fx.append(f"F4 GATE {'PASS' if gate_ok else 'HALT (that book only)'} · kept {n - len(ref)} "
              f"({kept_r:+.4f} R) / refused {len(ref)} of {n}")
    print(fx[-1])

    # THE RIDE at the new pin
    R, mae = ride(B, F, pin)
    if R["lo"] != int(spec["pool_lo_ms"]):
        halt("the trailing pool's lower bound moved — past entries would re-band")
    fwd = F.forward_books(R, opening)
    live = order if gate_ok else order[:3]
    if gate_ok:
        fwd[b4] = {k: dict(r, book=b4) for k, r in fwd["v6"].items() if not refused_by(spec, r)}
    for b in live:
        m = mae["trg912" if b == "trg912" else "v6"]
        for k, r in fwd[b].items():
            r.update(mae_r=m[k], entered_after_unseen_boundary=int(r["entry_close_ms"]) > bound[b])
    stray = sorted(p for p, c in E.opened_paths().items()
                   if "/naiad/snapshots/" in p and f"/{name}/" not in p)
    if stray:
        halt(f"the ride opened tapes outside {name}: {stray[:3]}")

    # THE LEDGER
    genesis = {"kind": "genesis", "ledger": "LEDGER_FORWARD1", "contract": "FORWARD-1, ratified 2026-12-24",
               "books": order, "book_spec_sha256": sha(SPEC), "opening_ms": opening, "n_min": n_min,
               "unseen_boundary_ms": bound, "vendored_from": "tierc11x 7b24f83",
               "cites": {"tc11_head": tc11_head,
                         "x_head": FL.last_sha(VENDOR / "records/tierc11x/forward/FORWARD_LEDGER.jsonl"),
                         "tc12_head": FL.last_sha(T12_LEDGER)}}
    if genesis["cites"]["tc11_head"] != spec["ancestors"]["tc11_ledger"]["head_line_sha256"] \
            or genesis["cites"]["x_head"] != spec["ancestors"]["x_ledger"]["head"]:
        halt("an ancestor ledger's head is not the one the spec cites")
    if not LEDGER.exists():
        F.append(LEDGER, [genesis])
    v = FL.verify_chain(LEDGER)
    if not v["ok"]:
        halt(f"F5 CHAIN: line {v['first_bad_line']}: {v['reason']}")
    lines = FL.read_lines(LEDGER)
    if F.body_of(lines[0]) != genesis:
        halt("the ledger's genesis is not this spec's")
    refreshes = [x for x in lines if x["kind"] == "refresh"]
    if refreshes and pin < refreshes[-1]["pin_ms"]:
        halt(f"the pin {iso(pin)} is behind the last refresh {refreshes[-1]['pin']}")
    done = {(x["book"], x["symbol"], x["entry_ms"]): x for x in lines if x["kind"] == "row"}
    bodies, opens, per = [], {}, {}
    for b in live:
        closed, open_keys = F.split_closed(fwd[b])
        opens[b] = [fwd[b][k] for k in open_keys]
        for (bk, sym, ms), line in done.items():
            if bk == b and closed.get((sym, ms)) != F.body_of(line):
                halt(f"an appended row re-derives differently: {b} {sym} {iso(ms)}")
        seq = sorted(closed.values(), key=lambda r: (r["entry_close_ms"], r["symbol"]))
        if any(r["entry_close_ms"] <= opening for r in seq):
            halt("F3 UNSEEN: a campaign entered at or before the opening")
        per[b] = seq
        bodies += [r for r in seq if (b, r["symbol"], r["entry_ms"]) not in done]
    again = bool(refreshes) and refreshes[-1]["pin_ms"] == pin
    if again and bodies:
        halt(f"a second refresh at {iso(pin)} would append {len(bodies)} row(s)")
    if not again:
        F.append(LEDGER, bodies + [{
            "kind": "refresh", "pin_ms": pin, "pin": iso(pin), "snapshot": name,
            "n_appended": {b: len(per[b]) for b in live},
            "open": {b: [[r["symbol"], r["entry_ms"]] for r in opens[b]] for b in live},
            "halted_books": [b for b in order if b not in live]}])
    v = FL.verify_chain(LEDGER)
    if not v["ok"]:
        halt(f"F5 CHAIN: line {v['first_bad_line']}: {v['reason']}")
    n_un = {b: sum(r["entered_after_unseen_boundary"] for r in per[b]) for b in live}
    fx.append("F3 UNSEEN PASS · every appended entry close > " + iso(opening) + " · unseen "
              + ", ".join(f"{b} {n_un[b]}" for b in live))
    fx.append(f"F5 CHAIN PASS · {v['checked']} lines · head {v['head']}")
    print(f"appended this run: {len(bodies)} row(s) · ledger lines {v['checked']}")

    # THE CSVs
    for b in live:
        p = OUT / f"CAMPAIGNS_{b}.csv"
        with open(p.with_name(p.name + ".tmp"), "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(CSV_COLS)
            for r in per[b]:
                w.writerow([r["symbol"], iso(r["entry_close_ms"]), iso(r["exit_close_ms"]),
                            "long" if r["direction"] > 0 else "short", r["r_dist"], r["mfe_r"], r["mae_r"],
                            r["bars_held"], r["exit_reason"], r["net_r"],
                            r["entered_after_unseen_boundary"], r["entry_ms"], r["exit_ms"]])
        os.replace(p.with_name(p.name + ".tmp"), p)

    # STEP 6 · THE STATUS
    freeze = int(json.loads(FREEZE4.read_text())["committer_time_ms"])
    stats = {b: {"appended": tally(per[b], E.T5, E.SEED), "n_open": len(opens[b]),
                 "unseen": tally([r for r in per[b] if r["entered_after_unseen_boundary"]], E.T5, E.SEED),
                 "opened_unseen": sum(r["entered_after_unseen_boundary"] for r in opens[b])} for b in live}
    if gate_ok:
        stats[b4]["n_after_book_frozen"] = sum(r["entry_close_ms"] > freeze for r in per[b4])
    write_atomic(OUT / "STATUS.json", json.dumps(
        {"pin": iso(pin), "snapshot": name, "books": stats, "refused": {
            f"{k[0]} {iso(k[1])}": refused_by(spec, r) for k, r in sorted(fwd["v6"].items())
            if refused_by(spec, r)}}, indent=1, sort_keys=True) + "\n")
    md = render(spec, pin, name, live, per, opens, stats, bound, v["head"], n_min, fx)
    size = len(md.encode("utf-8"))
    if size > FORWARD_MAX_B:                     # point to the files; never cut a row out of a list
        md = render(spec, pin, name, live, per, opens, stats, bound, v["head"], n_min, fx, pointers=True)
        size = len(md.encode("utf-8"))
    if size > FORWARD_MAX_B:
        halt(f"F7 BOX: FORWARD.md would be {size} B")
    fx.append(f"F7 BOX PASS · FORWARD.md <= {FORWARD_MAX_B:,} B")
    write_atomic(OUT / "FIXTURES_FORWARD1.txt", "\n".join(fx) + "\n")
    write_atomic(STATUS_MD, md)
    print(f"wrote exchange/status/FORWARD.md · {size} B")
    if not gate_ok:
        halt(f"F4 GATE: {b4} is halted (kept {n - len(ref)} / refused {len(ref)}); the other three are written")


# ═════════════════════════════════════════════════════════ STEP 6 · FORWARD.md
def render(spec, pin, name, live, per, opens, stats, bound, head, n_min, fx, pointers=False) -> str:
    def f(x, nd=3):
        return "—" if x is None else f"{x:+.{nd}f}"

    def word(n):
        return "**UNSCORED**" if n < n_min else f"n ≥ {n_min}: needs a filed registration to be scored"

    def ci(t):
        return f"[{t['ci90'][0]:+.2f}, {t['ci90'][1]:+.2f}] ({t['n_assets']} assets)" if "ci90" in t else "n < 5"

    L = ["# FORWARD — the four frozen books on bars no rule saw", "",
         f"pin: {iso(pin)} · snapshot `{name}`",
         f"generated: {iso(time.time() * 1000)}", "",
         f"Not a result. No book is scored before its own n reaches {n_min}. R = net of fees and funding.", "",
         "| book | rows | n | Σ net R | mean | Σ without best | asset-cluster 90 % of mean | open | status |",
         "|---|---|---:|---:|---:|---:|---|---:|---|"]
    for b in spec["book_order"]:
        if b not in live:
            L.append(f"| {b} | HALTED: the gate no longer reproduces TC11 (F4) | | | | | | | |")
            continue
        s = stats[b]
        for lab, t, o in (("appended", s["appended"], s["n_open"]), ("unseen", s["unseen"], s["opened_unseen"])):
            L.append(f"| {b} | {lab} | {t['n']} | {f(t.get('sum'))} | {f(t.get('mean'))} | "
                     f"{f(t.get('strip_best_sum'))} | {ci(t)} | {o} | {word(t['n'])} |")
    L += ["", f"- **appended** = closed, entry bar closed after {spec['opening']['iso']} (the opening).",
          f"- **unseen** = the same, after {iso(bound['v6'])}; after {iso(bound[spec['book_order'][-1]])} for "
          f"{spec['book_order'][-1]}.",
          "- The two gated books are v6 minus refused rows, so the books share campaigns: never add them up."]
    if "n_after_book_frozen" in stats.get(spec["book_order"][-1], {}):
        L.append(f"- {spec['book_order'][-1]}'s own spec counts only entries after its freeze commit: "
                 f"n {stats[spec['book_order'][-1]]['n_after_book_frozen']}.")
    L += ["", "## Campaigns", ""]
    if pointers:
        L.append("The list outgrew this file. Every row, uncut: "
                 + " · ".join(f"`research_outputs/forward1/CAMPAIGNS_{b}.csv`" for b in live) + ".")
    else:
        short = dict(zip(spec["book_order"], ("v6", "912", "old", "comb")))
        L += ["Books: v6 · 912 = trg912 · old = gated-v6-oldtide · comb = gated-v6-combined; `*` = unseen for "
              "that book. Times are bar closes, UTC.", "",
              "| asset | side | entry | exit | why | net R | MFE | MAE | books |", "|---|---|---|---|---|---:|---:|---:|---|"]
        merged: dict = {}
        for b in live:
            for r in per[b] + opens[b]:
                # one line per identical campaign: v6 and 9/12 may enter on one bar yet ride differently
                k = (r["entry_close_ms"], r["symbol"], r["exit_ms"], r["exit_reason"], r["net_r"])
                merged.setdefault(k, (r, []))[1].append(
                    short[b] + ("*" if r["entered_after_unseen_boundary"] else ""))
        for _k, (r, bs) in sorted(merged.items(), key=lambda kv: kv[0]):
            op = r["exit_reason"] == "corridor_end"
            L.append(f"| {r['symbol'][:-4]} | {'long' if r['direction'] > 0 else 'short'} | "
                     f"{iso(r['entry_close_ms'])[:13]} | {'OPEN' if op else iso(r['exit_close_ms'])[:13]} | "
                     f"{'marked to pin' if op else r['exit_reason']} | {r['net_r']:+.3f} | {r['mfe_r']:+.2f} | "
                     f"{r['mae_r']:+.2f} | {' '.join(bs)} |")
        if not merged:
            L.append("| none | | | | | | | | |")
    L += ["", "## Proof", "", f"- ledger `research_outputs/forward1/LEDGER_FORWARD1.jsonl` · head `{head[:16]}…`"]
    L += [f"- {x}" for x in fx[1:3]]
    return "\n".join(L) + "\n"


def main(argv: list[str]) -> int:
    opt = dict(a.lstrip("-").split("=", 1) for a in argv if "=" in a)
    if opt.get("stage") == "snapshot":
        write_atomic(OUT / ".current", stage_snapshot())
        return 0
    if opt.get("stage") == "ride":
        stage_ride(opt["snapshot"])
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / ".lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            halt("another forward_refresh is running")
        # two processes: the loaders bind their snapshot at import and cannot be moved afterwards
        env = dict(os.environ, NAIAD_CACHE_DIR=str(TC11_SNAP), PYTHONDONTWRITEBYTECODE="1")
        me = [sys.executable, "-B", str(Path(__file__).resolve())]
        name = opt.get("snapshot")
        if name is None:
            rc = subprocess.run(me + ["--stage=snapshot"], env=env, stderr=subprocess.STDOUT).returncode
            if rc:
                return rc
            name = (OUT / ".current").read_text()
        # the vendored shim prints an audit report at exit, after any HALT line, and the routine
        # reports only the last line it hears: keep the whole output, and say the reason last
        p = subprocess.run(me + ["--stage=ride", f"--snapshot={name}"], env=env, text=True,
                           encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(p.stdout, end="", flush=True)
        write_atomic(OUT / "last_ride.log", p.stdout)
        if p.returncode:
            said = [x for x in p.stdout.splitlines() if x.strip()]
            why = ([x for x in said if x.startswith("HALT:")]
                   or [x for x in said if not x.startswith(("TC11-X-AUDIT", "  ALLOW", "  BLOCKED"))]
                   or said or ["no output"])
            print(f"exit {p.returncode} · {why[-1]}", flush=True)
        return p.returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
