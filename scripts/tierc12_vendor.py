#!/usr/bin/env python
"""TIER-C12 · TC12-ENV.vendor — THE VENDORED REFEREE, THE HUNK TABLE AND THE LINEAGE PINS.

Contract of record: exchange/queue/2026-10-08_TC12_APOLLO.md ("one corridor", :5; "F-CTRL … to
0.000e+00", :48-49).  Executor HEPHAESTUS.  Readings of record: research_outputs/tierc12/LEANS.md
L-D.25 (the referee; the hunks as data), L-D.29 (the lineage modules, imported as-is and re-hashed
before any ride), L-D.30 (the order of the records); rulings O-3, O-4, O-31.

A PLAIN MODULE.  It imports the stdlib and the stdlib-only process tool tierc12_progress.  It never
imports the shim and never imports a lineage module: it reads source TEXT and hashes BYTES.  It opens
no tape, runs no out-of-process call and holds no clock.

THE REFEREE [L-D.25].  research_outputs/tierc12/vendor/tierc11_env@1526093b.py is a byte copy of TC11's
scripts/tierc11_env.py (copied, never retyped; never imported).  THREE SHAS MUST BE EQUAL: the copy's;
the one research_outputs/tierc11/PROGRESS.json certifies for scripts/tierc11_env.py under stage
TC11-ENV (read by key from `artifact_shas`; PROGRESS itself held to the sha TC12's R0 census recorded
for it, or to the stamped value close/TC11_STAMP_MAP.json names once that map reads applied: true);
and the live scripts/tierc11_env.py's — a difference there is a moved TC11 byte, a finding against
O-3.  The hex tag in the file name is a LABEL, asserted to prefix that sha; no sha is typed here.

THE HUNKS ARE DATA [L-D.25, L-D.26].  `ENV_HUNKS` is a table of (hunk number, what, old, new) entries
and `HUNK_NAMES` names the declared hunks; a hunk's number is its position in HUNK_NAMES, counted from
one.  `build_env_text(referee)` applies the entries in order: each `old` must occur EXACTLY ONCE in
the referee and in the text it is applied to; every declared hunk number is used and no other; the
built text must REVERT to the referee.  scripts/tierc12_env.py is that built text, written once and
byte-verified by --build-env at the TC12-ENV record; it is never hand-edited.  THE TABLE WAS EMPTY AT
THE RECORD TC12-ENV.vendor — the referee is committed before any hunk is applied — and its entries
were filed with the shim they build, at TC12-ENV (section 2b below: the ten hunks of L-D.26).  The
vendor transcript (env/FIXTURES_ENV_VENDOR.txt) stands on this module's API and on its DETECTOR NAMES
— referee_findings, three_shas, referee_tag, REFEREE_REL, hunk_numbers, ENV_HUNKS, build_env_text;
`sha != certified`, HUNK-NUMBER, HUNK-OLD, HUNK-UNUSED, HUNK-REVERT — and on no wording: this record
keeps those and that transcript does not move.  F-VENDOR's second block (TC12-ENV, on the built shim)
adds `vendor_findings` and `text_only_findings` (section 2c): HUNK-TEXT-ONLY, HUNK-TEXT-AST.

THE LINEAGE PINS [L-D.29].  research_outputs/tierc12/env/LINEAGE_PINS.json, write-once:
  walk_roots       the lineage modules the REFEREE imports, read by AST from its import section (every
                   module-level `with _window(<name>, …): import <name> as <ALIAS>`), in its order;
  modules          {repo-relative path: sha256} for the STATIC repo import closure of those roots —
                   Import / ImportFrom anywhere (function bodies included), constant-string dynamic
                   imports and the repo modules a name-held dynamic import can name: the walk of
                   scripts/tierc11_closure_fixtures.py (`lineage_walk`), mirrored, NOT stopping at the
                   TC10 layer and not skipping the range machine.  Pinning is a superset law: this
                   record hashes every file the lineage can load, whether or not anything loads it;
  module_rows      the same modules with name, bytes and what each is held against;
  x_path_modules   X's filed record of the ride path, x_rec/tierc11x/forward/BOOK_SPECS.json
                   ["path_modules"] (its sha asserted against its X_REC_MANIFEST.json row, the
                   manifest's against tierc12_progress.certified): every key that is a main-tree file
                   must hash, in the main tree NOW, to X's value; X's own scripts are never imported
                   and are held equal to their x_rec/scripts/ copies;
  step_q_commit    the commit progress/STEP_Q.json names.

WHAT WOULD MAKE THIS WRONG: retyping the referee; taking a sha from a record by name instead of by
key; importing a module to learn what it imports (TC10's and TC11's modules guard their substrate at
import); stopping the pinning walk at the TC10 layer; re-pinning a drifted lineage module silently;
a hunk applied to a text in which its `old` stands twice.

Run (exactly one subcommand per invocation):
      export PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_vendor.py --vendor
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_vendor.py --pin-lineage
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_vendor.py --verify
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_vendor.py --build-env   (TC12-ENV)
  --out=DIR  the files a subcommand WRITES go under DIR at their repo-relative paths (a scratch
             build); every read is from this tree.
Exit: 0 done · 1 a HALT, or a finding of --verify.
"""
from __future__ import annotations

import ast
import hashlib
import io
import json
import os
import re
import sys
import tokenize
from pathlib import Path

import tierc12_progress as PG                 # certified(): stdlib only

ROOT = Path(__file__).resolve().parents[1]
TIER, RECORD = "TIER-C12", "TC12-ENV.vendor"
T12_REL = PG.T12
T11_REL = "research_outputs/tierc11"
SOURCE_REL = "scripts/tierc11_env.py"         # TC11's shim: read as BYTES and as TEXT, never imported
SOURCE_STAGE = "TC11-ENV"                     # the stage of TC11's PROGRESS that certifies it
T11_PROGRESS_REL = T11_REL + "/PROGRESS.json"
R0_REL = T12_REL + "/progress/TC12-R0.json"
R0_KEY = "frozen_estate_shas_at_r0"
STAMP_MAP_REL = T12_REL + "/close/TC11_STAMP_MAP.json"
STEP_Q_REL = T12_REL + "/progress/" + PG.record_name(PG.ORDER[0])
PROGRESS_REL = T12_REL + "/PROGRESS.json"
VENDOR_REL = T12_REL + "/vendor"
REFEREE_REL = VENDOR_REL + "/tierc11_env@1526093b.py"      # the tag is a label, asserted to prefix the sha
README_REL = VENDOR_REL + "/README.md"
TAG_RX = re.compile(r"tierc11_env@([0-9a-f]+)\.py")
ENV_REL = "scripts/tierc12_env.py"            # built by --build-env at the TC12-ENV record
PINS_REL = T12_REL + "/env/LINEAGE_PINS.json"
X_REC_REL = T12_REL + "/x_rec"
X_MANIFEST_REL = X_REC_REL + "/X_REC_MANIFEST.json"
X_SPECS_REL = X_REC_REL + "/tierc11x/forward/BOOK_SPECS.json"
X_SPECS_KEY = "path_modules"
X_OWN_PREFIX = "scripts/tc11x_"               # X's own ride-path scripts: never imported, held to their copies
WINDOW_FN = "_window"                         # the referee's env window (its section 4)
DYN_FUNCS = ("import_module", "__import__", "tc10_import", "_tc10_import")
MOD_RX = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)*")
HELD_X = "X path_modules"
HELD_OWN = "TC12 LINEAGE_PINS"


