#!/usr/bin/env python
"""TIER-C15 · the fixtures, F-15-1 … F-15-12, in one pass.

  ~/venvs/naiad/bin/python -B scripts/tierc15_fixtures.py            all twelve, in order; writes the transcript
                                                                      research_outputs/tierc15/FIXTURES_TC15.txt
  ~/venvs/naiad/bin/python -B scripts/tierc15_fixtures.py F-15-4 9   those only; no transcript is written

Each fixture is a function fixture_<n>(say) -> bool; say(line) prints one transcript line.  Each is shown FAILING
on a deliberate break (its red leg) before its pass is trusted; every leg runs; a fixture that raises is RED.
F-15-6, F-15-7 and F-15-8 live in their own modules (tierc15_boxtwin, tierc15_badprint, tierc15_forward) and are
called by name.  No fixture writes a result file in place: scratch only, removed by full path (no wildcard).
Scratch: $TC15_SCRATCH if set, else a fresh folder under the system's temporary folder.

The transcript is the same on every run but for the seconds in "F-15-n: GREEN (<s> s)" and for what the first
line says of the code.  F-15-1 has two halves: it opens the pass (stat listing, the gate, hashes) and closes it
(the same listing and hashes again, after everything else has run); its verdict is printed after the closing half.

The trading day's bells: nothing here is started from two minutes before to five minutes after a four-hour UTC
close; the harness waits.  One process at a time (the reruns of F-15-9 are run one after another)."""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import contextlib
import fnmatch
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import traceback
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
OUT = ROOT / "research_outputs" / "tierc15"
TRANSCRIPT = OUT / "FIXTURES_TC15.txt"
GATE_LIST = OUT / "TRACKED_AT_GATE.sha256"
PY = sys.executable
HOME = Path.home()
SNAPS = HOME / ".cache" / "naiad" / "snapshots"
GATE_PARENT = "d333754^"                     # the commit before this session's first: where the gate's list was made
SESSION_PREFIX = "tierc15"
MANIFEST = ("exchange/queue/2026-12-26_TC15_APOLLO.md", "exchange/reports/BUILD_*_TC15.md", "scripts/tierc15_*.py",
            "research_outputs/tierc15/*", "exchange/status/LEDGER_APOLLO.md")
NEVER_WRITTEN = (HOME / "NaiadEngine", HOME / "venvs", SNAPS, HOME / "Library" / "Keychains")


# ───────────────────────────────────────────────────────── helpers
def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha_file(p) -> str:
    return sha_bytes(Path(p).read_bytes())


class Scratch:
    """A scratch folder whose every file and folder is remembered and removed by its full path."""

    def __init__(self):
        base = os.environ.get("TC15_SCRATCH")
        if base:
            self.root = Path(base) / f"run_{os.getpid()}"
            self.root.mkdir(parents=True, exist_ok=False)
        else:
            self.root = Path(tempfile.mkdtemp(prefix="tc15_fixtures_"))
        self.files, self.dirs = [], [self.root]

    def dir(self, name: str) -> Path:
        p = self.root / name
        p.mkdir(parents=True, exist_ok=True)
        q = p
        while q != self.root:
            if q not in self.dirs:
                self.dirs.append(q)
            q = q.parent
        return p

    def file(self, rel: str) -> Path:
        p = self.root / rel
        if p.parent != self.root:
            self.dir(str(p.parent.relative_to(self.root)))
        if p not in self.files:
            self.files.append(p)
        return p

    def clean(self) -> list:
        """Remove every remembered file, then every folder, deepest first.  Returns what could not be removed."""
        left = []
        for p in self.files:
            try:
                if p.exists():
                    os.unlink(str(p))
            except OSError:
                left.append(str(p))
        for d in sorted(self.dirs, key=lambda x: -len(x.parts)):
            try:
                if d.exists():
                    os.rmdir(str(d))
            except OSError:
                left.append(str(d))
        self.files, self.dirs = [], []
        return left


def wait_for_the_bell() -> None:
    """Start nothing from two minutes before to five minutes after a four-hour UTC close."""
    while True:
        s = int(time.time()) % 14400
        if s >= 14400 - 120:
            w = 14400 - s + 300
        elif s < 300:
            w = 300 - s
        else:
            return
        print(f"   (the bell: waiting {w + 2} s)", flush=True)
        time.sleep(w + 2)


def git(*args) -> str:
    """A git command that writes nothing (no optional lock on the index)."""
    return subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), *args], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def latch_doc() -> dict:
    return json.loads((OUT / "REBUILD.latch").read_text())


def latch_holds(say) -> bool:
    """`tierc15_latch.py --check`, as its own program: the four latched files still have the latched sha256."""
    r = subprocess.run([PY, "-B", str(SCRIPTS / "tierc15_latch.py"), "--check"], capture_output=True, text=True)
    line = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
    say(f"  tierc15_latch.py --check: {line} (exit {r.returncode}; latched {latch_doc()['utc']})")
    return r.returncode == 0 and line == "LATCH HOLDS"


def relay(say, CC, fn) -> bool:
    """Run one leg-function of tierc15_core_checks, pass its lines on, and say whether all its legs held."""
    n0 = len(CC.RESULTS)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        CC.guarded(fn)
    for line in buf.getvalue().splitlines():
        say("  core_checks · " + line)
    new = CC.RESULTS[n0:]
    return bool(new) and all(new)


def fr(x) -> str:
    return f"{x.numerator}/{x.denominator}" if isinstance(x, Fr) and x.denominator != 1 else str(x)


# ═════════════════════════════════════════════════════════ F-15-1 · SEALS AND HASHES
_F1 = {}


def _gate_files() -> list:
    """Every tape file the gate names: 4h tape and funding of the home five (fwd_20261225), the twelve
    (tc12_20261008), the 42 (tc13_20261225), the seventeen Hyperliquid markets, and the ETH 5-minute tape."""
    import tierc15_gate as G
    out = []
    for snap, coins in (("fwd_20261225", G.R.HOME5), ("tc12_20261008", G.R.OTHER12), ("tc13_20261225", G.forty_two())):
        out += [SNAPS / snap / rel for rel in G.S13.tape_files(coins)]
    hl = SNAPS / G.T14.seal_doc()["snapshot"]
    out += [hl / f"{k}/{G.T14.fname(m)}{x}" for m in G.HL17 for k, x in (("klines", "_4h.parquet"), ("funding", ".parquet"))]
    out.append(SNAPS / G.ETH5M[0])
    return out


def _snapshots() -> list:
    return [SNAPS / s for s in ("fwd_20261225", "tc13_20261225", "tc12_20261008", "hl_20261225")]


def _listing() -> str:
    """Every file of the four snapshots by name, size and time of last change — taken by stat, opening nothing."""
    h, n = hashlib.sha256(), 0
    for snap in _snapshots():
        for d, dirs, files in os.walk(str(snap)):
            dirs.sort()
            for f in sorted(files):
                st = os.stat(os.path.join(d, f))
                h.update(f"{os.path.join(d, f)}\t{st.st_size}\t{st.st_mtime_ns}\n".encode())
                n += 1
    return f"{n} files · {h.hexdigest()}"


def _content() -> dict:
    d = {f"{s.name}/MANIFEST.json": sha_file(s / "MANIFEST.json") for s in _snapshots()}
    d.update({str(p.relative_to(SNAPS)): sha_file(p) for p in _gate_files()})
    return d


