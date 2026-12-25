#!/usr/bin/env python
"""TIER-C12 · TC12-ENV — F-ATTEST, the fixture of scripts/tierc12_worktree_attest.py [LEANS L-0.12;
L-0.14; CANON-24: one block, `F-ATTEST`, in closure/FIXTURES_ATTEST.txt].

"worktree attestation" (contract :124).  The tool is proven on SCRATCH REPOSITORIES under $TMPDIR and
nowhere else: this suite creates a small repository that mirrors the estate the tool reads (a tracked
PROGRESS.json, Stage D manifest and x_rec manifest; git-ignored parquet, x_rec copies and a frozen-
estate record; a snapshot directory beside it), commits twice, and drives the tool on REAL worktrees of
THAT repository named `tc12-review-fixture-<tag>`.  No worktree of the repository of record is created
at this record (TC12-REVIEW will), and no git state of it moves.

  BREAK  the planted mutations, ONE AT A TIME, each on its own scratch repository: --open, the
         mutation, --close; the close record must carry the finding of the detector the plant names.
         L-0.12's own list first (a tracked file edited · an untracked file · a __pycache__/x.pyc · HEAD
         moved · a branch attached · a staged parquet flipped / deleted / a new one · a staged file that
         is not the record's at open · a staged estate record changed · a byte flipped in a scratch
         x_rec copy under --xrec-root · a file touched in a scratch snapshot · for the LEANS event a
         one-byte edit to a scratch LEANS.md), then one plant for each RED class of the reading that
         list leaves unplanted (a staged parquet the record lacks · a recorded parquet not staged · no
         record at the commit · the estate record's main-tree bytes moved · the x_rec manifest not the
         record's sha · the worktree unreadable · the worktree not removed · the CLI's exit code on a
         RED).
  REAL   an untouched --open / --close through the tool's own __main__ (a child process) is GREEN,
         exit 0, with no finding, and every recorded fact equals THIS suite's own read of the scratch
         estate; a second cycle on the other event under --out-dir, --xrec-root and --estate-record;
         the main tree's state attested and never a RED class; the HALTs; and the hash-bound
         attestation of the readings (the TC12-LEANS event) on a scratch tree and on the record on file.

WHAT THE TRANSCRIPT MAY PRINT.  A transcript of record is reproducible forever, so nothing here prints
the tool's wording, a sha, a commit, a temp path, a git listing's line count or a count read from a
file that grows: a caught plant prints the DETECTOR the tool named, in this suite's own words, and the
REAL leg prints this suite's typed counts.  What the suite stands on in the tool is its API (open_wt,
close_wt, green_lenses, bind_findings, the command line) and its detector names — never its wording.

SECOND OBJECTS.  The typed literals below are this suite's commission (L-0.14): the paths, the staged
class, the record's shape, the listing form and the counts are typed here and the tool is compared
against them.  The scratch repositories are made by this suite's own git calls (a fixture module may
use subprocess, L-0.22 iv), under an isolated git configuration so that no global ignore file, hook or
identity of the machine can move a leg.

Run:  export PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_attest_fixtures.py \\
          [--refile-transcript] [--root=DIR]
Exit 0 = GREEN · 1 = a RED or VOID leg, a transcript finding, or a HALT.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import tierc12_fx as FX                       # noqa: E402  (the harness)
import tierc12_pins as PINS                   # noqa: E402  (the contract's door: the seed)
import tierc12_progress as PG                 # noqa: E402  (read_certified: the header's pin)
import tierc12_worktree_attest as A           # noqa: E402  (production)

ROOT = Path(__file__).resolve().parents[1]
TOOL = Path(__file__).resolve().parent / "tierc12_worktree_attest.py"

# ═══════════════════════════════════════════════════════ THE TYPED COMMISSION (second objects)
T12_T = "research_outputs/tierc12"
CLOSURE_T = T12_T + "/closure"
TRANSCRIPT_T = "FIXTURES_ATTEST.txt"
PIN_T = T12_T + "/data/AS_OF_PIN.json"
MANIFEST_T = T12_T + "/data/STAGE_D_MANIFEST.json"
SNAPSHOT_KEYS_T = ("snapshot_root", "snapshot_name", "snapshot")
TOOL_T = "scripts/tierc12_worktree_attest.py"
WT_DIR_T = ".claude/worktrees"
WT_PREFIX_T = "tc12-review-"
LENS_T = "fixture-"                           # L-0.12: worktrees named tc12-review-fixture-<tag>
EVENTS_T = ("build", "fix-head")
ATTEST_DIR_T = T12_T + "/review/attest"
RECORD_KEYS_T = ("verdict", "findings", "fails_if")
PROGRESS_T = T12_T + "/PROGRESS.json"
XREC_T = T12_T + "/x_rec"
XMAN_T = XREC_T + "/X_REC_MANIFEST.json"
# the scratch estate
TRACKED_T = "scripts/tool.py"
PQ_A_T = T12_T + "/va/stamps/a.parquet"
PQ_B_T = T12_T + "/regbooks/P-FIXTURE/b.parquet"
PQ_C_T = T12_T + "/data/c.parquet"
STAGED_T = (PQ_C_T, PQ_B_T, PQ_A_T)
PQ_NEW_T = T12_T + "/regbooks/P-NEW/deep/new.parquet"     # three levels down, in directories new at close
NEVER_STAGED_T = (T12_T + "/_det_twin/d.parquet", XREC_T + "/scripts/e.parquet")
X_FILES_T = (XREC_T + "/tierc11x/notes.md", XREC_T + "/scripts/e.parquet")
ESTATE_T = "research_outputs/tierc10/data/STAGE_D_MANIFEST.json"
ESTATE_MODE_T = 0o444
ESTATE_MORE_T = "research_outputs/tierc10/registrations/EXTRA_RECORD.json"   # staged only when named
SNAP_NAME_T = "tc_fixture"
SNAP_FILES_T = ("funding/BTCUSDT.parquet", "klines/BTCUSDT_4h.parquet")
LISTING_ROW_T = "{path}\t{bytes}\t{mtime_ns}\n"       # the listing form of the frozen-estate census
ROOT_IGNORE_T = b"__pycache__/\n*.pyc\nresearch_outputs/tierc10/**\n.claude/worktrees/\n"
NESTED_IGNORE_T = b"**/*.parquet\n**/_det_*/\nx_rec/**\n!x_rec/\n!x_rec/X_REC_MANIFEST.json\n"
# the scratch record, in PLAN order (as the merger writes PROGRESS.json).  The walk order of the
# last-record law puts TC12-C BEFORE TC12-V.stamps.c, so the entry that governs PQ_A_T is the FIRST
# of the two in the file — a tool that took the file's last entry would read the earlier build.
STAGE_FIRST_T, STAGE_GOVERNS_T, STAGE_EARLIER_T = "TC12-D", "TC12-V.stamps.c", "TC12-C"
N_SUPERSEDED_T = 1
# the TC12-LEANS event
BIND_T = T12_T + "/review/WORKTREE_ATTEST_LEANS.jsonl"
LEANS_T = T12_T + "/LEANS.md"
DRAFT_T = T12_T + "/leans_draft/L-0_laws_process.md"
REVIEW_T = T12_T + "/review/LEANS_REVIEW.json"
N_BINDS_T = 8                                 # the bind records of the attestation on file (the eight section drafts)
NAMED_T = "the tool's own finding, by its detector name"
SAID_T = {"cli": "exit 0 at --open, then exit 1 with verdict RED at --close"}     # the plants judged on exit codes
GIT_ENV_T = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0",
             "GIT_AUTHOR_NAME": "fixture", "GIT_AUTHOR_EMAIL": "fixture@scratch.invalid",
             "GIT_COMMITTER_NAME": "fixture", "GIT_COMMITTER_EMAIL": "fixture@scratch.invalid",
             "GIT_AUTHOR_DATE": "2000-01-01T00:00:00+0000", "GIT_COMMITTER_DATE": "2000-01-01T00:00:00+0000"}
GIT_UNSET_T = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY")
# (name, the detector the tool must name, the mutation's key) — L-0.12's list, then the RED classes it
# leaves unplanted
PLANTS_T = (
    ("a tracked file edited in the worktree", "porcelain after not empty", "tracked"),
    ("an untracked file created in the worktree", "porcelain after not empty", "untracked"),
    ("a __pycache__/x.pyc created in the worktree", "IGNORED LISTING MOVED", "pycache"),
    ("HEAD moved to another commit", "HEAD after", "head"),
    ("a branch attached (checkout -b)", "NOT DETACHED after", "branch"),
    ("a staged parquet with one byte flipped", "STAGED CHANGED: " + PQ_A_T, "flip"),
    ("a staged parquet deleted", "STAGED VANISHED: " + PQ_A_T, "delete"),
    ("a new parquet of the staged class", "STAGED-CLASS APPEARED: " + PQ_NEW_T, "new"),
    ("a staged file whose sha is not the record's at open", "STAGED != RECORD: " + PQ_A_T, "record"),
    ("a staged estate record changed", "STAGED CHANGED: " + ESTATE_T, "estate"),
    ("one byte flipped in a scratch x_rec copy (--xrec-root)", "X-REC != MANIFEST: " + X_FILES_T[0], "xrec"),
    ("a file touched in a scratch snapshot copy", "SNAPSHOT LISTING MOVED", "snapshot"),
    ("LEANS event: a one-byte edit to a scratch LEANS.md after the last pass", "BIND != FILE: " + LEANS_T,
     "leans"),
    ("a staged parquet the reviewed commit's record lacks", "STAGED NOT IN RECORD: " + PQ_NEW_T, "unlisted"),
    ("a recorded parquet the main tree does not hold", "RECORDED NOT STAGED: " + PQ_B_T, "unstaged"),
    ("a reviewed commit that holds no PROGRESS.json", "NO RECORD", "norecord"),
    ("the estate record's main-tree bytes moved after open", "ESTATE RECORD != MAIN TREE: " + ESTATE_T,
     "estate-main"),
    ("an x_rec manifest that is not the sha the reviewed commit certifies", "X-REC MANIFEST != RECORD",
     "manifest"),
    ("the worktree deleted before --close", "WORKTREE UNREADABLE", "unreadable"),
    ("the worktree locked before --close", "WORKTREE NOT REMOVED", "locked"),
    ("a tracked edit closed through the tool's __main__", "EXIT 1", "cli"),
)
N_LISTED_T = 13                               # L-0.12's own planted mutations (twelve and the LEANS one)

CTX: dict = {}                                # the run: the scratch directory under $TMPDIR


def halt(msg: str):
    raise SystemExit(f"HALT: {msg}")


# ═══════════════════════════════════════════════════════ THIS SUITE'S OWN READS AND WRITES
def substrate_header() -> dict:
    """The header's pin and snapshot name, from Stage D's records at their certified shas."""
    pin = json.loads(PG.read_certified(PIN_T, ROOT))
    manifest = json.loads(PG.read_certified(MANIFEST_T, ROOT))
    name = next((manifest[k] for k in SNAPSHOT_KEYS_T if isinstance(manifest.get(k), str)), None)
    if name is None:
        halt(f"{MANIFEST_T} names no snapshot")
    return {"substrate": Path(name).name, "as_of_iso": pin["as_of_last_closed_4h"],
            "pin": pin["as_of_last_closed_4h_close_ms"]}


def sgit(cwd, *args) -> str:
    """This suite's own git — on a scratch repository under $TMPDIR, never on the tree of record."""
    if not Path(cwd).resolve().is_relative_to(CTX["tmp"]):
        halt(f"a fixture git call outside the scratch directory: {cwd}")
    return subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True).stdout


