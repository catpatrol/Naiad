#!/usr/bin/env python
"""TIER-C16 · the latch.  Written ONCE, when TOY.json and REBUILD.json are complete: the sha256 of both, of
OPENED_PATHS_B.txt and of scripts/tierc16_rules.py, and the UTC time.  It refuses to write a second time.  From the
moment it exists the log of opened paths goes to OPENED_PATHS_E.txt, so nothing in the four files changes after it.

    tierc16_latch.py            write the latch
    tierc16_latch.py --check    exit 0 only if the four files still have the latched sha256"""
import tierc16_audit  # noqa: F401
import hashlib
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research_outputs" / "tierc16"
LATCH = OUT / "REBUILD.latch"
FILES = {"TOY.json": OUT / "TOY.json", "REBUILD.json": OUT / "REBUILD.json",
         "OPENED_PATHS_B.txt": OUT / "OPENED_PATHS_B.txt", "scripts/tierc16_rules.py": ROOT / "scripts" / "tierc16_rules.py"}
BOX = "/_reviewer_box"
ALLOWED = (str(ROOT / "_reviewer_box/tc16_2026-12-31/look"), str(ROOT / "_reviewer_box/tc16_2026-12-31/2026-12-31_TC16_APOLLO.md"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def forbidden(path: str) -> bool:
    """I7: anything of the reviewer's box but the look folder and the contract; the two forbidden names anywhere."""
    name = path.rsplit("/", 1)[-1]
    if name.startswith("Naiad_Discretionary_Playbook") or name.startswith("ss7_"):
        return True
    if BOX not in path:
        return False
    return not (path == ALLOWED[1] or path == ALLOWED[0] or path.startswith(ALLOWED[0] + "/"))


def forbidden_lines(log: Path) -> list:
    return [ln for ln in log.read_text(encoding="utf-8").splitlines() if forbidden(ln.split("\t")[0])]


def broken() -> list:
    d = json.loads(LATCH.read_text())
    return [k for k, p in FILES.items() if sha(p) != d["sha256"][k]]


def main(argv) -> int:
    if "--check" in argv:
        bad = broken()
        print("LATCH HOLDS" if not bad else f"LATCH BROKEN: {bad}")
        return 1 if bad else 0
    if LATCH.exists():
        print("REFUSED: REBUILD.latch exists; it is never written twice")
        return 2
    if len(json.loads(FILES["REBUILD.json"].read_text())) != 306 or len(json.loads(FILES["TOY.json"].read_text())["figures"]) != 153:
        print("REFUSED: REBUILD.json does not hold 306 rows, or TOY.json 153 figures")
        return 2
    bad = forbidden_lines(FILES["OPENED_PATHS_B.txt"])
    if bad:
        print(f"REFUSED: the log names {len(bad)} forbidden path(s) before the latch: {bad[:3]}")
        return 2
    # The hook logs each (path, mode) this process opens once.  So: open everything this program will ever open
    # FIRST (the latch's temporary file, the four files), and only then take the hashes: after that no line can be
    # added to the log by this process, and the log's own hash is the hash of its final bytes.
    tmp = LATCH.with_suffix(".latch.tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    for p in FILES.values():
        sha(p)
    doc = {"what": "TIER-C16 · REBUILD.latch — Parts C and D are complete; only now may after_the_latch/ be opened",
           "sha256": {k: sha(p) for k, p in FILES.items()},
           "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if doc["sha256"] != {k: sha(p) for k, p in FILES.items()}:
        os.close(fd)
        os.unlink(tmp)
        print("REFUSED: a file changed while its hash was taken")
        return 2
    os.write(fd, (json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n").encode())
    os.close(fd)
    os.replace(tmp, LATCH)
    print(f"LATCH WRITTEN {doc['utc']}")
    for k in FILES:
        print(f"  {doc['sha256'][k]}  {k}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
