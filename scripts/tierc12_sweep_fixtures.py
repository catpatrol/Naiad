#!/usr/bin/env python
"""TIER-C12 · THE SWEEP SUITE [LEANS L-0.11, L-0.19, L-0.17, L-0.9, L-0.14; CANON-23 E, CANON-24].

"a stage is COMPLETE only if its … fixtures RE-PASS now" (TC10 contract :12-13, named by contract :5
"verify-or-quarantine").  No predecessor filed a sweep driver; this fixture module is TC12's.  It is
run at the gate of every ORDER stage from TC12-ENV, `--stage=<S>`, one transcript per stage:

      research_outputs/tierc12/sweep/FIXTURES_SWEEP_<S>.txt

  F-SWEEP          every stage.  THE ROLL re-passes now.
  F-ROLL           from TC12-FIX.  The contract's fixture list (:114-124) is a totality [L-0.19].
  F-TYPED-TOTAL    from TC12-FIX.  Every contract pin and every fitted pin flowed [L-0.17].

THE ROLL [L-0.11] is a list of INVOCATIONS, never typed: the `suite` strings of the fixture records
of the progress records on file, in record order.
  before TC12-FIX   the STRETCH that closed since the last ORDER-stage gate: the records after the
                    previous ORDER parent and before <S> in RESUME_ORDER (the children gated in
                    between).  It may be empty and is then printed as such.
  from TC12-FIX     THE FULL SWEEP: every record before <S>, then TC12-D.mirror if its record exists.
The record being gated is never rolled (its record does not exist until step 3 of its gate, and its
suites are re-run by step 2).  Every record of the roll's range that holds a position in RESUME_ORDER
must be on file.  Two kinds of entry are LISTED BY NAME AND NOT RUN, each held to its record's
transcript sha and tally: this suite's own invocations (so the sweep never runs itself), and a fixture
record typed `provenance: true`.  An entry that is not a `scripts/tierc12_*_fixtures.py` invocation, or
that carries --refile-transcript, is never run and is RED.

THE RUN LINE.  Each invocation runs ONCE, one at a time, in a fresh process:
      ~/venvs/naiad/bin/python -B <the record's suite string>        cwd = the tree's root
  PYTHONDONTWRITEBYTECODE=1 · NAIAD_CACHE_DIR = `snapshot_root` of Stage D's manifest (read at its
  certified sha; a per-run scratch directory, asserted empty afterwards, while the TC12-D record is not
  COMPLETE-VERIFIED — never unset, never a path that does not exist yet) · PYTHONHASHSEED unset (hash
  randomisation on, so an order-dependent transcript shows as drift) · no --refile-transcript · no leg
  filter added.
GREEN iff, for every invocation: exit code 0; the transcript's sha after == before == the record's
`transcript_sha_after`; no `_rerun.txt` or `_partial.txt` beside it; its tally reads zero RED with
GREEN + NOT RUN == `legs_total` and NOT RUN == `legs_not_run`.

TOTALITY under the SCOPE LAW [L-0.11; AM-31].  The scope of a run at <S> is the `artifact_shas` of the
records before <S> — never the scripts directory, so a filed transcript does not move when a later
record adds a suite.  At every gate: each script the roll invokes is on file and named by a record
before <S>.  At the full sweep also the converse: every recorded suite but this one is invoked by a
roll entry.  A suite on disk that no record names is UNRECORDED: stdout only, never RED.

--root=DIR [L-0.14 H]: this suite's transcript and clock record go under DIR, and each invocation is
run with `--root=DIR/roll/<n> --refile-transcript` appended; the one file it writes there under its
transcript's name must be byte-equal to the transcript of record.  Nothing is written into the tree.

WHEN, AT A GATE.  The roll re-passes only on an estate whose rolled records verify from files.  A
stage that re-records a path a rolled record names (TC12-ENV extends scripts/tierc12_vendor.py and
scripts/tierc12_env_fixtures.py, which the TC12-ENV.vendor record names) leaves that record PARTIAL,
and its resume row RED, until the stage's own record and the merge are on file [L-0.4 (1); AM-69,
AM-70].  At such a gate this suite is run in the tree AFTER gate steps (3) and (4); before them only
under --root=DIR — a tree run would leave a `_rerun.txt` beside the rolled transcript, as the
no-clobber law orders.  This suite's transcript does not move with the gate's own record.

A TRANSCRIPT OF RECORD STATES THE ESTATE AS OF ITS GATE.  Every printed line comes from RESUME_ORDER
and the records BEFORE <S> — fixed once their gates are committed.  What moves with later records, the
working tree or the clock is STDOUT ONLY and goes to `<root>/_det_clock/<S>.json` (git-ignored, not an
artifact; the gate copies it into the progress record): wall seconds, load, UNRECORDED suites, the
contract-name roll so far (a name with no block of record yet reads NOT YET DUE), the flow coverage so
far, and — with `--full` at a gate before TC12-FIX — a live re-run of every OTHER record on file.

F-ROLL [L-0.19].  The contract's names are parsed by the pin door and held to the typed referee
NAMES_T.  THE NAME -> BLOCK MAP: `F-<X>` matches the blocks whose FID is EXACTLY `F-<X>`; `F-CTRL`
matches every FID with that prefix; `import-closure` and `worktree attestation` match their typed FID
sets.  A name is PASS iff it has a PASS block, every block of its FIDs in every transcript of record
is PASS, and every REQUIRED qualifier is present (F-GATE: P-ADM-1, P-BRD-1; F-TOLL: data, reader,
book; F-NEST-ASOF: one block per stamp table a record names).  A NOT RUN block of a contract-named FID
is RED.  A NOT BUILT block (F-GRID / F-KEY only; the resume paste's "tier-e-never-halts") is counted
and printed beside, neither PASS nor RED.  A block printing `CLOSED-NO-BOOK <id>` is PASS, the name is
rolled `PASS (row closed by precondition: real legs CLOSED-NO-BOOK)`, and it is RED if that
registration's STATUS.json does not read CLOSED_BY_PRECONDITION.  The readings' added FIDs are listed
after the contract's, never mixed in; a FAIL block of an added FID leaves every contract name untouched.

F-TYPED-TOTAL [L-0.17].  Every register row of kind `contract` or `fitted` is named by a
`  [FLOW] <pin> @ <door>: <witness> moved` line inside a PASS block of a transcript of record — or by a
PASS block `<FID> [<pin>]` printing CLOSED-NO-BOOK in a transcript of one of the pin's consumer records.
Every range book — each arm but `strip` that the STATUS.json of P-SFP-VA-1 / P-SCALP-3 lists — has a
PASS `F-TRAV [e · <registration>__<arm>]` block; a closed registration, a PASS `F-TRAV [e · …]` block
printing its CLOSED-NO-BOOK line.

PLANTS run on scratch estates under $TMPDIR (shadow suites, shadow records, a copy of the harness) and
on a transcript set the harness writes in memory — never on a file of record — and are judged one at a
time by the detector function the real leg runs.  STDLIB + the process tools tierc12_fx /
tierc12_progress and the pin door.  ONE out-of-process call site: `run_one`.  No network.

Run:  export PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_sweep_fixtures.py \\
          --stage=<S> [--at=<sha>] [--full] [--refile-transcript] [--root=DIR]
`--at` is accepted (the gate hands every enumerating suite the same pair) and read by no leg here.
Exit 0 = every leg GREEN, every break RED · 1 = a RED or VOID leg, a transcript finding, a RED
invocation of a `--full` live pass, or a HALT.
"""
from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import tierc12_fx as FX
import tierc12_pins as PINS
import tierc12_progress as PG

ROOT = Path(__file__).resolve().parents[1]
OWN = Path(__file__).name

# ═══════════════════════════════════════════════════════ THE TYPED COMMISSION (second objects)
T12_T = "research_outputs/tierc12"
OUT_T = T12_T + "/sweep"
CLOCK_DIR_T = "_det_clock"                    # under the nested `**/_det_*/` rule: never an artifact
LENS_DIR_T = "roll"                           # --root=DIR: invocation n writes under DIR/roll/<n>
LIVE_DIR_T = "full_now"                       # --root=DIR --full: the live pass writes under DIR/full_now/roll/<n>
FIRST_STAGE_T = "TC12-ENV"                    # CANON-24: ORDER stages from TC12-ENV
FULL_FROM_T = "TC12-FIX"                      # L-0.11: before it the stretch; from it the full sweep
SUBSTRATE_RECORD_T = "TC12-D"
PIN_T = T12_T + "/data/AS_OF_PIN.json"
MANIFEST_T = T12_T + "/data/STAGE_D_MANIFEST.json"
SNAPSHOT_KEY_T = "snapshot_root"
INTERPRETER_T = "~/venvs/naiad/bin/python"    # the run line's interpreter, by path
RUN_FLAGS_T = ("-B",)
ENV_SET_T = {"PYTHONDONTWRITEBYTECODE": "1"}
ENV_UNSET_T = ("PYTHONHASHSEED",)
ENV_LINE_T = " ".join(f"{k}={v}" for k, v in sorted(ENV_SET_T.items()))
CACHE_VAR_T = "NAIAD_CACHE_DIR"
SUITE_RX_T = re.compile(r"scripts/(tierc12_[a-z0-9_]+_fixtures\.py)")
REFILE_FLAG_T = "--refile-transcript"
ROOT_FLAG_T = "--root="
FULL_FLAG_T = "--full"
RERUN_T = (("_rerun.txt", "SWEEP-RERUN"), ("_partial.txt", "SWEEP-PARTIAL"))
TALLY_RX_T = re.compile(r"(?m)^  ([0-9]+) GREEN, ([0-9]+) RED, ([0-9]+) NOT RUN$")
TAIL_LINES_T = 12                             # stdout only: the last lines of a failed invocation
# ── L-0.19 / CANON-23 E: the referee list and THE NAME -> BLOCK MAP ──
NAMES_T = ("F-CTRL", "F-D-2", "F-D-3", "F-VA-ASOF", "F-VA-RAW", "F-VA-MIRROR", "F-STATE", "F-TRAV", "F-GATE",
           "F-BRD", "F-DIR", "F-SFP", "F-SCALP", "F-TOLL", "F-NEST-ASOF", "F-LEDGER", "F-FAM", "F-DET", "F-GRID",
           "F-KEY", "import-closure", "worktree attestation")
