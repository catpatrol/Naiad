#!/usr/bin/env python
"""Mirror sealed snapshots to the LaCie: a plain byte copy, then every destination file re-read
and compared with its seal.  Follows TC12-D.mirror: destination /Volumes/LaCie/Naiad/snapshots/<name>,
plus a SHA256SUMS beside the files.  Never deletes or overwrites: an existing destination file must
already equal its seal, else HALT.  Writes an attestation next to the snapshot's own seal record.

Usage: tierc13_mirror.py <snapshot> [<snapshot> ...]
Stated limit: a read served from the OS cache cannot be told from a read off the platter; --verify
re-hashes every destination file again on any later run.
"""
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierc13_seals as SEALS                              # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DEST = Path("/Volumes/LaCie/Naiad/snapshots")


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def attest_path(name: str) -> Path:
    if name.startswith("fwd_"):
        return ROOT / "research_outputs/forward1/snapshots" / name / "MIRROR_ATTEST.json"
    return ROOT / "research_outputs/tierc13/data/MIRROR_ATTEST.json"


def mirror(name: str, verify_only: bool) -> bool:
    src, dst = SEALS.SNAPS / name, DEST / name
    seal = SEALS.seal_map(name)
    files = sorted(p.relative_to(src).as_posix() for p in src.rglob("*") if p.is_file() and not p.name.startswith("."))
    unsealed = [f for f in files if f not in seal]
    if unsealed and unsealed != ["MANIFEST.json"]:
        raise SystemExit(f"HALT: {name} holds files with no seal: {unsealed[:5]}")
    bad_src = [f for f in files if f in seal and sha(src / f) != seal[f]]
    if bad_src:
        raise SystemExit(f"HALT: the SOURCE {name} fails its seal on {bad_src[:5]} — nothing copied")
    copied = 0
    rows = {}
    for f in files:
        d = dst / f
        want = seal.get(f) or sha(src / f)
        if not d.exists():
            if verify_only:
                raise SystemExit(f"HALT: {d} is absent")
            d.parent.mkdir(parents=True, exist_ok=True)
            tmp = d.with_name(d.name + ".part")
            shutil.copyfile(src / f, tmp)
            tmp.rename(d)
            copied += 1
        got = sha(d)                                        # re-read from the destination
        if got != want:
            raise SystemExit(f"HALT: {d} does not equal its seal (left in place, not overwritten)")
        rows[f] = {"sha256": got, "bytes": d.stat().st_size, "sealed": f in seal}
    extra = sorted(p.relative_to(dst).as_posix() for p in dst.rglob("*")
                   if p.is_file() and not p.name.startswith(".") and p.name != "SHA256SUMS") if dst.exists() else []
    if extra != files:
        raise SystemExit(f"HALT: the mirror's file set differs from the source: {sorted(set(extra) ^ set(files))[:5]}")
    sums = "".join(f"{v['sha256']}  {k}\n" for k, v in rows.items())
    sp = dst / "SHA256SUMS"
    if not sp.exists() and not verify_only:
        sp.write_text(sums)
    if sp.read_text() != sums:
        raise SystemExit(f"HALT: {sp} does not list the files as verified")
    doc = {"snapshot": name, "destination": str(dst), "files": len(rows), "bytes": sum(v["bytes"] for v in rows.values()),
           "copied_this_run": copied, "every_destination_file_reread_and_equal_to_its_seal": True,
           "file_set_equal": True, "sha256sums_sha256": hashlib.sha256(sums.encode()).hexdigest(),
           "verified_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "filesystem": "exFAT (case-insensitive); a plain byte copy, no clone",
           "limit": "a read served from the OS cache cannot be told from a read off the platter"}
    ap = attest_path(name)
    if not verify_only:
        ap.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    print(f"MIRROR {'VERIFIED' if verify_only else 'MADE AND VERIFIED'} · {name} · {len(rows)} files · "
          f"{doc['bytes']:,} B · copied {copied} · {dst}", flush=True)
    return True


if __name__ == "__main__":
    if not DEST.parent.parent.is_dir():
        raise SystemExit("HALT: /Volumes/LaCie is not mounted — mirror NOT RUN")
    names = [a for a in sys.argv[1:] if not a.startswith("-")]
    for n in names:
        mirror(n, "--verify" in sys.argv)
