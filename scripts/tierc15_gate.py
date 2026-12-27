#!/usr/bin/env python
"""TIER-C15 · Part 0, step 4: seals and hashes, before any read.  HALT on the first that fails.
Prints one line per check; exits 0 only if all hold.  Writes nothing but the log of opened paths."""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R  # noqa: E402
import tierc13_seals as S13  # noqa: E402
import tierc14_tapes as T14  # noqa: E402

SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"
HL17 = ("BTC", "ETH", "SOL", "NEAR", "ZEC", "ENA", "PUMP", "HYPE", "MNT", "SUI", "LTC", "XMR", "BNB", "UNI", "kPEPE", "DOGE", "kBONK")
ETH5M = ("fwd_20261225/klines/ETHUSDT_5m.parquet", "5d48a50541e27b681aeb5d37d28bf3095a1d1a69d7c0dea6d5b775ea25db2312")
RULER = "b38210637491ba47b541d58e5684e5145898f4e11dba12af85e9ae59ad83609c"
BOX = "404cd4a060a208140ac1cec17c68177305ac824fa377f3c89c70505e489bb821"
ENGINE_AT = "2635bf0"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def forty_two() -> list:
    return sorted(p.name[:-len("_4h.parquet")] for p in (SNAPS / "tc13_20261225" / "klines").glob("*_4h.parquet"))


def check(expect: dict | None = None) -> list:
    """Every check of the gate; returns the lines.  `expect` overrides a hash (fixtures' red legs)."""
    e = {"ruler": RULER, "box": BOX, "eth5m": ETH5M[1]}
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
    snap = T14.require(HL17)
    out.append(f"seal {snap.name}: the seventeen Hyperliquid markets hold")
    got = sha((SNAPS / ETH5M[0]).read_bytes())
    if got != e["eth5m"]:
        raise SystemExit(f"HALT: {ETH5M[0]} has sha256 {got}, not {e['eth5m']}")
    out.append(f"sha256 {ETH5M[0]}: {got}")
    got = sha((ROOT / "scripts/tierc13_ruler.py").read_bytes())
    if got != e["ruler"]:
        raise SystemExit(f"HALT: scripts/tierc13_ruler.py has sha256 {got}, not {e['ruler']}")
    out.append(f"sha256 the ruler: {got}")
    box = subprocess.run(["git", "-C", str(Path.home() / "NaiadEngine"), "show", f"{ENGINE_AT}:setups/_box.py"],
                         capture_output=True, check=True).stdout
    got = sha(box)
    if got != e["box"]:
        raise SystemExit(f"HALT: the box program at {ENGINE_AT} has sha256 {got}, not {e['box']}")
    out.append(f"sha256 the box program at {ENGINE_AT}: {got}")
    return out


if __name__ == "__main__":
    for line in check():
        print(line)
    print("GATE: ALL HOLD")
