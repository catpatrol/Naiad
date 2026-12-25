#!/usr/bin/env python
"""TIER-C12 · THE WORKTREE ATTESTATION [LEANS L-0.12] — a review ran read-only, at the commit it names,
on the artifacts that commit records.

A FORK of scripts/tierc11_worktree_attest.py (its open/close protocol and its findings kept), plus the
four clauses of TC11-X's review/attest.sh, plus two clauses neither predecessor had (X-REC, SNAPSHOT).
Run by the ORCHESTRATOR from the main tree M; the lens works inside the printed path between the two
calls and writes nothing there.

  --commit <sha> --lens <name> --open [--event=build|fix-head] does, in order:
    (1) `git worktree add --detach M/.claude/worktrees/tc12-review-<lens> <sha>` (HALT if the path or an
        open record exists; the lens must match LENS_RX and is never a `wf_*` name);
    (2) copies into the worktree every research_outputs/tierc12/**/*.parquet of M that is not under a
        `_det_*` directory and not under x_rec/ (git does not carry them), recording a per-file sha map;
    (3) copies read-only (mode TC10_MODE) the frozen-estate records the lineage reads at import from its
        own tree — ESTATE_STAGED, plus any `--estate-record=<rel>` the orchestrator names — each held to
        M's bytes;
    (4) reads the REVIEWED COMMIT's own record, `git show <sha>:research_outputs/tierc12/PROGRESS.json`:
        every record's artifact_shas, the LAST record naming a path in the walk order of
        tierc12_progress governing [L-0.4 (1)] — STAGED != RECORD, STAGED NOT IN RECORD, RECORDED NOT
        STAGED, NO RECORD;
    (5) records BEFORE with X's four clauses, each through `git --no-optional-locks -C <worktree>`:
        `rev-parse HEAD`; `rev-parse --abbrev-ref HEAD` (detached iff it prints HEAD); `status
        --porcelain=v1 --untracked-files=all`; `status --porcelain=v1 --ignored=matching` (its sha256
        and line count);
    (6) X-REC: M's research_outputs/tierc12/x_rec/ (or `--xrec-root=DIR`) is verified against its
        X_REC_MANIFEST.json, whose own sha must be the one the reviewed commit's record certifies;
    (7) SNAPSHOT: the sha of a (path, bytes, mtime_ns) listing — stat only, no file opened — of the
        snapshot the reviewed commit's Stage D manifest names.
    It prints the worktree path.  Findings met at --open are printed on stderr and carried into the
    --close verdict; --open still exits 0 so that --close always runs and removes the worktree.
  --lens <name> --close [--out-dir=DIR] records AFTER the same way, removes the worktree and writes
    research_outputs/tierc12/review/attest/<event>/<lens>.json (verdict, findings, fails_if) in M,
    outside the reviewed tree.  Exit 0 iff GREEN.
  --bind [--root=DIR] is the TC12-LEANS event, where the reviewed object is text: every bind of
    research_outputs/tierc12/review/WORKTREE_ATTEST_LEANS.jsonl against the bytes on file.

RED at --close (exit 1) on any one of: HEAD != the reviewed sha, or not detached, or porcelain
non-empty, before or after; the ignored listing's sha after != before (this is what catches a
__pycache__); a staged file changed, vanished, or a staged-class file appeared; a staged estate record
or its main-tree bytes moved; a finding of the record check at --open; the X-REC verification failing
at open or close; the snapshot listing sha moved (or the snapshot not named / not on file); the
worktree unreadable or not removed.

THE MAIN TREE'S OWN STATE (HEAD, branch, porcelain — the tool's own record directory left out) is
recorded before the worktree exists and after it is removed, with the list of what moved.  It is
ATTESTED, never a RED class: L-0.12's RED list is closed, and the orchestrator and the other lenses'
records share the main tree during a review.

`--root=DIR` names another main tree (the fixtures' scratch repositories); DIR must be the top level
of its own repository.  Stdlib only (and the stdlib-only tierc12_progress, for the walk order); no
shim, no lineage, no numpy.  THE ONE SUBPROCESS SITE is `git` below [L-0.22 (iv): `worktree`,
`rev-parse`, `status`, `show`]; scripts/tierc12_attest_fixtures.py plants every RED above.

    ~/venvs/naiad/bin/python -B scripts/tierc12_worktree_attest.py --commit <sha> --lens <name> --open
    ~/venvs/naiad/bin/python -B scripts/tierc12_worktree_attest.py --lens <name> --close
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import tierc12_progress as P                  # walk_order(): the order of the last-record law (stdlib only)

ROOT = P.ROOT
T12 = P.T12
WT_DIR = ".claude/worktrees"
WT_PREFIX = "tc12-review-"
ATTEST_DIR = T12 + "/review/attest"
EVENTS = ("build", "fix-head")
PROGRESS_REL = T12 + "/PROGRESS.json"
STAGE_D_REL = T12 + "/data/STAGE_D_MANIFEST.json"
SNAPSHOT_KEY = "snapshot_root"
XREC_REL = T12 + "/x_rec"
XREC_MANIFEST = "X_REC_MANIFEST.json"
BIND_REL = T12 + "/review/WORKTREE_ATTEST_LEANS.jsonl"
STAGE_GLOBS = (T12 + "/**/*.parquet",)
STAGE_PREFIX, STAGE_SUFFIX = T12 + "/", ".parquet"
DET_PREFIX = "_det_"
# The frozen-estate records the lineage reads AT IMPORT from its own tree (tierc10_panel:
# resolve_unseen12() at import): staged read-only, held to the MAIN tree's bytes — they are the
# estate's, never in TC12's PROGRESS record.
ESTATE_STAGED = ("research_outputs/tierc10/data/STAGE_D_MANIFEST.json",)
ESTATE_PREFIXES = ("research_outputs/tierc10/", "research_outputs/tierc11/")
TC10_MODE = 0o444
LENS_RX = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
LENS_BANNED_PREFIX = "wf_"
FLAGS = ("--open", "--close", "--bind", "--commit", "--lens")
VALUE_FLAGS = ("--event=", "--out-dir=", "--xrec-root=", "--root=", "--estate-record=")
FAILS_IF = ("HEAD != the reviewed commit, or not detached, or porcelain non-empty, before or after; the "
            "ignored listing's sha after != before; at open a staged file whose sha differs from, or is "
            "absent from, the reviewed commit's PROGRESS.json record (the last record naming a path "
            "governs), or a recorded file of the staged class not staged, or no readable record; a staged "
            "estate record not the main tree's bytes or not staged; at close a staged file (parquet or "
            "estate record) changed, vanished or appeared since open, or an estate record's main-tree "
            "bytes moved; x_rec not its manifest, or the manifest not the sha the reviewed commit "
            "certifies, at open or close; the snapshot listing sha moved, or the snapshot not named or "
            "not on file; the worktree unreadable or not removed")


class GitError(RuntimeError):
    """git exited non-zero (its stderr, clipped)."""


def halt(msg: str):
    raise SystemExit(f"HALT: {msg}")


def git(args: list, cwd) -> str:
    """THE ONE SUBPROCESS SITE of this module: `git --no-optional-locks -C <cwd> <args>`."""
    try:
        return subprocess.run(["git", "--no-optional-locks", "-C", str(cwd), *args], check=True,
                              capture_output=True, text=True).stdout
    except subprocess.CalledProcessError as e:
        raise GitError(f"git {args[0]} exited {e.returncode}: {(e.stderr or '').strip()[:200]}") from None


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha_file(p: Path) -> str:
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def listing(text: str) -> tuple:
    """(sha256, line count) of a porcelain listing, as X's attest.sh takes them (trailing newline off)."""
    return sha_bytes(text.rstrip("\n").encode("utf-8")), sum(1 for x in text.splitlines() if x)


