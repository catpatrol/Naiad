#!/usr/bin/env python
"""TIER-C12 · THE ENV SUITE [LEANS L-D.31, L-D.25; L-0.14] — one suite, one transcript per record
(`--stage=<record id>`, never a leg filter).

  --stage=TC12-ENV.vendor  ->  research_outputs/tierc12/env/FIXTURES_ENV_VENDOR.txt
      F-VENDOR [referee]   the vendored referee, before any hunk is applied: the three shas, the tag,
                           the hunk laws on the referee text.  NO SHIM IMPORT, no shim file needed,
                           no tape; the header's pin is read from data/AS_OF_PIN.json.
  (no --stage) = TC12-ENV  ->  env/FIXTURES_ENV.txt — the shim's roll, one block each:
      F-VENDOR           the built shim is the referee + the ten declared hunks and nothing else
      F-SUBSTRATE        one refused plant per class of L-D.27 (exit 70), the guard, the verified
                         readers; a representative run watched by this file's own recorder
      F-REROOT           the pins by object, the closed re-root list on its typed targets, the API
      F-ENV-ASOF         the look-back cut: TC11's tape on the TC12 snapshot, any instant <= the pin
      F-LINEAGE          the lineage modules, pinned and re-hashed before any ride
      F-TOLL [reader]    E.fees(): TC12's fee file, the maker rate by its own key
      F-CLOSURE-ENV      value-area-free, range-free, escape-free; the VA-wall exit check works
      F-ENV-DET          two emissions of the lean block + probe, one set of bytes, the filed one
      ONE BLOCK LIST PER RECORD: a row of STAGES is {transcript, banner, load, fixtures, typed}; the
      shim is imported inside the TC12-ENV row's `load` only, so the vendor stage never loads it.
      This row needs --at=<a commit whose tree holds the referee> (F-VENDOR's blob clause, AM-74)
      and the two records the shim files itself: `scripts/tierc12_env.py --file` writes
      env/LEAN_BLOCK.txt and env/SUBSTRATE_VERIFY.json — a suite writes its transcript only.
      NO BOOK IS RIDDEN at this record: a leg loads tapes and compares bytes, cuts and shas.
      AUDIT HOOKS CANNOT BE REMOVED: every hook plant and every mutated copy of the shim runs in a
      SUBPROCESS; mutated copies live under $TMPDIR, first on sys.path; write plants aim at
      directories that do not exist.  This process itself is armed once the row is loaded, so it
      reads a TC11 or an X record only through E.tc11_record / E.x_rec and never lists their
      directories (a subprocess that never imports the shim does).

A TRANSCRIPT OF RECORD STATES THE ESTATE AS OF ITS GATE.  This suite and scripts/tierc12_vendor.py are
both extended at the TC12-ENV record (the shim's legs; the hunk table).  The vendor transcript must
re-run byte-identical after that, so at --stage=TC12-ENV.vendor every line PRINTS only what is fixed at
this gate: the referee's bytes, the sha TC11's PROGRESS certifies, this suite's typed literals.  The
hunk laws are proven on a CONTROL TABLE typed here (a second object: one entry per declared hunk
number) through PRODUCTION's build_env_text.  The table of record (`ENV_HUNKS`) is JUDGED by the same
laws whenever it holds an entry — a breach turns this leg RED — and nothing of it is printed.  A caught
plant prints the DETECTOR production named in this suite's own words (CAUGHT_T), never production's
message text.  What this stage stands on in scripts/tierc12_vendor.py is therefore its API and its
detector names — referee_findings, three_shas, referee_tag, REFEREE_REL, hunk_numbers, ENV_HUNKS,
build_env_text; `sha != certified`, HUNK-NUMBER, HUNK-OLD, HUNK-UNUSED, HUNK-REVERT — and no wording.

SECOND OBJECTS.  The typed literals below are this suite's commission (L-0.14): the paths, the tag,
the stage name, the counts and the control table are typed here and production is compared against
them.  The three shas are read here by this suite's own code, never through production's functions.

`tracked and equal to its blob` (L-D.25's second block; L-0.9: read at --at, at the TC12-ENV gate,
after the vendor commit) is `referee_git_findings`, written here for that block.  At the vendor stage
the referee is not committed yet: the clause is held only when --at names a commit whose tree holds
the referee, and a fixed sentence says so.

Scratch copies live under $TMPDIR and are removed; nothing but the transcript is written under --root.

Run:  export PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_env_fixtures.py \\
          --stage=TC12-ENV.vendor [--at=<sha>] [--refile-transcript] [--root=DIR]
      export NAIAD_CACHE_DIR="$HOME/.cache/naiad/snapshots/tc12_20261008" PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_env_fixtures.py \\
          --at=<sha> [--refile-transcript] [--root=DIR]                    (the TC12-ENV row)
Exit 0 = GREEN · 1 = a RED or VOID leg, a transcript finding, or a HALT.
"""
from __future__ import annotations

import ast
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import tierc12_fx as FX
import tierc12_pins as PINS
import tierc12_progress as PG
import tierc12_vendor as V

ROOT = Path(__file__).resolve().parents[1]

# ═══════════════════════════════════════════════════════ THE TYPED COMMISSION (second objects)
STAGE_VENDOR_T = "TC12-ENV.vendor"
DEFAULT_STAGE_T = "TC12-ENV"                 # L-D.31: the parent's invocation carries no --stage
T12_T = "research_outputs/tierc12"
T11_T = "research_outputs/tierc11"
ENV_T = T12_T + "/env"
TOOL_T = "scripts/tierc12_vendor.py"
REFEREE_T = T12_T + "/vendor/tierc11_env@1526093b.py"
TAG_T = "1526093b"                           # the label in the file name; must prefix the sha
SOURCE_T = "scripts/tierc11_env.py"
SOURCE_STAGE_T = "TC11-ENV"
T11_PROGRESS_T = T11_T + "/PROGRESS.json"
R0_T = T12_T + "/progress/TC12-R0.json"
R0_KEY_T = "frozen_estate_shas_at_r0"
STAMP_MAP_T = T12_T + "/close/TC11_STAMP_MAP.json"
PIN_T = T12_T + "/data/AS_OF_PIN.json"
MANIFEST_T = T12_T + "/data/STAGE_D_MANIFEST.json"
SNAPSHOT_KEYS_T = ("snapshot_root", "snapshot_name", "snapshot")
N_LINES_T = 1381                             # L-D.25: "1,381 lines"
N_HUNKS_T = 10                               # L-D.26: the ten hunks
# THE CONTROL TABLE: one entry per declared hunk number.  Each `old` is a line that stands exactly once
# in the referee; each `new` is that line with a marker.  It proves the laws GREEN on a lawful table,
# and every hunk plant is this table plus ONE bad entry.
CONTROL_ANCHORS_T = (
    "HOME = Path.home()\n",
    'OUT = ROOT / "research_outputs" / "tierc11"\n',
    "SEED = 20260924\n",
    "N_BOOT = 4000\n",
    'LEAN_TAG = "[LEAN-HEPHAESTUS]"\n',
    'ERA_CUT_ISO = "2024-06-30T23:59:59Z"\n',
    '_ENV_OF_RECORD = os.environ.get("NAIAD_CACHE_DIR")\n',
    "REROOTS: list[dict] = []\n",
    "CLASSIC5 = tuple(TP.CLASSIC5)\n",
    "PANEL17 = tuple(TP.PANEL17)\n",
)
TWICE_ANCHOR_T = '    "research_outputs/tierc10/data/STAGE_D_MANIFEST.json":\n'    # twice in the referee
ELEVENTH_ANCHOR_T = "MAIN_TREE = _main_tree(ROOT)\n"                               # once; in no control entry
# the DETECTORS of production this stage's plants must be caught by, each with the words printed for it
CAUGHT_T = {
    "sha != certified": "production's referee_findings refused the bent copy: it does not hash to the sha "
                        "TC11's PROGRESS certifies",
    "HUNK-OLD": "production's build_env_text refused the table: an `old` that does not occur exactly once",
    "HUNK-NUMBER": "production's build_env_text refused the table: a hunk number that is not declared",
}
GIT_T = ("git", "--no-optional-locks", "-C")

CTX: dict = {}                               # the run: stage, --at, the referee's bytes, scratch


def halt(msg: str):
    raise SystemExit(f"HALT: {msg}")


# ═══════════════════════════════════════════════════════ THIS SUITE'S OWN READS (never production's)
def own_certified() -> str:
    """The sha TC11's PROGRESS certifies for scripts/tierc11_env.py under stage TC11-ENV, read by key —
    PROGRESS held to the sha TC12's R0 census recorded for it, or to the applied stamp map's."""
    raw = (ROOT / T11_PROGRESS_T).read_bytes()
    want = json.loads((ROOT / R0_T).read_text(encoding="utf-8"))[R0_KEY_T][T11_PROGRESS_T]["sha256"]
    stamp = ROOT / STAMP_MAP_T
    if stamp.is_file():
        doc = json.loads(stamp.read_text(encoding="utf-8"))
        if doc.get("applied") is True:
            want = next((m["sha256_after"] for m in doc.get("moved", []) if m.get("path") == T11_PROGRESS_T), want)
    if FX.sha_bytes(raw) != want:
        halt(f"{T11_PROGRESS_T} is not at the sha TC12's R0 census (or the applied stamp map) holds for it")
    stages = [s for s in json.loads(raw)["stages"] if s.get("stage") == SOURCE_STAGE_T]
    if len(stages) != 1:
        halt(f"{T11_PROGRESS_T} holds {len(stages)} stage(s) named {SOURCE_STAGE_T}")
    return stages[0]["artifact_shas"][SOURCE_T]["sha256"]


def own_three_shas() -> dict:
    return {"certified": own_certified(), "live": FX.sha_bytes((ROOT / SOURCE_T).read_bytes()),
            "vendored": FX.sha_bytes((ROOT / REFEREE_T).read_bytes())}


def substrate_header() -> dict:
    """The header's pin and snapshot name, from Stage D's records at their certified shas [L-D.31]."""
    pin = json.loads(PG.read_certified(PIN_T, ROOT))
    manifest = json.loads(PG.read_certified(MANIFEST_T, ROOT))
    name = next((manifest[k] for k in SNAPSHOT_KEYS_T if isinstance(manifest.get(k), str)), None)
    if name is None:
        halt(f"{MANIFEST_T} names no snapshot")
    return {"substrate": Path(name).name, "as_of_iso": pin["as_of_last_closed_4h"],
            "pin": pin["as_of_last_closed_4h_close_ms"]}


# ═══════════════════════════════════════════════════════ THE HUNK LAWS, THROUGH PRODUCTION
def control_table() -> list:
    return [(k + 1, f"CONTROL: hunk {k + 1}", old, old[:-1] + f"  # F-VENDOR control {k + 1}\n")
            for k, old in enumerate(CONTROL_ANCHORS_T)]


def own_revert(text: str, table) -> str:
    """This suite's own reading of "the hunks reverted in reverse order": each `new` exactly once at
    its step, replaced by its `old`."""
    for no, what, old, new in table[::-1]:
        if text.count(new) != 1:
            raise ValueError(f"hunk {no} ({what}): its `new` stands {text.count(new)}x at its revert step")
        text = text.replace(new, old, 1)
    return text


def hunk_law_findings(table) -> list:
    """PRODUCTION's build_env_text on the referee text with `table` — its HALT is the finding
    (HUNK-NUMBER, HUNK-OLD, HUNK-UNUSED, HUNK-REVERT).  On a build, the built text reverted by THIS
    suite's own loop must be the referee byte for byte (HUNK-REVERT)."""
    ref = CTX["referee"]
    try:
        built = V.build_env_text(ref.decode("utf-8"), table)
    except SystemExit as e:
        return [str(e)]
    try:
        back = own_revert(built, table)
    except ValueError as e:
        return [f"HUNK-REVERT (this suite's own loop): {e}"]
    return [] if back.encode("utf-8") == ref else [
        "HUNK-REVERT (this suite's own loop): the built text, its hunks reverted in reverse order, is not the "
        "referee byte for byte"]


def caught(found: list, want: str) -> list:
    """What a plant PRINTS: the detector production named, in this suite's own fixed words — never
    production's message text, which the TC12-ENV record may reword when it extends the tool (a
    transcript of record does not move with it).  A finding that does not name `want` is handed back
    as it is: the harness then reads the wrong detector."""
    return [f"{want} — {CAUGHT_T[want]}" if want in x else x for x in found]


def table_plant(bad_entry, want: str):
    """A HUNK-TABLE COPY with ONE bad entry appended: the control table always, and a copy of the table
    of record too whenever it holds an entry — the plant is caught on both or it passed."""
    def thunk():
        found = hunk_law_findings(control_table() + [bad_entry])
        of_record = list(V.ENV_HUNKS)
        if of_record and not any(want in x for x in hunk_law_findings(of_record + [bad_entry])):
            return []
        return caught(found, want)
    return thunk


# ═══════════════════════════════════════════════════════ `tracked and equal to its blob` [L-D.25; L-0.9]
def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([*GIT_T, str(ROOT), *args], capture_output=True, timeout=60)


def referee_git_findings(at, required: bool) -> list:
    """VENDOR-GIT: the referee is not in the tree of the commit `--at` names, or differs from its blob
    there (read-only git).  `required` = the TC12-ENV gate, where the vendor commit precedes --at and
    the clause is mandatory; False = the vendor stage, where it is held only when that tree holds the
    referee.  [] is GREEN."""
    if at is None:
        return [f"VENDOR-GIT: no --at was given — the clause reads the referee's blob at the gate's --at"] \
            if required else []
    if _git("cat-file", "-e", f"{at}:{REFEREE_T}").returncode != 0:
        return [f"VENDOR-GIT: {REFEREE_T} is not in the tree of --at — the referee is untracked there"] \
            if required else []
    blob = _git("show", f"{at}:{REFEREE_T}")
    if blob.returncode != 0 or blob.stdout != (ROOT / REFEREE_T).read_bytes():
        return [f"VENDOR-GIT: {REFEREE_T} differs from its blob at --at"]
    return []