def cli(*args) -> tuple:
    """The tool's own __main__ in a child process: (exit code, stdout, stderr)."""
    r = subprocess.run([sys.executable, "-B", str(TOOL), *args], capture_output=True, text=True,
                       cwd=str(CTX["tmp"]), env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return r.returncode, r.stdout, r.stderr


def put(root: Path, rel: str, data: bytes) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)
    return p


def flip(p: Path) -> None:
    """One byte flipped, in place (a read-only copy is made writable first, as a lens could)."""
    raw = bytearray(p.read_bytes())
    raw[0] ^= 1
    p.chmod(0o644)
    p.write_bytes(bytes(raw))


def entry(data: bytes) -> dict:
    return {"bytes": len(data), "sha256": FX.sha_bytes(data)}


def dump(obj) -> bytes:
    return (json.dumps(obj, indent=2, sort_keys=True) + "\n").encode("utf-8")


def build(tag: str) -> dict:
    """One scratch estate: a repository `main` (two commits; the reviewed commit is HEAD) and a
    snapshot directory beside it."""
    base = Path(tempfile.mkdtemp(prefix=f"{tag}_", dir=CTX["tmp"])).resolve()
    main, snap = base / "main", base / "snapshots" / SNAP_NAME_T
    for rel in SNAP_FILES_T:
        put(snap, rel, f"a tape: {rel}\n".encode())
    put(main, ".gitignore", ROOT_IGNORE_T)
    put(main, T12_T + "/.gitignore", NESTED_IGNORE_T)
    put(main, TRACKED_T, b"VALUE = 'one'\n")
    pq = {rel: f"a table: {rel}\n".encode() for rel in STAGED_T}
    xf = {rel: f"an X copy: {rel}\n".encode() for rel in X_FILES_T}
    for rel, data in {**pq, **xf, NEVER_STAGED_T[0]: b"a determinism twin\n",
                      ESTATE_T: b'{"what": "the estate record the lineage reads at import"}\n',
                      ESTATE_MORE_T: b'{"what": "an estate record the orchestrator names"}\n'}.items():
        put(main, rel, data)
    xman = dump({"files": [{"copy": rel, **entry(xf[rel])} for rel in sorted(xf)], "n_files": len(xf)})
    stage_d = dump({"stage": STAGE_FIRST_T, "snapshot_root": str(snap)})
    put(main, XMAN_T, xman)
    put(main, MANIFEST_T, stage_d)
    put(main, PROGRESS_T, dump({"stages": [
        {"stage": STAGE_FIRST_T, "artifact_shas": {MANIFEST_T: entry(stage_d), XMAN_T: entry(xman),
                                                   PQ_C_T: entry(pq[PQ_C_T])}},
        {"stage": STAGE_GOVERNS_T, "artifact_shas": {PQ_A_T: entry(pq[PQ_A_T])}},
        {"stage": STAGE_EARLIER_T, "artifact_shas": {PQ_A_T: entry(b"an earlier build of the same table\n"),
                                                     PQ_B_T: entry(pq[PQ_B_T])}}]}))
    sgit(base, "init", "-q", "-b", "main", str(main))
    if not (main / ".git").is_dir():
        halt("the scratch repository was not created")
    sgit(main, "add", "-A")
    sgit(main, "commit", "-q", "-m", "one")
    put(main, TRACKED_T, b"VALUE = 'two'\n")
    sgit(main, "commit", "-q", "-a", "-m", "two")
    return {"base": base, "main": main, "snap": snap, "out": base / "attest", "xrec": None,
            "lens": LENS_T + tag, "commit": sgit(main, "rev-parse", "HEAD").strip(), "pq": pq}


