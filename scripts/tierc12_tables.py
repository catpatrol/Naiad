#!/usr/bin/env python
"""TIER-C12 · THE TWO TABLE WRITERS, THE COLLAR, THE MANIFEST AND THE OPEN LOG
[LEANS L-0.13, L-0.16, L-0.15, L-0.20, L-0.21; CANON-06, CANON-28; seam 15].

"as-of warranty stamps" (contract :6) · ""a SELECTION, not a result" on every non-registered table"
(contract :7).  Every parquet TC12 writes carries the nine columns of `E.TP.AS_OF_COLUMNS`, non-null
on every row, and — unless it is a registered table — the SELECTION collar.  This module is the ONE
place a TABLE of the tier is written.  It owns EXACTLY TWO parquet writers and no third; no other
non-fixture TC12 source calls `.to_parquet`, `write_table`, the lineage's put factory or `stamp_n`
for a table, and none calls a registry door of `tierc10_panel`.  (Stage D's tape writer,
`tierc12_data._write_if_changed`, writes a derived lens TAPE of the snapshot — the substrate, never
a table — and is held apart, typed and narrow, by F-WARRANTY (d).)  The stamps are the lineage's own
function, `E.TP.stamp_n`, IMPORTED through the env door (`tierc12_env` is the one TC12 module that
imports `tierc10_panel`) — never mirrored.

THE TWO WRITERS
  1. make_put(root, meta, lens) -> (put, W, K, SK)
       THE 6-dp TABLE WRITER.  `put(df, name, key, lens_=None, lens_last_closed_ms=None, meta_=None)`
       is the lineage's `put` (E.TP.make_put -> E.TB.write_table: the float columns rounded to the
       lineage's decimals, the declared key asserted unique, rows mergesorted on the key, the nine
       stamps, an atomic write, the content sha) behind this module's guards.  W / K / SK are the
       lineage's own three manifest blocks: content sha per table, declared key per table, names of
       the frames skipped because EMPTY (the lineage's skip-empty law stands outside regbooks/).
       make_put HALTs unless `root` resolves under T12 (research_outputs/tierc12 of this tree), under
       a `_det_*` twin root or under a fixture's `--root`; HALTs if `root` resolves under `regbooks/`;
       HALTs unless `meta` carries last_closed_4h_close, panel_start, span_days, panel_name, n_assets
       and substrate (so `stamp_n`'s fallbacks are never what stamps a table); HALTs on a lens that is
       no key of E.TP.LENS_MS.  `put` HALTs on a name that is not a bare table stem, on a key that is
       empty or names an absent column, and on a non-empty frame that does not carry the collar: no
       parquet a `put` root can hold is on REGISTERED_TABLES_T (its parquet rows are regbook arms).
       COLUMN ORDER of a `put` table: the frame's own, then the collar's seven (the builder collars the
       frame before it hands it in), then the nine stamps (the lineage's put appends them).
  2. put_regbook(reg_dir, arm, df, *, meta, lens, kind) -> {path, content_sha, n}
       THE REGBOOK WRITER — FULL FLOAT, no rounding (TC11's `write_regbook` law: a base arm must
       hash, on repr(float), to the book sha TC11 filed for the same campaigns).  HALT unless
       `reg_dir` resolves to .../regbooks/<registration id>/ — or to that directory's F-DET twin,
       .../regbooks/<id>/_det_<stage>/seed_<s>/ — under T12, a `_det_*` twin root or a fixture's
       `--root`, the id read from the filed registry; `kind` is one of base, scored, ladder, strip,
       tierE and agrees with the arm's name; the key [symbol, entry_close_ms] ([arm, symbol,
       entry_close_ms] when kind == "strip") asserted unique by E.TB.assert_key; rows mergesorted on
       the key; the nine stamps by E.TP.stamp_n; the collar (a descriptive table: "no interval",
       m = 0) iff kind is strip or tierE, asserted equivalent to "the arm is not on
       REGISTERED_TABLES_T"; a zero-row frame IS written, with the full schema; atomic `.tmp` then
       os.replace; content_sha = E.TB._content_sha of the full-float frame as written.  The frame
       handed in carries neither a stamp nor a collar column: this writer owns both.  COLUMN ORDER
       of an arm: the frame's own, then the nine stamps, then the collar (TC11's order).  It holds the
       ONE `.to_parquet` call site of the tier's tables; its only caller is
       `tierc12_regbook.write_arm` (L-X.24).

THE COLLAR [L-0.16]
  collar(df, would, m) -> DataFrame     a mirror of TC11-X's `collar` with one column added.  A COPY
       of `df` whose LAST seven columns are, in this order: tier = "TIER-E";
       selection_not_a_result = "a SELECTION, not a result"; gates = "nothing"; would_read_ci_only;
       m_looks_this_table = m (the number of intervals — lo, hi pairs — the table holds, every
       leave-one-asset-out panel counted); m_note (X's sentence, verbatim); promotable = False.
       `would` is one of TC11's four readings (CI_READINGS) for the whole table, or None when the
       frame already carries would_read_ci_only per row.  A descriptive table prints no interval:
       collar(df, "no interval", 0).  HALT on any other reading, on a negative or non-integer m,
       and on a column named for a verdict, a cleared bar or a spent test (FORBIDDEN_NAME_RX).
  collar_findings(df) -> [finding]      what keeps a frame from carrying the collar: COLLAR-COL ·
       COLLAR-NULL · COLLAR-TEXT · COLLAR-CI · COLLAR-PROMOTABLE · COLLAR-NAME · COLLAR-M.  [] = it
       carries it.  (A verdict WORD inside a cell is held by F-NOT's PROMOTION leg, not here.)
  REGISTERED_TABLES_T                   the typed list of L-0.16: the tables a frozen reading names
       as rows of record (T12-relative patterns).  registered(rel) -> bool.

A DECLARED GRID [L-0.15]
  grid_cells(axes) -> [cell id]         `axes` = an ordered mapping axis -> tuple of levels.  The cell
       list is the product in axis order; a cell id is the `¦`-joined `axis:level` tokens.  A grid
       table holds ONE ROW PER DECLARED CELL — an empty cell is a row with n = 0, every statistic
       NaN and a non-null nan_reason — and is collared like any other Tier-E table.
  grid_count(axes) -> int               the product of the axes' cardinalities, COMPUTED.

THE MANIFEST AND THE OPEN LOG [L-0.13; L-0.10 T1; L-0.7; CANON-28]
  write_manifest(root, *, source_script, sha, keys, skipped_empty, as_of, input_sha, pins,
                 amendments=(), code_files=(), worker_read_sets=(), licence_reads=(),
                 not_built=None, record=None, extra=None) -> dict
       ONE `build_manifest.json` per parquet directory, written by this helper and no other:
         sha, keys, skipped_empty      the writer's three blocks (W, K, SK) — content sha and
                                       declared key per table; a regbook directory skips nothing
         input_sha                     {name: sha256} of the input files the builder read
         seed                          E.SEED, by object
         as_of                         the pin or the score edge (E.PIN_ISO / E.TC11_PIN_ISO), no
                                       third instant [L-0.7]
         substrate                     the bound snapshot's name, from the lineage's own guard
         source_script, code_sha       the directory's ONE writer script (repo-relative) and
                                       {path: sha256} of it and of every file in `code_files`
         contract_sha256               the STEP Q PREFIX sha (never the whole-file sha) [L-0.1]
         leans_sha256, registry_head, registrations_sha256
                                       READ FROM THE FILES AT BUILD TIME [L-0.10 T1]: LEANS.md's
                                       sha, REGISTRY_PIN.json's head, REGISTRATIONS.json's sha —
                                       each file at its certified sha, the pin's own pointers held
                                       equal.  A builder HALTs when the registry is absent.
         amendments_of_record          the AM ids the builder names as governing this directory,
                                       each a heading on file in LEANS_AMENDMENTS.md — ids, never
                                       that file's sha: the file grows after the build, and a
                                       manifest is re-derived byte for byte by its F-DET twin
         pins                          {pin name of record: value} the builder read through a door
         not_built                     {table: reason} — a Tier-E table that could not be built as
                                       specified ("tier-e-never-halts"); absent from sha and keys
         + `extra`                     the stage's own keys (none may shadow a key above)
       sorted keys, a trailing newline, and NO clock: a key matching CLOCK_NAME_RX or named in
       E.TP.VOLATILE_META, at any depth, HALTs.
       BESIDE it the helper writes the open log, `<root>/READ_SET.json` (`READ_SET_<record id>.json`
       in a directory of SHARED_DIRS_T, where `record` is required): the sorted union, per class in
       key order, of E.read_set() over the builder process and its spawn workers, plus
       `licence_reads` (the reader's log, united and sorted).  THE SPAWNING-BUILDER LAW [seam 15]:
       each spawned worker calls E.read_set() and RETURNS it with its result; the parent hands the
       sets to this helper as `worker_read_sets` — that call is also where a worker is held to the
       VA-wall predicate.  The paths of the record ledger (research_outputs/tierc12/progress/, which
       tierc12_progress.certified() opens and which gains a file at every gate) are not filed: the
       log is a member of the directory's determinism set and must re-derive in a later twin.
  merge_read_sets(sets) -> {class: sorted paths}     the union the helper files.
  registry() -> {registry_head, registrations_sha256, leans_sha256, registration_ids}

A HALT is `SystemExit("HALT <TAG>: ...")`; the tags are the detector names the fixtures plant
against: TABLES-ROOT · TABLES-UNDER-REGBOOKS · TABLES-NOT-REGBOOK · TABLES-META · TABLES-LENS ·
TABLES-NAME · TABLES-KEY · TABLES-KIND · TABLES-COLLAR · TABLES-STAMP · TABLES-REGISTERED ·
TABLES-REGISTRY · MANIFEST-KEYS · MANIFEST-SKIPPED · MANIFEST-ASOF · MANIFEST-SOURCE ·
MANIFEST-AMENDMENT · MANIFEST-EXTRA · MANIFEST-CLOCK · MANIFEST-JSON · MANIFEST-RECORD · READ-SET
(and the lineage's own `HALT (F-KEY)` on a duplicated key, the pin door's `HALT PIN-UNKNOWN`).

No number is typed here: the decimals of the 6-dp writer are the lineage's own default, the lens
steps are E.TP.LENS_MS, the seed and both instants are the shim's objects.  Proven by F-WARRANTY
and the helper mirrors of F-COLLAR, F-GRID, F-KEY and F-DET in scripts/tierc12_tables_fixtures.py.
"""
from __future__ import annotations