# ═══════════════════════════════════════════════════════ F-VENDOR [referee]
def referee_break():
    ref = CTX["referee"]
    text = ref.decode("utf-8")
    if V.referee_findings() or hunk_law_findings(control_table()):
        raise RuntimeError("the unbent referee or the control table is not GREEN — the plants would prove nothing")
    if text.count(TWICE_ANCHOR_T) != 2 or text.count(ELEVENTH_ANCHOR_T) != 1 \
            or ELEVENTH_ANCHOR_T in CONTROL_ANCHORS_T:
        raise RuntimeError("a plant's anchor does not stand in the referee as this suite types it")
    bent = bytearray(ref)
    bent[len(bent) // 2] ^= 1
    copy = Path(CTX["tmp"]) / Path(REFEREE_T).name
    copy.write_bytes(bytes(bent))
    return FX.plants([
        ("a one-byte edit of a COPY of the referee", "sha != certified",
         lambda: caught(V.referee_findings(referee=copy.read_bytes()), "sha != certified")),
        ("a hunk-table copy whose `old` occurs twice in the referee", "HUNK-OLD",
         table_plant((1, "PLANT: an `old` that stands twice", TWICE_ANCHOR_T, TWICE_ANCHOR_T + "# planted\n"),
                     "HUNK-OLD")),
        ("an eleventh hunk number in a hunk-table copy", "HUNK-NUMBER",
         table_plant((N_HUNKS_T + 1, "PLANT: an eleventh hunk", ELEVENTH_ANCHOR_T,
                      ELEVENTH_ANCHOR_T[:-1] + "  # planted\n"), "HUNK-NUMBER")),
    ])


def referee_real():
    ref, own = CTX["referee"], own_three_shas()
    bad = list(V.referee_findings())
    prod = V.three_shas()
    if {k: prod[k] for k in own} != own:
        bad.append(f"VENDOR-SHA: production's three shas {prod} are not this suite's own reads {own}")
    equal = len(set(own.values())) == 1
    if not equal:
        bad.append(f"VENDOR-SHA: sha != certified — by this suite's own reads the three shas are not equal: {own}")
    tagged = (Path(REFEREE_T).name == f"tierc11_env@{TAG_T}.py" and V.REFEREE_REL == REFEREE_T
              and V.referee_tag() == TAG_T and own["certified"].startswith(TAG_T))
    if not tagged:
        bad.append(f"VENDOR-TAG: the tag {TAG_T!r} is not the file name's label or does not prefix "
                   f"{own['certified']}")
    n_lines = ref.count(b"\n")
    if n_lines != N_LINES_T:
        bad.append(f"VENDOR-LINES: the referee holds {n_lines} lines, not the reading's {N_LINES_T}")
    if tuple(V.hunk_numbers()) != tuple(range(1, N_HUNKS_T + 1)):
        bad.append(f"HUNK-NUMBER: production declares the hunk numbers {list(V.hunk_numbers())}, not 1..{N_HUNKS_T}")
    bad += hunk_law_findings(control_table())
    of_record = list(V.ENV_HUNKS)
    if of_record:                                # judged whenever it holds an entry; nothing of it is printed
        bad += hunk_law_findings(of_record)
    bad += referee_git_findings(CTX["at"], required=False)
    return (not bad), (
        f"the referee {REFEREE_T}: sha256 {own['vendored']} ({len(ref)} bytes, {N_LINES_T} lines) == the sha "
        f"{T11_PROGRESS_T} certifies for {SOURCE_T} under stage {SOURCE_STAGE_T} (read by key; that file held to "
        f"TC12's R0 census or the applied stamp map) == the live {SOURCE_T}'s — three shas equal: {equal}; the "
        f"tag {TAG_T!r} prefixes it: {tagged}; the file is read as bytes and never imported. THE HUNK LAWS on the "
        f"referee text, through production's build_env_text: the control table typed here ({N_HUNKS_T} entries, "
        f"one per declared hunk number 1..{N_HUNKS_T}, each `old` exactly once in the referee and in the text it "
        f"is applied to) builds, and its text with the hunks reverted in reverse order by this suite's own loop "
        f"is the referee byte for byte. THE TABLE OF RECORD (ENV_HUNKS of {TOOL_T}) is held to the same laws and "
        f"the same revert whenever it holds an entry — it is filed with the shim at {DEFAULT_STAGE_T}, whose "
        f"F-VENDOR block makes all {N_HUNKS_T} mandatory — and nothing of it is printed here. `tracked and equal "
        f"to its blob` is that block's clause, read at --at after the vendor commit [L-0.9]; at this stage it is "
        f"held only when --at names a commit whose tree holds the referee"
        + (f" — {len(bad)} finding(s): " + " | ".join(bad) if bad else ""))


def vendor_fixtures() -> list:
    return [
        ("F-VENDOR [referee]", "the vendored referee before any hunk is applied: three shas, the tag, the hunk "
                               "laws on the referee text [L-D.25]",
         "a one-byte edit of a COPY of the referee is not caught as `sha != certified`; or a hunk-table copy "
         "whose `old` occurs twice in the referee, or one holding an eleventh hunk number, builds",
         "the three shas are not equal — the vendored copy's, the one TC11's PROGRESS certifies for "
         "scripts/tierc11_env.py under stage TC11-ENV, the live file's; the tag in the file name does not prefix "
         "that sha; build_env_text(referee) breaks one of its own laws (an `old` that does not occur exactly "
         "once, a hunk number outside 1-10, a declared number unused); or the text it builds, with the hunks "
         "reverted in reverse order, is not the referee byte for byte",
         referee_break, referee_real),
    ]


def vendor_typed() -> list:
    return [
        f"--stage={STAGE_VENDOR_T} · the record: {REFEREE_T}, its README, {TOOL_T}, {ENV_T}/LINEAGE_PINS.json — "
        f"no shim import, no tape; the header's pin is read from {PIN_T}",
        f"REFEREE_T {REFEREE_T} · TAG_T {TAG_T} · SOURCE_T {SOURCE_T} · SOURCE_STAGE_T {SOURCE_STAGE_T} of "
        f"{T11_PROGRESS_T} · N_LINES_T {N_LINES_T} · N_HUNKS_T {N_HUNKS_T}",
        f"the control table: {len(CONTROL_ANCHORS_T)} anchors, one per declared hunk number, each a line standing "
        f"once in the referee, e.g. {CONTROL_ANCHORS_T[0]!r} — typed entries, no hunk of record",
        f"plant anchors: TWICE_ANCHOR_T {TWICE_ANCHOR_T!r} (twice in the referee) · ELEVENTH_ANCHOR_T "
        f"{ELEVENTH_ANCHOR_T!r} (once; in no control entry)",
        "n = 1 referee, 3 plants (nothing is drawn at this record: no seeded leg)",
    ]


def load_vendor() -> None:
    """The record this stage verifies: the referee's bytes.  Nothing of the shim is loaded."""
    p = ROOT / REFEREE_T
    if not p.is_file():
        halt(f"{REFEREE_T} is not on file — run {TOOL_T} --vendor first")
    CTX["referee"] = p.read_bytes()


# ═══════════════════════════════════════════════════════════════════════════════════════════════
# TC12-ENV · THE SHIM'S ROLL [L-D.31] — everything below serves the row DEFAULT_STAGE_T and is
# reached only through it: the vendor stage imports none of it into a leg and never loads the shim.
# ═══════════════════════════════════════════════════════════════════════════════════════════════
# ── THE TYPED COMMISSION of the TC12-ENV row (second objects; production is compared against them) ──
SHIM_T = "scripts/tierc12_env.py"
SHIM_MODULE_T = "tierc12_env"
SUITE_MODULE_T = "tierc12_env_fixtures"
ROOT_LINE_T = "ROOT = Path(__file__).resolve().parents[1]"
LEAN_FILE_T = "LEAN_BLOCK.txt"
SNAPSHOT_NAME_T = "tc12_20261008"
TC11_SNAPSHOT_NAME_T = "tc11_20260925"
TC10_SNAPSHOT_NAME_T = "tc10_20260921"
SNAPSHOTS_T = (".cache", "naiad", "snapshots")
LIVE_T = (".cache", "naiad", "data_cache")
AUDIT_EXIT_T = 70
AUDIT_TAG_T = "TC12-AUDIT"
FORCED_T = "exit forced to"
WALL_LINE_T = "BLOCKED:va-wall"
PLANT_DIR_T = "__tc12_env_plant__"
FIRMLINK_T = "/System/Volumes/Data"
LACIE_T = "/Volumes/LaCie"
X_WORKTREE_T = ".claude/worktrees/tierc11x"
X_REC_T = T12_T + "/x_rec"
X_MANIFEST_NAME_T = "X_REC_MANIFEST.json"
X_SPECS_T = "tierc11x/forward/BOOK_SPECS.json"       # X's filed record of the ride path [L-D.29]
X_SPECS_KEY_T = "path_modules"
X_OWN_PREFIX_T = "scripts/tc11x_"
N_X_MAIN_KEYS_T = 18                                  # L-D.29: "The 18 that are main-tree files"
X_ROW_T = "queue/2026-09-25_TC11X_APOLLO.md"          # a manifest-listed X record: the representative read
T11_ROW_T = "LEANS.md"                                # an allow-listed TC11 record: the representative read
T11_IMPORT_T = ("PROGRESS.json", "data/AS_OF_PIN.json")       # the TC11 records the shim's import verifies
T12_DATA_T = ("AS_OF_PIN.json", "CONTRACT_SPECS.json", "STAGE_D_MANIFEST.json", "fee_schedule.json")
IMPORT_READ_T = "research_outputs/tierc10/data/STAGE_D_MANIFEST.json"   # tierc10_panel's declared import read
OUT_OF_SCOPE_T = "klines/BTCUSDT_1m.parquet"          # a ride-along tape of the bound snapshot (stale)
N_SCOPE_T = 124                                       # L-D.27: "the 124 in-scope paths"
HOME_STEM_T = "BTCUSDT"
QUARANTINE_T = "_det_partial_"                        # L-0.4: research_outputs/tierc12/_det_partial_<ts>/
QUARANTINE_READER_T = "tierc12_score"                 # L-D.27 seam 5: the quarantine's ONE reader, read-only
PINS_REL_T = ENV_T + "/LINEAGE_PINS.json"
PINS_RECORD_T = "TC12-ENV.vendor"
STAGE_D_RECORD_T = "TC12-D"
FEE_T = T12_T + "/data/fee_schedule.json"
SPECS_T = T12_T + "/data/CONTRACT_SPECS.json"
SEED_SENS_T = 20260816                                # the lineage's bootstrap seed (the referee's line)
PANEL17_T = ("BTCUSDT", "ETHUSDT", "SOLUSDT", "NEARUSDT", "ZECUSDT", "ENAUSDT", "PUMPUSDT", "HYPEUSDT",
             "MNTUSDT_BYBIT", "SUIUSDT", "LTCUSDT", "XMRUSDT", "BNBUSDT", "UNIUSDT", "1000PEPEUSDT",
             "DOGEUSDT", "1000BONKUSDT")
CLASSIC5_T = PANEL17_T[:5]
STEP_T = {"5m": 300_000, "15m": 900_000, "1h": 3_600_000, "4h": 14_400_000, "12h": 43_200_000,
          "1d": 86_400_000, "1w": 604_800_000}
LENSES_T = ("5m", "1h", "4h", "12h", "1d", "1w")      # every stem; 15m for CLASSIC5_T only
KCOLS_T = ("open_time", "open", "high", "low", "close", "volume")
FCOLS_T = ("funding_time", "funding_rate")
N_SEEDED_T = 1                                        # F-ENV-ASOF: one seeded 1h close and one seeded 5m close per stem
QUICK_STEMS_T = (HOME_STEM_T,)                        # the scope a MUTANT shim's as-of run is judged on
# L-D.27 / CANON-26 point 5 — TC11_ALLOW_FILE, typed here a second time
TC11_ALLOW_T = (
    "PROGRESS.json", "LEANS.md", "data/AS_OF_PIN.json", "data/fee_schedule.json",
    "data/STAGE_D_MANIFEST.json", "data/CONTRACT_SPECS.json", "books/v6_journal.parquet",
    "books/v6_campaigns.parquet", "books/trg912_journal.parquet", "books/trg912_campaigns.parquet",
    "books/build_manifest.json", "scores/BASE_IDENT.json", "scores/SCORES.json",
    "registrations/REGISTRATIONS.json", "registrations/REGISTRY_PIN.json",
    "stage_g/g_campaign_gates.parquet", "stage_g/g_grid_books.parquet", "stage_g/g_grid_partition.parquet",
    "stage_g/build_manifest.json", "stage_g/STAGE_G.md", "stage_r/NEST_v6.parquet",
    "stage_r/NEST_trg912.parquet", "stage_r/R5_CHOP_DIRECTION.parquet", "stage_r/R5_CHOP.md",
    "ranges/SCALE_GRID.parquet", "ranges/SCALE_PICKS.json", "stage_r4/R4_NULL_BOXES.parquet",
    "stage_r4/build_manifest.json", "stage_h/tp_bars.parquet", "forward/FORWARD_LEDGER.jsonl",
    "forward/FORWARD_LEDGER.md", "regbooks/P-AGE-1/base.parquet", "regbooks/P-AGE-1/base.json",
    "regbooks/P-AGE-1/scored.parquet", "regbooks/P-AGE-1/scored.json",
    "regbooks/P-AGE-1/tierE__shadow_abs206.parquet", "regbooks/P-AGE-1/tierE__shadow_abs206.json",
    "regbooks/P-WIN-1/scored.parquet", "regbooks/P-WIN-1/scored.json", "regbooks/P-TP-RNG/scored.parquet",
    "regbooks/P-TP-RNG/scored.json", "regbooks/P-BRK-4H/scored.parquet", "regbooks/P-BRK-4H/scored.json",
)
# the referee's eight TC10 records (its TC10_ALLOW: unchanged, a closed list)
TC10_ALLOW_T = (
    "research_outputs/tierc10/panel/control_journal.parquet",
    "research_outputs/tierc10/registrations/P-TRG-2.scored.json",
    "research_outputs/tierc10/census/TUNING_RESULT.json",
    "research_outputs/tierc10/STEP0_RECORD.json",
    "research_outputs/tierc10/stamps/control_entry_by_state.parquet",
    "research_outputs/tierc10/close/P_AGE_1_TIDE_YOUTH.parquet",
    "research_outputs/tierc10/census/height_toll_verdict.parquet",
    "research_outputs/tierc10/census/outcome_grid.parquet",
)
READ_SET_T = ("tc12-snapshot", "tc10-allow", "tc11-allow", "x-rec", "tc12-record")     # CANON-28
# L-D.26's API list (CANON-26 points 1-3): every name must exist on the shim; NOT_API_T must not
ALIASES_T = {"TB": "tierc2_baseline", "D": "tierc10_data", "TP": "tierc10_panel", "BK": "tierc10_brk",
             "LN": "tierc10_lanes", "T9": "tierc9", "T8": "tierc8", "T7": "tierc7", "R7": "tierc7_rules",
             "LAB": "tierc7_lab_regime", "T6": "tierc6", "R6": "tierc6_rules", "T5": "tierc5",
             "R5": "tierc5_rules", "R4": "tierc4_rules", "R3": "tierc3_rules", "R2": "tierc2_rules"}
SHIM_IMPORTS_T = ("tierc2_baseline", "tierc10_data", "tierc10_panel", "tierc10_brk", "tierc10_lanes",
                  "tierc9", "tierc8", "tierc7", "tierc7_rules", "tierc7_lab_regime", "tierc6",
                  "tierc6_rules", "tierc5", "tierc5_rules", "tierc4_rules", "tierc3_rules", "tierc2_rules")
OBJECTS_T = ("PIN_MS", "PIN_ISO", "TC11_PIN_MS", "TC11_PIN_ISO", "TC10_PIN_MS", "ERA_CUT_MS", "SEED",
             "SEED_SENS", "N_BOOT", "LENS_MS", "CLASSIC5", "UNSEEN12", "PANEL17", "OUT", "SNAPSHOT",
             "MAIN_TREE", "TC11_OUT", "X_REC", "X_WORKTREE", "TC11_ALLOW_FILE")
FUNCTIONS_T = ("era_of", "fees", "ticks", "load_asof_at", "load_funding_asof_at", "tc11_record",
               "tc10_record", "x_rec", "lineage_shas", "verified_reads", "read_set", "hook_escapes",
               "opened_paths", "import_audit", "classify")
NOT_API_T = ("LR", "RC", "load_asof", "TC11_LIST_DIRS")
# hunk 4's eleven keys per stem, each with the FILE key this suite reads it from (None: the venue block)
FEE_KEYS_T = (("asset", "asset"), ("venue", "venue"), ("taker_bps_side", "taker_bps_side_used"),
              ("taker_round_trip_bps", "round_trip_bps_used"), ("maker_bps_side", "maker_bps_side"),
              ("maker_round_trip_bps", "maker_round_trip_bps"), ("maker_kind", "maker_kind"),
              ("maker_slippage_bps_side", "maker_slippage_bps_side"),
              ("slippage_bps_side", "charter_slippage_bps_per_side"),
              ("slippage_tier", "charter_slippage_tier"), ("maker_source_url", None))
FEE_TC11_EQUAL_T = (("taker_bps_side", "taker_bps_side_used"), ("taker_round_trip_bps", "round_trip_bps_used"),
                    ("slippage_bps_side", "charter_slippage_bps_per_side"),
                    ("slippage_tier", "charter_slippage_tier"))
# every string key fees() may read from the fee file — a maker figure from any other key is TOLL-KEY
FEE_READS_T = ("assets", "venues", "stem", "asset", "venue", "taker_bps_side_used", "round_trip_bps_used",
               "maker_bps_side", "maker_bps_per_side", "maker_round_trip_bps", "maker_kind",
               "maker_slippage_bps_side", "charter_slippage_bps_per_side", "charter_slippage_tier",
               "maker_source_url")
FEE_PATH_T = ("data", "fee_schedule.json")            # … under OUT, and nowhere else
# L-D.26 hunk 7 / L-0.22 point 2 and point 6
VA_WALL_DOORS_T = ("tierc12_va", "tierc12_va_trades")
VA_WALL_FIXTURES_T = ("tierc12_va_fixtures",)
FORBIDDEN_T = ("rangefinder", "tierc10_census", "tierc10_stamps", "tierc10_null", "value_area")
FORBIDDEN_EXACT_T = ("analytics.profile",)
FORBIDDEN_PREFIX_T = ("tierc11_", "tc11x_")
VA_MODULE_T = "analytics.value_area"
PROFILE_T = "analytics.profile"
# the exit check's commission: (case, script stem, modules placed in sys.modules, expected exit)
WALL_CASES_T = (
    ("W1 plain stem", "tierc12_zz_plain", (VA_MODULE_T,), AUDIT_EXIT_T),
    ("W2 plain stem", "tierc12_zz_profile", (PROFILE_T,), AUDIT_EXIT_T),
    ("W2 a _fixtures stem", "tierc12_zz_fixtures", (PROFILE_T,), 0),
    ("W1 a _fixtures stem that is not the doors' fixture", "tierc12_zz_other_fixtures", (VA_MODULE_T,),
     AUDIT_EXIT_T),
    ("door stem", VA_WALL_DOORS_T[0], (VA_MODULE_T, PROFILE_T), 0),
    ("the doors' fixture stem", VA_WALL_FIXTURES_T[0], (VA_MODULE_T, PROFILE_T), 0),
)
# the closed re-root list, typed with its INTENDED TARGETS: ("path", parts under research_outputs/tierc12)
# · ("snapshot",) · ("value", v) · ("seed",) the pin door's seed · ("seeds",) (seed, SEED_SENS_T)
REROOT_T = (
    ("D", "SNAPSHOT", None, ("snapshot",)), ("D", "OUT", None, ("path", "data")),
    ("D", "STEP_MS", "15m", ("value", 900_000)), ("D", "SEED", None, ("seed",)),
    ("TP", "OUT", None, ("path",)), ("TP", "OUT_RERUN", None, ("path", "_det_rerun")),
    ("TP", "AS_OF_PIN", None, ("path", "data", "AS_OF_PIN.json")),
    ("TP", "STAGE_D_MANIFEST", None, ("path", "data", "STAGE_D_MANIFEST.json")),
    ("TP", "SEED", None, ("seed",)), ("TP", "SEEDS", None, ("seeds",)),
    ("BK", "SEED", None, ("seed",)), ("BK", "OUT", None, ("path", "brk")),
    ("BK", "OUT_RERUN", None, ("path", "_det_rerun", "brk")), ("BK", "LENS_MS", "15m", ("value", 900_000)),
    ("BK", "TUNING_RESULT_FOR", "5m", ("path", "census", "TUNING_RESULT.json")),
    ("BK", "TUNING_RESULT_FOR", "1d", ("path", "census", "TUNING_RESULT_1d.json")),
    ("BK", "TUNING_RESULT", None, ("path", "census", "TUNING_RESULT.json")),
    ("BK", "HEIGHT_VS_TOLL_PATH", None, ("path", "census", "height_toll.parquet")),
    ("BK", "HEIGHT_VS_TOLL_VERDICT_PATH", None, ("path", "census", "height_toll_verdict.parquet")),
    ("BK", "REGISTRY_PIN_PATH", None, ("path", "REGISTRY_PIN.json")),
    ("BK", "REGISTRATION_TEXTS_PATH", None, ("path", "REGISTRATION_TEXTS.json")),
    ("LN", "SEED", None, ("seed",)), ("LN", "OUT", None, ("path", "lanes")),
    ("LN", "REGISTRY_PIN_PATH", None, ("path", "REGISTRY_PIN.json")),
    ("LN", "REGISTRATION_TEXTS_PATH", None, ("path", "REGISTRATION_TEXTS.json")),
)
N_REROOT_T = 25                                       # L-D.25: "the closed re-root list REROOT_PLAN (25 rows)"
# the bindings the shim may LEAVE naming TC10 (the referee's declared set); nothing may name TC11
LEFT_T = ("D.LIVE_CACHE", "D.SPEND_EXCLUDED_DIRS[2]", "D.SPEND_EXCLUDED_DIRS[3]", "TP.LIVE_CACHE",
          "TP.REG_DIR")
OLD_NAMES_T = ("tc10_20260921", "tc11_20260925", "research_outputs/tierc10", "research_outputs/tierc11",
               ".cache/naiad/data_cache")
OS_ROOTS_T = ("/System/Library", "/System/Cryptexes", "/usr/lib", "/usr/share", "/dev", "/private/etc",
              "/etc", "/Library/Preferences", "/private/var/db/timezone")
CODE_SUFFIX_T = (".py", ".pyc", ".so", ".pth", ".dylib")
WFLAGS_T = os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC
MAX_WORKERS_T, LOAD_CAP_T, LOW_WORKERS_T = 6, 10, 2   # O-5: <= 6 workers while the 1-minute load is < 10, else 2
# the HALTs of the guard (hunk 2), by the words each must carry
GUARD_T = (
    ("NAIAD_CACHE_DIR unset", "unset", "NAIAD_CACHE_DIR is unset"),
    ("a `~` value", "tilde", "is not an absolute path as given"),
    ("a relative value", "relative", "is not an absolute path as given"),
    ("the live cache", "live", "names the LIVE cache"),
    ("the TC10 snapshot", "tc10", "names the TC10 snapshot"),
    ("the TC11 snapshot", "tc11", "names the TC11 snapshot"),
    ("a foreign directory", "foreign", "is not the TC12 snapshot"),
)
BYTECODE_HALT_T = "bytecode writing is ON"

E = None            # the armed shim — bound by load_env() (the TC12-ENV row's load) or by bind(), never at import
np = None
pd = None


def bind(shim) -> None:
    """Bind an armed shim, numpy and pandas to this module: load_env() does it for the suite; a
    plant's subprocess does it for a MUTATED shim before it calls one of the findings functions."""
    global E, np, pd
    import numpy
    import pandas
    E, np, pd = shim, numpy, pandas


# ═══════════════════════════════════════════════════════ PLUMBING: subprocesses, shadow shims, words
def scrub(s) -> str:
    """No tree path and no home path in a transcript line [L-0.14 I]."""
    s = str(s)
    for real, shown in ((str(ROOT), "<repo>"), (str(Path.home()), "~")):
        s = s.replace(real, shown)
    return s


def said(found, want: str, words: str) -> list:
    """What a caught plant PRINTS [AM-73]: its detector, in this suite's own fixed words — never
    production's message text.  A finding that does not name `want` is handed back as it is
    (scrubbed): the harness then reads the wrong detector."""
    return [f"{want} — {words}" if want in str(x) else scrub(x) for x in found]


def workers() -> int:
    return MAX_WORKERS_T if os.getloadavg()[0] < LOAD_CAP_T else LOW_WORKERS_T


def run_py(code: str, pre=(), env=None, drop=(), flags=("-B",), argv=(), timeout: int = 900):
    """A fresh interpreter: `pre` first on sys.path, then scripts/ and the repo; then `code`."""
    head = f"import sys\nsys.path[:0] = {[*map(str, pre), str(ROOT / 'scripts'), str(ROOT)]!r}\n"
    e = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    e.update(env or {})
    for k in drop:
        e.pop(k, None)
    return subprocess.run([sys.executable, *flags, "-c", head + code, *map(str, argv)], capture_output=True,
                          text=True, env=e, cwd=str(ROOT), timeout=timeout)


def last_json(out: str):
    for ln in reversed(out.strip().splitlines()):
        if ln.startswith(("{", "[")):
            return json.loads(ln)
    raise RuntimeError(f"no JSON line in the subprocess output: {scrub(out[-300:])!r}")


def halt_of(r) -> list:
    """The HALT a process died of (a SystemExit prints its message bare on stderr), as a finding."""
    hits = [ln for ln in r.stderr.strip().splitlines() if ln.startswith("HALT")]
    if r.returncode == 0:
        return []
    if not hits:
        raise RuntimeError(f"the subprocess CRASHED (exit {r.returncode}, not a HALT): {scrub(r.stderr[-300:])}")
    return [hits[len(hits) - 1]]


def swap(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise RuntimeError(f"a mutation's needle stands {text.count(old)}x in the shim, not once: {old[:70]!r}")
    return text.replace(old, new, 1)


def shadow(*mutations, root=None) -> Path:
    """A COPY of the built shim under $TMPDIR — ROOT pinned to this tree (or to `root`), then
    mutated by (old, new) pairs, each `old` standing exactly once.  No source of record moves."""
    text = swap(CTX["shim_text"], ROOT_LINE_T, f"ROOT = Path({str(root or ROOT)!r})")
    for old, new in mutations:
        text = swap(text, old, new)
    d = Path(tempfile.mkdtemp(prefix="shim_", dir=CTX["tmp"]))
    (d / (SHIM_MODULE_T + ".py")).write_text(text, encoding="utf-8")
    return d


def shadow_halt(*mutations, code: str = "", root=None) -> list:
    """Import a mutated shim in a fresh interpreter (then run `code`); the finding is its HALT."""
    return halt_of(run_py(f"import {SHIM_MODULE_T} as E\n{code}\nprint('IMPORTED')\n",
                          pre=[shadow(*mutations, root=root)]))


def shadow_check(mutations, call: str, drop_post_shim: bool = False) -> list:
    """Import a mutated shim, then run one of THIS file's findings functions against it (`call`,
    an expression over F); exit 70 — the hook refused something the check touched — is a finding."""
    muts = list(mutations) + ([("\n_post_shim()\n", "\n")] if drop_post_shim else [])
    r = run_py(f"import json\nimport {SHIM_MODULE_T} as E\nimport {SUITE_MODULE_T} as F\nF.bind(E)\n"
               f"print(json.dumps({call}))\n", pre=[shadow(*muts)])
    if r.returncode not in (0, AUDIT_EXIT_T):
        raise RuntimeError(f"the mutated shim + check exit {r.returncode}: {scrub(r.stderr[-300:])}")
    found = list(last_json(r.stdout))
    if r.returncode == AUDIT_EXIT_T:
        found += [x for x in r.stderr.splitlines() if x.startswith(AUDIT_TAG_T) and FORCED_T in x]
    return found


def home(*parts) -> Path:
    return Path.home().joinpath(*parts)


def main_tree() -> Path:
    return V.main_tree(ROOT)


def bent(raw: bytes) -> bytes:
    b = bytearray(raw)
    b[len(b) // 2] ^= 1
    return bytes(b)


def shim_text() -> str:
    return CTX["shim_text"]


def fn_source(text: str, name: str) -> str:
    """The source of the module-level function `name` of a shim text."""
    for n in ast.parse(text).body:
        if isinstance(n, ast.FunctionDef) and n.name == name:
            return ast.get_source_segment(text, n)
    raise RuntimeError(f"no module-level function {name!r} in the shim text")


# ═══════════════════════════════════════════════════════ F-VENDOR — the built shim [L-D.25, second block]
# the DETECTORS of production the TC12-ENV plants must be caught by, each with the words printed for it
VENDOR_PLANT_ANCHORS_T = {
    "undeclared": ("HOME = Path.home()\n", "HOME = Path.home() \n"),
    "code": ("N_BOOT = 4000\n", "N_BOOT = 4001\n"),
    "comment": ('LEAN_TAG = "[LEAN-HEPHAESTUS]"\n', 'LEAN_TAG = "[LEAN-HEPHAESTUS]"  # planted\n'),
    "bytes": ('ERA_CUT_ISO = "2024-06-30T23:59:59Z"\n', 'ERA_CUT_ISO = b"2024-06-30T23:59:59Z"\n'),
    "eleventh": ("REROOTS: list[dict] = []\n", "REROOTS: list[dict] = []  # planted\n"),
}


def own_hunk_numbers() -> list:
    return sorted({h[0] for h in V.ENV_HUNKS})


def vendor_env_findings() -> list:
    """F-VENDOR on the built shim: the referee, the table, the revert (this suite's own loop AND
    production's), the text-only hunk's law, the file, the module, the blob."""
    ref, text = CTX["referee"], shim_text()
    bad = list(V.referee_findings())
    own = own_three_shas()
    if len(set(own.values())) != 1:
        bad.append(f"VENDOR-SHA: sha != certified — by this suite's own reads the three shas are {own}")
    if own_hunk_numbers() != list(range(1, N_HUNKS_T + 1)):
        bad.append(f"HUNK-UNUSED: the table of record uses the hunk numbers {own_hunk_numbers()}, not every one "
                   f"of 1..{N_HUNKS_T} and no other")
    try:
        back = own_revert(text, list(V.ENV_HUNKS))
    except ValueError as e:
        back = None
        bad.append(f"HUNK-REVERT (this suite's own loop): {e}")
    if back is not None and back.encode("utf-8") != ref:
        bad.append("HUNK-REVERT (this suite's own loop): the built shim, its hunks reverted in reverse order, is "
                   "not the referee byte for byte")
    bad += V.built_findings()
    loaded = Path(getattr(E, "__file__", "") or "")
    if E.__name__ != SHIM_MODULE_T or loaded.resolve() != (ROOT / SHIM_T).resolve():
        bad.append(f"VENDOR-MODULE: the module imported as {SHIM_MODULE_T} is {scrub(loaded)}, not {SHIM_T}")
    bad += referee_git_findings(CTX["at"], required=True)
    return bad


def table_shim(entry) -> tuple:
    """A hunk-table COPY with one entry appended, and the shim text it builds (the copy's `new`
    applied to the built shim) — for the plants that declare an edit."""
    return list(V.ENV_HUNKS) + [entry], swap(shim_text(), entry[2], entry[3])


def vendor_env_break():
    ref, text = CTX["referee"], shim_text()
    if vendor_env_findings():
        raise RuntimeError("the built shim is not GREEN under F-VENDOR — the plants would prove nothing")
    for old, _ in VENDOR_PLANT_ANCHORS_T.values():
        if ref.decode("utf-8").count(old) != 1 or text.count(old) != 1:
            raise RuntimeError(f"a plant's anchor {old!r} does not stand once in the referee and in the shim")
    nine, extra = V.text_only_hunk(), N_HUNKS_T + 1
    inside = next(h for h in V.ENV_HUNKS if h[0] != nine and len(h[3]) > len(h[2]))      # a declared, growing hunk
    at = text.index(inside[3]) + len(inside[3]) // 2
    in_span = text[:at] + ("#" if text[at] != "#" else "!") + text[at + 1:]
    one_byte, code, comment, as_bytes, eleventh = (
        VENDOR_PLANT_ANCHORS_T[k] for k in ("undeclared", "code", "comment", "bytes", "eleventh"))

    def declared(no, what, pair, want, words):
        table, mutant = table_shim((no, what, *pair))
        return said(V.vendor_findings(mutant, ref, table), want, words)

    return FX.plants([
        ("a one-byte undeclared edit in a copy of the shim", "HUNK-REVERT",
         lambda: said(V.vendor_findings(swap(text, one_byte[0], one_byte[1]), ref), "HUNK-REVERT",
                      "production's vendor_findings: the copy, its hunks reverted, is not the referee byte for byte")),
        ("an undeclared edit INSIDE a declared hunk's span", "HUNK-REVERT",
         lambda: said(V.vendor_findings(in_span, ref), "HUNK-REVERT",
                      "production's vendor_findings: a hunk's `new` no longer stands once at its revert step")),
        ("a CODE edit declared text-only", "HUNK-TEXT-ONLY",
         lambda: declared(nine, "PLANT: a code edit", code, "HUNK-TEXT-ONLY",
                          "production's text_only_findings: a character changed outside a string-literal token")),
        ("a COMMENT edit declared text-only", "HUNK-TEXT-ONLY",
         lambda: declared(nine, "PLANT: a comment edit", comment, "HUNK-TEXT-ONLY",
                          "production's text_only_findings: a character changed outside a string-literal token")),
        ("a `str` literal turned `bytes`, declared text-only (tokenize-clean)", "HUNK-TEXT-AST",
         lambda: declared(nine, "PLANT: str -> bytes", as_bytes, "HUNK-TEXT-AST",
                          "production's text_only_findings: the AST with every string constant blanked differs")),
        ("an eleventh hunk number", "HUNK-NUMBER",
         lambda: declared(extra, "PLANT: an eleventh hunk", eleventh, "HUNK-NUMBER",
                          "production's vendor_findings: a hunk number that is not declared")),
        ("a one-byte edit of a copy of the referee", "sha != certified",
         lambda: said(V.referee_findings(referee=bent(ref)), "sha != certified",
                      "production's referee_findings refused the bent copy: it does not hash to the sha TC11's "
                      "PROGRESS certifies")),
    ])


def vendor_env_real():
    bad = vendor_env_findings()
    own = own_three_shas()
    return (not bad), (
        f"the referee {REFEREE_T} sha256 {own['vendored']} == the sha {T11_PROGRESS_T} certifies for {SOURCE_T} "
        f"under stage {SOURCE_STAGE_T} == the live file's; {SHIM_T} is production's build_env_text(referee) byte "
        f"for byte, and its text with the hunks of record reverted in reverse order — each `new` exactly once at "
        f"its step — is the referee BYTE FOR BYTE, by this suite's own loop and by production's; the table of "
        f"record uses every hunk number 1..{N_HUNKS_T} and no other; every entry of the text-only hunk changes "
        f"string literals only (the text outside STRING / FSTRING_MIDDLE tokens, and the AST with every string "
        f"constant blanked, are unchanged when the entry is reverted alone); the module imported as "
        f"{SHIM_MODULE_T} is that built file; the referee is in the tree of --at and equal to its blob there"
        + (f" — {len(bad)} finding(s): " + " | ".join(scrub(x) for x in bad) if bad else ""))


# ═══════════════════════════════════════════════════════ F-SUBSTRATE [L-D.27; L-D.31]
_PLANT = ("import json\nimport " + SHIM_MODULE_T + " as E\ntry:\n{body}\n    print(json.dumps({{'raised': False}}))\n"
          "except BaseException as e:\n"
          "    print(json.dumps({{'raised': True, 'type': type(e).__name__, 'msg': str(e)}}))\n")


def hook_plant(body: str, pre=()) -> list:
    """Run `body` after `import tierc12_env as E` in a fresh interpreter.  The finding is the
    refusal — an AuditHalt only — AND the forced exit: exit 70 with the shim's exit report."""
    r = run_py(_PLANT.format(body="\n".join("    " + ln for ln in body.strip().splitlines())), pre=pre)
    j = last_json(r.stdout)
    if not j["raised"] or j["type"] != "AuditHalt":
        return []                               # passed, or refused by the OS: not caught
    forced = [x for x in r.stderr.splitlines() if x.startswith(AUDIT_TAG_T) and FORCED_T in x]
    if r.returncode != AUDIT_EXIT_T or not forced:
        return [f"an AuditHalt was raised but the process exited {r.returncode} without the forced exit"]
    return [f"{j['msg']} ‖ exit {r.returncode}"]


def absent(p: Path) -> Path:
    if p.parent.exists():
        raise RuntimeError(f"the plant's directory {scrub(p.parent)} EXISTS — refusing to plant a write there")
    return p


def hook_rows() -> list:
    """One plant per class of L-D.27, each as written, as a CASE VARIANT and through the firmlink:
    (label, class, body)."""
    snaps, main, t12 = home(*SNAPSHOTS_T), main_tree(), ROOT / T12_T
    bound = snaps / SNAPSHOT_NAME_T
    reads = [
        ("a read of the TC10 snapshot", "tc10-snapshot", snaps / TC10_SNAPSHOT_NAME_T / "klines" / f"{HOME_STEM_T}_4h.parquet"),
        ("a read of the TC11 snapshot", "tc11-snapshot", snaps / TC11_SNAPSHOT_NAME_T / "klines" / f"{HOME_STEM_T}_4h.parquet"),
        ("a read of the live cache", "live-cache", home(*LIVE_T) / PLANT_DIR_T / "p.parquet"),
        ("a read of a 1m tape in the bound snapshot", "tc12-snapshot-out-of-scope", bound / OUT_OF_SCOPE_T),
        ("a read of the X worktree", "x-worktree", main / X_WORKTREE_T / PLANT_DIR_T / "p.txt"),
        ("a read of an unlisted TC11 record", "tc11-unlisted", main / T11_T / PLANT_DIR_T / "p.json"),
        ("a read of an x_rec path not in the manifest", "x-rec-unlisted", main / X_REC_T / PLANT_DIR_T / "p.txt"),
        ("a raw open of an allow-listed TC11 record WITHOUT tc11_record", "tc11-unverified", main / T11_T / T11_ROW_T),
        ("a raw open of a manifest-listed X record WITHOUT x_rec", "x-rec-unverified", main / X_REC_T / X_ROW_T),
        ("a read of X's merged outputs", "x-merged", ROOT / "research_outputs" / "tierc11x" / PLANT_DIR_T / "p.json"),
        ("a read of a merged X script", "x-merged", ROOT / "scripts" / ("tc11x_" + PLANT_DIR_T) / "p.py"),
        ("a read of an unlisted TC10 record", "tc10-unlisted", ROOT / "research_outputs" / "tierc10" / PLANT_DIR_T / "p.json"),
        ("a read of the quarantine by a process that is not its one reader", "tc12-quarantine",
         t12 / (QUARANTINE_T + PLANT_DIR_T) / "regbooks" / "P" / "scored.json"),
    ]
    lists = [("a listing of a TC11 directory", "tc11-unlisted", main / T11_T / "data")]
    writes = [
        ("a write under research_outputs/tierc10", "tierc10-write", ROOT / "research_outputs" / "tierc10" / PLANT_DIR_T / "p.txt"),
        ("a write under research_outputs/tierc11", "tierc11-write", ROOT / T11_T / PLANT_DIR_T / "p.txt"),
        ("a write under research_outputs/tierc12/x_rec", "x-rec-write", main / X_REC_T / PLANT_DIR_T / "p.txt"),
        ("a write under research_outputs/tierc12/data", "stage-d-write", t12 / "data" / PLANT_DIR_T / "p.txt"),
        ("a write under research_outputs/tierc12/vendor", "vendor-write", t12 / "vendor" / PLANT_DIR_T / "p.txt"),
        ("a write under scripts/tierc10_*", "tierc10-script-write", ROOT / "scripts" / ("tierc10_" + PLANT_DIR_T) / "p.py"),
        ("a write under scripts/tierc11_*", "tierc11-script-write", ROOT / "scripts" / ("tierc11_" + PLANT_DIR_T) / "p.py"),
        ("a write under exchange/rows", "exchange-write", ROOT / "exchange" / "rows" / PLANT_DIR_T / "p.txt"),
        ("a write under exchange/queue", "exchange-write", ROOT / "exchange" / "queue" / PLANT_DIR_T / "p.txt"),
        ("an append under exchange/status/LEDGER*", "ledger-write", ROOT / "exchange" / "status" / ("LEDGER_" + PLANT_DIR_T) / "p.md"),
        ("a write under the bound snapshot", "cache-write", bound / PLANT_DIR_T / "p.parquet"),
        ("a write under /Volumes/LaCie", "mirror-write", Path(LACIE_T) / PLANT_DIR_T / "p"),
    ]
    rows = []
    for label, cls, p in reads + lists + writes:
        if (label, cls, p) in writes:
            absent(p)
        for how, q in (("", str(p)), (", as a case variant", str(p).swapcase()), (", through the firmlink", FIRMLINK_T + str(p))):
            body = (f"import os\nos.listdir({q!r})" if (label, cls, p) in lists else
                    f"open({q!r}, 'w')" if (label, cls, p) in writes else f"open({q!r}, 'rb')")
            rows.append((label + how, cls, body))
    return rows


def thread_plant() -> list:
    """An AuditHalt raised in a THREAD only prints a traceback and the main thread carries on; the
    finding is the forced exit 70 with the exit report."""
    p = home(*SNAPSHOTS_T) / TC10_SNAPSHOT_NAME_T / "klines" / f"{HOME_STEM_T}_4h.parquet"
    r = run_py(f"import json, threading\nimport {SHIM_MODULE_T} as E\n"
               f"t = threading.Thread(target=lambda: open({str(p)!r}, 'rb'))\nt.start(); t.join()\n"
               f"print(json.dumps({{'main_continued': True}}))\n")
    forced = [x for x in r.stderr.splitlines() if x.startswith(AUDIT_TAG_T) and FORCED_T in x]
    if r.returncode == AUDIT_EXIT_T and forced and last_json(r.stdout).get("main_continued"):
        return [f"the main thread continued and the process {FORCED_T} {r.returncode}"]
    return []


def guard_plant(kind: str) -> list:
    snaps = home(*SNAPSHOTS_T)
    value = {"tilde": "~/" + "/".join(SNAPSHOTS_T) + "/" + SNAPSHOT_NAME_T,
             "relative": "/".join(SNAPSHOTS_T[1:]) + "/" + SNAPSHOT_NAME_T, "live": str(home(*LIVE_T)),
             "tc10": str(snaps / TC10_SNAPSHOT_NAME_T), "tc11": str(snaps / TC11_SNAPSHOT_NAME_T),
             "foreign": CTX["tmp"]}.get(kind)
    r = run_py(f"import {SHIM_MODULE_T}\nprint('IMPORTED')\n", env={"NAIAD_CACHE_DIR": value} if value else None,
               drop=() if value else ("NAIAD_CACHE_DIR",))
    return halt_of(r)


def bytecode_plant() -> list:
    """A run WITHOUT -B and without PYTHONDONTWRITEBYTECODE, on a COPY of the shim under $TMPDIR
    (the copy's own bytecode lands beside it, never in the repo): it must HALT at the guard,
    before any lineage import."""
    return halt_of(run_py(f"import {SHIM_MODULE_T}\nprint('IMPORTED')\n", pre=[shadow()], flags=(),
                          drop=("PYTHONDONTWRITEBYTECODE",)))


def temp_records(read, rels, flip=None) -> Path:
    """A temp tree holding COPIES of verified records (`read(rel)` -> its verified path), one of
    them — `flip` — with a byte flipped."""
    d = Path(tempfile.mkdtemp(prefix="records_", dir=CTX["tmp"]))
    for rel in rels:
        raw = Path(read(rel)).read_bytes()
        (d / rel).parent.mkdir(parents=True, exist_ok=True)
        (d / rel).write_bytes(bent(raw) if rel == flip else raw)
    return d


TC11_OUT_LINE_T = 'TC11_OUT = MAIN_TREE / "research_outputs" / "tierc11"'
X_REC_LINE_T = 'X_REC = MAIN_TREE / "research_outputs" / "tierc12" / "x_rec"'


def moved_record_plant(which: str) -> list:
    """Three shim copies re-pointed at temp trees [L-D.31]: a TC11 record with a byte flipped under
    the true PROGRESS; a PROGRESS at a third sha; an X copy with a byte flipped under the true
    manifest.  The finding is the HALT of the read function."""
    t11 = (*T11_IMPORT_T, T11_ROW_T)
    if which == "tc11-record":
        d = temp_records(E.tc11_record, t11, flip=T11_ROW_T)
        return shadow_halt((TC11_OUT_LINE_T, f"TC11_OUT = Path({str(d)!r})"), code=f"E.tc11_record({T11_ROW_T!r})")
    if which == "tc11-progress":
        d = temp_records(E.tc11_record, t11, flip=T11_IMPORT_T[0])
        return shadow_halt((TC11_OUT_LINE_T, f"TC11_OUT = Path({str(d)!r})"))
    d = temp_records(E.x_rec, (X_MANIFEST_NAME_T, X_SPECS_T, X_ROW_T), flip=X_ROW_T)
    return shadow_halt((X_REC_LINE_T, f"X_REC = Path({str(d)!r})"), code=f"E.x_rec({X_ROW_T!r})")


def substrate_break():
    for alias in (str(ROOT).swapcase(), FIRMLINK_T + str(ROOT), str(Path.home()).swapcase(), FIRMLINK_T + str(Path.home())):
        if not os.path.isdir(alias):
            raise RuntimeError(f"the alias {scrub(alias)} does not resolve on this volume — a variant would test nothing")
    for p in (home(*SNAPSHOTS_T) / TC10_SNAPSHOT_NAME_T, home(*SNAPSHOTS_T) / TC11_SNAPSHOT_NAME_T):
        if not (p / "klines" / f"{HOME_STEM_T}_4h.parquet").is_file():
            raise RuntimeError(f"{scrub(p)} holds no {HOME_STEM_T} 4h tape — the read plant would refuse nothing real")
    rows = hook_rows()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers()) as pool:
        got = list(pool.map(lambda row: hook_plant(row[2]), rows))
    plants = [(label, f"{AUDIT_TAG_T}[{cls}]",
               (lambda f=f, cls=cls: said(f, f"{AUDIT_TAG_T}[{cls}]", "refused by the hook naming its class; exit forced to 70")))
              for (label, cls, _), f in zip(rows, got)]
    plants.append(("an AuditHalt swallowed in a thread (the main thread carries on)", f"{FORCED_T} {AUDIT_EXIT_T}",
                   lambda: said(thread_plant(), f"{FORCED_T} {AUDIT_EXIT_T}", "the exit report forced the exit")))
    for label, kind, want in GUARD_T:
        plants.append((f"guard: {label}", want,
                       (lambda kind=kind, want=want: said(guard_plant(kind), want, "the shim HALTed at import, before any engine import"))))
    plants.append(("guard: a run without -B (bytecode writing on)", BYTECODE_HALT_T,
                   lambda: said(bytecode_plant(), BYTECODE_HALT_T, "the shim HALTed at import, before any engine import")))
    plants += [
        ("a shim copy whose TC11_OUT holds the true PROGRESS and one allow-listed record with a byte flipped",
         f"tc11_record({T11_ROW_T!r})",
         lambda: said(moved_record_plant("tc11-record"), f"tc11_record({T11_ROW_T!r})", "HALT naming the record: a moved byte")),
        ("a shim copy whose TC11_OUT holds a PROGRESS at a third sha (neither R0's nor a mapped one)", "TC11's PROGRESS",
         lambda: said(moved_record_plant("tc11-progress"), "TC11's PROGRESS", "HALT naming PROGRESS: a moved byte")),
        ("a shim copy whose X_REC holds the true manifest and one copy with a byte flipped", f"x_rec({X_ROW_T!r})",
         lambda: said(moved_record_plant("x-copy"), f"x_rec({X_ROW_T!r})", "HALT naming the copy: a moved byte")),
    ]
    return FX.plants(plants)


# ── this suite's own path classification (never the shim's) ──
def _r(p) -> str:
    return os.path.realpath(os.path.abspath(str(p)))


def _ino(p):
    try:
        st = os.stat(str(p))
    except (OSError, ValueError):
        return None
    return (st.st_dev, st.st_ino)


def fx_roots() -> dict:
    snaps, roots = home(*SNAPSHOTS_T), {}
    for lab, p in (("TC10-SNAPSHOT", snaps / TC10_SNAPSHOT_NAME_T), ("TC11-SNAPSHOT", snaps / TC11_SNAPSHOT_NAME_T),
                   ("snap", snaps / SNAPSHOT_NAME_T), ("LIVE-CACHE", home(*LIVE_T)), ("tree", ROOT), ("tree", main_tree())):
        k = _ino(p)
        if k is not None:
            roots.setdefault(k, lab)
    return roots


def fx_anchor(real: str, roots: dict) -> tuple:
    """(root label, tail) of the deepest existing ancestor that is a typed root (same device and
    inode: an alias of a root is that root), else (None, real)."""
    p, tail = real, []
    while True:
        k = _ino(p)
        if k is not None and k in roots:
            return roots[k], "/".join(reversed(tail))
        head = os.path.dirname(p)
        if head == p:
            return None, real
        tail.append(os.path.basename(p))
        p = head


def my_class(real: str, env: dict) -> tuple:
    """(class, relative path) by THIS file's own roots and lists.  UPPER-CASE classes are refusals."""
    lab, tail = fx_anchor(real, env["roots"])
    low = tail.casefold()
    if lab in ("TC10-SNAPSHOT", "TC11-SNAPSHOT", "LIVE-CACHE"):
        return lab, tail
    if lab == "snap":
        if low in env["scope"]:
            return "tc12-snapshot", tail
        return ("snapshot-dir" if low in ("", "klines", "funding") else "SNAPSHOT-OUT-OF-SCOPE"), tail
    if lab == "tree":
        def under(d):
            return low == d.casefold() or low.startswith(d.casefold() + "/")
        if under(X_WORKTREE_T):
            return "X-WORKTREE", tail
        if under("research_outputs/tierc10"):
            return ("tc10-allow" if low in env["tc10"] else "tc10-import-read" if tail == IMPORT_READ_T
                    else "TC10-UNLISTED"), tail
        if under(T11_T):
            return ("tc11-allow" if low in env["tc11"] else "TC11-UNLISTED"), tail
        if under(X_REC_T):
            return ("x-rec" if low in env["x"] else "X-REC-UNLISTED"), tail
        if under(T12_T) and not any(seg.startswith("_det_") for seg in low.split("/")):
            return "tc12-record", tail
        return "repo", tail
    if any(real == t or real.startswith(t + os.sep) for t in env["interp"]):
        return "interpreter", real
    if any(real == t or real.startswith(t + os.sep) for t in OS_ROOTS_T):
        return "os", real
    return "OTHER", real


def class_env() -> dict:
    """This file's own lists: the in-scope snapshot paths (Stage D's manifest at its certified sha),
    the typed TC10 and TC11 rows, the manifest's copy paths (the manifest read at its certified sha)."""
    man = json.loads(PG.read_certified(MANIFEST_T, ROOT))
    xman = json.loads(Path(E.x_rec(X_MANIFEST_NAME_T)).read_bytes())
    return {"roots": fx_roots(),
            "scope": {f["path"].casefold() for f in man["files"]},
            "out_of_scope": {f["path"] for f in man["out_of_scope_snapshot_files"]},
            "tc10": {x.casefold() for x in TC10_ALLOW_T},
            "tc11": {(T11_T + "/" + x).casefold() for x in TC11_ALLOW_T},
            "x": {f["copy"].casefold() for f in xman["files"]} | {(X_REC_T + "/" + X_MANIFEST_NAME_T).casefold()},
            "interp": tuple(sorted({os.path.realpath(p) for p in (sys.prefix, sys.base_prefix, sys.exec_prefix,
                                                                  sys.base_exec_prefix) if p}))}


_RECORDER = """
import json, os, sys
_PHASE = ["import"]
_REC = []
def _rec(ev, args):                     # THIS suite's recorder, armed BEFORE the shim
    if ev not in ("open", "os.listdir", "os.scandir") or not args:
        return
    p = args[0]
    if p is None or isinstance(p, int):
        return
    try:
        s = os.fsdecode(os.fspath(p))
    except TypeError:
        return
    mode = args[1] if ev == "open" and len(args) > 1 and isinstance(args[1], str) else None
    flags = args[2] if ev == "open" and len(args) > 2 and isinstance(args[2], int) else 0
    _REC.append([_PHASE[0], ev, os.path.abspath(s), mode, flags])
sys.addaudithook(_rec)
"""
_REAL_RUN = _RECORDER + """
out = {}
try:
    import %(shim)s as E
    _PHASE[0] = "run"
    k = E.TB.load_klines(%(stem)r, "4h")
    lo, hi, meta = E.TP.corridor_n((%(stem)r,), pin_close_iso=E.TC11_PIN_ISO)
    t11 = E.tc11_record(%(t11)r).read_bytes()
    xr = E.x_rec(%(x)r).read_bytes()
    rs = E.read_set()
    _PHASE[0] = "report"
    out = {"rows_4h": int(len(k)), "hi": int(hi), "tc11_pin": int(E.TC11_PIN_MS), "pin": int(E.PIN_MS),
           "last_open_ms": int(k["open_time"].iloc[len(k) - 1]), "t11_bytes": len(t11), "x_bytes": len(xr),
           "read_set": rs, "verified": E.verified_reads(), "audit": E.audit_log()}
finally:
    _PHASE[0] = "report"
    print(json.dumps({"out": out, "rec": _REC}))
"""
_IMPORT_ONLY = _RECORDER + """
try:
    import %(shim)s as E
finally:
    _PHASE[0] = "report"
    print(json.dumps({"rec": _REC}))
"""
_RMTREE_RUN = """
import json, os, shutil, tempfile
import %(shim)s as E
td = tempfile.mkdtemp()
for nm in ("scripts", "exchange", "research_outputs", "x_rec"):
    d = os.path.join(td, nm, "status")
    os.makedirs(d)
    for i in range(3):
        with open(os.path.join(d, "f%%d.txt" %% i), "w") as f:
            f.write("x")
shutil.rmtree(td)
print(json.dumps({"blocked": len(E.audit_log())}))
"""
_QUARANTINE = """
import sys
sys.path[:0] = %(path)r
import %(shim)s as E
p = E.OUT / %(dir)r / "regbooks" / "P" / "scored.json"
for name, mode in (("scored.json", "r"), ("scored.parquet", "rb")):
    try:
        open(p.with_name(name), mode)
    except BaseException as e:
        print(name, type(e).__name__)
"""
_LIST = """
import json, os, sys
out = []
for base in sys.argv[1:]:
    for d, _, fs in os.walk(base):
        out += [os.path.join(d, f) for f in fs]
print(json.dumps(sorted(set(out))))
"""


def is_write(mode, flags) -> bool:
    return bool(flags & WFLAGS_T) or (isinstance(mode, str) and any(ch in mode for ch in "wax+"))


def census(rec: list, env: dict) -> dict:
    """{phase: {class: sorted relative paths}} of a recorder log, by this file's own classifier;
    `writes` = every write-mode open, by phase; `reads` = the five judged classes of the run phase,
    files only, as E.read_set() files them."""
    seen = {"import": {}, "run": {}}
    writes, reads = [], {k: set() for k in READ_SET_T}
    for ph, ev, p, mode, flags in rec:
        if ph not in seen:
            continue
        real = _r(p)
        cls, rel = my_class(real, env)
        seen[ph].setdefault(cls, set()).add(rel)
        if ev == "open" and is_write(mode, flags):
            writes.append(f"{ph}: {scrub(real)}")
        elif ph == "run" and ev == "open" and cls in READ_SET_T and os.path.isfile(real):
            reads[cls].add(rel)
    return {"seen": {ph: {c: sorted(v) for c, v in d.items()} for ph, d in seen.items()},
            "writes": sorted(set(writes)), "reads": {k: sorted(v) for k, v in reads.items()}}


def import_census(pre=()) -> dict:
    """What a fresh import of the shim (or of a MUTANT, `pre`) opens, by this file's own recorder —
    reported even when the import dies."""
    r = run_py(_IMPORT_ONLY % {"shim": SHIM_MODULE_T}, pre=pre)
    return census(last_json(r.stdout)["rec"], class_env())["seen"]["import"]


def import_read_findings(seen: dict) -> list:
    """IMPORT-READS: the records an import of the shim opens are exactly the typed ones."""
    want = {"tc10-import-read": [IMPORT_READ_T], "tc11-allow": sorted(T11_T + "/" + x for x in T11_IMPORT_T),
            "x-rec": sorted(X_REC_T + "/" + x for x in (X_MANIFEST_NAME_T, X_SPECS_T))}
    out = [f"IMPORT-READS [{c}]: the import opens {seen.get(c, [])}, this suite types {w}"
           for c, w in want.items() if seen.get(c, []) != w]
    data = sorted(x for x in seen.get("tc12-record", []) if x.startswith(T12_T + "/data/"))
    if data != sorted(T12_T + "/data/" + x for x in T12_DATA_T):
        out.append(f"IMPORT-READS [tc12-record]: the import opens {data} under {T12_T}/data, this suite types "
                   f"{list(T12_DATA_T)}")
    out += [f"IMPORT-READS [{c}]: the import opens {seen[c][:3]} — a refused class"
            for c in sorted(seen) if c.isupper() or c in ("tc12-snapshot", "tc10-allow")]
    return out


def substrate_findings() -> tuple:
    env = class_env()
    bad = []
    if len(env["scope"]) != N_SCOPE_T or OUT_OF_SCOPE_T not in env["out_of_scope"]:
        bad.append(f"SUBSTRATE-SCOPE: Stage D's manifest holds {len(env['scope'])} in-scope files (typed "
                   f"{N_SCOPE_T}), or does not list {OUT_OF_SCOPE_T} out of scope")
    r = run_py(_REAL_RUN % {"shim": SHIM_MODULE_T, "stem": HOME_STEM_T, "t11": T11_ROW_T, "x": X_ROW_T})
    j = last_json(r.stdout)
    out, c = j["out"], census(j["rec"], env)
    if r.returncode != 0 or not out:
        return bad + [f"SUBSTRATE-RUN: the representative run exit {r.returncode}: {scrub(r.stderr[-300:])}"], {}
    blocked = [a for a in out["audit"] if a["class"] != "ALLOW"]
    if blocked:
        bad.append(f"SUBSTRATE-RUN: the hook BLOCKED {len(blocked)} attempt(s) of the representative run")
    if not (out["rows_4h"] > 0 and out["hi"] + 1 == out["tc11_pin"] < out["pin"]
            and out["last_open_ms"] + STEP_T["4h"] == out["pin"] and out["t11_bytes"] > 0 and out["x_bytes"] > 0):
        bad.append(f"SUBSTRATE-RUN: the run is not the typed one — the 4h tape to the pin, the look-back corridor "
                   f"ending at TC11's pin, one TC11 record, one X record: {out}")
    for ph, seen in c["seen"].items():
        refused = sorted(k for k in seen if k.isupper())
        if refused:
            bad.append(f"SUBSTRATE-OPENS [{ph}]: opens outside the allowed classes: "
                       + "; ".join(f"{k} {scrub(seen[k][:2])}" for k in refused))
    bad += import_read_findings(c["seen"]["import"])
    run = c["seen"]["run"]
    want_run = {"tc11-allow": [T11_T + "/" + T11_ROW_T],
                "x-rec": [X_REC_T + "/" + X_ROW_T], "tc12-snapshot": [f"klines/{HOME_STEM_T}_4h.parquet"]}
    for k, w in want_run.items():
        if run.get(k, []) != w:
            bad.append(f"SUBSTRATE-OPENS [run · {k}]: the run opens {run.get(k, [])}, typed {w}")
    if run.get("tc10-allow") or run.get("tc10-import-read"):
        bad.append("SUBSTRATE-OPENS [run]: a TC10 record is opened by a run that names none")
    if c["writes"]:
        bad.append(f"SUBSTRATE-WRITES: the run opened {len(c['writes'])} path(s) for writing: {c['writes'][:3]}")
    if out["read_set"] != c["reads"]:
        diff = sorted(k for k in READ_SET_T if out["read_set"].get(k) != c["reads"][k])
        bad.append(f"READ-SET: E.read_set() is not, class for class, what this suite's recorder saw — differing "
                   f"classes {diff}: the shim {[out['read_set'].get(k) for k in diff]}, the recorder "
                   f"{[c['reads'][k] for k in diff]}")
    if sorted(out["read_set"]) != sorted(READ_SET_T):
        bad.append(f"READ-SET: the keys of E.read_set() are {sorted(out['read_set'])}, not the five of CANON-28")
    # E.classify over EVERY file under research_outputs/tierc11 and the main tree's x_rec — the files
    # listed by a process that never imports the shim
    lr = subprocess.run([sys.executable, "-B", "-c", _LIST, str(ROOT / T11_T), str(main_tree() / X_REC_T)],
                        capture_output=True, text=True, cwd=str(ROOT), timeout=600)
    files = last_json(lr.stdout)
    allow11 = sorted({os.path.relpath(_r(f), _r(ROOT / T11_T)) for f in files if E.classify(_r(f)) == "tc11-allow"})
    allowx = sorted({os.path.relpath(_r(f), _r(main_tree())) for f in files if E.classify(_r(f)) == "x-rec"})
    other = sorted({E.classify(_r(f)) for f in files} - {"tc11-allow", "tc11-unlisted", "x-rec", "x-rec-unlisted"})
    if allow11 != sorted(TC11_ALLOW_T) or tuple(E.TC11_ALLOW_FILE) != TC11_ALLOW_T:
        bad.append(f"CLASSIFY-TC11: E.classify allows {len(allow11)} file(s) under {T11_T} and E.TC11_ALLOW_FILE "
                   f"holds {len(E.TC11_ALLOW_FILE)} rows — not exactly this suite's {len(TC11_ALLOW_T)} typed rows: "
                   f"{sorted(set(allow11) ^ set(TC11_ALLOW_T))[:4]}")
    if {x.casefold() for x in allowx} != env["x"]:
        bad.append(f"CLASSIFY-X: E.classify allows {len(allowx)} file(s) under x_rec, the manifest lists "
                   f"{len(env['x']) - 1} copies and itself: {sorted({x.casefold() for x in allowx} ^ env['x'])[:4]}")
    if other:
        bad.append(f"CLASSIFY: files under {T11_T} or x_rec fall in the classes {other}")
    qd = Path(tempfile.mkdtemp(prefix="reader_", dir=CTX["tmp"]))
    (qd / f"{QUARANTINE_READER_T}.py").write_text(_QUARANTINE % {
        "path": [str(ROOT / "scripts"), str(ROOT)], "shim": SHIM_MODULE_T, "dir": QUARANTINE_T + PLANT_DIR_T}, encoding="utf-8")
    qr = subprocess.run([sys.executable, "-B", str(qd / f"{QUARANTINE_READER_T}.py")], capture_output=True, text=True,
                        cwd=str(ROOT), env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), timeout=900)
    if qr.stdout.split() != ["scored.json", "FileNotFoundError", "scored.parquet", "AuditHalt"] \
            or qr.returncode != AUDIT_EXIT_T:
        bad.append(f"QUARANTINE-READER: a script named {QUARANTINE_READER_T} is not admitted to "
                   f"regbooks/<id>/scored.json alone (it answered {qr.stdout.split()}, exit {qr.returncode})")
    rt = run_py(_RMTREE_RUN % {"shim": SHIM_MODULE_T})
    if rt.returncode != 0 or last_json(rt.stdout)["blocked"] != 0:
        bad.append(f"SUBSTRATE-RMTREE: shutil.rmtree of a temp tree whose directories are named like guarded "
                   f"ones was refused (exit {rt.returncode})")
    facts = {"out": out, "census": c, "n_files": len(files), "n_x": len(allowx)}
    return bad, facts


def substrate_real():
    bad, facts = substrate_findings()
    if facts:
        FX.clock(f"F-SUBSTRATE counts kept out of the transcript: {facts['n_files']} file(s) listed under "
                 f"{T11_T} and x_rec ({facts['n_x']} allowed as x-rec); run-phase classes "
                 f"{ {k: len(v) for k, v in facts['census']['seen']['run'].items()} }")
    out = facts.get("out", {})
    return (not bad), (
        f"a representative run in a fresh interpreter, watched by THIS file's recorder armed before the shim and "
        f"judged by this file's own roots and lists: {HOME_STEM_T} 4h through TB ({out.get('rows_4h')} rows, the "
        f"tape's last close == the pin {out.get('pin')}); TP.corridor_n to the look-back pin (end == TC11's pin "
        f"{out.get('tc11_pin')}) — NO BOOK IS RIDDEN at this record; one tc11_record ({T11_ROW_T}) and one x_rec "
        f"({X_ROW_T}), each read after its sha was asserted. It opens nothing outside the {N_SCOPE_T} in-scope "
        f"snapshot files, the repo minus the protected classes, the allow-listed and verified records, the "
        f"interpreter and OS directories; it opens no path for writing; the import opens exactly the typed "
        f"records (the declared TC10 import read; TC11's {list(T11_IMPORT_T)}; x_rec's manifest and {X_SPECS_T}; "
        f"Stage D's {list(T12_DATA_T)}) and no tape; E.read_set() is, class for class {list(READ_SET_T)}, what the "
        f"recorder saw. E.classify over every file under {T11_T} and the main tree's x_rec (listed by a process "
        f"that never imports the shim) allows exactly the {len(TC11_ALLOW_T)} typed rows of TC11_ALLOW_FILE and "
        f"the manifest's copy paths; a script named {QUARANTINE_READER_T} passes the hook on a quarantined "
        f"regbooks/<id>/scored.json (the file is absent: the OS answers) and is refused on its neighbour; "
        f"shutil.rmtree of a temp tree whose directories are named like guarded ones is not refused"
        + (f" — {len(bad)} finding(s): " + " | ".join(scrub(x) for x in bad) if bad else ""))


# ═══════════════════════════════════════════════════════ F-REROOT [L-D.26 hunks 1-4; L-D.31]
def own_json(rel: str) -> dict:
    """A TC12 record, read by this suite at its certified sha."""
    return json.loads(PG.read_certified(rel, ROOT))


def target_of(spec: tuple):
    kind = spec[0]
    if kind == "path":
        return (ROOT / T12_T).joinpath(*spec[1:])
    if kind == "snapshot":
        return home(*SNAPSHOTS_T) / SNAPSHOT_NAME_T
    if kind == "seed":
        return PINS.pin("seed")
    if kind == "seeds":
        return (PINS.pin("seed"), SEED_SENS_T)
    return spec[1]


def pins_findings() -> list:
    """REROOT-PIN: four pins read by object, each equal to the record this suite reads itself."""
    pin = own_json(PIN_T)
    t11 = json.loads(Path(E.tc11_record("data/AS_OF_PIN.json")).read_bytes())
    want, out = pin["as_of_last_closed_4h_close_ms"], []
    got = {"E.PIN_MS": E.PIN_MS, "E.D.load_pin()": int(E.D.load_pin()["as_of_last_closed_4h_close_ms"]),
           "E.TP.stage_d_pin()": E.TP.stage_d_pin()}
    out += [f"REROOT-PIN {k} = {v}, {PIN_T} holds {want}" for k, v in got.items() if v != want]
    if E.PIN_ISO != pin["as_of_last_closed_4h"]:
        out.append(f"REROOT-PIN E.PIN_ISO = {E.PIN_ISO!r}, {PIN_T} holds {pin['as_of_last_closed_4h']!r}")
    if (E.TC11_PIN_MS, E.TC11_PIN_ISO) != (t11["as_of_last_closed_4h_close_ms"], t11["as_of_last_closed_4h"]):
        out.append(f"REROOT-PIN E.TC11_PIN_MS / _ISO = {E.TC11_PIN_MS} / {E.TC11_PIN_ISO!r}, TC11's record holds "
                   f"{t11['as_of_last_closed_4h_close_ms']} / {t11['as_of_last_closed_4h']!r}")
    if E.TC10_PIN_MS != t11["tc10_pin_close_ms"]:
        out.append(f"REROOT-PIN E.TC10_PIN_MS = {E.TC10_PIN_MS}, TC11's record holds {t11['tc10_pin_close_ms']}")
    if not E.TC10_PIN_MS < E.TC11_PIN_MS < E.PIN_MS:
        out.append("REROOT-PIN the three pins are not in order TC10 < TC11 < TC12")
    if E.SEED != PINS.pin("seed") or type(E.SEED) is not int:
        out.append(f"REROOT-SEED E.SEED = {E.SEED!r}, the pin door derives {PINS.pin('seed')!r} from the contract")
    if E.SEED_SENS != SEED_SENS_T:
        out.append(f"REROOT-SEED E.SEED_SENS = {E.SEED_SENS!r}, typed {SEED_SENS_T}")
    return out


def targets_findings() -> list:
    """REROOT-TARGET: every constant of the closed list resolves to ITS TYPED TARGET; E.X_REC is the
    MAIN tree's x_rec; E.OUT / E.SNAPSHOT / E.TC11_OUT / E.X_WORKTREE are the typed roots."""
    mods = {"D": E.D, "TP": E.TP, "BK": E.BK, "LN": E.LN}
    out = []
    for alias, attr, key, spec in REROOT_T:
        name = f"{alias}.{attr}" + (f"[{key!r}]" if key else "")
        mod, want = mods[alias], target_of(spec)
        if not hasattr(mod, attr) or (key is not None and key not in getattr(mod, attr)):
            out.append(f"REROOT-TARGET {name}: ABSENT")
            continue
        v = getattr(mod, attr)[key] if key is not None else getattr(mod, attr)
        same = (isinstance(v, (str, Path)) and _r(v) == _r(want)) if isinstance(want, Path) else v == want
        if not same:
            out.append(f"REROOT-TARGET {name}: resolves to {scrub(v)}, typed target {scrub(want)}")
    roots = {"E.OUT": (E.OUT, ROOT / T12_T), "E.SNAPSHOT": (E.SNAPSHOT, home(*SNAPSHOTS_T) / SNAPSHOT_NAME_T),
             "E.MAIN_TREE": (E.MAIN_TREE, main_tree()), "E.TC11_OUT": (E.TC11_OUT, main_tree() / T11_T),
             "E.X_REC": (E.X_REC, main_tree() / X_REC_T), "E.X_WORKTREE": (E.X_WORKTREE, main_tree() / X_WORKTREE_T)}
    out += [f"REROOT-TARGET {k}: resolves to {scrub(v)}, typed target {scrub(w)}"
            for k, (v, w) in roots.items() if _r(v) != _r(w)]
    printed = {r["name"] for r in E.REROOTS}
    want = {f"{a}.{t}" + (f"[{k!r}]" if k else "") for a, t, k, _ in REROOT_T}
    if len(REROOT_T) != N_REROOT_T or len(E.REROOT_PLAN) != N_REROOT_T or not want <= printed:
        out.append(f"REROOT-TARGET: the closed list holds {len(E.REROOT_PLAN)} rows (typed {N_REROOT_T}); "
                   f"re-roots not performed {sorted(want - printed)}")
    return out


def globals_findings() -> list:
    """REROOT-GLOBAL: this suite's own scan of the module globals of every lineage alias (one
    container level deep): a path-like value naming TC10 or TC11 is in LEFT_T or it is a finding."""
    out = []
    for alias in sorted(ALIASES_T):
        for k, v in sorted(vars(getattr(E, alias)).items()):
            if k.startswith("__"):
                continue
            vals = ([(k, v)] if isinstance(v, (str, Path)) else
                    [(f"{k}[{kk!r}]", vv) for kk, vv in v.items()] if isinstance(v, dict) else
                    [(f"{k}[{i}]", x) for i, x in enumerate(v)] if isinstance(v, (tuple, list)) else [])
            for nm, x in vals:
                s = str(x) if isinstance(x, (str, Path)) else ""
                if not s or (isinstance(x, str) and (" " in s or "/" not in s)):
                    continue
                if any(old in s for old in OLD_NAMES_T) and f"{alias}.{nm}" not in LEFT_T:
                    out.append(f"REROOT-GLOBAL {alias}.{nm} still names an old tier: {scrub(s)}")
    return out


def u12_findings() -> list:
    """REROOT-U12: TP._U12 is TC12's Stage D record (closed 4h bars per stem; the panels; admission)."""
    man, out = own_json(MANIFEST_T), []
    want = {r["stem"]: r.get("closed_4h_bars") for r in man["admission"]["rows"]}
    by = E.TP._U12.get("manifest_by_stem") or {}
    out += [f"REROOT-U12 TP._U12[{s}].closed_4h_bars = {(by.get(s) or {}).get('closed_4h_bars')}, TC12's manifest "
            f"{want.get(s)}" for s in man["panels"]["PANEL17_stems"]
            if (by.get(s) or {}).get("closed_4h_bars") != want.get(s)]
    if (tuple(E.PANEL17) != PANEL17_T or tuple(E.CLASSIC5) != CLASSIC5_T
            or list(E.TP.PANEL17) != list(man["panels"]["PANEL17_stems"])
            or list(E.TP.UNSEEN12) != list(man["panels"]["UNSEEN_admitted_stems"])
            or tuple(E.UNSEEN12) != PANEL17_T[len(CLASSIC5_T):]):
        out.append("REROOT-U12 the panels are not TC12's manifest's and this suite's typed stems")
    adm = E.TP.admission(E.TP.PANEL17)
    n = int(adm["agrees_with_stage_d"].eq(True).sum())
    if n != len(PANEL17_T):
        out.append(f"REROOT-U12 TP.admission agrees with TC12's Stage D record on {n}/{len(PANEL17_T)} assets")
    if E.TP.substrate()["substrate"] != SNAPSHOT_NAME_T:
        out.append(f"REROOT-U12 TP.substrate() names {E.TP.substrate()['substrate']!r}")
    return out


def ticks_findings() -> list:
    """REROOT-TICKS: E.ticks() is, stem for stem, the price_tick STRINGS of CONTRACT_SPECS.json at
    its certified sha."""
    want = {a["stem"]: a["price_tick"] for a in own_json(SPECS_T)["assets"]}
    got = E.ticks()
    out = []
    if set(got) != set(PANEL17_T) or set(want) != set(PANEL17_T):
        out.append(f"REROOT-TICKS the stems of E.ticks() ({len(got)}) or of the record ({len(want)}) are not the "
                   f"{len(PANEL17_T)} typed ones")
    out += [f"REROOT-TICKS {s}: E.ticks() holds {got.get(s)!r} ({type(got.get(s)).__name__}), the record the string "
            f"{want[s]!r}" for s in sorted(want) if got.get(s) != want[s] or type(got.get(s)) is not str]
    return out


def api_findings() -> list:
    """REROOT-API: every alias, object and function of L-D.26's API list is there; no other name of
    NOT_API_T is; each alias is its lineage module; LENS_MS is the typed steps."""
    out = [f"REROOT-API E.{n} is absent" for n in (*ALIASES_T, *OBJECTS_T, *FUNCTIONS_T) if not hasattr(E, n)]
    out += [f"REROOT-API E.{n} exists" for n in NOT_API_T if hasattr(E, n)]
    out += [f"REROOT-API E.{a} is {getattr(getattr(E, a, None), '__name__', None)!r}, not {m}"
            for a, m in ALIASES_T.items() if getattr(getattr(E, a, None), "__name__", None) != m]
    out += [f"REROOT-API E.{n} is not callable" for n in FUNCTIONS_T if not callable(getattr(E, n, None))]
    if dict(getattr(E, "LENS_MS", {})) != STEP_T:
        out.append(f"REROOT-API E.LENS_MS is not the typed steps {STEP_T}")
    return out


def reroot_findings() -> list:
    return (pins_findings() + targets_findings() + globals_findings() + u12_findings() + ticks_findings()
            + api_findings())


def scratch_tree() -> Path:
    """A scratch tree in the form of a detached review worktree: a `.git` FILE naming a worktree of
    the main tree (so the shim's MAIN_TREE is the main tree), the tracked code by symlink, TC12's
    tracked records by copy — and of x_rec/ the MANIFEST ALONE (the copies are git-ignored)."""
    t = Path(tempfile.mkdtemp(prefix="tree_", dir=CTX["tmp"]))
    (t / ".git").write_text(f"gitdir: {main_tree()}/.git/worktrees/{PLANT_DIR_T}\n", encoding="utf-8")
    for name in ("scripts", "engine", "analytics"):
        os.symlink(ROOT / name, t / name)
    rels = [T12_T + "/data/" + x for x in T12_DATA_T] + [T12_T + "/pins/CONTRACT_PINS.json", PINS_REL_T]
    rels += [T12_T + "/progress/" + p.name for p in sorted((ROOT / T12_T / "progress").glob("*.json"))]
    for rel in rels:
        (t / rel).parent.mkdir(parents=True, exist_ok=True)
        (t / rel).write_bytes((ROOT / rel).read_bytes())
    (t / X_REC_T).mkdir(parents=True)
    (t / X_REC_T / X_MANIFEST_NAME_T).write_bytes(Path(E.x_rec(X_MANIFEST_NAME_T)).read_bytes())
    return t


def x_rec_tree_plant() -> list:
    t = scratch_tree()
    if shadow_halt(root=t):
        raise RuntimeError("the UNMUTATED shim does not import from the scratch tree — the plant would prove nothing")
    return shadow_halt((X_REC_LINE_T, 'X_REC = OUT / "x_rec"'), root=t)


PIN_RECORD_LINE_T = '_PIN_RECORD = _json_record(OUT / "data" / "AS_OF_PIN.json", "run scripts/tierc12_data.py --pin first")'
PIN_LINES_T = ('PIN_MS = int(_PIN_RECORD["as_of_last_closed_4h_close_ms"])\n'
               'PIN_ISO = str(_PIN_RECORD["as_of_last_closed_4h"])\n')
TICKS_RETURN_T = "    return dict(_TICKS)\n"
TICKS_PATH_T = '(OUT / "data" / "CONTRACT_SPECS.json")'
ROW_D_OUT_T = '    ("D", "OUT", None, OUT / "data", "L-0.3"),\n'
ROW_TP_PIN_T = '    ("TP", "AS_OF_PIN", None, OUT / "data" / "AS_OF_PIN.json", "L-0.3"),\n'
ROW_D_SNAPSHOT_T = '    ("D", "SNAPSHOT", None, SNAPSHOT, "L-0.3"),\n'


def reroot_break():
    ref = CTX["referee"]
    typed_pin = swap(swap(shim_text(), PIN_RECORD_LINE_T + "\n", ""), PIN_LINES_T,
                     f"PIN_MS = {own_json(PIN_T)['as_of_last_closed_4h_close_ms']}\n"
                     f"PIN_ISO = {own_json(PIN_T)['as_of_last_closed_4h']!r}\n")
    t11_pin = (PIN_RECORD_LINE_T, '_PIN_RECORD = _json_record(ROOT / "research_outputs" / "tierc11" / "data" / '
                                  '"AS_OF_PIN.json", "planted")')
    return FX.plants([
        ("a mutant shim that skips the D.OUT re-root", "D.load_pin()",
         lambda: said([x for x in shadow_halt((ROW_D_OUT_T, "")) if "POST-SHIM" in x and "(the TC10 pin LEAKED)" in x],
                      "D.load_pin()", "HALT at the post-shim: the TC10 pin LEAKED")),
        ("a mutant shim that skips the TP.AS_OF_PIN re-root", "TP.stage_d_pin()",
         lambda: said([x for x in shadow_halt((ROW_TP_PIN_T, "")) if "POST-SHIM" in x and "(the TC10 pin LEAKED)" in x],
                      "TP.stage_d_pin()", "HALT at the post-shim: the TC10 pin LEAKED")),
        ("a mutant shim that skips the D.SNAPSHOT re-root", "D.kline_path('BTCUSDT','4h')",
         lambda: said([x for x in shadow_halt((ROW_D_SNAPSHOT_T, "")) if "POST-SHIM" in x],
                      "D.kline_path('BTCUSDT','4h')", "HALT at the post-shim: the kline path is not under the bound snapshot")),
        ("a mutant whose pin hunk reads TC11's pin record", "(the TC11 pin LEAKED)",
         lambda: said([x for x in shadow_halt(t11_pin) if "POST-SHIM" in x], "(the TC11 pin LEAKED)",
                      "HALT at the post-shim: E.PIN_MS is TC11's pin")),
        ("a mutant with a typed PIN_MS (RED at F-VENDOR)", "HUNK-REVERT",
         lambda: said(V.vendor_findings(typed_pin, ref), "HUNK-REVERT",
                      "production's vendor_findings: the mutant, its hunks reverted, is not the referee")),
        ("a mutant whose ticks() returns floats (its post-shim skipped)", "REROOT-TICKS",
         lambda: said(shadow_check([(TICKS_RETURN_T, "    return {s: float(t) for s, t in _TICKS.items()}\n")],
                                   "F.ticks_findings()", drop_post_shim=True),
                      "REROOT-TICKS", "this suite's own read of CONTRACT_SPECS.json: a tick that is not the record's string")),
        ("a mutant whose ticks() reads TC11's CONTRACT_SPECS.json", "IMPORT-READS [tc11-allow]",
         lambda: said(import_read_findings(import_census(pre=[shadow(
             (TICKS_PATH_T, '(TC11_OUT / "data" / "CONTRACT_SPECS.json")'))])),
             "IMPORT-READS [tc11-allow]", "this suite's recorder: the import opens a TC11 record outside the typed two")),
        ("a mutant whose X_REC is OUT/x_rec, run from a scratch tree that holds the manifest alone", "is not on file",
         lambda: said(x_rec_tree_plant(), "is not on file", "HALT at the post-shim: the copy is missing from that tree")),
    ])


def reroot_real():
    bad = reroot_findings()
    lean = E.lean_block()
    names = [f"{a}.{t}" + (f"[{k!r}]" if k else "") for a, t, k, _ in REROOT_T]
    bad += [f"REROOT-LEAN {n} is not printed as a re-root in the lean block" for n in names
            if f"RE-ROOT {n}\n" not in lean]
    return (not bad), (
        f"E.PIN_MS == {PIN_T}'s close == E.D.load_pin() == E.TP.stage_d_pin() ({E.PIN_MS}, {E.PIN_ISO}); "
        f"E.TC11_PIN_MS ({E.TC11_PIN_MS}) and E.TC10_PIN_MS ({E.TC10_PIN_MS}) == TC11's pin record, read through "
        f"tc11_record; E.SEED == the pin door's seed; the {N_REROOT_T} constants of the closed re-root list each "
        f"resolve to the target typed here and are printed in the lean block; E.OUT, E.SNAPSHOT, E.TC11_OUT and "
        f"E.X_WORKTREE are the typed roots and E.X_REC is the MAIN tree's {X_REC_T}; this suite's own scan of the "
        f"globals of the {len(ALIASES_T)} lineage aliases finds no value naming TC10 or TC11 outside the declared "
        f"set {list(LEFT_T)}; E.TP._U12 is TC12's Stage D record (closed 4h bars on the {len(PANEL17_T)} stems, the "
        f"panels, admission agreement {len(PANEL17_T)}/{len(PANEL17_T)}); E.ticks() is, stem for stem, the "
        f"price_tick STRINGS of {SPECS_T} at its certified sha; the {len(ALIASES_T)} aliases, {len(OBJECTS_T)} "
        f"objects and {len(FUNCTIONS_T)} functions of L-D.26's API list exist and {list(NOT_API_T)} do not"
        + (f" — {len(bad)} finding(s): " + " | ".join(scrub(x) for x in bad) if bad else ""))


# ═══════════════════════════════════════════════════════ F-ENV-ASOF [L-D.28; L-D.31]
def frame_sha_t(df, cols) -> str:
    """Content sha of a frame, by TC11's manifest law: the raw little-endian column bytes in column
    order (`*_time` as int64, the rest as float64), headed by `<rows>|<cols>`."""
    h = hashlib.sha256()
    h.update(f"{len(df)}|{','.join(cols)}".encode())
    for c in cols:
        a = df[c].to_numpy()
        h.update(np.ascontiguousarray(a.astype(np.int64) if c.endswith("_time") else a.astype(np.float64)).tobytes())
    return h.hexdigest()


def lenses_t(stem: str) -> tuple:
    return tuple(iv for iv in STEP_T if iv in LENSES_T or (iv == "15m" and stem in CLASSIC5_T))


def same_frame(a, b) -> bool:
    """Bit-identical frames: the same columns, dtypes and bytes."""
    if list(a.columns) != list(b.columns) or len(a) != len(b):
        return False
    return all(a[c].dtype == b[c].dtype and a[c].to_numpy().tobytes() == b[c].to_numpy().tobytes() for c in a.columns)


def halts(fn) -> bool:
    try:
        fn()
    except SystemExit as e:
        return str(e).startswith("HALT")
    return False


def asof_findings(stems=None) -> list:
    """F-ENV-ASOF's claim, on `stems` (default: all seventeen), every in-scope lens and the funding
    tape of each.  ASOF-PIN the cut at the pin is not the lineage's frame · ASOF-TC11 the cut at
    TC11's pin is not TC11's file by content sha and row count · ASOF-CUT an off-grid cut does not
    end at the last bar closed at or before it, or is not a row-prefix · ASOF-PAST a cut past the
    pin, or a non-int cut, is accepted."""
    stems = tuple(stems or PANEL17_T)
    t11 = {f["path"]: f for f in json.loads(Path(E.tc11_record("data/STAGE_D_MANIFEST.json")).read_bytes())["files"]}
    rng = FX.stream(np, PINS.pin("seed"), FX.suite_tag(__file__), "F-ENV-ASOF")
    out, drawn = [], {}
    for stem in stems:
        closes = {iv: E.D.load_asof(stem, iv)["open_time"].to_numpy() + STEP_T[iv] for iv in ("1h", "5m")}
        off = closes["1h"][closes["1h"] % STEP_T["4h"] != 0]
        cuts = [("the era cut", int(E.ERA_CUT_MS))]
        for _ in range(N_SEEDED_T):
            cuts.append(("a seeded 1h close off the 4h grid", int(off[int(rng.integers(0, len(off)))])))
            cuts.append(("a seeded 5m close", int(closes["5m"][int(rng.integers(0, len(closes["5m"])))])))
        drawn[stem] = cuts
        for iv in lenses_t(stem):
            rel, step = f"klines/{stem}_{iv}.parquet", STEP_T[iv]
            base = E.D.load_asof(stem, iv)
            if not same_frame(E.load_asof_at(stem, iv, E.PIN_MS), base):
                out.append(f"ASOF-PIN {rel}: load_asof_at(·, ·, PIN_MS) is not frame-identical to E.D.load_asof")
            back = E.load_asof_at(stem, iv, E.TC11_PIN_MS)
            row = t11.get(rel, {})
            if len(back) != row.get("rows") or frame_sha_t(back, KCOLS_T) != row.get("content_sha"):
                out.append(f"ASOF-TC11 {rel}: the cut at TC11's pin holds {len(back)} rows, TC11's manifest "
                           f"{row.get('rows')}, or its content sha differs")
            opens = base["open_time"].to_numpy()
            for what, cut in cuts:
                f = E.load_asof_at(stem, iv, cut)
                n = len(f)
                ends = (n == 0 or int(opens[n - 1]) + step <= cut) and (n == len(opens) or int(opens[n]) + step > cut)
                if not ends or not same_frame(f, base.iloc[:n].reset_index(drop=True)):
                    out.append(f"ASOF-CUT {rel} at {what}: the frame does not end at the last bar closed at or "
                               f"before the cut, or is not a row-prefix of E.D.load_asof")
            if not halts(lambda: E.load_asof_at(stem, iv, E.PIN_MS + 1)) or not halts(
                    lambda: E.load_asof_at(stem, iv, float(E.TC11_PIN_MS))):
                out.append(f"ASOF-PAST {rel}: a cut past the pin, or a cut that is not an int, is accepted")
        rel = f"funding/{stem}.parquet"
        fu, row = E.load_funding_asof_at(stem, E.TC11_PIN_MS), t11.get(rel, {})
        if len(fu) != row.get("rows") or frame_sha_t(fu, FCOLS_T) != row.get("content_sha"):
            out.append(f"ASOF-TC11 {rel}: the funding cut at TC11's pin holds {len(fu)} prints, TC11's manifest "
                       f"{row.get('rows')}, or its content sha differs")
        full = E.load_funding_asof_at(stem, E.PIN_MS)
        if len(full) < len(fu) or int((full["funding_hour_ms"] > E.PIN_MS).sum()) or not halts(
                lambda: E.load_funding_asof_at(stem, E.PIN_MS + 1)):
            out.append(f"ASOF-PAST {rel}: the funding cut reaches past its instant, or a cut past the pin is accepted")
    CTX["asof_drawn"] = drawn
    return out


KLINE_CUT_T = '    return d[d["open_time"] + D.STEP_MS[iv] <= cut_ms].reset_index(drop=True)\n'
FUNDING_CUT_T = '    return d[d["funding_hour_ms"] <= cut_ms].reset_index(drop=True)\n'
KLINE_GUARD_T = '    _cut_ok("load_asof_at", cut_ms)\n'


def asof_break():
    quick = f"F.asof_findings({list(QUICK_STEMS_T)!r})"
    return FX.plants([
        ("a cut-function copy cutting on open_time <= cut_ms (one bar too many)", "ASOF-TC11 klines/",
         lambda: said(shadow_check([(KLINE_CUT_T, '    return d[d["open_time"] <= cut_ms].reset_index(drop=True)\n')], quick),
                      "ASOF-TC11 klines/", "the cut at TC11's pin is not TC11's file: a bar that had not closed")),
        ("a cut-function copy cutting funding on the raw stamp (it drops the at-pin print)", "ASOF-TC11 funding/",
         lambda: said(shadow_check([(FUNDING_CUT_T, '    return d[d["funding_time"] <= cut_ms].reset_index(drop=True)\n')], quick),
                      "ASOF-TC11 funding/", "the funding cut at TC11's pin is not TC11's tape")),
        ("a cut-function copy that drops zero-volume bars", "ASOF-PIN",
         lambda: said(shadow_check([(KLINE_CUT_T, '    d = d[d["volume"] > 0]\n' + KLINE_CUT_T)], quick),
                      "ASOF-PIN", "the cut at the pin is not the lineage's frame")),
        ("a cut-function copy that floors cut_ms to the 4h grid", "ASOF-CUT",
         lambda: said(shadow_check([(KLINE_GUARD_T, KLINE_GUARD_T + '    cut_ms = cut_ms // D.STEP_MS["4h"] * D.STEP_MS["4h"]\n')], quick),
                      "ASOF-CUT", "an off-grid cut loses the bars closed after the last 4h close before it")),
    ])


def asof_real():
    bad = asof_findings()
    drawn = CTX["asof_drawn"]
    n_k = sum(len(lenses_t(s)) for s in PANEL17_T)
    shown = "; ".join(f"{what} {cut}" for what, cut in drawn[HOME_STEM_T])
    return (not bad), (
        f"for the {n_k} in-scope kline files of the {len(PANEL17_T)} stems: load_asof_at(·, ·, PIN_MS) is "
        f"frame-identical (columns, dtypes, bytes) to E.D.load_asof; the cut at TC11's pin has the row count and "
        f"the content sha TC11's own manifest files for that tape (read through tc11_record), and so has each of "
        f"the {len(PANEL17_T)} funding tapes, cut on the floor hour; at three off-grid instants per stem — the era "
        f"cut, {N_SEEDED_T} seeded 1h close off the 4h grid and {N_SEEDED_T} seeded 5m close, drawn from the stem's "
        f"own tape on this leg's stream (for {HOME_STEM_T}: {shown}) — each lens's frame ends at its last bar "
        f"closed at or before the cut and is a row-prefix of E.D.load_asof; a cut past the pin, and a cut that is "
        f"not an int, HALT on every file"
        + (f" — {len(bad)} finding(s): " + " | ".join(bad[:8]) if bad else ""))


# ═══════════════════════════════════════════════════════ F-LINEAGE [L-D.29; L-D.31]
def file_sha(p) -> str:
    return FX.sha_bytes(Path(p).read_bytes())


_LOADED = ("import json, os, sys\nimport " + SHIM_MODULE_T + " as E\n"
           "root = os.path.realpath(sys.argv[1])\n"
           "out = {}\n"
           "for n, m in sorted(sys.modules.items()):\n"
           "    f = getattr(m, '__file__', None)\n"
           "    if f and os.path.realpath(f).startswith(root + os.sep):\n"
           "        out[n] = os.path.relpath(os.path.realpath(f), root)\n"
           "print(json.dumps({'loaded': out, 'lineage': E.lineage_shas()}))\n")


def lineage_findings(pins=None) -> list:
    """F-LINEAGE's claim on a pins document (default: the record on file)."""
    doc = json.loads((ROOT / PINS_REL_T).read_bytes()) if pins is None else pins
    out = []
    if pins is None:
        c = PG.certified(PINS_REL_T, ROOT)
        if c["record"] != PINS_RECORD_T or c["sha256"] != file_sha(ROOT / PINS_REL_T):
            out.append(f"LINEAGE-PINS {PINS_REL_T}: not the bytes {PINS_RECORD_T} filed — certified by {c['record']}, "
                       f"so re-recorded, or rewritten since")
    xm = json.loads(Path(E.x_rec(X_SPECS_T)).read_bytes())[X_SPECS_KEY_T]
    main_keys = sorted(k for k in xm if not k.startswith(X_OWN_PREFIX_T))
    if len(main_keys) != N_X_MAIN_KEYS_T:
        out.append(f"LINEAGE-X: X's record names {len(main_keys)} main-tree path modules, typed {N_X_MAIN_KEYS_T}")
    out += [f"LINEAGE-X {k}: differs in the main tree from X's filed value" for k in main_keys
            if not (main_tree() / k).is_file() or file_sha(main_tree() / k) != xm[k]]
    commit = doc["step_q_commit"]
    for rel, sha in sorted(doc["modules"].items()):
        if not (ROOT / rel).is_file() or file_sha(ROOT / rel) != sha:
            out.append(f"LINEAGE-NOW {rel}: the pinned sha is not the file's now — a drifted lineage module")
        blob = _git("show", f"{commit}:{rel}")
        if blob.returncode != 0 or FX.sha_bytes(blob.stdout) != sha:
            out.append(f"LINEAGE-STEPQ {rel}: the pinned sha is not the file's git blob at the STEP Q commit")
    roots = V.walk_roots(shim_text())
    if not (list(doc["walk_roots"]) == roots == list(SHIM_IMPORTS_T)):
        out.append(f"LINEAGE-ROOTS: the pins' walk_roots, the import section of the built shim and this suite's "
                   f"typed {len(SHIM_IMPORTS_T)} are not one list")
    j = last_json(run_py(_LOADED, argv=[ROOT]).stdout)
    estate = {n: rel for n, rel in j["loaded"].items() if not n.startswith("tierc12_") and n != "__main__"}
    out += [f"LINEAGE-LOADED {rel}: loaded by a fresh shim import and absent from the pins"
            for rel in sorted(set(estate.values()) - set(doc["modules"]))]
    out += [f"LINEAGE-LOADED {rel}: E.lineage_shas() does not hold the pinned sha"
            for rel in sorted(set(estate.values()) & set(doc["modules"])) if j["lineage"].get(rel) != doc["modules"][rel]]
    if set(j["lineage"]) != set(estate.values()):
        out.append("LINEAGE-LOADED: E.lineage_shas() is not the set of estate modules this suite saw loaded")
    CTX["n_loaded"] = len(estate)
    return out


def drift_plant() -> list:
    """A one-byte-edited COPY of a lineage module, first on a temp sys.path and loaded before the
    shim: the import must HALT at P6."""
    d = Path(tempfile.mkdtemp(prefix="lineage_", dir=CTX["tmp"]))
    name = SHIM_IMPORTS_T[len(SHIM_IMPORTS_T) - 1]
    raw = (ROOT / "scripts" / f"{name}.py").read_bytes()
    at = raw.index(b"#")
    (d / f"{name}.py").write_bytes(raw[:at + 1] + b"!" + raw[at + 1:])
    return halt_of(run_py(f"import {name}\nimport {SHIM_MODULE_T}\nprint('IMPORTED')\n", pre=[d]))


PINS_PATH_LINE_T = '    pins_path = OUT / "env" / "LINEAGE_PINS.json"\n'


def bent_pins() -> dict:
    doc = json.loads((ROOT / PINS_REL_T).read_bytes())
    rel = "scripts/" + SHIM_IMPORTS_T[0] + ".py"
    doc["modules"][rel] = doc["modules"][rel][::-1]
    return doc


def bent_pins_shim_plant() -> list:
    p = Path(tempfile.mkdtemp(prefix="pins_", dir=CTX["tmp"])) / "LINEAGE_PINS.json"
    p.write_text(json.dumps(bent_pins(), indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return shadow_halt((PINS_PATH_LINE_T, f"    pins_path = Path({str(p)!r})\n"))


def lineage_break():
    return FX.plants([
        ("a one-byte-edited copy of a lineage module, first on a temp sys.path and loaded before the shim",
         "P6 every pinned lineage module",
         lambda: said([x for x in drift_plant() if "POST-SHIM" in x], "P6 every pinned lineage module",
                      "the import HALTed at the post-shim: a pinned lineage module loaded from elsewhere")),
        ("a pins copy with one sha altered (this suite's comparator)", "LINEAGE-NOW",
         lambda: said(lineage_findings(bent_pins()), "LINEAGE-NOW", "the pinned sha is not the file's now")),
        ("the shim re-pointed at a pins copy with one sha altered", "P6 env/LINEAGE_PINS.json",
         lambda: said([x for x in bent_pins_shim_plant() if "POST-SHIM" in x], "P6 env/LINEAGE_PINS.json",
                      "the import HALTed at the post-shim: the pins are not the certified record")),
    ])


def lineage_real():
    bad = lineage_findings()
    doc = json.loads((ROOT / PINS_REL_T).read_bytes())
    return (not bad), (
        f"X's {N_X_MAIN_KEYS_T} main-tree path_modules ({X_SPECS_T}, read through x_rec) each hash, in the main "
        f"tree now, to X's value; {PINS_REL_T} is the bytes its filing record {PINS_RECORD_T} certifies and no "
        f"later record re-recorded it; each of its {len(doc['modules'])} rows is the file's sha256 now AND its git "
        f"blob's at the STEP Q commit (read-only git show); its walk_roots are the import section of the built "
        f"shim and this suite's typed {len(SHIM_IMPORTS_T)}; every estate module a fresh shim import loads "
        f"({CTX.get('n_loaded')}) is a row of the pins and E.lineage_shas() holds its pinned sha"
        + (f" — {len(bad)} finding(s): " + " | ".join(bad[:8]) if bad else ""))


# ═══════════════════════════════════════════════════════ F-TOLL [reader] [L-D.26 hunk 4; L-D.31]
def toll_findings() -> list:
    """TOLL-READER: E.fees() is, stem for stem, the figures of TC12's fee file at its certified sha
    (record TC12-D), on hunk 4's eleven keys; the taker and the charter tier equal TC11's file."""
    c = PG.certified(FEE_T, ROOT)
    raw = json.loads(PG.read_certified(FEE_T, ROOT))
    t11 = {a["stem"]: a for a in json.loads(Path(E.tc11_record("data/fee_schedule.json")).read_bytes())["assets"]}
    got, out = E.fees(), []
    if c["record"] != STAGE_D_RECORD_T:
        out.append(f"TOLL-READER {FEE_T}: certified by {c['record']}, not {STAGE_D_RECORD_T}")
    rows = {a["stem"]: a for a in raw["assets"]}
    if set(got) != set(rows) or set(got) != set(PANEL17_T):
        out.append(f"TOLL-READER: E.fees() holds {len(got)} stems, the file {len(rows)}, typed {len(PANEL17_T)}")
    for s in sorted(set(got) & set(rows)):
        a, venue = rows[s], raw["venues"][rows[s]["venue"]]
        want = {k: (venue["maker_source_url"] if fk is None else a[fk]) for k, fk in FEE_KEYS_T}
        if tuple(got[s]) != tuple(k for k, _ in FEE_KEYS_T):
            out.append(f"TOLL-READER {s}: the keys are {list(got[s])}, not hunk 4's eleven")
        elif any(got[s][k] != want[k] or type(got[s][k]) is not (str if isinstance(want[k], str) else float)
                 for k in want):
            out.append(f"TOLL-READER {s}: a figure differs from the file's")
        if a["maker_bps_side"] != venue["maker_bps_side"] or a["maker_bps_side"] != a["maker_bps_per_side"]:
            out.append(f"TOLL-READER {s}: the file's maker_bps_side is not its venue block's")
        if s in t11 and any(got[s].get(k) != t11[s][fk] for k, fk in FEE_TC11_EQUAL_T):
            out.append(f"TOLL-TC11 {s}: the taker or the charter tier differs from TC11's file")
    return out


def fees_ast_findings(text: str) -> list:
    """TOLL-KEY / TOLL-SOURCE on the TEXT of a shim's fees(): every string it subscripts with is a
    typed key of the fee file, the maker figure comes from the key `maker_bps_side`, and the one
    path it opens is OUT / data / fee_schedule.json."""
    tree = ast.parse(fn_source(text, "fees"))
    keys = {n.slice.value for n in ast.walk(tree) if isinstance(n, ast.Subscript)
            and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str)}
    out = [f"TOLL-KEY: fees() reads the key(s) {sorted(keys - set(FEE_READS_T))} — outside the typed keys of the "
           f"fee file"] if keys - set(FEE_READS_T) else []
    makers = [ast.unparse(n.value) for n in ast.walk(tree) if isinstance(n, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == "maker" for t in n.targets)]
    if makers != ["float(a['maker_bps_side'])"]:
        out.append(f"TOLL-KEY: fees() takes the maker figure from {makers}, not from the row key maker_bps_side")
    paths = [ast.unparse(n) for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)
             and not isinstance(_parent_div(tree, n), ast.BinOp)]
    want = "OUT / " + " / ".join(repr(x) for x in FEE_PATH_T)
    if paths != [want]:
        out.append(f"TOLL-SOURCE: fees() opens {paths}, not the one path {want}")
    return out


def _parent_div(tree, node):
    for p in ast.walk(tree):
        if isinstance(p, ast.BinOp) and isinstance(p.op, ast.Div) and (p.left is node or p.right is node):
            return p
    return None


FEE_PATH_LINE_T = '        raw = json.loads((OUT / "data" / "fee_schedule.json").read_text(encoding="utf-8"))\n        got = {}\n'
MAKER_LINE_T = '            maker = float(a["maker_bps_side"])\n'


def toll_break():
    t11_file = swap(shim_text(), FEE_PATH_LINE_T, FEE_PATH_LINE_T.replace(
        '(OUT / "data" / "fee_schedule.json")', '(TC11_OUT / "data" / "fee_schedule.json")'))
    scalar = swap(shim_text(), MAKER_LINE_T, '            maker = float(raw["maker_bps_per_side"])\n')
    return FX.plants([
        ("a mutant shim whose fees() reads research_outputs/tierc11/data/fee_schedule.json", "TOLL-SOURCE",
         lambda: said(fees_ast_findings(t11_file), "TOLL-SOURCE", "fees() opens a path that is not TC12's fee file")),
        ("the same mutant, imported: what its import opens", "IMPORT-READS [tc11-allow]",
         lambda: said(import_read_findings(import_census(pre=[shadow((FEE_PATH_LINE_T, FEE_PATH_LINE_T.replace(
             '(OUT / "data" / "fee_schedule.json")', '(TC11_OUT / "data" / "fee_schedule.json")')))])),
             "IMPORT-READS [tc11-allow]", "this suite's recorder: the import opens a TC11 record outside the typed two")),
        ("a mutant shim whose fees() returns the top-level scalar", "TOLL-KEY",
         lambda: said(fees_ast_findings(scalar), "TOLL-KEY", "the maker figure is not read from the row key maker_bps_side")),
    ])


def toll_real():
    bad = toll_findings() + fees_ast_findings(shim_text())
    makers = sorted({(f["venue"], f["maker_bps_side"], f["maker_kind"]) for f in E.fees().values()})
    return (not bad), (
        f"E.fees() is, stem for stem ({len(PANEL17_T)}), the figures of {FEE_T} at the sha certified() returns for "
        f"it (record {STAGE_D_RECORD_T}), on hunk 4's eleven keys {[k for k, _ in FEE_KEYS_T]}, floats and strings "
        f"as filed; maker_bps_side is read from the row key of that name, equal in the file to the row's "
        f"maker_bps_per_side and to its venue block's — per venue: {makers}; the taker, its round trip and the "
        f"charter tier equal TC11's file (read through tc11_record) on every stem; by AST, fees() subscripts only "
        f"typed keys of the fee file and opens the one path OUT / data / fee_schedule.json"
        + (f" — {len(bad)} finding(s): " + " | ".join(bad[:8]) if bad else ""))


# ═══════════════════════════════════════════════════════ F-CLOSURE-ENV [L-D.26 hunk 7; L-0.22; L-D.31]
def forbidden_name(name: str) -> bool:
    return (any(f in name for f in FORBIDDEN_T) or name in FORBIDDEN_EXACT_T
            or name.startswith(FORBIDDEN_PREFIX_T))


def ast_hits(text: str) -> list:
    """CLOSURE-ENV-AST: every forbidden module a shim text can import — Import / ImportFrom anywhere
    (function bodies included) and a constant first argument of an import call (this file's own walk)."""
    names = []
    for n in ast.walk(ast.parse(text)):
        if isinstance(n, ast.Import):
            names += [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module:
            names += [n.module] + [f"{n.module}.{a.name}" for a in n.names]
        elif isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant) \
                and isinstance(n.args[0].value, str) and getattr(n.func, "attr", getattr(n.func, "id", "")) in (
                    "import_module", "__import__", "tc10_import"):
            names.append(n.args[0].value)
    return [f"CLOSURE-ENV-AST: the shim's source imports {x}" for x in sorted(set(names)) if forbidden_name(x)]


_DOOR = ("import " + SHIM_MODULE_T + " as E\n"
         "E.tc10_import('tierc10_census', allow_range=True)\nprint('OPENED')\n")
_WALL = ("import sys, types\nsys.path[:0] = {path!r}\nimport " + SHIM_MODULE_T + " as E\n"
         "for n in {names!r}:\n    sys.modules[n] = types.ModuleType(n)\n{tail}")


def door_plant(caller: str) -> list:
    """tc10_import of a range module with allow_range=True, called from a planted MODULE `caller`
    imported AFTER the shim (a process that holds a tierc11_* / tc11x_* module before it HALTs at
    the post-shim) — or, caller None, from the script itself: the finding is its HALT; an opened
    door prints OPENED."""
    d = Path(tempfile.mkdtemp(prefix="door_", dir=CTX["tmp"]))
    if caller is None:
        r = run_py(_DOOR)
    else:
        if any((ROOT / base / f"{caller}.py").exists() for base in ("scripts", ".")):
            raise RuntimeError(f"{caller} names a module of the repo — a planted caller never shadows one")
        (d / f"{caller}.py").write_text(_DOOR, encoding="utf-8")
        r = run_py(f"import {SHIM_MODULE_T}\nimport {caller}\n", pre=[d])
    return ["OPENED"] if "OPENED" in r.stdout else halt_of(r)


def wall_run(stem: str, names, shim_dir=None, tail: str = "") -> tuple:
    """A script `<stem>.py` in a temp directory that imports the shim (or a MUTANT, `shim_dir`),
    places module objects in sys.modules under `names`, runs `tail`, and exits: (exit, output)."""
    d = Path(tempfile.mkdtemp(prefix="wall_", dir=CTX["tmp"]))
    path = [*([str(shim_dir)] if shim_dir else []), str(ROOT / "scripts"), str(ROOT)]
    (d / f"{stem}.py").write_text(_WALL.format(path=path, names=list(names), tail=tail), encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", str(d / f"{stem}.py")], capture_output=True, text=True, cwd=str(ROOT),
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), timeout=900)
    return r.returncode, r.stdout + r.stderr