def own_staged(main: Path) -> dict:
    """THIS suite's reading of the staged class: a .parquet under research_outputs/tierc12, under no
    `_det_*` directory and not under x_rec/ — by its own recursive walk."""
    out = {}
    for d, _, names in os.walk(main / T12_T):
        rel_d = Path(d).relative_to(main).as_posix()
        parts = rel_d.split("/")
        if rel_d == XREC_T or rel_d.startswith(XREC_T + "/") or any(p.startswith("_det_") for p in parts):
            continue
        out.update({f"{rel_d}/{x}": FX.sha_bytes((Path(d) / x).read_bytes()) for x in names
                    if x.endswith(".parquet")})
    return dict(sorted(out.items()))


def own_listing_sha(snap: Path) -> str:
    rows = []
    for d, _, names in os.walk(snap):
        for x in names:
            st = (Path(d) / x).stat()
            rows.append(LISTING_ROW_T.format(path=(Path(d) / x).relative_to(snap).as_posix(), bytes=st.st_size,
                                             mtime_ns=st.st_mtime_ns))
    return FX.sha_bytes("".join(sorted(rows)).encode("utf-8"))


def leans_scratch(tag: str) -> dict:
    """A scratch tree holding a hash-bound attestation of text in the filed form: a header binding the
    frozen LEANS.md and the review JSON, one bind record with a bound prefix and an append, one review
    record — written by THIS suite's own hashing."""
    root = Path(tempfile.mkdtemp(prefix=f"{tag}_", dir=CTX["tmp"])).resolve()
    leans, review = b"# scratch readings\n\nL-0.1 a reading\n", b'{"lenses": ["FIDELITY"]}\n'
    bound, tail = b"## a section, as the last pass read it\n", b"a block appended after that pass\n"
    put(root, LEANS_T, leans)
    put(root, REVIEW_T, review)
    put(root, DRAFT_T, bound + tail)
    rows = [{"record": "header", "stage": "TC12-LEANS", "frozen": {"path": LEANS_T, **entry(leans)},
             "review_json": {"path": REVIEW_T, "sha256": FX.sha_bytes(review)}},
            {"record": "bind", "path": DRAFT_T, **entry(bound + tail), "bound_prefix_bytes": len(bound),
             "bound_prefix_sha256": FX.sha_bytes(bound), "appended_after_pass": {**entry(tail), "what": "a block"}},
            {"record": "review", "lens": "FIDELITY", "cwd": "not recorded", "head": "not recorded",
             "detached": False}]
    jsonl = put(root, BIND_T, "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows).encode("utf-8"))
    return {"root": root, "jsonl": jsonl}


# ═══════════════════════════════════════════════════════ THE PLANTS
def xrec_copy(s: dict) -> Path:
    return Path(shutil.copytree(s["main"] / XREC_T, s["base"] / "x_rec_copy"))


def _xrec(s: dict) -> None:
    s["xrec"] = xrec_copy(s)
    flip(s["xrec"] / X_FILES_T[0][len(XREC_T) + 1:])


def _norecord(s: dict) -> None:
    sgit(s["main"], "rm", "-q", PROGRESS_T)
    sgit(s["main"], "commit", "-q", "-m", "three: the record removed")
    s["commit"] = sgit(s["main"], "rev-parse", "HEAD").strip()


def _touch(s: dict) -> None:
    p = s["snap"] / SNAP_FILES_T[0]
    st = p.stat()
    os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns + 10 ** 9))