def fixture_1_open(say) -> bool:
    import tierc15_gate as G
    ok = True
    _F1["listing"] = _listing()                       # before any read: stat only
    say(f"  before any read, the four snapshots by stat (name, size, time of last change): {_F1['listing']}")
    try:
        lines = G.check()
        for line in lines:
            say("  gate · " + line)
        say(f"  the gate's checks pass before any read: {len(lines)} of 7 lines")
        ok &= len(lines) == 7
    except SystemExit as ex:
        say(f"  FAIL the gate halts: {ex}")
        return False
    _F1["content"] = _content()
    for s in _snapshots():
        say(f"  sha256 {s.name}/MANIFEST.json: {_F1['content'][s.name + '/MANIFEST.json']}")
    tapes = sorted(k for k in _F1["content"] if not k.endswith("MANIFEST.json"))
    say(f"  the tape files the gate names: {len(tapes)} (10 + 24 + 84 + 34 + the ETH 5-minute tape), their contents' sha256 "
        f"taken; digest of the list {sha_bytes(json.dumps({k: _F1['content'][k] for k in tapes}, sort_keys=True).encode())[:16]}…")
    ok &= len(tapes) == 153
    # red legs: one doctored hash at a time halts
    for key, what in (("ruler", "the ruler"), ("box", "the box program"), ("eth5m", "the ETH 5-minute tape")):
        try:
            G.check(expect={key: "0" * 64})
            say(f"  FAIL red leg: a doctored hash of {what} did NOT halt")
            ok = False
        except SystemExit as ex:
            halted = str(ex).startswith("HALT")
            say(f"  red leg: a doctored hash of {what} halts — \"{str(ex)[:60]}…\"" if halted else f"  FAIL red leg: {what}: exit without HALT: {ex}")
            ok &= halted
    # red leg of the comparison itself: one changed digest is named
    doctored = dict(_F1["content"])
    k0 = "fwd_20261225/MANIFEST.json"
    doctored[k0] = "0" * 64
    named = [k for k in doctored if doctored[k] != _F1["content"][k]]
    say(f"  red leg: a manifest whose sha256 changed is named by the closing comparison: {named}")
    ok &= named == [k0]
    return bool(ok)


def fixture_1_close(say) -> bool:
    if "content" not in _F1:
        say("  FAIL the opening half did not finish: nothing to compare")
        return False
    now_l, now_c = _listing(), _content()
    moved = sorted(k for k in now_c if now_c[k] != _F1["content"].get(k))
    same_l = now_l == _F1["listing"]
    say(f"  after the whole pass, the four snapshots by stat: {now_l} — {'the same' if same_l else 'CHANGED'}")
    for s in _snapshots():
        k = s.name + "/MANIFEST.json"
        say(f"  sha256 {k}: {now_c[k]} — {'the same' if now_c[k] == _F1['content'][k] else 'CHANGED'}")
    say(f"  the {len(now_c) - 4} tape files: {'every sha256 the same' if not moved else 'CHANGED: ' + ', '.join(moved)}")
    return same_l and not moved


def fixture_1(say) -> bool:
    """Alone: both halves, one after the other."""
    a = fixture_1_open(say)
    b = fixture_1_close(say)
    return a and b


# ═════════════════════════════════════════════════════════ F-15-2 · THE TRADE RULE, BY HAND
def _hand_tape():
    import numpy as np
    import pandas as pd
    import tierc15_lib as L
    c = np.full(40, 100.0)
    for t, v in {14: 100, 15: 110, 16: 99, 17: 121, 18: 200, 19: 210, 20: 220, 21: 180, 22: 171, 23: 189, 24: 162,
                 26: 100, 27: 120, 28: 90, 29: 99, 30: 110, 36: 50, 37: 55, 38: 45, 39: 40}.items():
        c[t] = v
    hi, lo = c + 1, c - 1
    lo[16], lo[21], hi[23] = 90, 170, 198
    d = pd.DataFrame({"open_time": np.arange(40, dtype=np.int64) * L.MS_4H, "open": c, "high": hi, "low": lo, "close": c})
    w = np.zeros(40)
    w[8:13] = 1                                  # begins inside the warm-up (10) and outlasts it: no trade
    w[14:17] = 1                                 # a restart on the same side: trade A
    w[18:21] = 1                                 # then a turn of sign: trades B and C
    w[21:24] = -1
    w[26:30] = [0.5, 1.0, 0.25, 0.5]             # a wish that changes size inside a run: trade D
    w[36:40] = -1                                # reaches the last bar: trade E, open
    return d, w


# name, a, b, e, open, side, entry, exit, bars, move, weighted, worst — worked by hand (see the lines the fixture says)
HAND_TRADES = (
    ("A", 14, 16, 17, False, 1, 100, 121, 3, Fr(21, 100), Fr(1, 10) - Fr(1, 10) + Fr(2, 9), Fr(-1, 10)),
    ("B", 18, 20, 21, False, 1, 200, 180, 3, Fr(-1, 10), Fr(1, 20) + Fr(1, 21) - Fr(2, 11), Fr(-3, 20)),
    ("C", 21, 23, 24, False, -1, 180, 162, 3, Fr(1, 10), Fr(1, 20) - Fr(2, 19) + Fr(1, 7), Fr(-1, 10)),
    ("D", 26, 29, 30, False, 1, 100, 110, 4, Fr(1, 10), Fr(1, 10) - Fr(1, 4) + Fr(1, 40) + Fr(1, 18), Fr(-11, 100)),
    ("E", 36, 39, 39, True, -1, 50, 40, 3, Fr(1, 5), Fr(-1, 10) + Fr(2, 11) + Fr(1, 9), Fr(-3, 25)),
)
HAND_TEXT = (
    "the tape: 40 bars, warm-up 10; close 100 but where named; high = close + 1, low = close − 1 but the three named",
    "bars 8…12 wish +1: begins inside the warm-up and outlasts it -> NO TRADE",
    "A  bars 14…16 wish +1 (a restart on the same side after the zero at 13) · close 14:100 15:110 16:99 17:121 · low[16] = 90",
    "   a 14 b 16 e 17 · long · entry 100 · exit 121 · bars 3 · move +21/100 · weighted 1/10 − 1/10 + 2/9 = 2/9 · worst 90/100 − 1 = −1/10",
    "B  bars 18…20 wish +1, then C bars 21…23 wish −1 (a turn of sign) · close 18:200 19:210 20:220 21:180 22:171 23:189 24:162 · low[21] = 170 · high[23] = 198",
    "   B: a 18 b 20 e 21 · long · entry 200 · exit 180 · bars 3 · move −1/10 · weighted 1/20 + 1/21 − 2/11 = −389/4620 · worst 170/200 − 1 = −3/20",
    "   C: a 21 b 23 e 24 · short · entry 180 · exit 162 · bars 3 · move +1/10 · weighted 1/20 − 2/19 + 1/7 = 233/2660 · worst −(198/180 − 1) = −1/10",
    "D  bars 26…29 wish 0.5, 1, 0.25, 0.5 (changes size inside the run) · close 26:100 27:120 28:90 29:99 30:110",
    "   a 26 b 29 e 30 · long · entry 100 · exit 110 · bars 4 · move +1/10 · weighted 0.5×1/5 + 1×(−1/4) + 0.25×1/10 + 0.5×1/9 = −5/72 · worst 89/100 − 1 = −11/100",
    "E  bars 36…39 wish −1 (reaches the last bar: OPEN, e = b = 39) · close 36:50 37:55 38:45 39:40",
    "   a 36 b 39 e 39 · short · entry 50 · exit 40 · bars 3 · move +1/5 · weighted −1/10 + 2/11 + 1/9 = 191/990 · worst −(56/50 − 1) = −3/25",
    "a second wish, zero everywhere but the last bar (+1): the last bar alone -> DROPPED",
)


def _against_hand(tr: list, ms: int) -> str:
    """'' when the trades equal the hand's; else the first figure that does not."""
    if len(tr) != len(HAND_TRADES):
        return f"{len(tr)} trades, the hand has {len(HAND_TRADES)}"
    for t, h in zip(tr, HAND_TRADES):
        name, a, b, e, op, side, en, ex, bars, mv, wt, wp = h
        for k, v in (("a", a), ("b", b), ("e", e), ("open", op), ("side", side), ("bars", bars)):
            if t[k] != v:
                return f"trade {name}: {k} {t[k]}, the hand has {v}"
        for k, v in (("entry", en), ("exit", ex), ("move", mv), ("weighted", wt), ("worst", wp)):
            if abs(t[k] - float(v)) > 1e-12:
                return f"trade {name}: {k} {t[k]:.6g}, the hand has {fr(v)}"
        if t["entry_bell_ms"] != (a + 1) * ms or t["exit_ms"] != (e + 1) * ms:
            return f"trade {name}: the entry bell or the exit's time"
    return ""


