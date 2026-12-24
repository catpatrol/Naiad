#!/usr/bin/env python
"""TIER-C11-X · X-D, THE CORRIDOR [LEANS_X LX-0.1 · LX-0.2 · LX-0.3 · LX-0.4].  No fetch anywhere.

Contract of record: exchange/queue/2026-09-25_TC11X_APOLLO.md (sha256 40e0c4b7…3c3d, STEP Q
6948316).  Executor HEPHAESTUS; seed 20260925.  Executor readings: research_outputs/tierc11x/
LEANS_X.md (sha 74a989ee…, frozen at c2da417); the stage is REGISTRATION_PLAN.md §3 row 1.
The readings this module builds:
  LX-0.1  the corridor: TC11's pin read from TC11's PROGRESS; X's WRITE-ONCE pin record
          (TC11's AS_OF_PIN keys verbatim + X's provenance keys), written as plain JSON;
  LX-0.2  the snapshot read set DECLARED here and every file of it verified against the
          STAGE_D_MANIFEST certified at X-D -> data/SUBSTRATE_VERIFY.json;
  LX-0.3  the sha-first read law: the TC11 text records certified AT X-D extracted into
          data/tc11_rec/ (their path under research_outputs/tierc11/ kept) in a plain process,
          each asserted equal to the sha TC11's PROGRESS certifies; every read filed in
          data/TC11_READS_X-D.json; `record_reads(stage, entries)`, the writer every later
          reading stage uses for its own data/TC11_READS_<stage>.json;
  LX-0.4  scripts/tc11x_env.py BUILT from the committed referee
          research_outputs/tierc11x/vendor/tierc11_env@086d66da.py by the declared hunks 1-9
          (ENV_HUNKS, below) and nothing else; F-VENDOR reverts them.

WHAT IT DOES, IN ORDER (LX-0.1's order; steps 1-4 run BEFORE tc11x_env is imported, so no audit
hook is armed, and this module never imports it at module level)
  1. ASSERTS the committed referee hashes to 086d66da… (no copy step, no fallback).
  2. READS TC11's PROGRESS (main tree, absolute path) and records its sha.
  3. EXTRACTS data/AS_OF_PIN.json, data/STAGE_D_MANIFEST.json, data/fee_schedule.json,
     data/CONTRACT_SPECS.json, LEANS.md and registrations/REGISTRATIONS.json into
     data/tc11_rec/<same relpath>, each byte-equal to the sha a COMPLETE(-VERIFIED) TC11 stage
     certifies in PROGRESS, and files every read in data/TC11_READS_X-D.json (never rewritten).
     The bytes come from the main tree's working copy ONLY [LX-0.3 as amended by AM-X1,
     research_outputs/tierc11x/LEANS_X_AMENDMENTS.md, the ruling on AP-1: option B].  A working
     copy that does not hash to the certified sha HALTs here and names the file; nothing falls
     back (the HEAD-blob route, `git show`, is out-of-process I/O that hook_escapes bans in every
     non-fixture tc11x_* source, F-CLOSURE-X (iv)).
  4. WRITES X's pin record research_outputs/tierc11x/data/AS_OF_PIN.json ONCE (plain JSON); if it
     exists it is rebuilt from the recorded inputs and must be byte-equal.  Its one clock-derived
     value (LX-0.1's latest_closed_4h_at_x_run, READING_CLOCK_KEYS) is taken from the filed record
     on a resume, so the record is anchored by sha, not by a rebuild: F-PIN-X holds it to the
     committed HEAD blob, else to the sha filed in progress/X-D.json [verifier XD-V2].
  5. BUILDS scripts/tc11x_env.py = the referee + ENV_HUNKS (written once; byte-verified after),
     and IMPORTS it: the post-shim runs and the hook arms.
  6. VERIFIES the sha and size of every file of the declared read set (the kline and funding
     files of CLASSIC5 at 5m, 1h, 4h and 12h, the derived 1d klines, the PANEL17 4h files)
     against the certified manifest's own entry -> data/SUBSTRATE_VERIFY.json.  Any mismatch
     HALTs.
  7. PRINTS the lean block: this module's readings, then the vendored shim's (with TC11_ALLOW in
     its three classes, hunk 5).
  A resumed run (data/TC11_READS_X-D.json already filed) never re-reads PROGRESS for the records:
  the certified sha AT X-D is of record [LX-0.3], and every file is verified against the record.

WHAT WOULD MAKE THIS WRONG: importing tc11x_env before the extraction (its post-shim needs X's pin
record and the extracted Stage D records, and once armed the hook refuses every write under
data/tc11_rec/); reading a TC11 record by path alone (a working copy can drift from the certified
bytes — it did before TC11's ba66d95); typing a certified TC11 sha (the certified sha is read from
PROGRESS at the reading stage); rewriting a filed TC11_READS entry or the pin record; a hunk not
in ENV_HUNKS (F-VENDOR); a clock field in an artifact (F-DET).

Run:   export NAIAD_CACHE_DIR=$HOME/.cache/naiad/snapshots/tc11_20260925 PYTHONDONTWRITEBYTECODE=1
       cd /Users/luis/Naiad/.claude/worktrees/tierc11x
       ~/venvs/naiad/bin/python -B scripts/tc11x_data.py              # the X-D build (idempotent)
       ~/venvs/naiad/bin/python -B scripts/tc11x_data.py --out-dir=research_outputs/tierc11x/data/_det_xd/seed_1
                                                                      # F-DET's rebuild twin
HALTS IF any clause above fails.
"""
from __future__ import annotations

import ast
import difflib
import fcntl
import hashlib
import io
import json
import os
import re
import sys
import time
import tokenize
from pathlib import Path

# ══════════════════════════════════════════════════════ 0 · CONSTANTS OF RECORD
ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "records" / "tierc11x"
DATA = OUT / "data"
TC11_REC = DATA / "tc11_rec"
X_PREFIX = "research_outputs/tierc11x/"
T11 = "research_outputs/tierc11/"
TIER = "TIER-C11-X"
STAGE = "X-D"
LEAN_TAG = "[LEAN-HEPHAESTUS]"
SEED = 20260925
MS_4H = 14_400_000

CONTRACT = ROOT / "exchange" / "queue" / "2026-09-25_TC11X_APOLLO.md"
CONTRACT_SHA = "40e0c4b716b978ab913e3900db01502b0113b93ece16afa60a8079d7d0203c3d"     # STEP Q 6948316
LEANS_X = OUT / "LEANS_X.md"
LEANS_X_SHA = "74a989ee6357e2169f2ad88722b67f1174cf0d080783dc8c77f5f064e3468623"      # frozen, c2da417
REFEREE = OUT / "vendor" / "tierc11_env@086d66da.py"
REFEREE_SHA = "086d66da0609043834df59336e107acd8b202a39a697a8f012d6a1845f52d82c"      # LX-0.4, ab303d7
ENV_OUT = ROOT / "scripts" / "tc11x_env.py"
PIN_OUT = DATA / "AS_OF_PIN.json"
SUBSTRATE_OUT = DATA / "SUBSTRATE_VERIFY.json"
DET_ROOT = DATA / "_det_xd"

PIN_KEY = "as_of_last_closed_4h_close_ms"
# LX-0.3: the TC11 TEXT records certified AT X-D and extracted by X-D (the reading's list)
EXTRACT_AT_XD = ("data/AS_OF_PIN.json", "data/STAGE_D_MANIFEST.json", "data/fee_schedule.json",
                 "data/CONTRACT_SPECS.json", "LEANS.md", "registrations/REGISTRATIONS.json")
# LX-0.1: the provenance keys X adds to TC11's AS_OF_PIN keys (tier and pin_source are TC11 keys
# too: the reading assigns them X's values; TC11's are kept, by sha, in data/tc11_rec/).  The
# reading names five: tier, the X contract sha, pin_source, the TC11 AS_OF_PIN sha and
# latest_closed_4h_at_x_run.
PIN_X_KEYS_LX01 = ("tier", "pin_source", "x_contract_sha256", "tc11_as_of_pin_sha256",
                   "latest_closed_4h_at_x_run")
# ...and ONE REPRESENTATION of the fifth, declared (not a sixth fact): the same instant in ms,
# the pair form TC11's own record uses for its pin (as_of_last_closed_4h /
# as_of_last_closed_4h_close_ms); pin_findings holds iso(ms) == the LX-0.1 key, so the two can
# never disagree.  Whether it stays is the orchestrator's (AP-2).
PIN_X_REPR = {"latest_closed_4h_at_x_run_close_ms":
              "latest_closed_4h_at_x_run in ms (TC11's pin-pair form; iso(ms) == the LX-0.1 key)"}
PIN_X_KEYS = PIN_X_KEYS_LX01 + tuple(PIN_X_REPR)
# LX-0.1 MANDATES one wall-clock-derived key in X's pin record (the latest 4h bar closed at X's
# first run, printed beside the pin), while LX-F.2 F-DET fails on "a clock field".  The scan
# (CLOCK_FIELD, below) DOES match these keys; they are exempted BY NAME, and only these: each is
# written once, never re-derived from a clock again, and anchored by sha (F-PIN-X: the committed
# HEAD blob, else the sha filed in progress/X-D.json).  The tension is filed as AP-2.
READING_CLOCK_KEYS = ("latest_closed_4h_at_x_run", "latest_closed_4h_at_x_run_close_ms")
READING_CLOCK_WHY = ("LX-0.1 mandates latest_closed_4h_at_x_run (and PIN_X_REPR is its ms form): "
                     "written once at X-D's first run, anchored by sha in F-PIN-X, never re-read "
                     "from a clock (AP-2)")
# LX-0.2: the declared read set, in the reading's words; panels and paths are read BY OBJECT
# (E.CLASSIC5 / E.PANEL17 re-resolved from the certified manifest; E.D.kline_path / funding_path)
READ_SET = (
    ("klines", "CLASSIC5", ("5m",), "X2's 5m children (the fill-conditioned maker row, LX-1.1 (ii); "
     "the REPR law) and the 5m kin lens (LX-1.3)"),
    ("klines", "CLASSIC5", ("1h",), "X2's 1h book and R2 mirror; X3's 1h VA and pivot side"),
    ("klines", "CLASSIC5", ("4h",), "the v6 and 9/12 books (X-FOUND), X1, X2's 4h cell, X3 4h, X4, "
     "the 4h kin lens"),
    ("klines", "CLASSIC5", ("12h",), "X2's R2 mirror at 12h; X3's 12h VA and pivot side"),
    ("funding", "CLASSIC5", None, "every book's funding (account_l's interval sum); X4's funding "
     "percentile (LX-X4.4)"),
    ("klines-derived", "CLASSIC5", ("1d",), "Stage D's derived 1d: X3's 1d volume (LX-X3.2), the range "
     "door's 1d lens, the 1d kin lens"),
    ("klines", "PANEL17", ("4h",), "X4's breadth over the seventeen (LX-X4.6)"),
)
READ_SET_LAW = ("LX-0.2: every snapshot file any X stage reads — the kline and funding files of "
                "CLASSIC5 at 5m, 1h, 4h and 12h, the derived 1d klines, and the PANEL17 4h files of "
                "X4's breadth; files X does not read are left alone (the as-of warranty covers "
                "exactly what is consumed); any mismatch HALTs; each later stage's hook log must "
                "open only files in this verified set (F-SNAP-X (b))")
READS_LAW = ("LX-0.3 THE SHA-FIRST READ LAW: a TC11 record is read only as bytes whose sha equals "
             "the sha TC11's PROGRESS certifies at the reading X stage (or, for PROGRESS itself "
             "and the amendments file, the sha recorded at the read); certified TEXT records are "
             "extracted into research_outputs/tierc11x/data/tc11_rec/ as the stage's first act, "
             "before the hook is armed; one file per reading stage, entries keyed and never "
             "rewritten")
# a clock-like KEY (a quoted string followed by a colon).  `_at_(x_)?run` catches both
# `…_at_run` and X's own `…_at_x_run` [verifier XD-V3]; the reading-mandated ones are exempted
# by name (READING_CLOCK_KEYS), never by a pattern that misses them.
CLOCK_FIELD = re.compile(r'"[^"]*(elapsed|wall_clock|perf_counter|_at_(?:x_)?run|run_started|'
                         r'load_avg|loadavg|n_workers|worker_count)[^"]*"\s*:')

# plan §3: the stages whose artifacts name data/TC11_READS_<stage>.json; X2's is filed "only if
# X2 reads TC11 (it should not)", so X2 is held to its ledger entry, not to the list [LX-0.3]
READING_STAGES = ("X-D", "X-FOUND", "X4", "X6", "X-SCORE", "X-CLOSE")
READING_STAGES_IF = ("X2",)
X_PROGRESS = OUT / "PROGRESS.json"          # X's ledger: READ here, written only by the orchestrator
X_PROGRESS_DIR = OUT / "progress"           # the per-stage records the orchestrator merges
READS_REL_RX = re.compile(r"^research_outputs/tierc11x/data/TC11_READS_(.+)\.json$")


def _main_tree(root: Path) -> Path:
    """The main working tree (tierc11_env's own rule, repeated here because this module must
    not import the shim before step 5)."""
    g = root / ".git"
    if g.is_file():
        txt = g.read_text(encoding="utf-8").strip()
        if txt.startswith("gitdir:"):
            gd = Path(txt.split(":", 1)[1].strip())
            gd = gd if gd.is_absolute() else (root / gd).resolve()
            if gd.parent.name == "worktrees" and gd.parent.parent.name == ".git":
                return gd.parent.parent.parent
    return root


MAIN_TREE = _main_tree(ROOT)
TC11_LIVE = MAIN_TREE / "research_outputs" / "tierc11"
TC11_PROGRESS_REL = T11 + "PROGRESS.json"