def _manifest(s: dict) -> None:
    p = s["main"] / XMAN_T
    p.write_bytes(p.read_bytes() + b"\n")


def _edit(s: dict) -> None:
    p = s["wt"] / TRACKED_T
    p.write_bytes(p.read_bytes() + b"# a lens wrote here\n")


# key -> (before --open, between --open and --close); `s` is the scratch estate, s["wt"] the worktree
MUTATIONS = {
    "tracked": (None, _edit),
    "untracked": (None, lambda s: put(s["wt"], "notes_of_the_lens.txt", b"a note\n")),
    "pycache": (None, lambda s: put(s["wt"], "scripts/__pycache__/x.pyc", b"\x00")),
    "head": (None, lambda s: sgit(s["wt"], "checkout", "-q", "--detach", "HEAD~1")),
    "branch": (None, lambda s: sgit(s["wt"], "checkout", "-q", "-b", "fixture-branch")),
    "flip": (None, lambda s: flip(s["wt"] / PQ_A_T)),
    "delete": (None, lambda s: (s["wt"] / PQ_A_T).unlink()),
    "new": (None, lambda s: put(s["wt"], PQ_NEW_T, b"a table nobody staged\n")),
    "record": (lambda s: flip(s["main"] / PQ_A_T), None),
    "estate": (None, lambda s: flip(s["wt"] / ESTATE_T)),
    "xrec": (_xrec, None),
    "snapshot": (None, _touch),
    "unlisted": (lambda s: put(s["main"], PQ_NEW_T, b"a table no record names\n"), None),
    "unstaged": (lambda s: (s["main"] / PQ_B_T).unlink(), None),
    "norecord": (_norecord, None),
    "estate-main": (None, lambda s: flip(s["main"] / ESTATE_T)),
    "manifest": (_manifest, None),
    "unreadable": (None, lambda s: shutil.rmtree(s["wt"])),
    "locked": (None, lambda s: sgit(s["main"], "worktree", "lock", str(s["wt"]))),
}