import fnmatch
import hashlib
import itertools
import json
import os
import re
import sys
from pathlib import Path

import tierc12_env as E               # FIRST: the shim arms the process before any other import

import tierc12_pins as PINS           # the pin door (stdlib only): the register's pin names
import tierc12_progress as PG         # stdlib only: certified(), the contract's prefix pin


# ═══════════════════════════════════════════════════════ THE TYPED TEXTS OF THIS MODULE (no number)
REGISTRY_REL = "registrations/REGISTRATIONS.json"          # under T12
REGISTRY_PIN_REL = "registrations/REGISTRY_PIN.json"
LEANS_REL = "LEANS.md"
AMENDMENTS_REL = "LEANS_AMENDMENTS.md"
MANIFEST_NAME = "build_manifest.json"
READ_SET_NAME = "READ_SET.json"
READ_SET_SHARED_NAME = "READ_SET_{record}.json"
REGBOOKS = "regbooks"
DET_PREFIX = "_det_"                                        # a twin root: <dir>/_det_<stage>/seed_<s>/
QUARANTINE_PREFIX = "_det_partial_"                         # L-0.4: never a writer's root
FIXTURE_SUFFIX = "_fixtures"
ROOT_FLAG = "--root="
SCRIPT_PREFIX = "tierc12_"
SCRIPTS_DIR = "scripts"
# L-0.9: the one typed exception to "one writer record per directory" — the reader writes it at three records
SHARED_DIRS_T = ("research_outputs/tierc12/va/stamps",)
T12_REL = "research_outputs/tierc12"
# the record ledger: opened by certified(); it gains a file at every gate, so it is never filed in a READ_SET
LEDGER_PREFIX = T12_REL + "/progress/"