def _trades_exit_at_b(d, w, warm: int, L) -> list:
    """THE BREAK: the same bookkeeping with the exit taken at bar b (the run's last bar) in place of b + 1."""
    import numpy as np
    c, hi, lo = (d[k].to_numpy(float) for k in ("close", "high", "low"))
    ot = d["open_time"].to_numpy()
    r = L.returns(c)
    out = []
    for a, b, e, is_open in L.runs(w, warm):
        e = b
        side = int(np.sign(w[a]))
        x = (lo[a + 1:e + 1].min() if side > 0 else hi[a + 1:e + 1].max()) if e > a else c[a]
        out.append({"a": a, "b": b, "e": e, "open": is_open, "side": side, "bars": e - a,
                    "entry_bell_ms": int(ot[a]) + L.MS_4H, "exit_ms": int(ot[e]) + L.MS_4H, "entry": float(c[a]), "exit": float(c[e]),
                    "move": float(side * (c[e] / c[a] - 1)), "weighted": float(np.sum(w[a:e] * r[a + 1:e + 1])),
                    "worst": float(min(0.0, side * (x / c[a] - 1)))})
    return out


def fixture_2(say) -> bool:
    import numpy as np
    import tierc15_lib as L
    import tierc15_core_checks as CC
    ok = True
    for line in HAND_TEXT:
        say("  hand · " + line)
    for h in HAND_TRADES:
        say(f"  hand · {h[0]}: weighted {fr(h[10])} = {float(h[10]):+.12f} · move {fr(h[9])} · worst {fr(h[11])}")
    d, w = _hand_tape()
    tr = L.trades(d, w, 10)
    why = _against_hand(tr, L.MS_4H)
    say(f"  the program's trades on the hand-made tape: {len(tr)} — " + " · ".join(
        f"{h[0]} a{t['a']} b{t['b']} e{t['e']}{' open' if t['open'] else ''} {t['entry']:g}->{t['exit']:g} bars {t['bars']} move {t['move']:+.4f} weighted {t['weighted']:+.6f} worst {t['worst']:+.4f}"
        for h, t in zip(HAND_TRADES, tr)))
    say("  entry, exit, bars, move, weighted result and worst point equal the hand's (1e-12), five trades: " + ("PASS" if why == "" else f"FAIL — {why}"))
    ok &= why == ""
    no_warm = [(a, b) for a, b, e, o in L.runs(w, 10) if a < 10]
    say(f"  the run 8…12 that begins inside the warm-up gives no trade: {'PASS' if not no_warm else 'FAIL'}; "
        f"a wish of +1 on all 40 bars gives none either: {'PASS' if L.runs(np.ones(40), 10) == [] else 'FAIL'}")
    ok &= not no_warm and L.runs(np.ones(40), 10) == []
    w2 = np.zeros(40)
    w2[39] = 1
    dropped = L.trades(d, w2, 10) == []
    say(f"  a run that is the last bar alone is dropped: {'PASS' if dropped else 'FAIL'}")
    ok &= dropped
    red = _against_hand(_trades_exit_at_b(d, w, 10, L), L.MS_4H)
    say(f"  red leg: an exit taken at bar b in place of b + 1 fails — {red}" if red else "  FAIL red leg: an exit taken at bar b equals the hand's")
    ok &= red != ""
    ok &= relay(say, CC, CC.f2_trade_rule)
    ok &= relay(say, CC, CC.f2b_runs_against_a_plain_loop)
    return bool(ok)


# ═════════════════════════════════════════════════════════ F-15-3 · THE TWO KNOWN LEDGERS
KNOWN = (("BREAK", "TRADES_BREAK_HOME5.csv", 596, "fc7383fe167bc4ee1b97735340bb7b7a1f76e2d766932fc164973fa6bd6261c7"),
         ("SPRING-LONG-20", "TRADES_SPRING_LONG20_HOME5.csv", 580, "3d304d4614885dca5294fb348372e9ecd23aa3f14e4e39f395e968bf4ab2a9d2"))


def _rows_differ(ref, mine: dict, L, bars_of=lambda t: t["bars"]) -> str:
    """'' when every row of the TIER-C13 file is in the new ledger with the same entry, exit, bars and move."""
    if len(ref) != len(mine):
        return f"{len(mine)} closed trades, the file has {len(ref)} rows"
    for r in ref.itertuples():
        t = mine.get((r.coin, r.entry_time))
        if t is None:
            return f"{r.coin} {r.entry_time}: not in the new bookkeeping"
        if t["entry"] != r.entry_px or t["exit"] != r.exit_px or L.iso(t["exit_ms"]) != r.exit_time:
            return f"{r.coin} {r.entry_time}: entry/exit {t['entry']}/{t['exit']} at {L.iso(t['exit_ms'])}, the file has {r.entry_px}/{r.exit_px} at {r.exit_time}"
        if bars_of(t) != r.bars:
            return f"{r.coin} {r.entry_time}: bars {bars_of(t)}, the file has {r.bars}"
        if abs(100 * t["move"] - r.move_pct) > 1e-9:
            return f"{r.coin} {r.entry_time}: move {100 * t['move']!r} %, the file has {r.move_pct!r}"
    return ""


def fixture_3(say) -> bool:
    import pandas as pd
    import tierc15_lib as L
    ok = True
    for line in L.check_seals(("HOME5",)):
        say("  seals · " + line)
    T = L.tapes("HOME5")
    for setup, fname, nrows, pinned in KNOWN:
        p = ROOT / "research_outputs" / "tierc13" / fname
        got = sha_file(p)
        ref = pd.read_csv(p)
        good = got == pinned and len(ref) == nrows
        say(f"  {fname}: sha256 {got} ({'as the contract names' if got == pinned else 'NOT ' + pinned}) · {len(ref)} rows (the contract: {nrows}): {'PASS' if good else 'FAIL'}")
        ok &= good
        every = [(s, t) for s, d in T.items() for t in L.trades(d, L.wishes(d)[setup], 600)]
        mine = {(s, L.iso(t["entry_bell_ms"])): t for s, t in every if not t["open"]}
        opens = sum(t["open"] for s, t in every)
        r0 = ref.iloc[0]
        t0 = mine.get((r0.coin, r0.entry_time))
        if t0:
            say(f"    its first row: {r0.coin} in {r0.entry_time} at {r0.entry_px} · out {r0.exit_time} at {r0.exit_px} · bars {r0.bars} · move {r0.move_pct:.6f} %"
                f"  //  mine: in at {t0['entry']} · out {L.iso(t0['exit_ms'])} at {t0['exit']} · bars {t0['bars']} · move {100 * t0['move']:.6f} %")
        why = _rows_differ(ref, mine, L)
        say(f"    {setup} on the home five, the new bookkeeping against the file, row for row (entry, exit, bars, move): {len(mine)} closed trades, {opens} open beside them: "
            + ("PASS" if why == "" else f"FAIL — {why}"))
        ok &= why == ""
        red = _rows_differ(ref, mine, L, bars_of=lambda t: t["bars"] + 1)
        say(f"    red leg: the entry bar counted among the bars held fails — {red}" if red else "    FAIL red leg: counting the entry bar changes nothing")
        ok &= red != ""
    return bool(ok)


# ═════════════════════════════════════════════════════════ F-15-4 · SWEEP, BY HAND
SWEEP_TEXT = (
    "the tape: 130 bars, high 101, low 99, close 100 everywhere but the bars named",
    "bar 30  low 98: a swept low reclaimed (close 100 > 99); only N = 20 has a level yet -> e20 = +1",
    "bar 34  low 97: under the 20-bar low (98, bar 30), closed back above -> e20 = +1 again: the event RENEWED before it lapses (age 4 < 6)",
    "bar 60  high 103: a swept high rejected; N = 20 and N = 55 have a level (120 has none before bar 120) -> e20 = e55 = −1",
    "bar 90  low 96 and high 104: does both on N = 20 (99/101) and on N = 55 (99/103) -> NO EVENT",
    "bar 125 low 95: under 99 (N = 20) and under 96 (N = 55 and 120: bar 90's low) -> e20 = e55 = e120 = +1",
    "held  N20·h6: +1 on 30…39, −1 on 60…65, +1 on 125…129   N20·h18: +1 on 30…51, −1 on 60…77, +1 on 125…129",
    "held  N55·h6: −1 on 60…65, +1 on 125…129                N55·h18: −1 on 60…77, +1 on 125…129",
    "held  N120·h6 and N120·h18: +1 on 125…129",
    "their average: 2/6 = 1/3 on 30…39 · 1/6 on 40…51 · −4/6 = −2/3 on 60…65 · −2/6 = −1/3 on 66…77 · 6/6 = 1 on 125…129 · 0 elsewhere",
)