# ═══════════════════════════════════════════════════════════════ X'S FOUR CLAUSES
def state(wt) -> dict:
    """HEAD · detached · porcelain · the ignored listing, each through git -C <worktree>."""
    head = git(["rev-parse", "HEAD"], wt).strip()
    sym = git(["rev-parse", "--abbrev-ref", "HEAD"], wt).strip()
    por = git(["status", "--porcelain=v1", "--untracked-files=all"], wt)
    ign = git(["status", "--porcelain=v1", "--ignored=matching"], wt)
    por_sha, por_n = listing(por)
    ign_sha, ign_n = listing(ign)
    return {"head": head, "symbolic": sym, "detached": sym == "HEAD", "porcelain": por,
            "porcelain_sha256": por_sha, "porcelain_lines": por_n,
            "ignored": [x for x in ign.splitlines() if x], "ignored_sha256": ign_sha, "ignored_lines": ign_n}


def state_findings(rec: dict, after: dict) -> list:
    out = []
    for tag, st in (("before", rec["before"]), ("after", after)):
        if st["head"] != rec["commit"]:
            out.append(f"HEAD {tag} {st['head'][:12]} != reviewed commit {rec['commit'][:12]}")
        if not st["detached"]:
            out.append(f"NOT DETACHED {tag}: `rev-parse --abbrev-ref HEAD` prints {st['symbolic']!r}, not 'HEAD'")
        if st["porcelain"].strip():
            out.append(f"porcelain {tag} not empty: {st['porcelain'].strip()[:400]}")
    b = rec["before"]
    if after["ignored_sha256"] != b["ignored_sha256"]:
        was, now = b.get("ignored", []), after["ignored"]
        out.append(f"IGNORED LISTING MOVED: sha at open {b['ignored_sha256'][:12]}… ({b['ignored_lines']} "
                   f"lines) vs at close {after['ignored_sha256'][:12]}… ({after['ignored_lines']} lines); "
                   f"appeared {[x for x in now if x not in was][:8]}, gone {[x for x in was if x not in now][:8]}")
    return out