# L-0.13: what `stamp_n` must be handed, so that its fallbacks never stamp a table
REQUIRED_META = ("last_closed_4h_close", "panel_start", "span_days", "panel_name", "n_assets", "substrate")

# L-0.16 — the collar: a mirror of TC11-X's `collar` (x_rec/scripts/tc11x_exit.py; COLLAR_COLS, COLLAR and
# M_NOTE of x_rec/scripts/tc11x_books.py) with `promotable` added; the four readings and the tier / gates
# strings are TC11's (scripts/tierc11_score.py: COLLAR, CI_READINGS).  F-COLLAR [MIRROR] holds every string
# below equal to those texts, read by ast.literal_eval and never executed.
TIER = "TIER-E"
SELECTION = "a SELECTION, not a result"
GATES = "nothing"
M_NOTE = ("m is logged so a reader who later turns a cell into a claim can see how many ways the "
          "tape was cut first")
CI_READINGS = ("CI above zero (lo > 0)", "CI includes zero", "CI wholly below zero (hi < 0)", "no interval")
NO_INTERVAL = "no interval"                                 # a descriptive table prints no interval
CI_COL = "would_read_ci_only"
M_COL = "m_looks_this_table"
PROMOTABLE_COL = "promotable"
COLLAR_COLS = ("tier", "selection_not_a_result", "gates", CI_COL, M_COL, "m_note", PROMOTABLE_COL)
COLLAR_TEXT = {"tier": TIER, "selection_not_a_result": SELECTION, "gates": GATES, "m_note": M_NOTE}
# TC11's pattern widened from `clears_bar` to `clears`: no key or column named for a verdict, a cleared bar
# or a spent test in a collared table or leaf
FORBIDDEN_NAME_RX = re.compile(r"verdict|clears|spent_test", re.IGNORECASE)