def halt(msg: str):
    raise SystemExit(f"HALT: {msg}")


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def render(doc) -> bytes:
    """The one rendering of a JSON record filed here: sorted keys, a trailing newline, UTF-8."""
    return (json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def main_tree(root) -> Path:
    """The main working tree: `root` itself, or — in a linked worktree whose .git is a `gitdir:`
    file — the tree that owns .git/worktrees/<name> (tierc12_pins.main_tree, mirrored).  x_rec/ is
    git-ignored and exists only there."""
    g = Path(root) / ".git"
    if g.is_file():
        txt = g.read_text(encoding="utf-8").strip()
        if txt.startswith("gitdir:"):
            gd = Path(txt.split(":", 1)[1].strip())
            gd = gd if gd.is_absolute() else (Path(root) / gd).resolve()
            if gd.parent.name == "worktrees" and gd.parent.parent.name == ".git":
                return gd.parent.parent.parent
    return Path(root)


def write_once(path: Path, body: bytes) -> str:
    """WRITE-ONCE, in code: a file that exists is never written again.  Identical bytes are left as
    they are; other bytes HALT.  A new file is written through a temp name and read back."""
    if path.exists():
        if path.read_bytes() != body:
            halt(f"{path.name} is WRITE-ONCE and is on file with other bytes — refusing to overwrite {path}")
        return "on file, identical — nothing written"
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(body)
    os.replace(tmp, path)
    if path.read_bytes() != body:
        halt(f"{path} does not read back as the bytes written")
    return "written once, byte-verified"


def require_depends(root=ROOT) -> None:
    """The record's floor [L-0.10 SUBSTAGES]: every record it depends on is on file and COMPLETE-VERIFIED
    (the referee is filed after TC12-D).  HALTS IF one is not."""
    recs = PG.records(root)
    for dep in PG.SUBSTAGES[RECORD]["depends_on"]:
        if recs.get(dep, {}).get("status") != PG.COMPLETE:
            halt(f"{RECORD} is filed after {dep} is {PG.COMPLETE}; its record reads "
                 f"{recs.get(dep, {}).get('status', PG.ABSENT)!r}")


# ═══════════════════════════════════════════════ 1 · THE REFEREE — three shas, one tag [L-D.25]
def tc11_progress(root=ROOT) -> dict:
    """TC11's PROGRESS.json, its bytes held to the sha TC12's R0 census recorded for it
    (progress/TC12-R0.json `frozen_estate_shas_at_r0`), or to the stamped value
    close/TC11_STAMP_MAP.json names for it when that map reads `applied: true` [L-0.24; L-0.4 seam
    12 — the one rule the Stage D builder, the suites and the shim share].  HALTS IF neither holds."""
    root = Path(root)
    raw = (root / T11_PROGRESS_REL).read_bytes()
    want = json.loads((root / R0_REL).read_text(encoding="utf-8"))[R0_KEY][T11_PROGRESS_REL]["sha256"]
    stamp = root / STAMP_MAP_REL
    if stamp.exists():
        doc = json.loads(stamp.read_text(encoding="utf-8"))
        if doc.get("applied") is True:
            for m in doc.get("moved", []):
                if m.get("path") == T11_PROGRESS_REL:
                    want = m["sha256_after"]
    if sha_bytes(raw) != want:
        halt(f"{T11_PROGRESS_REL} does not hash to the sha TC12's R0 census (or the applied stamp map) holds for it")
    return json.loads(raw)


def certified_source(root=ROOT) -> dict:
    """{bytes, sha256} TC11's PROGRESS certifies for scripts/tierc11_env.py UNDER STAGE TC11-ENV, read
    by key from that stage's `artifact_shas`.  HALTS IF the stage or the key is not there exactly once."""
    hits = [s for s in tc11_progress(root)["stages"] if s.get("stage") == SOURCE_STAGE]
    entry = hits[0].get("artifact_shas", {}).get(SOURCE_REL) if len(hits) == 1 else None
    if not isinstance(entry, dict):
        halt(f"{T11_PROGRESS_REL}: stage {SOURCE_STAGE} does not certify {SOURCE_REL} by key")
    return {"bytes": entry["bytes"], "sha256": entry["sha256"]}


def referee_tag() -> str:
    """The hex tag in the referee's file name (a label; `referee_findings` holds it to the sha)."""
    m = TAG_RX.fullmatch(Path(REFEREE_REL).name)
    if not m:
        halt(f"{REFEREE_REL}: the file name carries no hex tag")
    return m.group(1)


def three_shas(root=ROOT, referee=None) -> dict:
    """The three shas of L-D.25 as they stand: `certified` (TC11's PROGRESS, by key), `live`
    (scripts/tierc11_env.py now), `vendored` (the committed copy — or the bytes handed in as
    `referee`); None where a file is not on file."""
    root = Path(root)
    cert = certified_source(root)
    live, copy = root / SOURCE_REL, root / REFEREE_REL
    raw = referee if referee is not None else (copy.read_bytes() if copy.is_file() else None)
    return {"certified": cert["sha256"], "certified_bytes": cert["bytes"],
            "live": sha_bytes(live.read_bytes()) if live.is_file() else None,
            "vendored": None if raw is None else sha_bytes(raw),
            "vendored_bytes": None if raw is None else len(raw)}


def referee_findings(root=ROOT, referee=None) -> list:
    """What keeps the referee from being the referee.  VENDOR-ABSENT the copy is not on file ·
    VENDOR-SHA `sha != certified` (the copy's, or the live file's — a moved TC11 byte) · VENDOR-TAG
    the tag in the file name does not prefix the certified sha.  `referee` = bytes judged in place
    of the file's (a fixture's bent copy).  [] is GREEN."""
    s, out = three_shas(root, referee), []
    if s["vendored"] is None:
        out.append(f"VENDOR-ABSENT {REFEREE_REL}: the committed referee is not on file — run --vendor")
    elif s["vendored"] != s["certified"]:
        out.append(f"VENDOR-SHA {REFEREE_REL}: sha != certified — the copy hashes to {s['vendored']}, "
                   f"{T11_PROGRESS_REL} certifies {s['certified']} for {SOURCE_REL} under {SOURCE_STAGE}")
    if s["live"] != s["certified"]:
        out.append(f"VENDOR-SHA {SOURCE_REL}: sha != certified — the live file hashes to {s['live']}, not "
                   f"{s['certified']}: a moved TC11 byte, a finding against O-3")
    if not s["certified"].startswith(referee_tag()):
        out.append(f"VENDOR-TAG {REFEREE_REL}: the tag {referee_tag()!r} does not prefix the certified sha "
                   f"{s['certified']}")
    return out


README_TEXT = """# TC12 vendor referee

`{name}` is a byte-for-byte copy of TC11's `{source}`, taken from the main tree at the record `{record}` — after TC12-D, before any hunk is applied (LEANS L-D.25; ruling O-31).
- sha256 `{sha}`, {size} bytes, {lines} lines.
- This is the sha `{progress}` certifies for `{source}` under stage `{stage}`, read by key from `artifact_shas`. The tag `{tag}` in the file name is a label that prefixes it.
- Three shas are held equal: this copy's, the certified one, and the live `{source}`'s. `scripts/tierc12_vendor.py --verify` and F-VENDOR `[referee]` (`scripts/tierc12_env_fixtures.py --stage={record}`) hold them. A difference in the live file is a moved TC11 byte, a finding against O-3.

It is filed here, tracked, so that the referee survives any later TC11 edit and exists in every tree, detached review worktrees included. The file is never imported and never run. `{env}` is built from it by the declared hunks of `scripts/tierc12_vendor.py` (`ENV_HUNKS`) and nothing else; F-VENDOR reverts them and must meet this file byte for byte.
"""


def readme_bytes(raw: bytes) -> bytes:
    """vendor/README.md, rendered from the referee's own bytes (nothing in it is typed)."""
    return README_TEXT.format(
        name=Path(REFEREE_REL).name, source=SOURCE_REL, record=RECORD, sha=sha_bytes(raw), size=len(raw),
        lines=raw.count(b"\n"), progress=T11_PROGRESS_REL, stage=SOURCE_STAGE, tag=referee_tag(),
        env=ENV_REL).encode("utf-8")


def vendor(out=ROOT, root=ROOT) -> int:
    """--vendor: the BYTES of the live scripts/tierc11_env.py, copied to the referee path, with its
    README.  HALTS IF the live file is not the bytes TC11's PROGRESS certifies, or the tag does not
    prefix that sha — nothing is vendored from a moved file.  Write-once."""
    require_depends(root)
    cert = certified_source(root)
    raw = (Path(root) / SOURCE_REL).read_bytes()
    if sha_bytes(raw) != cert["sha256"] or len(raw) != cert["bytes"]:
        halt(f"the live {SOURCE_REL} is not the file {T11_PROGRESS_REL} certifies under {SOURCE_STAGE} — a "
             f"moved TC11 byte (O-3); nothing is vendored")
    if not cert["sha256"].startswith(referee_tag()):
        halt(f"the tag {referee_tag()!r} of {REFEREE_REL} does not prefix the certified sha {cert['sha256']}")
    print(f"{REFEREE_REL}: {write_once(Path(out) / REFEREE_REL, raw)} — sha256 {sha_bytes(raw)}, {len(raw)} bytes")
    print(f"{README_REL}: {write_once(Path(out) / README_REL, readme_bytes(raw))}")
    return 0


# ═══════════════════════════════════════════════ 2 · THE HUNKS ARE DATA [L-D.25, L-D.26]
# A hunk's NUMBER is its position in HUNK_NAMES, counted from one (L-D.26's table, in its order).
HUNK_NAMES = (
    "IDENTITY",
    "ROOTS AND GUARD",
    "PINS BY OBJECT",
    "RE-ROOTS, `fees()`, POST-SHIM",
    "PROTECTION (writes)",
    "READ JUDGES",
    "FORBIDDEN NAMES, THE RANGE DOOR AND THE VA-WALL EXIT CHECK",
    "ESTATE-MODULE EXEMPTION AND THE BINDING SCAN",
    "TEXT-ONLY",
    "API",
)
TEXT_ONLY_NAME = "TEXT-ONLY"                   # the one hunk that may change string literals only
# (hunk number, what, old, new), applied in order.  Empty at the record TC12-ENV.vendor (the referee
# is committed before any hunk is applied); the entries of record are filed in section 2b (TC12-ENV).
ENV_HUNKS: list = []


def H(no: int, what: str, old: str, new: str) -> None:
    ENV_HUNKS.append((no, what, old, new))


def hunk_numbers() -> tuple:
    """The declared hunk numbers: one per name of HUNK_NAMES, counted from one."""
    return tuple(range(1, len(HUNK_NAMES) + 1))


def text_only_hunk() -> int:
    return HUNK_NAMES.index(TEXT_ONLY_NAME) + 1


def revert_env_text(text: str, hunks=None) -> str:
    """The hunks reverted in REVERSE order.  Raises ValueError if a hunk's `new` is not exactly once
    in the text at its step (an undeclared edit inside a hunk's span shows as a miss here)."""
    hunks = ENV_HUNKS if hunks is None else hunks
    for i, (no, what, old, new) in reversed(list(enumerate(hunks))):
        if text.count(new) != 1:
            raise ValueError(f"ENV_HUNKS[{i}] hunk {no} ({what}): its `new` occurs {text.count(new)}x in the "
                             f"text at its revert step, not once")
        text = text.replace(new, old, 1)
    return text


def build_env_text(referee: str, hunks=None) -> str:
    """The referee + the hunks, in order.  HALTS IF a hunk number is not a declared one (HUNK-NUMBER);
    a hunk's `old` does not occur exactly once in the referee and in the text it is applied to
    (HUNK-OLD); a declared hunk number is unused (HUNK-UNUSED); or the built text does not revert to
    the referee (HUNK-REVERT)."""
    hunks = ENV_HUNKS if hunks is None else hunks
    text = referee
    for i, (no, what, old, new) in enumerate(hunks):
        if type(no) is not int or no not in hunk_numbers():
            halt(f"HUNK-NUMBER ENV_HUNKS[{i}] ({what}): hunk {no!r} is not one of the {len(HUNK_NAMES)} "
                 f"declared hunks [L-D.26]")
        if referee.count(old) != 1 or text.count(old) != 1:
            halt(f"HUNK-OLD ENV_HUNKS[{i}] hunk {no} ({what}): `old` occurs {referee.count(old)}x in the "
                 f"referee and {text.count(old)}x in the text so far — it must be exactly once in each")
        text = text.replace(old, new, 1)
    unused = sorted(set(hunk_numbers()) - {h[0] for h in hunks})
    if unused:
        halt(f"HUNK-UNUSED: hunk(s) {unused} of L-D.26 are declared and unused")
    try:
        back = revert_env_text(text, hunks)
    except ValueError as e:
        halt(f"HUNK-REVERT: {e}")
    if back != referee:
        halt("HUNK-REVERT: the built text does not revert to the referee — the hunk table is not a clean diff")
    return text


def build_env(out=ROOT, root=ROOT) -> int:
    """--build-env (the TC12-ENV record): scripts/tierc12_env.py = the referee + ENV_HUNKS and nothing
    else, written once and byte-verified.  HALTS on any law of `build_env_text`, and unless the
    referee is the referee."""
    bad = referee_findings(root)
    if bad:
        halt("the referee is not the referee — " + " | ".join(bad))
    referee = (Path(root) / REFEREE_REL).read_bytes()
    body = build_env_text(referee.decode("utf-8")).encode("utf-8")
    print(f"{ENV_REL}: {write_once(Path(out) / ENV_REL, body)} — sha256 {sha_bytes(body)}, {len(body)} bytes, "
          f"{len(ENV_HUNKS)} hunk entr{'y' if len(ENV_HUNKS) == 1 else 'ies'} over {REFEREE_REL}")
    return 0


# ═══════════════════════════════════════════════ 2b · THE TEN HUNKS OF RECORD [L-D.26] — filed at TC12-ENV
# Each entry is (hunk number, what, old, new); `old` stands EXACTLY ONCE in the referee and in the
# text it is applied to, and no entry reaches into another's span.  The numbers are HUNK_NAMES'
# positions, taken by name below — none is typed.  A raw string holds the referee's (or the shim's)
# source text as it stands, backslashes included.  WHERE AN `old` NAMES A PIN THE REFEREE TYPED (its
# lines 38, 122-124 and 163 — text this table exists to REMOVE), the string is written as two adjacent
# literals: the value is the referee's text, byte for byte (F-VENDOR reverts to it), and this file
# itself types no pin — every read of a pin is by object [O-7; L-0.22 seam 16].
(H_IDENTITY, H_ROOTS, H_PINS, H_REROOT, H_WRITES, H_READS, H_FORBID, H_ESTATE, H_TEXT, H_API) = hunk_numbers()

# ─────────────────────────────────────────────── hunk 1 · IDENTITY
H(H_IDENTITY, "the docstring header names TIER-C12, the contract by path and these readings",
  r'''"""TIER-C11 · THE RANGE-FREE SHIM [LEANS L-0.3].  TC10's code, re-rooted onto TC11.

Contract of record: exchange/queue/2026-09-24_TC11_APOLLO.md (sha256 bb38e016…,
STEP Q b9ed953).  Executor HEPHAESTUS; seed 20260924.  Executor readings:
research_outputs/tierc11/LEANS.md (frozen at 4ed4e67) — L-0.3 CODE REUSE is the
reading this module builds; L-1.3 (era by CLOSE), L-1.1/L-1.2 (tolls) and the
seeds of L-1.4 are exposed as constants.
''', r'''"""TIER-C12 · THE ENV SHIM [LEANS L-D.25 … L-D.31].  TC11's shim, vendored by declared hunks.

Contract of record: exchange/queue/2026-10-08_TC12_APOLLO.md (pinned by its STEP Q
prefix in research_outputs/tierc12/progress/STEP_Q.json — no sha is typed here); the
resume paste exchange/queue/2026-10-09_TC12_RESUME_APOLLO.md binds beside it.
Executor HEPHAESTUS; the seed is the contract's, read from the filed pin record.
Readings of record: research_outputs/tierc12/LEANS.md L-D.25 (the vendoring), L-D.26
(the ten hunks), L-D.27 (protection), L-D.28 (TC11-corridor reads), L-D.29 (the
lineage, re-hashed before any ride), L-D.30 (one process, one substrate), L-0.22
(the exit check of the value-area wall).

THIS FILE IS GENERATED, NEVER HAND-EDITED.  It is the committed referee
research_outputs/tierc12/vendor/tierc11_env@1526093b.py (TC11's scripts/tierc11_env.py,
byte for byte) with the hunk table ENV_HUNKS of scripts/tierc12_vendor.py applied
(`--build-env`) and nothing else; F-VENDOR reverts the hunks and must meet the referee
byte for byte.  The ten hunks: 1 identity · 2 roots and guard · 3 pins by object ·
4 re-roots, fees(), post-shim · 5 protection (writes) · 6 read judges · 7 forbidden
names, the range door, the VA-wall exit check · 8 the estate-module exemption and the
binding scan · 9 text-only · 10 the API.

WHERE THE TEXT BELOW NAMES TC11 AS THE SHIM'S OWN USER, READ TC12.  The comments are
the referee's (hunk 9 changes string literals only) and so is the description that
follows; it describes this shim with these differences: the bound snapshot is
tc12_20261008 and the TC11 snapshot is READ-NEVER beside TC10's; the pins are read by
object; the range door is CLOSED for every caller; TC11's and X's records are opened
only through tc11_record / x_rec, which assert the sha before the hook lets the path
through; the write-never classes are L-D.27's; a process that is neither a value-area
door nor its fixture and holds the value-area module at exit is forced to exit 70.
''')
H(H_IDENTITY, "the run / import lines",
  r'''Run:  export NAIAD_CACHE_DIR=$HOME/.cache/naiad/snapshots/tc11_20260925 PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B scripts/tierc11_env.py        # prints the lean block
Import:  import tierc11_env as E   (E.TP, E.D, E.BK, E.LN, E.T9 … ; see __all__)
''', r'''Run:  export NAIAD_CACHE_DIR="$HOME/.cache/naiad/snapshots/tc12_20261008" PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_env.py     # prints the lean block
      … tierc12_env.py --probe             # the lean block + the probe, on stdout (F-ENV-DET)
      … tierc12_env.py --file [--out=DIR]  # LEAN_BLOCK.txt and SUBSTRATE_VERIFY.json under env/ (or DIR)
Import:  import tierc12_env as E   (E.TP, E.D, E.BK, E.LN, E.T9 … ; see __all__) — FIRST, in every
         process and every spawn worker; a worker hands E.read_set() back with its result [L-D.30]
''')
H(H_IDENTITY, "SEED: the contract's seed, read from the filed pin record (no literal)",
  "SEED = 20260924\n",
  r'''SEED = _json_record(OUT / "pins" / "CONTRACT_PINS.json",
                    "run scripts/tierc12_pins.py --file first")["pins"]["seed"]["value"]
''')

# ─────────────────────────────────────────────── hunk 2 · ROOTS AND GUARD
H(H_ROOTS, "SNAPSHOT -> tc12_20261008; NAIAD_CACHE_ROOT; TC11_SNAPSHOT_OLD",
  r'''SNAPSHOT = HOME / ".cache" / "naiad" / "snapshots" / "tc11_20260925"
''', r'''NAIAD_CACHE_ROOT = HOME / ".cache" / "naiad"
SNAPSHOT = NAIAD_CACHE_ROOT / "snapshots" / "tc12_20261008"
TC11_SNAPSHOT_OLD = NAIAD_CACHE_ROOT / "snapshots" / "tc11_20260925"    # READ-NEVER: one process, one substrate
''')
H(H_ROOTS, "OUT -> research_outputs/tierc12",
  'OUT = ROOT / "research_outputs" / "tierc11"\n',
  'OUT = ROOT / "research_outputs" / "tierc12"\n')
H(H_ROOTS, "guard: bytecode writing off; a value absolute AS GIVEN",
  r'''    """HALTS IF NAIAD_CACHE_DIR is unset; names the live cache or the TC10
    snapshot (tested on the path STRING first, then resolved); is anything but
    the TC11 snapshot; or the TC11 snapshot has no klines/.  Runs BEFORE any
    engine import: tierc2_baseline binds its paths at import."""
    if not env:
        raise SystemExit(f"HALT: NAIAD_CACHE_DIR is unset — TC11 reads ONLY {SNAPSHOT}; "
                         f"export it BEFORE python starts")
    norm = Path(os.path.normpath(os.path.expanduser(env)))
''', r'''    """HALTS IF bytecode writing is on (every TC12 process runs `python -B` with
    PYTHONDONTWRITEBYTECODE=1: a lineage import must leave no __pycache__ in the
    frozen estate); NAIAD_CACHE_DIR is unset; is not an absolute path AS GIVEN
    (a `~` or a relative value: engine.data binds Path(env) with no expansion
    and would mkdir a stray directory); names the live cache, the TC10 snapshot
    or the TC11 snapshot (tested on the path STRING first, then resolved); is
    anything but the TC12 snapshot; or the TC12 snapshot has no klines/.  Runs
    BEFORE any engine import: tierc2_baseline binds its paths at import."""
    if not sys.dont_write_bytecode:
        raise SystemExit("HALT: bytecode writing is ON — every TC12 process runs `python -B` with "
                         "PYTHONDONTWRITEBYTECODE=1 exported before python starts [O-5]")
    if not env:
        raise SystemExit(f"HALT: NAIAD_CACHE_DIR is unset — TC12 reads ONLY {SNAPSHOT}; "
                         f"export it BEFORE python starts")
    if os.path.expanduser(env) != env or not os.path.isabs(env):
        raise SystemExit(f"HALT: NAIAD_CACHE_DIR={env!r} is not an absolute path as given — "
                         f"engine.data binds Path(env) with no '~' expansion, relative to the "
                         f"working directory, so it would name another directory than this guard")
    norm = Path(os.path.normpath(env))
''')
H(H_ROOTS, "guard: the TC11 snapshot is refused beside TC10's",
  r'''                     (TC10_SNAPSHOT, "the TC10 snapshot — TC11 binds tc11_20260925")):
''', r'''                     (TC10_SNAPSHOT, "the TC10 snapshot — TC12 binds tc12_20261008"),
                     (TC11_SNAPSHOT_OLD, "the TC11 snapshot — TC12 binds tc12_20261008; a "
                                         "TC11-corridor read is a look-back on the TC12 tape")):
''')
H(H_ROOTS, "guard: the one substrate it admits is TC12's",
  r'''        raise SystemExit(f"HALT: NAIAD_CACHE_DIR={got} is not the TC11 snapshot {SNAPSHOT}")
    if not (got / "klines").is_dir():
        raise SystemExit(f"HALT: the TC11 snapshot has no klines/ directory: {got}")
''', r'''        raise SystemExit(f"HALT: NAIAD_CACHE_DIR={got} is not the TC12 snapshot {SNAPSHOT}")
    if not (got / "klines").is_dir():
        raise SystemExit(f"HALT: the TC12 snapshot has no klines/ directory: {got}")
''')
H(H_ROOTS, "TC11_OUT, X_REC, X_WORKTREE on the MAIN tree",
  "MAIN_TREE = _main_tree(ROOT)\n",
  r'''MAIN_TREE = _main_tree(ROOT)
TC11_OUT = MAIN_TREE / "research_outputs" / "tierc11"            # TC11's records: read only through tc11_record
X_REC = MAIN_TREE / "research_outputs" / "tierc12" / "x_rec"     # git-ignored: the copies exist only there
X_WORKTREE = MAIN_TREE / ".claude" / "worktrees" / "tierc11x"    # READ-NEVER: X is read from X_REC [O-4]
''')
H(H_ROOTS, "_R_TC11_SNAP -> _R_SNAP (the bound snapshot's real path)",
  "_R_TC11_SNAP = _real(SNAPSHOT)\n", "_R_SNAP = _real(SNAPSHOT)\n")
H(H_ROOTS, "_R_TC11_SNAP -> _R_SNAP (the alias roots)",
  "(_R_TC10_SNAP, _R_LIVE, _R_TC11_SNAP, *_TREES", "(_R_TC10_SNAP, _R_LIVE, _R_SNAP, *_TREES")
H(H_ROOTS, "_C_TC11_SNAP -> _C_SNAP (the bound snapshot's canonical path)",
  "_C_TC11_SNAP = _canon(_R_TC11_SNAP)\n", "_C_SNAP = _canon(_R_SNAP)\n")
H(H_ROOTS, "_C_TC11_SNAP -> _C_SNAP (classify)",
  "    if _under(c, _C_TC11_SNAP):\n", "    if _under(c, _C_SNAP):\n")
H(H_ROOTS, "_R_TC11_SNAP -> _R_SNAP (post-shim: the stray bindings)",
  "             and not _under(_real(getattr(m, g)), _R_TC11_SNAP)]\n",
  "             and not _under(_real(getattr(m, g)), _R_SNAP)]\n")
H(H_ROOTS, "_R_TC11_SNAP -> _R_SNAP (post-shim: D.kline_path)",
  '''    chk(_under(kp, _R_TC11_SNAP), "D.kline_path('BTCUSDT','4h')", rel_of(kp))\n''',
  '''    chk(_under(kp, _R_SNAP), "D.kline_path('BTCUSDT','4h')", rel_of(kp))\n''')
H(H_ROOTS, "_R_TC11_SNAP -> _R_SNAP (post-shim: D.funding_path)",
  '''    chk(_under(fp, _R_TC11_SNAP), "D.funding_path('BTCUSDT')", rel_of(fp))\n''',
  '''    chk(_under(fp, _R_SNAP), "D.funding_path('BTCUSDT')", rel_of(fp))\n''')

# ─────────────────────────────────────────────── hunk 3 · PINS BY OBJECT
H(H_PINS, "PIN_MS / PIN_ISO read from data/AS_OF_PIN.json; TC10's typed line leaves this place",
  "PIN_MS = 1_790_294" "_400_000          # 2026-09-25" "T00:00:00Z [L-0.1]\n"
  'PIN_ISO = "2026-09-25' 'T00:00:00Z"\n'
  "TC10_PIN_MS = 1_790_006" "_400_000     # 2026-09-21" "T16:00:00Z — the pin that must NOT leak\n",
  r'''
def _json_record(path: Path, missing: str) -> dict:
    """A JSON record of record, read by object.  HALTS IF it is not on file."""
    if not path.is_file():
        raise SystemExit(f"HALT: {path} is not on file — {missing}")
    return json.loads(path.read_text(encoding="utf-8"))


# THE PIN, BY OBJECT [L-D.26 hunk 3; O-7]: Stage D wrote it once and no pin is typed in
# this file.  The post-shim holds the record to the sha its certifying record carries.
_PIN_RECORD = _json_record(OUT / "data" / "AS_OF_PIN.json", "run scripts/tierc12_data.py --pin first")
PIN_MS = int(_PIN_RECORD["as_of_last_closed_4h_close_ms"])
PIN_ISO = str(_PIN_RECORD["as_of_last_closed_4h"])
''')
H(H_PINS, "TC11's and TC10's pins, by object, as named look-back pins",
  "# ══════════════════════════════════════════════════ 2 · PATH CLASSIFICATION\n",
  r'''# THE LOOK-BACK PINS, BY OBJECT [L-D.26 hunk 3; L-D.28]: TC11's pin (the score edge) and
# TC10's (the pin that must NOT leak), read from TC11's own pin record in the MAIN tree.
# The post-shim asserts that record's sha against TC11's PROGRESS through tc11_record(),
# and TC10's value against the key TC12's own pin record carries, before the hook is armed.
_TC11_PIN_RECORD = _json_record(TC11_OUT / "data" / "AS_OF_PIN.json",
                                "TC11's pin record is the score edge of every TC12 row")
TC11_PIN_MS = int(_TC11_PIN_RECORD["as_of_last_closed_4h_close_ms"])
TC11_PIN_ISO = str(_TC11_PIN_RECORD["as_of_last_closed_4h"])
TC10_PIN_MS = int(_TC11_PIN_RECORD["tc10_pin_close_ms"])


# ══════════════════════════════════════════════════ 2 · PATH CLASSIFICATION
''')
H(H_PINS, "the allow-list comment no longer types TC10's pin: it is read by object",
  "# absent from both lists: L-T.6's opening instant is a literal (2026-09-21" "T16:00Z)\n"
  "# and the leak detector's referee is the literal TC10_PIN_MS.\n",
  r'''# absent from both lists: TC10's pin is read by object from TC11's pin record
# (its key tc10_pin_close_ms), which is the leak detector's referee [hunk 3].
''')

# ─────────────────────────────────────────────── hunk 4 · RE-ROOTS, `fees()`, POST-SHIM
H(H_REROOT, "decimal (the tick strings) and hashlib (the sha-first re-hash)",
  "import copy\nimport fcntl\nimport importlib\n",
  "import copy\nimport decimal\nimport fcntl\nimport hashlib\nimport importlib\n")
H(H_REROOT, "the stdlib-only process tool, for certified()",
  'sys.path.insert(0, str(ROOT / "scripts"))\n',
  r'''sys.path.insert(0, str(ROOT / "scripts"))
import tierc12_progress as PG                                        # noqa: E402 — stdlib only: certified()
''')
H(H_REROOT, "IMPORT_AUDIT's env label names the bound snapshot",
  '''                         "env": "tc10_20260921" if env_to is not None else "tc11_20260925",\n''',
  '''                         "env": "tc10_20260921" if env_to is not None else SNAPSHOT.name,\n''')
H(H_REROOT, "the _U12 re-root's source sentence names TC12's manifest",
  '''                "new": "re-resolved from research_outputs/tierc11/data/STAGE_D_MANIFEST.json",\n''',
  '''                "new": "re-resolved from research_outputs/tierc12/data/STAGE_D_MANIFEST.json",\n''')
H(H_REROOT, "the post-shim's TC12 clauses P1-P9 (their helpers)",
  "POST_SHIM: list[str] = []\n",
  r'''POST_SHIM: list[str] = []
_STAGE_D_RECORD = "TC12-D"                  # the record that certifies the substrate's records
_LINEAGE_RECORD = "TC12-ENV.vendor"         # … and the lineage pins
_STAGE_D_FILES = ("AS_OF_PIN.json", "STAGE_D_MANIFEST.json", "fee_schedule.json", "CONTRACT_SPECS.json")
_X_SPECS = "tierc11x/forward/BOOK_SPECS.json"     # X's filed record of the ride path [L-D.29]
_X_SPECS_KEY = "path_modules"
_X_OWN_PREFIX = "scripts/tc11x_"            # X's own scripts: never imported, held to their copies
_FEE_KEYS = ("asset", "venue", "taker_bps_side", "taker_round_trip_bps", "maker_bps_side",
             "maker_round_trip_bps", "maker_kind", "maker_slippage_bps_side", "slippage_bps_side",
             "slippage_tier", "maker_source_url")
_LINEAGE: dict = {}                         # repo-relative path -> sha256, as P6 re-hashed it


def _leaked(v) -> str:
    """The post-shim's word for a pin that is another tier's [P1]."""
    return (" (the TC11 pin LEAKED)" if v == TC11_PIN_MS else
            " (the TC10 pin LEAKED)" if v == TC10_PIN_MS else "")


def _sha256_file(path) -> tuple:
    """(sha256, byte count) of a file's bytes."""
    raw = Path(path).read_bytes()
    return hashlib.sha256(raw).hexdigest(), len(raw)


def _certified_findings(path: Path, record: str | None = None) -> list:
    """Why a TC12 record is NOT the bytes its certifying record holds — the sha-first law
    [L-0.4] on TC12's own records: the LAST record naming the path, through
    tierc12_progress.certified; `record` = the record that must be the one naming it."""
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    if not path.is_file():
        return [f"{rel} is not on file"]
    try:
        c = PG.certified(rel, ROOT)
    except SystemExit as e:
        return [f"{rel}: {e}"]
    sha, n = _sha256_file(path)
    out = []
    if record is not None and c["record"] != record:
        out.append(f"{rel} is certified by {c['record']}, not {record}")
    if (sha, n) != (c["sha256"], c["bytes"]):
        out.append(f"{rel} hashes to {sha} ({n} bytes), not the {c['sha256']} ({c['bytes']} bytes) "
                   f"{c['record']} certifies")
    return out


def _post_shim_tc12(chk) -> None:
    """The clauses hunk 4 adds [L-D.26 P1-P9], each a HALT, all evaluated BEFORE the hook
    is armed.  P4's taker, P8 and P9 are the referee's own clauses, above."""
    # P1 — a pin equal to another tier's is named as a leak
    chk(PIN_MS not in (TC11_PIN_MS, TC10_PIN_MS), "P1 E.PIN_MS is no other tier's pin",
        f"{PIN_MS}" + _leaked(PIN_MS))
    # P2 — three pins in order, each a 4h close; TC10's equal to the key of record
    step = LENS_MS["4h"]
    chk(TC10_PIN_MS < TC11_PIN_MS < PIN_MS
        and not (TC10_PIN_MS % step or TC11_PIN_MS % step or PIN_MS % step),
        "P2 TC10's pin < TC11's pin < the pin, each a 4h close",
        f"{TC10_PIN_MS} < {TC11_PIN_MS} < {PIN_MS}")
    chk(TC10_PIN_MS == _PIN_RECORD.get("tc10_pin_close_ms")
        and TC11_PIN_MS == _PIN_RECORD.get("tc11_pin_close_ms"),
        "P2 the look-back pins == the keys TC12's own pin record carries",
        f"tc10_pin_close_ms {_PIN_RECORD.get('tc10_pin_close_ms')} · tc11_pin_close_ms "
        f"{_PIN_RECORD.get('tc11_pin_close_ms')}")
    raw = tc11_record("data/AS_OF_PIN.json").read_bytes()      # HALTs unless TC11's PROGRESS certifies it
    chk(json.loads(raw) == _TC11_PIN_RECORD,
        "P2 TC11's pin record is the bytes TC11's PROGRESS certifies",
        f"TC11_PIN_MS {TC11_PIN_MS} ({TC11_PIN_ISO})")
    # P3 — no stage runs on an unverified Stage D; no sha is taken from a record by name
    st = PG.records(ROOT).get(_STAGE_D_RECORD, {}).get("status")
    chk(st == PG.COMPLETE, f"P3 progress/{_STAGE_D_RECORD}.json is {PG.COMPLETE}", f"{st!r}")
    for name in _STAGE_D_FILES:
        bad = _certified_findings(OUT / "data" / name, _STAGE_D_RECORD)
        chk(not bad, f"P3 data/{name} at its certified sha (record {_STAGE_D_RECORD})",
            "; ".join(bad) or "equal")
    bad = _certified_findings(OUT / "pins" / "CONTRACT_PINS.json")
    chk(not bad, "P3 pins/CONTRACT_PINS.json (the seed's record) at its certified sha",
        "; ".join(bad) or "equal")
    # P4 — the reader's key set (the maker of each row was held to its venue block in fees())
    fz = fees()
    odd = sorted(s for s, f in fz.items() if tuple(f) != _FEE_KEYS)
    chk(not odd, "P4 fees(): hunk 4's eleven keys per stem, each maker equal to its venue block",
        f"{len(fz)} stems, {len(_FEE_KEYS)} keys; odd {odd}")
    # P5 — one tick string per panel stem, each a finite Decimal > 0
    tk = ticks()
    odd = sorted(s for s in PANEL17 if not _tick_ok(tk.get(s)))
    chk(set(tk) == set(PANEL17) and not odd,
        "P5 ticks(): one price_tick string per PANEL17 stem, each a finite Decimal > 0",
        f"{len(tk)} stems; odd {odd}")
    # P6 — the lineage pins, and every lineage module this process loaded, re-hashed
    pins_path = OUT / "env" / "LINEAGE_PINS.json"
    if not pins_path.is_file():
        chk(False, "P6 env/LINEAGE_PINS.json", "absent — run scripts/tierc12_vendor.py --pin-lineage")
        return
    bad = _certified_findings(pins_path, _LINEAGE_RECORD)
    chk(not bad, f"P6 env/LINEAGE_PINS.json at its certified sha (record {_LINEAGE_RECORD})",
        "; ".join(bad) or "equal")
    pinned = json.loads(pins_path.read_text(encoding="utf-8"))["modules"]
    loaded = {}
    for _, m in _estate_modules():
        f = os.path.realpath(m.__file__)
        tree = next(t for t in _TREES if _under(f, t))
        loaded[os.path.relpath(f, tree).replace(os.sep, "/")] = _sha256_file(f)[0]
    missed = sorted(r for r in loaded if r not in pinned)
    drift = sorted(r for r in loaded if r in pinned and pinned[r] != loaded[r])
    chk(not missed, "P6 every estate module loaded is a key of LINEAGE_PINS.json modules",
        f"{len(loaded)} loaded; outside the static closure {missed}")
    chk(not drift, "P6 every lineage module loaded re-hashes to its pin (a drifted module HALTs the build)",
        f"{len(loaded)} re-hashed; drifted {drift}")
    stray = []
    for rel in sorted(pinned):
        name = _dotted(os.path.join(_TREES[0], *rel.split("/")))
        f = getattr(sys.modules.get(name), "__file__", None) if name else None
        if f and not any(os.path.realpath(f) == os.path.join(t, *rel.split("/")) for t in _TREES):
            stray.append(name)
    chk(not stray, "P6 every pinned lineage module in the process is loaded from its pinned file",
        f"loaded from elsewhere {stray}")
    _LINEAGE.clear()
    _LINEAGE.update(loaded)
    xm = json.loads(x_rec(_X_SPECS).read_bytes())[_X_SPECS_KEY]       # a verified read [O-4]
    rows = _x_manifest()
    xbad = []
    for key in sorted(xm):
        if key.startswith(_X_OWN_PREFIX):
            row = rows.get(_X_REC_REL + "/" + key)
            if row is None or row["sha256"] != xm[key]:
                xbad.append(key)
        elif not (ROOT / key).is_file() or _sha256_file(ROOT / key)[0] != xm[key]:
            xbad.append(key)
    chk(not xbad, "P6 X's path_modules: every main-tree key re-hashes to X's value, X's own to their copies",
        f"{len(xm)} keys; unequal {xbad}")
    # P7 — no TC11 or X module, and nothing of the X worktree, in this process
    foreign = sorted(n for n in sys.modules if n.startswith(("tierc11_", "tc11x_")))
    chk(not foreign, "P7 no tierc11_* / tc11x_* module in the process", f"{len(foreign)} {foreign[:2]}")
    held = sorted(n for n, m in list(sys.modules.items())
                  if getattr(m, "__file__", None) and _under(_canon(_real(m.__file__)), _C_XW))
    on_path = sorted(p for p in sys.path if _under(_canon(_real(p or os.getcwd())), _C_XW))
    chk(not held and not on_path, "P7 no module and no sys.path entry under the X worktree",
        f"modules {held[:2]} · sys.path {on_path[:2]}")


def _tick_ok(s) -> bool:
    """A price_tick as Stage D filed it: a STRING that is a finite Decimal > 0."""
    if not isinstance(s, str):
        return False
    try:
        d = decimal.Decimal(s)
    except decimal.InvalidOperation:
        return False
    return d.is_finite() and d > 0
''')
H(H_REROOT, "P1: a leaked pin is named — TC11's as well as TC10's",
  r'''    chk(dpin == PIN_MS, "D.load_pin()", f"{dpin}"
        + (" (the TC10 pin LEAKED)" if dpin == TC10_PIN_MS else "") + f" vs {PIN_MS}")
    tpin = TP.stage_d_pin()
    chk(tpin == PIN_MS, "TP.stage_d_pin()", f"{tpin}"
        + (" (the TC10 pin LEAKED)" if tpin == TC10_PIN_MS else "") + f" vs {PIN_MS}")
''', r'''    chk(dpin == PIN_MS, "D.load_pin()", f"{dpin}" + _leaked(dpin) + f" vs {PIN_MS}")
    tpin = TP.stage_d_pin()
    chk(tpin == PIN_MS, "TP.stage_d_pin()", f"{tpin}" + _leaked(tpin) + f" vs {PIN_MS}")
''')
H(H_REROOT, "the post-shim runs the TC12 clauses",
  '''        f"{len(rng)} {rng[:4]}")\n''',
  '''        f"{len(rng)} {rng[:4]}")\n    _post_shim_tc12(chk)\n''')
H(H_REROOT, "fees(): TC12's file, maker_bps_side by its own key, held to the venue block; eleven keys",
  r'''    """{stem: tolls} from research_outputs/tierc11/data/fee_schedule.json (the
    TC11 record): taker 5.0 bps/side (10.0 round trip) = the toll of record
    [L-1.1]; maker 2.0 bps/side, an ASSUMPTION [L-1.2]; the charter slippage
    tier per stem (A 2 · B 5 · C 10 bps/side), the haircut twin.  A copy."""
    if not _FEES:
        raw = json.loads((OUT / "data" / "fee_schedule.json").read_text(encoding="utf-8"))
        for a in raw["assets"]:
            _FEES[a["stem"]] = {
                "asset": a["asset"], "venue": a["venue"],
                "taker_bps_side": float(a["taker_bps_side_used"]),
                "taker_round_trip_bps": float(a["round_trip_bps_used"]),
                "maker_bps_side": float(a["maker_bps_per_side"]),
                "maker_round_trip_bps": float(a["maker_round_trip_bps"]),
                "maker_kind": a["maker_kind"],
                "maker_slippage_bps_side": float(a["maker_slippage_bps_side"]),
                "slippage_bps_side": float(a["charter_slippage_bps_per_side"]),
                "slippage_tier": a["charter_slippage_tier"],
            }
    return copy.deepcopy(_FEES)
''', r'''    """{stem: tolls} from research_outputs/tierc12/data/fee_schedule.json (TC12's
    record, certified by TC12-D; the post-shim holds its sha): the taker and
    its round trip = the toll of record, unchanged from TC11's file;
    maker_bps_side = the venue's pinned maker rate, read from the ROW KEY of
    that name and held equal to the row's maker_bps_per_side and to
    venues[row.venue].maker_bps_side — never typed, never from another key or
    file; maker_source_url from the venue block; the charter slippage tier per
    stem, the haircut twin.  A copy."""
    if not _FEES:
        raw = json.loads((OUT / "data" / "fee_schedule.json").read_text(encoding="utf-8"))
        got = {}
        for a in raw["assets"]:
            venue = raw["venues"][a["venue"]]
            maker = float(a["maker_bps_side"])
            if maker != float(a["maker_bps_per_side"]) or maker != float(venue["maker_bps_side"]):
                raise SystemExit(f"HALT: fee_schedule.json {a['stem']}: maker_bps_side {maker} is not the "
                                 f"row's maker_bps_per_side {a['maker_bps_per_side']} and its venue block's "
                                 f"{venue['maker_bps_side']} ({a['venue']}) [L-D.26 hunk 4]")
            got[a["stem"]] = {
                "asset": a["asset"], "venue": a["venue"],
                "taker_bps_side": float(a["taker_bps_side_used"]),
                "taker_round_trip_bps": float(a["round_trip_bps_used"]),
                "maker_bps_side": maker,
                "maker_round_trip_bps": float(a["maker_round_trip_bps"]),
                "maker_kind": a["maker_kind"],
                "maker_slippage_bps_side": float(a["maker_slippage_bps_side"]),
                "slippage_bps_side": float(a["charter_slippage_bps_per_side"]),
                "slippage_tier": a["charter_slippage_tier"],
                "maker_source_url": venue["maker_source_url"],
            }
        _FEES.update(got)
    return copy.deepcopy(_FEES)
''')

# ─────────────────────────────────────────────── hunk 5 · PROTECTION (writes)
H(H_WRITES, "the DIRS and PREFIX classes of L-D.27 (tierc11 separator-aware, never raw-prefix)",
  r'''_C_PROTECT_DIRS = tuple((os.path.join(t, "research_outputs", d), lab) for t in _C_TREES
                        for d, lab in (("tierc10", "tierc10-write"),
                                       ("tierc10_run2", "tierc10_run2-write")))
_C_PROTECT_PREFIX = tuple((os.path.join(t, *rel), lab) for t in _C_TREES
                          for rel, lab in ((("scripts", "tierc10_"), "tierc10-script-write"),
                                           (("exchange", "status", "ledger"), "ledger-write")))
''', r'''_C_PROTECT_DIRS = tuple((os.path.join(t, "research_outputs", *d.split("/")), lab) for t in _C_TREES
                        for d, lab in (("tierc10", "tierc10-write"),
                                       ("tierc10_run2", "tierc10_run2-write"),
                                       ("tierc11", "tierc11-write"),         # a DIRS class: never tierc11x
                                       ("tierc12/x_rec", "x-rec-write"),
                                       ("tierc12/data", "stage-d-write"),
                                       ("tierc12/vendor", "vendor-write")))
_C_PROTECT_PREFIX = tuple((os.path.join(t, *rel), lab) for t in _C_TREES
                          for rel, lab in ((("scripts", "tierc10_"), "tierc10-script-write"),
                                           (("scripts", "tierc11_"), "tierc11-script-write"),
                                           (("scripts", "tc11x_"), "tc11x-script-write"),
                                           (("exchange", "status", "ledger"), "ledger-write")))
''')
H(H_WRITES, "the WHOLE roots of L-D.27: the bus, the cache root, the mirror drive",
  '''                                        (".gitignore", "gitignore-write")))\n''',
  r'''                                        (".gitignore", "gitignore-write")))
# the whole roots L-D.27 adds, judged AFTER the referee's classes (so `ledger-write` still
# names its own path): the bus; the cache root — the three snapshots, the live cache, the
# provenance directory; the mirror drive
_C_PROTECT_ROOTS = (tuple((os.path.join(t, "exchange"), "exchange-write") for t in _C_TREES)
                    + ((_canon(_real(NAIAD_CACHE_ROOT)), "cache-write"),
                       (_canon(_real("/Volumes/LaCie")), "mirror-write")))
''')
H(H_WRITES, "the whole roots join the directory guard",
  "    + [os.path.dirname(p) for p, _ in _C_PROTECT_PREFIX] + list(_C_TREES)))\n",
  "    + [os.path.dirname(p) for p, _ in _C_PROTECT_PREFIX] + [d for d, _ in _C_PROTECT_ROOTS]\n"
  "    + list(_C_TREES)))\n")
H(H_WRITES, "_protected_write judges the whole roots last",
  r'''    for f, lab in _C_PROTECT_FILES:
        if c == f:
            return lab
    return None
''', r'''    for f, lab in _C_PROTECT_FILES:
        if c == f:
            return lab
    for d, lab in _C_PROTECT_ROOTS:
        if _under(c, d):
            return lab
    return None
''')
H(H_WRITES, "the lean block's write bullet for L-D.27",
  '''             "exchange/status/LEDGER*, LEDGER.md, .gitignore (this tree and the main tree);")\n''',
  r'''             "exchange/status/LEDGER*, LEDGER.md, .gitignore (this tree and the main tree);")
    L.append("  · [L-D.27] any write under research_outputs/tierc11/ (tierc11-write), scripts/tierc11_* "
             "and scripts/tc11x_*, research_outputs/tierc12/x_rec/ (x-rec-write), "
             "research_outputs/tierc12/data/ (stage-d-write), research_outputs/tierc12/vendor/ "
             "(vendor-write), exchange/ (exchange-write), ~/.cache/naiad (cache-write: the three "
             "snapshots, the live cache, the provenance directory), /Volumes/LaCie (mirror-write);")
''')
H(H_WRITES, "a mkdir of a directory that exists is no write (the lineage's cache_dir() issues one per call)",
  r'''        r = _norm_arg(args[i], anchor=anchor, fd_ok=event in _READ_EVENTS)
        if r:
            out.append((r, w))
''', r'''        r = _norm_arg(args[i], anchor=anchor, fd_ok=event in _READ_EVENTS)
        if r:
            # a mkdir of a directory that EXISTS creates nothing — engine.data's cache_dir() issues
            # one, exist_ok, on the bound snapshot at every call: it is judged as a touch (still
            # refused under a READ-NEVER root), not as a write [L-D.27; hunk 5]
            out.append((r, w and not (event == "os.mkdir" and os.path.isdir(r))))
''')

# ─────────────────────────────────────────────── hunk 6 · READ JUDGES
H(H_READS, "TC11_ALLOW_FILE (DATA) and the read judges' constants",
  "AUDIT_EXIT_CODE = 70                # the forced exit of a process that saw a BLOCKED attempt\n",
  r'''AUDIT_EXIT_CODE = 70                # the forced exit of a process that saw a BLOCKED attempt
# THE TC11 RECORDS A TC12 STAGE MAY READ [L-D.27; hunk 6 DATA] — a FILE list, each `rel`
# under research_outputs/tierc11/, each certified by a stage of TC11's PROGRESS (the
# PROGRESS row apart: it is held to TC12's R0 census, or to the applied stamp map).  A
# record is opened ONLY through tc11_record(rel), which asserts its sha with its own
# open; a raw open before that, a file that is not a row, and any LISTING of a directory
# there are refused.  A row is added only by a dated amendment (it is a hunk).
TC11_ALLOW_FILE = (
    "PROGRESS.json", "LEANS.md",
    "data/AS_OF_PIN.json", "data/fee_schedule.json", "data/STAGE_D_MANIFEST.json",
    "data/CONTRACT_SPECS.json",
    "books/v6_journal.parquet", "books/v6_campaigns.parquet", "books/trg912_journal.parquet",
    "books/trg912_campaigns.parquet", "books/build_manifest.json",
    "scores/BASE_IDENT.json", "scores/SCORES.json",
    "registrations/REGISTRATIONS.json", "registrations/REGISTRY_PIN.json",
    "stage_g/g_campaign_gates.parquet", "stage_g/g_grid_books.parquet",
    "stage_g/g_grid_partition.parquet", "stage_g/build_manifest.json", "stage_g/STAGE_G.md",
    "stage_r/NEST_v6.parquet", "stage_r/NEST_trg912.parquet", "stage_r/R5_CHOP_DIRECTION.parquet",
    "stage_r/R5_CHOP.md",
    "ranges/SCALE_GRID.parquet", "ranges/SCALE_PICKS.json",
    "stage_r4/R4_NULL_BOXES.parquet", "stage_r4/build_manifest.json",
    "stage_h/tp_bars.parquet",
    "forward/FORWARD_LEDGER.jsonl", "forward/FORWARD_LEDGER.md",
    "regbooks/P-AGE-1/base.parquet", "regbooks/P-AGE-1/base.json",
    "regbooks/P-AGE-1/scored.parquet", "regbooks/P-AGE-1/scored.json",
    "regbooks/P-AGE-1/tierE__shadow_abs206.parquet", "regbooks/P-AGE-1/tierE__shadow_abs206.json",
    "regbooks/P-WIN-1/scored.parquet", "regbooks/P-WIN-1/scored.json",
    "regbooks/P-TP-RNG/scored.parquet", "regbooks/P-TP-RNG/scored.json",
    "regbooks/P-BRK-4H/scored.parquet", "regbooks/P-BRK-4H/scored.json",
)
_T11_REL = "research_outputs/tierc11"
_T12_REL = "research_outputs/tierc12"
_X_REC_REL = _T12_REL + "/x_rec"
_X_MANIFEST = "X_REC_MANIFEST.json"
_T11_PROGRESS = "PROGRESS.json"
_R0_RECORD = "TC12-R0"                        # TC12's R0 census: the sha TC11's PROGRESS is held to
_R0_KEY = "frozen_estate_shas_at_r0"
_STAMP_MAP = "close/TC11_STAMP_MAP.json"      # L-0.24: once `applied: true`, the stamped sha is accepted
_DET_PREFIX = "_det_"                         # a twin or a quarantine: never a record of the read set
_QUARANTINE_PREFIX = "_det_partial_"          # L-0.4: research_outputs/tierc12/_det_partial_<ts>/
_QUARANTINE_READER = "tierc12_score"          # [L-D.27 seam 5] the quarantine's ONE reader, read-only
_QUARANTINE_FILE_RX = re.compile(r"^_det_partial_[^/]+/regbooks/[^/]+/scored\.json$")
_READ_SET_CLASSES = ("tc12-snapshot", "tc10-allow", "tc11-allow", "x-rec", "tc12-record")
# READ-NEVER: any open, listing or mutation [L-D.27]
_READ_NEVER_WHY = {
    "tc10-snapshot": "the TC10 snapshot is READ-NEVER for TC12",
    "live-cache": "the live cache is READ-NEVER for TC12",
    "tc11-snapshot": "the TC11 snapshot is READ-NEVER for TC12 — one process, one substrate: a "
                     "TC11-corridor read is a look-back on the bound tape (load_asof_at)",
    "x-worktree": "the X worktree is READ-NEVER — X is read ONLY from x_rec/, through x_rec() [O-4]",
    "x-merged": "X's merged outputs and scripts are READ-NEVER — X is read ONLY from x_rec/, "
                "through x_rec() [O-4]",
}
''')
H(H_READS, "the read judges' canonical roots and sets; the verified-read state",
  r'''_C_IMPORT_READS = {os.path.join(t, *_cf(rel).split("/")): rel for t in _C_TREES
                   for rel in IMPORT_TC10_READS}
''', r'''_C_IMPORT_READS = {os.path.join(t, *_cf(rel).split("/")): rel for t in _C_TREES
                   for rel in IMPORT_TC10_READS}
# hunk 6 — the roots and sets of L-D.27's read judges
_R_TC11_OLD = _real(TC11_SNAPSHOT_OLD)
_R_XW = _real(X_WORKTREE)
for _p in (_R_TC11_OLD, _R_XW):
    _k = _ino(_p)
    if _k is not None and _k not in _ALIAS_ROOTS:
        _ALIAS_ROOTS[_k] = _p
_C_TC11_OLD = _canon(_R_TC11_OLD)
_C_XW = _canon(_R_XW)
_C_X_MERGED_DIRS = tuple(os.path.join(t, "research_outputs", "tierc11x") for t in _C_TREES)
_C_X_MERGED_PREFIX = tuple(os.path.join(t, "scripts", "tc11x_") for t in _C_TREES)
_C_READ_NEVER = (_C_TC11_OLD, _C_XW) + _C_X_MERGED_DIRS
_C_TC11_OUT = tuple(os.path.join(t, "research_outputs", "tierc11") for t in _C_TREES)
_C_TC11_ALLOW = {os.path.join(t, *_cf(_T11_REL + "/" + rel).split("/")): rel
                 for t in _C_TREES for rel in TC11_ALLOW_FILE}
_C_T12 = tuple(os.path.join(t, "research_outputs", "tierc12") for t in _C_TREES)
_C_X_REC = tuple(os.path.join(t, "x_rec") for t in _C_T12)
# the in-scope files of the bound snapshot, read at import from Stage D's manifest (its sha
# is held by the post-shim before the hook is armed); the ride-along files are stale
_C_SNAP_SCOPE = frozenset(
    os.path.join(_C_SNAP, *_cf(f["path"]).split("/"))
    for f in _json_record(OUT / "data" / "STAGE_D_MANIFEST.json",
                          "run scripts/tierc12_data.py first")["files"])
_C_SNAP_DIRS = frozenset({_C_SNAP} | {os.path.dirname(p) for p in _C_SNAP_SCOPE})
_X_ROWS: dict = {}          # the manifest's `copy` path -> its row, once the manifest is verified
_X_COPIES: dict = {os.path.join(d, _cf(_X_MANIFEST)): _X_REC_REL + "/" + _X_MANIFEST for d in _C_X_REC}
#                           canonical path -> `copy` path: the manifest itself, then its rows once verified
_VERIFIED: dict = {}        # canonical path -> repo-relative path, once its read function asserted its sha
_VERIFYING: set = set()     # canonical paths a read function is opening, right now, to assert
_READS: dict = {}           # class -> {relative path}: every READ open since the hook was armed
_T11_PROGRESS_DOC: dict = {}
''')
H(H_READS, "the read-never roots join the directory guard",
  "    [_C_TC10_SNAP, _C_LIVE] + [d for d, _ in _C_PROTECT_DIRS]\n",
  "    [_C_TC10_SNAP, _C_LIVE] + list(_C_READ_NEVER) + [d for d, _ in _C_PROTECT_DIRS]\n")
H(H_READS, "classify: the bound snapshot is tc12-snapshot, in scope or out of it",
  '''        return "tc11-snapshot"\n''',
  '''        return ("tc12-snapshot" if c in _C_SNAP_SCOPE or c in _C_SNAP_DIRS
                else "tc12-snapshot-out-of-scope")\n''')
H(H_READS, "classify: the classes of L-D.27 (their judge)",
  "def classify(real: str) -> str:\n",
  r'''def _tc12_class(c: str) -> str | None:
    """The classes L-D.27 adds, on a CANONICAL path that is none of TC10's snapshot,
    the live cache, the bound snapshot or a TC10 record: tc11-snapshot (the OLD one)
    · x-worktree · x-merged · tc11-allow · tc11-unlisted · x-rec · x-rec-unlisted ·
    tc12-quarantine · tc12-record — else None."""
    if _under(c, _C_TC11_OLD):
        return "tc11-snapshot"
    if _under(c, _C_XW):
        return "x-worktree"
    if any(_under(c, d) for d in _C_X_MERGED_DIRS) or any(c.startswith(p) for p in _C_X_MERGED_PREFIX):
        return "x-merged"
    if any(_under(c, d) for d in _C_TC11_OUT):
        return "tc11-allow" if c in _C_TC11_ALLOW else "tc11-unlisted"
    if any(_under(c, d) for d in _C_X_REC):
        return "x-rec" if c in _X_COPIES else "x-rec-unlisted"
    for d in _C_T12:
        if _under(c, d):
            parts = c[len(d):].strip(os.sep).split(os.sep)
            if parts[0].startswith(_QUARANTINE_PREFIX):
                return "tc12-quarantine"
            if not any(p.startswith(_DET_PREFIX) for p in parts):
                return "tc12-record"
    return None


def classify(real: str) -> str:
''')
H(H_READS, "classify: its docstring names the classes",
  r'''    """One word per path, judged on its CANONICAL form: tc10-snapshot ·
    live-cache · tc11-snapshot · tc10-allow · tc10-unlisted · repo ·
    interpreter · os · other."""
''', r'''    """One word per path, judged on its CANONICAL form: tc10-snapshot ·
    live-cache · tc12-snapshot (an in-scope file of the BOUND snapshot, or one
    of its directories) · tc12-snapshot-out-of-scope · tc10-allow ·
    tc10-unlisted · tc11-snapshot (the OLD one) · x-worktree · x-merged ·
    tc11-allow · tc11-unlisted · x-rec · x-rec-unlisted · tc12-quarantine ·
    tc12-record · repo · interpreter · os · other."""
''')
H(H_READS, "classify: L-D.27's classes are judged before `repo`",
  r'''    if any(_under(c, t) for t in _C_TREES):
        return "repo"
''', r'''    extra = _tc12_class(c)
    if extra is not None:
        return extra
    if any(_under(c, t) for t in _C_TREES):
        return "repo"
''')
H(H_READS, "the read judge, the reader's name, the read set's record",
  "def _enforce_hook(event, args):\n",
  r'''def _reader() -> str:
    """The module that is READING: the script run as __main__ (named by its file's
    stem; a spawn worker's is its parent's; a `python -c` has none), or the nearest
    frame of a tierc12_* module other than this shim."""
    f = sys._getframe(1)
    while f is not None:
        g = f.f_globals
        name = str(g.get("__name__"))
        if name in ("__main__", "__mp_main__"):
            return os.path.splitext(os.path.basename(str(g.get("__file__") or "")))[0]
        if name.startswith("tierc12_") and name != __name__:
            return name
        f = f.f_back
    return ""


def _read_rel(real: str, cls: str) -> str:
    """A READ's path as read_set() files it: snapshot-relative for the bound
    snapshot, repo-relative otherwise; forward slashes."""
    if cls == "tc12-snapshot":
        return os.path.relpath(_inode_rewrite(real), _R_SNAP).replace(os.sep, "/")
    return rel_of(real).replace(os.sep, "/")


def _read_judge(event: str, real: str, w: bool, cls: str, via: str) -> None:
    """L-D.27's read judges (hunk 6), after the referee's own: a file of the bound
    snapshot outside the in-scope set; an unlisted TC11 or X record, and ANY listing
    of a directory there; a listed record whose sha its read function has not
    asserted in THIS process; the quarantine, but for its one reader.  Then the
    READ is recorded by class, for read_set()."""
    c = _canon(real)
    listing = event in _READ_EVENTS
    if cls == "tc12-snapshot-out-of-scope":
        _block(event, real, w, cls, f"a path of the bound snapshot outside the {len(_C_SNAP_SCOPE)} "
               f"in-scope files of Stage D's manifest — the ride-along tapes are stale" + via)
    if cls == "tc11-unlisted" or (cls == "tc11-allow" and listing):
        _block(event, real, w, "tc11-unlisted",
               ("a LISTING under research_outputs/tierc11 — no stage lists a TC11 directory" if listing
                else f"not one of the {len(TC11_ALLOW_FILE)} rows of TC11_ALLOW_FILE") + via)
    if cls == "x-rec-unlisted" or (cls == "x-rec" and listing):
        _block(event, real, w, "x-rec-unlisted",
               ("a LISTING under x_rec/ — no stage lists an X directory" if listing
                else "not a `copy` path of X_REC_MANIFEST.json") + via)
    if cls in ("tc11-allow", "x-rec") and c not in _VERIFIED and c not in _VERIFYING:
        fn = "tc11_record" if cls == "tc11-allow" else "x_rec"
        _block(event, real, w, "tc11-unverified" if cls == "tc11-allow" else "x-rec-unverified",
               f"a raw open of a record whose sha E.{fn}() has not asserted in this process — "
               f"open it through E.{fn}(rel)" + via)
    if cls == "tc12-quarantine" and not w:
        who = _reader()
        rel = next(c[len(d):].strip(os.sep).replace(os.sep, "/") for d in _C_T12 if _under(c, d))
        if not (event == "open" and who == _QUARANTINE_READER and _QUARANTINE_FILE_RX.match(rel)):
            _block(event, real, w, cls, f"the quarantine has ONE reader — {_QUARANTINE_READER}, of "
                   f"_det_partial_*/regbooks/<id>/scored.json, read-only — not "
                   f"{who or 'a process with no script'}" + via)
    if (event == "open" and not w and not via and os.path.isfile(real)
            and (cls in _READ_SET_CLASSES or cls == "tc12-quarantine")):
        _READS.setdefault(cls, set()).add(_read_rel(real, cls))


def _enforce_hook(event, args):
''')
H(H_READS, "the hook: every READ-NEVER class of L-D.27, each with its own reason",
  r'''        if cls in ("tc10-snapshot", "live-cache"):
            _block(event, real, w, cls,
                   "the TC10 snapshot and the live cache are READ-NEVER for TC11" + via)
''', r'''        if cls in _READ_NEVER_WHY:
            _block(event, real, w, cls, _READ_NEVER_WHY[cls] + via)
''')
H(H_READS, "the hook: the read judge runs last; a verified TC11 or X read is logged ALLOW",
  '''        if cls == "tc10-allow" and not via:\n''',
  '''        _read_judge(event, real, w, cls, via)\n'''
  '''        if cls in ("tc10-allow", "tc11-allow", "x-rec") and not via:\n''')
H(H_READS, "the lean block prints the read judges and TC11_ALLOW_FILE",
  '''                 f"{IMPORT_TC10_READS[k][1]}")\n''',
  r'''                 f"{IMPORT_TC10_READS[k][1]}")
    L.append(f"{LEAN_TAG} L-D.27 READ JUDGES (hunk 6). READ-NEVER, any open / listing / mutation: "
             f"{' · '.join(sorted(_READ_NEVER_WHY))}. Refused reads: tc12-snapshot-out-of-scope (a path "
             f"of the bound snapshot outside the {len(_C_SNAP_SCOPE)} in-scope files of Stage D's "
             f"manifest) · tc10-unlisted · tc11-unlisted and x-rec-unlisted (a file off its list, and "
             f"ANY listing of a directory there) · tc11-unverified and x-rec-unverified (a raw open "
             f"before tc11_record / x_rec asserted the sha in this process) · tc12-quarantine (one "
             f"reader: {_QUARANTINE_READER}, of _det_partial_*/regbooks/<id>/scored.json).")
    L.append(f"  TC11_ALLOW_FILE ({len(TC11_ALLOW_FILE)} rows under {_T11_REL}/, read by absolute "
             f"main-tree path through tc11_record, the sha asserted against TC11's PROGRESS, logged "
             f"ALLOW): {', '.join(TC11_ALLOW_FILE)}")
    L.append(f"  X records: the `copy` paths of {_X_REC_REL}/{_X_MANIFEST} (its own sha held by "
             f"tierc12_progress.certified), read through x_rec, the sha asserted against the row.")
    L.append(f"  read_set(): every READ open since the hook was armed, by class "
             f"{list(_READ_SET_CLASSES)} — what a stage files as READ_SET.json.")
''')

# ─────────────────────────────────────────────── hunk 7 · FORBIDDEN NAMES, THE RANGE DOOR, THE VA-WALL EXIT CHECK
H(H_FORBID, "FORBIDDEN_MODULE_SUBSTRINGS gains value_area",
  '''                               "tierc10_null")\n''',
  '''                               "tierc10_null", "value_area")\n''')
H(H_FORBID, "NEST_MODULE = the empty string: the range door is CLOSED for every caller",
  'NEST_MODULE = "tierc11_nest"            # the ONLY module the range door opens for\n',
  'NEST_MODULE = ""                        # no caller\'s name can equal it: the range door is CLOSED\n')
H(H_FORBID, "the VA-wall exit check [L-0.22 leg (i-b)], registered after the exit report",
  "sys.addaudithook(_enforce_hook)\natexit.register(_exit_report)\n",
  r'''# THE VA-WALL EXIT CHECK [L-D.26 hunk 7; L-0.22 leg (i-b)].  Nothing here imports, names as
# an identifier or computes anything of the value area: the module names are string constants.
VA_WALL_DOORS = ("tierc12_va", "tierc12_va_trades")
VA_WALL_FIXTURES = ("tierc12_va_fixtures",)
_VA_WALL_MODULE = "analytics.value_area"
_VA_WALL_PROFILE = "analytics.profile"
_VA_WALL_LOGGED: set = set()


def _stem_now() -> str:
    f = getattr(sys.modules.get("__main__"), "__file__", None)
    return os.path.splitext(os.path.basename(str(f)))[0] if f else ""


_STEM_AT_IMPORT = _stem_now()       # the script is running now; its __file__ is gone before atexit runs


def _main_stem() -> str:
    """The stem of the script this process runs — sys.modules["__main__"].__file__ (a
    spawn worker inherits its parent's); the empty stem when there is no such file.  The
    interpreter removes that attribute when a script file finishes, BEFORE the exit
    handlers run, so the stem read when the shim was imported stands in for it then."""
    return _stem_now() or _STEM_AT_IMPORT


def _va_wall_findings() -> list:
    """The modules this process may NOT hold, by its script's stem:
    (W1) a stem that is neither a door nor the doors' fixture, holding the value-area
         module or a door;
    (W2) a stem that is not a door and does not end `_fixtures`, holding the house profile
         (a door is the one non-fixture module that calls it)."""
    stem = _main_stem()
    held = []
    if stem not in VA_WALL_DOORS + VA_WALL_FIXTURES:
        held += [n for n in (_VA_WALL_MODULE,) + VA_WALL_DOORS if n in sys.modules]
    if stem not in VA_WALL_DOORS and not stem.endswith("_fixtures") and _VA_WALL_PROFILE in sys.modules:
        held.append(_VA_WALL_PROFILE)
    return held


def _va_wall_log(names) -> None:
    """One BLOCKED:va-wall row per offending module in the audit log (once each), and its
    line on stderr; the exit report prints the rows and forces the exit."""
    for n in names:
        if n in _VA_WALL_LOGGED:
            continue
        _VA_WALL_LOGGED.add(n)
        _AUDIT.append({"event": "exit", "path": n, "write": False, "class": "BLOCKED:va-wall"})
        try:
            sys.stderr.write(f"TC12-AUDIT BLOCKED:va-wall {n} — held by a process whose script "
                             f"{_main_stem()!r} is no value-area door [L-0.22 (i-b)]\n")
        except Exception:                   # noqa: BLE001 — a closed stream reports nothing
            pass


def _va_wall_exit() -> None:
    """atexit — registered AFTER _exit_report, so it runs BEFORE it: one forced-exit path."""
    _va_wall_log(_va_wall_findings())


sys.addaudithook(_enforce_hook)
atexit.register(_exit_report)
atexit.register(_va_wall_exit)
''')

# ─────────────────────────────────────────────── hunk 8 · ESTATE-MODULE EXEMPTION AND THE BINDING SCAN
H(H_ESTATE, "the exemption's reason: TC12's own modules",
  r'''    analytics/), in name order — except __main__ and TC11's own modules
    (tierc11_*), which hold the guard constants that NAME the TC10 snapshot in
    order to refuse it."""
''', r'''    analytics/), in name order — except __main__ and TC12's own modules
    (tierc12_*), which hold the guard constants that NAME the old snapshots in
    order to refuse them (each is pinned by its own stage record)."""
''')
H(H_ESTATE, "tierc12_* exempt from the estate scan (in place of tierc11_*)",
  '''        if (not f or name == "__main__" or name.startswith("tierc11_")\n''',
  '''        if (not f or name == "__main__" or name.startswith("tierc12_")\n''')
H(H_ESTATE, "the binding scan also flags the TC11 snapshot and TC11's output root",
  '''                       "tierc10-out" if ("research_outputs/tierc10" in s) else None)\n''',
  '''                       "tierc10-out" if ("research_outputs/tierc10" in s) else\n'''
  '''                       "tc11-snapshot" if (TC11_SNAPSHOT_OLD.name in s) else\n'''
  '''                       "tierc11-out" if ("research_outputs/tierc11" in s) else None)\n''')
H(H_ESTATE, "the binding clause names both tiers, and prints every undeclared binding",
  r'''    chk(not und, "no undeclared TC10 binding in the estate's module globals",
        f"{len(rows)} TC10 binding(s), {len(und)} undeclared"
        + (": " + "; ".join(f"{r['name']}={r['value']}" for r in und[:6]) if und else ""))
''', r'''    chk(not und, "no undeclared TC10 or TC11 binding in the estate's module globals",
        f"{len(rows)} TC10 / TC11 binding(s), {len(und)} undeclared"
        + (": " + "; ".join(f"{r['name']}={r['value']}" for r in und) if und else ""))
''')

# ─────────────────────────────────────────────── hunk 9 · TEXT-ONLY (string literals; comments stay the referee's)
H(H_TEXT, "docstring: the post-shim's pin clause names the pin by object and the bound snapshot",
  "  5. ASSERTS (post-shim, HALT on any clause): D.load_pin() == TP.stage_d_pin()\n"
  "     == 1790294" "400000; D.kline_path('BTCUSDT','4h') under tc11_20260925; every\n"
  "     KLINES/FUNDING binding under tc11; TP.substrate() is tc11; no module global\n",
  r'''  5. ASSERTS (post-shim, HALT on any clause): D.load_pin() == TP.stage_d_pin()
     == the pin of record, read by object; D.kline_path('BTCUSDT','4h') under
     the bound snapshot, and every KLINES/FUNDING binding; TP.substrate() names
     it; the clauses P1-P9 of L-D.26 (TC12's own records at their certified
     sha, the lineage re-hashed against its pins); no module global
''')
H(H_TEXT, "declared import read: TC12's manifest",
  '''                          "TP._U12 is re-resolved from TC11's manifest after the windows"),\n''',
  '''                          "TP._U12 is re-resolved from TC12's manifest after the windows"),\n''')
H(H_TEXT, "HALT: the range door is closed for every caller",
  r'''            raise SystemExit(f"HALT: tc10_import({name!r}) from {caller!r} — a range "
                             f"module; only {NEST_MODULE} may import it "
                             f"(allow_range=True) [L-0.3]")
''', r'''            raise SystemExit(f"HALT: tc10_import({name!r}) from {caller!r} — a range or value-area "
                             f"module; the door is CLOSED for every caller: the one name it opens for is '{NEST_MODULE}', "
                             f"the empty string [L-D.26 hunk 7]")
''')
H(H_TEXT, "re-root provenance: the rerun twin lives under tierc12",
  '''    ("TP", "OUT_RERUN", None, _NEW_RERUN, "L-0.3 (rerun twin under tierc11/_det_rerun)"),\n''',
  '''    ("TP", "OUT_RERUN", None, _NEW_RERUN, "L-0.3 (rerun twin under tierc12/_det_rerun)"),\n''')
H(H_TEXT, "left as is: TP.REG_DIR's reason names TC12",
  '''    "TP.REG_DIR": "L-1.4: TP.REG_DIR is left untouched — TC11 never routes through "\n''',
  '''    "TP.REG_DIR": "L-1.4: TP.REG_DIR is left untouched — TC12 never routes through "\n''')
H(H_TEXT, "left as is: the spend filter's reason names TC12",
  '''                             "grep skips); not an output root, never written; TC11 never "\n''',
  '''                             "grep skips); not an output root, never written; TC12 never "\n''')
H(H_TEXT, "post-shim label: bindings under the bound snapshot",
  '''    chk(not stray, "every KLINES/FUNDING binding under tc11_20260925",\n''',
  '''    chk(not stray, "every KLINES/FUNDING binding under the bound snapshot",\n''')
H(H_TEXT, "post-shim label: TC12's Stage D manifest",
  '''        "panels == TC11 Stage D manifest (D.panel())",\n''',
  '''        "panels == TC12 Stage D manifest (D.panel())",\n''')
H(H_TEXT, "post-shim label: the TC12 stems",
  '''        "the TC11 stems equal TC10's (copies taken at import stay valid)",\n''',
  '''        "the TC12 stems equal TC10's (copies taken at import stay valid)",\n''')
H(H_TEXT, "post-shim HALT",
  '''        raise SystemExit("HALT: POST-SHIM [L-0.3] — " + " | ".join(bad))\n''',
  '''        raise SystemExit("HALT: POST-SHIM [L-D.26] — " + " | ".join(bad))\n''')
H(H_TEXT, "audit: TC12-AUDIT",
  '''    raise AuditHalt(f"TC11-AUDIT[{cls}]: {event} {_show_path(real)} — {why} [L-0.3]")\n''',
  '''    raise AuditHalt(f"TC12-AUDIT[{cls}]: {event} {_show_path(real)} — {why} [L-D.27]")\n''')
H(H_TEXT, "audit: WRITE-NEVER for TC12",
  '''                _block(event, real, True, pw, "WRITE-NEVER for TC11" + via)\n''',
  '''                _block(event, real, True, pw, "WRITE-NEVER for TC12" + via)\n''')
H(H_TEXT, "exit report: TC12-AUDIT",
  '''    out = [f"TC11-AUDIT exit report: ALLOW {n_allow} · BLOCKED {len(blocked)}"\n''',
  '''    out = [f"TC12-AUDIT exit report: ALLOW {n_allow} · BLOCKED {len(blocked)}"\n''')
H(H_TEXT, "exit report: the forced exit",
  r'''        out.append(f"TC11-AUDIT: {len(blocked)} BLOCKED attempt(s) in this process — exit "
                   f"forced to {AUDIT_EXIT_CODE} [L-0.3]")
''', r'''        out.append(f"TC12-AUDIT: {len(blocked)} BLOCKED attempt(s) in this process — exit "
                   f"forced to {AUDIT_EXIT_CODE} [L-D.27]")
''')
H(H_TEXT, "lean: the shim's header",
  '''    L = [f"{LEAN_TAG} L-0.3 TC11 RANGE-FREE SHIM · substrate {SNAPSHOT.name} · pin {PIN_ISO} "\n''',
  '''    L = [f"{LEAN_TAG} L-D.25 TC12 ENV SHIM (TC11's range-free shim, vendored by ten declared hunks) · substrate {SNAPSHOT.name} · pin {PIN_ISO} "\n''')
H(H_TEXT, "lean: imports",
  '''    L.append(f"{LEAN_TAG} L-0.3 IMPORTS — tierc2_baseline FIRST under the TC11 env; every "\n''',
  '''    L.append(f"{LEAN_TAG} L-0.3 IMPORTS — tierc2_baseline FIRST under the TC12 env; every "\n''')
H(H_TEXT, "lean: TC12's registry pin",
  r'''    L.append("      TC11's registry pin is research_outputs/tierc11/registrations/"
             "REGISTRY_PIN.json (another format), read only by tierc11_score [L-1.4]; a BK/LN "
''', r'''    L.append("      TC12's registry pin is research_outputs/tierc12/registrations/"
             "REGISTRY_PIN.json (another format), read only by TC12's own scorer; a BK/LN "
''')
H(H_TEXT, "lean: defaults",
  '''    L.append(f"{LEAN_TAG} L-0.3 DEFAULTS BOUND AT DEF TIME ARE NOT RE-ROOTED: every TC11 "\n''',
  '''    L.append(f"{LEAN_TAG} L-0.3 DEFAULTS BOUND AT DEF TIME ARE NOT RE-ROOTED: every TC12 "\n''')
H(H_TEXT, "lean: the hand-off paragraph says the range door is closed for every caller",
  r'''    L.append(f"{LEAN_TAG} L-0.3 HANDOFF TO {NEST_MODULE} — two post-shim clauses of L-0.3 are "
             f"about the census module, which this range-free shim never imports. "
             f"{NEST_MODULE} MUST assert both right after its C.* / stamps.* re-roots, and "
             f"its fixture MUST plant a skipped C.STAGE_D re-root that turns (1) RED:")
''', r'''    L.append(f"{LEAN_TAG} L-D.26 THE RANGE DOOR IS CLOSED FOR EVERY CALLER: NEST_MODULE is '{NEST_MODULE}', the empty string — "
             f"no caller's name can equal it, and no TC12 module imports the range machine or the census. The slot '"
             f"{NEST_MODULE}' therefore has no heir for the two census clauses TC11 handed to its nest module; "
             f"they are printed as TC11 stated them, and nothing in TC12 asserts them:")
''')
H(H_TEXT, "lean: the range door opens for no caller",
  r'''    L.append(f"  The range door tc10_import(name, allow_range=True) opens ONLY for a caller "
             f"that is {NEST_MODULE}; any other caller HALTs.")
''', r'''    L.append(f"  The range door tc10_import(name, allow_range=True) opens for NO caller: the one name it "
             f"would open for is '{NEST_MODULE}'; every caller HALTs.")
''')
H(H_TEXT, "lean: the era",
  '''             f"not used for TC11 era gating.")\n''',
  '''             f"not used for TC12 era gating.")\n''')
H(H_TEXT, "lean: the tolls (TC12's file)",
  '''    L.append(f"{LEAN_TAG} L-1.1/L-1.2 TOLLS (research_outputs/tierc11/data/fee_schedule.json): "\n''',
  '''    L.append(f"{LEAN_TAG} L-D.26 TOLLS (research_outputs/tierc12/data/fee_schedule.json): "\n''')
H(H_TEXT, "lean: the maker rate is the venue pin",
  '''             f"maker {sorted({f['maker_bps_side'] for f in fz.values()})} bps/side ASSUMPTION; "\n''',
  '''             f"maker {sorted({f['maker_bps_side'] for f in fz.values()})} bps/side, the venue pin (its kind is in the file); "\n''')

# ─────────────────────────────────────────────── hunk 10 · API
H(H_API, "ticks(), the two verified readers, the look-back cut — defined before the post-shim uses them",
  "_FEES: dict = {}\n",
  r'''_TICKS: dict = {}


def ticks() -> dict:
    """{stem: price_tick STRING} from research_outputs/tierc12/data/CONTRACT_SPECS.json
    (Stage D's sealed capture, certified by TC12-D; the post-shim holds its sha) — the
    strings as the venue published them, never a float [L-D.23].  A copy."""
    if not _TICKS:
        raw = json.loads((OUT / "data" / "CONTRACT_SPECS.json").read_text(encoding="utf-8"))
        got = {a["stem"]: a["price_tick"] for a in raw["assets"]}
        odd = sorted(s for s, t in got.items() if not _tick_ok(t))
        if odd:
            raise SystemExit(f"HALT: CONTRACT_SPECS.json: the price_tick of {odd} is not a string "
                             f"holding a finite Decimal > 0 [L-D.26 P5]")
        _TICKS.update(got)
    return dict(_TICKS)


def _assert_bytes(path: Path, accepted, what: str) -> bytes:
    """THE VERIFYING OPEN of a read function [L-D.27]: the file's bytes, read while its
    canonical path is marked as being verified (the one open of an unverified record
    the hook lets through), held to one of the `accepted` sha256 values.  HALTS IF the
    file is not on file or hashes to none of them.  On success the path is VERIFIED for
    this process, and every later open of it passes the hook."""
    real = _real(path)
    c = _canon(real)
    shown = rel_of(real).replace(os.sep, "/")
    _VERIFYING.add(c)
    try:
        if not os.path.isfile(real):
            raise SystemExit(f"HALT: {what}: {shown} is not on file")
        raw = Path(real).read_bytes()
    finally:
        _VERIFYING.discard(c)
    got = hashlib.sha256(raw).hexdigest()
    if got not in accepted:
        raise SystemExit(f"HALT: {what}: {shown} hashes to {got}, not the certified "
                         f"{' or '.join(accepted)} — a moved byte; nothing is read from it")
    _VERIFIED[c] = shown
    return raw


def _tc11_progress() -> dict:
    """TC11's PROGRESS.json, VERIFIED: accepted at the sha TC12's R0 census recorded for
    it (progress/TC12-R0.json, frozen_estate_shas_at_r0), or at the value
    close/TC11_STAMP_MAP.json names for it once that map reads `applied: true` [L-0.24]."""
    if not _T11_PROGRESS_DOC:
        rel = _T11_REL + "/" + _T11_PROGRESS
        r0 = _json_record(OUT / "progress" / (_R0_RECORD + ".json"),
                          "TC12's R0 census holds the sha TC11's PROGRESS is read at")
        accepted = [r0[_R0_KEY][rel]["sha256"]]
        stamp = OUT / _STAMP_MAP
        if stamp.is_file():
            doc = json.loads(stamp.read_text(encoding="utf-8"))
            if doc.get("applied") is True:
                accepted += [m["sha256_after"] for m in doc.get("moved", []) if m.get("path") == rel]
        raw = _assert_bytes(TC11_OUT / _T11_PROGRESS, accepted,
                            "TC11's PROGRESS (TC12's R0 census, or the applied stamp map)")
        _T11_PROGRESS_DOC.update(json.loads(raw))
    return _T11_PROGRESS_DOC


def tc11_record(rel: str) -> Path:
    """The ABSOLUTE MAIN-TREE path of a TC11 record on TC11_ALLOW_FILE [L-D.27], returned
    only AFTER its bytes were asserted, with this function's own open, to hash to the
    sha TC11's PROGRESS certifies for it (the last stage naming it; PROGRESS itself
    through _tc11_progress).  `rel` is relative to research_outputs/tierc11/ (the
    repo-relative spelling is accepted).  HALTS on a path that is not a row, on a row no
    stage certifies, on a moved byte.  Asserted once per process; every later open of
    the path then passes the hook and is logged ALLOW."""
    rel = str(rel).replace(os.sep, "/")
    if rel.startswith(_T11_REL + "/"):
        rel = rel[len(_T11_REL) + 1:]
    if rel not in TC11_ALLOW_FILE:
        raise SystemExit(f"HALT: tc11_record({rel!r}): not a row of TC11_ALLOW_FILE — a row is added "
                         f"only by a dated amendment [L-D.27]")
    path = TC11_OUT / rel
    if _canon(_real(path)) in _VERIFIED:
        return path
    stages = _tc11_progress()["stages"]
    if rel == _T11_PROGRESS:
        return path
    key = _T11_REL + "/" + rel
    shas = [s["artifact_shas"][key]["sha256"] for s in stages if key in s.get("artifact_shas", {})]
    if not shas:
        raise SystemExit(f"HALT: tc11_record({rel!r}): no stage of TC11's PROGRESS certifies {key}")
    _assert_bytes(path, shas[len(shas) - 1:], f"tc11_record({rel!r}): TC11's PROGRESS")
    return path


def _x_manifest() -> dict:
    """{copy path: row} of x_rec/X_REC_MANIFEST.json, VERIFIED: its own sha against
    tierc12_progress.certified — the LAST record naming it, never TC12-R0 by name
    [O-25]."""
    if not _X_ROWS:
        rel = _X_REC_REL + "/" + _X_MANIFEST
        c = PG.certified(rel, ROOT)
        raw = _assert_bytes(X_REC / _X_MANIFEST, [c["sha256"]],
                            "x_rec's manifest (tierc12_progress.certified)")
        rows = {f["copy"]: f for f in json.loads(raw)["files"]}
        for t in _C_TREES:
            for cp in rows:
                _X_COPIES[os.path.join(t, *_cf(cp).split("/"))] = cp
        _X_ROWS.update(rows)
    return _X_ROWS


def x_rec(rel: str) -> Path:
    """The ABSOLUTE MAIN-TREE path of an X record under x_rec/ [L-D.27; O-4], returned
    only AFTER its bytes were asserted, with this function's own open, to hash to its
    X_REC_MANIFEST.json row (the manifest's own sha first, against
    tierc12_progress.certified).  `rel` is relative to x_rec/ — `tierc11x/…`,
    `scripts/…`, `queue/…` (the spellings `x_rec/…` and the manifest's repo-relative
    `copy` path are accepted).  HALTS on a path that is not a `copy` path, on a moved
    byte.  Asserted once per process."""
    rel = str(rel).replace(os.sep, "/")
    for head in (_X_REC_REL + "/", "x_rec/"):
        if rel.startswith(head):
            rel = rel[len(head):]
    path = X_REC / rel
    rows = _x_manifest()
    if rel == _X_MANIFEST or _canon(_real(path)) in _VERIFIED:
        return path
    row = rows.get(_X_REC_REL + "/" + rel)
    if row is None:
        raise SystemExit(f"HALT: x_rec({rel!r}): not a `copy` path of {_X_REC_REL}/{_X_MANIFEST} [O-4]")
    _assert_bytes(path, [row["sha256"]], f"x_rec({rel!r}): its X_REC_MANIFEST.json row")
    return path


def verified_reads() -> list:
    """The repo-relative paths tc11_record / x_rec asserted in THIS process, sorted."""
    return sorted(_VERIFIED.values())


def lineage_shas() -> dict:
    """{repo-relative path: sha256} of the lineage modules loaded when the shim was
    imported, as the post-shim's clause P6 re-hashed them against env/LINEAGE_PINS.json."""
    return dict(sorted(_LINEAGE.items()))


def _cut_ok(fn: str, cut_ms) -> None:
    """A look-back instant is an int at or before the pin; anything else HALTs."""
    if type(cut_ms) is not int or cut_ms > PIN_MS:
        raise SystemExit(f"HALT: {fn}: cut {cut_ms!r} is not an int at or before the pin {PIN_MS} [L-D.28]")


def load_asof_at(stem: str, iv: str, cut_ms: int):
    """THE LOOK-BACK CUT [L-D.28]: the rows of the bound file whose bar is CLOSED at
    `cut_ms` — open_time + STEP_MS[iv] <= cut_ms — ascending, read through pandas on a
    path string into FRESH arrays (never a symbol-keyed memo).  ANY instant at or
    before the pin is admitted: there is no 4h-modulus clause, and an off-grid instant
    such as ERA_CUT_MS cuts each lens at its last bar closed at or before it.  At
    PIN_MS it is D.load_asof(stem, iv); at TC11_PIN_MS it is TC11's tape.  HALTS unless
    cut_ms is an int <= PIN_MS, and on a missing file."""
    _cut_ok("load_asof_at", cut_ms)
    p = D.kline_path(stem, iv)
    if not p.exists():
        raise SystemExit(f"HALT: missing {p}")
    d = D.pd.read_parquet(str(p)).sort_values("open_time")
    return d[d["open_time"] + D.STEP_MS[iv] <= cut_ms].reset_index(drop=True)


def load_funding_asof_at(stem: str, cut_ms: int):
    """The funding twin of the look-back cut: the prints whose FLOOR HOUR is <= cut_ms,
    with funding_hour_ms — never a cut on the raw stamp, which jitters past its hour.
    HALTS unless cut_ms is an int <= PIN_MS, on a missing file, and on a stamp that
    belongs to no hour."""
    _cut_ok("load_funding_asof_at", cut_ms)
    p = D.funding_path(stem)
    if not p.exists():
        raise SystemExit(f"HALT: missing {p} — a panel asset without funding is a HALT, not zero cost")
    d = D.pd.read_parquet(str(p)).sort_values("funding_time").reset_index(drop=True)
    d = D.with_funding_hour(d, p.name)
    return d[d["funding_hour_ms"] <= cut_ms].reset_index(drop=True)


_FEES: dict = {}
''')
H(H_API, "read_set(); the probe and the substrate re-hash this stage files; the entry point",
  '''__all__ = ["TP", "T9", "T8", "T7", "T6", "T5", "TB", "D", "BK", "LN", "R2", "R3", "LAB",\n''',
  r'''def read_set() -> dict:
    """{class: sorted paths} — every READ open since the hook was armed whose class is
    one of tc12-snapshot, tc10-allow, tc11-allow, x-rec, tc12-record (a path under
    research_outputs/tierc12/ outside x_rec/ and outside any _det_* segment); paths are
    repo-relative, snapshot-relative for the snapshot [L-D.27; CANON-28].  The scorer's
    reads of the quarantine, when it made any, are filed apart under tc12-quarantine.
    A stage files it as READ_SET.json; a spawn worker returns it with its result.
    IT ALSO EVALUATES THE VA-WALL PREDICATE (a pool does not read a worker's exit
    code): a violation is logged BLOCKED:va-wall and raises AuditHalt."""
    held = _va_wall_findings()
    if held:
        _va_wall_log(held)
        raise AuditHalt(f"TC12-AUDIT[va-wall]: BLOCKED:va-wall {', '.join(held)} — held by a process "
                        f"whose script {_main_stem()!r} is no value-area door [L-0.22 (i-b)]")
    out = {k: sorted(_READS.get(k, ())) for k in _READ_SET_CLASSES}
    if _READS.get("tc12-quarantine"):
        out["tc12-quarantine"] = sorted(_READS["tc12-quarantine"])
    return out


def probe_text() -> str:
    """THE PROBE the lean block is filed with (env/LEAN_BLOCK.txt; F-ENV-DET): what the
    armed shim answers on the bound tape.  Deterministic — no clock, no temp path — and
    NO BOOK IS RIDDEN: it resolves corridors and cuts frames, it trades nothing."""
    L = ["PROBE · TIER-C12 ENV SHIM (deterministic; no book is ridden at this record)"]
    pin = D.load_pin()
    L.append(f"D.load_pin: close_ms {pin['as_of_last_closed_4h_close_ms']} "
             f"({pin['as_of_last_closed_4h']}) · TP.stage_d_pin {TP.stage_d_pin()} · E.PIN_MS {PIN_MS}")
    L.append(f"look-back pins: E.TC11_PIN_MS {TC11_PIN_MS} ({TC11_PIN_ISO}) · E.TC10_PIN_MS "
             f"{TC10_PIN_MS} · E.ERA_CUT_MS {ERA_CUT_MS} ({ERA_CUT_ISO})")
    for what, back in (("the pin", None), ("TC11's pin (the look-back)", TC11_PIN_ISO)):
        lo, hi, meta = TP.corridor_n(CLASSIC5, pin_close_iso=back)
        L.append(f"TP.corridor_n(CLASSIC5) to {what}: {TP.iso(lo)} -> {TP.iso(hi + 1)} · binding "
                 f"{meta['binding_edge_assets']} · substrate {meta['substrate']} · stage_d_as_of_pin "
                 f"{meta['stage_d_as_of_pin']}")
    for s in CLASSIC5:
        L.append(f"  {s}: n_4h {meta['per_asset_n_4h'][s]} · first {meta['per_asset_first_4h'][s]} · "
                 f"last open {meta['per_asset_last_4h_open'][s]} · floor {meta['per_asset_floor_4h'][s]}")
    home = CLASSIC5[0]
    for lens in LENS_MS:
        row = []
        for what, d in (("D.load_asof", D.load_asof(home, lens)),
                        ("load_asof_at(TC11_PIN_MS)", load_asof_at(home, lens, TC11_PIN_MS)),
                        ("load_asof_at(ERA_CUT_MS)", load_asof_at(home, lens, ERA_CUT_MS))):
            last = int(d["open_time"].iloc[len(d) - 1]) + LENS_MS[lens]
            row.append(f"{what} {len(d)} rows, last close {TP.iso(last)}")
        L.append(f"{home} {lens:>3}: " + " · ".join(row))
    fu = load_funding_asof_at(home, TC11_PIN_MS)
    L.append(f"{home} funding: load_funding_asof_at(TC11_PIN_MS) {len(fu)} prints, last hour "
             f"{TP.iso(int(fu['funding_hour_ms'].iloc[len(fu) - 1]))}")
    fz, tk = fees(), ticks()
    for s in PANEL17:
        f = fz[s]
        L.append(f"  {s}: tick {tk[s]} · taker {f['taker_bps_side']}/side ({f['taker_round_trip_bps']} rt) · "
                 f"maker {f['maker_bps_side']}/side ({f['maker_round_trip_bps']} rt; {f['maker_kind']}; "
                 f"{f['venue']}) · slippage tier {f['slippage_tier']} {f['slippage_bps_side']}/side")
    for ms in (ERA_CUT_MS, ERA_CUT_MS + 1, TC11_PIN_MS, PIN_MS):
        L.append(f"  era_of(close {ms} = {TP.iso(ms)}{f' +{ms % 1000} ms' if ms % 1000 else ''}) = {era_of(ms)}")
    L.append(f"E.LENS_MS {LENS_MS}")
    L.append(f"E.UNSEEN12 {list(UNSEEN12)}")
    L.append(f"E.PANEL17 {list(PANEL17)}")
    L.append(f"E.SEED {SEED} · E.SEED_SENS {SEED_SENS} · E.N_BOOT {N_BOOT} · E.OUT "
             f"{os.path.relpath(OUT, ROOT)}")
    L.append(f"E.lineage_shas(): {len(_LINEAGE)} lineage modules loaded, each re-hashed equal to its "
             f"row of env/LINEAGE_PINS.json")
    L.append(f"E.verified_reads(): {verified_reads()}")
    for k, v in read_set().items():
        L.append(f"E.read_set()[{k!r}]: {v}")
    return "\n".join(L) + "\n"


def substrate_verify() -> dict:
    """env/SUBSTRATE_VERIFY.json [L-D.30]: every in-scope file of the bound snapshot
    re-hashed, bytes and sha256, against Stage D's manifest.  HALTS on any mismatch."""
    man = json.loads((OUT / "data" / "STAGE_D_MANIFEST.json").read_text(encoding="utf-8"))
    rows = []
    for f in man["files"]:
        sha, n = _sha256_file(SNAPSHOT / f["path"])
        rows.append({"path": f["path"], "bytes": n, "sha256": sha, "manifest_bytes": f["bytes"],
                     "manifest_sha256": f["sha256"],
                     "match": (sha, n) == (f["sha256"], f["bytes"])})
    bad = [r["path"] for r in rows if not r["match"]]
    if bad:
        raise SystemExit(f"HALT: {len(bad)} in-scope snapshot file(s) do not re-hash to Stage D's "
                         f"manifest, e.g. {bad[0]} — the bound snapshot moved")
    return {"tier": "TIER-C12", "stage": "TC12-ENV", "reading": "L-D.30",
            "snapshot": SNAPSHOT.name, "as_of_last_closed_4h": PIN_ISO,
            "as_of_last_closed_4h_close_ms": PIN_MS,
            "manifest": {"path": _T12_REL + "/data/STAGE_D_MANIFEST.json",
                         "certified_by": _STAGE_D_RECORD},
            "law": "every in-scope file of the bound snapshot (the manifest's files[]), re-hashed by an "
                   "armed process: bytes and sha256 equal to Stage D's manifest row; any mismatch HALTs; "
                   "a file outside this set is READ-NEVER under the hook (tc12-snapshot-out-of-scope)",
            "n_files": len(rows), "n_matched": len(rows) - len(bad), "all_match": not bad,
            "files": rows}


def _file_once(path: Path, body: bytes) -> str:
    """A record of this stage, written once: identical bytes are left alone, other
    bytes HALT."""
    if path.exists():
        if path.read_bytes() != body:
            raise SystemExit(f"HALT: {path.name} is on file with other bytes — refusing to overwrite {path}")
        return "on file, identical — nothing written"
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(body)
    os.replace(tmp, path)
    return "written"


def _main(argv) -> int:
    """(no flag) the lean block · --probe the lean block + the probe · --file [--out=DIR]
    env/LEAN_BLOCK.txt (the --probe text) and env/SUBSTRATE_VERIFY.json."""
    flags = [a for a in argv if not a.startswith("--out=")]
    outs = [a.split("=", 1)[1] for a in argv if a.startswith("--out=")]
    if not flags and not outs:
        sys.stdout.write(lean_block())
    elif flags == ["--probe"] and not outs:
        sys.stdout.write(lean_block() + probe_text())
    elif flags == ["--file"] and len(outs) <= 1:
        out = Path(outs[0]).resolve() if outs else OUT / "env"
        text = lean_block() + probe_text()
        doc = json.dumps(substrate_verify(), indent=1, sort_keys=True, ensure_ascii=False) + "\n"
        for name, body in (("LEAN_BLOCK.txt", text), ("SUBSTRATE_VERIFY.json", doc)):
            print(f"{name}: {_file_once(out / name, body.encode('utf-8'))}")
    else:
        raise SystemExit("HALT: tierc12_env.py takes no flag, or --probe, or --file [--out=DIR]")
    return 0


__all__ = ["TP", "T9", "T8", "T7", "T6", "T5", "TB", "D", "BK", "LN", "R2", "R3", "LAB",
''')
H(H_API, "__all__ gains the TC12 names",
  '''           "FORBIDDEN_MODULE_SUBSTRINGS"]\n''',
  r'''           "FORBIDDEN_MODULE_SUBSTRINGS"]
__all__ += ["ticks", "load_asof_at", "load_funding_asof_at", "tc11_record", "x_rec", "lineage_shas",
            "verified_reads", "read_set", "PIN_ISO", "TC10_PIN_MS", "TC11_PIN_MS", "TC11_PIN_ISO",
            "TC11_OUT", "X_REC", "X_WORKTREE", "TC11_ALLOW_FILE", "VA_WALL_DOORS", "VA_WALL_FIXTURES"]
''')
H(H_API, "the entry point: the lean block, the probe, the two records of this stage",
  '''if __name__ == "__main__":\n    sys.stdout.write(lean_block())\n''',
  '''if __name__ == "__main__":\n    sys.exit(_main(sys.argv[1:]))\n''')

# ═══════════════════════════════════════════════ 2c · F-VENDOR ON THE BUILT SHIM [L-D.25, the second block]
_STRING_TOKENS = (tokenize.STRING, getattr(tokenize, "FSTRING_MIDDLE", tokenize.STRING))


def _string_residue(text: str) -> str:
    """`text` with every string-literal token (tokenize: STRING / FSTRING_MIDDLE) cut out — what
    a text-only hunk may NOT change: code, comments, layout."""
    starts, off = [0], 0
    for ln in text.splitlines(keepends=True):
        off += len(ln)
        starts.append(off)
    out, at = [], 0
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type in _STRING_TOKENS:
            a = starts[tok.start[0] - 1] + tok.start[1]
            b = starts[tok.end[0] - 1] + tok.end[1]
            out.append(text[at:a])
            at = b
    out.append(text[at:])
    return "".join(out)


def _blanked_ast(text: str) -> str:
    """`ast.dump` of the module with every string constant blanked."""
    tree = ast.parse(text)
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            n.value = ""
    return ast.dump(tree)


def text_only_findings(text: str, hunks=None) -> list:
    """THE TEXT-ONLY HUNK'S LAW on the built text [L-D.25; L-D.26 hunk 9].  Each of its entries is
    reverted ALONE and the two texts compared: HUNK-TEXT-ONLY the entry changes a character outside
    a string-literal token (the texts with their STRING / FSTRING_MIDDLE tokens cut out differ) ·
    HUNK-TEXT-AST it changes the module's AST with every string constant blanked (a `str` literal
    turned `bytes` is tokenize-clean; this is the clause that sees it).  [] is GREEN."""
    hunks = ENV_HUNKS if hunks is None else hunks
    mine = [(i, h) for i, h in enumerate(hunks) if h[0] == text_only_hunk()]
    try:
        base = (_string_residue(text), _blanked_ast(text))
    except (SyntaxError, tokenize.TokenError) as e:
        return [f"HUNK-TEXT-AST: the built text does not parse ({type(e).__name__})"] if mine else []
    out = []
    for i, (no, what, old, new) in mine:
        if text.count(new) != 1:
            out.append(f"HUNK-TEXT-ONLY ENV_HUNKS[{i}] hunk {no} ({what}): its `new` stands "
                       f"{text.count(new)}x in the built text — the entry cannot be judged")
            continue
        alt = text.replace(new, old, 1)
        try:
            got = (_string_residue(alt), _blanked_ast(alt))
        except (SyntaxError, tokenize.TokenError) as e:
            out.append(f"HUNK-TEXT-AST ENV_HUNKS[{i}] hunk {no} ({what}): the text with the entry reverted "
                       f"does not parse ({type(e).__name__})")
            continue
        if got[0] != base[0]:
            out.append(f"HUNK-TEXT-ONLY ENV_HUNKS[{i}] hunk {no} ({what}): changes a character OUTSIDE a "
                       f"string-literal token — a code, comment or layout edit declared text-only")
        elif got[1] != base[1]:
            out.append(f"HUNK-TEXT-AST ENV_HUNKS[{i}] hunk {no} ({what}): the module's AST with every string "
                       f"constant blanked differs — a CODE edit declared text-only")
    return out


def vendor_findings(env_text: str, referee: bytes, hunks=None) -> list:
    """F-VENDOR's claim on a shim text [L-D.25]: HUNK-NUMBER a hunk number that is not declared ·
    HUNK-UNUSED a declared number unused · HUNK-REVERT `env_text` with the hunks reverted in
    reverse order (each `new` exactly once at its step) is not the referee BYTE FOR BYTE — an
    undeclared edit, inside a hunk's span or outside every one · HUNK-TEXT-ONLY / HUNK-TEXT-AST
    the text-only hunk's law.  That the referee IS the referee is `referee_findings`.  [] is GREEN."""
    hunks = ENV_HUNKS if hunks is None else hunks
    out = []
    odd = sorted({str(h[0]) for h in hunks if type(h[0]) is not int or h[0] not in hunk_numbers()})
    if odd:
        out.append(f"HUNK-NUMBER: the table holds hunk number(s) {odd} outside the {len(HUNK_NAMES)} declared "
                   f"[L-D.26]")
    unused = sorted(set(hunk_numbers()) - {h[0] for h in hunks})
    if unused:
        out.append(f"HUNK-UNUSED: hunk(s) {unused} of L-D.26 are declared and unused")
    try:
        back = revert_env_text(env_text, hunks)
    except ValueError as e:
        return out + [f"HUNK-REVERT: {e}"]
    if back.encode("utf-8") != referee:
        a, b = back.splitlines(), referee.decode("utf-8", "replace").splitlines()
        k = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        out.append(f"HUNK-REVERT: an UNDECLARED edit — the shim with the hunks reverted is not the referee "
                   f"byte for byte; first at referee line {k + 1}")
    return out + text_only_findings(env_text, hunks)


def built_findings(root=ROOT) -> list:
    """What keeps scripts/tierc12_env.py from being the built text: VENDOR-BUILT the file is absent,
    or is not `build_env_text(referee)` byte for byte; then `vendor_findings` on its text."""
    root = Path(root)
    p, referee = root / ENV_REL, (root / REFEREE_REL).read_bytes()
    if not p.is_file():
        return [f"VENDOR-BUILT {ENV_REL}: not on file — run --build-env"]
    raw = p.read_bytes()
    out = []
    if raw != build_env_text(referee.decode("utf-8")).encode("utf-8"):
        out.append(f"VENDOR-BUILT {ENV_REL}: not the referee + ENV_HUNKS byte for byte — a hand edit, or a "
                   f"table that moved after the build")
    return out + vendor_findings(raw.decode("utf-8"), referee)


# ═══════════════════════════════════════════════ 3 · THE LINEAGE PINS [L-D.29]
def _call_name(call: ast.Call) -> str:
    f = call.func
    return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")


def _const_str(node):
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def walk_roots(shim_text: str) -> list:
    """The lineage modules a shim text imports, in its order: every module-level
    `with _window(<name>, …): import <name> as <ALIAS>` of its import section.  Read by AST — the
    text is never imported.  HALTS IF a window's label is not the one module it imports, or there
    is no window."""
    roots = []
    for node in ast.parse(shim_text).body:
        if not isinstance(node, ast.With):
            continue
        calls = [i.context_expr for i in node.items
                 if isinstance(i.context_expr, ast.Call) and _call_name(i.context_expr) == WINDOW_FN]
        if not calls:
            continue
        label = _const_str(calls[0].args[0]) if calls[0].args else None
        names = [a.name for b in node.body if isinstance(b, ast.Import) for a in b.names]
        if label is None or names != [label]:
            halt(f"the import window labelled {label!r} imports {names} — not the one module it names")
        roots.append(label)
    if not roots:
        halt("the shim text holds no import window: its lineage roots cannot be read")
    return roots


def module_file(name: str, root=ROOT):
    """The repo file a module name resolves to (scripts/ first, then the repo root), or None
    (stdlib, third-party, absent)."""
    if not MOD_RX.fullmatch(name or ""):
        return None
    rel = name.replace(".", "/")
    for base in (Path(root) / "scripts", Path(root)):
        for p in (base / f"{rel}.py", base / rel / "__init__.py"):
            if p.is_file():
                return p
    return None


def walk_imports(tree) -> list:
    """Every module name a source can import by statement: Import / ImportFrom nodes ANYWHERE
    (function bodies included), each from-import also as module.name, plus a constant first
    argument of an import call."""
    out = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            out += [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom):
            mod = "." * n.level + (n.module or "")
            out.append(mod)
            out += [f"{mod}.{a.name}" if n.module else f"{mod}{a.name}" for a in n.names]
        elif isinstance(n, ast.Call) and _call_name(n) in DYN_FUNCS and n.args \
                and _const_str(n.args[0]) is not None:
            out.append(n.args[0].value)
    return out


def dyn_targets(tree, root=ROOT) -> list:
    """The repo modules a NAME-HELD import call can name: the string constants of its enclosing
    function, and of the module-level literals that function names, that resolve to a repo module."""
    lits = {t.id: n.value for n in tree.body if isinstance(n, ast.Assign)
            for t in n.targets if isinstance(t, ast.Name)}
    funcs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    out = []
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and _call_name(n) in DYN_FUNCS):
            continue
        if n.args and _const_str(n.args[0]) is not None:
            continue
        enc = [g for g in funcs if g.lineno <= n.lineno <= (g.end_lineno or g.lineno)]
        scope = min(enc, key=lambda g: (g.end_lineno or g.lineno) - g.lineno) if enc else tree
        strings = {c.value for c in ast.walk(scope) if _const_str(c) is not None}
        for nm in ast.walk(scope):
            if isinstance(nm, ast.Name) and nm.id in lits:
                strings |= {c.value for c in ast.walk(lits[nm.id]) if _const_str(c) is not None}
        out += sorted(s for s in strings if module_file(s, root) is not None)
    return out


