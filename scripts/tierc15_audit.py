#!/usr/bin/env python
"""TIER-C15 · the log of opened paths (the contract's latch rule).

Every program of this session imports this module FIRST.  From then on Python's own audit hook (event `open`)
writes each path the process opens, with its mode, once per process, to a log:

    research_outputs/tierc15/OPENED_PATHS_B.txt   until research_outputs/tierc15/REBUILD.latch exists
    research_outputs/tierc15/OPENED_PATHS_D.txt   from then on (nothing in the B log changes after the latch)

A line is  <path> TAB <mode> TAB <program>.  A mode given as a number (os.open) is written `flags=<n>`.
TC15_OPENLOG=<file> sends the log elsewhere: for fixtures' red legs and scratch runs only.
The hook never raises and never changes what the program does."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research_outputs" / "tierc15"
LATCH = OUT / "REBUILD.latch"


def log_path() -> Path:
    alt = os.environ.get("TC15_OPENLOG")
    if alt:
        return Path(alt)
    return OUT / ("OPENED_PATHS_D.txt" if LATCH.exists() else "OPENED_PATHS_B.txt")


def install() -> Path:
    if getattr(sys, "_tc15_audit", None):
        return sys._tc15_audit
    p = log_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(p), os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    prog = Path(sys.argv[0]).name if sys.argv and sys.argv[0] else "-"
    seen = set()

    def hook(event, args):
        if event != "open":
            return
        try:
            path, mode, flags = args
            if isinstance(path, bytes):
                path = path.decode("utf-8", "replace")
            if isinstance(path, int):                      # a descriptor reopened: no path to name
                return
            m = mode if isinstance(mode, str) and mode else f"flags={flags}"
            key = (str(path), m)
            if key in seen:
                return
            seen.add(key)
            os.write(fd, f"{os.path.abspath(str(path))}\t{m}\t{prog}\n".encode())
        except Exception:
            pass

    sys.addaudithook(hook)
    sys._tc15_audit = p
    return p


install()