def _sweep_tape(L):
    import numpy as np
    import pandas as pd
    n = 130
    hi, lo, c = np.full(n, 101.0), np.full(n, 99.0), np.full(n, 100.0)
    lo[30], lo[34], hi[60], lo[90], hi[90], lo[125] = 98, 97, 103, 96, 104, 95
    return pd.DataFrame({"open_time": np.arange(n, dtype=np.int64) * L.MS_4H, "open": c, "high": hi, "low": lo, "close": c})


def _span(*spans):
    import numpy as np
    v = np.zeros(130)
    for a, b, x in spans:
        v[a:b + 1] = x
    return v


def _sweep_hand() -> tuple:
    ev = {20: _span((30, 30, 1), (34, 34, 1), (60, 60, -1), (125, 125, 1)), 55: _span((60, 60, -1), (125, 125, 1)), 120: _span((125, 125, 1))}
    held = {(20, 6): _span((30, 39, 1), (60, 65, -1), (125, 129, 1)), (20, 18): _span((30, 51, 1), (60, 77, -1), (125, 129, 1)),
            (55, 6): _span((60, 65, -1), (125, 129, 1)), (55, 18): _span((60, 77, -1), (125, 129, 1)),
            (120, 6): _span((125, 129, 1)), (120, 18): _span((125, 129, 1))}
    wish = _span((30, 39, 1 / 3), (40, 51, 1 / 6), (60, 65, -2 / 3), (66, 77, -1 / 3), (125, 129, 1.0))
    return ev, held, wish


def _sweep_against_hand(ev: dict, L) -> str:
    """'' when the events, the six held signals and their average equal the hand's; else the first that does not."""
    import numpy as np
    h_ev, h_held, h_wish = _sweep_hand()
    for n in (20, 55, 120):
        if not (ev[n] == h_ev[n]).all():
            t = int(np.flatnonzero(ev[n] != h_ev[n])[0])
            return f"the event of N = {n} at bar {t}: {ev[n][t]:+.0f}, the hand has {h_ev[n][t]:+.0f}"
    held = {(n, h): L.R.hold(ev[n], h) for n in L.SWEEP_N for h in L.SWEEP_H}
    for k in h_held:
        if not (held[k] == h_held[k]).all():
            t = int(np.flatnonzero(held[k] != h_held[k])[0])
            return f"the held signal N{k[0]}·h{k[1]} at bar {t}: {held[k][t]:+.0f}, the hand has {h_held[k][t]:+.0f}"
    wish = np.mean([held[(n, h)] for n in L.SWEEP_N for h in L.SWEEP_H], axis=0)
    if not np.allclose(wish, h_wish, atol=1e-15) or not ((wish == 0) == (h_wish == 0)).all():
        t = int(np.flatnonzero(~np.isclose(wish, h_wish, atol=1e-15))[0])
        return f"the average at bar {t}: {wish[t]:+.4f}, the hand has {h_wish[t]:+.4f}"
    return ""


def fixture_4(say) -> bool:
    import numpy as np
    import tierc15_lib as L
    import tierc15_core_checks as CC
    ok = True
    for line in SWEEP_TEXT:
        say("  hand · " + line)
    d = _sweep_tape(L)
    ev = L.sweep_events(d)
    say("  the program's events: " + " · ".join(f"N={n}: " + ", ".join(f"{int(t)}{'+' if ev[n][t] > 0 else '−'}" for t in np.flatnonzero(ev[n])) for n in (20, 55, 120)))
    why = _sweep_against_hand(ev, L)
    say("  the events, the six held signals and their average equal the hand's: " + ("PASS" if why == "" else f"FAIL — {why}"))
    ok &= why == ""
    wish = L.sweep_wish(d)
    h_wish = _sweep_hand()[2]
    same = bool(np.allclose(wish, h_wish, atol=1e-15))
    say(f"  L.sweep_wish itself (the wish the ledger trades): 1/3 at bar 35 -> {wish[35]:.6f} · 1/6 at 45 -> {wish[45]:.6f} · −2/3 at 62 -> {wish[62]:.6f} · "
        f"−1/3 at 70 -> {wish[70]:.6f} · 1 at 127 -> {wish[127]:.6f} · 0 at 90 -> {wish[90]:.6f}: {'PASS' if same else 'FAIL'}")
    ok &= same
    eb = L.event_bars(d, warm=0)
    good = eb.bar.tolist() == [30, 34, 60, 125] and eb.side.tolist() == [1, 1, -1, 1]
    say(f"  the event bars: {eb.bar.tolist()} with sides {eb.side.tolist()} — 30, 34, 60, 125 and not 90: {'PASS' if good else 'FAIL'}")
    ok &= good
    # red leg: a bar that does both, counted as an event (`up` wins)
    red_ev = {}
    for n in L.SWEEP_N:
        LOW, HIGH = d.low.rolling(n).min().shift(1), d.high.rolling(n).max().shift(1)
        up, down = ((d.low < LOW) & (d.close > LOW)).to_numpy(), ((d.high > HIGH) & (d.close < HIGH)).to_numpy()
        red_ev[n] = np.where(up, 1.0, np.where(down, -1.0, 0.0))
    red = _sweep_against_hand(red_ev, L)
    say(f"  red leg: a bar that does both, counted as an event, fails — {red}" if red else "  FAIL red leg: counting bar 90 as an event changes nothing")
    ok &= red != ""
    ok &= relay(say, CC, CC.f4_sweep)
    ok &= relay(say, CC, CC.f4b_no_side)
    return bool(ok)


# ═════════════════════════════════════════════════════════ F-15-5 · THE BOXES ARE THE PROGRAM'S
def fixture_5(say) -> bool:
    import numpy as np
    import pandas as pd
    import tierc15_lib as L
    import tierc15_core_checks as CC
    ok = True
    for line in L.check_seals():
        say("  seals · " + line)
    # the box by hand
    say("  hand · 130 bars in 99…101 (close 100), then closes 60:102 61:102 62:100 63:102 64:103 65:104 (high = close + 1 there)")
    say("  hand · the first box is born at bar 55 with bottom 99, top 101; closes outside at 60, 61 (count 2), inside at 62 (count 0), outside at 63, 64, 65: it DIES at bar 65")
    say("  hand · the next is born at bar 66: bottom 99, top 105 (bar 65's high), never dies; established from bar 66 + 55 = 121; the first box is established on no bar (it dies at age 10)")
    n = 130
    hi, lo, c = np.full(n, 101.0), np.full(n, 99.0), np.full(n, 100.0)
    for t, v in {60: 102, 61: 102, 62: 100, 63: 102, 64: 103, 65: 104}.items():
        c[t], hi[t] = v, v + 1
    d = pd.DataFrame({"open_time": np.arange(n, dtype=np.int64) * L.MS_4H, "open": c, "high": hi, "low": lo, "close": c})
    b = L.boxes(d)
    est = L.established(d)
    good = (len(b) == 2 and tuple(b[0]) == (55, 99.0, 101.0, 65) and tuple(b[1]) == (66, 99.0, 105.0, None)
            and int(est[:121].sum()) == 0 and bool(est[121:].all()))
    say(f"  the builder's own boxes on it: {[tuple(x) for x in b]} · established from bar {int(np.argmax(est))}: {'PASS' if good else 'FAIL'}")
    ok &= good
    prog = L.BX.run(d, "WICK")["established"]
    same = bool((np.asarray(prog) == est).all())
    say(f"  the program's `established` on the hand-made tape, bar for bar: {'PASS' if same else 'FAIL'}")
    ok &= same
    # the 47 tapes
    bad, red_same, red_bars, nb, nbars, nest = [], [], 0, 0, 0, 0
    T = L.tapes()
    for s, dd in T.items():
        mine = L.established(dd)
        nb += len(L.boxes(dd))
        nbars += len(dd)
        nest += int(mine.sum())
        closes = L.established(dd, L.boxes(dd, "closes"))
        for kind in ("WICK", "DEVIATION", "EDGE"):
            p = np.asarray(L.BX.run(dd, kind)["established"])
            if not (p == mine).all():
                bad.append(f"{s}/{kind}")
            if kind == "WICK":
                if (p == closes).all():
                    red_same.append(s)
                red_bars += int((p != closes).sum())
    say(f"  on every one of the {len(T)} tapes and the three kinds, the builder's own boxes give the program's `established` bar for bar "
        f"({nb} boxes, {nbars} bars, {nest} of them established): " + ("PASS" if not bad and len(T) == 47 else "FAIL — " + ", ".join(bad)))
    ok &= not bad and len(T) == 47
    say(f"  red leg: boxes drawn from closes do not — they differ from the program on {len(T) - len(red_same)} of {len(T)} tapes, {red_bars} bars in all"
        + ("" if not red_same else " — FAIL, the same on " + ", ".join(red_same)))
    ok &= not red_same
    ok &= relay(say, CC, CC.f5b_box_by_hand)
    return bool(ok)


