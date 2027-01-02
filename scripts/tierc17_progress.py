#!/usr/bin/env python
"""TIER-C17 · PROGRESS.json: one line per call, a valid JSON list at every moment (written aside, then moved in; one
writer at a time, by a lock on the folder).

    tierc17_progress.py "<part>" "<what>"        appends {"utc", "part", "what"}"""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import fcntl
import json
import os
import sys
import time
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "research_outputs" / "tierc17" / "PROGRESS.json"


def note(part: str, what: str) -> dict:
    d = os.open(str(P.parent), os.O_RDONLY)
    try:
        fcntl.flock(d, fcntl.LOCK_EX)
        rows = json.loads(P.read_text()) if P.exists() else []
        row = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "part": part, "what": what}
        rows.append(row)
        tmp = P.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(tmp, P)
    finally:
        os.close(d)
    return row


if __name__ == "__main__":
    r = note(sys.argv[1], sys.argv[2])
    print(r["utc"], r["part"], "·", r["what"])