def main_state(main: Path, out: Path) -> dict:
    """The MAIN tree's own HEAD, branch and porcelain — the lines under this tool's record directory
    left out (its own open records and the other lenses' attestations)."""
    por = git(["status", "--porcelain=v1", "--untracked-files=all"], main)
    own = out.relative_to(main).as_posix() + "/" if out.is_relative_to(main) else None
    lines = [x for x in por.splitlines() if x and not (own and x[len("XY "):].startswith(own))]
    return {"head": git(["rev-parse", "HEAD"], main).strip(),
            "branch": git(["rev-parse", "--abbrev-ref", "HEAD"], main).strip(),
            "porcelain_sha256": sha_bytes("\n".join(lines).encode("utf-8")), "porcelain_lines": len(lines)}


# ═══════════════════════════════════════════════════════════════ THE STAGED ARTIFACTS
def staged_class(rel: str) -> bool:
    """A path of the staged class: a parquet under research_outputs/tierc12/, under no `_det_*`
    directory and not under x_rec/."""
    return (rel.startswith(STAGE_PREFIX) and rel.endswith(STAGE_SUFFIX)
            and not rel.startswith(XREC_REL + "/")
            and not any(p.startswith(DET_PREFIX) for p in rel.split("/")[:-1]))


def scan_staged(tree: Path) -> dict:
    """{rel: sha256} of every staged-class file under `tree`, in path order."""
    out = {}
    for pat in STAGE_GLOBS:
        for p in sorted(tree.glob(pat)):
            rel = p.relative_to(tree).as_posix()
            if staged_class(rel) and p.is_file():
                out[rel] = sha_file(p)
    return dict(sorted(out.items()))


def stage_artifacts(wt: Path, main: Path) -> dict:
    """Copy the staged-class files from the main tree into the worktree; {rel: sha256 of the COPY}."""
    staged = {}
    for pat in STAGE_GLOBS:
        for src in sorted(main.glob(pat)):
            rel = src.relative_to(main).as_posix()
            if not staged_class(rel) or not src.is_file():
                continue
            dst = wt / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            staged[rel] = sha_file(dst)
    return dict(sorted(staged.items()))


def stage_estate(wt: Path, main: Path, rels) -> dict:
    """Copy EXACTLY the estate records `rels` from the main tree into the worktree at the same
    relative paths, each made read-only (TC10_MODE); {rel: sha256 of the COPY}.  A record the
    reviewed commit itself carries is left as the commit has it; one the main tree lacks is not
    staged (estate_findings names it)."""
    staged = {}
    for rel in rels:
        src, dst = main / rel, wt / rel
        if not dst.exists():
            if not src.is_file():
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            dst.chmod(TC10_MODE)
        staged[rel] = sha_file(dst)
    return dict(sorted(staged.items()))


