#!/usr/bin/env python
"""TIER-C16 · the fixtures, F-16-1 … F-16-11, in one pass.

  ~/venvs/naiad/bin/python -B scripts/tierc16_fixtures.py           all eleven, in order; writes the transcript
                                                                     research_outputs/tierc16/FIXTURES_TC16.txt
  ~/venvs/naiad/bin/python -B scripts/tierc16_fixtures.py 3 4       those only; no transcript is written

Each is shown FAILING on a deliberate break (its red leg) before its pass is trusted; every leg runs; a fixture that
raises is RED.  Scratch files are removed by their full path.  Nothing is started from two minutes before to five
minutes after a four-hour UTC close."""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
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
import tierc16_breaks as K  # noqa: E402
import tierc16_gate as G  # noqa: E402
import tierc16_latch as LT  # noqa: E402
import tierc16_rebuild as D  # noqa: E402
import tierc16_rules as B  # noqa: E402
import tierc16_toy as T  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc16"
HOME = Path.home()
SNAPS = HOME / ".cache" / "naiad" / "snapshots"
SEALED = ("fwd_20261225", "tc12_20261008", "tc13_20261225")
PY = sys.executable
GATE_HEAD = "32f004c"
MANIFEST = ("exchange/queue/2026-12-31_TC16_APOLLO.md", "exchange/reports/BUILD_*_TC16.md", "scripts/tierc16_*.py",
            "research_outputs/tierc16/*", "exchange/status/LEDGER_APOLLO.md")
NEVER_WRITTEN = (HOME / "NaiadEngine", HOME / "venvs", ROOT / "_reviewer_box", SNAPS, HOME / "Library" / "Keychains")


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
PANELS = {}


def the_panels():
    if not PANELS:
        PANELS.update(D.panels())
    return PANELS


# ═════════════════════════════════════════════════════════
def fixture_1(say):
    """SEALS AND HASHES: the gate's checks pass before any read; no snapshot is written"""
    L = Legs(say)
    STATS["before"] = stat_list()
    e = halted(G.check, {"ruler": "0" * 64})
    L.fails(e.startswith("HALT") and G.RULER_SHA in e, f"a doctored hash of the ruler: {e[:110]}…")
    e = halted(G.check, {"sums": "f" * 64})
    L.fails(e.startswith("HALT") and G.SUMS_SHA in e, f"a doctored hash of SHA256SUMS: {e[:110]}…")
    lines = G.check()
    for x in lines:
        say("     " + x)
    L.holds(len(lines) == 9, f"the gate's {len(lines)} checks hold")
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


def fixture_3(say):
    """THE TOY'S LISTS"""
    L = Legs(say)
    for name, what in (("atr_without_row_t", "ATR without row t"), ("pivot_four_a_side", "a pivot low asked for four rows a side"),
                       ("event_and_add_before_end", "step 3 of B11, with the add it decides, run before step 1")):
        bad = [k for k in toy_diffs(K.broken(name)) if not k.startswith("TOY.")]
        L.fails(bool(bad), f"{what}: {len(bad)} list(s) differ — {', '.join(bad)}")
    bad = toy_diffs(K.broken("event_before_end"))
    say(f"     note: step 3 ALONE moved before step 1 (the add left in its place) changes {len(bad)} key(s) of the toy: on the end row the "
        "event is thrown away, and no gate of the toy turns true on a row with an event. The toy cannot see that order by itself; the "
        "checker of F-16-10 reads it")
    res = [(k, s) for k, s in T.compare(json.loads(T.text_of(T.compute())), T.answers()) if not k.startswith("TOY.")]
    for k, s in res:
        say(f"     {'the same' if s else 'DIFFERS '} {k}")
    L.holds(len(res) == 29 and all(s for _, s in res), f"{sum(s for _, s in res)} of {len(res)} lists and counts reproduced exactly")
    return L