def cycle(key: str) -> list:
    """One scratch estate, --open, the planted mutation, --close: the close record's findings."""
    s = build(key)
    before, between = MUTATIONS[key]
    if before is not None:
        before(s)
    rec = A.open_wt(s["commit"], s["lens"], main=s["main"], out=s["out"], xrec=s["xrec"])
    s["wt"] = Path(rec["worktree"])
    if s["wt"].name != WT_PREFIX_T + s["lens"]:
        raise RuntimeError(f"the worktree is named {s['wt'].name}")
    if between is not None:
        between(s)
    return A.close_wt(s["lens"], main=s["main"], out=s["out"])["findings"]


def cli_red(key: str) -> list:
    """A tracked edit, opened and closed through __main__: exit 0 at open, exit 1 and RED at close."""
    s = build(key)
    flags = (f"--root={s['main']}", f"--out-dir={s['out']}", "--lens", s["lens"])
    rc_open, path, _ = cli(*flags, "--commit", s["commit"], "--open")
    s["wt"] = Path(path.strip())
    _edit(s)
    rc_close, shown, _ = cli(*flags, "--close")
    said = json.loads(shown) if shown.strip().startswith("{") else {}
    ok = (rc_open, rc_close, said.get("verdict")) == (0, 1, "RED")
    return [f"EXIT 1 at --close with verdict RED ({len(said['findings'])} finding(s))"] if ok else []


def leans_bent(key: str) -> list:
    t = leans_scratch(key)
    flip(t["root"] / LEANS_T)
    return A.bind_findings(t["jsonl"], t["root"])


SPECIAL = {"cli": cli_red, "leans": leans_bent}


def judged(found: list, want: str, said: str = NAMED_T) -> list:
    """What `plants` is handed.  A finding that NAMES THE WANTED DETECTOR is shown in this suite's
    words (the tool's wording may be repaired at a later gate; a transcript of record may not move);
    anything else is handed over as it is, and reads VOID."""
    if any(str(f).startswith(want) for f in found):
        return [f"{want} — {said}"]
    return [str(f) for f in found]


def thunk(key: str, want: str):
    return lambda: judged(SPECIAL.get(key, cycle)(key), want, SAID_T.get(key, NAMED_T))


def attest_break():
    return FX.plants([(name, want, thunk(key, want)) for name, want, key in PLANTS_T])


# ═══════════════════════════════════════════════════════ THE REAL LEG
def halts(call) -> bool:
    try:
        call()
    except SystemExit as e:
        return str(e).startswith("HALT")
    return False


def worktrees(main: Path) -> list:
    d = main / WT_DIR_T
    return sorted(p.name for p in d.iterdir()) if d.is_dir() else []