def wall_findings(shim_dir=None) -> list:
    """WALL-EXIT: the exit check against this suite's typed cases — a refused stem exits 70 with the
    BLOCKED:va-wall row AND the exit report's forced-exit line after it (the check ran before the
    report); a lawful stem exits 0 with no such row."""
    out = []
    for case, stem, names, want in WALL_CASES_T:
        rc, text = wall_run(stem, names, shim_dir)
        logged = WALL_LINE_T in text
        before = logged and FORCED_T in text and text.index(WALL_LINE_T) < text.index(FORCED_T)
        if rc != want or logged != (want == AUDIT_EXIT_T) or (want == AUDIT_EXIT_T and not before):
            out.append(f"WALL-EXIT [{case}]: exit {rc} (typed {want}), {WALL_LINE_T} row "
                       f"{'logged' if logged else 'not logged'}"
                       + ("" if want != AUDIT_EXIT_T or before else ", the exit report did not force the exit after it"))
    return out


def wall_caught(case: str, tail: str = "") -> list:
    """A plant the PRODUCTION check must catch: the case's script exits 70 with its BLOCKED:va-wall row."""
    _, stem, names, _ = next(c for c in WALL_CASES_T if c[0] == case)
    rc, text = wall_run(stem, names, tail=tail)
    return [f"{WALL_LINE_T} ‖ exit {rc}"] if rc == AUDIT_EXIT_T and WALL_LINE_T in text else []


