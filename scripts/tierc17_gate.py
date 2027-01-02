#!/usr/bin/env python
"""TIER-C17 · Part 0, steps 2 to 6: no open session, the queue copy, the seals, the hashes, the open files, the list of
tracked files.  HALT on the first check that fails.  Prints one line per check.

    tierc17_gate.py            the checks alone (the fixtures and the rebuild call them again)
    tierc17_gate.py --write    the gate: also writes the queue copy and TRACKED_AT_GATE.sha256, each once"""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R  # noqa: E402
import tierc13_seals as S13  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc17"
BOX = ROOT / "_reviewer_box" / "tc17_2027-01-02"
LOOK = BOX / "look"
CONTRACT = BOX / "2027-01-02_TC17_APOLLO.md"
QUEUE = ROOT / "exchange" / "queue" / "2027-01-02_TC17_APOLLO.md"
GATE_LIST = OUT / "TRACKED_AT_GATE.sha256"
CONTRACT_SHA = "a23a634e4e11c48b75d7a859654d020b5b3d30abedf7919ffb3dca12ee8a783a"
RULER_SHA = "b38210637491ba47b541d58e5684e5145898f4e11dba12af85e9ae59ad83609c"
RULES16_SHA = "1b3dff78aeedf124a14ce5a4e19d1604315b53c00686be675c7471cb9257016e"
SUMS_SHA = "7c9b348f1ee99939b6c7ee21fc74c1d819143535c13e4face78f7388f32e809e"
LOOK_FILES = ("ROW_IDS.txt", "TAPES.txt", "TOY_ANSWERS.json", "TOY_TAPE.csv")
SNAP13 = Path.home() / ".cache" / "naiad" / "snapshots" / "tc13_20261225"


def wait_for_quiet() -> None:
    """No computation is started from three minutes before a four-hour UTC close to five minutes after it."""
    while True:
        s = time.time() % 14_400
        if 300 <= s < 14_400 - 180:
            return
        time.sleep(5)


def sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def forty_two() -> list:
    return sorted(p.name[:-len("_4h.parquet")] for p in (SNAP13 / "klines").glob("*_4h.parquet"))


def open_sessions() -> list:
    out = []
    for p in sorted((ROOT / "exchange" / "queue").glob("*_APOLLO.md")):
        if p != QUEUE and (p.read_text(encoding="utf-8").splitlines() or [""])[-1] == "BUILT: PENDING":
            out.append(str(p.relative_to(ROOT)))
    return out


def check(expect: dict | None = None) -> list:
    """The seals as TIER-C16's gate required them for the same 47 tapes, the two programs' hashes, the open files.
    `expect` overrides a hash (the red leg of F-17-1 only)."""
    e = {"ruler": RULER_SHA, "rules16": RULES16_SHA, "sums": SUMS_SHA}
    e.update(expect or {})
    out = []
    S13.require("fwd_20261225", R.HOME5)
    out.append(f"seal fwd_20261225: the home five's 4h tapes and funding ({len(R.HOME5)} coins) hold")
    S13.require("tc12_20261008", R.OTHER12)
    out.append(f"seal tc12_20261008: the twelve's 4h tapes and funding ({len(R.OTHER12)} coins) hold")
    c42 = forty_two()
    if len(c42) != 42:
        raise SystemExit(f"HALT: tc13_20261225 holds {len(c42)} 4h tapes, not 42")
    S13.require("tc13_20261225", c42)
    out.append("seal tc13_20261225: the 42 tapes and funding hold")
    for key, rel in (("ruler", "scripts/tierc13_ruler.py"), ("rules16", "scripts/tierc16_rules.py")):
        got = sha(ROOT / rel)
        if got != e[key]:
            raise SystemExit(f"HALT: {rel} has sha256 {got}, not {e[key]}")
        out.append(f"sha256 {rel}: {got}")
    got = sha(LOOK / "SHA256SUMS")
    if got != e["sums"]:
        raise SystemExit(f"HALT: look/SHA256SUMS has sha256 {got}, not {e['sums']}")
    out.append(f"sha256 look/SHA256SUMS: {got}")
    listed = {ln.split()[1].lstrip("*"): ln.split()[0] for ln in (LOOK / "SHA256SUMS").read_text().splitlines() if ln}
    if sorted(listed) != sorted(LOOK_FILES):
        raise SystemExit(f"HALT: look/SHA256SUMS lists {sorted(listed)}")
    for f in LOOK_FILES:
        if sha(LOOK / f) != listed[f]:
            raise SystemExit(f"HALT: look/{f} does not have the sha256 SHA256SUMS lists")
        out.append(f"look/{f}: OK")
    return out


def tracked() -> list:
    b = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], capture_output=True, check=True).stdout
    return [x.decode("utf-8") for x in b.split(b"\0") if x]


def write_copy() -> str:
    got = sha(CONTRACT)
    if got != CONTRACT_SHA:
        raise SystemExit(f"HALT: the contract has sha256 {got}, not {CONTRACT_SHA}")
    if not QUEUE.exists():
        QUEUE.write_bytes(CONTRACT.read_bytes())
    return f"sha256 exchange/queue/{QUEUE.name}: {sha(QUEUE)}"


def write_list() -> str:
    if not GATE_LIST.exists():
        rows = [f"{sha(ROOT / f)}  {f}" for f in tracked() if (ROOT / f).is_file()]
        GATE_LIST.write_text("\n".join(rows) + "\n", encoding="utf-8")
    return f"TRACKED_AT_GATE.sha256: {len(GATE_LIST.read_text(encoding='utf-8').splitlines())} tracked files"


if __name__ == "__main__":
    wait_for_quiet()
    write = "--write" in sys.argv[1:]
    if write:
        bad = open_sessions()
        if bad:
            raise SystemExit(f"HALT: {bad[0]} is still open")
        print("no earlier session is open")
        print(write_copy())
    for line in check():
        print(line)
    if write:
        print(write_list())
    print("GATE: ALL HOLD")