def attest_real():
    bad = []

    def need(ok, what: str) -> None:
        if not ok:
            bad.append(what)

    # (1) the reviewer's path: __main__, the default record directory inside the (scratch) main tree
    s = build("real")
    main, lens = s["main"], s["lens"]
    own, own_estate = own_staged(main), {ESTATE_T: FX.sha_bytes((main / ESTATE_T).read_bytes())}
    own_xman = FX.sha_bytes((main / XMAN_T).read_bytes())
    wt = main / WT_DIR_T / (WT_PREFIX_T + lens)
    rdir = main / ATTEST_DIR_T / EVENTS_T[0]
    rc_open, printed, err_open = cli(f"--root={main}", "--commit", s["commit"], "--lens", lens, "--open")
    need(rc_open == 0 and printed.strip() == str(wt) and not err_open.strip(),
         "--open did not exit 0 printing the worktree path and no open finding")
    need(wt.is_dir() and (rdir / f"{lens}.open.json").is_file(), "no worktree or no open record after --open")
    need(sorted(own) == sorted(STAGED_T), "this suite's own scan of the scratch estate is not STAGED_T")
    need(all((wt / r).is_file() and (wt / r).read_bytes() == s["pq"][r] for r in STAGED_T),
         "a staged-class parquet is not in the worktree at the main tree's bytes")
    need(not any((wt / r).exists() for r in NEVER_STAGED_T), "a _det_ or x_rec parquet was staged")
    est = wt / ESTATE_T
    need(est.is_file() and (est.stat().st_mode & 0o777) == ESTATE_MODE_T
         and est.read_bytes() == (main / ESTATE_T).read_bytes(),
         "the estate record is not staged read-only at the main tree's bytes")
    rc_close, shown, _ = cli(f"--root={main}", "--lens", lens, "--close")
    rec = json.loads((rdir / f"{lens}.json").read_text(encoding="utf-8")) if (rdir / f"{lens}.json").is_file() else {}
    need(rc_close == 0 and json.loads(shown or "{}").get("verdict") == "GREEN", "--close did not exit 0 GREEN")
    need(rec.get("verdict") == "GREEN" and rec.get("findings") == [] and rec.get("open_findings") == []
         and all(k in rec for k in RECORD_KEYS_T) and bool(str(rec.get("fails_if", "")).strip()),
         "the record is not GREEN with no finding, or lacks verdict / findings / fails_if")
    if rec:
        b, a = rec["before"], rec["after"]
        need(rec["lens"] == lens and rec["event"] == EVENTS_T[0] and rec["commit"] == s["commit"]
             and b["head"] == a["head"] == s["commit"], "HEAD before / after is not the reviewed commit")
        need(b["detached"] is True and a["detached"] is True and b["symbolic"] == a["symbolic"] == "HEAD",
             "the worktree is not recorded detached before and after")
        need(b["porcelain"] == a["porcelain"] == "" and b["porcelain_lines"] == a["porcelain_lines"] == 0,
             "porcelain is not recorded empty before and after")
        need(b["ignored_sha256"] == a["ignored_sha256"] and b["ignored_lines"] == a["ignored_lines"] > 0
             and "ignored" not in b and "ignored" not in a,
             "the ignored listing is not recorded by sha and line count, equal before and after")
        need(rec["staged_files"] == own and rec["staged_artifacts"] == len(STAGED_T),
             "the per-file map is not this suite's own scan of the main tree's staged class")
        need(rec["staged_estate"] == own_estate and rec["estate_records"] == [ESTATE_T],
             "the estate map is not this suite's own hash of the main tree's record")
        pr = rec["progress_record"]
        need(pr.get("superseded_records") == N_SUPERSEDED_T and pr.get("recorded_staged_class") == len(STAGED_T),
             "the reviewed commit's record was not read by the last-record law in walk order")
        xb = rec["x_rec"]["before"]
        need(rec["x_rec"]["after"] == xb and xb["n_files"] == len(X_FILES_T)
             and xb["manifest_sha256"] == xb["certified_sha256"] == own_xman,
             "x_rec is not recorded verified against its manifest and the manifest against the record")
        sb = rec["snapshot"]["before"]
        need(rec["snapshot"]["after"] == sb and sb["on_file"] is True and sb["n_files"] == len(SNAP_FILES_T)
             and sb["listing_sha256"] == own_listing_sha(s["snap"]),
             "the snapshot listing is not this suite's own (path, bytes, mtime_ns) listing, unmoved")
        mt = rec["main_tree"]
        need(mt["before"] == mt["after"] and mt["moved"] == [] and mt["before"]["head"] == s["commit"]
             and mt["before"]["branch"] == "main",
             "the main tree's HEAD, branch and porcelain are not attested unmoved")
    need(not wt.exists() and not (rdir / f"{lens}.open.json").exists() and worktrees(main) == []
         and len(sgit(main, "worktree", "list").splitlines()) == 1,
         "the worktree or the open record is left behind")
    need(sgit(main, "rev-parse", "HEAD").strip() == s["commit"]
         and sgit(main, "rev-parse", "--abbrev-ref", "HEAD").strip() == "main", "the main tree's HEAD or branch moved")
    need(A.green_lenses(EVENTS_T[0], main) == [lens] and A.green_lenses(EVENTS_T[1], main) == [],
         "green_lenses does not name exactly the GREEN lens of the event")

    # (2) the other event, under --out-dir and --xrec-root (an unbent scratch copy)
    s2 = build("real2")
    copy = xrec_copy(s2)
    flags = (f"--root={s2['main']}", f"--out-dir={s2['out']}", "--lens", s2["lens"])
    rc2o, _, _ = cli(*flags, "--commit", s2["commit"], "--open", f"--event={EVENTS_T[1]}", f"--xrec-root={copy}",
                     f"--estate-record={ESTATE_MORE_T}")
    more = s2["main"] / WT_DIR_T / (WT_PREFIX_T + s2["lens"]) / ESTATE_MORE_T
    need(more.is_file() and (more.stat().st_mode & 0o777) == ESTATE_MODE_T,
         "the estate record --estate-record names is not staged read-only")
    rc2c, _, _ = cli(*flags, "--close")
    p2 = s2["out"] / EVENTS_T[1] / f"{s2['lens']}.json"
    rec2 = json.loads(p2.read_text(encoding="utf-8")) if p2.is_file() else {}
    need((rc2o, rc2c) == (0, 0) and rec2.get("verdict") == "GREEN" and rec2.get("event") == EVENTS_T[1]
         and rec2.get("x_rec", {}).get("before", {}).get("root") == str(copy)
         and not (s2["main"] / ATTEST_DIR_T).exists(),
         "the fix-head cycle under --out-dir / --xrec-root is not GREEN, or wrote into the main tree")
    need(rec2.get("estate_records") == [ESTATE_T, ESTATE_MORE_T] and rec2.get("staged_estate") == {
        r: FX.sha_bytes((s2["main"] / r).read_bytes()) for r in (ESTATE_T, ESTATE_MORE_T)},
         "the two estate records of the second cycle are not recorded at the main tree's bytes")

    # (3) the main tree's own state is ATTESTED, never a RED class
    s3 = build("real3")
    A.open_wt(s3["commit"], s3["lens"], main=s3["main"], out=s3["out"])
    put(s3["main"], "a_note_of_the_orchestrator.txt", b"written in the main tree during the review\n")
    rec3 = A.close_wt(s3["lens"], main=s3["main"], out=s3["out"])
    need(rec3["verdict"] == "GREEN" and rec3["main_tree"]["moved"] == ["porcelain_lines", "porcelain_sha256"],
         "a file written in the MAIN tree during the review is not recorded as moved, or turned the record RED")

    # (4) the HALTs: nothing is created
    s4 = build("real4")
    m4 = {"main": s4["main"], "out": s4["out"]}
    need(halts(lambda: A.open_wt(s4["commit"], "wf_fixture", **m4)), "a wf_* lens name did not HALT")
    need(halts(lambda: A.open_wt(s4["commit"], "fixture/slash", **m4)), "a lens name outside LENS_RX did not HALT")
    need(halts(lambda: A.open_wt(s4["commit"], s4["lens"], "review", **m4)), "an unknown event did not HALT")
    need(halts(lambda: A.open_wt(s4["commit"], s4["lens"], estate_records=(TRACKED_T,), **m4)),
         "an estate record outside the frozen estate did not HALT")
    need(halts(lambda: A.open_wt(s4["commit"], s4["lens"], main=s4["main"] / "scripts", out=s4["out"])),
         "a main tree that is not the top level of its repository did not HALT")
    need(halts(lambda: A.close_wt(s4["lens"], **m4)), "--close with nothing open did not HALT")
    need(worktrees(s4["main"]) == [] and not s4["out"].exists(), "a HALT left a worktree or a record behind")
    A.open_wt(s4["commit"], s4["lens"], **m4)
    need(halts(lambda: A.open_wt(s4["commit"], s4["lens"], **m4)), "a second --open of an open lens did not HALT")
    need(halts(lambda: A.open_wt(s4["commit"], s4["lens"], EVENTS_T[1], **m4)),
         "a second --open of an open lens under the other event did not HALT")
    need(A.close_wt(s4["lens"], **m4)["verdict"] == "GREEN" and worktrees(s4["main"]) == [],
         "the lens whose second --open HALTed did not close GREEN")

    # (5) the TC12-LEANS event: the hash-bound attestation of text
    t = leans_scratch("leans-control")
    rc_bind, _, _ = cli("--bind", f"--root={t['root']}")
    need(A.bind_findings(t["jsonl"], t["root"]) == [] and rc_bind == 0,
         "an unbent scratch attestation of text is not bound")
    filed = [json.loads(x) for x in (ROOT / BIND_T).read_text(encoding="utf-8").splitlines() if x.strip()]
    n_binds = sum(1 for r in filed if r.get("record") == "bind")
    need(n_binds == N_BINDS_T and A.bind_findings(ROOT / BIND_T, ROOT) == [],
         f"the attestation on file ({BIND_T}) does not bind its {N_BINDS_T} files, the frozen LEANS.md and the "
         f"review JSON at the bytes on file")

    return (not bad), (
        f"on scratch repositories under $TMPDIR only (no worktree of the repository of record): an untouched "
        f"--open / --close through the tool's own __main__ on the real worktree {WT_PREFIX_T}{LENS_T}real exits 0 "
        f"and 0, verdict GREEN, no finding; HEAD before == after == the reviewed commit, detached, porcelain "
        f"empty, the ignored listing equal by sha and line count; {len(STAGED_T)} parquet staged == this suite's "
        f"own scan (a `_det_` twin and an x_rec parquet not staged), held to the reviewed commit's record by the "
        f"last-record law in walk order ({N_SUPERSEDED_T} superseded entry: {STAGE_GOVERNS_T} governs over "
        f"{STAGE_EARLIER_T}, which the file lists after it); 1 estate record staged read-only (mode "
        f"{ESTATE_MODE_T:o}) at the main tree's bytes; x_rec ({len(X_FILES_T)} copies) verified against its "
        f"manifest and the manifest against the sha the reviewed commit certifies; the snapshot listing "
        f"({len(SNAP_FILES_T)} files) == this suite's own (path, bytes, mtime_ns) listing, unmoved; the worktree "
        f"and the open record gone, the record filed under {ATTEST_DIR_T}/{EVENTS_T[0]}/ of the main tree with "
        f"{list(RECORD_KEYS_T)}; the main tree's HEAD, branch and porcelain attested equal before and after; "
        f"green_lenses names that one lens. A second cycle on event {EVENTS_T[1]} under --out-dir, --xrec-root "
        f"and --estate-record (a second estate record staged read-only) is GREEN and writes nothing into the "
        f"main tree. A file written in the MAIN tree during a "
        f"review is recorded as moved and is not a RED class. HALT, creating nothing: a wf_* lens, a lens "
        f"outside LENS_RX, an unknown event, an estate record outside the frozen estate, a main tree that is "
        f"not its repository's top level, --close with nothing open, a second --open of an open lens (either "
        f"event). The TC12-LEANS event: an unbent scratch attestation of text is bound (function and --bind, "
        f"exit 0), and the attestation on file binds its {N_BINDS_T} files, the frozen LEANS.md and the review "
        f"JSON at the bytes on file"
        + (f" — {len(bad)} finding(s): " + " | ".join(bad) if bad else ""))


