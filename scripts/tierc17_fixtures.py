#!/usr/bin/env python
"""TIER-C17 · the fixtures, F-17-1 … F-17-11, in one pass.

  nice -n 10 ~/venvs/naiad/bin/python -B scripts/tierc17_fixtures.py        all eleven, in order; writes the transcript
                                                                             research_outputs/tierc17/FIXTURES_TC17.txt
  nice -n 10 ~/venvs/naiad/bin/python -B scripts/tierc17_fixtures.py 3 4    those only; no transcript is written

Each is shown FAILING on a deliberate break (its red leg) before its pass is trusted; every leg runs; a fixture that
raises is RED.  Scratch files are removed by their full path.  Nothing is started from three minutes before to five
minutes after a four-hour UTC close."""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import fnmatch
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc17_breaks as K  # noqa: E402
import tierc17_gate as G  # noqa: E402
import tierc17_latch as LT  # noqa: E402
import tierc17_rebuild as D  # noqa: E402
import tierc17_rules as B  # noqa: E402
import tierc17_toy as T  # noqa: E402

OUT = G.OUT
HOME = Path.home()
SNAPS = HOME / ".cache" / "naiad" / "snapshots"
SEALED = ("fwd_20261225", "tc12_20261008", "tc13_20261225")
PY = sys.executable
GATE_HEAD = "1aa64f4"
MANIFEST = ("exchange/queue/2027-01-02_TC17_APOLLO.md", "exchange/reports/BUILD_*_TC17.md", "scripts/tierc17_*.py",
            "research_outputs/tierc17/*", "exchange/status/LEDGER_APOLLO.md")
NEVER_WRITTEN = (HOME / "NaiadEngine", HOME / "venvs", ROOT / "_reviewer_box", SNAPS, HOME / "Library" / "Keychains")
WHOLE = tuple(range(1, 12))


