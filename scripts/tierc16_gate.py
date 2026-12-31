#!/usr/bin/env python
"""TIER-C16 · Part 0, steps 3 to 6: the queue copy, the seals, the hashes, the open files, the list of tracked files.
HALT on the first check that fails.  Prints one line per check.

    tierc16_gate.py            the checks alone (the fixtures call them again)
    tierc16_gate.py --write    the gate: also writes the queue copy and TRACKED_AT_GATE.sha256, each once"""
import tierc16_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R  # noqa: E402
import tierc13_seals as S13  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc16"
LOOK = ROOT / "_reviewer_box" / "tc16_2026-12-31" / "look"
CONTRACT = ROOT / "_reviewer_box" / "tc16_2026-12-31" / "2026-12-31_TC16_APOLLO.md"
QUEUE = ROOT / "exchange" / "queue" / "2026-12-31_TC16_APOLLO.md"
GATE_LIST = OUT / "TRACKED_AT_GATE.sha256"
CONTRACT_SHA = "c776632079934c3d524404feaf9ba34f0548781abff0f2adb4b704b5fad196f0"
RULER_SHA = "b38210637491ba47b541d58e5684e5145898f4e11dba12af85e9ae59ad83609c"
SUMS_SHA = "e689df60b59e70560bf7a2e4d4e2a50f91efb8a9d069cc836be6ac731a7d2fd7"
LOOK_FILES = ("ROW_IDS.txt", "TAPES.txt", "TOY_ANSWERS.json", "TOY_TAPE.csv")
SNAP13 = Path.home() / ".cache" / "naiad" / "snapshots" / "tc13_20261225"


def sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def forty_two() -> list:
    return sorted(p.name[:-len("_4h.parquet")] for p in (SNAP13 / "klines").glob("*_4h.parquet"))


def check(expect: dict | None = None) -> list:
    """The seals as TIER-C15's gate required them for the same 47 tapes, the ruler, the open files.
    `expect` overrides a hash (the red leg of F-16-1 only)."""
    e = {"ruler": RULER_SHA, "sums": SUMS_SHA}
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
    got = sha(ROOT / "scripts" / "tierc13_ruler.py")
    if got != e["ruler"]:
        raise SystemExit(f"HALT: scripts/tierc13_ruler.py has sha256 {got}, not {e['ruler']}")
    out.append(f"sha256 the ruler: {got}")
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


def write_once() -> list:
    out = []
    got = sha(CONTRACT)
    if got != CONTRACT_SHA:
        raise SystemExit(f"HALT: the contract has sha256 {got}, not {CONTRACT_SHA}")
    if not QUEUE.exists():
        QUEUE.write_bytes(CONTRACT.read_bytes())
    out.append(f"sha256 exchange/queue/{QUEUE.name}: {sha(QUEUE)}")
    if not GATE_LIST.exists():
        rows = [f"{sha(ROOT / f)}  {f}" for f in tracked() if (ROOT / f).is_file()]
        GATE_LIST.write_text("\n".join(rows) + "\n", encoding="utf-8")
    out.append(f"TRACKED_AT_GATE.sha256: {len(GATE_LIST.read_text(encoding='utf-8').splitlines())} tracked files")
    return out


if __name__ == "__main__":
    for line in check():
        print(line)
    if "--write" in sys.argv[1:]:
        for line in write_once():
            print(line)
    print("GATE: ALL HOLD")