# ═══════════════════════════════════════════════════════ THE SUITE
BREAK_IF = ("a planted mutation — one at a time, each on its own scratch repository and its own real worktree "
            "tc12-review-fixture-<tag> — does not turn the close record RED by the detector it names: L-0.12's "
            "thirteen (a tracked file edited; an untracked file; a __pycache__/x.pyc, which the ignored-listing "
            "clause must catch; HEAD moved; a branch attached; a staged parquet flipped, deleted, or a new one; "
            "a staged file that is not the record's at open; a staged estate record changed; a byte flipped in "
            "a scratch x_rec copy under --xrec-root; a file touched in a scratch snapshot; a one-byte edit to a "
            "scratch LEANS.md), and one for each RED class that list leaves unplanted (a staged parquet the "
            "record lacks; a recorded parquet not staged; no record at the commit; the estate record's "
            "main-tree bytes moved; the x_rec manifest not the certified sha; the worktree unreadable; the "
            "worktree not removed; exit 1 from __main__ on a RED)")
REAL_IF = ("an untouched --open / --close through the tool's own __main__ on a scratch repository is not exit 0, "
           "GREEN and free of findings; a recorded fact (HEAD, detached, porcelain, the ignored listing, the "
           "per-file map, the estate map, the record's provenance, the x_rec and snapshot blocks, the main "
           "tree's state) is not this suite's own read of the scratch estate; a `_det_` or x_rec parquet is "
           "staged; the worktree or the open record is left behind; the record is not filed under "
           "review/attest/<event>/ with verdict, findings and fails_if; the fix-head cycle under --out-dir, "
           "--xrec-root and --estate-record is not GREEN; a main-tree write turns a record RED or goes "
           "unrecorded; a HALT class does not HALT or leaves something behind; or the hash-bound attestation of "
           "the readings, on a scratch tree or on file, is not bound")