def sha(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


class Legs:
    """Counts the legs of one fixture: green legs must hold, red legs must be seen to fail."""

    def __init__(self, say):
        self.say, self.ok, self.green, self.red = say, True, 0, 0

    def holds(self, cond, text):
        self.green += 1
        self.ok &= bool(cond)
        self.say(f"  {'ok ' if cond else 'BAD'} {text}")

    def fails(self, seen, text):
        self.red += 1
        self.ok &= bool(seen)
        self.say(f"  {'red leg fails, as it must' if seen else 'BAD: the red leg did not fail'}: {text}")


def halted(f, *a) -> str:
    try:
        f(*a)
    except SystemExit as e:
        return str(e)
    return ""


def stat_list() -> list:
    out = []
    for s in SEALED:
        for p in sorted((SNAPS / s).rglob("*")):
            st = p.stat()
            out.append((str(p), st.st_size, st.st_mtime_ns))
    return out


STATS = {}


def rebuilt() -> dict:
    return json.loads((OUT / "REBUILD.json").read_text())


# ═════════════════════════════════════════════════════════
def fixture_1(say):
    """SEALS AND HASHES: the gate's checks pass before any read; no snapshot is written"""
    L = Legs(say)
    STATS["before"] = stat_list()
    for key, want, what in (("ruler", G.RULER_SHA, "the ruler"), ("rules16", G.RULES16_SHA, "scripts/tierc16_rules.py"),
                            ("sums", G.SUMS_SHA, "SHA256SUMS")):
        e = halted(G.check, {key: "0" * 64})
        L.fails(e.startswith("HALT") and want in e, f"a doctored hash of {what}: {e[:110]}…")
    lines = G.check()
    for x in lines:
        say("     " + x)
    L.holds(len(lines) == 10, f"the gate's {len(lines)} checks hold")
    return L


def closing_1(say, L):
    after = stat_list()
    L.holds(after == STATS["before"], f"after everything else has run, the {len(after)} files and folders of the three "
                                      "sealed snapshots have the size and time they had before")
    bad = write_lines(SNAPS)
    L.holds(not bad, f"the logs of opened paths show {len(bad)} snapshot path(s) opened for writing")


def fixture_2(say):
    """THE TAPES ARE THE TAPES MEANT"""
    L = Legs(say)
    lines = D.tape_lines()
    ln = next(x for x in lines if x["symbol"] == "ORDIUSDT")
    cut = D.tape_faults(D.load("ORDIUSDT").iloc[:-1], ln)
    L.fails(bool(cut) and all(x.startswith("ORDIUSDT") for x in cut), f"ORDI cut by its last bar: {'; '.join(cut)}")
    n = sum(not D.tape_faults(D.load(x["symbol"]), x) for x in lines)
    L.holds(n == 47 and len(lines) == 47, f"{n} of {len(lines)} tapes agree with TAPES.txt: bars, first and last open_time exactly, "
                                          "both sums to nine significant digits")
    return L


def toy_diffs(rules) -> list:
    return [k for k, s in T.compare(json.loads(T.text_of(T.compute(rules))), T.answers()) if not s]


def red(L, name, must, kind):
    """One deliberate break: `must` is the key (or the beginning of a key) the contract says it fails."""
    bad = [k for k in toy_diffs(K.broken(name)) if k.startswith("TOY.") == (kind == "figures")]
    hit = [k for k in bad if k == must or (must.endswith(".") and k.startswith(must))]
    L.fails(bool(hit), f"{K.BREAKS[name].__doc__.strip()} {len(bad)} {kind} differ, {hit[0] if hit else 'NOT ' + must} among them"
                       + (f" ({', '.join(bad[:8])}{' …' if len(bad) > 8 else ''})" if bad else ""))


def fixture_3(say):
    """THE TOY'S LISTS"""
    L = Legs(say)
    for name, must in (("check_at_every_row", "trades_PX_3_0"), ("stop_before_clock", "trades_CS_2"),
                       ("floor_moved_every_close", "floor_F6_P6"), ("floor_ideal_from_row_t", "floor_F6_P6"),
                       ("ratchet_armed_by_high", "trades_R_2_0"), ("trail_no_way_back", "bt_4")):
        red(L, name, must, "lists")
    res = [(k, s) for k, s in T.compare(json.loads(T.text_of(T.compute())), T.answers()) if not k.startswith("TOY.")]
    for k, s in res:
        say(f"     {'the same' if s else 'DIFFERS '} {k}")
    kinds = {p: sum(k.startswith(p) for k, _ in res) for p in ("trades_", "taken_", "floor_", "bt_", "shock_")}
    L.holds(len(res) == 76 and all(s for _, s in res) and kinds == {"trades_": 45, "taken_": 6, "floor_": 10, "bt_": 7, "shock_": 6},
            f"{sum(s for _, s in res)} of {len(res)} lists and counts reproduced exactly ({', '.join(f'{v} {k}…' for k, v in kinds.items())})")
    return L


def fixture_4(say):
    """THE TOY'S FIGURES"""
    L = Legs(say)
    for name, must in (("floor_money_left_out", "TOY.B.F6_P6."), ("band_over_every_row", "TOY.S.BOOK."),
                       ("adj_left_out", "TOY.K.TG_2.sharpe"), ("shock_row_unwalled", "TOY.B.SH2.")):
        red(L, name, must, "figures")
    res = [(k, s) for k, s in T.compare(json.loads(T.text_of(T.compute())), T.answers()) if k.startswith("TOY.")]
    L.holds(len(res) == 886 and all(s for _, s in res), f"{sum(s for _, s in res)} of {len(res)} figures SAME")
    return L


def fixture_5(say):
    """THE OPEN FIGURES"""
    L = Legs(say)
    late = K.broken("strong_one_late")
    t17 = [late.Tape(D.load(x["symbol"]), x["symbol"]) for x in D.tape_lines()[:17]]
    got = late.fig(late.ruler.sharpe(late.panel_x(t17, [(c := late.walk(t, {}))["w"] for t in t17],
                                                  [late.cell_net(t, late.walk(t, {})) for t in t17])), 2)
    L.fails(got != "1.75", f"every strong bar taken one bar late: K.CLOCK.sharpe on the 17 is {got}, not 1.75")
    R, R16 = rebuilt(), json.loads((ROOT / "research_outputs/tierc16/REBUILD.json").read_text())
    for p, want in (("17", "1.75"), ("30", "1.33")):
        for f in ("sharpe", "trades"):
            a, b = R[f"{p}.K.CLOCK.{f}"], R16[f"{p}.R2.{f}"]
            L.holds(a == b and (f != "sharpe" or a == want), f"panel {p}: K.CLOCK.{f} {a} = TIER-C16's R2.{f} {b}")
    for p in ("17", "30", "5"):
        never = [f"F{d}_P{q}" for d, q in B.FLOORS if R[f"{p}.B.F{d}_P{q}.stopped_long"] == R[f"{p}.B.F{d}_P{q}.stopped_short"] == "0"]
        L.holds(all(abs(float(x)) <= 0.01 for v in never for x in R[f"{p}.B.{v}.minus_check"]),
                f"panel {p}: variants with no stopped row: {', '.join(never) or 'none'} — each minus_check within a hundredth of 0")
        a, b = int(R[f"{p}.B.F16_P6.stopped_long"]), int(R[f"{p}.B.F6_P6.stopped_long"])
        L.holds(a <= b, f"panel {p}: F16_P6.stopped_long {a} <= F6_P6.stopped_long {b}")
        a, b = int(R[f"{p}.B.BT12.exits"]), int(R[f"{p}.B.BT3.exits"])
        L.holds(a <= b, f"panel {p}: BT12.exits {a} <= BT3.exits {b}")
    for p in ("17", "30"):
        a, b = float(R[f"{p}.K.TG_2.gave_back_pct"]), float(R[f"{p}.K.CLOCK.gave_back_pct"])
        L.holds(a <= b, f"panel {p}: K.TG_2.gave_back_pct {a} <= K.CLOCK.gave_back_pct {b}")
    return L


def fixture_6(say):
    """EVERY ROW, ITS FORM"""
    L = Legs(say)
    R = rebuilt()
    x = dict(R)
    del x["17.B.BOOK.ci"]
    x["30.K.CLOCK.sharpe"] += "0"
    bad = D.form_faults(x)
    L.fails(len(bad) == 2 and "17.B.BOOK.ci" in bad[0] and "30.K.CLOCK.sharpe" in bad[1], f"a missing key and a figure with three decimals: {'; '.join(bad)}")
    bad = D.form_faults(R)
    L.holds(len(R) == 2017 and not bad, f"REBUILD.json has {len(R)} keys, {len(bad)} fault(s) of form; written `none`: "
                                        f"{sum('none' in json.dumps(v) for v in R.values())}")
    L.holds(list(R) == sorted(R), "the keys are sorted")
    return L


def log_lines() -> list:
    out = []
    for f in ("OPENED_PATHS_B.txt", "OPENED_PATHS_E.txt"):
        if (OUT / f).exists():
            out += [ln.split("\t") for ln in (OUT / f).read_text(encoding="utf-8").splitlines()]
    return out


def is_write(mode: str) -> bool:
    if mode.startswith("flags="):
        return bool(int(mode[6:]) & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
    return any(c in mode for c in "wax+")


def under(path: str, root: Path) -> bool:
    return path == str(root) or path.startswith(str(root) + "/")


def write_lines(root: Path) -> list:
    return [x for x in log_lines() if under(x[0], root) and is_write(x[1])]


def fixture_7(say):
    """BLIND, BY THE LOG"""
    L = Legs(say)
    fd, tmp = tempfile.mkstemp(prefix="tc17_red_", suffix=".txt")
    os.close(fd)
    prog = ("import sys; sys.path.insert(0, %r); import tierc17_audit\n"
            "try: open(%r)\nexcept OSError: pass\n") % (str(ROOT / "scripts"), str(G.BOX / "after_the_latch" / "NO_SUCH_FILE"))
    subprocess.run([PY, "-B", "-c", prog], env={**os.environ, "TC17_OPENLOG": tmp}, check=True)
    bad = LT.forbidden_lines(Path(tmp))
    os.unlink(tmp)
    L.fails(len(bad) == 1 and "after_the_latch" in bad[0], "a program that opens a (made-up) path in after_the_latch/ is caught by the log")
    log = OUT / "OPENED_PATHS_B.txt"
    bad = LT.forbidden_lines(log)
    n = len(log.read_text(encoding="utf-8").splitlines())
    L.holds(not bad, f"OPENED_PATHS_B.txt: {n} lines, {len(bad)} forbidden path(s) before the latch")
    L.holds(not LT.broken(), "the four latched files still have the sha256 the latch holds")
    c = json.loads((OUT / "BLIND_CHECK.json").read_text())
    utc = json.loads(LT.LATCH.read_text())["utc"]
    L.holds(c["latch_utc"] == utc and c["forbidden_reads_before_latch"] == [], f"the separate checker, given the session's transcripts and the latch's time {utc}: "
            f"{c['calls_examined']} commands and file reads examined, {len(c['forbidden_reads_before_latch'])} forbidden before the latch")
    for x in c.get("touches_named", []):
        say(f"     the checker names, and does not count: {x}")
    return L


def fixture_8(say):
    """SAME TWICE"""
    L = Legs(say)
    d = Path(tempfile.mkdtemp(prefix="tc17_rerun_"))
    try:
        for prog, name in (("tierc17_toy.py", "TOY.json"), ("tierc17_rebuild.py", "REBUILD.json")):
            subprocess.run([PY, "-B", str(ROOT / "scripts" / prog), "--out", str(d / name)], check=True, capture_output=True)
            a, b = sha(OUT / name), sha(d / name)
            L.holds(a == b, f"{name}: {a} · rerun {b}")
        x = (d / "REBUILD.json").read_bytes()
        L.fails(hashlib.sha256(x[:-1]).hexdigest() != sha(OUT / "REBUILD.json"), "a rerun one byte short has another digest")
    finally:
        for name in ("TOY.json", "REBUILD.json"):
            if (d / name).exists():
                os.unlink(d / name)
        os.rmdir(d)
    L.holds(not d.exists(), "the rerun copy is deleted")
    return L


def own(f: str) -> bool:
    return any(fnmatch.fnmatch(f, m) for m in MANIFEST)


def changed_files(gate: dict) -> list:
    return [f for f, h in gate.items() if not own(f) and (not (ROOT / f).is_file() or sha(ROOT / f) != h)]


def fixture_9(say):
    """NOTHING ELSE MOVED"""
    L = Legs(say)
    gate = {ln[66:]: ln[:64] for ln in G.GATE_LIST.read_text(encoding="utf-8").splitlines()}
    doc = dict(gate)
    doc["README.md"] = "0" * 64
    L.fails("README.md" in changed_files(doc), "a tracked file with a doctored gate hash is named")
    moved = changed_files(gate)
    log = subprocess.run(["git", "-C", str(ROOT), "log", "--format=%h %s", f"{GATE_HEAD}..HEAD"], capture_output=True, text=True, check=True).stdout.splitlines()
    say("     commits since the gate: " + (" | ".join(log) or "none"))
    others = [x for x in log if not x.split(" ", 1)[1].startswith("tierc17(")]
    routine = {}
    for x in others:
        h = x.split(" ", 1)[0]
        fs = subprocess.run(["git", "-C", str(ROOT), "show", "--format=", "--name-only", "-z", h], capture_output=True, check=True).stdout
        routine[h] = [f.decode("utf-8") for f in fs.split(b"\0") if f]
        say(f"     not this session's: {x} — {', '.join(routine[h])}")
    L.holds(all(" forward" in " " + x.split(" ", 1)[1] for x in others), f"commits since the gate that are not this session's: {len(others)}, each the daily routine's own")
    theirs = {f for fs in routine.values() for f in fs}
    unexplained = [f for f in moved if f not in theirs]
    mine = [f for f in gate if own(f)]
    n = len(gate) - len(mine)
    L.holds(not unexplained, f"{n - len(moved)} of {n} tracked files of the gate's list are as they were (left out, this contract's own to change: {', '.join(mine) or 'none'})"
                             + (f"; moved by the daily routine: {', '.join(f for f in moved if f in theirs)}" if moved else "")
                             + (f"; MOVED, NOT EXPLAINED: {unexplained}" if unexplained else ""))
    for r in NEVER_WRITTEN:
        bad = write_lines(r)
        L.holds(not bad, f"opened for writing under {str(r).replace(str(HOME), '~')}: {len(bad)}")
    eng = [x for x in log_lines() if under(x[0], HOME / "NaiadEngine")]
    L.holds(not eng, f"opened at all under ~/NaiadEngine: {len(eng)}")
    L.fails(is_write("w") and is_write("r+") and is_write(f"flags={os.O_WRONLY | os.O_CREAT}") and not is_write("rb") and not is_write("flags=0"),
            "the test of a writing mode tells w, r+ and O_WRONLY from rb and O_RDONLY")
    return L


def fixture_10(say):
    """THE RULES WERE READ, NOT REMEMBERED"""
    L = Legs(say)
    c = json.loads((OUT / "RULES_CHECK.json").read_text())
    now = sha(B.__file__)
    L.fails(hashlib.sha256(Path(B.__file__).read_bytes() + b"\n").hexdigest() != c["rules_sha256"], "a rules program changed by one byte is not the one the checkers read")
    L.holds(c["rules_sha256"] == now == json.loads(LT.LATCH.read_text())["sha256"]["scripts/tierc17_rules.py"], f"the checkers read the program as latched: {now}")
    for who in ("reader", "twin"):
        say(f"     — {c[who]['who']}")
        for x in c[who]["items"]:
            say(f"     {x['section']:<4} {x['verdict']}: {x['what_was_checked']}" + (f" DIFFERENCE: {x['difference']}" if x["difference"] else ""))
    want = ["B2", "B3", "B4", "B6", "B7", "B8", "B9"]
    L.holds([x["section"] for x in c["reader"]["items"]] == want, "the reader's list has one line for each of B2 to B9 (the contract has no B5)")
    bad = [x["section"] for x in c["reader"]["items"] + c["twin"]["items"] if x["verdict"] == "DIFFERENT"]
    L.holds(not bad, f"steps marked as different: {len(bad)}")
    return L


def fixture_11(say):
    """REBUILD: reported, never forced"""
    L = Legs(say)
    c = json.loads((OUT / "COMPARISON.json").read_text())
    rows = c["rows"]
    n = sum(r["verdict"] == "SAME" for r in rows.values())
    L.fails(not T.same_row("1.75", "1.77") and not T.same_row("57", "58") and not T.same_row("ETHUSDT", "SOLUSDT") and T.same_row("1.75", "1.76"),
            "two units apart is DIFFERS, a count one apart is DIFFERS, another symbol is DIFFERS, one unit is SAME")
    L.holds(len(rows) == 2017 and c["line"] == f"REBUILD: {n} of 2017 SAME", c["line"])
    R = rebuilt()
    L.holds(len(R) == 2017 and all(rows[k]["mine"] == v for k, v in R.items()), "every compared figure is the latched one")
    L.holds(all(r["verdict"] == "SAME" or r.get("cause") for r in rows.values()), f"{2017 - n} row(s) differ, each with its cause named")
    return L


FIXTURES = [fixture_1, fixture_2, fixture_3, fixture_4, fixture_5, fixture_6, fixture_7, fixture_8, fixture_9, fixture_10, fixture_11]


def git(*a) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout.strip()


def main(argv) -> int:
    pick = [int(re.sub(r"\D*(\d+)$", r"\1", a)) for a in argv] or list(WHOLE)
    whole = pick == list(WHOLE)
    out = []

    def say(line):
        print(line, flush=True)
        out.append(line)

    G.wait_for_quiet()
    dirty = git("status", "--porcelain", "--", "scripts")
    say(f"TIER-C17 · fixtures · code {git('rev-parse', '--short', 'HEAD')}" + (f", NOT COMMITTED: {dirty}" if dirty else ", every script committed")
        + f" · {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    res, first = {}, None
    for i in pick:
        f = FIXTURES[i - 1]
        say(f"F-17-{i} · {f.__doc__}")
        try:
            L = f(say)
            if i == 1:
                first = L
        except BaseException:
            say("  RAISED: " + traceback.format_exc().strip().splitlines()[-1])
            L = Legs(say)
            L.ok = False
        res[i] = L
        if i != 1:
            say(f"F-17-{i}: {'GREEN' if L.ok else 'RED'} ({L.green} green legs, {L.red} red legs)")
    if first is not None:
        say("F-17-1 · closing half")
        try:
            closing_1(say, first)
        except BaseException:
            first.ok = False
            say("  RAISED: " + traceback.format_exc().strip().splitlines()[-1])
    if 1 in res:
        say(f"F-17-1: {'GREEN' if res[1].ok else 'RED'} ({res[1].green} green legs, {res[1].red} red legs)")
    good = sum(L.ok for L in res.values())
    say(f"FIXTURES: {good} of {len(res)} GREEN · {sum(L.green for L in res.values())} green legs, {sum(L.red for L in res.values())} red legs")
    if whole:
        (OUT / "FIXTURES_TC17.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    return 0 if good == len(res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