PREFIX_NAMES_T = ("F-CTRL",)
SET_NAMES_T = {"import-closure": ("F-CLOSURE", "F-HOOK-ESCAPE", "F-WALL", "F-CLOSURE-ENV"),
               "worktree attestation": ("F-ATTEST",)}
REQUIRED_INSTANCE_T = {"F-GATE": ("P-ADM-1", "P-BRD-1")}      # the qualifier's instance
REQUIRED_WORD_T = {"F-TOLL": ("data", "reader", "book")}      # the first word of the qualifier's leg
STAMP_FID_T = "F-NEST-ASOF"                                   # one block per stamp table
STAMP_TABLE_RX_T = re.compile(re.escape(T12_T) + r"/va/stamps/VA_STAMPS_([^/]+)\.parquet")
STATES_T = ("PASS", "FAIL", "NOT RUN", "NOT BUILT")
NOT_BUILT_FIDS_T = ("F-GRID", "F-KEY")                        # the resume paste, "tier-e-never-halts"
QUAL_SEP_T = " · "
CLOSED_RX_T = re.compile(r"CLOSED-NO-BOOK (P-[A-Z0-9]+(?:-[A-Z0-9]+)*)")
NOT_REAL_T = ("  [BREAK]", "  [REAL]  FAILS IF:")             # lines that state a law, not a result
STATUS_CLOSED_T = "CLOSED_BY_PRECONDITION"
STATUS_BUILT_T = "BUILT"
REG_IDS_T = ("P-ADM-1", "P-BRD-1", "P-DIR-1", "P-SFP-VA-1", "P-SCALP-3")
STATUS_REL_T = T12_T + "/regbooks/{reg}/STATUS.json"
# ── L-0.17: the flow line and the range books ──
FLOW_RX_T = re.compile(r"  \[FLOW\] (\S+) @ .+: .+ moved")
FLOW_FORM_T = "  [FLOW] {pin} @ {door}: {witness} moved"
FLOW_KINDS_T = ("contract", "fitted")
RANGE_REGS_T = ("P-SFP-VA-1", "P-SCALP-3")                    # CANON-24: `[e · …]` REAL-BOOK
TRAV_FID_T, TRAV_LEG_T = "F-TRAV", "e"
STRIP_ARM_T = "strip"                                         # CANON-07: rows of the other arms, no book
BOOK_SEP_T = "__"                                             # L-0.14 B: `F-TRAV [e · P-SFP-VA-1__scored]`
# ── the plants' scratch estate (F-SWEEP) ──
PLANT_STAGE_T = "TC12-FIX"                                    # a full roll: every clause is exercised
SHADOW_DIR_T = T12_T + "/shadow"
SHADOW_A_T = ("TC12-REG", "tierc12_aa_fixtures.py")           # one PASS block
SHADOW_B_T = ("TC12-D", "tierc12_bb_fixtures.py")             # one PASS block, one NOT RUN block
SHADOW_MIRROR_T = "TC12-D.mirror"                             # a provenance row: never run
SHADOW_OWN_T = "TC12-ENV"                                     # a row of this suite's own name: never run
SHADOW_UNROLLED_T = "tierc12_zz_fixtures.py"
SHADOW_ABSENT_T = "TC12-V"
SHADOW_NOT_SUITE_T = "scripts/tierc12_fx.py"                  # a tierc12 script that is no fixture suite
SHADOW_BANNER_T = ('banner="a shadow suite"', 'banner="a shadow suite, bent"')
SHADOW_SUITE_TEXT = '''"""a shadow suite (planted under $TMPDIR; never a source of record)."""
import sys

import tierc12_fx as FX


def leg_break():
    return FX.plants([("a bent copy", "DETECTOR", lambda: ["DETECTOR caught"])])


def leg_real():
    return True, "holds"


def main():
    args = sys.argv[1:]
    stage = FX.opt(args, "--stage=", "TC12-REG")
    if stage == "TC12-D.mirror":
        raise SystemExit("a provenance invocation was RUN")
    rows = [("F-SHADOW [a]", "a shadow leg", "the copy is bent", "the record is bent", leg_break, leg_real)]
    if stage == "TC12-D":
        rows.append(("F-MIRROR", lambda: FX.not_run("F-MIRROR", "a shadow NOT RUN leg", "the drive is unreachable")))
    return FX.run_suite(args=args, root=FX.opt(args, "--root=", "research_outputs/tierc12/shadow"),
                        transcript=f"FIXTURES_SHADOW_{stage}.txt", banner="a shadow suite", seed=None, fixtures=rows)


sys.exit(main())
'''
SHADOW_OWN_TEXT = ('"""the sweep\'s own name in a scratch estate: listed by name, never run."""\n'
                   'raise SystemExit("the sweep RAN ITSELF")\n')
# ── the specimen transcript set (F-ROLL, F-TYPED-TOTAL): (record, block ids) ──
SPEC_BOOK_T = ("F-TRAV [e · P-SFP-VA-1__scored]", "P-SFP-VA-1__scored")   # a range book's block, and the book
SPECIMEN_T = (
    ("TC12-REG.ledger-spec", ("F-LEDGER [PREFIX]", "F-LEDGER-FMT")),
    ("TC12-D", ("F-D-2 [1]", "F-D-3", "F-TOLL [data a]")),
    ("TC12-ENV", ("F-TOLL [reader]", "F-CLOSURE [i]", "F-HOOK-ESCAPE", "F-WALL", "F-CLOSURE-ENV", "F-ATTEST",
                  "F-ATTEST-ORDER [REG]", "F-FAM [PLANTED]", "F-FAM-PINS")),
    ("TC12-V", ("F-VA-ASOF [a]", "F-VA-RAW [a]", "F-VA-MIRROR [a]", "F-STATE [a]", "F-STATE-X", "F-TRAV [b]",
                "F-NEST-ASOF [a]", "F-NEST-ASOF [v6]", "F-NEST-KEYS", "F-KEY [va]", "F-DET [va]",
                "F-GRID [va_stack]")),
    ("TC12-C", ("F-CTRL", "F-CTRL-912")),
    ("TC12-G", ("F-GATE [SET · P-ADM-1]", "F-GATE [SET · P-BRD-1]", "F-GATE [UNGATED · P-BRD-1]",
                "F-BRD [THREE]")),
    ("TC12-R.dir", ("F-DIR [a]",)),
    ("TC12-R.sfp", ("F-SFP [a]", "F-SFP-ASOF", "F-SFP-MIRROR [a]", SPEC_BOOK_T[0],
                    "F-TRAV [e · P-SFP-VA-1__tierE__unfiltered]")),
    ("TC12-S", ("F-SCALP [a HAND-3]", "F-TOLL [book t1]", "F-TRAV [e · P-SCALP-3]")),
)
SPEC_STATUS_T = {
    "P-SFP-VA-1": {"registration": "P-SFP-VA-1", "status": STATUS_BUILT_T,
                   "arms": ["scored", "strip", "tierE__unfiltered"]},
    "P-SCALP-3": {"registration": "P-SCALP-3", "status": STATUS_CLOSED_T, "arms": []},
}
SPEC_STAMPS_T = ("v6",)
SPEC_CLOSED_T = ("TC12-S", "P-SCALP-3", "F-TRAV [e · P-SCALP-3]")   # the closed row's record, id, F-TRAV block
SPEC_ELSEWHERE_T = "TC12-D"                                   # a record that consumes no scalper pin
SPEC_NOT_RUN_T = "F-TOLL [data d]"                            # on the harness's NOT_RUN_FIDS_T
SPEC_FAIL_T = "F-DIR [a]"
SPEC_ADDED_FAIL_T = ("F-LEDGER-FMT", "F-LEDGER")              # the control: an added FID's FAIL block
SPEC_NEW_NAME_T = (" · F-KEY · ", " · F-KEY · F-NEW · ")      # one fixture name added to the contract copy

CTX: dict = {}                               # the run: stage, the estate of record, --root, scratch, the clock


def halt(msg: str):
    raise SystemExit(f"HALT: {msg}")


def short(sha) -> str:
    return "not on file" if sha is None else str(sha)[:12]


def sha_file(p: Path):
    return FX.sha_bytes(p.read_bytes()) if p.is_file() else None


