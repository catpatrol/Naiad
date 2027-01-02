#!/usr/bin/env python
"""TIER-C17 · the log of opened paths (the contract's latch rule, I7).

Every program of this session imports this module FIRST.  From then on Python's own audit hook (event `open`)
writes each path the process opens, with its mode, once per process, to a log:

    research_outputs/tierc17/OPENED_PATHS_B.txt   until research_outputs/tierc17/REBUILD.latch exists
    research_outputs/tierc17/OPENED_PATHS_E.txt   from then on (nothing in the B log changes after the latch)

A line is  <path> TAB <mode> TAB <program>.  A mode given as a number (os.open) is written `flags=<n>`.
TC17_OPENLOG=<file> sends the log elsewhere: for the fixtures' red legs only.
The hook never raises and never changes what the program does.

TIER-C16's own programs, imported later, install a hook of their own that would append to a tracked file of that
tier: TC16_OPENLOG is pointed at the null device here, so nothing of TIER-C16 moves."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research_outputs" / "tierc17"
LATCH = OUT / "REBUILD.latch"

os.environ["TC16_OPENLOG"] = os.devnull
sys.dont_write_bytecode = True


def log_path() -> Path:
    alt = os.environ.get("TC17_OPENLOG")
    if alt:
        return Path(alt)
    return OUT / ("OPENED_PATHS_E.txt" if LATCH.exists() else "OPENED_PATHS_B.txt")


def install() -> Path:
    if getattr(sys, "_tc17_audit", None):
        return sys._tc17_audit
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
    sys._tc17_audit = p
    return p


install()