# L-0.16 — REGISTERED_TABLES_T: the tables a frozen reading names as rows of record, as T12-relative
# patterns.  The five score rows of section 0 with their family record and verdict table (L-X.14); the mirror's
# licence record (L-V.17); every regbook arm of kind scored, base or ladder (the arms a registered row's
# verdict_rule reads).  EVERY OTHER parquet TC12 writes carries the collar.
REGISTERED_TABLES_T = (
    "scores/SCORES.json#rows",
    "scores/FAMILY.json",
    "scores/S0_VERDICTS.md",
    "va/VA_MIRROR.json",
    "regbooks/*/scored.parquet",
    "regbooks/*/base.parquet",
    "regbooks/*/ladder__touch.parquet",
    "regbooks/*/ladder__deep.parquet",
)
# L-X.24 / CANON-07: the arm names and the five kinds
ARM_RX = re.compile(r"^(scored|base|ladder__(touch|deep)|strip|tierE__[a-z0-9_]+)$")
KINDS_T = ("base", "scored", "ladder", "strip", "tierE")
COLLARED_KINDS_T = ("strip", "tierE")
ARM_COL = "arm"
REGBOOK_KEY = ("symbol", "entry_close_ms")                  # [arm, symbol, entry_close_ms] on kind strip
STRIP_KIND = "strip"

# no clock in a manifest: TC11-X's CLOCK_NAME_RX (a worker count or a load average counts as a clock), with
# the lineage's VOLATILE_META read by object
CLOCK_NAME_RX = re.compile(r"(elapsed|wall_clock|perf_counter|_at_(?:x_)?run|run_started|"
                           r"load_avg|loadavg|n_workers|worker_count)")
CELL_SEP = "¦"                                              # L-0.15: `axis:level¦axis:level`
AM_ID_RX = re.compile(r"AM-[0-9]+")
AM_HEAD = "\n## {am} · "
LICENCE_KEY = "licence_reads"
LEDGER_KEY = "record_ledger_excluded"
RECORD_CLASS = "tc12-record"


def halt(tag: str, msg: str):
    raise SystemExit(f"HALT {tag}: {msg}")


# ═══════════════════════════════════════════════════════ WHERE A WRITER MAY WRITE
def _t12() -> Path:
    """T12 of this tree: the shim's OUT."""
    return Path(E.OUT)


def _tree() -> Path:
    """The tree T12 stands in (research_outputs/tierc12 is two levels below it)."""
    return _t12().parents[1]


def _inside(p: Path, base: Path) -> bool:
    return p == base or base in p.parents


def _fixture_root():
    """A fixture's `--root`: the `--root=DIR` argument of a process whose script is a fixture suite
    (a spawn worker inherits its parent's argv); None in every other process."""
    if not Path(sys.argv[0]).stem.endswith(FIXTURE_SUFFIX):
        return None
    given = [a[len(ROOT_FLAG):] for a in sys.argv[1:] if a.startswith(ROOT_FLAG)]
    return Path(given[0]).resolve() if given else None


def _lawful_root(path, who: str) -> Path:
    """The resolved directory, HALT unless it lies under T12, under a `_det_*` twin root or under a
    fixture's `--root` — and never inside a quarantine."""
    p = Path(path).resolve()
    if any(x.startswith(QUARANTINE_PREFIX) for x in p.parts):
        halt("TABLES-ROOT", f"{who}: {p} lies inside a quarantine ({QUARANTINE_PREFIX}*) — never a writer's root [L-0.4]")
    if _inside(p, _t12().resolve()):
        return p
    if any(x.startswith(DET_PREFIX) for x in p.parts):
        return p
    fixture = _fixture_root()
    if fixture is not None and _inside(p, fixture):
        return p
    halt("TABLES-ROOT", f"{who}: {p} resolves neither under {T12_REL}, nor under a {DET_PREFIX}* twin root, nor "
                        f"under a fixture's {ROOT_FLAG}DIR [L-0.13]")


def _strip_twin(parts: tuple) -> tuple:
    """`<dir>/_det_<stage>/seed_<s>` -> `<dir>`: the F-DET twin of a directory stands for it [L-0.20]."""
    n = len(parts)
    if n >= 2 and parts[n - 2].startswith(DET_PREFIX):
        return parts[:n - 2]
    return parts


def _meta_law(meta, who: str) -> None:
    lack = [k for k in REQUIRED_META if not isinstance(meta, dict) or meta.get(k) is None]
    if lack:
        halt("TABLES-META", f"{who}: the corridor meta lacks {lack} — stamp_n's fallbacks may never stamp a "
                            f"table [L-0.13]")


def _lens_law(lens, who: str) -> None:
    if lens not in E.TP.LENS_MS:
        halt("TABLES-LENS", f"{who}: {lens!r} is no key of E.TP.LENS_MS {list(E.TP.LENS_MS)} [L-0.13]")


def _key_law(df, name: str, key) -> list:
    key = [str(k) for k in (key or [])]
    cols = [str(c) for c in df.columns]
    lack = [k for k in key if k not in cols]
    if not key or lack:
        halt("TABLES-KEY", f"{name}: the declared key {key} is empty or names absent column(s) {lack} — a key "
                           f"is DECLARED and UNIQUE before the write [L-0.21]")
    return key