def tally_of(p: Path):
    """(GREEN, RED, NOT RUN) of a transcript's last tally line, or None."""
    hits = TALLY_RX_T.findall(p.read_text(encoding="utf-8", errors="replace")) if p.is_file() else []
    return tuple(int(x) for x in hits[-1]) if hits else None


def mut(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise RuntimeError(f"the plant's anchor occurs {text.count(old)} time(s), not once")
    return text.replace(old, new)


# ═══════════════════════════════════════════════════════ THE ROLL [L-0.11]
class Estate:
    """One tree the roll is read from: the tree of record, or a scratch estate under $TMPDIR."""

    def __init__(self, root):
        self.root = Path(root)
        self.recs = PG.records(self.root)            # {record id: record}, in walk order


def is_full(stage: str) -> bool:
    return PG.ORDER.index(stage) >= PG.ORDER.index(FULL_FROM_T)


def before(stage: str) -> list:
    """Every record before `stage` in RESUME_ORDER, then the children in no position (TC12-D.mirror)."""
    order = list(PG.RESUME_ORDER)
    return order[:order.index(stage)] + [c for c in PG.walk_order() if c not in order]


def stretch(stage: str) -> list:
    """The records after the previous ORDER parent and before `stage` in RESUME_ORDER."""
    order = list(PG.RESUME_ORDER)
    prev = PG.ORDER[PG.ORDER.index(stage) - 1]
    return order[order.index(prev) + 1:order.index(stage)]


def roll_ids(stage: str) -> list:
    return before(stage) if is_full(stage) else stretch(stage)


def entries(E: Estate, ids) -> list:
    """The roll: one entry per fixture record of the records `ids` on file, in record order."""
    out = []
    for rid in ids:
        for row in (E.recs.get(rid) or {}).get("fixtures") or []:
            suite = str(row.get("suite", ""))
            argv = shlex.split(suite)
            m = SUITE_RX_T.fullmatch(argv[0]) if argv else None
            script = m.group(1) if m else None
            kind = "provenance" if row.get("provenance") is True else "own" if script == OWN else "run"
            out.append({"record": rid, "suite": suite, "argv": argv, "script": script, "kind": kind, "row": row})
    return out


def cache_of(E: Estate):
    """NAIAD_CACHE_DIR of the roll's processes: the absolute snapshot path Stage D's manifest names,
    read at its certified sha — or None (a per-run scratch directory) while the TC12-D record is not
    on file COMPLETE-VERIFIED with its manifest."""
    rec = E.recs.get(SUBSTRATE_RECORD_T) or {}
    if rec.get("status") != PG.COMPLETE or MANIFEST_T not in (rec.get("artifact_shas") or {}):
        return None
    snap = Path(str(json.loads(PG.read_certified(MANIFEST_T, E.root)).get(SNAPSHOT_KEY_T)))
    if not snap.is_absolute() or not snap.is_dir():
        halt(f"{MANIFEST_T} `{SNAPSHOT_KEY_T}` does not name an absolute directory on this machine — the roll is "
             f"not run against a cache the lineage would create [L-0.11]")
    return snap


def run_one(root: Path, argv: list, cache: Path) -> tuple:
    """THE ONE OUT-OF-PROCESS CALL of this suite: one recorded invocation in a fresh interpreter under
    the run line.  Returns (exit code, stdout + stderr, wall seconds)."""
    python = Path(INTERPRETER_T).expanduser()
    if not python.is_file():
        halt(f"the run line's interpreter {INTERPRETER_T} is not on this machine")
    env = {k: v for k, v in os.environ.items() if k not in ENV_UNSET_T}
    env.update(ENV_SET_T)
    env[CACHE_VAR_T] = str(cache)
    t0 = time.time()
    r = subprocess.run([str(python), *RUN_FLAGS_T, *argv], cwd=str(root), env=env, capture_output=True,
                       text=True, errors="replace")
    return r.returncode, r.stdout + r.stderr, time.time() - t0


def one(E: Estate, e: dict, cache: Path, lens, k: int, tell) -> dict:
    """One roll entry: run it (unless it is listed by name only) and hold every clause of GREEN."""
    row, tag = e["row"], f"{e['record']} · {e['suite']}"
    rel = str(row.get("transcript", ""))
    t = E.root / rel
    want = row.get("transcript_sha_after")
    sha_before = sha_file(t)
    out, ran, rc, wall, load, sub = [], False, None, None, None, None
    if e["kind"] == "run":
        if e["script"] is None:
            out.append(f"SWEEP-SUITE {tag}: not an invocation of a scripts/tierc12_*_fixtures.py suite — not run")
        elif not (E.root / e["argv"][0]).is_file():
            out.append(f"SWEEP-SCRIPT-MISSING {tag}: {e['argv'][0]} is not on file — not run")
        elif REFILE_FLAG_T in e["argv"]:
            out.append(f"SWEEP-REFILE {tag}: the recorded invocation carries {REFILE_FLAG_T} — not run (a re-run "
                       f"never re-files a transcript of record)")
        else:
            argv = list(e["argv"])
            if lens is not None:
                sub = Path(lens) / LENS_DIR_T / str(k)
                argv += [ROOT_FLAG_T + str(sub), REFILE_FLAG_T]
            load = list(os.getloadavg())
            rc, text, wall = run_one(E.root, argv, cache)
            ran = True
            if rc != 0:
                out.append(f"SWEEP-EXIT {tag}: exit code {rc}, not 0")
            if tell:
                tell(f"{tag}: exit {rc} in {wall:.1f}s · load before {load[0]:.2f}")
                for line in (text.splitlines()[-TAIL_LINES_T:] if rc != 0 else []):
                    tell(f"    | {line[:300]}")
    sha_after = sha_file(t)
    if e["kind"] == "provenance":
        if want is None or sha_before != want:
            out.append(f"SWEEP-PROVENANCE {tag}: the provenance transcript {rel} ({short(sha_before)}) is not at its "
                       f"record's transcript_sha_after ({short(want)})")
    elif want is None or not sha_before == sha_after == want:
        out.append(f"SWEEP-SHA {tag}: the sha of {rel} before the run ({short(sha_before)}), after it "
                   f"({short(sha_after)}) and the record's transcript_sha_after ({short(want)}) are not one value")
    for suffix, detector in RERUN_T:
        if rel and t.with_name(t.stem + suffix).exists():
            out.append(f"{detector} {tag}: {t.stem + suffix} stands beside the transcript of record")
    tally = tally_of(t)
    if tally is None:
        out.append(f"SWEEP-TALLY {tag}: {rel} carries no tally line")
    elif tally[1] != 0 or tally[0] + tally[2] != row.get("legs_total") or tally[2] != row.get("legs_not_run"):
        out.append(f"SWEEP-TALLY {tag}: the tally {tally[0]} GREEN, {tally[1]} RED, {tally[2]} NOT RUN disagrees "
                   f"with zero RED, legs_total {row.get('legs_total')} and legs_not_run {row.get('legs_not_run')}")
    if sub is not None:
        name = Path(rel).name
        hits = sorted(p for p in sub.rglob(name) if p.is_file()) if sub.is_dir() else []
        if len(hits) != 1 or want is None or sha_file(hits[0]) != want:
            out.append(f"SWEEP-ROOT {tag}: under {ROOT_FLAG_T}DIR the invocation wrote {len(hits)} file(s) named "
                       f"{name}, and not one byte-equal to the transcript of record")
    return {"record": e["record"], "suite": e["suite"], "kind": e["kind"], "script": e["script"], "ran": ran,
            "exit": rc, "tally": tally, "sha": sha_after, "transcript": rel, "findings": out, "wall": wall,
            "load": load}


def totality(E: Estate, stage: str, todo: list, ids, whole: bool) -> list:
    """TOTALITY under the scope law: every rolled script is named by a record before `stage`; at the
    full sweep also every recorded suite but this one is rolled."""
    order = list(PG.RESUME_ORDER)
    scope = ids if whole else order[:order.index(stage)]
    named = {m.group(1) for rid in scope for p in (E.recs.get(rid) or {}).get("artifact_shas") or {}
             for m in [SUITE_RX_T.fullmatch(p)] if m} - {OWN}
    rolled = {e["script"] for e in todo if e["script"]} - {OWN}
    out = [f"SWEEP-TOTALITY: the roll invokes scripts/{s}, which no record before {stage} names in its "
           f"artifact_shas" for s in sorted(rolled - named)]
    if whole:
        out += [f"SWEEP-TOTALITY: scripts/{s} is named by a record before {stage} and no roll entry invokes it "
                f"(an unrolled suite)" for s in sorted(named - rolled)]
    return out


def sweep(E: Estate, stage: str, ids, *, whole: bool, lens=None, tell=None) -> dict:
    """THE ROLL of the records `ids` on estate E: each entry once, in record order, one at a time.
    Returns {"rows": [one() results], "findings": [str]}; an empty findings list is GREEN."""
    findings = [f"SWEEP-RECORD-ABSENT {rid}: a record of the roll's range is not on file — the gate is not open"
                for rid in ids if rid in PG.RESUME_ORDER and rid not in E.recs]
    todo = entries(E, ids)
    snap = cache_of(E)
    scratch = None if snap is not None else Path(tempfile.mkdtemp(prefix="cache_", dir=CTX["scratch"]))
    rows = [one(E, e, snap or scratch, lens, k, tell) for k, e in enumerate(todo)]
    findings += [f for r in rows for f in r["findings"]]
    if scratch is not None and any(scratch.iterdir()):
        findings.append(f"SWEEP-CACHE: the per-run scratch {CACHE_VAR_T} holds {len(list(scratch.iterdir()))} "
                        f"entr(ies) after the roll — an invocation wrote into its cache directory")
    return {"rows": rows, "findings": findings + totality(E, stage, todo, ids, whole)}


def roll_line(r: dict) -> str:
    """The transcript's line for one invocation: the name, the tally and the transcript sha."""
    how = {"own": "LISTED, NOT RUN (this suite's own invocation)", "provenance": "LISTED, NOT RUN (provenance)",
           "run": f"RE-RUN, exit {r['exit']}" if r["ran"] else "NOT RUN"}[r["kind"]]
    tally = "no tally line" if r["tally"] is None else "{} GREEN, {} RED, {} NOT RUN".format(*r["tally"])
    red = sorted({f.split(" ", 1)[0] for f in r["findings"]})
    return (f"  [ROLL] {r['record']} · {r['suite']} · {how} · {tally} · {r['transcript']} sha256 "
            f"{r['sha'] or 'not on file'}" + (f" · RED: {', '.join(red)}" if red else ""))


# ═══════════════════════════════════════════════════════ F-SWEEP — the scratch estate and its plants
def put_json(p: Path, doc) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def shadow_row(root: Path, suite: str, rel: str, provenance: bool) -> dict:
    """A fixture record as a builder writes it: the shas and the legs read from the filed transcript."""
    g, r, n = tally_of(root / rel)
    sha = sha_file(root / rel)
    return {"suite": suite, "transcript": rel, "provenance": provenance, "exit_code": 0, "legs_red": r,
            "legs_not_run": n, "legs_total": g + r + n, "transcript_drift": False, "transcript_sha_before": sha,
            "transcript_sha_after": sha, "wall_seconds": 0.0}


def shadow_base() -> Path:
    """THE SCRATCH ESTATE, built once per run under $TMPDIR: a copy of the harness, two shadow suites
    and a stub under this suite's own name, one shadow record per id before PLANT_STAGE_T, and the
    shadow transcripts FILED by running the shadow suites once with --refile-transcript."""
    if "shadow" in CTX:
        return CTX["shadow"]
    ids = before(PLANT_STAGE_T)
    if any(x not in ids for x in (SHADOW_A_T[0], SHADOW_B_T[0], SHADOW_MIRROR_T, SHADOW_OWN_T, SHADOW_ABSENT_T)):
        raise RuntimeError("a shadow record id is not a record before the plants' stage")
    root = Path(CTX["scratch"]) / "shadow_base"
    (root / "scripts").mkdir(parents=True)
    shutil.copyfile(ROOT / "scripts" / "tierc12_fx.py", root / "scripts" / "tierc12_fx.py")
    for _, name in (SHADOW_A_T, SHADOW_B_T):
        (root / "scripts" / name).write_text(SHADOW_SUITE_TEXT, encoding="utf-8")
    (root / "scripts" / OWN).write_text(SHADOW_OWN_TEXT, encoding="utf-8")
    cache = Path(tempfile.mkdtemp(prefix="cache_", dir=CTX["scratch"]))
    fixtures, named = {}, {}
    for (rid, name), tail in ((SHADOW_A_T, ""), (SHADOW_B_T, f" --stage={SHADOW_B_T[0]}")):
        suite, rel = f"scripts/{name}{tail}", f"{SHADOW_DIR_T}/FIXTURES_SHADOW_{rid}.txt"
        rc, text, _ = run_one(root, shlex.split(suite) + [REFILE_FLAG_T], cache)
        if rc != 0 or not (root / rel).is_file():
            raise RuntimeError(f"the shadow suite {name} did not file its transcript (exit {rc})")
        fixtures[rid], named[rid] = [shadow_row(root, suite, rel, False)], f"scripts/{name}"
    first = (root / fixtures[SHADOW_A_T[0]][0]["transcript"]).read_bytes()
    listed = ((SHADOW_MIRROR_T, SHADOW_B_T[1], "MIRROR", True), (SHADOW_OWN_T, OWN, "SWEEP", False))
    for rid, name, stem, prov in listed:
        rel = f"{SHADOW_DIR_T}/FIXTURES_SHADOW_{stem}.txt"
        (root / rel).write_bytes(first)
        fixtures[rid] = [shadow_row(root, f"scripts/{name} --stage={rid}", rel, prov)]
    named[SHADOW_OWN_T] = f"scripts/{OWN}"
    for rid in ids:
        shas = {p: {"bytes": (root / p).stat().st_size, "sha256": sha_file(root / p)}
                for p in ([named[rid]] if rid in named else [])}
        put_json(root / T12_T / "progress" / PG.record_name(rid),
                 {"stage": rid, "status": PG.COMPLETE, "artifact_shas": shas, "fixtures": fixtures.get(rid, [])})
    CTX["shadow"] = root
    return root


def shadow_findings(mutate=None, lens: bool = False) -> list:
    """The detector the real leg runs — `sweep` — on a COPY of the scratch estate with one mutation;
    `lens` runs it as under --root=DIR (a scratch DIR beside the copy)."""
    CTX["n"] = CTX.get("n", 0) + 1
    root = Path(CTX["scratch"]) / f"shadow_{CTX['n']}"
    shutil.copytree(shadow_base(), root)
    if mutate is not None:
        mutate(root)
    return sweep(Estate(root), PLANT_STAGE_T, before(PLANT_STAGE_T), whole=True,
                 lens=Path(CTX["scratch"]) / f"lens_{CTX['n']}" if lens else None)["findings"]


def edit_record(root: Path, rid: str, change) -> None:
    p = root / T12_T / "progress" / PG.record_name(rid)
    doc = json.loads(p.read_text(encoding="utf-8"))
    change(doc)
    put_json(p, doc)


def edit_script(root: Path, name: str, old: str, new: str) -> None:
    p = root / "scripts" / name
    p.write_text(mut(p.read_text(encoding="utf-8"), old, new), encoding="utf-8")


def bend_byte(root: Path, rid: str) -> None:
    """One byte of the transcript a shadow record names, flipped in place (the record untouched)."""
    doc = json.loads((root / T12_T / "progress" / PG.record_name(rid)).read_text(encoding="utf-8"))
    p = root / doc["fixtures"][0]["transcript"]
    raw = bytearray(p.read_bytes())
    raw[len(raw) // 2] ^= 1
    p.write_bytes(bytes(raw))


def unrolled(root: Path) -> None:
    (root / "scripts" / SHADOW_UNROLLED_T).write_text(SHADOW_SUITE_TEXT, encoding="utf-8")
    edit_record(root, SHADOW_A_T[0], lambda d: d["artifact_shas"].update({f"scripts/{SHADOW_UNROLLED_T}": {}}))


def sweep_break():
    if shadow_findings() or shadow_findings(lens=True):
        raise RuntimeError("the unmutated scratch estate is not GREEN — the plants would prove nothing")
    a, b = SHADOW_A_T, SHADOW_B_T
    rows = [
        ("a shadow suite exiting 1 (its transcript unmoved)", "SWEEP-EXIT",
         lambda: shadow_findings(lambda r: edit_script(r, a[1], "sys.exit(main())", "main()\nsys.exit(1)"))),
        ("a shadow transcript of record bent by one byte (a _rerun.txt must appear and be caught)", "SWEEP-RERUN",
         lambda: shadow_findings(lambda r: bend_byte(r, a[0]))),
        ("an unrolled tierc12_zz_fixtures.py on disk, named by a shadow record", "SWEEP-TOTALITY",
         lambda: shadow_findings(unrolled)),
        ("a roll entry whose script is missing", "SWEEP-SCRIPT-MISSING",
         lambda: shadow_findings(lambda r: (r / "scripts" / a[1]).unlink())),
        ("an invocation recorded with a leg filter (a _partial.txt appears)", "SWEEP-PARTIAL",
         lambda: shadow_findings(lambda r: edit_record(
             r, a[0], lambda d: d["fixtures"][0].update(suite=d["fixtures"][0]["suite"] + " shadow")))),
        ("a shadow transcript whose NOT RUN count is one more than its record's legs_not_run", "SWEEP-TALLY",
         lambda: shadow_findings(lambda r: edit_record(
             r, b[0], lambda d: d["fixtures"][0].update(legs_not_run=d["fixtures"][0]["legs_not_run"] - 1)))),
        ("a shadow provenance transcript bent by one byte", "SWEEP-PROVENANCE",
         lambda: shadow_findings(lambda r: bend_byte(r, SHADOW_MIRROR_T))),
        ("a shadow record whose invocation carries --refile-transcript", "SWEEP-REFILE",
         lambda: shadow_findings(lambda r: edit_record(
             r, a[0], lambda d: d["fixtures"][0].update(suite=d["fixtures"][0]["suite"] + " " + REFILE_FLAG_T)))),
        ("a record of the roll's range absent", "SWEEP-RECORD-ABSENT",
         lambda: shadow_findings(lambda r: (r / T12_T / "progress" / PG.record_name(SHADOW_ABSENT_T)).unlink())),
        ("a shadow suite that writes into its scratch cache directory", "SWEEP-CACHE",
         lambda: shadow_findings(lambda r: edit_script(
             r, a[1], "import sys\n", "import os\nimport sys\n\nopen(os.path.join(os.environ[\"NAIAD_CACHE_DIR\"], "
                                      "\"planted\"), \"w\").close()\n"))),
        ("a shadow record whose invocation is not a tierc12 suite", "SWEEP-SUITE",
         lambda: shadow_findings(lambda r: edit_record(
             r, a[0], lambda d: d["fixtures"][0].update(suite=SHADOW_NOT_SUITE_T)))),
        ("under --root=DIR, a shadow suite whose transcript is no longer its transcript of record", "SWEEP-ROOT",
         lambda: shadow_findings(lambda r: edit_script(r, a[1], *SHADOW_BANNER_T), lens=True)),
    ]
    return FX.plants(rows)


def sweep_real():
    stage, E = CTX["stage"], CTX["estate"]
    ids, whole = roll_ids(stage), is_full(stage)
    res = sweep(E, stage, ids, whole=whole, lens=CTX["lens"], tell=FX.clock)
    CTX["clock"]["invocations"] = clock_rows(res["rows"])
    for r in res["rows"]:
        FX.say(roll_line(r))
    f = res["findings"]
    ran = sum(1 for r in res["rows"] if r["ran"])
    bare = [rid for rid in ids if rid in E.recs and not (E.recs[rid].get("fixtures") or [])]
    prev = PG.ORDER[PG.ORDER.index(stage) - 1]
    what = (f"the full sweep — every record before {stage} in RESUME_ORDER, then the children in no position"
            if whole else f"the stretch after {prev} and before {stage} in RESUME_ORDER")
    return (not f), (
        f"the roll at {stage} ({what}): " + (
            f"{len(ids)} record(s) {ids}" + (f", {len(bare)} of them with no fixture record {bare}" if bare else "")
            + f"; {len(res['rows'])} invocation(s) — {ran} re-run one at a time in fresh processes under the run "
            f"line, each exit 0 with its transcript's sha after == before == its record's transcript_sha_after, no "
            f"_rerun.txt or _partial.txt beside it and a tally of zero RED, GREEN + NOT RUN == legs_total, NOT RUN "
            f"== the record's legs_not_run; {len(res['rows']) - ran} listed by name and not run, held to their "
            f"record's transcript sha and tally" if ids else "EMPTY — no record closed between the two gates")
        + f"; TOTALITY: every script the roll invokes is on file and named by a record before {stage}"
        + ("; every recorded suite but this one is invoked by a roll entry" if whole else
           f" (the converse — every recorded suite rolled — is of record at the full sweep, {FULL_FROM_T})")
        + (f" — {len(f)} finding(s): " + " | ".join(f) if f else ""))


def clock_rows(rows) -> list:
    return [{"record": r["record"], "suite": r["suite"], "kind": r["kind"], "ran": r["ran"], "exit_code": r["exit"],
             "wall_seconds": None if r["wall"] is None else round(r["wall"], 1), "load_avg_before": r["load"],
             "transcript": r["transcript"], "transcript_sha256": r["sha"], "findings": r["findings"]} for r in rows]


# ═══════════════════════════════════════════════════════ TRANSCRIPTS OF RECORD, AS BLOCKS [L-0.14 B, C]
def blocks_of(text: str) -> list:
    """The blocks of a transcript: [{id, fid, parts, state, body}].  A header is `<block id> — <title>`
    after an empty line; the block runs to the next empty line; its state is its one state line."""
    lines, out = text.split("\n"), []
    for i in range(1, len(lines)):
        if lines[i - 1] == "" and lines[i] and not lines[i].startswith(" ") and " — " in lines[i]:
            bid = lines[i].split(" — ", 1)[0]
            j = i + 1
            while j < len(lines) and lines[j] != "":
                j += 1
            body = lines[i + 1:j]
            states = [w for w in STATES_T if any(x.startswith(f"  [{w}] {bid}: ") for x in body)]
            fid, _, qual = bid.partition(" [")
            out.append({"id": bid, "fid": fid, "parts": qual[:-1].split(QUAL_SEP_T) if qual.endswith("]") else [],
                        "state": states[0] if len(states) == 1 else "UNREADABLE", "body": body})
    return out


def all_blocks(tset) -> list:
    return [dict(b, path=t["path"], record=t["record"]) for t in tset for b in blocks_of(t["text"])]


def closed_regs(b: dict) -> list:
    """The registrations a PASS block prints `CLOSED-NO-BOOK <id>` for, on a line that states a result."""
    if b["state"] != "PASS":
        return []
    return sorted({reg for x in b["body"] if not x.startswith(NOT_REAL_T) for reg in CLOSED_RX_T.findall(x)})


def contract_name(fid: str):
    """THE NAME -> BLOCK MAP, read backwards: the contract name a FID answers, or None (an added FID)."""
    for name, fids in SET_NAMES_T.items():
        if fid in fids:
            return name
    for name in PREFIX_NAMES_T:
        if fid.startswith(name):
            return name
    return fid if fid in NAMES_T else None


def tset_of(E: Estate, stage: str) -> list:
    """The transcripts of record at `stage`: those the fixture records of the records before it name
    (a transcript is of record once a record names it) [AM-32; seam 64]."""
    seen, out = set(), []
    for rid in before(stage):
        for row in (E.recs.get(rid) or {}).get("fixtures") or []:
            rel = str(row.get("transcript", ""))
            if rel and rel not in seen and (E.root / rel).is_file():
                seen.add(rel)
                out.append({"record": rid, "path": rel, "text": (E.root / rel).read_text(encoding="utf-8")})
    return out


def statuses_of(E: Estate) -> dict:
    out = {}
    for reg in REG_IDS_T:
        p = E.root / STATUS_REL_T.format(reg=reg)
        if p.is_file():
            out[reg] = json.loads(p.read_text(encoding="utf-8"))
    return out


def stamp_books_of(E: Estate, stage: str) -> list:
    return sorted({m.group(1) for rid in before(stage) for p in (E.recs.get(rid) or {}).get("artifact_shas") or {}
                   for m in [STAMP_TABLE_RX_T.fullmatch(p)] if m})


# ═══════════════════════════════════════════════════════ F-ROLL [L-0.19]
def roll(names, tset, statuses: dict, stamp_books) -> tuple:
    """The contract's names rolled over a transcript set -> (rows, findings, added).  A row's `absent`
    findings (no block, a required qualifier missing) read NOT YET DUE before TC12-FIX; its `bad`
    findings are RED at any gate."""
    blocks, findings, rows = all_blocks(tset), [], []
    if list(names) != list(NAMES_T):
        findings.append(
            f"ROLL-NAMES: the pin door parses {len(list(names))} fixture name(s) from the contract's FIXTURES line; "
            f"parsed and not typed {sorted(set(names) - set(NAMES_T))}, typed and not parsed "
            f"{sorted(set(NAMES_T) - set(names))}" + ("" if set(names) != set(NAMES_T) else ", the order differs"))
    for name in NAMES_T:
        mine = [b for b in blocks if contract_name(b["fid"]) == name]
        absent, bad = [], []
        n_pass = sum(1 for b in mine if b["state"] == "PASS")
        if not n_pass:
            absent.append(f"ROLL-NO-BLOCK {name}: no {'PASS' if mine else 'fixture'} block in a transcript of record")
        not_built = [b["id"] for b in mine if b["state"] == "NOT BUILT" and b["fid"] in NOT_BUILT_FIDS_T]
        for b in mine:
            if b["state"] == "NOT RUN":
                bad.append(f"ROLL-NOT-RUN {name}: the block {b['id']} of {b['path']} stands NOT RUN")
            elif b["state"] != "PASS" and b["id"] not in not_built:
                bad.append(f"ROLL-NOT-PASS {name}: the block {b['id']} of {b['path']} reads {b['state']}")
        instances = {b["parts"][-1] for b in mine if b["parts"]}
        words = {b["parts"][0].split(" ")[0] for b in mine if b["parts"]}
        lack = [q for q in REQUIRED_INSTANCE_T.get(name, ()) if q not in instances]
        lack += [q for q in REQUIRED_WORD_T.get(name, ()) if q not in words]
        lack += [q for q in (stamp_books if name == STAMP_FID_T else ()) if q not in instances]
        absent += [f"ROLL-QUALIFIER {name}: no block carries the required qualifier `{q}`" for q in lack]
        rows.append({"name": name, "n": len(mine), "n_pass": n_pass, "not_built": not_built, "absent": absent,
                     "bad": bad, "closed": sorted({reg for b in mine for reg in closed_regs(b)}),
                     "paths": sorted({b["path"] for b in mine})})
        findings += absent + bad
    for b in blocks:
        for reg in closed_regs(b):
            status = statuses.get(reg)
            if status is None or status.get("status") != STATUS_CLOSED_T:
                findings.append(
                    f"ROLL-CLOSED-STATUS {reg}: the block {b['id']} of {b['path']} prints CLOSED-NO-BOOK {reg}; its "
                    f"STATUS.json " + ("is not on file" if status is None else f"reads {status.get('status')!r}"))
    added = {}
    for b in blocks:
        if contract_name(b["fid"]) is None:
            added.setdefault(b["fid"], []).append(b["state"])
    return rows, findings, added


def roll_word(r: dict, due: bool) -> str:
    """What the roll prints for one contract name."""
    if r["bad"] or (due and r["absent"]):
        word = "RED"
    elif r["absent"]:
        lack = [x.split("`")[1] for x in r["absent"] if x.startswith("ROLL-QUALIFIER")]
        word = "NOT YET DUE" + (f" (qualifier(s) {lack})" if r["n_pass"] else "")
    elif r["closed"]:
        word = "PASS (row closed by precondition: real legs CLOSED-NO-BOOK)"
    else:
        word = "PASS"
    return (f"{r['name']}: {word} — {r['n_pass']} PASS of {r['n']} block(s)"
            + (f", {len(r['not_built'])} NOT BUILT {r['not_built']}" if r["not_built"] else "")
            + (f", closed {r['closed']}" if r["closed"] else "") + (f" in {r['paths']}" if r["paths"] else ""))


# ── the specimen: a transcript set the HARNESS writes in memory ──
def spec_break():
    return FX.plants([("a bent copy", "DETECTOR", lambda: ["DETECTOR caught"])])


def spec_text(specs) -> str:
    """One specimen transcript: `specs` = (block id, a line the real leg says or None, the PASS words
    — or None for a NOT RUN block)."""
    def real(line, why):
        def leg():
            if line:
                FX.say(line)
            return True, why
        return leg

    with FX.capture() as s:
        FX.header("SPECIMEN — a transcript the harness writes in memory", seed=CTX["seed"])
        for bid, line, why in specs:
            if why is None:
                FX.not_run(SPEC_NOT_RUN_T, "specimen", "the body file is absent")
            else:
                FX.prove(bid, "specimen", "the copy is bent", "the record is bent", spec_break, real(line, why))
        FX.tally()
    return "\n".join(s["LINES"]) + "\n"


def specimen(drop=lambda bid: False, not_run: bool = False, misplaced: bool = False) -> list:
    """THE SPECIMEN SET [{record, path, text}]: the blocks of SPECIMEN_T, and one `F-TYPED-FLOW [<pin>]`
    block per contract and fitted pin of the register, in the specimen transcript of the pin's first
    consumer — a [FLOW] line each, except the first pin whose only consumer is the closed row's record,
    whose block prints CLOSED-NO-BOOK instead (`misplaced` files that block under another record)."""
    record, reg, trav = SPEC_CLOSED_T
    closed_words = f"CLOSED-NO-BOOK {reg} — the specimen STATUS reads {STATUS_CLOSED_T} and lists no arm"
    per = {rid: [(bid, None, closed_words if bid == trav else "holds") for bid in bids] for rid, bids in SPECIMEN_T}
    if not_run:
        per[SPECIMEN_T[1][0]].append((SPEC_NOT_RUN_T, None, None))
    pins = [r for r in PINS.register() if r["kind"] in FLOW_KINDS_T]
    closed_pin = next(r["pin"] for r in pins if r["consumers"] == [record])
    for r in pins:
        bid = f"F-TYPED-FLOW [{r['pin']}]"
        if r["pin"] == closed_pin:
            per.setdefault(SPEC_ELSEWHERE_T if misplaced else record, []).append((bid, None, closed_words))
        else:
            per.setdefault(r["consumers"][0], []).append(
                (bid, FLOW_FORM_T.format(pin=r["pin"], door=r["door"], witness=r["witness"]), "the bend moved"))
    return [{"record": rid, "path": f"specimen/{rid}.txt", "text": spec_text([s for s in per[rid] if not drop(s[0])])}
            for rid in sorted(per)]


def bent(tset, old: str, new: str) -> list:
    """A copy of a transcript set with one line of one transcript changed (the anchor stands once)."""
    if sum(t["text"].count(old) for t in tset) != 1:
        raise RuntimeError("the plant's anchor does not stand exactly once in the specimen set")
    return [dict(t, text=t["text"].replace(old, new)) for t in tset]


def spec_roll(tset, names=NAMES_T, statuses=None) -> list:
    return roll(names, tset, SPEC_STATUS_T if statuses is None else statuses, SPEC_STAMPS_T)[1]


def names_of_copy() -> list:
    """The pin door's parse of a SCRATCH COPY of the contract prefix with one fixture name added."""
    d = Path(tempfile.mkdtemp(prefix="contract_", dir=CTX["scratch"]))
    prefix = PINS.prefix()
    raw = mut("\n".join(prefix["lines"]), *SPEC_NEW_NAME_T).encode("utf-8")
    (d / "contract.md").write_bytes(raw)
    put_json(d / "STEP_Q.json", {"artifact_shas": {PINS.CONTRACT_REL: {"bytes": len(raw),
                                                                         "sha256": FX.sha_bytes(raw)}}})
    return PINS.Door(contract=d / "contract.md", step_q=d / "STEP_Q.json").fixture_names()


def roll_control() -> list:
    """THE CONTROL, which must stay GREEN: a FAIL block of an added FID leaves its contract name untouched."""
    added, name = SPEC_ADDED_FAIL_T
    tset = bent(specimen(), f"  [PASS] {added}: ", f"  [FAIL] {added}: ")
    rows, findings, extra = roll(NAMES_T, tset, SPEC_STATUS_T, SPEC_STAMPS_T)
    if "FAIL" not in extra.get(added, []):
        findings.append(f"ROLL-CONTROL: the control's block {added} was not read as a FAIL block of an added FID")
    return findings + [f"ROLL-CONTROL: the name {name} moved" for r in rows if r["name"] == name and r["bad"]]


def roll_break():
    if spec_roll(specimen()) or roll_control():
        raise RuntimeError("the unbent specimen set or the control is not GREEN — the plants would prove nothing")
    closed = SPEC_CLOSED_T[1]
    built = dict(SPEC_STATUS_T, **{closed: dict(SPEC_STATUS_T[closed], status=STATUS_BUILT_T)})
    return FX.plants([
        ("a transcript-set copy with the F-TRAV blocks removed", "ROLL-NO-BLOCK F-TRAV",
         lambda: spec_roll(specimen(drop=lambda bid: bid.split(" [")[0] == "F-TRAV"))),
        ("a contract-prefix scratch copy with one fixture name added", "ROLL-NAMES",
         lambda: spec_roll(specimen(), names=names_of_copy())),
        ("every `F-SFP [...]` block removed while F-SFP-MIRROR stays PASS", "ROLL-NO-BLOCK F-SFP",
         lambda: spec_roll(specimen(drop=lambda bid: bid.split(" [")[0] == "F-SFP"))),
        ("the block `F-GATE [SET · P-BRD-1]` and its sibling P-BRD-1 blocks removed", "ROLL-QUALIFIER F-GATE",
         lambda: spec_roll(specimen(drop=lambda bid: bid.startswith("F-GATE [") and bid.endswith("P-BRD-1]")))),
        (f"a `CLOSED-NO-BOOK {closed}` line beside a STATUS copy reading BUILT", "ROLL-CLOSED-STATUS",
         lambda: spec_roll(specimen(), statuses=built)),
        (f"the block `{SPEC_FAIL_T}` turned FAIL in a transcript copy", "ROLL-NOT-PASS F-DIR",
         lambda: spec_roll(bent(specimen(), f"  [PASS] {SPEC_FAIL_T}: ", f"  [FAIL] {SPEC_FAIL_T}: "))),
        (f"a NOT RUN block `{SPEC_NOT_RUN_T}` in a transcript copy", "ROLL-NOT-RUN F-TOLL",
         lambda: spec_roll(specimen(not_run=True))),
    ])


def roll_real():
    stage, E = CTX["stage"], CTX["estate"]
    tset = tset_of(E, stage)
    rows, f, added = roll(PINS.fixture_names(), tset, statuses_of(E), stamp_books_of(E, stage))
    for r in rows:
        FX.say(f"  [NAME] {roll_word(r, True)}")
    for fid in added:
        FX.say(f"  [ADDED] {fid}: {len(added[fid])} block(s) — "
               + ", ".join(f"{added[fid].count(w)} {w}" for w in STATES_T + ("UNREADABLE",) if w in added[fid]))
    f = f + roll_control()
    return (not f), (
        f"the pin door parses the {len(NAMES_T)} names of the contract's FIXTURES line, equal to the typed referee, "
        f"in order; over the {len(tset)} transcript(s) of record before {stage} every name has a PASS block, every "
        f"block of its FID(s) is PASS, no block of a contract-named FID stands NOT RUN, every required qualifier is "
        f"present, and every CLOSED-NO-BOOK line names a registration whose STATUS.json reads {STATUS_CLOSED_T}; "
        f"{len(added)} added FID(s) are listed after the contract's; control GREEN: on the specimen set a FAIL "
        f"block {SPEC_ADDED_FAIL_T[0]} leaves the name {SPEC_ADDED_FAIL_T[1]} untouched (it is RED as its own, added "
        f"fixture)" + (f" — {len(f)} finding(s): " + " | ".join(f) if f else ""))


# ═══════════════════════════════════════════════════════ F-TYPED-TOTAL [L-0.17]
def total(register, tset, statuses: dict) -> tuple:
    """Every contract and fitted pin flowed; every range book has its F-TRAV [e] instance.
    -> (lines, findings): one line per pin and per range book, where its proof stands."""
    blocks = [b for b in all_blocks(tset) if b["state"] == "PASS"]
    flows = {}
    for b in blocks:
        for x in b["body"]:
            m = FLOW_RX_T.fullmatch(x)
            if m:
                flows.setdefault(m.group(1), f"[FLOW] in {b['id']} of {b['path']}")
    lines, findings = [], []
    for r in register:
        if r["kind"] not in FLOW_KINDS_T:
            continue
        pin = r["pin"]
        closed = next((b for b in blocks if closed_regs(b) and b["parts"] and b["parts"][-1] == pin
                       and b["record"] in r["consumers"]), None)
        if pin in flows:
            lines.append(f"{pin}: {flows[pin]}")
        elif closed is not None:
            lines.append(f"{pin}: CLOSED-NO-BOOK {closed_regs(closed)[0]} in {closed['id']} of {closed['path']}")
        else:
            findings.append(f"TOTAL-NO-FLOW {pin}: a {r['kind']} pin of the register that no [FLOW] line of a PASS "
                            f"block names, and no CLOSED-NO-BOOK block of its consumers {r['consumers']}")
    trav = [b for b in blocks if b["fid"] == TRAV_FID_T and len(b["parts"]) == 2 and b["parts"][0] == TRAV_LEG_T]
    for reg in RANGE_REGS_T:
        status = statuses.get(reg)
        if status is None:
            findings.append(f"TOTAL-NO-TRAV {reg}: its STATUS.json is not on file — its range books cannot be read")
        elif status.get("status") == STATUS_CLOSED_T:
            hit = next((b for b in trav if reg in closed_regs(b)), None)
            if hit is None:
                findings.append(f"TOTAL-NO-TRAV {reg}: closed by precondition, and no PASS {TRAV_FID_T} "
                                f"[{TRAV_LEG_T} · …] block prints CLOSED-NO-BOOK {reg}")
            else:
                lines.append(f"{reg}: CLOSED-NO-BOOK in {hit['id']} of {hit['path']}")
        else:
            for arm in [a for a in status.get("arms") or [] if a != STRIP_ARM_T]:
                book = reg + BOOK_SEP_T + arm
                hit = next((b for b in trav if b["parts"][1] == book), None)
                if hit is None:
                    findings.append(f"TOTAL-NO-TRAV {book}: a range book with no PASS {TRAV_FID_T} [{TRAV_LEG_T} · "
                                    f"{book}] block")
                else:
                    lines.append(f"{book}: {hit['id']} of {hit['path']}")
    return lines, findings


def spec_total(tset) -> list:
    return total(PINS.register(), tset, SPEC_STATUS_T)[1]


def total_break():
    if spec_total(specimen()):
        raise RuntimeError("the unbent specimen set is not GREEN — the plants would prove nothing")
    row = next(r for r in PINS.register() if r["kind"] in FLOW_KINDS_T and r["consumers"] != [SPEC_CLOSED_T[0]])
    line = FLOW_FORM_T.format(pin=row["pin"], door=row["door"], witness=row["witness"]) + "\n"
    block, book = SPEC_BOOK_T
    return FX.plants([
        (f"a transcript copy with the [FLOW] line of {row['pin']} removed", f"TOTAL-NO-FLOW {row['pin']}",
         lambda: spec_total(bent(specimen(), line, ""))),
        (f"the block `{block}` removed from a transcript-set copy", f"TOTAL-NO-TRAV {book}",
         lambda: spec_total(specimen(drop=lambda bid: bid == block))),
        ("a pin's CLOSED-NO-BOOK block filed in a transcript of a record that is not its consumer", "TOTAL-NO-FLOW",
         lambda: spec_total(specimen(misplaced=True))),
    ])


def total_real():
    stage, E = CTX["stage"], CTX["estate"]
    register, tset = PINS.register(), tset_of(E, stage)
    lines, f = total(register, tset, statuses_of(E))
    for x in lines:
        FX.say(f"  [TOTAL] {x}")
    pins = [r["pin"] for r in register if r["kind"] in FLOW_KINDS_T]
    return (not f), (
        f"every one of the {len(pins)} register rows of kind {list(FLOW_KINDS_T)} is named by a [FLOW] line of a "
        f"PASS block of a transcript of record before {stage}, or by a PASS block `<FID> [<pin>]` printing "
        f"CLOSED-NO-BOOK in a transcript of one of its consumers; every range book of {list(RANGE_REGS_T)} (each "
        f"arm its STATUS.json lists but `{STRIP_ARM_T}`; a closed registration by its CLOSED-NO-BOOK block) has a "
        f"PASS {TRAV_FID_T} [{TRAV_LEG_T} · <book>] block"
        + (f" — {len(f)} finding(s): " + " | ".join(f) if f else ""))


# ═══════════════════════════════════════════════════════ STDOUT ONLY — what moves after the gate
def live(E: Estate, stage: str, args) -> int:
    """What is true NOW and moves with later records or the working tree: never a line of the
    transcript.  Returns 1 if a `--full` live pass found a RED invocation, else 0."""
    clock = CTX["clock"]
    clock["roll_records_not_verified"] = {
        r["record"]: r["why"] for r in PG.ledger(E.root)
        if r["record"] in roll_ids(stage) and r["record"] in E.recs and r["status"] != PG.COMPLETE}
    for rid, why in clock["roll_records_not_verified"].items():
        FX.clock(f"LEDGER NOW · {rid} is not COMPLETE-VERIFIED from files [{' · '.join(why)}] — its invocations "
                 f"cannot re-pass until a record on file re-records what moved [L-0.4 (1)]")
    named = {p for r in E.recs.values() for p in r.get("artifact_shas") or {}}
    on_disk = sorted(f"scripts/{p.name}" for p in (ROOT / "scripts").glob("tierc12_*_fixtures.py"))
    invoked = {e["script"] for e in entries(E, list(E.recs))}
    clock["unrecorded_suites"] = [p for p in on_disk if p not in named]
    clock["recorded_suites_no_row_yet"] = [p for p in on_disk if p in named and Path(p).name not in invoked | {OWN}]
    for p in clock["unrecorded_suites"]:
        FX.clock(f"UNRECORDED: {p} is on disk and no record on file names it")
    for p in clock["recorded_suites_no_row_yet"]:
        FX.clock(f"NO ROW YET: {p} is named by a record and no fixture record on file invokes it")
    tset, statuses, due = tset_of(E, stage), statuses_of(E), is_full(stage)
    rows = roll(PINS.fixture_names(), tset, statuses, stamp_books_of(E, stage))[0]
    clock["contract_roll_now"] = [roll_word(r, due) for r in rows]
    for x in clock["contract_roll_now"]:
        FX.clock(f"ROLL NOW · {x}")
    lines, missing = total(PINS.register(), tset, statuses)
    clock["flow_total_now"] = {"proven": len(lines), "open": len(missing)}
    FX.clock(f"FLOW NOW · {len(lines)} pin(s) or range book(s) proven in a transcript of record before {stage}; "
             f"{len(missing)} open ({'RED' if due else 'not yet due — of record at ' + FULL_FROM_T})")
    if FULL_FLAG_T not in args or is_full(stage):
        return 0
    rest = [rid for rid in before(stage) if rid not in stretch(stage)]
    lens = None if CTX["lens"] is None else CTX["lens"] / LIVE_DIR_T
    res = sweep(E, stage, rest, whole=False, lens=lens, tell=FX.clock)
    clock["full_live_pass"] = clock_rows(res["rows"])
    for r in res["rows"]:
        FX.clock("FULL NOW ·" + roll_line(r)[len("  [ROLL]"):])
    FX.clock(f"FULL NOW · {len(res['rows'])} invocation(s) of the {len(rest)} other record(s) before {stage}: "
             + (f"{len(res['findings'])} finding(s): " + " | ".join(res["findings"]) if res["findings"] else "GREEN"))
    return 1 if res["findings"] else 0


def write_clock(root: Path, stage: str) -> None:
    """The clock record — not an artifact, never hashed.  Written only beside a filed transcript."""
    if not root.is_dir():
        return
    d = root / CLOCK_DIR_T
    d.mkdir(exist_ok=True)
    put_json(d / PG.record_name(stage), CTX["clock"])


# ═══════════════════════════════════════════════════════ THE ROLL OF THIS SUITE — one block list per stage
SWEEP_FIXTURES = (
    ("F-SWEEP", "the roll re-passes now: every recorded invocation re-run in a fresh process [L-0.11]",
     "on a scratch estate of shadow suites and shadow records, a suite exiting 1, a transcript of record bent by "
     "one byte, a recorded suite that no roll entry invokes, a roll entry whose script is missing, an invocation "
     "with a leg filter, a NOT RUN count one more than its record's, a provenance transcript bent by one byte, an "
     "invocation carrying --refile-transcript, an absent record, a suite writing into its scratch cache, an entry "
     "that is no tierc12 suite or, under --root=DIR, a suite whose transcript differs from its transcript of "
     "record is not caught by its named detector",
     "for an invocation of the roll the exit code is not 0; the transcript's sha after the run, before it and the "
     "record's transcript_sha_after are not one value; a _rerun.txt or _partial.txt stands beside the transcript; "
     "the tally does not read zero RED with GREEN + NOT RUN == legs_total and NOT RUN == the record's "
     "legs_not_run; a record of the roll's range is not on file; an entry is not a tierc12 suite invocation or "
     "carries --refile-transcript; totality fails; a provenance transcript's sha differs from its record; or, "
     "under --root=DIR, the transcript an invocation writes there is not byte-equal to its transcript of record",
     sweep_break, sweep_real),
)
FIX_FIXTURES = (
    ("F-ROLL", "the contract's fixture list is a totality: every name a PASS block [L-0.19]",
     "on a transcript-set copy the F-TRAV blocks removed, every F-SFP block removed beside a PASS F-SFP-MIRROR, "
     "the P-BRD-1 blocks of F-GATE removed, a block turned FAIL, a NOT RUN block of a contract-named FID, a "
     "CLOSED-NO-BOOK line beside a STATUS copy reading BUILT, or a contract-prefix copy with one fixture name "
     "added, is not caught by its named detector",
     "the parsed name list differs from the referee; a contract name matches no fixture block in any transcript "
     "of record; a matched block is not PASS; a required qualifier is absent; a NOT RUN block of a contract-named "
     "FID stands; or a block prints CLOSED-NO-BOOK for a registration whose STATUS.json reads BUILT",
     roll_break, roll_real),
    ("F-TYPED-TOTAL", "every contract pin and every fitted pin flowed; every range book has its F-TRAV [e] [L-0.17]",
     "a transcript copy with one pin's [FLOW] line removed, a range book's F-TRAV [e] block removed, or a pin's "
     "CLOSED-NO-BOOK block filed under a record that is not its consumer, is not caught by its named detector",
     "a contract or fitted pin of the register is named by no [FLOW] line of a PASS block and by no "
     "CLOSED-NO-BOOK block of its consumer, or a range book has no GREEN F-TRAV [e · <book>] instance",
     total_break, total_real),
)


def fixtures_of(stage: str) -> tuple:
    return SWEEP_FIXTURES + (FIX_FIXTURES if is_full(stage) else ())


def substrate_header() -> dict:
    """The header's pin and snapshot name, from Stage D's records at their certified shas."""
    pin = json.loads(PG.read_certified(PIN_T, ROOT))
    manifest = json.loads(PG.read_certified(MANIFEST_T, ROOT))
    return {"substrate": Path(str(manifest[SNAPSHOT_KEY_T])).name, "as_of_iso": pin["as_of_last_closed_4h"],
            "pin": pin["as_of_last_closed_4h_close_ms"]}


def typed_lines(stage: str) -> list:
    whole = is_full(stage)
    out = [
        f"--stage={stage} · THE ROLL [L-0.11]: " + (
            f"the full sweep — every record before {stage} in RESUME_ORDER, then the children in no position "
            f"{[c for c in PG.walk_order() if c not in PG.RESUME_ORDER]} when on file" if whole else
            f"the stretch that closed since the last ORDER-stage gate — the records after "
            f"{PG.ORDER[PG.ORDER.index(stage) - 1]} and before {stage} in RESUME_ORDER: {stretch(stage)}; the full "
            f"sweep is of record from {FULL_FROM_T}"),
        f"THE RUN LINE of every invocation: {INTERPRETER_T} {' '.join(RUN_FLAGS_T)} <the record's suite string>, cwd "
        f"= the tree's root, one at a time, a fresh process each; {ENV_LINE_T}; {CACHE_VAR_T} = `{SNAPSHOT_KEY_T}` "
        f"of {MANIFEST_T} at its certified sha (a per-run scratch directory, asserted empty afterwards, while the "
        f"{SUBSTRATE_RECORD_T} record is not COMPLETE-VERIFIED); {list(ENV_UNSET_T)} unset; no {REFILE_FLAG_T}; no "
        f"leg filter added",
        f"LISTED BY NAME AND NOT RUN, held to the record's transcript sha and tally: this suite's own invocations "
        f"({OWN}) and a fixture record typed `provenance: true`; an entry outside {SUITE_RX_T.pattern} or carrying "
        f"{REFILE_FLAG_T} is never run and is RED",
        f"TOTALITY under the scope law [L-0.11, AM-31]: every script the roll invokes is on file and named by a "
        f"record before {stage}; " + (
            "every recorded suite but this one is invoked by a roll entry" if whole else
            f"the converse is of record at the full sweep, {FULL_FROM_T}") + "; a suite on disk that no record "
        "names is UNRECORDED — stdout only, never RED",
        f"{ROOT_FLAG_T}DIR: each invocation is run with {ROOT_FLAG_T}DIR/{LENS_DIR_T}/<n> {REFILE_FLAG_T} appended "
        f"and the one file it writes there under its transcript's name must be byte-equal to the transcript of "
        f"record; wall seconds and load go to stdout and to <root>/{CLOCK_DIR_T}/<stage>.json (not an artifact)",
        f"the plants' scratch estate: shadow records for every id before {PLANT_STAGE_T}, shadow suites "
        f"{[SHADOW_A_T[1], SHADOW_B_T[1]]} with rows at {[SHADOW_A_T[0], SHADOW_B_T[0]]}, a provenance row at "
        f"{SHADOW_MIRROR_T}, a row of this suite's own name at {SHADOW_OWN_T}; n = 12 plants (nothing is drawn: no "
        f"seeded leg)",
    ]
    if not whole:
        return out + [
            f"F-ROLL and F-TYPED-TOTAL are of record from {FULL_FROM_T} and are no block of this transcript; before "
            f"it the contract-name roll and the flow coverage over the transcripts of record so far are printed to "
            f"stdout only (a name with no block of record yet reads NOT YET DUE)"]
    return out + [
        f"NAMES_T ({len(NAMES_T)}) {list(NAMES_T)}",
        f"THE NAME -> BLOCK MAP: a name `F-<X>` matches the FID exactly; prefix names {list(PREFIX_NAMES_T)}; FID "
        f"sets {SET_NAMES_T}",
        f"REQUIRED qualifiers: instances {REQUIRED_INSTANCE_T} · leg words {REQUIRED_WORD_T} · {STAMP_FID_T}: one "
        f"block per stamp table a record names ({STAMP_TABLE_RX_T.pattern})",
        f"STATES_T {list(STATES_T)} · NOT BUILT counted beside, never RED, for {list(NOT_BUILT_FIDS_T)} · a "
        f"CLOSED-NO-BOOK line is read on a block's result lines ({CLOSED_RX_T.pattern}) and held to "
        f"{STATUS_REL_T} of {list(REG_IDS_T)}",
        f"the flow line {FLOW_FORM_T.strip()!r} for the register kinds {list(FLOW_KINDS_T)}; a closed pin by a PASS "
        f"block `<FID> [<pin>]` printing CLOSED-NO-BOOK in a transcript of one of its consumers",
        f"range books: every arm but `{STRIP_ARM_T}` that the STATUS.json of {list(RANGE_REGS_T)} lists, as "
        f"`{TRAV_FID_T} [{TRAV_LEG_T} · <registration>{BOOK_SEP_T}<arm>]`",
        f"the specimen set: {sum(len(b) for _, b in SPECIMEN_T)} typed blocks over {len(SPECIMEN_T)} records, one "
        f"F-TYPED-FLOW block per contract and fitted pin of the register, STATUS {SPEC_STATUS_T}, stamp tables "
        f"{list(SPEC_STAMPS_T)}; n = 7 + 3 plants and one control",
    ]


def main() -> int:
    args = sys.argv[1:]
    stage = FX.opt(args, "--stage=")
    legal = PG.ORDER[PG.ORDER.index(FIRST_STAGE_T):]
    if stage not in legal:
        halt(f"--stage={stage!r}: this suite runs at the gate of an ORDER stage from {FIRST_STAGE_T} {legal}")
    at = FX.opt(args, "--at=")
    if at is not None and not re.fullmatch(r"[0-9a-f]+", at):
        halt(f"--at={at!r} is not a commit sha")
    given = FX.opt(args, "--root=")
    root = Path(given).resolve() if given is not None else ROOT / OUT_T
    E = Estate(ROOT)
    CTX.clear()
    CTX.update(stage=stage, estate=E, lens=root if given is not None else None, seed=PINS.pin("seed"),
               scratch=tempfile.mkdtemp(prefix="tc12_sweep_"),
               clock={"stage": stage, "roll": "full" if is_full(stage) else "stretch",
                      "roll_records": roll_ids(stage), "lens": given is not None, "invocations": []})
    t0 = time.time()
    try:
        code = FX.run_suite(
            args=args, root=root, transcript=f"FIXTURES_SWEEP_{stage}.txt",
            banner=f"TIER-C12 SWEEP FIXTURES at {stage} — the roll re-passes now (L-0.11); from {FULL_FROM_T} the "
                   f"contract's fixture list as a totality (L-0.19) and the flow totality (L-0.17) — break leg "
                   f"first, RED or void",
            seed=CTX["seed"], fixtures=fixtures_of(stage), typed=typed_lines(stage), **substrate_header())
        code = live(E, stage, args) or code
        CTX["clock"].update(exit_code=code, wall_seconds=round(time.time() - t0, 1),
                            load_avg_end=list(os.getloadavg()))
        write_clock(root, stage)
        return code
    finally:
        shutil.rmtree(CTX["scratch"], ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