def fixture_4(say):
    """THE TOY'S FIGURES"""
    L = Legs(say)
    bad = toy_diffs(K.broken("den_in_rows_held"))
    L.fails("TOY.C.BREAK.S.add_perbar" in bad, f"den counted in rows held, not in units held: {len(bad)} rows differ, "
                                               f"TOY.C.BREAK.S.add_perbar {'among them' if 'TOY.C.BREAK.S.add_perbar' in bad else 'NOT among them'}")
    res = [(k, s) for k, s in T.compare(json.loads(T.text_of(T.compute())), T.answers()) if k.startswith("TOY.")]
    L.holds(len(res) == 153 and all(s for _, s in res), f"{sum(s for _, s in res)} of {len(res)} figures SAME")
    return L


def fixture_5(say):
    """THE OPEN FIGURES"""
    L = Legs(say)
    P = the_panels()
    want = {("17", 600): "1.74", ("30", 600): "1.61", ("17", 1300): "1.75", ("30", 1300): "1.33"}
    late = {p: [type("Late", (), {**o.__dict__, "strong": B.np.concatenate([[False], o.strong[:-1]])})() for o in P[p]] for p in ("17",)}
    got = B.fig(B.clock_sharpe(late["17"], 600), 2)
    L.fails(got != "1.74", f"every strong bar taken one bar late: R2's sharpe on the 17, W = 600, is {got}, not 1.74")
    for (p, w), v in want.items():
        got = B.fig(B.clock_sharpe(P[p], w), 2)
        L.holds(got == v, f"R2.sharpe on the {p}, W = {w}: {got}, asked {v}")
    R = json.loads((OUT / "REBUILD.json").read_text())
    for p in D.PANELS:
        a, b, c = R[f"{p}.R2.sharpe"], R[f"{p}.R6.NONE.sharpe"], R[f"{p}.C.BREAK.S.base_sharpe"]
        L.holds(a == b == c, f"panel {p}: R2.sharpe {a} = R6.NONE.sharpe {b} = C.BREAK.S.base_sharpe {c}")
        a, b = R[f"{p}.R1.sharpe"], R[f"{p}.C.RUN.S.base_sharpe"]
        L.holds(a == b, f"panel {p}: R1.sharpe {a} = C.RUN.S.base_sharpe {b}")
    return L