# ═════════════════════════════════════════════════════════ F-15-6, 7, 8 · the fixtures written beside this one
def _others(module: str, n: int):
    def run(say) -> bool:
        if not (SCRIPTS / f"{module}.py").exists():
            say(f"  module not there: scripts/{module}.py")
            return False
        import importlib
        try:
            m = importlib.import_module(module)
        except ImportError as ex:
            say(f"  module not there: scripts/{module}.py does not import ({ex})")
            return False
        fn = getattr(m, f"fixture_{n}", None)
        if fn is None:
            say(f"  module not there: scripts/{module}.py has no function fixture_{n}")
            return False
        return fn(say) is True
    return run


fixture_6 = _others("tierc15_boxtwin", 6)
fixture_7 = _others("tierc15_badprint", 7)
fixture_8 = _others("tierc15_forward", 8)


# ═════════════════════════════════════════════════════════ F-15-9 · SAME TWICE
def fixture_9(say) -> bool:
    ok = True
    sc = Scratch()
    try:
        rerun = sc.dir("f9_rerun")
        for name in ("LEDGER_TC15.csv", "SWEEP_EVENTS_TC15.csv", "REBUILD.json", "b1.json", "b2.json", "b3.json", "b4.json", "b5.json"):
            sc.file(f"f9_rerun/{name}")
        stages = [("tierc15_ledger.py", ["--out-dir", str(rerun)]), ("tierc15_events.py", ["--out-dir", str(rerun)]),
                  ("tierc15_screens.py", ["--out-dir", str(rerun)]), ("tierc15_streams.py", ["--out-dir", str(rerun)]),
                  ("tierc15_sealed.py", ["--out-dir", str(rerun)]),
                  ("tierc15_rebuild.py", ["--out-dir", str(rerun), "--parts-dir", str(rerun)])]
        before = {f: sha_file(OUT / f) for f in ("LEDGER_TC15.csv", "SWEEP_EVENTS_TC15.csv", "REBUILD.json")}
        before.update({f"parts/b{i}.json": sha_file(OUT / "parts" / f"b{i}.json") for i in range(1, 6)})
        for prog, args in stages:                                   # one after another: one process at a time
            wait_for_the_bell()
            r = subprocess.run([PY, "-B", str(SCRIPTS / prog), *args], capture_output=True, text=True)
            say(f"  second run of {prog} into a scratch folder: exit {r.returncode}")
            if r.returncode != 0:
                say("    " + " | ".join((r.stderr or r.stdout).strip().splitlines()[-3:]))
                ok = False
        latched = latch_doc()["sha256"]
        for f in ("LEDGER_TC15.csv", "SWEEP_EVENTS_TC15.csv", "REBUILD.json"):
            first = sha_file(OUT / f)
            second = sha_file(rerun / f) if (rerun / f).exists() else "(not written)"
            same = first == second and first == latched[f] and first == before[f]
            say(f"  {f}")
            say(f"    first run  {first}  (the latch holds {latched[f][:16]}…)")
            say(f"    second run {second}  {'byte-identical' if same else 'DIFFERS'}")
            ok &= same
        parts_same = [i for i in range(1, 6) if (rerun / f"b{i}.json").exists() and sha_file(rerun / f"b{i}.json") == sha_file(OUT / "parts" / f"b{i}.json")]
        say(f"  the five parts behind REBUILD.json, second run against first: {len(parts_same)} of 5 byte-identical")
        ok &= len(parts_same) == 5
        untouched = all(sha_file(OUT / k) == v for k, v in before.items())
        say(f"  the first run's files were not written by the second (eight sha256 the same before and after): {'PASS' if untouched else 'FAIL'}")
        ok &= untouched
        # red leg: one byte changed in a scratch copy of the second ledger is seen
        red = sc.file("f9_rerun/LEDGER_red.csv")
        if (rerun / "LEDGER_TC15.csv").exists():
            b = bytearray((rerun / "LEDGER_TC15.csv").read_bytes())
            i = len(b) // 2
            while not chr(b[i]).isdigit():
                i += 1
            b[i] = ord("0") + (b[i] - ord("0") + 1) % 10
            red.write_bytes(bytes(b))
            caught = sha_file(red) != latched["LEDGER_TC15.csv"]
            say(f"  red leg: a rerun copy with one digit changed (byte {i}) has another sha256 ({sha_file(red)[:16]}…) and fails the comparison: {'shown' if caught else 'NOT CAUGHT'}")
            ok &= caught
        else:
            say("  FAIL red leg: no second ledger to doctor")
            ok = False
    finally:
        left = sc.clean()
        say("  the rerun copies deleted, each by its full path" + ("" if not left else f" — NOT removed: {len(left)}"))
        ok &= not left
    ok &= latch_holds(say)
    return bool(ok)


# ═════════════════════════════════════════════════════════ F-15-10 · NOTHING ELSE MOVED
def in_manifest(path: str) -> bool:
    return any(fnmatch.fnmatchcase(path, pat) for pat in MANIFEST)


def read_list(text: str) -> dict:
    """shasum lines `<sha256>  <path>` -> {path: sha256}."""
    out = {}
    for line in text.splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            out[p] = h.lstrip("\\")
    return out


def moved(listed: dict, root: Path) -> list:
    """The listed files outside the manifest whose sha256 under `root` is not the listed one: [(path, what)]."""
    out = []
    for p in sorted(listed):
        if in_manifest(p):
            continue
        f = root / p
        if not f.is_file():
            out.append((p, "gone"))
        elif sha_file(f) != listed[p]:
            out.append((p, "changed"))
    return out


def touched_rows(before: bytes, after: bytes) -> list:
    """1-based numbers of the rows that differ (a row = a line); rows only one side holds are named too."""
    a, b = before.split(b"\n"), after.split(b"\n")
    return [i + 1 for i in range(max(len(a), len(b))) if (a[i] if i < len(a) else None) != (b[i] if i < len(b) else None)]


O_NAMES = (("O_WRONLY", os.O_WRONLY), ("O_RDWR", os.O_RDWR), ("O_APPEND", os.O_APPEND), ("O_CREAT", os.O_CREAT),
           ("O_TRUNC", os.O_TRUNC), ("O_EXCL", os.O_EXCL))


def decode_flags(n: int) -> list:
    return [name for name, bit in O_NAMES if n & bit] or ["O_RDONLY"]


def is_write(mode: str) -> bool:
    """A mode that can write: a text mode holding w, a, + or x; or os.open flags holding O_WRONLY, O_RDWR, O_CREAT, O_APPEND or O_TRUNC."""
    if mode.startswith("flags="):
        try:
            return decode_flags(int(mode[6:])) not in (["O_RDONLY"], ["O_EXCL"])
        except ValueError:
            return True
    return any(ch in mode for ch in "wa+x")


def log_writes(text: str) -> tuple:
    """(lines, distinct write-opened (path, mode), those under a place never written)."""
    lines = [x.split("\t") for x in text.splitlines() if x]
    w = sorted({(x[0], x[1]) for x in lines if len(x) >= 2 and is_write(x[1])})
    bad = []
    for path, mode in w:
        real = os.path.realpath(path)
        for nv in NEVER_WRITTEN:
            for cand in (path, real):
                if (cand + "/").startswith(str(nv) + "/") or (cand + "/").startswith(os.path.realpath(str(nv)) + "/"):
                    bad.append((path, mode))
                    break
            else:
                continue
            break
    return len(lines), w, bad