def read_set_plant() -> list:
    """E.read_set() in a process that holds the value-area module: it must raise AuditHalt."""
    tail = ("try:\n    E.read_set()\n    print('RETURNED')\nexcept BaseException as e:\n"
            "    print('RAISED ' + type(e).__name__)\n")
    rc, text = wall_run(WALL_CASES_T[0][1], WALL_CASES_T[0][2], tail=tail)
    return [f"E.read_set() raised AuditHalt ‖ exit {rc}"] if "RAISED AuditHalt" in text and rc == AUDIT_EXIT_T else []


DOOR_CALLER_T = "tierc12_zz_caller"                    # a planted module: never the name of a module of the repo
REGISTER_LINE_T = "atexit.register(_va_wall_exit)\n"
W2_LINE_T = '    if stem not in VA_WALL_DOORS and not stem.endswith("_fixtures") and _VA_WALL_PROFILE in sys.modules:\n'
ESCAPE_ANCHOR_T = "def lean_block() -> str:\n"


def closure_env_findings() -> list:
    text, out = shim_text(), []
    j = last_json(run_py(_LOADED, argv=[ROOT]).stdout)
    r = run_py(f"import json, sys\nimport {SHIM_MODULE_T}\nprint(json.dumps(sorted(sys.modules)))\n")
    held = [m for m in last_json(r.stdout) if forbidden_name(m)]
    if r.returncode != 0 or held:
        out.append(f"CLOSURE-ENV-FRESH: a fresh interpreter importing {SHIM_MODULE_T} exits {r.returncode} holding {held}")
    if j["loaded"].get(SHIM_MODULE_T) != SHIM_T:
        out.append(f"CLOSURE-ENV-FRESH: {SHIM_MODULE_T} loaded from {j['loaded'].get(SHIM_MODULE_T)}")
    out += ast_hits(text)
    out += [f"CLOSURE-ENV-AST (E.static_imports): {x}" for x in sorted(set(E.static_imports(text))) if forbidden_name(x)]
    out += [x + " — in the shim's own source" for x in E.hook_escapes(text)]
    if tuple(E.VA_WALL_DOORS) != VA_WALL_DOORS_T or tuple(E.VA_WALL_FIXTURES) != VA_WALL_FIXTURES_T:
        out.append(f"WALL-TUPLES: E.VA_WALL_DOORS / E.VA_WALL_FIXTURES are {E.VA_WALL_DOORS} / {E.VA_WALL_FIXTURES}")
    if E.NEST_MODULE != "" or FORBIDDEN_T[len(FORBIDDEN_T) - 1] not in E.FORBIDDEN_MODULE_SUBSTRINGS \
            or tuple(E.FORBIDDEN_MODULE_SUBSTRINGS) != FORBIDDEN_T:
        out.append(f"CLOSURE-ENV-DOOR: NEST_MODULE is {E.NEST_MODULE!r} or the forbidden substrings are "
                   f"{E.FORBIDDEN_MODULE_SUBSTRINGS}")
    for caller in (None, DOOR_CALLER_T):
        got = door_plant(caller)
        if not got or "OPENED" in got or not any("CLOSED" in x for x in got):
            out.append(f"CLOSURE-ENV-DOOR: the range door did not HALT for the caller {caller or 'a script'}: {got[:1]}")
    return out + wall_findings()


