#!/usr/bin/env python
"""TIER-C13 · seals (I5): a sealed snapshot is verified BEFORE it is read, and never written.

tc12_20261008  -> research_outputs/tierc12/data/STAGE_D_MANIFEST.json
fwd_<date>     -> research_outputs/forward1/snapshots/<name>/SEAL.json over tc12's manifest
tc13_<date>    -> research_outputs/tierc13/data/SEAL.json
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPS = Path.home() / ".cache" / "naiad" / "snapshots"


def seal_map(name: str) -> dict:
    if name == "tc12_20261008":
        d = json.loads((ROOT / "research_outputs/tierc12/data/STAGE_D_MANIFEST.json").read_text())
        return {x["path"]: x["sha256"] for x in d["files"] + d["out_of_scope_snapshot_files"]}
    if name.startswith("fwd_"):
        d = json.loads((ROOT / "research_outputs/forward1/snapshots" / name / "SEAL.json").read_text())
        m = dict(seal_map("tc12_20261008"))
        m.update({k: v["sha256"] for k, v in d["files"].items()})
        return m
    d = json.loads((ROOT / "research_outputs/tierc13/data/SEAL.json").read_text())
    if d["snapshot"] != name:
        raise SystemExit(f"HALT: no seal on record for {name}")
    return {k: v["sha256"] for k, v in d["files"].items()}


def tape_files(names) -> list:
    return [f"{k}/{s}{x}" for s in names for k, x in (("klines", "_4h.parquet"), ("funding", ".parquet"))]


def mismatches(name: str, rels, root: Path | None = None) -> list:
    m = seal_map(name)
    root = root or SNAPS / name
    return [rel for rel in rels if m.get(rel) != hashlib.sha256((root / rel).read_bytes()).hexdigest()]


def require(name: str, coins) -> None:
    """HALT unless every tape about to be read matches its seal."""
    bad = mismatches(name, tape_files(coins))
    if bad:
        raise SystemExit(f"HALT: sealed snapshot {name} fails its seal on {bad}")