def fixture_10(say) -> bool:
    ok = True
    sc = Scratch()
    try:
        if not GATE_LIST.exists():
            say("  FAIL research_outputs/tierc15/TRACKED_AT_GATE.sha256 is not there")
            return False
        listed = read_list(GATE_LIST.read_text(encoding="utf-8"))
        outside = [p for p in listed if not in_manifest(p)]
        say(f"  the list made at the gate (git ls-files, sha256 of each working-tree file): {len(listed)} files, sha256 of the list {sha_file(GATE_LIST)}; "
            f"{len(outside)} outside this contract's manifest, {len(listed) - len(outside)} inside it ({', '.join(sorted(p for p in listed if in_manifest(p)))})")
        ok &= len(listed) == 1325
        # what the daily routine (or anyone but this session) committed meanwhile
        commits = [x.split("\t", 1) for x in git("log", "--format=%h%x09%s", f"{GATE_PARENT}..HEAD").splitlines() if x]
        not_ours = [(h, s) for h, s in commits if not s.startswith(SESSION_PREFIX)]
        excused = {}
        say(f"  commits since the gate: {len(commits)}; this session's (subject begins \"{SESSION_PREFIX}\"): {len(commits) - len(not_ours)}; not this session's: {len(not_ours)}")
        for h, s in not_ours:
            files = [f for f in git("show", "--name-only", "--format=", h).splitlines() if f]
            kind = "the publisher's commit" if s.startswith("exchange: auto-publish") else "NOT this session's and not the publisher's"
            say(f"    {h} \"{s}\" ({kind}) wrote: {', '.join(files) if files else '(no file)'}")
            for f in files:
                excused[f] = h
        now_tracked = [f for f in git("ls-files", "-z").split("\0") if f]
        new = [f for f in now_tracked if f not in listed and not in_manifest(f)]
        new_in = [f for f in now_tracked if f not in listed and in_manifest(f)]
        m = moved(listed, ROOT)
        unexplained = [(p, w) for p, w in m if p not in excused] + [(p, "new tracked file") for p in new if p not in excused]
        for p, w in m:
            if p in excused:
                say(f"    {p}: {w} — written by commit {excused[p]}, named above")
        for p in new:
            if p in excused:
                say(f"    {p}: new — written by commit {excused[p]}, named above")
        for p, w in unexplained:
            detail = ""
            if w == "changed":
                try:
                    head = subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), "show", f"{GATE_PARENT}:{p}"], capture_output=True, check=True).stdout
                    if sha_bytes(head) == listed[p]:
                        rows = touched_rows(head, (ROOT / p).read_bytes())
                        detail = f" — rows touched: {rows[:8]}{'…' if len(rows) > 8 else ''}" + (" (rows added at the end only; no earlier row changed)" if (ROOT / p).read_bytes().startswith(head.rstrip(b"\n")) else "")
                except subprocess.CalledProcessError:
                    pass
            say(f"    MOVED: {p} ({w}){detail}")
        say(f"  every tracked file outside the manifest has the sha256 it had at the gate: {len(outside) - len(m)} of {len(outside)} the same; "
            f"{len(m)} differ ({len(m) - len([1 for p, w in m if p not in excused])} named in a commit above); new tracked files outside the manifest: {len(new)}; "
            f"new tracked files inside it: {len(new_in)}: " + ("PASS" if not unexplained else f"FAIL — {len(unexplained)} moved with no commit to name"))
        ok &= not unexplained
        pre = "research_outputs/tierc10/close/FIXTURES_CLOSE_ledger_append_root.txt"
        if pre in listed:
            head_sha = sha_bytes(subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), "show", f"{GATE_PARENT}:{pre}"], capture_output=True).stdout)
            say(f"  note: {pre} was already modified in the working tree before the gate; the gate's list holds its working-tree sha256 "
                f"({listed[pre][:16]}…, the committed one is {head_sha[:16]}…) and it is {'the same now' if sha_file(ROOT / pre) == listed[pre] else 'CHANGED since'}")
        # the one ledger inside the manifest: a block appended, no earlier row touched
        led = "exchange/status/LEDGER_APOLLO.md"
        at_gate = subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), "show", f"{GATE_PARENT}:{led}"], capture_output=True).stdout
        cur = (ROOT / led).read_bytes()
        if sha_bytes(at_gate) != listed.get(led):
            say(f"  {led} (inside the manifest): its bytes at the gate are not at hand (the committed copy is not the gate's): its earlier rows cannot be checked here")
        elif cur == at_gate:
            say(f"  {led} (inside the manifest: one block may be appended): not yet appended to; its {at_gate.count(10)} rows are the gate's")
        else:
            keeps = cur.startswith(at_gate)
            rows = [r for r in touched_rows(at_gate, cur) if r <= at_gate.count(b"\n")]
            say(f"  {led} (inside the manifest): {cur.count(10) - at_gate.count(10)} rows appended; the {at_gate.count(10)} rows of the gate "
                + ("are untouched: PASS" if keeps else f"are NOT all untouched — rows {rows[:8]}: FAIL"))
            ok &= keeps
        # the two logs of opened paths
        for name in ("OPENED_PATHS_B.txt", "OPENED_PATHS_D.txt"):
            p = OUT / name
            if not p.exists():
                say(f"  FAIL {name} is not there")
                ok = False
                continue
            n, w, bad = log_writes(p.read_text(encoding="utf-8", errors="replace"))
            where = {}
            for path, mode in w:
                key = ("research_outputs/tierc15/" if path.startswith(str(OUT) + "/") else "~/Naiad elsewhere" if path.startswith(str(ROOT) + "/")
                       else "scratch and temporary folders" if "/tmp/" in path or "/T/" in path or path.startswith("/private/var/folders/") or path.startswith("/var/folders/") else "elsewhere")
                where[key] = where.get(key, 0) + 1
            flags = sorted({mode for path, mode in w if mode.startswith("flags=")})
            say(f"  {name}: {n} lines; opened for writing (a mode holding w, a, + or x, or flags holding O_WRONLY/O_RDWR/O_CREAT/O_APPEND/O_TRUNC): {len(w)} distinct — "
                + " · ".join(f"{k} {v}" for k, v in sorted(where.items()))
                + ("" if not flags else " · flags decoded: " + "; ".join(f"{f} = {'|'.join(decode_flags(int(f[6:])))}" for f in flags)))
            for path, mode in w:
                if path.startswith(str(ROOT) + "/") and not in_manifest(os.path.relpath(path, str(ROOT))):
                    say(f"    FAIL written in ~/Naiad outside the manifest: {path} ({mode})")
                    ok = False
            say(f"    under ~/NaiadEngine, ~/venvs, ~/.cache/naiad/snapshots or the keychains, opened for writing: {len(bad)}" + ("" if not bad else " — FAIL: " + "; ".join(f"{a} ({b})" for a, b in bad[:5])))
            ok &= not bad
        say("  note: git is not Python and is outside the hook; this harness runs git only to read (rev-parse, log, show, ls-files, status — with --no-optional-locks)")
        # red leg 1: a touched ledger row is named (on a scratch copy of the tree and of the list)
        led0 = "LEDGER.md"
        original = (ROOT / led0).read_bytes()
        rows = original.split(b"\n")
        k = len(rows) // 2
        while not rows[k].strip():
            k += 1
        rows[k] = rows[k] + b" "
        tree = sc.dir("f10_tree")
        sc.file(f"f10_tree/{led0}").write_bytes(b"\n".join(rows))
        small = {led0: listed[led0]}
        clean_leg = moved(small, ROOT)
        red = moved(small, tree)
        named = touched_rows(original, (tree / led0).read_bytes())
        say(f"  red leg: on a scratch copy of the tree, one row of the root {led0} touched (a space added to row {k + 1} of {len(rows)}): the same test names the file "
            f"{[p for p, w in red]} and the row {named}; on the real tree it names {[p for p, w in clean_leg]}: " + ("shown" if red == [(led0, "changed")] and named == [k + 1] and not clean_leg else "NOT CAUGHT"))
        ok &= red == [(led0, "changed")] and named == [k + 1] and not clean_leg
        # red leg 2: a write under a sealed place in a log is caught, by letter and by flag
        fake = (f"{SNAPS}/fwd_20261225/klines/BTCUSDT_4h.parquet\trb\tx.py\n{SNAPS}/fwd_20261225/klines/BTCUSDT_4h.parquet\tr+b\tx.py\n"
                f"{HOME}/NaiadEngine/records/x.jsonl\tflags={os.O_WRONLY | os.O_CREAT | os.O_APPEND}\tx.py\n{HOME}/venvs/naiad/x.pyc\twb\tx.py\n"
                f"{HOME}/NaiadEngine/core/mixer.py\tflags={os.O_RDONLY}\tx.py\n")
        n, w, bad = log_writes(fake)
        say(f"  red leg: a scratch log of five lines — a snapshot tape read (rb), the same opened r+b, an engine record opened with flags O_WRONLY|O_CREAT|O_APPEND, "
            f"a .pyc written under ~/venvs, an engine file read by flags O_RDONLY — the same test names {len(bad)} (the three writes): " + ("shown" if len(bad) == 3 else "NOT CAUGHT"))
        ok &= len(bad) == 3
    finally:
        left = sc.clean()
        ok &= not left
    return bool(ok)