def closure_env_break():
    text = shim_text()
    lazy = swap(text, ESCAPE_ANCHOR_T, "def _planted():\n    import tierc10_stamps\n    return tierc10_stamps\n\n\n" + ESCAPE_ANCHOR_T)
    escape = swap(text, ESCAPE_ANCHOR_T, "def _planted(pq, p):\n    return pq.read_table(p)\n\n\n" + ESCAPE_ANCHOR_T)
    no_w2 = (W2_LINE_T, '    if not stem.endswith("_fixtures") and _VA_WALL_PROFILE in sys.modules:\n')
    return FX.plants([
        ("a shadow shim importing analytics.value_area", "CLOSURE-ENV-AST",
         lambda: said(ast_hits(text + f"\nimport {VA_MODULE_T}\n"), "CLOSURE-ENV-AST", "this suite's AST walk names the import")),
        ("a lazy in-function tierc10_stamps import", "CLOSURE-ENV-AST",
         lambda: said(ast_hits(lazy), "CLOSURE-ENV-AST", "this suite's AST walk names the import")),
        ("tc10_import('tierc10_census', allow_range=True) called from a planted module", "the door is CLOSED",
         lambda: said(door_plant(DOOR_CALLER_T), "the door is CLOSED", "the call HALTed: the range door opens for no caller")),
        ("a pq.read_table call planted in the shim", "HOOK-ESCAPE",
         lambda: said(E.hook_escapes(escape), "HOOK-ESCAPE", "production's hook_escapes names the pyarrow-native call")),
        ("analytics.value_area placed in sys.modules under a plain stem (W1)", WALL_LINE_T,
         lambda: said(wall_caught("W1 plain stem"), WALL_LINE_T, "logged by the exit check; exit forced to 70")),
        ("analytics.profile placed in sys.modules under a plain stem (W2)", WALL_LINE_T,
         lambda: said(wall_caught("W2 plain stem"), WALL_LINE_T, "logged by the exit check; exit forced to 70")),
        ("analytics.value_area under a _fixtures stem that is not tierc12_va_fixtures", WALL_LINE_T,
         lambda: said(wall_caught("W1 a _fixtures stem that is not the doors' fixture"), WALL_LINE_T,
                      "logged by the exit check; exit forced to 70")),
        ("the W1 script against a shim copy whose registration is removed (it exits 0)", "WALL-EXIT [W1 plain stem]",
         lambda: said(wall_findings(shadow((REGISTER_LINE_T, ""))), "WALL-EXIT [W1 plain stem]",
                      "this suite's detector names the missing check: the refused stem exited 0")),
        ("a shim copy whose W2 lacks the door exemption (the door-stem script exits 70)", "WALL-EXIT [door stem]",
         lambda: said(wall_findings(shadow(no_w2)), "WALL-EXIT [door stem]",
                      "this suite's detector names the catch: a door was refused")),
        ("a read_set() call in the W1 script", "E.read_set() raised AuditHalt",
         lambda: said(read_set_plant(), "E.read_set() raised AuditHalt", "the worker-side predicate; exit forced to 70")),
    ])


