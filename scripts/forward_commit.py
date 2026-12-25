#!/usr/bin/env python
"""The routine's commit step for the forward ledgers (TIER-C13 C3).  A daily job, after the forward jobs.

Commits the whole folder research_outputs/forward1/** — both ledgers, their CSVs, status and pin
records — and nothing outside it, locally.
No push.  No commit on a day with nothing new.  Anything already staged elsewhere is left staged.
"""
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCOPE = "research_outputs/forward1"


def git(*a, check=True):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=check)


def main() -> int:
    changed = git("status", "--porcelain", "--", SCOPE).stdout.strip()
    if not changed:
        print("forward_commit · nothing new under research_outputs/forward1 · no commit")
        return 0
    git("add", "--", SCOPE)
    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    r = git("commit", "-q", "-m", f"forward1(DAILY): the forward ledgers as of {day} — committed by the routine, not pushed",
            "--", SCOPE, check=False)
    if r.returncode:
        git("reset", "-q", "--", SCOPE, check=False)      # leave nothing staged for publish()'s guard to trip on
        why = ((r.stderr or r.stdout).strip().splitlines() or ["git commit failed"])[-1]
        print(f"forward_commit · FAILED: {why}")
        return 1
    files = [f for f in git("show", "--name-only", "-z", "--format=", "HEAD").stdout.split("\0") if f.strip()]
    files = [f.strip() for f in files]
    if any(not f.startswith(SCOPE + "/") for f in files):
        print(f"forward_commit · FAILED: the commit holds a path outside {SCOPE}")
        return 1
    print(f"forward_commit · committed {git('rev-parse', '--short', 'HEAD').stdout.strip()} · {len(files)} file(s) · not pushed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