def repo_candidates(x: str, root=ROOT) -> list:
    """The repo modules an import of `x` executes: the longest dotted prefix that resolves to a repo
    file, and each parent package of it that does."""
    parts = x.split(".")
    for k in reversed(range(1, len(parts) + 1)):
        if module_file(".".join(parts[:k]), root) is not None:
            return [".".join(parts[:j]) for j in range(1, k + 1)
                    if module_file(".".join(parts[:j]), root) is not None]
    return []


def lineage_closure(roots, root=ROOT) -> dict:
    """{module name: repo-relative path} — the STATIC repo import closure of `roots`.  The walk does
    not stop at the TC10 layer and does not skip the range machine (a superset law)."""
    root = Path(root)
    queue, seen = list(roots), {}
    while queue:
        x = queue.pop(0)
        for c in repo_candidates(x, root):
            if c in seen:
                continue
            p = module_file(c, root)
            seen[c] = p.relative_to(root).as_posix()
            tree = ast.parse(p.read_text(encoding="utf-8"))
            queue += walk_imports(tree) + dyn_targets(tree, root)
    missing = [r for r in roots if r not in seen]
    if missing:
        halt(f"lineage root(s) {missing} resolve to no repo file")
    return dict(sorted(seen.items()))


def x_path_modules(root=ROOT) -> dict:
    """X's filed record of the ride path, verified and compared: BOOK_SPECS.json at its
    X_REC_MANIFEST.json row (the manifest at the sha `certified()` returns), every main-tree key
    re-hashed in the main tree NOW, X's own scripts held to their x_rec/scripts/ copies.  The
    manifest's own sha is asserted and NOT filed: a later record may lawfully re-record that file
    (L-0.4), and this record is write-once."""
    root, main = Path(root), main_tree(root)
    rows = {f["copy"]: f for f in json.loads(PG.read_certified(X_MANIFEST_REL, root))["files"]}
    raw = (main / X_SPECS_REL).read_bytes()
    if X_SPECS_REL not in rows or sha_bytes(raw) != rows[X_SPECS_REL]["sha256"]:
        halt(f"{X_SPECS_REL} is not the bytes its X_REC_MANIFEST.json row pins")
    pm = json.loads(raw)[X_SPECS_KEY]
    in_tree, own = {}, {}
    for key in sorted(pm):
        if key.startswith(X_OWN_PREFIX):
            copy = X_REC_REL + "/" + key
            held = (copy in rows and rows[copy]["sha256"] == pm[key] and (main / copy).is_file()
                    and sha_bytes((main / copy).read_bytes()) == pm[key])
            own[key] = {"sha256": pm[key], "copy": copy, "equal": held}
        else:
            p = root / key
            got = p.read_bytes() if p.is_file() else None
            in_tree[key] = {"sha256": pm[key], "bytes": None if got is None else len(got),
                            "equal": got is not None and sha_bytes(got) == pm[key]}
    return {"record_path": X_SPECS_REL, "sha256": sha_bytes(raw), "key": X_SPECS_KEY, "n_keys": len(pm),
            "n_main_tree_keys": len(in_tree),
            "all_equal": all(v["equal"] for v in in_tree.values()) and all(v["equal"] for v in own.values()),
            "main_tree": in_tree, "x_own": own, "manifest_path": X_MANIFEST_REL}