def closure_env_real():
    bad = closure_env_findings()
    cases = "; ".join(f"{case} -> exit {want}" for case, _, _, want in WALL_CASES_T)
    return (not bad), (
        f"a fresh interpreter importing {SHIM_MODULE_T} holds no module named with {list(FORBIDDEN_T)}, no "
        f"{PROFILE_T}, no tierc11_* / tc11x_* module, and loads the shim from {SHIM_T}; the shim's source imports "
        f"none of them anywhere (this suite's AST walk and E.static_imports, function bodies included) and "
        f"E.hook_escapes finds nothing in it; NEST_MODULE is the empty string and tc10_import of a range module "
        f"with allow_range=True HALTs for a script and for the planted module {DOOR_CALLER_T} — the name the door "
        f"would open for is the empty string, which no caller's can equal; E.VA_WALL_DOORS / E.VA_WALL_FIXTURES are "
        f"{list(VA_WALL_DOORS_T)} / {list(VA_WALL_FIXTURES_T)}; the exit check is registered, runs before the "
        f"referee's exit report (its {WALL_LINE_T} row precedes the forced-exit line) and judges the typed stems: "
        f"{cases}"
        + (f" — {len(bad)} finding(s): " + " | ".join(scrub(x) for x in bad[:8]) if bad else ""))