# ═════════════════════════════════════════════════════════ F-15-11 · BLIND, BY THE LOG
CHILD = """import sys
sys.path.insert(0, {scripts!r})
import tierc15_audit  # the hook, sending its log where TC15_OPENLOG says
f = open(sys.argv[1], "rb")   # opened and closed: not one byte is read
f.close()
"""


def fixture_11(say) -> bool:
    import tierc15_latch as LT
    ok = True
    sc = Scratch()
    try:
        log = OUT / "OPENED_PATHS_B.txt"
        latched = latch_doc()
        same = sha_file(log) == latched["sha256"]["OPENED_PATHS_B.txt"]
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
        bad = LT.forbidden_lines(log)
        contract = [x for x in lines if x.split("\t")[0].endswith(LT.CONTRACT)]
        say(f"  OPENED_PATHS_B.txt: {len(lines)} lines, sha256 {sha_file(log)[:16]}… ({'as latched at ' + latched['utc'] if same else 'NOT the latched one'})")
        say(f"  the test (the latch's own): a path holding any of {list(LT.FORBIDDEN)}, the contract's own copy excepted ({len(contract)} line(s) name it)")
        say(f"  lines that name a path under _reviewer_box/ or a file I7 forbids: {len(bad)}: " + ("PASS" if not bad and same else "FAIL" + "".join(f" | {x}" for x in bad[:5])))
        ok &= not bad and same
        # red leg: a small program that opens one reviewer's file, its log sent to scratch, is caught by the same test
        prog = sc.file("f11/opens_one.py")
        prog.write_text(CHILD.format(scripts=str(SCRIPTS)), encoding="utf-8")
        red_log = sc.file("f11/red.log")
        decoys = [sc.file("f11/Naiad_Setups_Record_decoy.txt"), sc.file("f11/Naiad_Record_decoy.txt"), sc.file("f11/Naiad_Trading_Playbook_decoy.txt")]
        for dcy in decoys:
            dcy.write_text("a decoy made by F-15-11; not the reviewer's\n", encoding="utf-8")
        real = ROOT / "_reviewer_box" / "README.md"
        targets = [real] + decoys + [prog]
        env = dict(os.environ, TC15_OPENLOG=str(red_log))
        d_before = (OUT / "OPENED_PATHS_D.txt").read_text(encoding="utf-8", errors="replace") if (OUT / "OPENED_PATHS_D.txt").exists() else ""
        for t in targets:
            r = subprocess.run([PY, "-B", str(prog), str(t)], capture_output=True, text=True, env=env)
            if r.returncode != 0:
                say(f"  FAIL the red leg's program could not open {t.name}: {r.stderr.strip().splitlines()[-1:]}")
                ok = False
        caught = LT.forbidden_lines(red_log) if red_log.exists() else []
        names = sorted({Path(x.split("\t")[0]).name for x in caught})
        want = sorted(["README.md"] + [x.name for x in decoys])
        say(f"  red leg: a small program opens one reviewer's file (_reviewer_box/README.md, opened and closed, no byte read) and three decoys named as I7 forbids, "
            f"under TC15_OPENLOG=<a scratch log>: the same test on that log names {len(caught)} line(s) — {names}: " + ("shown" if names == want else "NOT CAUGHT"))
        ok &= names == want
        innocent = [x for x in (red_log.read_text().splitlines() if red_log.exists() else []) if x.split("\t")[0].endswith("opens_one.py")]
        say(f"  and it does not name the program's own file, opened the same way ({len(innocent)} line(s) in the scratch log, none among the caught): "
            + ("PASS" if innocent and not any(x.split("\t")[0].endswith("opens_one.py") for x in caught) else "FAIL"))
        ok &= bool(innocent) and not any(x.split("\t")[0].endswith("opens_one.py") for x in caught)
        fake = sc.file("f11/contract.log")
        fake.write_text(f"{ROOT}/{LT.CONTRACT}\tr\tx.py\n{ROOT}/_reviewer_box/tc15_2026-12-26/other.md\tr\tx.py\n", encoding="utf-8")
        got = LT.forbidden_lines(fake)
        say(f"  the exception is the contract alone: of a scratch log naming the contract's copy and its neighbour in the same folder, the test names {len(got)} (the neighbour): "
            + ("PASS" if len(got) == 1 and "other.md" in got[0] else "FAIL"))
        ok &= len(got) == 1 and "other.md" in got[0]
        d_after = (OUT / "OPENED_PATHS_D.txt").read_text(encoding="utf-8", errors="replace") if (OUT / "OPENED_PATHS_D.txt").exists() else ""
        leaked = [x for x in d_after[len(d_before):].splitlines() if "/_reviewer_box/" in x]
        say(f"  the red leg put no reviewer's path in the real log (OPENED_PATHS_D.txt, the lines added meanwhile): {len(leaked)}")
        ok &= not leaked
    finally:
        left = sc.clean()
        ok &= not left
    # the second half: the separate checker's file
    bc = OUT / "BLIND_CHECK.json"
    if not bc.exists():
        say("  FAIL the second half: research_outputs/tierc15/BLIND_CHECK.json is not there — the separate checker (given the session's transcript and the latch's time) has not reported")
        try:
            pa = [x for x in json.loads((OUT / "PROGRESS.json").read_text()) if x.get("part") == "A"]
            say("  the checker's note about the pasted page of sealed answers: NOT AVAILABLE (no checker's file). What the session itself recorded at Part A: \"" + (pa[0]["status"] if pa else "nothing") + "\"")
        except Exception as ex:
            say(f"  the checker's note about the pasted page of sealed answers: NOT AVAILABLE (and PROGRESS.json could not be read: {ex})")
        return False
    try:
        doc = json.loads(bc.read_text(encoding="utf-8"))
    except ValueError as ex:
        say(f"  FAIL the second half: BLIND_CHECK.json is not JSON ({ex})")
        return False
    forb = doc.get("forbidden_before_latch")
    say(f"  the separate checker (BLIND_CHECK.json, sha256 {sha_file(bc)[:16]}…): checked = {doc.get('checked')!r} · forbidden file reads or commands before the latch: "
        f"{len(forb) if isinstance(forb, list) else repr(forb)}")
    for x in (forb if isinstance(forb, list) else []):
        say(f"    forbidden before the latch: {x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, sort_keys=True)}")
    say("  the checker's note (it speaks of the pasted page of sealed answers), in full: " + str(doc.get("notes", "(no note)")))
    for k in sorted(doc):
        if k not in ("checked", "forbidden_before_latch", "notes"):
            say(f"    {k}: {doc[k] if isinstance(doc[k], str) else json.dumps(doc[k], ensure_ascii=False, sort_keys=True)}")
    half2 = doc.get("checked") is True and isinstance(forb, list) and len(forb) == 0
    say("  the second half: " + ("no forbidden file read or command before the latch: PASS" if half2 else "FAIL"))
    return bool(ok and half2)