def estate_findings(staged: dict, main: Path, rels, tail: str = "") -> list:
    """Each staged estate record against the MAIN tree's own bytes (never against PROGRESS)."""
    out = []
    for rel in rels:
        m = main / rel
        msha = sha_file(m) if m.is_file() else None
        if rel not in staged:
            out.append(f"ESTATE RECORD NOT STAGED: {rel} (no staged copy){tail}")
        elif msha is None:
            out.append(f"ESTATE RECORD != MAIN TREE: {rel} staged sha {staged[rel][:12]}… but the main "
                       f"tree has no such file{tail}")
        elif staged[rel] != msha:
            out.append(f"ESTATE RECORD != MAIN TREE: {rel} staged sha {staged[rel][:12]}… vs the main "
                       f"tree's {msha[:12]}…{tail}")
    return out


def rehash(wt: Path, staged: dict) -> list:
    out = []
    for rel, sha in staged.items():
        p = wt / rel
        if not p.is_file():
            out.append(f"STAGED VANISHED: {rel} (sha at open {sha[:12]}…)")
        elif (got := sha_file(p)) != sha:
            out.append(f"STAGED CHANGED: {rel} sha at open {sha[:12]}… vs at close {got[:12]}…")
    return out


def rehash_findings(wt: Path, staged: dict) -> list:
    now = scan_staged(wt)
    return rehash(wt, staged) + [f"STAGED-CLASS APPEARED: {rel} (sha {now[rel][:12]}…) — not staged at open"
                                 for rel in now if rel not in staged]


# ═══════════════════════════════════════════════════════════════ THE REVIEWED COMMIT'S RECORD
def commit_record(commit: str, main: Path) -> tuple:
    """The reviewed commit's PROGRESS.json record: ({path: sha256}, provenance, findings).  Every
    record's artifact_shas, walked in tierc12_progress's walk order; a path several records name takes
    the LAST one's sha [L-0.4 (1)], and the superseded count is recorded."""
    try:
        raw = git(["show", f"{commit}:{PROGRESS_REL}"], main)
    except GitError as e:
        return {}, {"path": PROGRESS_REL}, [f"NO RECORD: git show {commit[:12]}:{PROGRESS_REL} failed ({e})"]
    prov = {"path": PROGRESS_REL, "blob_sha256": sha_bytes(raw.encode("utf-8"))}
    try:
        stages = json.loads(raw)["stages"]
        by_id = {str(s["stage"]): s for s in stages}
        order = P.walk_order()
        stray = sorted(set(by_id) - set(order))
        if stray or len(by_id) != len(stages):
            return {}, prov, [f"NO RECORD: {PROGRESS_REL} at {commit[:12]} holds a record id twice, or one "
                              f"outside the walk order {stray} — the last-record law cannot be read"]
        rec, superseded = {}, 0
        for rid in order:
            for path, v in (by_id.get(rid, {}).get("artifact_shas") or {}).items():
                sha = str(v["sha256"] if isinstance(v, dict) else v)
                if path in rec and rec[path] != sha:
                    superseded += 1
                rec[path] = sha
    except (ValueError, KeyError, TypeError) as e:
        return {}, prov, [f"NO RECORD: {PROGRESS_REL} at {commit[:12]} is not a readable record "
                          f"({type(e).__name__}: {e})"]
    prov.update(records=len(by_id), recorded_paths=len(rec),
                recorded_staged_class=sum(map(staged_class, rec)), superseded_records=superseded)
    return rec, prov, []


def record_findings(staged: dict, record: dict) -> list:
    out = []
    for rel, sha in staged.items():
        if rel not in record:
            out.append(f"STAGED NOT IN RECORD: {rel} (sha {sha[:12]}…) — the reviewed commit's "
                       f"PROGRESS.json lacks it")
        elif record[rel] != sha:
            out.append(f"STAGED != RECORD: {rel} staged sha {sha[:12]}… vs the reviewed commit's record "
                       f"{record[rel][:12]}…")
    for rel in sorted(record):
        if staged_class(rel) and rel not in staged:
            out.append(f"RECORDED NOT STAGED: {rel} (the reviewed commit records {record[rel][:12]}…; "
                       f"the main tree has no such file)")
    return out