def step_q_commit(root=ROOT) -> str:
    """The commit the filed STEP Q record names; the record's bytes held equal to the `_record` entry
    TC12's merged PROGRESS.json carries for it."""
    root = Path(root)
    raw = (root / STEP_Q_REL).read_bytes()
    stages = json.loads((root / PROGRESS_REL).read_text(encoding="utf-8"))["stages"]
    hit = [s for s in stages if s.get("stage") == PG.ORDER[0]]
    if len(hit) != 1 or hit[0]["_record"]["sha256"] != sha_bytes(raw):
        halt(f"{STEP_Q_REL} is not the bytes {PROGRESS_REL} records for {PG.ORDER[0]}")
    return json.loads(raw)["commit"]


def lineage_doc(root=ROOT) -> dict:
    """LINEAGE_PINS.json as the tree derives it now.  HALTS IF the referee is not the referee, a
    root resolves to no file, or a key of X's record differs — a drifted lineage module HALTs the
    build; it is never pinned as it drifted."""
    root = Path(root)
    bad = referee_findings(root)
    if bad:
        halt("the referee is not the referee — " + " | ".join(bad))
    referee = (root / REFEREE_REL).read_bytes()
    roots = walk_roots(referee.decode("utf-8"))
    x = x_path_modules(root)
    if not x["all_equal"]:
        moved = sorted(k for part in (x["main_tree"], x["x_own"]) for k, v in part.items() if not v["equal"])
        halt(f"X's record {X_SPECS_REL}[{X_SPECS_KEY!r}] is not met by {moved} — a drifted lineage module; "
             f"nothing is pinned")
    rows = []
    for name, rel in sorted(lineage_closure(roots, root).items(), key=lambda kv: kv[1]):
        raw = (root / rel).read_bytes()
        rows.append({"name": name, "path": rel, "bytes": len(raw), "sha256": sha_bytes(raw),
                     "held_against": HELD_X if rel in x["main_tree"] else HELD_OWN})
    for r in rows:
        if r["held_against"] == HELD_X and r["sha256"] != x["main_tree"][r["path"]]["sha256"]:
            halt(f"{r['path']} was hashed twice with two results")
    for key, v in x["main_tree"].items():
        v["in_closure"] = any(r["path"] == key for r in rows)
    return {
        "tier": TIER, "record": RECORD,
        "what": "the lineage modules the TC12 shim imports as-is, and every repo file their import statements "
                "can reach, pinned by sha256 before any ride [LEANS L-D.29]",
        "law": "write-once; written by scripts/tierc12_vendor.py --pin-lineage, a plain process that only "
               "hashes files; the shim's post-shim clause P6 re-hashes every estate module it loaded against "
               "`modules`, and each main-tree key of X's record against X's value, at every import; a drifted "
               "module HALTs the build and is never re-pinned silently",
        "walk_law": "the STATIC repo import closure of walk_roots: Import / ImportFrom anywhere (function bodies "
                    "included), constant-string dynamic imports and the repo modules a name-held dynamic import "
                    "can name — the walk of scripts/tierc11_closure_fixtures.py (lineage_walk), mirrored, NOT "
                    "stopping at the TC10 layer and not skipping the range machine: pinning is a superset law",
        "referee": {"path": REFEREE_REL, "bytes": len(referee), "sha256": sha_bytes(referee),
                    "source": SOURCE_REL, "certified_by": {"path": T11_PROGRESS_REL, "stage": SOURCE_STAGE}},
        "walk_roots": roots,
        "modules": {r["path"]: r["sha256"] for r in rows},
        "module_rows": rows,
        "n_modules": len(rows),
        "n_held_against_x": sum(1 for r in rows if r["held_against"] == HELD_X),
        "n_held_by_tc12_alone": sum(1 for r in rows if r["held_against"] == HELD_OWN),
        "x_path_modules": x,
        "step_q_commit": step_q_commit(root),
    }