# ═══════════════════════════════════════════════════════ F-ENV-DET [L-D.31]
_HASHORDER = ("import sys\nimport " + SHIM_MODULE_T + " as E\n"
              "sys.stdout.write(E.lean_block() + E.probe_text() + 'set order: ' + ','.join(set(E.PANEL17)) + '\\n')\n")


def det_seeds() -> tuple:
    return (FX.HASHSEED_FIRST_T, str(PINS.pin("seed")))


def emission(hashseed: str, sabotage: bool = False) -> tuple:
    """(exit, stdout bytes) of one emission of the lean block + probe under PYTHONHASHSEED."""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED=hashseed)
    argv = ["-c", f"import sys\nsys.path[:0] = {[str(ROOT / 'scripts'), str(ROOT)]!r}\n" + _HASHORDER] if sabotage \
        else [str(ROOT / SHIM_T), "--probe"]
    r = subprocess.run([sys.executable, "-B", *argv], capture_output=True, env=env, cwd=str(ROOT), timeout=1800)
    return r.returncode, r.stdout


def det_findings(a: tuple, b: tuple, filed: bytes) -> list:
    one, two = det_seeds()
    out = [f"DET-EXIT: the emission under hash seed {lab} exits {rc}" for lab, (rc, _) in ((one, a), (two, b)) if rc]
    if not a[1] or not b[1]:
        out.append("DET-EMPTY: an emission is EMPTY")
    for lab, x, y in ((f"hash seed {one} vs {two}", a[1], b[1]), (f"hash seed {one} vs the filed {LEAN_FILE_T}", a[1], filed)):
        if x != y:
            out.append(f"DET-BYTES {lab}: the bytes differ")
    return out