# ═══════════════════════════════════════════════════════════════ THE X-REC CLAUSE
def xrec_state(xrec, certified_sha, tail: str = "") -> tuple:
    """(block, findings): every copy under `xrec` against X_REC_MANIFEST.json (path set and sha), and
    the manifest's own sha against the one the reviewed commit's record certifies for it."""
    xrec = Path(xrec)
    mpath = xrec / XREC_MANIFEST
    block = {"root": str(xrec), "certified_sha256": certified_sha}
    if not mpath.is_file():
        return block, [f"X-REC MANIFEST MISSING: no {XREC_MANIFEST} under the x_rec root{tail}"]
    block["manifest_sha256"] = sha_file(mpath)
    out = []
    if certified_sha is None:
        out.append(f"X-REC MANIFEST NOT IN RECORD: the reviewed commit's record names no "
                   f"{XREC_REL}/{XREC_MANIFEST}{tail}")
    elif block["manifest_sha256"] != certified_sha:
        out.append(f"X-REC MANIFEST != RECORD: the manifest hashes to {block['manifest_sha256'][:12]}…, "
                   f"the reviewed commit certifies {certified_sha[:12]}…{tail}")
    try:
        rows = {str(r["copy"]): str(r["sha256"]) for r in json.loads(mpath.read_text(encoding="utf-8"))["files"]}
    except (ValueError, KeyError, TypeError) as e:
        return block, out + [f"X-REC MANIFEST UNREADABLE: {type(e).__name__}: {e}{tail}"]
    pre = XREC_REL + "/"
    on_disk = set()
    for d, dirs, names in os.walk(xrec):
        dirs.sort()
        on_disk |= {pre + (Path(d) / x).relative_to(xrec).as_posix() for x in names}
    on_disk.discard(pre + XREC_MANIFEST)
    total = 0
    for copy in sorted(rows):
        p = xrec / copy[len(pre):]
        if not copy.startswith(pre) or not p.is_file():
            out.append(f"X-REC MISSING: {copy} — a manifest row with no file under the x_rec root{tail}")
            continue
        total += p.stat().st_size
        if (got := sha_file(p)) != rows[copy]:
            out.append(f"X-REC != MANIFEST: {copy} hashes to {got[:12]}…, its manifest row says "
                       f"{rows[copy][:12]}…{tail}")
    out += [f"X-REC UNLISTED: {p} — a file under the x_rec root with no manifest row{tail}"
            for p in sorted(on_disk - set(rows))]
    block.update(n_files=len(rows), bytes=total)
    return block, out


# ═══════════════════════════════════════════════════════════════ THE SNAPSHOT CLAUSE
def snapshot_named(commit: str, main: Path) -> tuple:
    """(snapshot root or None, findings): the snapshot the reviewed commit's Stage D manifest names."""
    try:
        name = json.loads(git(["show", f"{commit}:{STAGE_D_REL}"], main))[SNAPSHOT_KEY]
    except (GitError, ValueError, KeyError, TypeError) as e:
        return None, [f"SNAPSHOT NOT NAMED: {STAGE_D_REL} at {commit[:12]} names no `{SNAPSHOT_KEY}` "
                      f"({type(e).__name__}: {str(e)[:160]})"]
    if not isinstance(name, str) or not name:
        return None, [f"SNAPSHOT NOT NAMED: {STAGE_D_REL} at {commit[:12]} holds `{SNAPSHOT_KEY}` = {name!r}"]
    return name, []