# ═══════════════════════════════════════════════════════ THE REGISTRY, READ FROM THE FILES [L-0.10 T1]
def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _certified(path: Path) -> bytes:
    """The bytes of a TC12 record at the sha the last record naming it carries [L-0.4]."""
    tree = _tree()
    return PG.read_certified(path.relative_to(tree).as_posix(), tree)


def registry() -> dict:
    """{registry_head, registrations_sha256, leans_sha256, registration_ids} read from the files at
    build time: REGISTRY_PIN.json, REGISTRATIONS.json and LEANS.md, each at its certified sha, with
    the pin's own pointers held equal to the files.  HALT when the registry is absent."""
    t12 = _t12()
    pin_p, reg_p, leans_p = t12 / REGISTRY_PIN_REL, t12 / REGISTRY_REL, t12 / LEANS_REL
    absent = [p.name for p in (pin_p, reg_p, leans_p) if not p.is_file()]
    if absent:
        halt("TABLES-REGISTRY", f"the registry is absent ({absent} not on file under {T12_REL}) — no table is "
                                f"built before the registrations are filed [L-0.10 T1]")
    pin_b, reg_b, leans_b = _certified(pin_p), _certified(reg_p), _certified(leans_p)
    pin, reg = json.loads(pin_b), json.loads(reg_b)
    out = {"registry_head": pin["head"], "registrations_sha256": _sha(reg_b), "leans_sha256": _sha(leans_b),
           "registration_ids": sorted(pin["registrations"])}
    held = (reg["head"] == pin["head"]
            and pin["registrations_file"]["sha256"] == out["registrations_sha256"]
            and pin["leans"]["sha256"] == out["leans_sha256"] == reg["leans"]["sha256"]
            and sorted(r["registration"] for r in reg["registrations"]) == out["registration_ids"])
    if not held:
        halt("TABLES-REGISTRY", "REGISTRY_PIN.json does not name the head, the registrations file, the frozen "
                                "LEANS and the registration ids that are on file [L-0.5, L-0.10 T1]")
    return out


def registered(rel: str) -> bool:
    """Is the T12-relative table `rel` on REGISTERED_TABLES_T (collar-exempt)?"""
    return any(fnmatch.fnmatchcase(rel, pat) for pat in REGISTERED_TABLES_T)


if any(t.endswith(".parquet") and not t.startswith(REGBOOKS + "/") for t in REGISTERED_TABLES_T):
    halt("TABLES-REGISTERED", "REGISTERED_TABLES_T holds a parquet outside regbooks/ — `put` assumes none")


# ═══════════════════════════════════════════════════════ THE COLLAR [L-0.16]
def collar_findings(df) -> list:
    """What keeps a frame from CARRYING THE COLLAR; [] = it carries it."""
    cols = [str(c) for c in df.columns]
    out = []
    lack = [c for c in COLLAR_COLS if c not in cols]
    if lack:
        out.append(f"COLLAR-COL: collar column(s) absent {lack}")
    have = [c for c in COLLAR_COLS if c in cols]
    nulls = [c for c in have if int(df[c].isna().sum())]
    if nulls:
        out.append(f"COLLAR-NULL: null(s) in collar column(s) {nulls}")
    seen = {c: [v for v in df[c].unique().tolist() if v is not None and v == v] for c in have}
    for c in [c for c in COLLAR_TEXT if c in seen]:
        other = sorted(str(v) for v in seen[c] if v != COLLAR_TEXT[c])
        if other:
            out.append(f"COLLAR-TEXT: {c} holds {other}, not {COLLAR_TEXT[c]!r}")
    if CI_COL in seen:
        other = sorted(str(v) for v in seen[CI_COL] if v not in CI_READINGS)
        if other:
            out.append(f"COLLAR-CI: {CI_COL} outside the four readings {list(CI_READINGS)}: {other}")
    if PROMOTABLE_COL in seen and any(bool(v) for v in seen[PROMOTABLE_COL]):
        out.append(f"COLLAR-PROMOTABLE: {PROMOTABLE_COL} is True on a row — no promotion from a Tier-E table")
    named = [c for c in cols if FORBIDDEN_NAME_RX.search(c)]
    if named:
        out.append(f"COLLAR-NAME: column(s) named for a verdict, a cleared bar or a spent test: {named}")
    if M_COL in seen:
        ms = seen[M_COL]
        whole = all(not isinstance(v, bool) and int(v) == v and int(v) >= 0 for v in ms)
        if len(ms) > 1 or not whole:
            out.append(f"COLLAR-M: {M_COL} holds {sorted(str(v) for v in ms)} — one non-negative count per table")
    return out