def pin_lineage(out=ROOT, root=ROOT) -> int:
    """--pin-lineage: env/LINEAGE_PINS.json, write-once."""
    require_depends(root)
    doc = lineage_doc(root)
    x = doc["x_path_modules"]
    print(f"{PINS_REL}: {write_once(Path(out) / PINS_REL, render(doc))} — {doc['n_modules']} modules in the "
          f"static closure of {len(doc['walk_roots'])} roots ({doc['n_held_against_x']} held against X's "
          f"record, {doc['n_held_by_tc12_alone']} by this file alone); X's {x['n_main_tree_keys']} main-tree "
          f"keys all equal: {x['all_equal']}")
    return 0


# ═══════════════════════════════════════════════ 4 · --verify
def verify(root=ROOT) -> int:
    """--verify: the referee, its README, the lineage pins and — once it is built — the shim against
    the tree as it stands.  Writes nothing.  Exit 1 on any finding."""
    root = Path(root)
    bad = referee_findings(root)
    s = three_shas(root)
    print(f"the three shas of {SOURCE_REL}: certified {s['certified']} ({SOURCE_STAGE}, {s['certified_bytes']} "
          f"bytes) · live {s['live']} · vendored {s['vendored']} ({s['vendored_bytes']} bytes) · tag "
          f"{referee_tag()!r}")
    copy, readme, pins = root / REFEREE_REL, root / README_REL, root / PINS_REL
    if copy.is_file() and not (readme.is_file() and readme.read_bytes() == readme_bytes(copy.read_bytes())):
        bad.append(f"VENDOR-README {README_REL}: not the rendering of the referee's own bytes")
    if not pins.is_file():
        bad.append(f"LINEAGE-PINS {PINS_REL}: not on file — run --pin-lineage")
    else:
        doc = lineage_doc(root)
        if pins.read_bytes() != render(doc):
            bad.append(f"LINEAGE-PINS {PINS_REL}: the record on file is not what the tree derives now — a "
                       f"drifted lineage module or a rewritten record; it is never re-pinned silently")
        named = [rid for rid, r in PG.records(root).items() if PINS_REL in r.get("artifact_shas", {})]
        if named and sha_bytes(pins.read_bytes()) != PG.certified(PINS_REL, root)["sha256"]:
            bad.append(f"LINEAGE-PINS {PINS_REL}: not the bytes the record {named[len(named) - 1]} certifies")
        print(f"{PINS_REL}: {doc['n_modules']} modules, {len(doc['walk_roots'])} roots, "
              f"{doc['n_held_against_x']} held against X's record, {doc['n_held_by_tc12_alone']} by this file "
              f"alone; certified by {named or 'no record yet'}")
    if (root / ENV_REL).is_file():
        bad += built_findings(root)
        print(f"{ENV_REL}: held to the referee + {len(ENV_HUNKS)} hunk entries of {len(HUNK_NAMES)} declared hunks")
    for x in bad:
        print(f"  FINDING: {x}")
    print("VERIFIED" if not bad else f"{len(bad)} finding(s)")
    return 1 if bad else 0


COMMANDS = {"--vendor": vendor, "--pin-lineage": pin_lineage, "--build-env": build_env, "--verify": verify}
WRITERS = ("--vendor", "--pin-lineage", "--build-env")
OUT_FLAG = "--out="


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else list(argv)
    cmds = [a for a in args if a in COMMANDS]
    outs = [a.split("=", 1)[1] for a in args if a.startswith(OUT_FLAG)]
    if len(cmds) != 1 or len(cmds) + len(outs) != len(args) or len(outs) > (1 if cmds[0] in WRITERS else 0):
        halt(f"exactly one of {sorted(COMMANDS)}; {OUT_FLAG}DIR with a subcommand that writes {list(WRITERS)}")
    if cmds[0] not in WRITERS:
        return COMMANDS[cmds[0]]()
    return COMMANDS[cmds[0]](Path(outs[0]).resolve() if outs else ROOT)


if __name__ == "__main__":
    sys.exit(main())