def snapshot_listing(root) -> dict:
    """The sha of a snapshot's (path, bytes, mtime_ns) listing — stat only, no file opened (the form
    of tierc12_frozen.snapshot_listing)."""
    d = Path(root)
    if not d.is_dir():
        return {"root": str(d), "on_file": False}
    rows, total = [], 0
    for here, dirs, names in os.walk(d):
        dirs.sort()
        for x in sorted(names):
            st = (Path(here) / x).stat()
            rows.append(f"{(Path(here) / x).relative_to(d).as_posix()}\t{st.st_size}\t{st.st_mtime_ns}\n")
            total += st.st_size
    return {"root": str(d), "on_file": True, "n_files": len(rows), "bytes": total,
            "listing_sha256": sha_bytes("".join(sorted(rows)).encode("utf-8"))}


def snapshot_findings(before: dict | None, after: dict | None = None) -> list:
    if before is None:
        return []                               # not named: snapshot_named already said so
    if not before["on_file"]:
        return [f"SNAPSHOT NOT ON FILE: {before['root']} is no directory"]
    if after is not None and after != before:
        return [f"SNAPSHOT LISTING MOVED: {before['root']} — the (path, bytes, mtime_ns) listing at open "
                f"{before['listing_sha256'][:12]}… ({before['n_files']} files) is not the listing at close"]
    return []


# ═══════════════════════════════════════════════════════════════ OPEN · CLOSE
def check_lens(lens: str) -> str:
    if not LENS_RX.fullmatch(lens or ""):
        halt(f"lens {lens!r} is not a plain name ([A-Za-z0-9._-], ≤ 64)")
    if lens.startswith(LENS_BANNED_PREFIX):
        halt(f"lens {lens!r}: a `{LENS_BANNED_PREFIX}*` name is a workflow worktree's, never a review lens")
    return lens


def check_main(main) -> Path:
    """`main` must be the top level of its own repository (git would otherwise act on a parent's)."""
    main = Path(main).resolve()
    try:
        top = git(["rev-parse", "--show-toplevel"], main).strip() if main.is_dir() else ""
    except GitError:
        top = ""
    if not top or Path(top).resolve() != main:
        halt(f"{main} is not the top level of a git repository")
    return main


def out_dir(main: Path, out) -> Path:
    return Path(out).resolve() if out is not None else main / ATTEST_DIR


def wt_path(lens: str, main: Path = ROOT) -> Path:
    return Path(main) / WT_DIR / f"{WT_PREFIX}{check_lens(lens)}"


def open_record(lens: str, out: Path):
    """The open record of `lens`, under whichever event directory holds it (None: nothing is open)."""
    hits = [p for p in (out / e / f"{lens}.open.json" for e in EVENTS) if p.exists()]
    if len(hits) > 1:
        halt(f"lens {lens!r} has {len(hits)} open records under {out} — close them by hand")
    return hits[0] if hits else None


def remove_wt(wt: Path, main: Path) -> None:
    git(["worktree", "remove", "--force", str(wt)], main)


def render(rec: dict) -> str:
    return json.dumps(rec, indent=2, sort_keys=True) + "\n"


def open_wt(commit: str, lens: str, event: str = EVENTS[0], main=ROOT, out=None, xrec=None,
            estate_records=()) -> dict:
    main = check_main(main)
    out = out_dir(main, out)
    wt = wt_path(lens, main)
    if event not in EVENTS:
        halt(f"--event={event!r}: the review events are {list(EVENTS)}")
    rels = tuple(dict.fromkeys(ESTATE_STAGED + tuple(estate_records)))
    bad = [r for r in rels if not r.startswith(ESTATE_PREFIXES) or ".." in r.split("/")]
    if bad:
        halt(f"--estate-record {bad}: not a path under the frozen estate {list(ESTATE_PREFIXES)}")
    if wt.exists():
        halt(f"{wt} exists — close it first")
    if (op := open_record(lens, out)) is not None:
        halt(f"{op} exists — close that review first")
    xrec = Path(xrec).resolve() if xrec is not None else main / XREC_REL
    main_before = main_state(main, out)
    commit = git(["rev-parse", "--verify", f"{commit}^{{commit}}"], main).strip()
    git(["worktree", "add", "--detach", str(wt), commit], main)
    try:
        staged = stage_artifacts(wt, main)
        staged_estate = stage_estate(wt, main, rels)
        record, prov, rec_find = commit_record(commit, main)
        open_findings = rec_find + record_findings(staged, record) + estate_findings(staged_estate, main, rels)
        before = state(wt)
        x_block, x_find = xrec_state(xrec, record.get(f"{XREC_REL}/{XREC_MANIFEST}"))
        snap_root, s_find = snapshot_named(commit, main)
        snap = snapshot_listing(snap_root) if snap_root is not None else None
        open_findings += x_find + s_find + snapshot_findings(snap)
        rec = {"lens": lens, "event": event, "commit": commit, "worktree": str(wt), "before": before,
               "staged_artifacts": len(staged),
               "staged_sha256": sha_bytes(json.dumps(staged, sort_keys=True).encode("utf-8")),
               "staged_files": staged, "estate_records": list(rels), "staged_estate": staged_estate,
               "progress_record": prov, "x_rec": {"before": x_block},
               "snapshot": {"before": snap}, "main_tree": {"before": main_before},
               "open_findings": open_findings}
        (out / event).mkdir(parents=True, exist_ok=True)
        (out / event / f"{lens}.open.json").write_text(render(rec), encoding="utf-8")
    except BaseException:
        if wt.exists():
            remove_wt(wt, main)
        raise
    return rec