def collar(df, would, m):
    """THE COLLAR, in columns — the last seven of the copy returned, in COLLAR_COLS order."""
    n = int(m)
    if isinstance(m, bool) or n != m or n < 0:
        halt("TABLES-COLLAR", f"COLLAR-M: m = {m!r} is not a non-negative count of intervals [L-0.16]")
    if would is None and CI_COL not in df.columns:
        halt("TABLES-COLLAR", f"COLLAR-CI: `would` is None and the frame carries no {CI_COL} per row [L-0.16]")
    if would is not None and would not in CI_READINGS:
        halt("TABLES-COLLAR", f"COLLAR-CI: {would!r} is not one of the four readings {list(CI_READINGS)} [L-0.16]")
    per_row = df[CI_COL] if would is None else None
    d = df.loc[:, [c for c in df.columns if c not in COLLAR_COLS]].copy()
    d["tier"] = TIER
    d["selection_not_a_result"] = SELECTION
    d["gates"] = GATES
    d[CI_COL] = per_row if would is None else would
    d[M_COL] = n
    d["m_note"] = M_NOTE
    d[PROMOTABLE_COL] = False
    bad = collar_findings(d)
    if bad:
        halt("TABLES-COLLAR", "the frame cannot carry the collar — " + " | ".join(bad) + " [L-0.16]")
    return d


# ═══════════════════════════════════════════════════════ A DECLARED GRID [L-0.15]
def grid_cells(axes) -> list:
    """The cell ids of a declared cross: the product in axis order, `¦`-joined `axis:level` tokens."""
    names = list(axes)
    return [CELL_SEP.join(f"{a}:{v}" for a, v in zip(names, combo))
            for combo in itertools.product(*(axes[a] for a in names))]


def grid_count(axes) -> int:
    """The declared count: the product of the axes' cardinalities, computed."""
    n = 1
    for a in axes:
        n *= len(axes[a])
    return n


# ═══════════════════════════════════════════════════════ WRITER 1 — THE 6-dp TABLE WRITER
def make_put(root, meta, lens):
    """-> (put, W, K, SK): the lineage's put factory behind this module's guards [L-0.13 point 1]."""
    root = _lawful_root(root, "make_put")
    if REGBOOKS in root.parts:
        halt("TABLES-UNDER-REGBOOKS", f"make_put: {root} resolves under {REGBOOKS}/ — a regbook arm is written "
                                      f"at FULL FLOAT by put_regbook, never by the 6-dp writer [L-0.13, OD-5]")
    _meta_law(meta, "make_put")
    _lens_law(lens, "make_put")
    lineage_put, W, K, SK = E.TP.make_put(root, meta, lens)

    def put(df, name: str, key: list, lens_=None, lens_last_closed_ms=None, meta_=None):
        """One table: stamped (unless it arrives stamped), rounded, keyed, sorted, written."""
        if str(name) != Path(str(name)).name or not str(name):
            halt("TABLES-NAME", f"{name!r} is not a bare table stem — a table is written INTO its root")
        if meta_ is not None:
            _meta_law(meta_, f"put {name}")
        if lens_ is not None:
            _lens_law(lens_, f"put {name}")
        if df is not None and len(df):
            key = _key_law(df, name, key)
            bad = collar_findings(df)
            if bad:
                halt("TABLES-COLLAR", f"{name}: a table that is not on REGISTERED_TABLES_T must carry the collar "
                                      f"(collar(df, would, m)) — " + " | ".join(bad) + " [L-0.16]")
        return lineage_put(df, name, key, lens_, lens_last_closed_ms, meta_)

    return put, W, K, SK


# ═══════════════════════════════════════════════════════ WRITER 2 — THE REGBOOK WRITER (FULL FLOAT)
def kind_of(arm: str) -> str:
    """The kind an arm's NAME states (L-X.24's arm names)."""
    head = str(arm).split("__")[0]
    if not ARM_RX.fullmatch(str(arm)) or head not in KINDS_T:
        halt("TABLES-KIND", f"{arm!r} is not an arm name ({ARM_RX.pattern}) of a kind in {list(KINDS_T)} [L-X.24]")
    return head


def _regbook_id(reg_dir: Path, ids) -> str:
    parts = _strip_twin(reg_dir.parts)
    n = len(parts)
    if n < 2 or parts[n - 2] != REGBOOKS or parts[n - 1] not in ids:
        halt("TABLES-NOT-REGBOOK", f"put_regbook: {reg_dir} is not a {REGBOOKS}/<registration id>/ directory (nor "
                                   f"its {DET_PREFIX}<stage>/seed_<s>/ twin); the ids on file are {list(ids)} "
                                   f"[L-0.13, CANON-06]")
    return parts[n - 1]