# ═════════════════════════════════════════════════════════ F-15-12 · REBUILD
def _cause(comp, rid: str) -> str:
    """What COMPARISON.json says of one row, whatever its shape."""
    found = None

    def walk(x):
        if isinstance(x, dict):
            if rid in (x.get("id"), x.get("row"), x.get("row_id")):
                return x
            for k in sorted(x):
                hit = walk(x[k])
                if hit is not None:
                    return hit
        elif isinstance(x, list):
            for y in x:
                hit = walk(y)
                if hit is not None:
                    return hit
        return None

    found = walk(comp)
    if found is None and isinstance(comp, dict) and isinstance(comp.get(rid.lower()), dict):
        found = comp[rid.lower()]
    if found is None and isinstance(comp, dict):
        for key in ("rows", "differs", "DIFFERS", "causes", "differing_rows"):
            v = comp.get(key)
            if isinstance(v, dict) and rid in v:
                found = v[rid]
                break
            if isinstance(v, list):
                hit = [x for x in v if isinstance(x, dict) and rid in (x.get("id"), x.get("row"), x.get("row_id"))]
                if hit:
                    found = hit[0]
                    break
        if found is None and rid in comp:
            found = comp[rid]
    if found is None:
        return "(COMPARISON.json does not name this row)"
    if isinstance(found, dict):
        for key in ("cause", "cause_in_one_line", "why", "reason", "explanation"):
            if found.get(key):
                return str(found[key])
    s = found if isinstance(found, str) else json.dumps(found, ensure_ascii=False, sort_keys=True)
    return s if len(s) <= 600 else s[:600] + "…"


def fixture_12(say) -> bool:
    say("  Part B's rows are REPORTED, never forced: a DIFFERS row does not make this fixture RED; it is GREEN when every one of the 66 rows is reported and the latch holds")
    ok = True
    doc = json.loads((OUT / "REBUILD.json").read_text(encoding="utf-8"))
    rows, order = doc["rows"], doc["row_order"]
    comp_path = OUT / "COMPARISON.json"
    comp = None
    if comp_path.exists():
        try:
            comp = json.loads(comp_path.read_text(encoding="utf-8"))
        except ValueError as ex:
            say(f"  COMPARISON.json is there but is not JSON ({ex})")
    reported, n = 0, {"SAME": 0, "DIFFERS": 0}
    for table in ("LG", "EV", "SC", "ST", "BK"):
        ids = [r for r in order if r[:2] == table]
        cells = []
        for r in ids:
            v = rows.get(r, {}).get("verdict")
            if v in n:
                n[v] += 1
                reported += 1
            cells.append(f"{r} {v}")
        say(f"  {table} ({len(ids)}): " + " · ".join(cells))
    stray = [r for r in order if r[:2] not in ("LG", "EV", "SC", "ST", "BK")]
    if stray:
        say(f"  FAIL rows of no table: {stray}")
        ok = False
    differs = [r for r in order if rows.get(r, {}).get("verdict") == "DIFFERS"]
    for r in differs:
        x = rows[r]
        say(f"  DIFFERS {r}: {x.get('what')}")
        say(f"    target {json.dumps(x.get('target'))} · mine {json.dumps(x.get('mine'))} · the row's own note: {x.get('notes')}")
        say(f"    cause, by COMPARISON.json: {_cause(comp, r)}" if comp is not None else "    cause, by COMPARISON.json: (COMPARISON.json is not written yet)")
    say(f"  {doc.get('verdict_line')} — rows reported {reported} of {len(order)} (the contract: 66): SAME {n['SAME']} · DIFFERS {n['DIFFERS']}" + (f" ({', '.join(differs)})" if differs else ""))
    counted = doc["counts"]["SAME"] == n["SAME"] and doc["counts"]["DIFFERS"] == n["DIFFERS"] and sorted(doc["counts"]["differs"]) == sorted(differs)
    say(f"  REBUILD.json's own counts say the same: {'PASS' if counted else 'FAIL'} · sealed answers printed: {len(doc.get('sealed_answers', {}))} of 18")
    ok &= reported == 66 and len(order) == 66 and len(set(order)) == 66 and counted and len(doc.get("sealed_answers", {})) == 18
    same = sha_file(OUT / "REBUILD.json") == latch_doc()["sha256"]["REBUILD.json"]
    say(f"  the REBUILD.json read here is the latched one: {'PASS' if same else 'FAIL'}")
    ok &= same
    ok &= latch_holds(say)
    # red leg: a row with no verdict is not counted as reported
    red = dict(rows)
    red[order[0]] = {k: v for k, v in rows[order[0]].items() if k != "verdict"}
    red_n = sum(1 for r in order if red.get(r, {}).get("verdict") in ("SAME", "DIFFERS"))
    say(f"  red leg: a copy (in memory) with the verdict of {order[0]} struck reports {red_n} of 66 and would be RED: {'shown' if red_n == 65 else 'NOT CAUGHT'}")
    ok &= red_n == 65
    return bool(ok)


# ═════════════════════════════════════════════════════════ the harness
FIXTURES = {1: ("SEALS AND HASHES", fixture_1), 2: ("THE TRADE RULE, BY HAND", fixture_2), 3: ("THE TWO KNOWN LEDGERS", fixture_3),
            4: ("SWEEP, BY HAND", fixture_4), 5: ("THE BOXES ARE THE PROGRAM'S", fixture_5), 6: ("THE TWIN IS ONE CHANGE", fixture_6),
            7: ("THE CORRECTED TAPE", fixture_7), 8: ("ONE LOOK FORWARD", fixture_8), 9: ("SAME TWICE", fixture_9),
            10: ("NOTHING ELSE MOVED", fixture_10), 11: ("BLIND, BY THE LOG", fixture_11), 12: ("REBUILD", fixture_12)}


def first_line() -> str:
    head = git("rev-parse", "--short", "HEAD").strip()
    st = [x for x in git("status", "--porcelain", "--untracked-files=all").splitlines() if x]
    tracked = sorted(x[3:] for x in st if not x.startswith("??"))
    new_code = sorted(x[3:] for x in st if x.startswith("??") and fnmatch.fnmatchcase(x[3:], "scripts/tierc15_*.py"))
    if not tracked and not new_code:
        clean = "yes"
    else:
        bits = []
        if tracked:
            bits.append("tracked files that differ from the commit: " + ", ".join(tracked))
        if new_code:
            bits.append("programs of this tier not committed: " + ", ".join(new_code))
        clean = "no — " + "; ".join(bits)
    return f"TIER-C15 fixtures · code {head} · tree clean: {clean}"


def run_one(n: int, fn, say) -> tuple:
    """(green, seconds).  A fixture that raises is RED; its traceback is printed."""
    t0 = time.monotonic()
    try:
        green = fn(say) is True
    except BaseException as ex:                                   # SystemExit too: a fixture that raises is a failing fixture
        if isinstance(ex, KeyboardInterrupt):
            raise
        for line in traceback.format_exc().rstrip().splitlines():
            say("  raised | " + line)
        green = False
    return green, time.monotonic() - t0


def main(argv) -> int:
    lines = []

    def say(line: str) -> None:
        line = str(line).replace(str(HOME), "~")
        lines.append(line)
        print(line, flush=True)

    names = []
    for a in argv:
        k = a.upper().replace("F-15-", "").replace("F15-", "").strip()
        if not k.isdigit() or int(k) not in FIXTURES:
            print(f"unknown fixture: {a} (say F-15-1 … F-15-12, or 1 … 12)")
            return 2
        names.append(int(k))
    whole = not names
    say(first_line())
    green, secs = {}, {}
    order = names or sorted(FIXTURES)
    for n in order:
        wait_for_the_bell()
        title, fn = FIXTURES[n]
        say(f"F-15-{n} {title}")
        if whole and n == 1:
            green[1], secs[1] = run_one(1, fixture_1_open, say)
            say("F-15-1: its closing half (the same hashes after the whole pass) and its verdict come after F-15-12")
            continue
        green[n], s = run_one(n, fn, say)
        secs[n] = s
        say(f"F-15-{n}: {'GREEN' if green[n] else 'RED'} ({s:.1f} s)")
    if whole:
        say("F-15-1 SEALS AND HASHES — the closing half, after the whole pass")
        g, s = run_one(1, fixture_1_close, say)
        green[1] = green[1] and g
        say(f"F-15-1: {'GREEN' if green[1] else 'RED'} ({secs[1] + s:.1f} s)")
    k = sum(green.values())
    say(f"{k} of {len(order) if not whole else 12} GREEN")
    if whole:
        tmp = TRANSCRIPT.with_suffix(".txt.tmp")
        tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        os.replace(tmp, TRANSCRIPT)
        print(f"transcript: {TRANSCRIPT}  sha256 {sha_file(TRANSCRIPT)}")
    return 0 if k == len(order) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
