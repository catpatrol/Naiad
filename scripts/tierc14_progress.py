#!/usr/bin/env python
"""TIER-C14 · PROGRESS.json — rewritten after every part: {part, status, utc}, newest last.
Usage: tierc14_progress.py <part> <status>"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "research_outputs" / "tierc14" / "PROGRESS.json"


def mark(part: str, status: str) -> None:
    P.parent.mkdir(parents=True, exist_ok=True)
    doc = json.loads(P.read_text()) if P.exists() else {"tier": "TIER-C14", "parts": []}
    doc["parts"] = [p for p in doc["parts"] if p["part"] != part] + [
        {"part": part, "status": status, "utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}]
    doc.update(doc["parts"][-1])
    P.write_text(json.dumps(doc, indent=1) + "\n")
    print(f"PROGRESS · {part} · {status}")


if __name__ == "__main__":
    mark(sys.argv[1], sys.argv[2])