def close_wt(lens: str, main=ROOT, out=None) -> dict:
    main = check_main(main)
    out = out_dir(main, out)
    wt = wt_path(lens, main)
    op = open_record(lens, out)
    if op is None:
        halt(f"no open record for lens {lens!r} under {out} — nothing to close"
             + (f" (the worktree {wt} exists: remove it by hand)" if wt.exists() else ""))
    rec = json.loads(op.read_text(encoding="utf-8"))
    findings = list(rec["open_findings"])
    after = None
    try:
        after = state(wt)
        findings += state_findings(rec, after)
        findings += rehash_findings(wt, rec["staged_files"])
        findings += rehash(wt, rec["staged_estate"])
    except (GitError, OSError) as e:
        findings.append(f"WORKTREE UNREADABLE at close: {type(e).__name__}: {str(e).strip()[:200]}")
    findings += estate_findings(rec["staged_estate"], main, rec["estate_records"], " (at close)")
    x_before = rec["x_rec"]["before"]
    x_after, x_find = xrec_state(x_before["root"], x_before["certified_sha256"], " (at close)")
    snap_before = rec["snapshot"]["before"]
    snap_after = snapshot_listing(snap_before["root"]) if snap_before is not None else None
    findings += x_find + (snapshot_findings(snap_before, snap_after) if snap_before and snap_before["on_file"] else [])
    if wt.exists():
        try:
            remove_wt(wt, main)
        except GitError as e:
            findings.append(f"WORKTREE NOT REMOVED: {e}")
    main_before, main_after = rec["main_tree"]["before"], main_state(main, out)
    for st in (rec["before"], after or {}):
        st.pop("ignored", None)                 # the listing's sha and line count are the record
    rec["x_rec"]["after"], rec["snapshot"]["after"] = x_after, snap_after
    rec["main_tree"].update(after=main_after, moved=sorted(k for k in main_after if main_after[k] != main_before[k]))
    rec.update(after=after, findings=findings, verdict="GREEN" if not findings else "RED", fails_if=FAILS_IF)
    (out / rec["event"] / f"{lens}.json").write_text(render(rec), encoding="utf-8")
    op.unlink()
    return rec


def green_lenses(event: str, main=ROOT, out=None) -> list:
    """The lens names with a GREEN record of `event` — the set the judge record of the build review
    must name [L-0.12]."""
    d = out_dir(Path(main).resolve(), out) / event
    names = [p.stem for p in sorted(d.glob("*.json")) if not p.name.endswith(".open.json")]
    return [n for n in names if json.loads((d / f"{n}.json").read_text(encoding="utf-8")).get("verdict") == "GREEN"]