def put_regbook(reg_dir, arm, df, *, meta, lens, kind) -> dict:
    """One regbook arm at FULL FLOAT -> {path, content_sha, n} [L-0.13 point 2]."""
    reg_dir = _lawful_root(reg_dir, "put_regbook")
    reg_id = _regbook_id(reg_dir, registry()["registration_ids"])
    if kind not in KINDS_T or kind_of(arm) != kind:
        halt("TABLES-KIND", f"put_regbook {reg_id}/{arm}: kind {kind!r} is not one of {list(KINDS_T)} or is at "
                            f"odds with the arm's name [L-0.13]")
    collared = kind in COLLARED_KINDS_T
    if collared == registered(f"{REGBOOKS}/{reg_id}/{arm}.parquet"):
        halt("TABLES-REGISTERED", f"put_regbook {reg_id}/{arm}: `the collar iff kind is strip or tierE` is not "
                                  f"`the arm is not on REGISTERED_TABLES_T` [L-0.13, L-0.16]")
    _meta_law(meta, f"put_regbook {reg_id}/{arm}")
    _lens_law(lens, f"put_regbook {reg_id}/{arm}")
    key = _key_law(df, f"{reg_id}/{arm}", ([ARM_COL] if kind == STRIP_KIND else []) + list(REGBOOK_KEY))
    cols = [str(c) for c in df.columns]
    stamped = [c for c in E.TP.AS_OF_COLUMNS if c in cols]
    if stamped:
        halt("TABLES-STAMP", f"put_regbook {reg_id}/{arm}: the frame already carries stamp column(s) {stamped} — "
                             f"the writer stamps, once [L-0.13]")
    worn = [c for c in COLLAR_COLS if c in cols]
    if worn:
        halt("TABLES-COLLAR", f"put_regbook {reg_id}/{arm}: the frame already carries collar column(s) {worn} — "
                              f"a registered arm carries none, and this writer collars a strip or tierE arm "
                              f"itself [L-0.16]")
    d = E.TP.stamp_n(df, meta, lens)
    if collared:
        d = collar(d, NO_INTERVAL, 0)
    d.attrs = {}
    d.columns = [str(c) for c in d.columns]
    E.TB.assert_key(d, key, f"{reg_id}/{arm}")
    d = d.sort_values(key, kind="mergesort").reset_index(drop=True)
    sha = E.TB._content_sha(d)
    reg_dir.mkdir(parents=True, exist_ok=True)
    p = reg_dir / f"{arm}.parquet"
    tmp = reg_dir / f"{arm}.parquet.tmp"
    d.to_parquet(str(tmp), index=False)
    os.replace(tmp, p)
    return {"path": str(p), "content_sha": sha, "n": int(len(d))}


# ═══════════════════════════════════════════════════════ THE OPEN LOG [CANON-28; seam 15]
def merge_read_sets(sets) -> dict:
    """The sorted union, per class in key order, of read sets — each the `E.read_set()` of one process."""
    out: dict = {}
    for rs in sets:
        if not isinstance(rs, dict) or any(not isinstance(v, (list, tuple)) for v in rs.values()):
            halt("READ-SET", "a read set is {class: [paths]} — what E.read_set() returns in a worker [seam 15]")
        for cls in sorted(rs):
            out.setdefault(str(cls), set()).update(str(p) for p in rs[cls])
    return {cls: sorted(out[cls]) for cls in sorted(out)}