def halt(msg: str) -> None:
    raise SystemExit(f"HALT: {msg}")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def file_sha256(p) -> tuple[str, int]:
    """(sha256, bytes) of a file, streamed."""
    h, n = hashlib.sha256(), 0
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def render(doc) -> bytes:
    """The one JSON rendering of every X-D artifact: sorted keys, 2-space indent, UTF-8."""
    return (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def iso(ms: int) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(ms) // 1000))


def rel(p) -> str:
    """Repo-relative rendering (this tree, else the main tree), else ~-relative."""
    s = os.path.realpath(os.path.abspath(str(p)))
    for t in (os.path.realpath(ROOT), os.path.realpath(MAIN_TREE)):
        if s == t or s.startswith(t + os.sep):
            return os.path.relpath(s, t)
    h = os.path.realpath(Path.home())
    return "~/" + os.path.relpath(s, h) if s.startswith(h + os.sep) else s


def write_once(p: Path, body: bytes) -> str:
    """WRITE-ONCE: write when absent ('WRITTEN'); when present the bytes must be equal
    ('VERIFIED'), else HALT — a filed record is never rewritten [LX-0.1, LX-0.3]."""
    if p.exists():
        got = p.read_bytes()
        if got != body:
            halt(f"WRITE-ONCE: {rel(p)} exists with different bytes ({sha256_bytes(got)[:12]}… vs "
                 f"{sha256_bytes(body)[:12]}… rebuilt) — a filed record is never rewritten")
        return "VERIFIED"
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(f".{p.name}.{os.getpid()}.tmp")
    tmp.write_bytes(body)
    os.replace(tmp, p)
    return "WRITTEN"


# ══════════════════════════════════════ 1 · record_reads — THE TC11_READS WRITER
READS_STAGE_RX = re.compile(r"^X-[A-Z0-9]+(?:-[A-Z0-9]+)*$|^X[1-6]$")


def reads_path(stage: str, out: Path | None = None) -> Path:
    if not READS_STAGE_RX.match(stage):
        halt(f"record_reads: {stage!r} is not an X stage name (X-D, X-FOUND, X1..X6, X-SCORE, …)")
    return Path(out if out is not None else OUT) / "data" / f"TC11_READS_{stage}.json"


def _canon_entry(v) -> str:
    return json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def record_reads(stage: str, entries: dict, out: Path | None = None) -> dict:
    """Merge keyed `entries` into data/TC11_READS_<stage>.json and return the merged record.

    A key names ONE read (e.g. '<relpath>' or '<relpath> · <reader>'); its value is a JSON
    object.  The merge runs under an exclusive fcntl lock on the record itself, re-checked
    against the path's current inode after the lock is won (the file is replaced atomically, so
    a writer that waited on the old inode starts again), so two builders of one stage may call
    it concurrently and neither loses the other's entries.  Output is deterministic: sorted
    keys, one rendering.  HALTS IF the stage name is not an X stage; an entry is not a JSON
    object; a key already filed holds DIFFERENT content (a read is never rewritten); or the
    file's tier / stage / law is not this one's [LX-0.3]."""
    p = reads_path(stage, out)
    for k, v in entries.items():
        if not isinstance(k, str) or not k or not isinstance(v, dict):
            halt(f"record_reads({stage}): entry {k!r} must be a non-empty str key -> JSON object")
        json.dumps(v, sort_keys=True)                      # raises if not serialisable
    p.parent.mkdir(parents=True, exist_ok=True)
    while True:
        fd = os.open(p, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            try:
                st_p = os.stat(p)
            except FileNotFoundError:
                continue
            st_fd = os.fstat(fd)
            if (st_fd.st_dev, st_fd.st_ino) != (st_p.st_dev, st_p.st_ino):
                continue                                   # replaced while we waited: again
            chunks = []
            while True:
                b = os.read(fd, 1 << 20)
                if not b:
                    break
                chunks.append(b)
            raw = b"".join(chunks)
            doc = (json.loads(raw.decode("utf-8")) if raw.strip() else
                   {"tier": TIER, "stage": stage, "law": READS_LAW, "entries": {}})
            if (doc.get("tier"), doc.get("stage"), doc.get("law")) != (TIER, stage, READS_LAW):
                halt(f"{rel(p)}: tier/stage/law {doc.get('tier')!r}/{doc.get('stage')!r} are not "
                     f"{TIER}/{stage} with this law")
            have = doc.setdefault("entries", {})
            for k in sorted(entries):
                if k in have and _canon_entry(have[k]) != _canon_entry(entries[k]):
                    halt(f"{rel(p)}: entry {k!r} is already filed with different content — a "
                         f"TC11 read is never rewritten [LX-0.3]")
                have[k] = json.loads(_canon_entry(entries[k]))
            body = render(doc)
            if body != raw:
                tmp = p.with_name(f".{p.name}.{os.getpid()}.tmp")
                tmp.write_bytes(body)
                os.replace(tmp, p)
            return doc
        finally:
            os.close(fd)                                   # releases the lock


def x_ledger(out: Path | None = None) -> dict[str, list[dict]]:
    """stage -> its entries in X's ledger: research_outputs/tierc11x/PROGRESS.json's stages (the
    orchestrator's merge; read only, never written by a builder) and progress/<stage>.json.
    Each entry is {source, status, artifact_shas {relpath: sha256}}.  Unreadable files HALT."""
    root = Path(out) if out is not None else OUT
    got: dict[str, list[dict]] = {}

    def add(src: str, s: dict) -> None:
        if not isinstance(s, dict) or not s.get("stage"):
            return
        shas = {}
        for k, v in (s.get("artifact_shas") or {}).items():
            shas[k] = v.get("sha256") if isinstance(v, dict) else v
        got.setdefault(str(s["stage"]), []).append(
            {"source": src, "status": str(s.get("status", "")), "artifact_shas": shas})

    lp = root / "PROGRESS.json"
    if lp.is_file():
        try:
            doc = json.loads(lp.read_text(encoding="utf-8"))
        except ValueError as e:
            halt(f"{rel(lp)} is not JSON ({e})")
        st = doc.get("stages") if isinstance(doc, dict) else None
        if isinstance(st, dict):
            st = [dict(v, stage=v.get("stage", k)) for k, v in st.items() if isinstance(v, dict)]
        for s in st or []:
            add("PROGRESS.json", s)
    pd_ = root / "progress"
    if pd_.is_dir():
        for p in sorted(pd_.glob("*.json")):
            try:
                add(f"progress/{p.name}", json.loads(p.read_text(encoding="utf-8")))
            except ValueError as e:
                halt(f"{rel(p)} is not JSON ({e})")
    return got


def reads_record_findings(stage: str, out: Path | None = None) -> list[str]:
    """F-TC11-READ's record law [LX-0.3; LX-F.2 "every reading stage has its
    data/TC11_READS_<stage>.json"], as a LAW over X's ledger, never a snapshot of data/:
    [] iff
      (a) the stage under test, `stage`, has its record;
      (b) every stage of READING_STAGES that X's ledger records as COMPLETE* has its record;
      (c) every ledger entry whose artifact_shas names a data/TC11_READS_<s>.json finds that
          file at that sha (a filed record never moves; X2's conditional record is held here);
      (d) every data/TC11_READS_*.json on disk is named for an X stage and carries this tier,
          its own stage and the read law.
    The findings name only what is wrong, so a caller that prints `stage`'s own record prints
    nothing that moves when a later stage files its record [verifier XD-V1]."""
    root = Path(out) if out is not None else OUT
    data = root / "data"
    bad: list[str] = []
    if not (data / f"TC11_READS_{stage}.json").is_file():
        bad.append(f"the stage under test {stage} lacks its record data/TC11_READS_{stage}.json")
    led = x_ledger(root)
    for s in sorted(led):
        for e in led[s]:
            if s in READING_STAGES and e["status"].startswith("COMPLETE") \
                    and not (data / f"TC11_READS_{s}.json").is_file():
                bad.append(f"{e['source']}: reading stage {s} is {e['status']} but lacks its "
                           f"record data/TC11_READS_{s}.json")
            for k in sorted(e["artifact_shas"]):
                m = READS_REL_RX.match(k)
                if not m:
                    continue
                p = root / k[len(X_PREFIX):]
                got = file_sha256(p)[0] if p.is_file() else "(missing)"
                if got != e["artifact_shas"][k]:
                    bad.append(f"{e['source']}: {k} re-hashes to {got[:12]}…, the ledger filed "
                               f"{str(e['artifact_shas'][k])[:12]}… (a filed record moved)")
    for p in sorted(data.glob("TC11_READS_*.json")):
        s = p.name[len("TC11_READS_"):-len(".json")]
        if not READS_STAGE_RX.match(s):
            bad.append(f"{p.name}: {s!r} is not an X stage name")
            continue
        try:
            doc = json.loads(p.read_text(encoding="utf-8"))
        except ValueError as e:
            bad.append(f"{p.name}: unreadable ({e})")
            continue
        if (doc.get("tier"), doc.get("stage"), doc.get("law")) != (TIER, s, READS_LAW):
            bad.append(f"{p.name}: tier/stage/law {doc.get('tier')!r}/{doc.get('stage')!r} are not "
                       f"{TIER}/{s} with the read law")
    return sorted(bad)


def tc11_file_read_findings(log: list[dict], reads_doc: dict, got: dict) -> list[str]:
    """F-TC11-READ's FILE clause [LX-0.3; LX-F.2 "sha == the sha certified at the reading stage,
    or == recorded for PROGRESS"]: [] iff every ALLOW-TC11:file row of a stage's hook log
    (`log`, E.tc11_read_log()) names a path filed in that stage's TC11_READS record
    (`reads_doc`), and the sha of the bytes the reader used (`got`: path -> sha256, hashed by
    the reader from those bytes at the read — the hook log carries paths only) equals every sha
    the entry files: `certified_sha256` for a certified row, `sha256` for a row whose sha is
    recorded at the read (PROGRESS, the amendments file) [verifier XD-V4]."""
    st = (reads_doc or {}).get("stage", "?")
    by_path: dict[str, list] = {}
    for k, e in sorted(((reads_doc or {}).get("entries") or {}).items()):
        if isinstance(e, dict) and e.get("path"):
            by_path.setdefault(e["path"], []).append((k, e))
    bad = []
    for path in sorted({r.get("path") for r in log if r.get("class") == "ALLOW-TC11:file"}):
        if path not in by_path:
            bad.append(f"{path}: a FILE read in the hook log, filed in no entry of "
                       f"TC11_READS_{st}.json")
            continue
        if not got.get(path):
            bad.append(f"{path}: the reader recorded no sha of the bytes it read")
            continue
        for k, e in by_path[path]:
            want = {f: e[f] for f in ("certified_sha256", "sha256") if e.get(f)}
            if not want:
                bad.append(f"{path}: entry {k!r} files no sha")
            for f, w in sorted(want.items()):
                if w != got[path]:
                    bad.append(f"{path}: sha mismatch — the bytes read hash to {got[path][:12]}…, "
                               f"entry {k!r} of TC11_READS_{st}.json files {f} {str(w)[:12]}…")
    return sorted(bad)


# ══════════════════════════════════════ 2 · STEPS 1-4 — PLAIN PYTHON, NO HOOK
def assert_referee() -> str:
    """Step 1: the committed referee's sha (no copy step)."""
    if not REFEREE.is_file():
        halt(f"the committed referee {rel(REFEREE)} is absent (X-VENDOR ab303d7)")
    got, _ = file_sha256(REFEREE)
    if got != REFEREE_SHA:
        halt(f"the referee {rel(REFEREE)} hashes to {got}, not {REFEREE_SHA} [LX-0.4]")
    return got


def assert_frozen_texts() -> dict:
    out = {}
    for p, want, what in ((CONTRACT, CONTRACT_SHA, "the X contract (STEP Q 6948316)"),
                          (LEANS_X, LEANS_X_SHA, "LEANS_X (frozen at c2da417)")):
        got, n = file_sha256(p)
        if got != want:
            halt(f"{what} {rel(p)} hashes to {got}, not {want}")
        out[rel(p)] = {"sha256": got, "bytes": n}
    return out


def certified(progress: dict, relpath: str) -> tuple[str, str, int]:
    """(stage, sha256, bytes) of the COMPLETE(-VERIFIED) TC11 stage whose artifact_shas names
    `relpath`.  HALTS IF none does, or two stages certify different bytes."""
    hits = []
    for s in progress.get("stages") or []:
        if not str(s.get("status", "")).startswith("COMPLETE"):
            continue
        a = (s.get("artifact_shas") or {}).get(relpath)
        if isinstance(a, dict) and a.get("sha256"):
            hits.append((s["stage"], a["sha256"], int(a.get("bytes", -1))))
    shas = {h[1] for h in hits}
    if not hits:
        halt(f"no COMPLETE(-VERIFIED) TC11 stage certifies {relpath} in PROGRESS — it cannot be "
             f"read under the sha-first law [LX-0.3]")
    if len(shas) > 1:
        halt(f"TC11 PROGRESS certifies {relpath} at {len(shas)} different shas ({hits}) [LX-0.3]")
    return hits[0]


def read_progress() -> tuple[dict, bytes, str]:
    """Step 2: TC11's PROGRESS, main tree, absolute path (a TC11-FILE read, before arming)."""
    p = MAIN_TREE / TC11_PROGRESS_REL
    if not p.is_file():
        halt(f"TC11's PROGRESS {p} is absent")
    raw = p.read_bytes()
    return json.loads(raw.decode("utf-8")), raw, sha256_bytes(raw)


def extract(progress: dict, progress_sha: str, progress_bytes: int) -> dict:
    """Step 3: the six certified text records -> data/tc11_rec/<same relpath>; returns the
    TC11_READS_X-D entries.  Write-once: an existing extraction must be byte-equal."""
    entries = {TC11_PROGRESS_REL: {
        "class": "TC11-FILE", "path": TC11_PROGRESS_REL, "tree": "main (absolute, read-only)",
        "sha256": progress_sha, "bytes": progress_bytes, "sha_law": "recorded at the read",
        "reader": "scripts/tc11x_data.py step 2 (plain process, before arming)",
        "pin_key": PIN_KEY, "pin_value": progress.get(PIN_KEY)}}
    for sub in EXTRACT_AT_XD:
        full = T11 + sub
        stage, sha, nbytes = certified(progress, full)
        src = MAIN_TREE / full
        b = src.read_bytes() if src.is_file() else b""
        got = sha256_bytes(b)
        if got != sha or len(b) != nbytes:
            halt(f"{full}: the main working copy hashes to {got[:12]}… ({len(b)} B), not the "
                 f"{stage}-certified {sha[:12]}… ({nbytes} B).  The working copy is the only byte "
                 f"source [LX-0.3 as amended by AM-X1]: HALT; the orchestrator amends the law on "
                 f"this evidence")
        dst = TC11_REC / sub
        how = write_once(dst, b)
        entries[full] = {
            "class": "TC11-FILE", "path": full, "tree": "main (absolute, read-only)",
            "certifying_stage": stage, "certified_sha256": sha, "certified_bytes": nbytes,
            "progress_sha256": progress_sha, "byte_source": "main working copy",
            "extracted_to": X_PREFIX + "data/tc11_rec/" + sub,
            "extracted_sha256": sha256_bytes(dst.read_bytes()), "extraction": "write-once",
            "reader": "scripts/tc11x_data.py step 3 (plain process, before arming)"}
        entries[full]["_how"] = how
    return entries


def resume_reads() -> dict | None:
    """The filed X-D record, or None before the first run.  A resumed run never re-reads
    PROGRESS for the records: the certified sha AT X-D is of record [LX-0.3]."""
    p = reads_path(STAGE)
    if not p.is_file():
        return None
    doc = json.loads(p.read_text(encoding="utf-8"))
    ents = doc.get("entries") or {}
    need = [TC11_PROGRESS_REL] + [T11 + s for s in EXTRACT_AT_XD]
    miss = [k for k in need if k not in ents]
    if miss:
        halt(f"{rel(p)} lacks {miss} — a partial X-D record; not rewritten")
    for k in need[1:]:
        e = ents[k]
        dst = OUT / e["extracted_to"][len(X_PREFIX):]
        got, _ = file_sha256(dst) if dst.is_file() else ("(missing)", 0)
        if got != e["extracted_sha256"] or e["extracted_sha256"] != e["certified_sha256"]:
            halt(f"{e['extracted_to']}: re-hashes to {got[:12]}…, the record says extracted "
                 f"{e['extracted_sha256'][:12]}… / certified {e['certified_sha256'][:12]}… (DRIFT)")
    return doc


def latest_closed_4h(now_ms: int) -> int:
    """The close of the latest 4h bar closed at `now_ms` (the local wall clock; no fetch)."""
    return (int(now_ms) // MS_4H) * MS_4H


def build_pin_record(tc11_pin_bytes: bytes, progress_entry: dict, latest_close_ms: int) -> bytes:
    """LX-0.1: TC11's AS_OF_PIN keys verbatim, plus X's provenance keys (PIN_X_KEYS).  HALTS IF
    TC11's pin, PROGRESS's key and each other disagree, the pin is not a 4h close, or the latest
    closed bar precedes it."""
    tc11 = json.loads(tc11_pin_bytes.decode("utf-8"))
    pin = tc11.get(PIN_KEY)
    if not isinstance(pin, int) or pin % MS_4H:
        halt(f"TC11's AS_OF_PIN.json {PIN_KEY} = {pin!r} is not a 4h close")
    if progress_entry.get("pin_value") is None:
        halt(f"TC11's PROGRESS carries no {PIN_KEY}: LX-0.1's 'if absent' branch would fire — it did "
             f"not at drafting; HALT for the orchestrator")
    if progress_entry["pin_value"] != pin:
        halt(f"TC11 PROGRESS {PIN_KEY} {progress_entry['pin_value']} != TC11's AS_OF_PIN {pin}")
    if latest_close_ms % MS_4H or latest_close_ms < pin:
        halt(f"latest closed 4h at X's run {latest_close_ms} is not a 4h close >= the pin {pin}")
    rec = dict(tc11)
    rec["tier"] = TIER
    rec["pin_source"] = {"path": TC11_PROGRESS_REL, "tree": "main (absolute, read-only)",
                         "sha256": progress_entry["sha256"], "key": PIN_KEY,
                         "value": progress_entry["pin_value"], "read_at_stage": STAGE}
    rec["x_contract_sha256"] = CONTRACT_SHA
    rec["tc11_as_of_pin_sha256"] = sha256_bytes(tc11_pin_bytes)
    rec["latest_closed_4h_at_x_run"] = iso(latest_close_ms)
    rec["latest_closed_4h_at_x_run_close_ms"] = int(latest_close_ms)
    return render(rec)


def pin_findings(x_pin: dict, tc11_pin: dict, tc11_pin_sha: str, progress_sha: str,
                 progress_value) -> list[str]:
    """F-PIN-X's record check: TC11's keys verbatim (tier and pin_source re-assigned by LX-0.1),
    X's provenance keys present and true, and the four pins one value."""
    bad = []
    for k in sorted(tc11_pin):
        if k in ("tier", "pin_source"):
            continue
        if k not in x_pin:
            bad.append(f"TC11 key {k} missing from X's pin record")
        elif x_pin[k] != tc11_pin[k]:
            bad.append(f"TC11 key {k} not verbatim: {x_pin[k]!r} vs {tc11_pin[k]!r}")
    extra = sorted(set(x_pin) - set(tc11_pin) - set(PIN_X_KEYS))
    if extra:
        bad.append(f"undeclared keys in X's pin record: {extra}")
    missing = [k for k in PIN_X_KEYS if k not in x_pin]
    if missing:
        bad.append(f"X provenance keys missing: {missing}")
        return bad
    if x_pin["tier"] != TIER:
        bad.append(f"tier {x_pin['tier']!r} != {TIER}")
    if x_pin["x_contract_sha256"] != CONTRACT_SHA:
        bad.append("x_contract_sha256 is not the STEP Q sha")
    if x_pin["tc11_as_of_pin_sha256"] != tc11_pin_sha:
        bad.append(f"tc11_as_of_pin_sha256 {str(x_pin['tc11_as_of_pin_sha256'])[:12]}… != the "
                   f"extracted TC11 record {tc11_pin_sha[:12]}…")
    ps = x_pin["pin_source"] if isinstance(x_pin["pin_source"], dict) else {}
    if ps.get("sha256") != progress_sha or ps.get("path") != TC11_PROGRESS_REL \
            or ps.get("key") != PIN_KEY:
        bad.append(f"pin_source {ps} does not name PROGRESS at the sha read at X-D")
    lc = x_pin["latest_closed_4h_at_x_run_close_ms"]
    if not isinstance(lc, int) or lc % MS_4H or lc < x_pin.get(PIN_KEY, 0) \
            or x_pin["latest_closed_4h_at_x_run"] != iso(lc):
        bad.append(f"latest_closed_4h_at_x_run {lc!r} is not a 4h close >= the pin")
    vals = {"X's record": x_pin.get(PIN_KEY), "TC11's record": tc11_pin.get(PIN_KEY),
            "PROGRESS": progress_value, "pin_source.value": ps.get("value")}
    if len({repr(v) for v in vals.values()}) != 1:
        bad.append(f"the pins disagree: {vals}")
    return bad


# ══════════════════════════════════════ 3 · STEP 5 — THE VENDORED SHIM, BY DECLARED HUNKS
# LX-0.4: scripts/tc11x_env.py = the committed referee + these hunks, in order, and nothing else.
# Each entry is (hunk 1-9, what, old, new): `old` occurs exactly once in the referee and in the
# text it is applied to; F-VENDOR reverts the list in reverse order (each `new` exactly once in
# the text at that step) and must meet the referee byte for byte.  Hunk 8 (the TC11 -> TC11-X
# wording of audit, lean-block and HALT strings) may change ONLY string-literal characters:
# F-VENDOR checks every hunk-8 entry by tokenize (each changed character inside a STRING or
# FSTRING_MIDDLE token) and by AST (the module equal with every string constant blanked).
HUNK_NAMES = {
    1: "identity (docstring header; SEED 20260925; SEED_SENS, N_BOOT unchanged)",
    2: "roots (OUT -> research_outputs/tierc11x; TC11_REC; TC11_LIVE)",
    3: "the re-root list (D.OUT, TP.AS_OF_PIN, TP.STAGE_D_MANIFEST, the fee path; the extraction "
       "re-hashed; the one X census root)",
    4: "protection (tierc11 in the separator-aware DIRS class, scripts/tierc11_ in PREFIX, "
       "data/tc11_rec write-never)",
    5: "TC11_ALLOW in three classes (FILE, LIST, INVENTORY), enforced by the hook",
    6: "the range door's caller: tc11x_ranges",
    7: "the estate-module exemption: ('tierc11_', 'tc11x_')",
    8: "text-only: TC11 -> TC11-X wording of audit, lean-block and HALT strings",
    9: "TC10_ALLOW gains census/scale_grid.parquet (sha 955aae45…, typed and asserted)",
}
ENV_HUNKS: list[tuple[int, str, str, str]] = []


def H(no: int, what: str, old: str, new: str) -> None:
    ENV_HUNKS.append((no, what, old, new))


# ── hunk 1 · identity
H(1, "the docstring header names TC11-X, the contract and LEANS_X", r'''"""TIER-C11 · THE RANGE-FREE SHIM [LEANS L-0.3].  TC10's code, re-rooted onto TC11.

Contract of record: exchange/queue/2026-09-24_TC11_APOLLO.md (sha256 bb38e016…,
STEP Q b9ed953).  Executor HEPHAESTUS; seed 20260924.  Executor readings:
research_outputs/tierc11/LEANS.md (frozen at 4ed4e67) — L-0.3 CODE REUSE is the
reading this module builds; L-1.3 (era by CLOSE), L-1.1/L-1.2 (tolls) and the
seeds of L-1.4 are exposed as constants.
''', r'''"""TIER-C11-X · THE RANGE-FREE SHIM, VENDORED [LEANS_X LX-0.4].  TC11's shim, re-rooted onto TC11-X.

Contract of record: exchange/queue/2026-09-25_TC11X_APOLLO.md (sha256 40e0c4b7…3c3d,
STEP Q 6948316).  Executor HEPHAESTUS; seed 20260925.  Executor readings:
research_outputs/tierc11x/LEANS_X.md (sha 74a989ee…, frozen at c2da417).  This module
is TC11's scripts/tierc11_env.py at sha 086d66da… (the committed referee
research_outputs/tierc11x/vendor/tierc11_env@086d66da.py, X-VENDOR ab303d7) changed
ONLY by the declared hunks 1-9 of LX-0.4, filed as data in scripts/tc11x_data.py
(ENV_HUNKS); F-VENDOR reverts them and must meet the referee byte for byte.  The
readings it builds: LX-0.4 (the vendored shim, hunks 1-9); LX-0.1 (TP reads X's
write-once pin record, D reads TC11's certified one); LX-0.3 (the sha-first read law:
data/tc11_rec/ re-hashed at import; TC11_ALLOW in three classes, enforced by the
hook); LX-1.1 (TC11's L-1.3 era by CLOSE and L-1.1/L-1.2 tolls, adopted) and the seeds
of LX-1.2 are exposed as constants.  The text below is TC11's unless a hunk changed
it; where it names TC11 as the shim's own user, read TC11-X.
''')
H(1, "the run / import lines", r'''Run:  export NAIAD_CACHE_DIR=$HOME/.cache/naiad/snapshots/tc11_20260925 PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B scripts/tierc11_env.py        # prints the lean block
Import:  import tierc11_env as E   (E.TP, E.D, E.BK, E.LN, E.T9 … ; see __all__)
''', r'''Run:  export NAIAD_CACHE_DIR=$HOME/.cache/naiad/snapshots/tc11_20260925 PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B scripts/tc11x_env.py          # prints the lean block
Import:  import tc11x_env as E   (E.TP, E.D, E.BK, E.LN, E.T9 … ; see __all__) — only after
      X-D has extracted data/tc11_rec/ and written data/AS_OF_PIN.json (LX-0.1's order)
''')
H(1, "SEED = 20260925", "SEED = 20260924\n", "SEED = 20260925\n")

# ── hunk 2 · roots
H(2, "OUT -> tierc11x; TC11_REC", 'OUT = ROOT / "research_outputs" / "tierc11"\n',
  r'''OUT = ROOT / "research_outputs" / "tierc11x"
TC11_REC = OUT / "data" / "tc11_rec"    # X's extraction of TC11's records certified AT X-D [LX-0.3]
''')
H(2, "TC11_LIVE", "MAIN_TREE = _main_tree(ROOT)\n", r'''MAIN_TREE = _main_tree(ROOT)
TC11_LIVE = MAIN_TREE / "research_outputs" / "tierc11"    # read-only; TC11_ALLOW only [LX-0.3]
''')

# ── hunk 3 · the re-root list
H(3, "hashlib (the extraction's re-hash)", "import fcntl\nimport importlib\n",
  "import fcntl\nimport hashlib\nimport importlib\n")
H(3, "D.OUT -> TC11_REC/data", r'''    ("D", "OUT", None, OUT / "data", "L-0.3"),
''', r'''    ("D", "OUT", None, TC11_REC / "data",
     "LX-0.4 hunk 3: TC11's certified Stage D records as extracted at X-D (read-only)"),
''')
H(3, "TP.AS_OF_PIN -> X's pin record (the path is OUT/data; the reason is X's)",
  r'''    ("TP", "AS_OF_PIN", None, OUT / "data" / "AS_OF_PIN.json", "L-0.3"),
''', r'''    ("TP", "AS_OF_PIN", None, OUT / "data" / "AS_OF_PIN.json",
     "LX-0.1: X's write-once pin record (TC11's keys verbatim + X's provenance)"),
''')
H(3, "TP.STAGE_D_MANIFEST -> TC11_REC", r'''    ("TP", "STAGE_D_MANIFEST", None, OUT / "data" / "STAGE_D_MANIFEST.json", "L-0.3"),
''', r'''    ("TP", "STAGE_D_MANIFEST", None, TC11_REC / "data" / "STAGE_D_MANIFEST.json",
     "LX-0.4 hunk 3: TC11's manifest certified at X-D (sha asserted: data/TC11_READS_X-D.json)"),
''')
H(3, "the extraction re-hashed against its certified record before any of it is read",
  r'''for _alias, _attr, _key, _new, _why in REROOT_PLAN:
    _reroot(_alias, _attr, _key, _new, _why)
''', r'''for _alias, _attr, _key, _new, _why in REROOT_PLAN:
    _reroot(_alias, _attr, _key, _new, _why)

# ── LX-0.3 · THE EXTRACTION, RE-HASHED BEFORE ANY OF IT IS READ [LX-0.4 hunk 3] ──
# D.OUT, TP.STAGE_D_MANIFEST and fees() now read X's extraction of TC11's CERTIFIED text
# records, data/tc11_rec/.  Every file there must re-hash to its entry in a
# data/TC11_READS_<stage>.json, and that entry's extracted sha must equal the sha TC11's
# PROGRESS certified when that X stage read it.  ONE expected sha, never a typed one.
TC11_READS_GLOB = "TC11_READS_*.json"
_X_PREFIX = "research_outputs/tierc11x/"


def _sha256_path(p) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tc11_rec_findings(out: Path | None = None) -> list[str]:
    """[] iff data/TC11_READS_X-D.json exists; every entry of every
    data/TC11_READS_<stage>.json that names an `extracted_to` file has
    certified_sha256 == extracted_sha256, and the file re-hashes to it; and every file
    under data/tc11_rec/ is claimed by exactly one such entry.  `out` defaults to OUT (a
    fixture passes a scratch copy) [LX-0.3; F-TC11-READ]."""
    root = Path(out) if out is not None else OUT
    data, rec = root / "data", root / "data" / "tc11_rec"
    if not (data / "TC11_READS_X-D.json").is_file():
        return ["no data/TC11_READS_X-D.json — X-D has not extracted TC11's records"]
    bad: list[str] = []
    claimed: dict[str, str] = {}
    for rp in sorted(data.glob(TC11_READS_GLOB)):
        try:
            doc = json.loads(rp.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            bad.append(f"{rp.name}: unreadable ({e})")
            continue
        for key in sorted(doc.get("entries") or {}):
            ent = doc["entries"][key]
            to = ent.get("extracted_to") if isinstance(ent, dict) else None
            if not to:
                continue
            if not to.startswith(_X_PREFIX + "data/tc11_rec/"):
                bad.append(f"{rp.name} {key}: extracted_to {to} is not under data/tc11_rec/")
                continue
            if to in claimed:
                bad.append(f"{to} claimed twice ({claimed[to]}; {rp.name} {key})")
                continue
            claimed[to] = f"{rp.name} {key}"
            p = root / to[len(_X_PREFIX):]
            if ent.get("certified_sha256") != ent.get("extracted_sha256"):
                bad.append(f"{rp.name} {key}: extracted {str(ent.get('extracted_sha256'))[:12]}… "
                           f"!= certified {str(ent.get('certified_sha256'))[:12]}…")
            if not p.is_file():
                bad.append(f"{to}: MISSING")
                continue
            got = _sha256_path(p)
            if got != ent.get("extracted_sha256"):
                bad.append(f"{to}: re-hashes to {got[:12]}…, its {rp.name} entry says "
                           f"{str(ent.get('extracted_sha256'))[:12]}… (DRIFT)")
    if rec.is_dir():
        for d, _, fs in os.walk(rec):
            for f in fs:
                r = _X_PREFIX + os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/")
                if r not in claimed:
                    bad.append(f"{r}: in data/tc11_rec/ but claimed by no TC11_READS record")
    return sorted(bad)


def tc11_rec_claims(stage: str, out: Path | None = None) -> list[str]:
    """The data/tc11_rec/ files (repo-relative, sorted) that data/TC11_READS_<stage>.json
    claims: ONE stage's extractions, so a line that names them does not move when a later
    stage extracts [LX-0.3; verifier XD-V1]."""
    rp = (Path(out) if out is not None else OUT) / "data" / f"TC11_READS_{stage}.json"
    if not rp.is_file():
        return []
    ents = json.loads(rp.read_text(encoding="utf-8")).get("entries") or {}
    return sorted(e["extracted_to"] for e in ents.values()
                  if isinstance(e, dict) and e.get("extracted_to"))


TC11_READS_XD = OUT / "data" / "TC11_READS_X-D.json"
_REC_BAD = tc11_rec_findings()
if _REC_BAD:
    raise SystemExit("HALT: TC11_REC [LX-0.3] — the extraction does not re-hash to its "
                     "certified record: " + " | ".join(_REC_BAD))
''')
H(3, "the _U12 re-root names the certified manifest it read",
  r'''                "new": "re-resolved from research_outputs/tierc11/data/STAGE_D_MANIFEST.json",
''', r'''                "new": "re-resolved from research_outputs/tierc11x/data/tc11_rec/data/"
                       "STAGE_D_MANIFEST.json (TC11's record, certified at X-D)",
''')
H(3, "fees() reads the certified fee schedule from TC11_REC",
  r'''        raw = json.loads((OUT / "data" / "fee_schedule.json").read_text(encoding="utf-8"))
''', r'''        raw = json.loads((TC11_REC / "data" / "fee_schedule.json").read_text(encoding="utf-8"))
''')
H(3, "post-shim: the re-roots of record, the extraction, the ONE X census root",
  r'''    rng = sorted(n for n in sys.modules if _forbidden(n))
''', r'''    chk(_real(D.OUT) == _real(TC11_REC / "data")
        and _real(TP.STAGE_D_MANIFEST) == _real(TC11_REC / "data" / "STAGE_D_MANIFEST.json")
        and _real(TP.AS_OF_PIN) == _real(OUT / "data" / "AS_OF_PIN.json"),
        "D.OUT / TP.STAGE_D_MANIFEST -> data/tc11_rec (TC11's, certified at X-D); TP.AS_OF_PIN "
        "-> X's record [LX-0.1; LX-0.4 hunk 3]",
        f"{rel_of(_real(D.OUT))} · {rel_of(_real(TP.AS_OF_PIN))}")
    chk(not tc11_rec_findings(), "data/tc11_rec re-hashes to the shas certified at each reading "
        "stage [LX-0.3]", f"X-D's {len(tc11_rec_claims('X-D'))} extraction(s) "
        "(TC11_READS_X-D.json) and every later stage's, each file claimed by exactly one "
        "TC11_READS record")
    census = _real(OUT / "census")
    chk(_real(BK.HEIGHT_VS_TOLL_PATH) == os.path.join(census, "height_toll.parquet")
        and _real(BK.HEIGHT_VS_TOLL_VERDICT_PATH) == os.path.join(census,
                                                                  "height_toll_verdict.parquet")
        and _real(TP.OUT / "census") == census,
        "the ONE X census root: BK.HEIGHT_VS_TOLL_(VERDICT_)PATH under TP.OUT/census "
        "[LX-0.4 hunk 3]", rel_of(census))
    rng = sorted(n for n in sys.modules if _forbidden(n))
''')

# ── hunk 4 · protection
H(4, "tierc11 and data/tc11_rec in the separator-aware DIRS class",
  r'''_C_PROTECT_DIRS = tuple((os.path.join(t, "research_outputs", d), lab) for t in _C_TREES
                        for d, lab in (("tierc10", "tierc10-write"),
                                       ("tierc10_run2", "tierc10_run2-write")))
''', r'''_C_PROTECT_DIRS = tuple((os.path.join(t, "research_outputs", *d.split("/")), lab) for t in _C_TREES
                        for d, lab in (("tierc10", "tierc10-write"),
                                       ("tierc10_run2", "tierc10_run2-write"),
                                       # LX-0.4 hunk 4: the SEPARATOR-AWARE class (`_under`),
                                       # so research_outputs/tierc11 never swallows tierc11x
                                       ("tierc11", "tierc11-write"),
                                       # X's extraction of TC11's certified records: write-never
                                       # once the hook is armed (extractions run before arming)
                                       ("tierc11x/data/tc11_rec", "tc11_rec-write")))
''')
H(4, "scripts/tierc11_ in the PREFIX class (never tierc11 itself)",
  r'''                          for rel, lab in ((("scripts", "tierc10_"), "tierc10-script-write"),
                                           (("exchange", "status", "ledger"), "ledger-write")))
''', r'''                          for rel, lab in ((("scripts", "tierc10_"), "tierc10-script-write"),
                                           # LX-0.4 hunk 4: TC11's scripts.  NEVER a
                                           # research_outputs/tierc11 row here: a raw startswith
                                           # would swallow research_outputs/tierc11x
                                           (("scripts", "tierc11_"), "tierc11-script-write"),
                                           (("exchange", "status", "ledger"), "ledger-write")))
''')
H(4, "the docstring's write bullet", r'''       · any WRITE-mode open (or rename / remove / mkdir / …) under
         research_outputs/tierc10/, research_outputs/tierc10_run2/,
         scripts/tierc10_*, exchange/status/LEDGER*, LEDGER.md or .gitignore —
         in this tree and in the main tree;
''', r'''       · any WRITE-mode open (or rename / remove / mkdir / …) under
         research_outputs/tierc10/, research_outputs/tierc10_run2/,
         research_outputs/tierc11/ (separator-aware: never tierc11x),
         research_outputs/tierc11x/data/tc11_rec/, scripts/tierc10_*,
         scripts/tierc11_*, exchange/status/LEDGER*, LEDGER.md or .gitignore —
         in this tree and in the main tree [LX-0.4 hunk 4];
''')
H(4, "the lean block's write bullet", r'''    L.append("  · any write under research_outputs/tierc10[_run2]/, scripts/tierc10_*, "
             "exchange/status/LEDGER*, LEDGER.md, .gitignore (this tree and the main tree);")
''', r'''    L.append("  · any write under research_outputs/tierc10[_run2]/, research_outputs/tierc11/ "
             "(separator-aware), research_outputs/tierc11x/data/tc11_rec/, scripts/tierc10_*, "
             "scripts/tierc11_*, exchange/status/LEDGER*, LEDGER.md, .gitignore (this tree and "
             "the main tree) [LX-0.4 hunk 4];")
''')

# ── hunk 5 · TC11_ALLOW, three classes
H(5, "TC11_ALLOW: the table and the class constants", r'''AUDIT_EXIT_CODE = 70                # the forced exit of a process that saw a BLOCKED attempt
''', r'''AUDIT_EXIT_CODE = 70                # the forced exit of a process that saw a BLOCKED attempt
# ══ LX-0.3 · TC11_ALLOW — THE ALLOW-LIST FOR TC11 RECORDS, IN THREE CLASSES [LX-0.4 hunk 5] ══
# The audit hook judges every read (an open or a listing) under research_outputs/tierc11/ in
# EITHER tree by these classes; an unlisted one HALTs.
#   TC11-FILE       the static rows of TC11_ALLOW_FILE.  source "main": read by ABSOLUTE
#                   MAIN-TREE path (`tc11_record`); the reader asserts the sha TC11's PROGRESS
#                   certifies at the reading X stage (or records it at the read, for PROGRESS
#                   and the amendments file) and files it in data/TC11_READS_<stage>.json.
#                   source "tc11_rec": certified TEXT extracted into data/tc11_rec/ as a
#                   stage's first act, BEFORE arming; once armed, the live path is refused
#                   (class tc11-extracted) — X reads its extraction.
#   TC11-LIST       os.listdir / os.scandir / glob.glob on a NAMED directory (TC11_LIST_DIRS, in
#                   the MAIN tree, sub-directories included) from TC11_LIST_CALLERS or the
#                   F-ISO(c) leg (a function TC11_LIST_FIXTURE_LEG in a tc11x_*_fixtures
#                   module).  THE NAMED LIST OF RECORD IS ONE DIRECTORY, research_outputs/tierc11
#                   ITSELF: X6's enumeration, the landing printer's name-set census and F-ISO(c)'s
#                   census each span the whole tree, and TC11 creates directories as it runs
#                   (stage_*/, regbooks/, …), so no narrower list can be named in advance.  With
#                   the root named, the directory test cannot refuse a tc11-* path (classify
#                   yields one only under the root) and the CALLER rule carries the class; the
#                   test is kept live for any narrower list (F-TC11-READ plants one in a shadow
#                   shim, which must HALT) [verifier XD-V6; AP-3].  A directory open() stays
#                   refused by the dir-guard: research_outputs/tierc11 is write-protected (hunk 4).
#   TC11-INVENTORY  a file read of a path in an ENUMERATED inventory, from
#                   TC11_INVENTORY_CALLERS only, after `arm_tc11_inventory(record)` re-derived
#                   the inventory's sha from the record it was WRITTEN to (FERRY_MANIFEST.json,
#                   X6; the landing record TC11_LANDING_<as_of>.json, LX-C.6).
# No TC11 sha is typed here: "certified at <stage>" is read from TC11's PROGRESS by the reading
# stage.  X's worktree checkout of research_outputs/tierc11/ (the e97ad73 bytes) is SUPERSEDED:
# no row names it, and every read there is refused (class tc11-superseded).
_T11 = "research_outputs/tierc11/"
_CXD, _CXF = "certified at X-D", "certified at X-FOUND"
_BOOKS_USE = "F-CTRL(c), F-BOOKS-912 (b), F-TIDE-X, the LX-X4.1 join, F-FWD-TWIN"
TC11_ALLOW_FILE = {
    _T11 + "PROGRESS.json": {
        "source": "main", "sha": "recorded at the read",
        "used_by": "LX-0.1 pin; LX-0.8; the landing law; the certified shas below"},
    _T11 + "data/AS_OF_PIN.json": {
        "source": "tc11_rec", "sha": _CXD + " (TC11-D)", "used_by": "LX-0.1; D.load_pin via D.OUT"},
    _T11 + "data/STAGE_D_MANIFEST.json": {
        "source": "tc11_rec", "sha": _CXD + " (TC11-D)",
        "used_by": "LX-0.2; TP.STAGE_D_MANIFEST; D.OUT; C.STAGE_D"},
    _T11 + "data/fee_schedule.json": {
        "source": "tc11_rec", "sha": _CXD + " (TC11-D)",
        "used_by": "LX-1.1; the door's toll label (LX-0.4)"},
    _T11 + "data/CONTRACT_SPECS.json": {
        "source": "tc11_rec", "sha": _CXD + " (TC11-D)", "used_by": "D.OUT reads (tierc10_data.py:1317)"},
    _T11 + "LEANS.md": {
        "source": "tc11_rec", "sha": _CXD + " (TC11-REG)", "used_by": "adoption by reference (LX-1.1)"},
    _T11 + "registrations/REGISTRATIONS.json": {
        "source": "tc11_rec", "sha": _CXD + " (TC11-REG)", "used_by": "the P-AGE-1 arm (X5)"},
    _T11 + "LEANS_AMENDMENTS.md": {
        "source": "main", "sha": "recorded at the read",
        "used_by": "provenance of LX-1.1's amendment disposition (typed by id)"},
    _T11 + "ranges/SCALE_PICKS.json": {
        "source": "main", "sha": _CXF + " (TC11-NEST); extracted into data/tc11_rec/ if LANDED",
        "used_by": "LX-0.8 precedence; LX-X2.1, LX-X3.1"},
    _T11 + "ranges/SCALE_GRID.parquet": {
        "source": "main", "sha": _CXF + " (TC11-NEST)", "used_by": "LX-X3.1 comparator"},
    _T11 + "books/v6_campaigns.parquet": {
        "source": "main", "sha": _CXF + " (TC11-BOOKS)", "used_by": _BOOKS_USE},
    _T11 + "books/v6_journal.parquet": {
        "source": "main", "sha": _CXF + " (TC11-BOOKS)", "used_by": _BOOKS_USE},
    _T11 + "books/trg912_campaigns.parquet": {
        "source": "main", "sha": _CXF + " (TC11-BOOKS)", "used_by": _BOOKS_USE},
    _T11 + "books/trg912_journal.parquet": {
        "source": "main", "sha": _CXF + " (TC11-BOOKS)", "used_by": _BOOKS_USE},
    _T11 + "books/build_manifest.json": {
        "source": "main", "sha": _CXF + " (TC11-BOOKS)", "used_by": _BOOKS_USE},
}
TC11_LIST_DIRS = {
    "research_outputs/tierc11": "the TC11 output tree in the MAIN tree, sub-directories included: "
                                "X6's enumeration, the landing printer's name-set census, the "
                                "F-ISO(c) census (the one NAMED directory of record; see above)",
}
TC11_LIST_CALLERS = ("tc11x_ferry", "tc11x_land")
TC11_LIST_FIXTURE_LEG = "fiso_c_census"
TC11_LIST_FIXTURE_MODULE_RX = r"^tc11x_[a-z0-9_]*_fixtures$"
TC11_INVENTORY_CALLERS = ("tc11x_ferry", "tc11x_land")
TC11_INVENTORY_RECORDS = ("FERRY_MANIFEST.json", "TC11_LANDING_<as_of>.json")
TC11_INVENTORY_RECORD_RX = r"^(FERRY_MANIFEST\.json|TC11_LANDING_[^/]+\.json)$"
TC11_INVENTORY_KEY = "tc11_inventory"
''')
H(5, "the canonical TC11 sets", r'''_C_IMPORT_READS = {os.path.join(t, *_cf(rel).split("/")): rel for t in _C_TREES
                   for rel in IMPORT_TC10_READS}
''', r'''_C_IMPORT_READS = {os.path.join(t, *_cf(rel).split("/")): rel for t in _C_TREES
                   for rel in IMPORT_TC10_READS}
# LX-0.3 TC11_ALLOW, canonical [LX-0.4 hunk 5]: the MAIN tree's research_outputs/tierc11 holds
# every TC11 record X may read; the worktree's own checkout of it is superseded
_C_MAIN = _canon(_real(MAIN_TREE))
_C_OUT = _canon(_real(OUT))
_C_TC11_MAIN = os.path.join(_C_MAIN, "research_outputs", "tierc11")
_C_TC11_SUPERSEDED = (os.path.join(_canon(_real(ROOT)), "research_outputs", "tierc11")
                      if _canon(_real(ROOT)) != _C_MAIN else None)
_C_TC11_FILE = {os.path.join(_C_MAIN, *_cf(rel).split("/")): rel
                for rel, row in TC11_ALLOW_FILE.items() if row["source"] == "main"}
_C_TC11_EXTRACTED = {os.path.join(_C_MAIN, *_cf(rel).split("/")): rel
                     for rel, row in TC11_ALLOW_FILE.items() if row["source"] == "tc11_rec"}
_C_TC11_LIST = tuple(os.path.join(_C_MAIN, *_cf(rel).split("/")) for rel in sorted(TC11_LIST_DIRS))
_TC11_INVENTORY: dict = {}          # canonical main path -> (rel, record) once armed
''')
H(5, "classify: the TC11 classes", r'''def classify(real: str) -> str:
    """One word per path, judged on its CANONICAL form: tc10-snapshot ·
    live-cache · tc11-snapshot · tc10-allow · tc10-unlisted · repo ·
    interpreter · os · other."""
    c = _canon(real)
    if _under(c, _C_TC10_SNAP):
        return "tc10-snapshot"
    if _under(c, _C_LIVE):
        return "live-cache"
    if _under(c, _C_TC11_SNAP):
        return "tc11-snapshot"
    if c in _C_ALLOW:
        return "tc10-allow"
    if any(_under(c, d) for d in _C_TC10_OUT):
        return "tc10-unlisted"
''', r'''def classify(real: str) -> str:
    """One word per path, judged on its CANONICAL form: tc10-snapshot ·
    live-cache · tc11-snapshot · tc10-allow · tc10-unlisted · tc11-superseded ·
    tc11-file · tc11-inventory · tc11-extracted · tc11-unlisted · repo ·
    interpreter · os · other.  The tc11-* record classes are LX-0.3's TC11_ALLOW
    [LX-0.4 hunk 5]."""
    c = _canon(real)
    if _under(c, _C_TC10_SNAP):
        return "tc10-snapshot"
    if _under(c, _C_LIVE):
        return "live-cache"
    if _under(c, _C_TC11_SNAP):
        return "tc11-snapshot"
    if c in _C_ALLOW:
        return "tc10-allow"
    if any(_under(c, d) for d in _C_TC10_OUT):
        return "tc10-unlisted"
    if _C_TC11_SUPERSEDED is not None and _under(c, _C_TC11_SUPERSEDED):
        return "tc11-superseded"
    if _under(c, _C_TC11_MAIN):
        if c in _C_TC11_FILE:
            return "tc11-file"
        if c in _TC11_INVENTORY:
            return "tc11-inventory"
        if c in _C_TC11_EXTRACTED:
            return "tc11-extracted"
        return "tc11-unlisted"
''')
H(5, "the hook's TC11 judge and its caller rule", "def _enforce_hook(event, args):\n", r'''_TC11_RECORD_CLASSES = ("tc11-superseded", "tc11-file", "tc11-inventory", "tc11-extracted",
                        "tc11-unlisted")


def _x_caller() -> tuple[str, str]:
    """(module, function) of the NEAREST frame that belongs to an X module: a module
    named tc11x_* other than this shim, or a script run as __main__ (named by its
    file's stem; a `python -c` has none).  Frames of the standard library (os.walk,
    glob, pathlib) and of this shim are skipped; a comprehension, generator expression
    or lambda is reported as the function of the same module that runs it
    [LX-0.3 TC11-LIST / -INVENTORY]."""
    f = sys._getframe(1)
    while f is not None:
        g = f.f_globals
        name = str(g.get("__name__"))
        if name == "__main__" or (name.startswith("tc11x_") and name != __name__):
            mod = name
            if name == "__main__":
                mod = os.path.splitext(os.path.basename(str(g.get("__file__") or "")))[0] or name
            while (f.f_code.co_name.startswith("<") and f.f_back is not None
                   and f.f_back.f_globals is g):
                f = f.f_back
            return mod, f.f_code.co_name
        f = f.f_back
    return "(no X module)", ""


def _list_caller_ok() -> tuple[bool, str]:
    mod, fn = _x_caller()
    ok = (mod in TC11_LIST_CALLERS
          or (re.match(TC11_LIST_FIXTURE_MODULE_RX, mod) is not None
              and fn == TC11_LIST_FIXTURE_LEG))
    return ok, (f"{mod}.{fn}" if fn else mod)


def _tc11_judge(event: str, real: str, w: bool, cls: str, via: str) -> None:
    """LX-0.3: a read or a listing under research_outputs/tierc11 (either tree) passes
    only by its TC11_ALLOW class; a write there was refused already (hunk 4)."""
    if cls == "tc11-superseded":
        _block(event, real, w, cls, "X's worktree checkout of research_outputs/tierc11/ (the "
               "e97ad73 bytes) is SUPERSEDED and never read" + via)
    if event in _READ_EVENTS:                      # TC11-LIST
        ok, who = _list_caller_ok()
        if not any(_under(_canon(real), d) for d in _C_TC11_LIST):
            _block(event, real, w, "tc11-list", "a listing outside the NAMED directories "
                   f"{sorted(TC11_LIST_DIRS)} (TC11-LIST)" + via)
        if not ok:
            _block(event, real, w, "tc11-list", f"a listing from {who}: only "
                   f"{', '.join(TC11_LIST_CALLERS)} and the F-ISO(c) leg "
                   f"({TC11_LIST_FIXTURE_LEG} in a tc11x_*_fixtures module) may list (TC11-LIST)"
                   + via)
        if not via:
            _AUDIT.append({"event": event, "path": rel_of(real), "write": bool(w),
                           "class": "ALLOW-TC11:list", "caller": who})
        return
    if cls == "tc11-file":
        if not via:
            mod, fn = _x_caller()
            _AUDIT.append({"event": event, "path": rel_of(real), "write": bool(w),
                           "class": "ALLOW-TC11:file", "caller": f"{mod}.{fn}" if fn else mod})
        return
    if cls == "tc11-inventory":
        mod, fn = _x_caller()
        if mod not in TC11_INVENTORY_CALLERS:
            _block(event, real, w, cls, f"an inventory read from {mod}: only "
                   f"{', '.join(TC11_INVENTORY_CALLERS)} may read one (TC11-INVENTORY)" + via)
        if not via:
            _AUDIT.append({"event": event, "path": rel_of(real), "write": bool(w),
                           "class": "ALLOW-TC11:inventory", "caller": f"{mod}.{fn}"})
        return
    if cls == "tc11-extracted":
        _block(event, real, w, cls, "a TC11 record X extracted at X-D: read its certified copy "
               "under research_outputs/tierc11x/data/tc11_rec/, never the live file" + via)
    _block(event, real, w, "tc11-unlisted", f"not on TC11_ALLOW (TC11-FILE "
           f"{len(TC11_ALLOW_FILE)} rows; no armed inventory names it)" + via)


def _enforce_hook(event, args):
''')
H(5, "the hook calls the TC11 judge (after the dir-guard)", r'''                   "a directory open of a protected root or its ancestor: a dir_fd-relative "
                   "open through it could not be judged" + via)
        if cls == "tc10-allow" and not via:
''', r'''                   "a directory open of a protected root or its ancestor: a dir_fd-relative "
                   "open through it could not be judged" + via)
        if cls in _TC11_RECORD_CLASSES and not w:   # LX-0.3 TC11_ALLOW [LX-0.4 hunk 5]
            _tc11_judge(event, real, w, cls, via)
        if cls == "tc10-allow" and not via:
''')
H(5, "the exit report lists the TC11 allows", r'''    out += [f"  ALLOW {p}" for p in sorted({r["path"] for r in _AUDIT if r["class"] == "ALLOW"})]
''', r'''    out += [f"  ALLOW {p}" for p in sorted({r["path"] for r in _AUDIT if r["class"] == "ALLOW"})]
    out += [f"  {c} {p}" for c, p in sorted({(r["class"], r["path"]) for r in _AUDIT
                                            if r["class"].startswith("ALLOW-TC11")})]
''')
H(5, "the TC11_ALLOW API", "def static_imports(src: str) -> list[str]:\n", r'''def tc11_record(rel: str) -> Path:
    """The ABSOLUTE MAIN-TREE path of a TC11-FILE row whose source is "main" [LX-0.3].
    The caller asserts its sha (certified at its stage, or recorded at the read) and
    files the read with tc11x_data.record_reads.  A "tc11_rec" row HALTs — X reads its
    extraction under TC11_REC — and so does a path not on TC11_ALLOW_FILE."""
    row = TC11_ALLOW_FILE.get(rel)
    if row is None:
        raise SystemExit(f"HALT: {rel} is not a TC11-FILE row of TC11_ALLOW [LX-0.3]")
    if row["source"] != "main":
        raise SystemExit(f"HALT: {rel} was extracted at X-D: read "
                         f"{rel_of(_real(TC11_REC / rel[len(_T11):]))}, never the live file "
                         f"[LX-0.3]")
    return Path(MAIN_TREE, rel)


def inventory_sha(paths) -> str:
    """sha256 of an inventory's canonical form: its sorted repo-relative paths as
    compact JSON (UTF-8)."""
    return hashlib.sha256(json.dumps(sorted(paths), separators=(",", ":"),
                                     ensure_ascii=False).encode("utf-8")).hexdigest()


def arm_tc11_inventory(record) -> frozenset:
    """TC11-INVENTORY [LX-0.3]: allow file reads of the paths an inventory enumerates,
    from TC11_INVENTORY_CALLERS only.  HALTS IF the caller is not one of them; `record`
    is not a FERRY_MANIFEST.json / TC11_LANDING_<as_of>.json under
    research_outputs/tierc11x/; its `tc11_inventory` block {paths, sha256} is missing or
    its sha does not re-derive from its paths (the sha is WRITTEN before the first read);
    or a path is not under research_outputs/tierc11/, climbs with '..', or names a record
    extracted at X-D."""
    mod, _fn = _x_caller()
    if mod not in TC11_INVENTORY_CALLERS:
        raise SystemExit(f"HALT: arm_tc11_inventory from {mod}: only "
                         f"{', '.join(TC11_INVENTORY_CALLERS)} may arm an inventory "
                         f"(TC11-INVENTORY) [LX-0.3]")
    rp = Path(record)
    if not (_under(_canon(_real(rp)), _C_OUT) and re.match(TC11_INVENTORY_RECORD_RX, rp.name)):
        raise SystemExit(f"HALT: {rp.name} is not an inventory record "
                         f"({', '.join(TC11_INVENTORY_RECORDS)}) under research_outputs/tierc11x/ "
                         f"[LX-0.3]")
    inv = json.loads(rp.read_text(encoding="utf-8")).get(TC11_INVENTORY_KEY)
    if not (isinstance(inv, dict) and isinstance(inv.get("paths"), list)
            and isinstance(inv.get("sha256"), str)):
        raise SystemExit(f"HALT: {rp.name} carries no {TC11_INVENTORY_KEY} {{paths, sha256}} "
                         f"[LX-0.3]")
    paths = inv["paths"]
    if inventory_sha(paths) != inv["sha256"]:
        raise SystemExit(f"HALT: {rp.name}: the inventory's sha {inv['sha256'][:12]}… does not "
                         f"re-derive from its {len(paths)} paths ({inventory_sha(paths)[:12]}…) "
                         f"[LX-0.3]")
    for p in paths:
        if (not isinstance(p, str) or not p.startswith(_T11) or ".." in p.split("/")
                or p.endswith("/")):
            raise SystemExit(f"HALT: inventory path {p!r} is not a file under {_T11} [LX-0.3]")
        if TC11_ALLOW_FILE.get(p, {}).get("source") == "tc11_rec":
            raise SystemExit(f"HALT: inventory path {p} was extracted at X-D: read its "
                             f"extraction [LX-0.3]")
    src = rel_of(_real(rp))
    for p in paths:
        _TC11_INVENTORY[os.path.join(_C_MAIN, *_cf(p).split("/"))] = (p, src)
    return frozenset(paths)


def tc11_read_log() -> list[dict]:
    """Every TC11 read the hook allowed since arming (class ALLOW-TC11:<file|list|
    inventory>, with its caller) [F-TC11-READ]."""
    return [dict(r) for r in _AUDIT if r["class"].startswith("ALLOW-TC11")]


def static_imports(src: str) -> list[str]:
''')
H(5, "the lean block prints TC11_ALLOW", r'''    for k in sorted(IMPORT_TC10_READS):
        L.append(f"  IMPORT-READ {k} by window {IMPORT_TC10_READS[k][0]} — "
                 f"{IMPORT_TC10_READS[k][1]}")
''', r'''    for k in sorted(IMPORT_TC10_READS):
        L.append(f"  IMPORT-READ {k} by window {IMPORT_TC10_READS[k][0]} — "
                 f"{IMPORT_TC10_READS[k][1]}")
    L.append(f"{LEAN_TAG} LX-0.3 TC11_ALLOW — every read under research_outputs/tierc11/ (either "
             f"tree) is judged by its class; an unlisted one HALTs [LX-0.4 hunk 5]:")
    L.append(f"  TC11-FILE ({len(TC11_ALLOW_FILE)} rows; the expected sha is the one TC11's "
             f"PROGRESS certifies at the reading X stage, filed in data/TC11_READS_<stage>.json "
             f"— never typed here):")
    for k in sorted(TC11_ALLOW_FILE):
        r = TC11_ALLOW_FILE[k]
        src = ("main tree, absolute" if r["source"] == "main" else
               f"extracted -> {rel_of(_real(TC11_REC / k[len(_T11):]))}; the live path REFUSED")
        L.append(f"  FILE {k} · {src} · {r['sha']} — {r['used_by']}")
    L.append(f"  TC11-LIST: os.listdir / os.scandir / glob.glob on "
             f"{', '.join(sorted(TC11_LIST_DIRS))} (MAIN tree, sub-directories included) from "
             f"{', '.join(TC11_LIST_CALLERS)} or {TC11_LIST_FIXTURE_LEG}() in a tc11x_*_fixtures "
             f"module (the F-ISO(c) leg); any other caller HALTs; a directory open() stays "
             f"refused by the dir-guard")
    L.append(f"{LEAN_TAG} LX-0.3 TC11-LIST's NAMED DIRECTORIES, AS BUILT: one, the root "
             f"research_outputs/tierc11 itself (sub-directories included) — X6's enumeration, the "
             f"landing printer's name-set census and F-ISO(c)'s census each span the whole tree, "
             f"and TC11 creates directories as it runs, so no narrower list can be named in "
             f"advance; the caller rule carries the class, and the directory test stays live for "
             f"a narrower list (AP-3).")
    L.append(f"  TC11-INVENTORY: a path of an inventory armed by arm_tc11_inventory(record) from "
             f"{', '.join(TC11_INVENTORY_CALLERS)}, its sha re-derived from the record it was "
             f"written to ({', '.join(TC11_INVENTORY_RECORDS)}) before the first read")
    L.append("  REFUSED: the worktree's own research_outputs/tierc11/ (the superseded e97ad73 "
             "checkout); the live path of every record extracted at X-D; anything else under "
             "research_outputs/tierc11/")
''')
H(5, "the docstring's TC11_ALLOW bullet", r'''         ENFORCED, not merely logged [verifier MAJOR-1];
''', r'''         ENFORCED, not merely logged [verifier MAJOR-1];
       · any open / listing under research_outputs/tierc11/ (EITHER tree) that its
         TC11_ALLOW class does not allow [LX-0.3; LX-0.4 hunk 5]: TC11-FILE rows by
         absolute main-tree path; TC11-LIST from the named callers; TC11-INVENTORY
         paths once their inventory is armed.  The worktree's own
         research_outputs/tierc11/ (the superseded e97ad73 checkout) and the live
         path of every record extracted at X-D are refused outright;
''')

# ── hunk 6 · the range door
H(6, "NEST_MODULE = tc11x_ranges", 'NEST_MODULE = "tierc11_nest"            # the ONLY module the range door opens for\n',
  'NEST_MODULE = "tc11x_ranges"            # the ONLY module the range door opens for [LX-0.4 hunk 6]\n')

# ── hunk 7 · the estate-module exemption
H(7, "tc11x_* exempt from the post-shim binding scan", r'''        if (not f or name == "__main__" or name.startswith("tierc11_")
''', r'''        if (not f or name == "__main__" or name.startswith(("tierc11_", "tc11x_"))
''')
H(7, "the exemption's reason", r'''    analytics/), in name order — except __main__ and TC11's own modules
    (tierc11_*), which hold the guard constants that NAME the TC10 snapshot in
    order to refuse it."""
''', r'''    analytics/), in name order — except __main__, TC11's own modules (tierc11_*)
    and TC11-X's (tc11x_*, LX-0.4 hunk 7), which hold the guard constants that NAME
    the TC10 snapshot in order to refuse it, and the range door's declared TC10
    census source (the door's own post-shim scan covers C and NL)."""
''')

# ── hunk 8 · text only (string literals)
H(8, "guard: TC11-X reads ONLY", r'''        raise SystemExit(f"HALT: NAIAD_CACHE_DIR is unset — TC11 reads ONLY {SNAPSHOT}; "
''', r'''        raise SystemExit(f"HALT: NAIAD_CACHE_DIR is unset — TC11-X reads ONLY {SNAPSHOT}; "
''')
H(8, "guard: TC11-X binds", r'''                     (TC10_SNAPSHOT, "the TC10 snapshot — TC11 binds tc11_20260925")):
''', r'''                     (TC10_SNAPSHOT, "the TC10 snapshot — TC11-X binds tc11_20260925")):
''')
H(8, "audit: TC11-X-AUDIT", r'''    raise AuditHalt(f"TC11-AUDIT[{cls}]: {event} {_show_path(real)} — {why} [L-0.3]")
''', r'''    raise AuditHalt(f"TC11-X-AUDIT[{cls}]: {event} {_show_path(real)} — {why} [LX-0.4]")
''')
H(8, "audit: READ-NEVER for TC11-X", r'''                   "the TC10 snapshot and the live cache are READ-NEVER for TC11" + via)
''', r'''                   "the TC10 snapshot and the live cache are READ-NEVER for TC11-X" + via)
''')
H(8, "audit: WRITE-NEVER for TC11-X", r'''                _block(event, real, True, pw, "WRITE-NEVER for TC11" + via)
''', r'''                _block(event, real, True, pw, "WRITE-NEVER for TC11-X" + via)
''')
H(8, "audit: the TC10 records LX-0.3 allows", r'''                   f"not one of the {len(TC10_ALLOW)} TC10 records L-0.3 allows"
''', r'''                   f"not one of the {len(TC10_ALLOW)} TC10 records LX-0.3 allows"
''')
H(8, "exit report: TC11-X-AUDIT", r'''    out = [f"TC11-AUDIT exit report: ALLOW {n_allow} · BLOCKED {len(blocked)}"
''', r'''    out = [f"TC11-X-AUDIT exit report: ALLOW {n_allow} · BLOCKED {len(blocked)}"
''')
H(8, "exit report: the forced exit", r'''        out.append(f"TC11-AUDIT: {len(blocked)} BLOCKED attempt(s) in this process — exit "
                   f"forced to {AUDIT_EXIT_CODE} [L-0.3]")
''', r'''        out.append(f"TC11-X-AUDIT: {len(blocked)} BLOCKED attempt(s) in this process — exit "
                   f"forced to {AUDIT_EXIT_CODE} [LX-0.4]")
''')
H(8, "post-shim HALT", r'''        raise SystemExit("HALT: POST-SHIM [L-0.3] — " + " | ".join(bad))
''', r'''        raise SystemExit("HALT: POST-SHIM [LX-0.4] — " + " | ".join(bad))
''')
H(8, "docstring: the range door is tc11x_ranges'", r'''     scripts/tierc11_nest.py's business, through `tc10_import`, whose range
     door opens ONLY for a caller that is tierc11_nest [verifier MINOR-6]).
     The two L-0.3 post-shim clauses about the census module (C.as_of_close_ms
     == pin for every asset; C.RETEST_PINS) are HANDED OFF to tierc11_nest,
''', r'''     scripts/tc11x_ranges.py's business, through `tc10_import`, whose range
     door opens ONLY for a caller that is tc11x_ranges [verifier MINOR-6]).
     The two L-0.3 post-shim clauses about the census module (C.as_of_close_ms
     == pin for every asset; C.RETEST_PINS) are HANDED OFF to tc11x_ranges,
''')
H(8, "docstring: TC11-X's seed", r'''TC11 call passes seed=20260924, n_boot=4000 explicitly).
''', r'''TC11-X call passes seed=20260925, n_boot=4000 explicitly).
''')
H(8, "docstring: _caller_is_nest", r'''    """(True, name) iff the frame `depth` levels up belongs to tierc11_nest —
    imported as `tierc11_nest`, or run as a script whose file is
    tierc11_nest.py."""
''', r'''    """(True, name) iff the frame `depth` levels up belongs to NEST_MODULE
    (tc11x_ranges) — imported as `tc11x_ranges`, or run as a script whose file is
    tc11x_ranges.py."""
''')
H(8, "docstring: tc10_import", r'''    """Import ONE TC10-guarded module inside an env window (for tierc11_nest's
    second window).  A range module needs `allow_range=True` AND a caller that
    IS tierc11_nest [verifier MINOR-6]: any other module — tierc11_env itself
    included — HALTs, so a decision module cannot reach the range machine
    through this door even with the name held in a variable [L-0.3]."""
''', r'''    """Import ONE TC10-guarded module inside an env window (for tc11x_ranges'
    second window).  A range module needs `allow_range=True` AND a caller that
    IS tc11x_ranges [verifier MINOR-6]: any other module — tc11x_env itself
    included — HALTs, so a decision module cannot reach the range machine
    through this door even with the name held in a variable [LX-0.4]."""
''')
H(8, "docstring: the lean block's handoff", r'''    assertion, the handoff to tierc11_nest and the hook's allow-list.
''', r'''    assertion, the handoff to tc11x_ranges and the hook's allow-lists.
''')
H(8, "the TC10 TUNING_RESULT row names X's range door", r'''        "TUNING_RESULT — C.RETEST_PINS at census import (tierc11_nest) [L-R.3/L-R.6]",
''', r'''        "TUNING_RESULT — C.RETEST_PINS at census import (tc11x_ranges) [L-R.3/L-R.6]",
''')
H(8, "the rerun twin's reason names tierc11x", r'''    ("TP", "OUT_RERUN", None, _NEW_RERUN, "L-0.3 (rerun twin under tierc11/_det_rerun)"),
''', r'''    ("TP", "OUT_RERUN", None, _NEW_RERUN, "L-0.3 (rerun twin under tierc11x/_det_rerun)"),
''')
H(8, "docstring: fees() reads the record certified at X-D", r'''    TC11 record): taker 5.0 bps/side (10.0 round trip) = the toll of record
''', r'''    TC11 record, as certified at X-D, read from data/tc11_rec/): taker 5.0 bps/side (10.0 round trip) = the toll of record
''')
H(8, "lean: the shim's header", r'''    L = [f"{LEAN_TAG} L-0.3 TC11 RANGE-FREE SHIM · substrate {SNAPSHOT.name} · pin {PIN_ISO} "
''', r'''    L = [f"{LEAN_TAG} LX-0.4 TC11-X RANGE-FREE SHIM (TC11's, vendored at 086d66da…) · substrate {SNAPSHOT.name} · pin {PIN_ISO} "
''')
H(8, "lean: imports", r'''    L.append(f"{LEAN_TAG} L-0.3 IMPORTS — tierc2_baseline FIRST under the TC11 env; every "
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 IMPORTS — tierc2_baseline FIRST under the TC11 snapshot env; every "
''')
H(8, "lean: re-roots", r'''    L.append(f"{LEAN_TAG} L-0.3 RE-ROOTS ({len(REROOTS)}; each verified to exist before "
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 RE-ROOTS ({len(REROOTS)}; each verified to exist before "
''')
H(8, "lean: fail-closed targets", r'''    L.append(f"{LEAN_TAG} L-0.3 RE-ROOTED TARGETS THAT DO NOT EXIST — they FAIL CLOSED:")
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 RE-ROOTED TARGETS THAT DO NOT EXIST — they FAIL CLOSED:")
''')
H(8, "lean: X's registry pin", r'''    L.append("      TC11's registry pin is research_outputs/tierc11/registrations/"
             "REGISTRY_PIN.json (another format), read only by tierc11_score [L-1.4]; a BK/LN "
''', r'''    L.append("      X's registry pin is research_outputs/tierc11x/registrations/"
             "REGISTRY_PIN_X.json (another format), read only by tc11x_score [LX-1.2]; a BK/LN "
''')
H(8, "lean: left as is", r'''    L.append(f"{LEAN_TAG} L-0.3 LEFT AS IS (declared; not re-rooted):")
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 LEFT AS IS (declared; not re-rooted):")
''')
H(8, "lean: defaults", r'''    L.append(f"{LEAN_TAG} L-0.3 DEFAULTS BOUND AT DEF TIME ARE NOT RE-ROOTED: every TC11 "
             f"call passes seed={SEED}, n_boot={N_BOOT}; no family_m default; no TP "
             f"registry door [L-1.4].")
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 DEFAULTS BOUND AT DEF TIME ARE NOT RE-ROOTED: every TC11-X "
             f"call passes seed={SEED}, n_boot={N_BOOT}; no family_m default; no TP "
             f"registry door [LX-1.2].")
''')
H(8, "lean: post-shim", r'''    L.append(f"{LEAN_TAG} L-0.3 POST-SHIM ASSERTION ({len(POST_SHIM)} clauses):")
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 POST-SHIM ASSERTION ({len(POST_SHIM)} clauses):")
''')
H(8, "lean: the handoff to the range door", r'''    L.append(f"{LEAN_TAG} L-0.3 HANDOFF TO {NEST_MODULE} — two post-shim clauses of L-0.3 are "
             f"about the census module, which this range-free shim never imports. "
             f"{NEST_MODULE} MUST assert both right after its C.* / stamps.* re-roots, and "
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 HANDOFF TO {NEST_MODULE} (THE RANGE DOOR) — two post-shim clauses are "
             f"about the census module, which this range-free shim never imports. "
             f"{NEST_MODULE} MUST assert both right after its C.* / NL.* re-roots, and "
''')
H(8, "lean: the audit hook", r'''    L.append(f"{LEAN_TAG} L-0.3 AUDIT HOOK armed LAST. Paths judged CANONICALLY (realpath; the "
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 AUDIT HOOK armed LAST. Paths judged CANONICALLY (realpath; the "
''')
H(8, "lean: the hook's limit", r'''    L.append(f"{LEAN_TAG} L-0.3 LIMIT OF THE HOOK (AMENDMENT CANDIDATE text): Python-level "
''', r'''    L.append(f"{LEAN_TAG} LX-0.4 LIMIT OF THE HOOK (TC11's text; AM-2's discipline is F-CLOSURE-X (iv)): Python-level "
''')
H(8, "lean: the era", r'''    L.append(f"{LEAN_TAG} L-1.3 ERA = the entry/anchor bar's CLOSE: tuning <= {ERA_CUT_ISO} "
             f"({ERA_CUT_MS}), holdout after; TP.in_era / BK.require_era (bar OPEN) are "
             f"not used for TC11 era gating.")
''', r'''    L.append(f"{LEAN_TAG} LX-1.1 (TC11 L-1.3 adopted) ERA = the entry/anchor bar's CLOSE: tuning <= {ERA_CUT_ISO} "
             f"({ERA_CUT_MS}), holdout after; TP.in_era / BK.require_era (bar OPEN) are "
             f"not used for TC11-X era gating.")
''')
H(8, "lean: the tolls", r'''    L.append(f"{LEAN_TAG} L-1.1/L-1.2 TOLLS (research_outputs/tierc11/data/fee_schedule.json): "
''', r'''    L.append(f"{LEAN_TAG} LX-1.1 (TC11 L-1.1/L-1.2 adopted) TOLLS (TC11's research_outputs/tierc11/data/fee_schedule.json, certified at X-D, read from data/tc11_rec/): "
''')

# ── hunk 9 · TC10_ALLOW gains TC10's calibrated picks
H(9, "the allow-list comment", r'''# The explicit allow-list of TC10 RECORDS a TC11 stage may READ — EXACTLY the six
# L-0.3 names ("control journal, P-TRG-2 scored json, TUNING_RESULT, STEP0_RECORD,
# the five-row table, the P_AGE_1 table"), nothing added.  Read by ABSOLUTE
''', r'''# The explicit allow-list of TC10 RECORDS a TC11-X stage may READ — TC11's six
# L-0.3 names ("control journal, P-TRG-2 scored json, TUNING_RESULT, STEP0_RECORD,
# the five-row table, the P_AGE_1 table") plus LX-0.4 hunk 9's ONE (TC10's
# calibrated scale picks, LX-1.3's kin set); AM-1's two NOT adopted.  Read by ABSOLUTE
''')
H(9, "census/scale_grid.parquet, its sha typed", r'''    "research_outputs/tierc10/close/P_AGE_1_TIDE_YOUTH.parquet":
        "the P_AGE_1 table — L-G.1 pre_seen anchor",
}
''', r'''    "research_outputs/tierc10/close/P_AGE_1_TIDE_YOUTH.parquet":
        "the P_AGE_1 table — L-G.1 pre_seen anchor",
    "research_outputs/tierc10/census/scale_grid.parquet":
        "TC10's calibrated scale picks (rows chosen == True) — LX-1.3's KIN SET; certified by "
        "TC10 PROGRESS stage CENSUS-R{4h,1d} [LX-0.3; LX-0.4 hunk 9]",
}
# LX-0.4 hunk 9: TC10 is closed, so the added record's sha is TYPED (like the 9/12 anchor
# b2276fa4…) and asserted by tc10_record() at every call.
TC10_ALLOW_SHA = {
    "research_outputs/tierc10/census/scale_grid.parquet":
        "955aae4502c2075879d136bf493f012344ecf1138789859ef00e8a5784f1a2e9",
}
''')
H(9, "tc10_record asserts a typed sha", r'''    return MAIN_TREE / rel
''', r'''    p = MAIN_TREE / rel
    want = TC10_ALLOW_SHA.get(rel)                  # LX-0.4 hunk 9: a typed TC10 sha, asserted
    if want is not None and _sha256_path(p) != want:
        raise SystemExit(f"HALT: {rel} hashes to {_sha256_path(p)[:12]}…, not the TC10 record "
                         f"of record {want[:12]}… [LX-0.3; LX-0.4 hunk 9]")
    return p
''')
H(9, "the docstring's TC10 bullet", r'''       · any open / listing under research_outputs/tierc10 that is NOT one of
         the SIX records L-0.3 names (`TC10_ALLOW`) — the allow-list is
''', r'''       · any open / listing under research_outputs/tierc10 that is NOT one of
         the SIX records L-0.3 names or LX-0.4 hunk 9's one (`TC10_ALLOW`) — the allow-list is
''')
H(9, "the lean block's TC10 allow-list", r'''    L.append(f"  TC10 record allow-list ({len(TC10_ALLOW)} — exactly the six L-0.3 names; read "
             f"by absolute main-tree path, logged ALLOW):")
    for k in sorted(TC10_ALLOW):
        L.append(f"  ALLOW {k} · exists {(MAIN_TREE / k).exists()} — {TC10_ALLOW[k]}")
''', r'''    L.append(f"  TC10 record allow-list ({len(TC10_ALLOW)} — TC11's six L-0.3 names plus LX-0.4 "
             f"hunk 9's one; AM-1's two NOT adopted; read by absolute main-tree path, logged ALLOW):")
    for k in sorted(TC10_ALLOW):
        L.append(f"  ALLOW {k} · exists {(MAIN_TREE / k).exists()} — {TC10_ALLOW[k]}"
                 + (f" · sha asserted {TC10_ALLOW_SHA[k][:8]}…" if k in TC10_ALLOW_SHA else ""))
''')

# ── the API names each hunk adds (appended after __all__, one statement per hunk)
_ALL_ANCHOR = '           "FORBIDDEN_MODULE_SUBSTRINGS"]\n'
H(2, "__all__: roots", _ALL_ANCHOR, _ALL_ANCHOR + '__all__ += ["TC11_REC", "TC11_LIVE"]                       # LX-0.4 hunk 2\n')
H(3, "__all__: the extraction check", _ALL_ANCHOR,
  _ALL_ANCHOR + '__all__ += ["tc11_rec_findings", "tc11_rec_claims", "TC11_READS_GLOB", '
  '"TC11_READS_XD"]   # LX-0.4 hunk 3\n')
H(5, "__all__: TC11_ALLOW", _ALL_ANCHOR, _ALL_ANCHOR + r'''__all__ += ["TC11_ALLOW_FILE", "TC11_LIST_DIRS", "TC11_LIST_CALLERS", "TC11_LIST_FIXTURE_LEG",
            "TC11_INVENTORY_CALLERS", "TC11_INVENTORY_RECORDS", "tc11_record", "inventory_sha",
            "arm_tc11_inventory", "tc11_read_log"]                         # LX-0.4 hunk 5
''')
H(9, "__all__: the typed TC10 sha", _ALL_ANCHOR,
  _ALL_ANCHOR + '__all__ += ["TC10_ALLOW_SHA"]                            # LX-0.4 hunk 9\n')


def build_env_text(referee: str, hunks=None) -> str:
    """The referee + the hunks, in order.  HALTS IF a hunk's `old` does not occur exactly once
    in the referee or in the text it is applied to, a hunk number is outside 1-9, a hunk of
    1-9 is unused, or the build does not revert to the referee."""
    hunks = ENV_HUNKS if hunks is None else hunks
    t = referee
    for i, (no, what, old, new) in enumerate(hunks):
        if no not in HUNK_NAMES:
            halt(f"ENV_HUNKS[{i}] ({what}): hunk {no} is not one of LX-0.4's nine")
        if referee.count(old) != 1 or t.count(old) != 1:
            halt(f"ENV_HUNKS[{i}] hunk {no} ({what}): `old` occurs {referee.count(old)}x in the "
                 f"referee and {t.count(old)}x in the text so far — it must be exactly once")
        t = t.replace(old, new, 1)
    unused = sorted(set(HUNK_NAMES) - {h[0] for h in hunks})
    if unused:
        halt(f"hunks {unused} of LX-0.4 are declared but unused")
    back = revert_env_text(t, hunks)
    if back != referee:
        halt("the built shim does not revert to the referee — the hunk list is not a clean diff")
    return t


def revert_env_text(text: str, hunks=None) -> str:
    """The hunks reverted in reverse order; HALTS IF a hunk's `new` is not exactly once in the
    text at its step (an undeclared edit inside a hunk's span shows as a miss here)."""
    hunks = ENV_HUNKS if hunks is None else hunks
    t = text
    for i in range(len(hunks) - 1, -1, -1):
        no, what, old, new = hunks[i]
        if t.count(new) != 1:
            raise ValueError(f"ENV_HUNKS[{i}] hunk {no} ({what}): its `new` occurs "
                             f"{t.count(new)}x in the text at its revert step, not once")
        t = t.replace(new, old, 1)
    return t


def _blank_strings(tree):
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            n.value = ""
    return tree


def _string_spans(text: str) -> list[tuple[int, int]]:
    """Absolute [start, end) character spans of every STRING and FSTRING_MIDDLE token."""
    starts, off = [0], 0
    for ln in text.splitlines(keepends=True):
        off += len(ln)
        starts.append(off)
    spans = []
    kinds = {tokenize.STRING} | ({tokenize.FSTRING_MIDDLE} if hasattr(tokenize, "FSTRING_MIDDLE")
                                  else set())
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type in kinds:
            (r0, c0), (r1, c1) = tok.start, tok.end
            spans.append((starts[r0 - 1] + c0, starts[r1 - 1] + c1))
    return spans


def text_only_findings(text: str, hunks=None) -> list[str]:
    """Hunk 8's law on the BUILT text: for each hunk-8 entry, (a) every character it changes
    lies inside a string-literal token (tokenize: STRING / FSTRING_MIDDLE), and (b) the module's
    AST with every string constant blanked is unchanged when that entry alone is reverted."""
    hunks = ENV_HUNKS if hunks is None else hunks
    out = []
    spans = _string_spans(text)
    base = ast.dump(_blank_strings(ast.parse(text)))

    def inside(k: int) -> bool:
        return any(a <= k < b for a, b in spans)

    for i, (no, what, old, new) in enumerate(hunks):
        if no != 8:
            continue
        if text.count(new) != 1:
            out.append(f"hunk 8 entry {i} ({what}): not locatable in the built text")
            continue
        at = text.index(new)
        bad_k = []
        sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            ks = list(range(at + j1, at + j2)) if j2 > j1 else [at + j1 - 1, at + j1]
            bad_k += [k for k in ks if not inside(k)]
        if bad_k:
            k = bad_k[0]
            ln = text.count("\n", 0, k) + 1
            out.append(f"hunk 8 entry {i} ({what}): changes a character OUTSIDE a string literal "
                       f"(line {ln}: {text.splitlines()[ln - 1].strip()[:90]!r})")
            continue
        alt = text.replace(new, old, 1)
        try:
            same = ast.dump(_blank_strings(ast.parse(alt))) == base
        except SyntaxError as e:
            same, e_ = False, e
            out.append(f"hunk 8 entry {i} ({what}): the text with it reverted does not parse ({e_})")
            continue
        if not same:
            out.append(f"hunk 8 entry {i} ({what}): the AST with strings blanked differs — a CODE "
                       f"edit declared as text-only")
    return out


def vendor_findings(env_text: str, referee: bytes, hunks=None) -> list[str]:
    """F-VENDOR's claim: the referee hashes to 086d66da…; every hunk number is one of LX-0.4's
    nine and all nine are used; `env_text` with the hunks reverted IS the referee, byte for
    byte; hunk 8 changes string literals only."""
    hunks = ENV_HUNKS if hunks is None else hunks
    bad = []
    if sha256_bytes(referee) != REFEREE_SHA:
        bad.append(f"the referee hashes to {sha256_bytes(referee)[:12]}…, not {REFEREE_SHA[:12]}…")
    nos = [h[0] for h in hunks]
    if any(n not in HUNK_NAMES for n in nos):
        bad.append(f"undeclared hunk numbers {sorted(set(nos) - set(HUNK_NAMES))}")
    if set(HUNK_NAMES) - set(nos):
        bad.append(f"declared hunks unused: {sorted(set(HUNK_NAMES) - set(nos))}")
    try:
        back = revert_env_text(env_text, hunks)
    except ValueError as e:
        bad.append(f"revert failed: {e}")
        return bad
    rb = back.encode("utf-8")
    if rb != referee:
        a, b = rb.decode("utf-8", "replace").splitlines(), referee.decode("utf-8", "replace").splitlines()
        k = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        bad.append(f"an UNDECLARED hunk: the shim with hunks 1-9 reverted differs from the referee "
                   f"at referee line {k + 1}: {b[k].strip()[:80] if k < len(b) else '(eof)'!r} vs "
                   f"{a[k].strip()[:80] if k < len(a) else '(eof)'!r}")
    bad += text_only_findings(env_text, hunks)
    return bad


def hunk_table() -> list[str]:
    """One line per hunk: entries, lines touched (deterministic)."""
    L = []
    for no in sorted(HUNK_NAMES):
        ents = [h for h in ENV_HUNKS if h[0] == no]
        n_old = sum(h[2].count("\n") for h in ents)
        n_new = sum(h[3].count("\n") for h in ents)
        L.append(f"  hunk {no}: {len(ents)} entr{'y' if len(ents) == 1 else 'ies'}, "
                 f"{n_old} referee line(s) -> {n_new} — {HUNK_NAMES[no]}")
    return L


# ══════════════════════════════════════ 4 · STEP 6 — THE DECLARED READ SET
def read_set(E) -> list[dict]:
    """LX-0.2's declared read set, BY OBJECT: panels from the shim (re-resolved from the certified
    manifest), paths from D.kline_path / D.funding_path, relative to the snapshot root."""
    panels = {"CLASSIC5": tuple(E.CLASSIC5), "PANEL17": tuple(E.PANEL17)}
    snap = Path(E.SNAPSHOT)
    rows: dict[str, dict] = {}
    for kind, panel, lenses, why in READ_SET:
        for stem in panels[panel]:
            if lenses is None:
                ps = [(E.D.funding_path(stem), None)]
            else:
                ps = [(E.D.kline_path(stem, lens), lens) for lens in lenses]
            for p, lens in ps:
                r = os.path.relpath(p, snap).replace(os.sep, "/")
                ent = rows.setdefault(r, {"path": r, "stem": stem, "lens": lens or "funding",
                                          "class": kind, "panels": [], "read_by": []})
                if panel not in ent["panels"]:
                    ent["panels"].append(panel)
                if why not in ent["read_by"]:
                    ent["read_by"].append(why)
    return [rows[k] for k in sorted(rows)]


def verify_read_set(rows: list[dict], manifest: dict, snap_root: Path) -> tuple[list[dict], list[str]]:
    """Every declared file hashes (sha256 over its bytes) and sizes to its entry in the certified
    manifest's in-scope `files`; a declared file absent from `files` is a finding (an
    out-of-scope listing is named as such).  Returns (verified rows, findings)."""
    by = {f["path"]: f for f in manifest.get("files") or []}
    oos = {f["path"] for f in manifest.get("out_of_scope_snapshot_files") or []}
    out, bad = [], []
    for r in rows:
        m = by.get(r["path"])
        p = Path(snap_root) / r["path"]
        if m is None:
            bad.append(f"{r['path']}: not listed in the certified manifest's files"
                       + (" (listed only as OUT OF SCOPE)" if r["path"] in oos else ""))
            continue
        if not p.is_file():
            bad.append(f"{r['path']}: MISSING from the snapshot")
            continue
        sha, n = file_sha256(p)
        ok = sha == m.get("sha256") and n == int(m.get("bytes", -1))
        if not ok:
            bad.append(f"{r['path']}: sha {sha[:12]}… ({n} B) != manifest {str(m.get('sha256'))[:12]}… "
                       f"({m.get('bytes')} B)")
        out.append(dict(r, sha256=sha, bytes=n, manifest_sha256=m.get("sha256"),
                        manifest_bytes=m.get("bytes"), match=ok))
    return out, bad


def substrate_verify_body(E, reads_doc: dict) -> tuple[bytes, list[str]]:
    """The SUBSTRATE_VERIFY.json bytes and the findings, from the certified manifest (read through
    data/tc11_rec/, its sha asserted against the X-D record) and the snapshot."""
    ent = reads_doc["entries"][T11 + "data/STAGE_D_MANIFEST.json"]
    mp = OUT / ent["extracted_to"][len(X_PREFIX):]
    mb = mp.read_bytes()
    if sha256_bytes(mb) != ent["certified_sha256"]:
        halt(f"{ent['extracted_to']} is not the manifest certified at X-D")
    man = json.loads(mb.decode("utf-8"))
    if (tuple(man["panels"]["CLASSIC5"]) != tuple(E.CLASSIC5)
            or tuple(man["panels"]["PANEL17_stems"]) != tuple(E.PANEL17)):
        halt("the shim's CLASSIC5 / PANEL17 are not the certified manifest's panels")
    if Path(man.get("snapshot_root", "")).name != Path(E.SNAPSHOT).name:
        halt(f"the certified manifest describes {man.get('snapshot_root')}, not {E.SNAPSHOT}")
    rows, bad = verify_read_set(read_set(E), man, Path(E.SNAPSHOT))
    doc = {
        "tier": TIER, "stage": STAGE, "reading": "LX-0.2",
        "snapshot": Path(E.SNAPSHOT).name,
        "manifest": {"record": T11 + "data/STAGE_D_MANIFEST.json",
                     "read_from": ent["extracted_to"], "sha256": ent["certified_sha256"],
                     "certifying_stage": ent["certifying_stage"],
                     "certified_at": "X-D (data/TC11_READS_X-D.json)"},
        "read_set_law": READ_SET_LAW,
        "read_set_classes": [{"class": k, "panel": p, "lenses": list(ls) if ls else ["funding"],
                              "read_by": w} for k, p, ls, w in READ_SET],
        "files": rows,
        "n_files": len(rows),
        "n_matched": sum(1 for r in rows if r["match"]),
        "all_match": not bad and all(r["match"] for r in rows),
        "findings": bad,
    }
    return render(doc), bad


# ══════════════════════════════════════ 5 · THE LEAN BLOCK (this module's readings)
def lean_lines(reads_doc: dict, pin_doc: dict, sub_doc: dict | None = None) -> list[str]:
    ents = reads_doc["entries"]
    pe = ents[TC11_PROGRESS_REL]
    L = [f"{LEAN_TAG} LX-0.1 CORRIDOR: the pin is TC11's, read from {TC11_PROGRESS_REL} (main tree, "
         f"sha {pe['sha256'][:12]}… at X-D) key {PIN_KEY} = {pe['pin_value']} = "
         f"{iso(pe['pin_value'])}; TC11's own record (certified by "
         f"{ents[T11 + 'data/AS_OF_PIN.json']['certifying_stage']}) carries the same value; the "
         f"key is present, so the 'if absent' branch does not fire.",
         f"{LEAN_TAG} LX-0.1 LATEST CLOSED 4h AT X's RUN (the local wall clock at X-D's first run, "
         f"no fetch), printed beside the pin: {pin_doc['latest_closed_4h_at_x_run']} "
         f"({pin_doc['latest_closed_4h_at_x_run_close_ms']}).",
         f"{LEAN_TAG} LX-0.1 X's PIN RECORD {X_PREFIX}data/AS_OF_PIN.json: write-once plain JSON, "
         f"TC11's {len([k for k in pin_doc if k not in PIN_X_KEYS or k in ('tier', 'pin_source')])} "
         f"keys verbatim except tier and pin_source (the reading assigns X's values; TC11's stay in "
         f"tc11_rec by sha), plus LX-0.1's five provenance keys {list(PIN_X_KEYS_LX01)} and ONE "
         f"declared representation of the fifth, "
         + "; ".join(f"{k} = {v}" for k, v in PIN_X_REPR.items())
         + " (AP-2); TP.stage_d_pin() reads it, D.load_pin() reads TC11's certified record through "
         f"D.OUT = data/tc11_rec/data; the record is anchored by sha (F-PIN-X: the committed HEAD "
         f"blob, else the sha filed in progress/X-D.json).",
         f"{LEAN_TAG} LX-0.3 SHA-FIRST READ LAW (as amended by AM-X1: the main working copy is the "
         f"ONLY byte source; a drift from the certified sha HALTs, nothing falls back): the TC11 "
         f"text records certified AT X-D, extracted in a plain process before tc11x_env is "
         f"imported, each hashing to the certified sha:"]
    for sub in EXTRACT_AT_XD:
        e = ents[T11 + sub]
        L.append(f"  {T11 + sub} -> {e['extracted_to']} · certified by {e['certifying_stage']} "
                 f"{e['certified_sha256'][:12]}… ({e['certified_bytes']} B) · extracted "
                 f"{e['extracted_sha256'][:12]}… == certified {e['extracted_sha256'] == e['certified_sha256']}")
    L.append(f"{LEAN_TAG} LX-0.3 every read is filed in {X_PREFIX}data/TC11_READS_X-D.json "
             f"({len(ents)} entries, never rewritten); record_reads(stage, entries) merges keyed "
             f"entries under an fcntl lock (inode re-checked) with sorted output for every later "
             f"reading stage.")
    L.append(f"{LEAN_TAG} LX-0.4 the shim scripts/tc11x_env.py = the committed referee "
             f"vendor/tierc11_env@086d66da.py (sha {REFEREE_SHA[:12]}…) + ENV_HUNKS "
             f"({len(ENV_HUNKS)} entries) and nothing else:")
    L += hunk_table()
    if sub_doc is not None:
        L.append(f"{LEAN_TAG} LX-0.2 SNAPSHOT {sub_doc['snapshot']} (read-only): the declared read "
                 f"set, {sub_doc['n_files']} files, verified against the manifest certified at X-D "
                 f"({sub_doc['manifest']['sha256'][:12]}…, read through data/tc11_rec/): "
                 f"{sub_doc['n_matched']}/{sub_doc['n_files']} match -> "
                 f"{X_PREFIX}data/SUBSTRATE_VERIFY.json")
        for c in sub_doc["read_set_classes"]:
            L.append(f"  {c['class']} · {c['panel']} · {', '.join(c['lenses'])} — {c['read_by']}")
    L.append(f"{LEAN_TAG} LX-0.9 COMPUTE: X-D runs one process (no worker pool); no fetch; the "
             f"live cache and the TC10 snapshot's data are never read.")
    L.append(f"{LEAN_TAG} LX-F.2 F-DET's clock scan reads X's own keys: the TC11 AS_OF_PIN keys "
             f"LX-0.1 carries verbatim (e.g. pinned_wall_clock_utc) are TC11's filed values, not a "
             f"clock X reads; TC11_READS_X-D.json and data/tc11_rec/ are read records "
             f"(F-TC11-READ), not rebuilt by F-DET.")
    L.append(f"{LEAN_TAG} LX-0.1 / LX-F.2 THE READING-MANDATED CLOCK KEYS, exempted from F-DET's "
             f"scan BY NAME and only these: {list(READING_CLOCK_KEYS)} — {READING_CLOCK_WHY}. The "
             f"scan itself matches them (F-DET plants the scan without the exemption); F-DET's pin "
             f"rebuild takes their value from the filed record, so F-PIN-X, not F-DET, anchors it.")
    L.append(f"{LEAN_TAG} LX-0.3 FIXTURE READS OF TC11's PROGRESS AFTER ARMING ARE VALUE-ONLY: "
             f"F-PIN-X compares the key's value read now with the pin; it is not a stage read, is "
             f"filed in no TC11_READS record (PROGRESS is live, and X-D's record is never "
             f"rewritten) and its sha is not printed. X-D's own read of PROGRESS is the filed "
             f"entry (sha {pe['sha256'][:12]}…). F-TC11-READ's FILE leg checks the sha law "
             f"(tc11_file_read_findings) on a read it files in a scratch record.")
    L.append(f"{LEAN_TAG} LX-0.3 TC11_READS, THE RECORD LAW (reads_record_findings): the stage "
             f"under test has its record; every stage of {list(READING_STAGES)} that X's ledger "
             f"(PROGRESS.json, progress/<stage>.json) records COMPLETE has its record; every "
             f"record a ledger entry names re-hashes to the filed sha ({list(READING_STAGES_IF)}'s "
             f"conditional record included); every record on disk names its own X stage.")
    return L


# ══════════════════════════════════════ 6 · THE BUILD
def build(out_dir: Path | None = None) -> dict:
    """The X-D build (out_dir None: the artifacts of record, write-once) or F-DET's rebuild twin
    (out_dir under data/_det_xd/: the three rebuildable artifacts written there, nothing of
    record touched)."""
    # step 1
    assert_referee()
    frozen = assert_frozen_texts()
    # steps 2-3 (a resumed run reads the X-D record, never PROGRESS again)
    reads = resume_reads()
    how = "resumed from the filed X-D record (PROGRESS not re-read)"
    if reads is None:
        if out_dir is not None:
            halt("F-DET's rebuild needs the filed X-D record — run the X-D build first")
        progress, praw, psha = read_progress()
        ents = extract(progress, psha, len(praw))
        hows = {k: v.pop("_how") for k, v in ents.items() if "_how" in v}
        reads = record_reads(STAGE, ents)
        how = f"fresh: PROGRESS read, {sum(1 for v in hows.values() if v == 'WRITTEN')} extracted"
    pe = reads["entries"][TC11_PROGRESS_REL]
    pin_ent = reads["entries"][T11 + "data/AS_OF_PIN.json"]
    tc11_pin_bytes = (OUT / pin_ent["extracted_to"][len(X_PREFIX):]).read_bytes()
    # step 4
    if PIN_OUT.exists():
        latest = json.loads(PIN_OUT.read_text(encoding="utf-8")).get(
            "latest_closed_4h_at_x_run_close_ms")
        if not isinstance(latest, int):
            halt(f"{rel(PIN_OUT)} carries no latest_closed_4h_at_x_run_close_ms")
    else:
        if out_dir is not None:
            halt("F-DET's rebuild needs X's pin record — run the X-D build first")
        latest = latest_closed_4h(int(time.time() * 1000))
    pin_body = build_pin_record(tc11_pin_bytes, pe, latest)
    # step 5
    referee = REFEREE.read_text(encoding="utf-8")
    env_text = build_env_text(referee)
    if out_dir is None:
        pin_how = write_once(PIN_OUT, pin_body)
        env_how = write_once(ENV_OUT, env_text.encode("utf-8"))
    else:
        pin_how = env_how = "rebuilt (F-DET)"
        if ENV_OUT.read_bytes() != env_text.encode("utf-8"):
            halt("scripts/tc11x_env.py differs from referee + ENV_HUNKS")
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "scripts"))
    import tc11x_env as E                                    # noqa: E402 — the hook arms here
    # step 6
    sub_body, sub_bad = substrate_verify_body(E, reads)
    if sub_bad:
        halt("SUBSTRATE [LX-0.2] — " + " | ".join(sub_bad))
    if out_dir is None:
        sub_how = write_once(SUBSTRATE_OUT, sub_body)
    else:
        d = Path(out_dir).resolve()
        if not str(d).startswith(str(DET_ROOT.resolve()) + os.sep):
            halt(f"--out-dir must lie under {rel(DET_ROOT)}")
        d.mkdir(parents=True, exist_ok=True)
        (d / "AS_OF_PIN.json").write_bytes(pin_body)
        (d / "SUBSTRATE_VERIFY.json").write_bytes(sub_body)
        (d / "tc11x_env.py").write_bytes(env_text.encode("utf-8"))
        sub_how = "rebuilt (F-DET)"
    # step 7
    pin_doc = json.loads(pin_body.decode("utf-8"))
    sub_doc = json.loads(sub_body.decode("utf-8"))
    return {"reads": reads, "reads_how": how, "pin_how": pin_how, "env_how": env_how,
            "sub_how": sub_how, "frozen": frozen, "pin_doc": pin_doc, "sub_doc": sub_doc,
            "lean": lean_lines(reads, pin_doc, sub_doc) + E.lean_block().rstrip("\n").splitlines()}


def main() -> int:
    args = sys.argv[1:]
    od = next((a.split("=", 1)[1] for a in args if a.startswith("--out-dir=")), None)
    r = build(Path(od) if od else None)
    if od:
        return 0
    print(f"as_of_last_closed_4h: {r['pin_doc']['as_of_last_closed_4h']}")
    print(f"X-D · extraction {r['reads_how']} · pin record {r['pin_how']} · tc11x_env.py "
          f"{r['env_how']} · SUBSTRATE_VERIFY.json {r['sub_how']}")
    for ln in r["lean"]:
        print(ln)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