# ═══════════════════════════════════════════════════════════════ THE TC12-LEANS EVENT: HASH-BOUND
def bind_findings(jsonl, root=ROOT) -> list:
    """The hash-bound attestation of text [L-0.12, X's WORKTREE_ATTEST_REG.jsonl form]: the header's
    `frozen` and `review_json` and every `bind` record against the bytes on file under `root` — bytes
    and sha256, and, where bytes were appended after the last pass, the bound prefix and the tail."""
    root = Path(root)
    rows = [json.loads(x) for x in Path(jsonl).read_text(encoding="utf-8").splitlines() if x.strip()]
    heads = [r for r in rows if r.get("record") == "header"]
    binds = [r for r in rows if r.get("record") == "bind"]
    out = []
    if len(heads) != 1 or not binds:
        out.append(f"BIND HEADER: {len(heads)} header record(s) and {len(binds)} bind record(s) — one header "
                   f"and at least one bind are required")
    for h in heads:
        binds = [h[k] for k in ("frozen", "review_json") if isinstance(h.get(k), dict)] + binds
    for b in binds:
        rel = b.get("path", b.get("file"))
        p = root / str(rel)
        if rel is None or not p.is_file():
            out.append(f"BIND MISSING: {rel} — a bound file is not on file")
            continue
        raw = p.read_bytes()
        if b.get("bytes", len(raw)) != len(raw) or b.get("sha256") != sha_bytes(raw):
            out.append(f"BIND != FILE: {rel} is {len(raw)} bytes, sha {sha_bytes(raw)[:12]}…; its bind record "
                       f"says {b.get('bytes')} bytes, sha {str(b.get('sha256'))[:12]}…")
        if "bound_prefix_bytes" in b:
            n = b["bound_prefix_bytes"]
            if sha_bytes(raw[:n]) != b.get("bound_prefix_sha256"):
                out.append(f"BIND PREFIX != FILE: {rel} — its first {n} bytes are not the bytes the last pass bound")
            tail = b.get("appended_after_pass") or {}
            if tail and (tail.get("bytes") != len(raw) - n or tail.get("sha256") != sha_bytes(raw[n:])):
                out.append(f"BIND APPENDED != FILE: {rel} — the bytes after the bound prefix are not the "
                           f"recorded append")
    return out


# ═══════════════════════════════════════════════════════════════ THE COMMAND LINE
def _flag(argv: list, name: str):
    if name in argv:
        i = argv.index(name)
        if i + 1 >= len(argv):
            halt(f"{name} needs a value")
        return argv[i + 1]
    return None


def _opt(argv: list, prefix: str, default=None):
    return next((a.split("=", 1)[1] for a in argv if a.startswith(prefix)), default)


def main(argv: list) -> int:
    values = {argv[argv.index(n) + 1] for n in ("--commit", "--lens") if n in argv[:-1]}
    stray = [a for a in argv if a not in FLAGS and not a.startswith(VALUE_FLAGS) and a not in values]
    if stray:
        halt(f"unknown argument(s) {stray}; this tool takes {list(FLAGS)} and {[f + '…' for f in VALUE_FLAGS]}")
    root = Path(_opt(argv, "--root=", str(ROOT)))
    try:
        if "--bind" in argv:
            found = bind_findings(root / BIND_REL, root)
            for f in found:
                print(f)
            print(f"{BIND_REL}: {'BOUND' if not found else str(len(found)) + ' finding(s)'}")
            return 1 if found else 0
        lens = _flag(argv, "--lens")
        if lens is None:
            halt("--lens <name> is required")
        check_lens(lens)
        out = _opt(argv, "--out-dir=")
        if "--close" in argv:
            rec = close_wt(lens, root, out)
            print(json.dumps({k: rec[k] for k in ("lens", "event", "commit", "verdict", "findings")}, indent=2))
            return 0 if rec["verdict"] == "GREEN" else 1
        if "--open" not in argv:
            halt("give --open (with --commit) or --close")
        commit = _flag(argv, "--commit")
        if commit is None:
            halt("--open needs --commit <sha>")
        rec = open_wt(commit, lens, _opt(argv, "--event=", EVENTS[0]), root, out, _opt(argv, "--xrec-root="),
                      tuple(a.split("=", 1)[1] for a in argv if a.startswith("--estate-record=")))
    except GitError as e:
        halt(str(e))
    print(rec["worktree"])
    if rec["open_findings"]:
        print(f"OPEN FINDINGS ({len(rec['open_findings'])}; the --close verdict will be RED):", file=sys.stderr)
        for f in rec["open_findings"]:
            print(f"  {f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