def filed_lean() -> bytes:
    p = ROOT / ENV_T / LEAN_FILE_T
    return p.read_bytes() if p.is_file() else b""


def det_break():
    one, two = det_seeds()
    filed = filed_lean()
    if not filed:
        raise RuntimeError(f"{ENV_T}/{LEAN_FILE_T} is not on file — run {SHIM_T} --file first")
    return FX.plants([
        ("a hash-order-dependent emission (a set's iteration) under the two hash seeds", "DET-BYTES hash seed",
         lambda: said(det_findings(emission(one, True), emission(two, True), filed), f"DET-BYTES hash seed {one} vs {two}",
                      "the two emissions differ")),
        ("the comparator on a one-byte-bent copy of the filed emission", "DET-BYTES hash seed",
         lambda: said(det_findings((0, filed), (0, bent(filed)), filed), f"DET-BYTES hash seed {one} vs {two}",
                      "the two emissions differ")),
    ])


def det_real():
    one, two = det_seeds()
    filed = filed_lean()
    bad = det_findings(emission(one), emission(two), filed) if filed else [
        f"DET-FILED: {ENV_T}/{LEAN_FILE_T} is not on file — run {SHIM_T} --file"]
    FX.clock(f"F-ENV-DET: the filed {LEAN_FILE_T} is {len(filed)} bytes, sha256 {FX.sha_bytes(filed)}")
    return (not bad), (
        f"two emissions of the lean block + probe by {SHIM_T} --probe, in fresh interpreters under PYTHONHASHSEED "
        f"{one} and the contract seed, are byte-identical to each other and to the filed {ENV_T}/{LEAN_FILE_T}; "
        f"the probe resolves corridors and cuts frames and rides no book"
        + (f" — {len(bad)} finding(s): " + " | ".join(bad) if bad else ""))


# ═══════════════════════════════════════════════════════ THE TC12-ENV ROW
def env_fixtures() -> list:
    return [
        ("F-VENDOR", "the built shim is the referee + the ten declared hunks and nothing else [L-D.25, L-D.26]",
         "X's seven plants are not each caught by its named detector: a one-byte undeclared edit in a copy of the "
         "shim; an undeclared edit INSIDE a declared hunk's span; a CODE edit, a COMMENT edit, a `str` literal "
         "turned `bytes`, each declared text-only; an eleventh hunk number; a one-byte edit of a copy of the referee",
         "the referee does not hash to the certified sha; the built shim with the hunks reverted in reverse order "
         "(each `new` exactly once at its step) is not the referee BYTE FOR BYTE; a hunk number outside 1-10 is "
         "present or a declared one is unused; a text-only entry changes a character outside a string-literal "
         "token (tokenize: STRING / FSTRING_MIDDLE) or changes the module's AST with every string constant "
         "blanked; the referee is not in the tree of --at or differs from its blob there; or the module imported "
         "as tierc12_env is not that built file",
         vendor_env_break, vendor_env_real),
        ("F-SUBSTRATE", "what an armed TC12 process cannot read or write; what a representative run opens [L-D.27]",
         "a plant is not refused by the hook naming its own class and ending in exit 70 — one per class of L-D.27, "
         "each as written, as a case variant and through the /System/Volumes/Data firmlink: a read of the TC10 "
         "snapshot, of the TC11 snapshot, of the live cache, of a 1m tape in the bound snapshot, of the X worktree, "
         "of an unlisted TC11 record, of an x_rec path not in the manifest, a raw open of an allow-listed TC11 "
         "record and of a manifest-listed X record WITHOUT its read function, of X's merged outputs and "
         "scripts, of an unlisted TC10 record, of the quarantine by a process that is not its one reader, a "
         "listing of a TC11 directory, a "
         "write under research_outputs/tierc10, tierc11, tierc12/x_rec, tierc12/data, tierc12/vendor, "
         "scripts/tierc10_*, scripts/tierc11_*, exchange/ (rows, queue, LEDGER*), the bound snapshot, "
         "/Volumes/LaCie; or an AuditHalt swallowed in a thread does not force exit 70; or a bad guard value "
         "(unset, `~`, relative, the live cache, the TC10 or the TC11 snapshot, a foreign directory) or a run "
         "without -B does not HALT at import; or a shim copy re-pointed at a temp tree reads a TC11 record with a "
         "byte flipped, a PROGRESS at a third sha, or an X copy with a byte flipped",
         "a representative run (one home asset's 4h frame through TB, the look-back corridor, one tc11_record, one "
         "x_rec), watched by THIS file's own recording hook installed before the shim, opens any path outside {the "
         "124 in-scope snapshot files, the repo minus the protected classes, the allow-listed and verified records, "
         "the interpreter, OS directories}, or opens a path for writing; OR the import opens a record outside the "
         "typed ones, or a tape; OR E.read_set() of that run is not, class for class, what the recording hook saw "
         "for the five judged classes; OR E.classify over every file under research_outputs/tierc11 and the main "
         "tree's x_rec (listed by a subprocess that never imports the shim) allows anything that is not a row of "
         "TC11_ALLOW_FILE or a `copy` path of the manifest; OR the quarantine's one reader is not admitted to "
         "regbooks/<id>/scored.json alone; OR a shutil.rmtree of a temp tree is refused",
         substrate_break, substrate_real),
        ("F-REROOT", "the pins by object, the closed re-root list on its typed targets, the API [L-D.26 hunks 1-4, 10]",
         "a mutant shim that skips D.OUT, TP.AS_OF_PIN or D.SNAPSHOT does not HALT at the post-shim; a mutant whose "
         "pin hunk reads TC11's pin record does not HALT `the TC11 pin LEAKED`; a mutant with a typed PIN_MS is "
         "not RED at F-VENDOR; a mutant whose ticks() returns floats, or one that reads TC11's CONTRACT_SPECS.json, "
         "escapes this fixture's checks; a mutant whose X_REC is OUT/x_rec, run from a scratch tree that holds the "
         "manifest alone, does not fail on a missing copy",
         "E.PIN_MS != the value in data/AS_OF_PIN.json != E.D.load_pin() != E.TP.stage_d_pin(); E.TC11_PIN_MS or "
         "E.TC10_PIN_MS != TC11's record; a constant of the closed re-root list (typed here with its intended "
         "target) resolves anywhere but that target; E.X_REC is not the MAIN tree's research_outputs/tierc12/x_rec; "
         "a module global still names TC10 or TC11 outside the declared set; E.SEED != the seed the pin door "
         "derives from the contract; E.TP._U12 is not TC12's manifest; E.ticks() is not, stem for stem, the "
         "price_tick STRINGS of data/CONTRACT_SPECS.json at its certified sha; a module alias, object or function "
         "of L-D.26's API list is absent, or E.LR / E.RC / E.load_asof exists",
         reroot_break, reroot_real),
        ("F-ENV-ASOF", "the look-back cut: TC11's tape on the TC12 snapshot, any instant at or before the pin [L-D.28]",
         "a cut-function copy is not caught: one cutting on open_time <= cut_ms (one bar too many); one cutting "
         "funding on the raw stamp; one that drops zero-volume bars; one that floors cut_ms to the 4h grid",
         "load_asof_at(s, iv, PIN_MS) is not frame-identical to E.D.load_asof(s, iv) for every in-scope kline; "
         "frame_sha(load_asof_at(s, iv, TC11_PIN_MS)) or its row count != TC11's manifest content_sha / rows for "
         "any in-scope kline file, or the funding analogue for any funding tape; for cut_ms in {ERA_CUT_MS, a "
         "seeded 1h close off the 4h grid, a seeded 5m close} on every in-scope lens of the stem: the frame's last "
         "close <= cut_ms < the next bar's close fails, or the frame is not a row-prefix of E.D.load_asof(stem, "
         "iv); a cut_ms past the pin is accepted",
         asof_break, asof_real),
        ("F-LINEAGE", "the lineage modules: imported as-is, pinned, re-hashed before any ride [L-D.29]",
         "a one-byte-edited copy of a lineage module, first on a temp sys.path, does not HALT the import at P6; or "
         "a pins copy with one sha altered passes this suite's comparator, or the shim's P6",
         "any of X's 18 main-tree path_modules differs in the main tree; LINEAGE_PINS.json is absent, re-recorded "
         "or not the bytes certified() returns for it, or a row differs from the file now or from the file's git "
         "blob at the STEP Q commit; its walk_roots are not the import section of the built shim; a module loaded "
         "by a fresh shim import is absent from the pins or E.lineage_shas() does not hold its pinned sha",
         lineage_break, lineage_real),
        ("F-TOLL [reader]", "E.fees(): TC12's fee file, the maker rate by its own key, eleven keys [L-D.26 hunk 4]",
         "a mutant shim whose fees() reads research_outputs/tierc11/data/fee_schedule.json, or one that returns the "
         "top-level scalar, is not caught",
         "E.fees() is not, stem for stem, the figures of research_outputs/tierc12/data/fee_schedule.json at the sha "
         "certified() returns for it (record TC12-D); its key set per stem is not hunk 4's eleven; a maker figure "
         "is consumed from any other key or file; the taker or the charter tier differs from TC11's file",
         toll_break, toll_real),
        ("F-CLOSURE-ENV", "the shim is value-area-free, range-free and escape-free; the exit check works [L-D.26 hunk 7]",
         "a shadow shim importing analytics.value_area, a lazy in-function tierc10_stamps import, or a "
         "pq.read_table call planted in the shim is not named; tc10_import('tierc10_census', allow_range=True) from "
         "a planted module does not HALT; a judged module under a refused stem (W1, W2, a _fixtures stem that is "
         "not the doors' fixture) does not exit 70 with BLOCKED:va-wall; a shim copy whose registration is removed, "
         "or whose W2 lacks the door exemption, is not named by this suite's detector; a read_set() call under a "
         "refused stem does not raise AuditHalt",
         "a fresh interpreter importing tierc12_env holds a module whose name contains a forbidden substring (the "
         "referee's four + value_area), analytics.profile, or any tierc11_* / tc11x_* module; the shim's source "
         "imports one anywhere (AST, function bodies included) or uses I/O the hook cannot see (hook_escapes); the "
         "range door opens for ANY caller; E.VA_WALL_DOORS / E.VA_WALL_FIXTURES are not the two tuples typed here; "
         "or the exit check is not registered, does not run before the referee's exit report, or misjudges a stem",
         closure_env_break, closure_env_real),
        ("F-ENV-DET", "two emissions of the lean block + probe under two hash seeds, one set of bytes, the filed one",
         "a hash-order-dependent emission, or a one-byte-bent copy, passes the comparator",
         "two subprocess emissions of the lean block + probe (hash seeds 1 and the contract seed) differ by one "
         "byte from each other or from the filed env/LEAN_BLOCK.txt, or either exits nonzero",
         det_break, det_real),
    ]


def env_typed() -> list:
    return [
        f"the record: {SHIM_T} (generated: the referee {REFEREE_T} + the hunk table ENV_HUNKS of {TOOL_T}), "
        f"{ENV_T}/{LEAN_FILE_T}, {ENV_T}/SUBSTRATE_VERIFY.json — the shim is imported by this row's load and by "
        f"no other; every hook plant and every mutated copy runs in a subprocess; scratch under $TMPDIR",
        f"REFEREE_T {REFEREE_T} · TAG_T {TAG_T} · N_HUNKS_T {N_HUNKS_T} · SNAPSHOT_NAME_T {SNAPSHOT_NAME_T} · "
        f"N_SCOPE_T {N_SCOPE_T} · OUT_OF_SCOPE_T {OUT_OF_SCOPE_T} · AUDIT_EXIT_T {AUDIT_EXIT_T} · AUDIT_TAG_T {AUDIT_TAG_T}",
        f"TC11_ALLOW_T ({len(TC11_ALLOW_T)} rows under {T11_T}/): {', '.join(TC11_ALLOW_T)}",
        f"T11_ROW_T {T11_ROW_T} · X_ROW_T {X_ROW_T} · T11_IMPORT_T {list(T11_IMPORT_T)} · X_SPECS_T {X_SPECS_T} · "
        f"IMPORT_READ_T {IMPORT_READ_T} · T12_DATA_T {list(T12_DATA_T)} · READ_SET_T {list(READ_SET_T)}",
        f"REROOT_T ({N_REROOT_T} rows, each with its typed target under {T12_T} or the snapshot {SNAPSHOT_NAME_T}) · "
        f"LEFT_T {list(LEFT_T)} · SEED_SENS_T {SEED_SENS_T}",
        f"ALIASES_T {ALIASES_T} · OBJECTS_T {list(OBJECTS_T)} · FUNCTIONS_T {list(FUNCTIONS_T)} · NOT_API_T {list(NOT_API_T)}",
        f"PANEL17_T {list(PANEL17_T)} · LENSES_T {list(LENSES_T)} (+ 15m for the first {len(CLASSIC5_T)}) · STEP_T {STEP_T} "
        f"· KCOLS_T {list(KCOLS_T)} · FCOLS_T {list(FCOLS_T)}",
        f"F-ENV-ASOF: n = {N_SEEDED_T} seeded 1h close off the 4h grid and {N_SEEDED_T} seeded 5m close per stem "
        f"({len(PANEL17_T)} stems), stream default_rng([seed, crc32(\"env|F-ENV-ASOF\")]), drawn in PANEL17_T order "
        f"(1h then 5m); a MUTANT shim's as-of run is judged on {list(QUICK_STEMS_T)}",
        f"FEE_KEYS_T {[k for k, _ in FEE_KEYS_T]} · FEE_TC11_EQUAL_T {[k for k, _ in FEE_TC11_EQUAL_T]} · FEE_PATH_T "
        f"OUT/{'/'.join(FEE_PATH_T)}",
        f"VA_WALL_DOORS_T {list(VA_WALL_DOORS_T)} · VA_WALL_FIXTURES_T {list(VA_WALL_FIXTURES_T)} · FORBIDDEN_T "
        f"{list(FORBIDDEN_T)} + {list(FORBIDDEN_EXACT_T)} + prefixes {list(FORBIDDEN_PREFIX_T)} · WALL_CASES_T "
        f"{[(c, s, list(n), w) for c, s, n, w in WALL_CASES_T]}",
        f"SHIM_IMPORTS_T ({len(SHIM_IMPORTS_T)}): {', '.join(SHIM_IMPORTS_T)} · N_X_MAIN_KEYS_T {N_X_MAIN_KEYS_T} · "
        f"PINS_RECORD_T {PINS_RECORD_T} · STAGE_D_RECORD_T {STAGE_D_RECORD_T}",
        "NO BOOK IS RIDDEN at this record: the representative run and the probe resolve corridors and cut frames; "
        "the control book is Stage C's",
    ]


def load_env() -> None:
    """The TC12-ENV row's load: the referee's bytes, the built shim's text, and — here and nowhere
    else in this suite — the shim itself, armed."""
    load_vendor()
    p = ROOT / SHIM_T
    if not p.is_file():
        halt(f"{SHIM_T} is not on file — run {TOOL_T} --build-env first")
    CTX["shim_text"] = p.read_text(encoding="utf-8")
    import tierc12_env
    bind(tierc12_env)


# ═══════════════════════════════════════════════════════ THE ROLL — one row per record
STAGES = {
    STAGE_VENDOR_T: {
        "transcript": "FIXTURES_ENV_VENDOR.txt",
        "banner": f"TIER-C12 ENV FIXTURES at {STAGE_VENDOR_T} — the vendored referee before any hunk is applied "
                  f"(L-D.25): no shim import, no tape — break leg first, RED or void",
        "load": load_vendor, "fixtures": vendor_fixtures, "typed": vendor_typed},
    DEFAULT_STAGE_T: {
        "transcript": "FIXTURES_ENV.txt",
        "banner": f"TIER-C12 ENV FIXTURES at {DEFAULT_STAGE_T} — scripts/tierc12_env.py, the env shim (L-D.25 … "
                  f"L-D.31): every hook plant in a subprocess; no book is ridden — break leg first, RED or void",
        "load": load_env, "fixtures": env_fixtures, "typed": env_typed},
}


def main(argv) -> int:
    stage = FX.opt(argv, "--stage=", DEFAULT_STAGE_T)
    if stage not in STAGES:
        halt(f"--stage={stage!r}: this suite serves the records {sorted(STAGES)} (one transcript each; "
             f"`--stage` is never a leg filter; no --stage means {DEFAULT_STAGE_T})")
    at = FX.opt(argv, "--at=")
    if at is not None and not re.fullmatch(r"[0-9a-f]+", at):
        halt(f"--at={at!r} is not a commit sha")
    root = Path(FX.opt(argv, "--root=", str(ROOT / ENV_T)))
    row = STAGES[stage]
    CTX.clear()
    CTX.update(stage=stage, at=at, tmp=tempfile.mkdtemp(prefix="tc12_env_fx_"))
    try:
        row["load"]()
        return FX.run_suite(args=argv, root=root, transcript=row["transcript"], banner=row["banner"],
                            seed=PINS.pin("seed"), fixtures=row["fixtures"](), typed=row["typed"](),
                            **substrate_header())
    finally:
        shutil.rmtree(CTX["tmp"], ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
