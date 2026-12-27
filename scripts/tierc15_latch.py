#!/usr/bin/env python
"""TIER-C15 · the latch.  Written ONCE, when the ledger, the events file and REBUILD.json are complete:
the sha256 of LEDGER_TC15.csv, SWEEP_EVENTS_TC15.csv, REBUILD.json and OPENED_PATHS_B.txt, and the UTC time.
It refuses to write a second time.  From the moment it exists the log of opened paths goes to OPENED_PATHS_D.txt
(tierc15_audit), so nothing in the four files changes after it.

    tierc15_latch.py            write the latch (refused if it exists, or if REBUILD.json is incomplete)
    tierc15_latch.py --check    exit 0 only if the four files still have the latched sha256"""
import tierc15_audit  # noqa: F401
import hashlib
import json
import os
import sys
import time
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "research_outputs" / "tierc15"
FILES = ("LEDGER_TC15.csv", "SWEEP_EVENTS_TC15.csv", "REBUILD.json", "OPENED_PATHS_B.txt")
LATCH = OUT / "REBUILD.latch"
FORBIDDEN = ("/_reviewer_box/", "Naiad_Setups_Record", "Naiad_Record_", "Naiad_Trading_Playbook")
CONTRACT = "_reviewer_box/tc15_2026-12-26/2026-12-26_TC15_APOLLO.md"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def forbidden_lines(log: Path) -> list:
    """Lines of the log that name a path I7 forbids before the latch (the contract itself is allowed)."""
    bad = []
    for line in log.read_text().splitlines():
        path = line.split("\t")[0]
        if any(f in path for f in FORBIDDEN) and not path.endswith(CONTRACT):
            bad.append(line)
    return bad


def main(argv) -> int:
    if "--check" in argv:
        d = json.loads(LATCH.read_text())
        bad = [f for f in FILES if sha(OUT / f) != d["sha256"][f]]
        print("LATCH HOLDS" if not bad else f"LATCH BROKEN: {bad}")
        return 1 if bad else 0
    if LATCH.exists():
        print("REFUSED: REBUILD.latch exists; it is never written twice")
        return 2
    r = json.loads((OUT / "REBUILD.json").read_text())
    if len(r["rows"]) != 66 or len(r["sealed_answers"]) != 18:
        print("REFUSED: REBUILD.json does not hold 66 rows and 18 answers")
        return 2
    bad = forbidden_lines(OUT / "OPENED_PATHS_B.txt")
    if bad:
        print(f"REFUSED: the log of opened paths names {len(bad)} forbidden path(s) before the latch: {bad[:3]}")
        return 2
    # The hook logs each (path, mode) this process opens once.  So: open everything this program will ever open
    # FIRST (the latch's temporary file, the four files for reading), and only then take the hashes — after that
    # no line can be added to the log by this process, and the log's own hash is the hash of its final bytes.
    tmp = LATCH.with_suffix(".latch.tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    for f in FILES:
        sha(OUT / f)                                                      # priming: each is now in the log
    doc = {"what": "TIER-C15 · REBUILD.latch — Part B is complete; only now may the reviewer's files be opened",
           "sha256": {f: sha(OUT / f) for f in FILES},
           "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if doc["sha256"] != {f: sha(OUT / f) for f in FILES}:
        os.close(fd)
        os.unlink(tmp)
        print("REFUSED: a file changed while its hash was taken")
        return 2
    os.write(fd, (json.dumps(doc, indent=1, sort_keys=True) + "\n").encode())
    os.close(fd)
    os.replace(tmp, LATCH)
    print(f"LATCH WRITTEN {doc['utc']}")
    for f in FILES:
        print(f"  {doc['sha256'][f]}  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