FIXTURES = (
    ("F-ATTEST", "the worktree attestation: every RED class caught by its named detector, an untouched review "
                 "GREEN [L-0.12]", BREAK_IF, REAL_IF, attest_break, attest_real),
)


def typed_lines() -> list:
    return [
        f"the tool: {TOOL_T} · real worktrees <scratch main>/{WT_DIR_T}/{WT_PREFIX_T}{LENS_T}<tag> of SCRATCH "
        f"repositories under $TMPDIR, removed by the tool; no worktree of the repository of record at this record",
        f"the scratch estate: STAGED_T {list(STAGED_T)} · NEVER_STAGED_T {list(NEVER_STAGED_T)} · ESTATE_T "
        f"{ESTATE_T} mode {ESTATE_MODE_T:o} · ESTATE_MORE_T {ESTATE_MORE_T} · X_FILES_T {list(X_FILES_T)} · "
        f"SNAP_FILES_T {list(SNAP_FILES_T)}",
        f"the scratch record {PROGRESS_T}, in plan order: {STAGE_FIRST_T}, {STAGE_GOVERNS_T}, {STAGE_EARLIER_T} — "
        f"the last two both name {PQ_A_T}; the walk order makes {STAGE_GOVERNS_T} the last record naming it "
        f"(N_SUPERSEDED_T {N_SUPERSEDED_T})",
        f"EVENTS_T {list(EVENTS_T)} · records {ATTEST_DIR_T}/<event>/<lens>.json carrying {list(RECORD_KEYS_T)} · "
        f"the listing row form 'path TAB bytes TAB mtime_ns'",
        f"the TC12-LEANS event: {BIND_T} · N_BINDS_T {N_BINDS_T}",
        f"n = {len(PLANTS_T)} plants ({N_LISTED_T} of L-0.12's list, {len(PLANTS_T) - N_LISTED_T} for the RED "
        f"classes it leaves unplanted), each on its own scratch repository; nothing is drawn (no seeded leg)",
    ]


def main(argv) -> int:
    root = Path(FX.opt(argv, "--root=", str(ROOT / CLOSURE_T)))
    CTX.clear()
    CTX["tmp"] = Path(tempfile.mkdtemp(prefix="tc12_attest_fx_")).resolve()
    try:
        if CTX["tmp"].is_relative_to(ROOT):
            halt("the scratch directory lies inside the tree of record — set TMPDIR outside it")
        for k in GIT_UNSET_T:
            os.environ.pop(k, None)
        os.environ.update(GIT_ENV_T)
        return FX.run_suite(args=argv, root=root, transcript=TRANSCRIPT_T, seed=PINS.pin("seed"),
                            banner="TIER-C12 ATTEST FIXTURES at TC12-ENV — the worktree attestation tool, on "
                                   "scratch repositories only (L-0.12) — break leg first, RED or void",
                            fixtures=FIXTURES, typed=typed_lines(), **substrate_header())
    finally:
        shutil.rmtree(CTX["tmp"], ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