def fixture_6(say):
    """EVERY ROW, ITS FORM"""
    L = Legs(say)
    R = json.loads((OUT / "REBUILD.json").read_text())
    x = dict(R)
    del x["17.R1.ci"]
    x["30.R2.sharpe"] = x["30.R2.sharpe"] + "0"
    bad = D.form_faults(x)
    L.fails(len(bad) == 2 and "17.R1.ci" in bad[0] and "30.R2.sharpe" in bad[1], f"a missing key and a figure with three decimals: {'; '.join(bad)}")
    bad = D.form_faults(R)
    L.holds(len(R) == 306 and not bad, f"REBUILD.json has {len(R)} keys, {len(bad)} fault(s) of form; written `none`: "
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
    fd, tmp = tempfile.mkstemp(prefix="tc16_red_", suffix=".txt")
    os.close(fd)
    prog = ("import sys; sys.path.insert(0, %r); import tierc16_audit\n"
            "try: open(%r)\nexcept OSError: pass\n") % (str(ROOT / "scripts"), str(G.CONTRACT.parent / "after_the_latch" / "NO_SUCH_FILE"))
    subprocess.run([PY, "-B", "-c", prog], env={**os.environ, "TC16_OPENLOG": tmp}, check=True)
    bad = LT.forbidden_lines(Path(tmp))
    os.unlink(tmp)
    L.fails(len(bad) == 1 and "after_the_latch" in bad[0], "a program that opens a (made-up) path in after_the_latch/ is caught by the log")
    L.fails(LT.forbidden("/tmp/ss7_x.py") and LT.forbidden("/tmp/Naiad_Discretionary_Playbook_v1.html"), "the two forbidden names are caught anywhere")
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
    d = Path(tempfile.mkdtemp(prefix="tc16_rerun_"))
    try:
        for prog, name in (("tierc16_toy.py", "TOY.json"), ("tierc16_rebuild.py", "REBUILD.json")):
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


def changed_files(gate: dict) -> list:
    out = []
    for f, h in gate.items():
        if any(fnmatch.fnmatch(f, m) for m in MANIFEST):
            continue
        p = ROOT / f
        if not p.is_file() or sha(p) != h:
            out.append(f)
    return out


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
    routine = [x for x in log if not x.split(" ", 1)[1].startswith("tierc16(")]
    L.holds(not routine, f"commits since the gate that are not this session's: {len(routine)}")
    own = [f for f in gate if any(fnmatch.fnmatch(f, m) for m in MANIFEST)]
    n = len(gate) - len(own)
    L.holds(not moved, f"{n - len(moved)} of {n} tracked files of the gate's list are as they were (left out, this contract's own to change: {', '.join(own) or 'none'})"
                       + (f"; MOVED: {moved}" if moved else ""))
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
    L.fails(hashlib.sha256(Path(B.__file__).read_bytes() + b"\n").hexdigest() != c["rules_sha256"], "a rules program changed by one byte is not the one the checker read")
    L.holds(c["rules_sha256"] == now, f"the checker read the program as latched: {now}")
    for who in ("reader", "twin"):
        say(f"     — {c[who]['who']}")
        for x in c[who]["items"]:
            say(f"     {x['section']:<4} {x['verdict']}: {x['what_was_checked']}" + (f" DIFFERENCE: {x['difference']}" if x["difference"] else ""))
    want = [f"B{i}" for i in range(1, 12)]
    L.holds([x["section"] for x in c["reader"]["items"]] == want, "the list has one line for each of B1 to B11")
    bad = [x["section"] for x in c["reader"]["items"] + c["twin"]["items"] if x["verdict"] == "DIFFERENT"]
    L.holds(not bad, f"steps marked as different: {len(bad)}")
    return L


def fixture_11(say):
    """REBUILD: reported, never forced"""
    L = Legs(say)
    c = json.loads((OUT / "COMPARISON.json").read_text())
    rows = c["rows"]
    n = sum(r["verdict"] == "SAME" for r in rows.values())
    L.fails(not T.same_row("1.75", "1.77") and not T.same_row("57", "58") and T.same_row("1.75", "1.76"), "two units apart is DIFFERS, a count one apart is DIFFERS, one unit is SAME")
    L.holds(len(rows) == 306 and c["line"] == f"REBUILD: {n} of 306 SAME", c["line"])
    R = json.loads((OUT / "REBUILD.json").read_text())
    L.holds(all(rows[k]["mine"] == v for k, v in R.items()), "every compared figure is the latched one")
    L.holds(all(r["verdict"] == "SAME" or r.get("cause") for r in rows.values()), f"{306 - n} row(s) differ, each with its cause named")
    return L


FIXTURES = [fixture_1, fixture_2, fixture_3, fixture_4, fixture_5, fixture_6, fixture_7, fixture_8, fixture_9, fixture_10, fixture_11]


def git(*a) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout.strip()


def main(argv) -> int:
    pick = [int(re.sub(r"\D*(\d+)$", r"\1", a)) for a in argv] or list(range(1, 12))
    whole = len(pick) == 11
    out = []

    def say(line):
        print(line, flush=True)
        out.append(line)

    D.wait_for_quiet()
    dirty = git("status", "--porcelain", "--", "scripts")
    say(f"TIER-C16 · fixtures · code {git('rev-parse', '--short', 'HEAD')}" + (f", NOT COMMITTED: {dirty}" if dirty else ", every script committed")
        + f" · {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    res, first = {}, None
    for i in pick:
        f = FIXTURES[i - 1]
        say(f"F-16-{i} · {f.__doc__}")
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
            say(f"F-16-{i}: {'GREEN' if L.ok else 'RED'} ({L.green} green legs, {L.red} red legs)")
    if first is not None:
        say("F-16-1 · closing half")
        try:
            closing_1(say, first)
        except BaseException:
            first.ok = False
            say("  RAISED: " + traceback.format_exc().strip().splitlines()[-1])
    if 1 in res:
        say(f"F-16-1: {'GREEN' if res[1].ok else 'RED'} ({res[1].green} green legs, {res[1].red} red legs)")
    good = sum(L.ok for L in res.values())
    say(f"FIXTURES: {good} of {len(res)} GREEN · {sum(L.green for L in res.values())} green legs, {sum(L.red for L in res.values())} red legs")
    if whole:
        (OUT / "FIXTURES_TC16.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    return 0 if good == len(res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