def _json(doc, name: str) -> bytes:
    try:
        return (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
    except (TypeError, ValueError) as e:
        halt("MANIFEST-JSON", f"{name}: not a JSON document ({e})")


def _write(path: Path, body: bytes) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(body)
    os.replace(tmp, path)


def _read_set_name(root: Path, record) -> str:
    parts = _strip_twin(root.parts)
    shared = False
    for rel in SHARED_DIRS_T:
        tail = Path(rel).relative_to(T12_REL).parts
        shared = shared or parts[len(parts) - len(tail):] == tail
    if shared != (record is not None):
        halt("MANIFEST-RECORD", f"{root}: a directory of SHARED_DIRS_T names the record that writes it "
                                f"(READ_SET_<record id>.json), and no other directory does [L-0.9, L-0.13]")
    if record is None:
        return READ_SET_NAME
    if record not in PG.walk_order():
        halt("MANIFEST-RECORD", f"{record!r} is no record id of the progress law [L-0.10]")
    return READ_SET_SHARED_NAME.format(record=record)


def _read_set_doc(worker_read_sets, licence_reads) -> dict:
    doc = merge_read_sets([E.read_set(), *worker_read_sets])
    doc[RECORD_CLASS] = [p for p in doc.get(RECORD_CLASS, []) if not p.startswith(LEDGER_PREFIX)]
    seen = {json.dumps(x, sort_keys=True, ensure_ascii=False): x for x in licence_reads}
    doc[LICENCE_KEY] = [seen[k] for k in sorted(seen)]
    doc[LEDGER_KEY] = [LEDGER_PREFIX]
    return doc


# ═══════════════════════════════════════════════════════ THE MANIFEST [L-0.13; L-0.10 T1; L-0.7]
def _code_rel(path, what: str) -> str:
    tree = _tree().resolve()
    p = Path(path)
    p = (p if p.is_absolute() else tree / p).resolve()
    if not p.is_file() or not _inside(p, tree):
        halt("MANIFEST-SOURCE", f"{what}: {path} is not a file of this tree")
    return p.relative_to(tree).as_posix()


def _clock_keys(o) -> list:
    hits = []
    if isinstance(o, dict):
        for k in sorted(o, key=str):
            if CLOCK_NAME_RX.search(str(k)) or str(k) in E.TP.VOLATILE_META:
                hits.append(str(k))
            hits += _clock_keys(o[k])
    elif isinstance(o, (list, tuple)):
        for v in o:
            hits += _clock_keys(v)
    return hits


def _amendments(ids) -> list:
    ids = sorted({str(a) for a in ids}, key=lambda a: (len(a), a))
    if not ids:
        return []
    text = "\n" + (_t12() / AMENDMENTS_REL).read_text(encoding="utf-8")
    bad = [a for a in ids if not AM_ID_RX.fullmatch(a) or AM_HEAD.format(am=a) not in text]
    if bad:
        halt("MANIFEST-AMENDMENT", f"{bad}: not the id of a heading on file in {AMENDMENTS_REL} — an amendment is "
                                   f"filed before the artifact it changes is built [L-0.10 T6]")
    return ids


def write_manifest(root, *, source_script, sha, keys, skipped_empty, as_of, input_sha, pins,
                   amendments=(), code_files=(), worker_read_sets=(), licence_reads=(),
                   not_built=None, record=None, extra=None) -> dict:
    """ONE build_manifest.json for a parquet directory, and its open log beside it -> the manifest."""
    root = _lawful_root(root, "write_manifest")
    sha = {str(k): str(v) for k, v in dict(sha).items()}
    keys = {str(k): [str(c) for c in v] for k, v in dict(keys).items()}
    skipped = sorted({str(s) for s in skipped_empty})
    unbuilt = {str(k): str(v) for k, v in dict(not_built or {}).items()}
    twice = sorted((set(skipped) | set(unbuilt)) & set(sha)) + sorted(set(skipped) & set(unbuilt))
    if set(sha) != set(keys) or twice:
        halt("MANIFEST-KEYS", f"{root.name}: every written table has ONE content sha and ONE declared key, and a "
                              f"skipped or not-built table has neither (sha without key "
                              f"{sorted(set(sha) - set(keys))}, key without sha {sorted(set(keys) - set(sha))}, "
                              f"listed twice {twice}) [L-0.21]")
    if REGBOOKS in root.parts and skipped:
        halt("MANIFEST-SKIPPED", f"{root.name}: a regbook directory holds every arm its spec names, empty or not; "
                                 f"skipped {skipped} [L-0.20, L-X.24]")
    if as_of not in (E.PIN_ISO, E.TC11_PIN_ISO):
        halt("MANIFEST-ASOF", f"{root.name}: as_of {as_of!r} is neither the pin nor the score edge [L-0.7]")
    source = _code_rel(source_script, "source_script")
    if Path(source).parent.as_posix() != SCRIPTS_DIR or not Path(source).name.startswith(SCRIPT_PREFIX):
        halt("MANIFEST-SOURCE", f"source_script {source} is not a {SCRIPTS_DIR}/{SCRIPT_PREFIX}*.py — one TC12 "
                                f"writer script per parquet directory [L-0.9]")
    tree = _tree().resolve()
    code = sorted({source} | {_code_rel(c, "code_files") for c in code_files})
    pins = dict(pins)
    for name in sorted(pins):
        PINS.row(name)                          # HALT PIN-UNKNOWN: not a pin name of record [L-0.17]
    reg = registry()
    doc = {
        "sha": sha, "keys": keys, "skipped_empty": skipped, "not_built": unbuilt,
        "input_sha": dict(input_sha),
        "seed": E.SEED,
        "as_of": as_of,
        "substrate": E.TP.substrate()["substrate"],
        "source_script": source,
        "code_sha": {rel: _sha((tree / rel).read_bytes()) for rel in code},
        "contract_sha256": PG.contract_of_record(tree)["prefix_sha256"],
        "leans_sha256": reg["leans_sha256"],
        "registry_head": reg["registry_head"],
        "registrations_sha256": reg["registrations_sha256"],
        "amendments_of_record": _amendments(amendments),
        "pins": pins,
    }
    more = dict(extra or {})
    shadowed = sorted(set(more) & set(doc))
    if shadowed:
        halt("MANIFEST-EXTRA", f"{root.name}: `extra` may not shadow the manifest's own key(s) {shadowed}")
    doc.update(more)
    clock = sorted(set(_clock_keys(doc)))
    if clock:
        halt("MANIFEST-CLOCK", f"{root.name}: clock-like key(s) {clock} — a manifest carries no clock, no worker "
                               f"count, no load [L-0.13, L-0.20]")
    body = _json(doc, MANIFEST_NAME)
    read_name = _read_set_name(root, record)
    read_body = _json(_read_set_doc(worker_read_sets, licence_reads), read_name)
    root.mkdir(parents=True, exist_ok=True)
    _write(root / read_name, read_body)
    _write(root / MANIFEST_NAME, body)
    return doc
