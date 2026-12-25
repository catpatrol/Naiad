#!/usr/bin/env python
"""TIER-C12 · THE REFUSAL SUITE [LEANS L-0.30, L-0.25, L-0.26, L-0.27; CANON-04, CANON-24, CANON-28, CANON-29, CANON-42].

"WHAT THIS IS NOT: no entry-cross research · no trail-offset tuning · no adds · no pivot-range trades ·
no 5m signal source · no new assets by list · no SAIL act · no promotion from any Tier-E table · no
re-family of TC11." (contract :132-134).  A list nobody checks refuses nothing: each clause is a refusal
with a detector, and each is ONE block `F-NOT [<LEG>]` of this suite, run at the gate of every ORDER stage
from TC12-ENV, `--stage=<S>`, one transcript per stage:

      research_outputs/tierc12/closure/FIXTURES_NOT_<S>.txt

  F-NOT [ENTRY-CROSS]   no roles object is constructed, re-built with an EMA period or iterated over
                        candidate periods; every `roles_name` on file is one of the two filed names.
  F-NOT [TRAIL-OFFSET]  no source passes or assigns a trail field; every mirrored ride files the filed card
                        on TRAIL_FIELDS_T; a range or scalp stop never moves.
  F-NOT [ADDS]          the same on ADD_FIELDS_T; no journal row adds; no range or scalp position grows.
  F-NOT [PIVOT-RANGE]   no GLOB member imports the range machine; no source names a function of the
                        lineage that reaches it lazily (TC10_LAZY_RANGE_T); a range trade's edge is a VA
                        level of the filed Stage V tables.
  F-NOT [5M]            (a) a 5m kline path in a READ_SET only for FIVE_MIN_READERS_T · (b) no Stage V table
                        holds a 5m lens · (c) the scalper's `ema` call sites are the typed two, no literal
                        period · (d) PERMISSION recomputed from the filed 1h and 4h tables.
  F-NOT [NEW-ASSETS]    no non-fixture source types a symbol; the stem set is TC11's certified set.
  F-NOT [SAIL]          the SAIL work order is at its census sha, no `tierc12(` commit touches it, no source
                        writes to it or to the SAIL repository.
  F-NOT [PROMOTION]     `promotable` False, no verdict word and no verdict-named column on a collared table,
                        leaf or stage document.
  F-NOT [RE-FAMILY]     TC11's FAMILY / REGISTRATIONS / SCORES unmoved; no TC11 id in TC12's registry; a
                        TC11 id is printed only with TC11's own filed cell.
  F-NOT [1W]            [L-0.25] the 1w block is read in exactly two places, typed by (module, table).
  F-NOT [ACTS]          [L-0.26] no source holds a git argv or shell string whose subcommand is push or
                        merge, an import of publish_exchange or a call named publish.
  F-NOT [POST-HOC]      [L-0.27] the registry holds exactly the fixture-typed five ids.
  F-NOT [LICENCE]       [CANON-42] every range book's (lens, toll) pair — derived from the LANE and the toll,
                        never from a sidecar's clock lens (seam 53) — is inside VA_MIRROR.json licence_set.

CLAUSES.  A leg holds three kinds of clause.  An AST clause binds from the first run, on the tierc12
sources in scope.  A RECORD clause reads a record already on file (the registry, the census, Stage D's
manifest).  A DATA clause is IN FORCE once a record up to <S> names a table it reads (L-0.11's scope law);
until then it prints `NO TABLE IN SCOPE` inside its block and adds nothing to the block's word.  A data
clause whose only tables belong to a registration that reads CLOSED_BY_PRECONDITION prints
`CLOSED-NO-BOOK <id>` and asserts the STATUS record instead (L-0.14 C).  At TC12-FIX every data clause is
in force or CLOSED-NO-BOOK, else its block is RED.

SCOPE [L-0.11; AM-31].  The sources and the data objects (parquet, build manifests, READ_SET files,
regbook STATUS and sidecars, VA_MIRROR.json, score leaves, stage documents) named by the records up to
<S> in RESUME_ORDER, read from scripts/tierc12_progress.py.  At the stage's own gate its record does not
exist yet: the tierc12 scripts and data objects on disk that NO record names are then the gated record's
own.  The transcript prints no count and no list of the sources in scope (a record with several producers
is still being filed while this suite is); the list goes to stdout on a clock line.

PLANTS run on scratch COPIES under $TMPDIR — one bent source or one shadow module, judged by the detector
the real leg runs on what the copy ADDS to the findings the tree of record already holds — or, for a data
clause, on a bent copy of the tables of record in scope, and while none is in scope on FIXTURE-TYPED tables
shaped as the owning readings state them.  One plant runs a shadow builder in a subprocess through the
real shim (5M (a)); one runs in a scratch git repository (SAIL).  BANNED: self-comparison; one example
where cardinality was possible; a check whose claim is not the design's claim.

WHAT THIS PROCESS OPENS.  Source TEXT, JSON records and (when a table is in scope) a child process that
imports tierc12_env first and returns typed facts of the parquet a record names.  No book is ridden and
no outcome is computed.  The transcript carries no clock, no temp path, no source line number of a GREEN
scan, no sha.

DEFAULTS TAKEN where a reading's letter meets a build fact (each returned as an amendment proposal):
  · NEW-ASSETS: a statement AST-identical to a statement of its typed referee (the vendored shim, the
    ported Stage D functions — AM-38's rule) is the referee's: not a finding; the constants such
    statements hold are disclosed on stdout.
  · 1W (c): the harness scripts/tierc12_fx.py types the banned prefix of F-VA-PINS [e], and its self-test
    two column names, as fixture commission (L-0.14): not scanned; disclosed on stdout.
  · ACTS: a "shell string" is a line holding the word git at COMMAND POSITION (line start, or after a
    shell separator); prose that mentions the words is not one.
  · 5M (d): the order ledger must file a boolean column `perm`; absent, the clause is RED once in force.
  · A data plant bends a copy of the tables of record once its clause is in force; before that it bends
    FIXTURE-TYPED tables, so every data detector is proven from the first run.
THE TRANSCRIPT STATES THE ESTATE AS OF ITS GATE [AM-68]: it prints no list and no count of the sources
in scope and no constant read from a working copy a later gate may repair — those go to stdout.

Run:  export PYTHONDONTWRITEBYTECODE=1 NAIAD_CACHE_DIR=$HOME/.cache/naiad/snapshots/tc12_20261008
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_not_fixtures.py \\
          --stage=<S> [--at=<sha>] [leg-substring ...] [--refile-transcript] [--root=DIR]
`--at` bounds the one git read (SAIL's commit clause); without it the read is from HEAD.
Exit 0 = every leg GREEN, every break RED · 1 = a RED or VOID leg, a transcript finding, or a HALT.
"""
from __future__ import annotations

import ast
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))
import tierc12_frozen as FR                                          # noqa: E402  (the census and its one acceptance)
import tierc12_fx as FX                                              # noqa: E402  (the harness)
import tierc12_pins as PINS                                          # noqa: E402  (the contract's door)
import tierc12_progress as PG                                        # noqa: E402  (ORDER, RESUME_ORDER, records)

# ── FIXTURE-TYPED LITERALS: the commission, a second object, never a module's own ──
T12_REL = "research_outputs/tierc12"
T12 = ROOT / T12_REL
MAIN = PINS.main_tree(ROOT)                    # x_rec/ is git-ignored and stands in the main tree only
OUT = T12 / "closure"
FID_T = "F-NOT"
LEGS_T = ("ENTRY-CROSS", "TRAIL-OFFSET", "ADDS", "PIVOT-RANGE", "5M", "NEW-ASSETS", "SAIL", "PROMOTION",
          "RE-FAMILY", "1W", "ACTS", "POST-HOC", "LICENCE")
FIRST_STAGE_T = "TC12-ENV"                     # CANON-24: ORDER stages from TC12-ENV
FIX_STAGE_T = "TC12-FIX"                       # L-0.30: every data clause in force, or CLOSED-NO-BOOK
NO_TABLE_T = "NO TABLE IN SCOPE"
CLOSED_T = "CLOSED-NO-BOOK"
# the records this suite reads beside the sources
PIN_REL = T12_REL + "/data/AS_OF_PIN.json"
MANIFEST_D_REL = T12_REL + "/data/STAGE_D_MANIFEST.json"
REGISTRY_REL = T12_REL + "/registrations/REGISTRATIONS.json"
LINEAGE_PINS_REL = T12_REL + "/env/LINEAGE_PINS.json"
X_MANIFEST_REL = T12_REL + "/x_rec/X_REC_MANIFEST.json"
X_SPECS_REL = T12_REL + "/x_rec/tierc11x/forward/BOOK_SPECS.json"
MIRROR_REL = T12_REL + "/va/VA_MIRROR.json"
TC11_REL = "research_outputs/tierc11"
TC11_MANIFEST_D_REL = TC11_REL + "/data/STAGE_D_MANIFEST.json"
TC11_BOOKS_MANIFEST_REL = TC11_REL + "/books/build_manifest.json"
TC11_REGISTRY_REL = TC11_REL + "/registrations/REGISTRATIONS.json"
TC11_SCORES_REL = TC11_REL + "/scores/SCORES.json"
TC11_FAMILY_REL = TC11_REL + "/scores/FAMILY.json"
SNAPSHOT_KEYS_T = ("snapshot_root", "snapshot_name", "snapshot")
SCRIPT_RX = re.compile(r"scripts/(tierc12_\w+)\.py")
_T = re.escape(T12_REL)
PARQUET_RX = re.compile(_T + r"/(?:[^/]+/)*[^/]+\.parquet")
MANIFEST_RX = re.compile(_T + r"/(?:[^/]+/)*build_manifest\.json")
READ_SET_RX = re.compile(_T + r"/(?:[^/]+/)*READ_SET[^/]*\.json")
STATUS_RX = re.compile(_T + r"/regbooks/(?P<id>[^/]+)/STATUS\.json")
SIDECAR_RX = re.compile(_T + r"/regbooks/(?P<id>[^/]+)/(?P<arm>(?!STATUS|build_manifest|READ_SET)[^/]+)\.json")
LEAF_RX = re.compile(_T + r"/scores/[^/]+\.json")
DOC_RX = re.compile(_T + r"/(?:va|books|tide|stage_g|stage_r|stage_s|forward|era|ferry|scores)/(?:[^/]+/)*[^/]+\.md")
DATA_RXS = (PARQUET_RX, MANIFEST_RX, READ_SET_RX, STATUS_RX, SIDECAR_RX, LEAF_RX, DOC_RX)
NOT_OWN_T = ("x_rec", "review", "leans_draft", "scout", "vendor", "progress")   # no TC12 table directory
DET_PREFIX_T = "_det_"
SHADOW = "tierc12_zz_shadow"
SHADOW_SUITE = "tierc12_zz_fixtures"
# ── ENTRY-CROSS [L-0.30; L-C.1, L-C.3]
ROLES_BOOKS_T = (("v6", "v6-roles"), ("trg912", "trigger-9/12"))       # the two filed roles objects: book key, name
ROLES_NAMES_T = tuple(name for _, name in ROLES_BOOKS_T)
ROLES_PERIOD_FIELDS_T = ("tide_f", "tide_s", "win_f", "win_s", "trg_f", "trg_s")
ROLES_CLASS_T = ("Roles",)
REPLACE_FUNCS_T = ("replace", "_replace")
CANDIDATE_CELLS_T = ("SWEEP_CELLS",)
MIRRORED_RIDE_DIRS_T = ("books", "stage_g", "stage_r/dir", "stage_r/tables", "forward")   # L-C.1, L-G.18, L-R.31, L-L.9
# ── TRAIL-OFFSET / ADDS [L-0.30]
TRAIL_FIELDS_T = ("anchor_offset", "trail", "trail_extra_buf_atr", "trail_l", "trail_r", "trail_min_advance_atr",
                  "trail_arm_after_r")
ADD_FIELDS_T = ("adds_max", "add_size")
SETATTR_T = ("setattr", "__setattr__")
TRADE_COLS_T = ("net_r", "gross_r", "fee_r", "funding_r", "entry_px", "stop_px", "exit_reason")
SFP_LANE_T, SCALP_LANE_T = "sfp-va-", "scalp_va_"                      # CANON-07: the value-area lanes
VA_LANE_RX = re.compile(r"(?:sfp-va-|scalp_va_)(?P<lens>[0-9a-z]+)")   # a value-area lane, and the lens it names
# ── PIVOT-RANGE [L-0.30; L-0.22]
RANGE_SUBSTR_T = ("rangefinder", "tierc10_census", "tierc10_stamps", "tierc10_null", "tierc11_nest")
RANGE_EXACT_T = ("engine.rangefinder", "analytics.rangefinder_census")
TC10_LAZY_RANGE_T = (("tierc10_brk", "grid_toll_atr"), ("tierc10_brk", "macro_signals"),
                     ("tierc10_lanes", "spring_signals_from_census"))
DYN_FUNCS_T = ("import_module", "__import__")
DOORS_T = ("tierc12_va", "tierc12_va_trades")
SFP_REG_T, SCALP_REG_T = "P-SFP-VA-1", "P-SCALP-3"
SF_KIND_T = "swing_failure"
SIDE_LEVEL_T = {"top": "vah", "bottom": "val"}                         # the edge of a swing failure's side
ORDERS_RX = re.compile(_T + r"/stage_s/S_orders_[^/]+\.parquet")
SFP_ARM_RX = re.compile(_T + r"/regbooks/" + re.escape(SFP_REG_T) + r"/[^/]+\.parquet")
# ── 5M [L-0.30; CANON-28; L-S.4, L-S.6]
FIVE_MIN_READERS_T = (("record", "TC12-D"), ("record", "TC12-S"), ("directory", T12_REL + "/stage_r/sfp"))
FIVE_MIN_PATH_RX = re.compile(r"(?:^|/)klines/[^/]+_5m\.parquet$")
FIVE_MIN_T = "5m"
VA_DIR_REL = T12_REL + "/va/"
SCALPER_T = "tierc12_scalp"
EMA_CALLS_T = ("ema", "ewm", "ewma", "EMA")
EMA_SITES_T = ((SCALPER_T, "ema_pair"), (SCALPER_T, "ema_pair"))       # L-S.6: its only two `ema` call sites
PERMISSION_COL_T = "perm"
STATE_INSIDE_T, STATE_UNDEFINED_T = "INSIDE", "UNDEFINED"
AGAINST_T = {1: "ACCEPTED_BELOW", -1: "ACCEPTED_ABOVE"}                # L-S.4: accepted against a long / a short
READ_MARK = "@@READ_SET "
TABLE_MARK = "@@TABLES "
# ── NEW-ASSETS [L-0.30]
ADMISSION_KEYS_T = ("symbol", "stem", "asset")
VENUE_SYMBOL_RX = re.compile(r"[0-9A-Z]{2,}USDT(?:[._][0-9A-Z]+)?")
REFEREES_T = {"tierc12_env": T12_REL + "/vendor/tierc11_env@1526093b.py", "tierc12_data": "scripts/tierc11_data.py"}
ASSET_COLS_T = ("asset", "symbol", "stem")
# ── SAIL [L-0.30]
SAIL_ORDER_REL = "exchange/queue/008_sail-skeleton.md"
SAIL_NAMES_T = ("naiad-sail", "008_sail-skeleton")
TC12_SUBJECT_T = "tierc12("
WRITE_METHODS_T = ("write_text", "write_bytes", "mkdir", "touch", "unlink", "rmdir", "symlink_to", "hardlink_to")
WRITE_FUNCS_T = {"makedirs": (0,), "remove": (0,), "rmtree": (0,), "copy": (1,), "copy2": (1,), "copyfile": (1,),
                 "copytree": (1,), "move": (0, 1), "rename": (0, 1), "replace": (0, 1), "to_parquet": (0,),
                 "to_csv": (0,), "to_json": (0,)}
OS_ONLY_T = ("rename", "replace", "remove", "move")                    # a write only as os.<f> / shutil.<f>
OS_MODULES_T = ("os", "shutil")
OPEN_T = "open"
OPEN_MODULES_T = ("io", "os", "builtins", "codecs")
WRITE_MODE_CHARS_T = "wax+"
READ_CALLS_T = ("read_bytes", "read_text", "read", "loads", "load", "file_entry", "sha_bytes", "sha256")
# ── PROMOTION / POST-HOC / RE-FAMILY [L-0.16, L-0.27, L-0.30; L-X.29]
REG_IDS_T = ("P-ADM-1", "P-BRD-1", "P-DIR-1", SFP_REG_T, SCALP_REG_T)
VERDICT_RX = re.compile(r"\b(?:SUPPORTED|PASS|PASSES|FAIL|FAILS|FAILED|[Vv]erdicts?|VERDICTS?)\b"
                        r"|CLOSED BY PRECONDITION|CLOSED FOR GOOD")   # L-X.29's pattern
FORBIDDEN_NAME_RX = re.compile(r"verdict|clears|spent_test", re.IGNORECASE)   # L-0.16
REGISTERED_ARM_RX = re.compile(_T + r"/regbooks/[^/]+/(?:scored|base|ladder__(?:touch|deep))\.parquet")
COLLARED_KINDS_T = ("strip", "tierE")
BESIDE_KEY_T = "beside"
REGISTERED_MARK_RX = re.compile(r"<!-- registered: (?P<id>\S+) -->")
QUOTE_PATH_RX = re.compile(r"[\w./@-]+\.(?:json|parquet)#\S+")       # CANON-07's pointer form: <record path>#<json path>
DOC_WINDOW_T = 3                                                      # L-0.16: within the three lines above
TC11_FAMILY_FILES_T = (TC11_FAMILY_REL, TC11_REGISTRY_REL, TC11_SCORES_REL)
# ── 1W [L-0.25; CANON-04]
ONEW_READERS_T = (("tierc12_va_stamps", T12_REL + "/va/stamps/VA_STAMPS_*.parquet"),
                  ("tierc12_va_trades", T12_REL + "/va/trades/TWO_TRADES_*.parquet"))
ONEW_TABLE_RX = re.compile(_T + r"/va/(?:stamps/VA_STAMPS_|trades/TWO_TRADES_)[^/]*\.parquet")
ONEW_PREFIX_T = "1w_"
ONEW_LENS_T = "1w"
ONEW_DOOR2_T = "tierc12_va_trades"
ONEW_DOOR2_COLS_T = ("1w_state", "1w_val", "1w_vah", "1w_pct", "1w_bar_close_ms")
VA_READER_CALLS_T = ("bars", "events", "regimes", "licence", "traverse")
HARNESS_T = "tierc12_fx"                                              # L-0.14: the host of the fixture helper legs
ORDER_COLS_T = ("n_limit", "fill_close_ms", "edge_px")
OUTCOME_RX = re.compile(r"term_H\d+|cens_\w+|median_term|mean_term|hit_rate\w*|median_mfe|median_mae|net")
DECLARED_1W_RX = re.compile(r"`(1w_\w+|va_bars_1w\w*)`")
# ── ACTS [L-0.26; CANON-29]
GIT_ACT_VERBS_T = ("push", "merge")
GIT_T = "git"
GIT_VALUE_OPTS_T = ("-C", "-c", "--git-dir", "--work-tree", "--namespace")
GIT_HELPER_RX = re.compile(r"(?:^|_)git(?:_|$)")
SHELL_GIT_RX = re.compile(r"(?:^|[;&|]|\$\()[ \t]*git[ \t]+(?P<tail>[^\n;&|]*)", re.MULTILINE)
PUBLISH_MODULE_T = "publish_exchange"
PUBLISH_CALL_T = "publish"
ACTS_TEMPLATE_T = "tierc12_close_acts_template"
ACTS_TEMPLATE_IMPORTER_T = "tierc12_close"
ACTS_SH_T = "close_acts.sh"
SUBPROC_CALLS_T = ("run", "call", "check_call", "check_output", "Popen", "system", "popen")
ATTEST_TOOL_T = "tierc12_worktree_attest"
# ── LICENCE [CANON-42; seam 53]
TOLL_WORD_T = {"taker": "taker", "maker_entry_targets__taker_stop": "maker"}
ORDERED_TWINS_T = ((SFP_REG_T, "tierE__maker_conditioned"), (SFP_REG_T, "tierE__maker_assumed"))
ORDERED_TWIN_NOTES_T = (f"{SCALP_REG_T}'s all-taker twin is a COLUMN of its rows, not an arm",
                        f"{SCALP_REG_T} tierE__panel17 carries the lane and the toll of its row of record")
LICENCE_READS_KEY_T = "licence_reads"

CTX: dict = {}                                 # the run: stage, scope, the tree of record, scratch, memo


# ═══════════════════════════════════════════════════════════════ THE SCOPE [L-0.11; AM-31]
def halt(msg: str):
    raise SystemExit(f"HALT: {msg}")


def stage_at_least(stage: str, floor: str) -> bool:
    return PG.ORDER.index(stage) >= PG.ORDER.index(floor)


def is_data(rel: str) -> bool:
    return any(rx.fullmatch(rel) for rx in DATA_RXS) or rel == MIRROR_REL


def data_on_disk() -> list:
    """The data objects under research_outputs/tierc12/ on disk (twins and X's byte copies are none)."""
    out = []
    for here, dirs, names in os.walk(T12):
        top = Path(here).relative_to(T12).parts
        dirs[:] = sorted(d for d in dirs if not d.startswith(DET_PREFIX_T) and not (not top and d in NOT_OWN_T))
        out += [FX.rel(Path(here) / x, ROOT) for x in sorted(names)]
    return sorted(p for p in out if is_data(p))


def build_scope(stage: str) -> dict:
    """What a run at `stage` reads, from the records on file — never from a typed list."""
    order = list(PG.RESUME_ORDER)
    upto = order[:order.index(stage) + 1]
    recs = PG.records(ROOT)
    owner = {}
    for rid in upto:
        for p in recs.get(rid, {}).get("artifact_shas", {}):
            owner[p] = rid                     # the last record up to the stage that names the path
    named_all = {p for r in recs.values() for p in r.get("artifact_shas", {})}
    gated = stage not in recs                  # the record being gated does not exist yet
    on_disk = sorted(FX.rel(p, ROOT) for p in SCRIPTS.glob("tierc12_*.py"))
    if gated:
        for p in on_disk + data_on_disk():
            if p not in named_all:
                owner[p] = stage
    names = sorted(m.group(1) for m in map(SCRIPT_RX.fullmatch, sorted(owner)) if m)
    missing = sorted(n for n in names if not (SCRIPTS / f"{n}.py").is_file())
    latest = not gated and not any(rid in recs for rid in order[order.index(stage) + 1:])
    return {"stage": stage, "owner": owner, "gated": gated, "named_all": named_all,
            "names": [n for n in names if n not in missing], "missing": missing,
            "data": sorted(p for p in owner if is_data(p)),
            "unrecorded": [p for p in on_disk if p not in named_all] if latest else []}


def path_of(rel: str) -> Path:
    """Where a repo-relative path of record stands (the one place this suite resolves one)."""
    return ROOT / rel


def scope_findings() -> list:
    sc = CTX["scope"]
    return ([f"NOT-SCOPE: scripts/{n}.py is named by a record up to {sc['stage']} and is not on file"
             for n in sc["missing"]]
            + [f"NOT-SCOPE: {p} is named by a record up to {sc['stage']} and is not on file"
               for p in sc["data"] if not path_of(p).is_file()])


class Tree:
    """The tierc12 sources ONE scan reads: {module: text}.  A planted copy shares the parsed text of
    every module it does not bend."""

    def __init__(self, src: dict, base=None):
        self.src = dict(src)
        self.names = tuple(sorted(self.src))
        self.key = {n: (base.key[n] if base is not None and base.src.get(n) == t else FX.sha_bytes(t.encode("utf-8")))
                    for n, t in self.src.items()}

    @property
    def glob(self) -> list:
        return [n for n in self.names if not n.endswith("_fixtures")]

    def ast(self, name: str) -> ast.Module:
        memo = CTX["memo"].setdefault("ast", {})
        if self.key[name] not in memo:
            memo[self.key[name]] = ast.parse(self.src[name])
        return memo[self.key[name]]

    def parents(self, name: str) -> dict:
        memo = CTX["memo"].setdefault("parents", {})
        if self.key[name] not in memo:
            memo[self.key[name]] = {c: p for p in ast.walk(self.ast(name)) for c in ast.iter_child_nodes(p)}
        return memo[self.key[name]]


def scratch_file(name: str, raw: bytes) -> Path:
    """A scratch file under $TMPDIR, each in a directory of its own."""
    d = Path(tempfile.mkdtemp(prefix="f_", dir=CTX["scratch"]))
    (d / name).write_bytes(raw)
    return d / name


def plant(over: dict) -> Tree:
    """A scratch COPY: each bent or shadow module of `over` = {module: text} is written under $TMPDIR and
    read back; every other in-scope source stands as it is.  No source of record moves."""
    base = CTX["tree"]
    src = dict(base.src)
    for n, text in over.items():
        src[n] = scratch_file(f"{n}.py", text.encode("utf-8")).read_text(encoding="utf-8")
    return Tree(src, base)


def scan(fn, tree: Tree, names=None) -> list:
    """`fn(name, tree)` over the modules of `tree` (memoised per module name and text)."""
    memo, out = CTX["memo"].setdefault(fn.__name__, {}), []
    for n in (tree.names if names is None else names):
        if (n, tree.key[n]) not in memo:
            memo[(n, tree.key[n])] = fn(n, tree)
        out += memo[(n, tree.key[n])]
    return out


_LINE_RX = re.compile(r"\bline [0-9]+")


def new_in(bent: list, base: list) -> list:
    """What a planted copy ADDS to the findings already held (line numbers aside)."""
    held = {_LINE_RX.sub("line #", x) for x in base}
    return [x for x in bent if _LINE_RX.sub("line #", x) not in held]


def added(fn, tree: Tree) -> list:
    """A whole-tree detector on a planted copy, less what it finds on the tree of record."""
    return new_in(fn(tree), fn(CTX["tree"]))


def host(name: str, shadow_text: str) -> tuple:
    """The text a plant bends for a NAMED module: the source of record when it is in scope, else a
    fixture-typed shadow under its name — and the words that say which."""
    tree = CTX["tree"]
    if name in tree.names:
        return tree.src[name], f"a copy of scripts/{name}.py"
    return shadow_text, f"a shadow scripts/{name}.py (not yet filed)"


def mut(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise RuntimeError(f"the plant's anchor occurs {text.count(old)} time(s), not once")
    return text.replace(old, new)


def verdict(findings: list, text: str) -> tuple:
    shown = " | ".join(findings[:20]) + (f" | … {len(findings) - 20} more" if len(findings) > 20 else "")
    return (not findings), text + (f" — {len(findings)} finding(s): {shown}" if findings else "")


SHADOW_TEXT = ('"""a shadow module (planted under $TMPDIR; never a source of record)."""\n'
               "from __future__ import annotations\n\nimport tierc12_env as E\n\n\ndef f(x):\n    return x\n")
SUITE_SHADOW_TEXT = ('"""a shadow suite (planted under $TMPDIR; never a source of record)."""\n'
                     "from __future__ import annotations\n\nimport subprocess\nfrom pathlib import Path\n\n"
                     "ROOT = Path(__file__).resolve().parents[1]\n")


def shadow(tail: str) -> Tree:
    return plant({SHADOW: SHADOW_TEXT + tail})


# ═══════════════════════════════════════════════════════════════ THE RECORDS (sha first)
def read_record(rel: str) -> bytes:
    """A TC12 file of record: at the sha of the last record that names it; a file no record names yet
    (the gated record's own) as it stands."""
    if rel not in CTX["scope"]["named_all"]:
        return path_of(rel).read_bytes()
    try:
        return PG.read_certified(rel, ROOT)
    except SystemExit as e:
        raise RuntimeError(str(e)) from None


def x_rec_bytes(rel: str) -> bytes:
    """A byte copy of X, asserted against its X_REC_MANIFEST row (the manifest at its certified sha)."""
    rows = {r["copy"]: r for r in json.loads(read_record(X_MANIFEST_REL))["files"]}
    raw = (MAIN / rel).read_bytes()
    if rel not in rows or (len(raw), FX.sha_bytes(raw)) != (rows[rel]["bytes"], rows[rel]["sha256"]):
        raise RuntimeError(f"X-REC {rel}: not the bytes of its X_REC_MANIFEST row")
    return raw


def census() -> dict:
    def read():
        p = FR.latest_census(ROOT)
        if p is None:
            raise RuntimeError("FROZEN-CENSUS: no census of the frozen estate is on file")
        return json.loads(read_record(FX.rel(p, ROOT)))["files"]
    return once("census", read)


def moved(rel: str, file=None) -> bool:
    """F-FROZEN's law for one census path: its census sha, or — a path of L-0.24's sets — the value the
    stamp map names when the map reads applied."""
    entry = FR.file_entry(Path(file) if file is not None else ROOT / rel)
    return entry != census().get(rel) and not FR.stamp_accepts(ROOT, rel, entry["sha256"])


def estate_json(rel: str):
    """A JSON record of the frozen estate, read only while F-FROZEN's law holds it."""
    def read():
        if moved(rel):
            raise RuntimeError(f"FROZEN-CHANGED {rel}: not the bytes of the census")
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    return once("estate " + rel, read)


def lineage_text(module: str) -> str:
    """The TEXT of a lineage module (never imported here), at the sha env/LINEAGE_PINS.json pins."""
    rel = f"scripts/{module}.py"
    raw = (ROOT / rel).read_bytes()
    if json.loads(read_record(LINEAGE_PINS_REL))["modules"].get(rel) != FX.sha_bytes(raw):
        raise RuntimeError(f"LINEAGE-MOVED {rel}: not the sha {LINEAGE_PINS_REL} pins")
    return raw.decode("utf-8")


def once(key: str, make):
    """A record of this run, read once."""
    if key not in CTX["memo"]:
        CTX["memo"][key] = make()
    return CTX["memo"][key]


def filed_specs() -> dict:
    return once("specs", lambda: json.loads(x_rec_bytes(X_SPECS_REL)))


def filed_card() -> dict:
    """THE FILED CARD: X's books.v6.ride_spec card_fields — the dict TC10 filed [L-C.1]."""
    return filed_specs()["books"][ROLES_BOOKS_T[0][0]]["ride_spec"]["card_fields"]


def stage_d() -> dict:
    return once("stage_d", lambda: json.loads(read_record(MANIFEST_D_REL)))


def registry() -> dict:
    return once("registry", lambda: json.loads(read_record(REGISTRY_REL)))


def tc11_ids() -> list:
    return once("tc11_ids", lambda: sorted(p["registration"] for p in estate_json(TC11_REGISTRY_REL)["registrations"]))


def _strings(o) -> list:
    if isinstance(o, dict):
        return [s for k, v in o.items() for s in _strings(k) + _strings(v)]
    if isinstance(o, list):
        return [s for v in o for s in _strings(v)]
    return [o] if isinstance(o, str) else []


# ═══════════════════════════════════════════════════════════════ AST HELPERS (this file's own walk)
def _fn(call: ast.Call) -> str:
    f = call.func
    return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")


def _cstr(node):
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def _root(node):
    """The leftmost Name of an attribute / call / subscript chain, or None."""
    while isinstance(node, (ast.Attribute, ast.Call, ast.Subscript)):
        node = node.func if isinstance(node, ast.Call) else node.value
    return node.id if isinstance(node, ast.Name) else None


def _where(parents: dict, node) -> str:
    while node in parents:
        node = parents[node]
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return node.name
    return "<module>"


def _line(parents: dict, node) -> int:
    while not hasattr(node, "lineno"):
        node = parents[node]
    return node.lineno


def _kw_names(call: ast.Call) -> list:
    """The keyword names a call passes, the constant keys of a `**{…}` display included."""
    out = [k.arg for k in call.keywords if k.arg]
    for k in call.keywords:
        if k.arg is None and isinstance(k.value, ast.Dict):
            out += [x.value for x in k.value.keys if x is not None and _cstr(x) is not None]
    return out


def imports_of(tree) -> list:
    """Every module name a source imports — by statement anywhere (function bodies included; a
    from-import also as module.name) and by a constant-string dynamic import."""
    out = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            out += [(n.lineno, a.name) for a in n.names]
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            out += [(n.lineno, mod)] if mod else []
            out += [(n.lineno, f"{mod}.{a.name}" if mod else a.name) for a in n.names]
        elif isinstance(n, ast.Call) and _fn(n) in DYN_FUNCS_T and n.args and _cstr(n.args[0]) is not None:
            out.append((n.lineno, n.args[0].value))
    return out


def _is_num(n) -> bool:
    if isinstance(n, ast.UnaryOp):
        n = n.operand
    return isinstance(n, ast.Constant) and type(n.value) in (int, float)


def _tainted(tree, holds) -> set:
    """The names bound, by a simple assignment anywhere in a module, to an expression `holds` accepts —
    to a fixpoint (`holds(node, names)` sees the names already found)."""
    names, grew = set(), True
    while grew:
        grew = False
        for a in ast.walk(tree):
            if isinstance(a, ast.Assign) and len(a.targets) == 1 and isinstance(a.targets[0], ast.Name) \
                    and a.targets[0].id not in names and holds(a.value, names):
                names.add(a.targets[0].id)
                grew = True
    return names


# ═══════════════════════════════════════════════════════════════ THE DATA OBJECTS IN SCOPE
def empty_facts() -> dict:
    return {"tables": {}, "rows": {}, "manifests": {}, "read_sets": {}, "sidecars": {}, "status": {}, "docs": {},
            "leaves": {}, "mirror": None, "bars_close": {}, "bars_i": {}, "sf_events": {}, "owner": {},
            "child_read_set": {}, "errors": []}


def table(columns=(), n: int = 1, **distinct) -> dict:
    """The facts of one table: its column names, its row count, the distinct values of the typed columns
    and the verdict-worded string cells."""
    return {"columns": sorted(set(columns) | set(distinct)), "n": n,
            "distinct": {k: list(v) for k, v in distinct.items()}, "words": {}}


_TABLE_CHILD = r'''
import hashlib, json, re, sys
sys.path.insert(0, sys.argv[1])
import tierc12_env as E                                        # first: the hook is armed before pandas reads
import pandas as pd

def _py(x):
    return x.item() if hasattr(x, "item") else str(x)

def _frame(op):
    raw = open(op["path"], "rb").read()
    if op.get("sha") and hashlib.sha256(raw).hexdigest() != op["sha"]:
        raise ValueError("TABLE-SHA: not the bytes its record certifies")
    return pd.read_parquet(op["path"])

def _schema(op, df):
    rx, distinct, words = re.compile(op["rx"]), {}, {}
    for c in op["distinct"]:
        if c in df.columns:
            vals = df[c].dropna().unique().tolist()
            distinct[c] = sorted(vals, key=str)[:op["cap"]]
    for c in df.columns:
        if df[c].dtype == object or str(df[c].dtype).startswith("string"):
            hit = sorted(v for v in df[c].dropna().map(str).unique().tolist() if rx.search(v))
            if hit:
                words[str(c)] = hit[:op["cap"]]
    return {"columns": [str(c) for c in df.columns], "n": int(len(df)), "distinct": distinct, "words": words}

def _rows(op, df):
    miss = [c for c in op["cols"] if c not in df.columns]
    if miss:
        return {"missing": miss, "rows": []}
    for c, v in op.get("eq", {}).items():
        df = df[df[c] == v]
    keys = op.get("keys")
    if keys:
        want = set(tuple(k) for k in keys["values"])
        df = df[[tuple(t) in want for t in zip(*(df[c].tolist() for c in keys["cols"]))]]
    part = df[op["cols"]].astype(object).where(df[op["cols"]].notna(), None)
    return {"missing": [], "rows": part.values.tolist()}

out = []
for op in json.loads(sys.stdin.read())["ops"]:
    try:
        df = _frame(op)
        res = _schema(op, df) if op["op"] == "schema" else _rows(op, df)
    except Exception as e:                                      # one unreadable table never hides the others
        res = {"error": f"{type(e).__name__}: {e}"}
    out.append(dict(res, rel=op["rel"], op=op["op"]))
print(sys.argv[2] + json.dumps({"results": out, "read_set": E.read_set()}, default=_py, sort_keys=True))
'''


def child_env() -> dict:
    return dict(os.environ, PYTHONDONTWRITEBYTECODE="1")


def python_child(argv: list, stdin: str = "") -> tuple:
    r = subprocess.run([sys.executable, "-B"] + argv, input=stdin, capture_output=True, text=True, cwd=str(ROOT),
                       env=child_env())
    return r.returncode, r.stdout, r.stderr


def marked(out: str, mark: str):
    line = next((x for x in out.splitlines() if x.startswith(mark)), None)
    return None if line is None else json.loads(line[len(mark):])


def table_child(ops: list) -> dict:
    """ONE fresh process that imports tierc12_env FIRST, reads the parquet named by `ops` and hands
    back typed facts and its own read set.  It computes no outcome."""
    code, out, err = python_child(["-c", _TABLE_CHILD, str(SCRIPTS), TABLE_MARK], json.dumps({"ops": ops}))
    doc = marked(out, TABLE_MARK)
    if code != 0 or doc is None:
        raise RuntimeError(f"the table child exited {code}: {err.strip().splitlines()[-1:] or out[-200:]}")
    return doc


def _op(kind: str, rel: str, **more) -> dict:
    sc = CTX["scope"]
    sha = PG.certified(rel, ROOT)["sha256"] if rel in sc["named_all"] else None
    return dict(more, op=kind, rel=rel, path=str(path_of(rel)), sha=sha)


DISTINCT_COLS_T = ("roles_name", "lane", "lens", "promotable", "n_adds", "n_stop_moves", "n_entry_fills", "asset",
                   "symbol", "stem")
DISTINCT_CAP_T = 1000
ORDER_ROW_COLS_T = ("symbol", "direction", "k1_close_ms", "k4_close_ms", "edge_px", PERMISSION_COL_T)
SFP_ROW_COLS_T = ("symbol", "lane", "side", "t0_i", "edge_px")
STOP_ROW_COLS_T = ("stop_px", "stop_px_at_exit")


def _dicts(res: dict, cols) -> list:
    return [dict(zip(cols, r)) for r in res.get("rows", [])]


def gather() -> dict:
    """The facts of every data object in scope.  JSON and documents are read here, sha first; parquet
    is read by the table child (three passes: the schemas, the typed row columns, the VA rows they key)."""
    sc = CTX["scope"]
    F = empty_facts()
    F["owner"] = dict(sc["owner"])
    on_file = [p for p in sc["data"] if path_of(p).is_file()]
    for p in on_file:
        if PARQUET_RX.fullmatch(p):
            continue
        if DOC_RX.fullmatch(p):
            F["docs"][p] = read_record(p).decode("utf-8")
            continue
        doc = json.loads(read_record(p))
        kind = ("mirror" if p == MIRROR_REL else "manifests" if MANIFEST_RX.fullmatch(p) else
                "read_sets" if READ_SET_RX.fullmatch(p) else "status" if STATUS_RX.fullmatch(p) else
                "sidecars" if SIDECAR_RX.fullmatch(p) else "leaves")
        if kind == "mirror":
            F["mirror"] = doc
        else:
            F[kind][p] = doc
    tables = [p for p in on_file if PARQUET_RX.fullmatch(p)]
    if not tables:
        return F
    first = table_child([_op("schema", p, distinct=list(DISTINCT_COLS_T), rx=VERDICT_RX.pattern, cap=DISTINCT_CAP_T)
                         for p in tables])
    for res in first["results"]:
        if "error" in res:
            F["errors"].append(f"NOT-TABLE {res['rel']}: {res['error']}")
        else:
            F["tables"][res["rel"]] = {k: res[k] for k in ("columns", "n", "distinct", "words")}
    ops = []
    for p, t in sorted(F["tables"].items()):
        cols = set(t["columns"])
        if set(STOP_ROW_COLS_T) <= cols:
            ops.append(_op("rows", p, cols=list(STOP_ROW_COLS_T), tag="stop"))
        if ORDERS_RX.fullmatch(p):
            ops.append(_op("rows", p, cols=[c for c in ORDER_ROW_COLS_T if c in cols], tag="order"))
        if SFP_ARM_RX.fullmatch(p) and set(SFP_ROW_COLS_T) <= cols:
            ops.append(_op("rows", p, cols=list(SFP_ROW_COLS_T), tag="sfp"))
    if not ops:
        return F
    second = table_child(ops)
    for op, res in zip(ops, second["results"]):
        if "error" in res:
            F["errors"].append(f"NOT-TABLE {res['rel']}: {res['error']}")
        else:
            F["rows"].setdefault(res["rel"], {})[op["tag"]] = _dicts(res, op["cols"])
    F["child_read_set"] = second["read_set"]
    look, plan = [], []
    orders = [r for p in F["rows"] for r in F["rows"][p].get("order", [])]
    sfp = [r for p in F["rows"] for r in F["rows"][p].get("sfp", [])]
    for lens, col in (("1h", "k1_close_ms"), ("4h", "k4_close_ms")):
        rel = f"{VA_DIR_REL}va_bars_{lens}.parquet"
        keys = sorted({(r["symbol"], r[col]) for r in orders if r.get(col) is not None})
        if keys and rel in F["tables"]:
            cols = ["asset", "close_ms", "val", "vah", "state"]
            look.append(_op("rows", rel, cols=cols, keys={"cols": ["asset", "close_ms"], "values": keys}))
            plan.append(("close", lens, cols))
    lanes = sorted({(VA_LANE_RX.fullmatch(str(r["lane"])) or [None])[0] for r in sfp} - {None})
    for lane in lanes:
        lens = VA_LANE_RX.fullmatch(lane).group("lens")
        rel = f"{VA_DIR_REL}va_bars_{lens}.parquet"
        keys = sorted({(r["symbol"], r["t0_i"] - 1) for r in sfp if r["lane"] == lane and r["t0_i"] is not None})
        if keys and rel in F["tables"]:
            cols = ["asset", "i", "val", "vah"]
            look.append(_op("rows", rel, cols=cols, keys={"cols": ["asset", "i"], "values": keys}))
            plan.append(("i", lens, cols))
    ev = VA_DIR_REL + "va_events.parquet"
    if sfp and ev in F["tables"]:
        cols = ["lens", "asset", "side", "t0", "E"]
        look.append(_op("rows", ev, cols=cols, eq={"kind": SF_KIND_T}))
        plan.append(("events", None, cols))
    if look:
        third = table_child(look)
        for (kind, lens, cols), res in zip(plan, third["results"]):
            if "error" in res or res.get("missing"):
                F["errors"].append(f"NOT-TABLE {res['rel']}: {res.get('error') or res['missing']}")
                continue
            for r in _dicts(res, cols):
                if kind == "close":
                    F["bars_close"].setdefault(lens, {})[(r["asset"], r["close_ms"])] = r
                elif kind == "i":
                    F["bars_i"].setdefault(lens, {})[(r["asset"], r["i"])] = r
                else:
                    F["sf_events"][(r["lens"], r["asset"], r["side"], r["t0"])] = r["E"]
        for k, v in third["read_set"].items():
            F["child_read_set"][k] = sorted(set(F["child_read_set"].get(k, [])) | set(v))
    return F


def facts() -> dict:
    return once("facts", gather)


def va_lanes(t: dict) -> list:
    return sorted(str(v) for v in t["distinct"].get("lane", []) if VA_LANE_RX.fullmatch(str(v)))


def range_tables(F: dict, reg=None) -> list:
    """The tables holding a TRADE_COLS_T column with a value-area lane (of one registration's regbook)."""
    return [p for p, t in sorted(F["tables"].items()) if va_lanes(t) and set(t["columns"]) & set(TRADE_COLS_T)
            and (reg is None or f"/regbooks/{reg}/" in p)]


def of_lane(F: dict, prefix: str) -> list:
    """The range tables whose lanes begin `prefix` (the swing failure's, the scalper's)."""
    return [p for p in range_tables(F) if any(x.startswith(prefix) for x in va_lanes(F["tables"][p]))]


def with_col(F: dict, col: str) -> list:
    return [p for p, t in sorted(F["tables"].items()) if col in t["columns"]]


def ride_entries(doc, where: str = "$") -> list:
    """Every object of a manifest that files a mirrored ride: a dict holding `ride_spec` or `roles_name`."""
    out = []
    if isinstance(doc, dict):
        if "ride_spec" in doc or "roles_name" in doc:
            out.append((where, doc))
        for k in sorted(doc):
            if k != "ride_spec":
                out += ride_entries(doc[k], f"{where}.{k}")
    elif isinstance(doc, list):
        for i, v in enumerate(doc):
            out += ride_entries(v, f"{where}[{i}]")
    return out


def ride_manifests(F: dict) -> list:
    dirs = tuple(f"{T12_REL}/{d}/build_manifest.json" for d in MIRRORED_RIDE_DIRS_T)
    return [p for p, doc in sorted(F["manifests"].items()) if p in dirs or ride_entries(doc)]


def closed(F: dict, reg: str) -> bool:
    st = F["status"].get(f"{T12_REL}/regbooks/{reg}/STATUS.json")
    return st is not None and st.get("status") == FX.STATUS_CLOSED_T


def data_report(leg: str) -> tuple:
    """(findings, the printed state of every data clause of a leg).  A clause part with an object in
    scope is IN FORCE; one whose owning registration is closed by precondition asserts the STATUS record;
    any other prints NO TABLE IN SCOPE — RED at TC12-FIX [L-0.30; L-0.14 C]."""
    F, stage = facts(), CTX["stage"]
    findings, lines = list(F["errors"]), []
    for what, judge, parts in DATA[leg]:
        findings += judge(F)
        for label, owner, select in parts:
            name = what + (f" [{label}]" if label else "")
            objs = select(F)
            if objs:
                lines.append(f"{name}: IN FORCE on {objs}")
            elif owner is not None and closed(F, owner):
                findings += FX.closed_status_findings(F["status"][f"{T12_REL}/regbooks/{owner}/STATUS.json"], owner)
                lines.append(f"{name}: {CLOSED_T} {owner}")
            else:
                lines.append(f"{name}: {NO_TABLE_T}")
                if stage_at_least(stage, FIX_STAGE_T):
                    findings.append(f"NOT-IN-FORCE {leg} · {name}: no record up to {stage} names an object this "
                                    f"data clause reads")
    return findings, "DATA — " + "; ".join(lines)


def closed_rows(leg: str) -> list:
    """The BREAK plants of every CLOSED-NO-BOOK part of a leg: a STATUS copy reading BUILT, or listing an arm."""
    F, rows = facts(), []
    for _, _, parts in DATA[leg]:
        for _, owner, select in parts:
            if owner is not None and not select(F) and closed(F, owner):
                rows += FX.closed_plants(F["status"][f"{T12_REL}/regbooks/{owner}/STATUS.json"], owner)
    return rows


def bent(F: dict, change) -> dict:
    G = copy.deepcopy(F)
    change(G)
    return G


def data_plant(judge, base: dict, change):
    """A data plant: `judge` on a bent copy of `base`, less what it finds on `base` itself."""
    return lambda: new_in(judge(bent(base, change)), judge(base))


def base_for(select, typed: dict) -> tuple:
    """The tables a data plant bends: the facts of record when the clause is in force, else the
    fixture-typed tables — and the words that say which."""
    F = facts()
    return (F, "a copy of the tables of record") if select(F) else (typed, "fixture-typed tables")


# ═══════════════════════════════════════════════════════════════ F-NOT [ENTRY-CROSS]
def _candidate_loop(c, parents: dict, periods: set):
    targets = {x.id for x in ast.walk(c.target) if isinstance(x, ast.Name)}
    names = {x.attr if isinstance(x, ast.Attribute) else x.id for x in ast.walk(c.iter)
             if isinstance(x, (ast.Attribute, ast.Name))}
    if targets & periods:
        return f"its target binds the period name(s) {sorted(targets & periods)}"
    if names & set(CANDIDATE_CELLS_T):
        return f"it iterates the lineage's candidate cells {sorted(names & set(CANDIDATE_CELLS_T))}"
    body = [parents[c]] if isinstance(c, ast.comprehension) else c.body
    for b in body:
        for call in ast.walk(b):
            if isinstance(call, ast.Call) and any(
                    k.arg in periods and any(isinstance(x, ast.Name) and x.id in targets for x in ast.walk(k.value))
                    for k in call.keywords):
                return "its loop variable is handed to an EMA period keyword"
    return None


def roles_source(name: str, tree: Tree) -> list:
    periods, parents, out = set(ROLES_PERIOD_FIELDS_T), tree.parents(name), []
    for c in ast.walk(tree.ast(name)):
        if isinstance(c, ast.Call):
            if _fn(c) in ROLES_CLASS_T:
                out.append(f"ROLES-CONSTRUCT {name} line {c.lineno}: constructs a roles object (`{_fn(c)}(…)`)")
            per = sorted(periods & set(_kw_names(c)))
            if _fn(c) in REPLACE_FUNCS_T and per:
                out.append(f"ROLES-REPLACE {name} line {c.lineno}: `{_fn(c)}(…)` re-builds a roles object with the "
                           f"EMA period keyword(s) {per}")
        elif isinstance(c, (ast.For, ast.AsyncFor, ast.comprehension)):
            why = _candidate_loop(c, parents, periods)
            if why:
                out.append(f"ROLES-ITER {name} line {_line(parents, c)}: iterates candidate periods — {why}")
    return out


def entry_cross_ast(tree: Tree) -> list:
    return scan(roles_source, tree, tree.glob)


def roles_referee(specs: dict, t11: dict) -> list:
    """The fixture's two names and six period fields against the two FILED roles objects."""
    out = []
    for book, name in ROLES_BOOKS_T:
        x, t = specs["books"][book], t11["roles"][book]
        if x["roles_name"] != name or t["name"] != name:
            out.append(f"ROLES-REFEREE {book}: the typed name {name!r} is not the filed one (X "
                       f"{x['roles_name']!r}, TC11 {t['name']!r})")
        if sorted(x["ride_spec"]["roles_fields"]) != sorted(ROLES_PERIOD_FIELDS_T) or \
                sorted(k for k in t if k != "name") != sorted(ROLES_PERIOD_FIELDS_T):
            out.append(f"ROLES-REFEREE {book}: the typed period fields are not the filed roles_fields")
    return out


def roles_name_findings(F: dict) -> list:
    out = []
    for p in with_col(F, "roles_name"):
        bad = sorted(set(map(str, F["tables"][p]["distinct"].get("roles_name", []))) - set(ROLES_NAMES_T))
        if bad:
            out.append(f"ROLES-NAME {p}: holds the roles_name value(s) {bad} — not within the two filed names "
                       f"{list(ROLES_NAMES_T)}")
    for p in ride_manifests(F):
        for where, e in ride_entries(F["manifests"][p]):
            if "roles_name" in e and e["roles_name"] not in ROLES_NAMES_T:
                out.append(f"ROLES-NAME {p} {where}: files the roles_name {e['roles_name']!r} for a mirrored ride — "
                           f"not within the two filed names {list(ROLES_NAMES_T)}")
    return out


def typed_books(specs: dict, stem: str) -> dict:
    """Fixture-typed Stage C: a journal and the book manifest, as L-C.1 and L-C.4 state them."""
    F = empty_facts()
    F["tables"][T12_REL + "/books/v6_journal.parquet"] = table(
        ("entry_ms", "net_r"), asset=[stem], roles_name=[ROLES_NAMES_T[0]], n_adds=[0], lane=["card"],
        promotable=[False])
    F["manifests"][T12_REL + "/books/build_manifest.json"] = {
        "source_script": "scripts/tierc12_books.py",
        "books": {b: {"ride_spec": specs["books"][b]["ride_spec"], "roles_name": n} for b, n in ROLES_BOOKS_T}}
    return F


def _first_entry(doc):
    return ride_entries(doc)[0][1]


def entry_cross_break():
    specs, t11 = filed_specs(), estate_json(TC11_BOOKS_MANIFEST_REL)
    if added(entry_cross_ast, shadow("R912 = E.T9.SWEEP_CELLS[-1]\nV6 = E.T9.V6_ROLES\n")):
        raise RuntimeError("the control is not GREEN: L-C.3's read of the 9/12 cell by subscript is a finding")
    tables, how_t = base_for(lambda F: with_col(F, "roles_name"), typed_books(specs, admitted_stems()[0]))
    books, how_m = base_for(ride_manifests, typed_books(specs, admitted_stems()[0]))

    def third(F):
        F["tables"][with_col(F, "roles_name")[0]]["distinct"]["roles_name"].append("trigger-9/26")

    def third_m(F):
        _first_entry(F["manifests"][ride_manifests(F)[0]])["roles_name"] = "trigger-9/26"

    renamed = copy.deepcopy(specs)
    renamed["books"][ROLES_BOOKS_T[1][0]]["roles_name"] = "trigger-9/26"
    rows = [
        ("`dataclasses.replace(E.T9.V6_ROLES, trg_f=…, trg_s=…)` in a copy", "ROLES-REPLACE",
         lambda: added(entry_cross_ast, shadow("import dataclasses\n"
                                               "R = dataclasses.replace(E.T9.V6_ROLES, trg_f=9, trg_s=12)\n"))),
        ("a roles object constructed with periods in a copy", "ROLES-CONSTRUCT",
         lambda: added(entry_cross_ast, shadow('R = E.T9.Roles(name="x", trg_f=9, trg_s=26)\n'))),
        ("a loop over the lineage's candidate cells in a copy", "ROLES-ITER",
         lambda: added(entry_cross_ast, shadow("BOOKS = [f(r) for r in E.T9.SWEEP_CELLS]\n"))),
        ("a loop handing candidate trigger periods to a ride in a copy", "ROLES-ITER",
         lambda: added(entry_cross_ast, shadow("\n\ndef g(ride, cells):\n    return [ride(trg_f=p) for p in cells]\n"))),
        (f"a book-table copy with a third `roles_name` ({how_t})", "ROLES-NAME",
         data_plant(roles_name_findings, tables, third)),
        (f"a stage-manifest copy filing a third `roles_name` for a mirrored ride ({how_m})", "ROLES-NAME",
         data_plant(roles_name_findings, books, third_m)),
        ("a copy of X's filed spec whose 9/12 roles name is another", "ROLES-REFEREE",
         lambda: new_in(roles_referee(renamed, t11), roles_referee(specs, t11))),
    ]
    return FX.plants(rows + closed_rows("ENTRY-CROSS"))


def entry_cross_real():
    f = scope_findings() + entry_cross_ast(CTX["tree"]) + roles_referee(filed_specs(), estate_json(TC11_BOOKS_MANIFEST_REL))
    d, line = data_report("ENTRY-CROSS")
    return verdict(f + d, (
        f"AST over every non-fixture source in scope: none constructs a roles object ({list(ROLES_CLASS_T)}), "
        f"none calls {list(REPLACE_FUNCS_T)} with an EMA period keyword of {list(ROLES_PERIOD_FIELDS_T)}, none "
        f"iterates candidate periods (a loop target named as a period, a loop over {list(CANDIDATE_CELLS_T)}, a "
        f"loop variable handed to a period keyword); the two names {list(ROLES_NAMES_T)} and the six period "
        f"fields are the FILED ones (X's BOOK_SPECS.json books.v6 / books.trg912, at its X_REC_MANIFEST row; "
        f"TC11's books/build_manifest.json key roles, at its census sha); {line}"))


# ═══════════════════════════════════════════════════════════════ F-NOT [TRAIL-OFFSET] · [ADDS]
def _card_source(name: str, tree: Tree, fields: tuple, tag: str) -> list:
    out = []
    for c in ast.walk(tree.ast(name)):
        if isinstance(c, ast.Call):
            for k in sorted(set(fields) & set(_kw_names(c))):
                out.append(f"{tag}-KEYWORD {name} line {c.lineno}: passes `{k}=` as a keyword")
            if _fn(c) in SETATTR_T:
                for k in sorted({a.value for a in c.args if _cstr(a) is not None} & set(fields)):
                    out.append(f"{tag}-ASSIGN {name} line {c.lineno}: assigns `{k}` through `{_fn(c)}`")
        targets = (c.targets if isinstance(c, ast.Assign) else
                   [c.target] if isinstance(c, (ast.AugAssign, ast.AnnAssign, ast.NamedExpr)) else [])
        for t in targets:
            for x in ast.walk(t):
                got = x.id if isinstance(x, ast.Name) else x.attr if isinstance(x, ast.Attribute) else None
                if got in fields and isinstance(getattr(x, "ctx", None), ast.Store):
                    out.append(f"{tag}-ASSIGN {name} line {x.lineno}: assigns `{got}`")
    return out


def trail_source(name: str, tree: Tree) -> list:
    return _card_source(name, tree, TRAIL_FIELDS_T, "TRAIL")


def add_source(name: str, tree: Tree) -> list:
    return _card_source(name, tree, ADD_FIELDS_T, "ADD")


def trail_ast(tree: Tree) -> list:
    return scan(trail_source, tree, tree.glob)


def add_ast(tree: Tree) -> list:
    return scan(add_source, tree, tree.glob)


def card_referee(card: dict, fields: tuple, tag: str) -> list:
    miss = [k for k in fields if k not in card]
    return [f"{tag}-REFEREE: the filed card holds no field {miss} — the typed list is not the card's"] if miss else []


def ride_spec_findings(F: dict, fields: tuple, tag: str, card: dict) -> list:
    out = []
    for p in ride_manifests(F):
        entries = ride_entries(F["manifests"][p])
        if not any("ride_spec" in e for _, e in entries):
            out.append(f"{tag}-RIDE-SPEC {p}: a mirrored ride's manifest files no `ride_spec`")
        for where, e in entries:
            fields_filed = (e.get("ride_spec") or {}).get("card_fields")
            if "ride_spec" not in e:
                out.append(f"{tag}-RIDE-SPEC {p} {where}: files a `roles_name` and no `ride_spec`")
            elif not isinstance(fields_filed, dict):
                out.append(f"{tag}-RIDE-SPEC {p} {where}: its `ride_spec` holds no `card_fields`")
            else:
                diff = [k for k in fields if fields_filed.get(k) != card[k]]
                if diff:
                    out.append(f"{tag}-RIDE-SPEC {p} {where}: its filed `ride_spec` differs from the filed card on "
                               f"{diff}")
    return out


def stop_move_findings(F: dict) -> list:
    out = []
    for p in range_tables(F):
        t = F["tables"][p]
        if "stop_px_at_exit" not in t["columns"]:
            out.append(f"STOP-MOVE {p}: a range or scalp trade table files no `stop_px_at_exit`")
        moves = [v for v in t["distinct"].get("n_stop_moves", []) if v != 0]
        if moves:
            out.append(f"STOP-MOVE {p}: `n_stop_moves` holds {sorted(moves)[:5]} — a range or scalp stop never moves")
        bad = [r for r in F["rows"].get(p, {}).get("stop", []) if r["stop_px_at_exit"] != r["stop_px"]]
        if bad:
            out.append(f"STOP-MOVE {p}: {len(bad)} row(s) exit with a stop that is not the entry stop "
                       f"(`stop_px_at_exit` != `stop_px`)")
    return out


def n_adds_findings(F: dict) -> list:
    return [f"N-ADDS {p}: `n_adds` holds {sorted(v for v in F['tables'][p]['distinct'].get('n_adds', []) if v != 0)[:5]}"
            f" — no v6-derived journal row adds"
            for p in with_col(F, "n_adds") if any(v != 0 for v in F["tables"][p]["distinct"].get("n_adds", []))]


def entry_fills_findings(F: dict) -> list:
    out = []
    for p in range_tables(F):
        t = F["tables"][p]
        if "n_entry_fills" not in t["columns"]:
            out.append(f"ENTRY-FILLS {p}: a range or scalp trade table files no `n_entry_fills`")
        elif [v for v in t["distinct"].get("n_entry_fills", []) if v != 1]:
            out.append(f"ENTRY-FILLS {p}: `n_entry_fills` holds {sorted(t['distinct']['n_entry_fills'])[:5]} — a "
                       f"range or scalp position never grows")
    return out


def typed_range(stem: str) -> dict:
    """Fixture-typed range rows: one P-SFP-VA-1 arm (L-R.31), one P-SCALP-3 arm and its order ledger
    (L-S.30), the Stage V rows they key (CANON-11) and their sidecars (CANON-07)."""
    F = empty_facts()
    sfp, scalp = (f"{T12_REL}/regbooks/{r}/scored.parquet" for r in (SFP_REG_T, SCALP_REG_T))
    orders = T12_REL + "/stage_s/S_orders_scored.parquet"
    cols = TRADE_COLS_T + ("edge_px", "stop_px_at_exit")
    F["tables"][sfp] = table(cols + ("side", "t0_i"), symbol=[stem], lane=["sfp-va-4h"], n_entry_fills=[1])
    F["tables"][scalp] = table(cols, symbol=[stem], lane=["scalp_va_1h"], n_entry_fills=[1], n_stop_moves=[0])
    F["tables"][orders] = table(ORDER_ROW_COLS_T, symbol=[stem])
    F["rows"][sfp] = {"stop": [{"stop_px": 103.0, "stop_px_at_exit": 103.0}],
                      "sfp": [{"symbol": stem, "lane": "sfp-va-4h", "side": "top", "t0_i": 10, "edge_px": 101.5}]}
    F["rows"][scalp] = {"stop": [{"stop_px": 98.0, "stop_px_at_exit": 98.0}]}
    F["rows"][orders] = {"order": [
        {"symbol": stem, "direction": 1, "k1_close_ms": 3600000, "k4_close_ms": 0, "edge_px": 99.0,
         PERMISSION_COL_T: True},
        {"symbol": stem, "direction": -1, "k1_close_ms": 7200000, "k4_close_ms": 0, "edge_px": 101.0,
         PERMISSION_COL_T: False}]}
    F["sf_events"][("4h", stem, "top", 10)] = 101.5
    F["bars_i"]["4h"] = {(stem, 9): {"asset": stem, "i": 9, "val": 99.0, "vah": 101.5},     # row t0 − 1: E
                         (stem, 12): {"asset": stem, "i": 12, "val": 99.5, "vah": 102.0}}   # the entry bar's own
    F["bars_close"]["1h"] = {(stem, 3600000): {"val": 99.0, "vah": 101.0, "state": STATE_INSIDE_T},
                             (stem, 7200000): {"val": 99.0, "vah": 101.0, "state": "PROBING_ABOVE"}}
    F["bars_close"]["4h"] = {(stem, 0): {"val": 95.0, "vah": 105.0, "state": STATE_INSIDE_T}}
    F["sidecars"][sfp[:-len("parquet")] + "json"] = {"registration": SFP_REG_T, "arm": "scored", "kind": "scored",
                                                     "lens": "4h", "toll": "taker"}
    F["sidecars"][scalp[:-len("parquet")] + "json"] = {"registration": SCALP_REG_T, "arm": "scored",
                                                       "kind": "scored", "lens": FIVE_MIN_T,
                                                       "toll": "maker_entry_targets__taker_stop"}
    for reg, d, reads in ((SFP_REG_T, "stage_r/sfp", [["4h", "taker", "ALL"]]),
                          (SCALP_REG_T, "stage_s", [["1h", "maker", "holdout"]])):
        script = f"scripts/tierc12_{'scalp' if reg == SCALP_REG_T else 'stage_r_sfp'}.py"
        F["manifests"][f"{T12_REL}/regbooks/{reg}/build_manifest.json"] = {"source_script": script}
        F["manifests"][f"{T12_REL}/{d}/build_manifest.json"] = {"source_script": script}
        F["read_sets"][f"{T12_REL}/{d}/READ_SET.json"] = {LICENCE_READS_KEY_T: reads, "tc12-snapshot": []}
    F["mirror"] = {"licence_set": [f"{a}|{b}" for a, b in licence_pairs_of_contract()]}
    return F


def _card_break(fields: tuple, tag: str, ast_fn, leg: str, filed_field: str, extra: list):
    specs, card = filed_specs(), filed_card()
    typed = typed_books(specs, admitted_stems()[0])
    books, how = base_for(ride_manifests, typed)

    def judge(F):
        return ride_spec_findings(F, fields, tag, card)

    def moved_field(F):
        _first_entry(F["manifests"][ride_manifests(F)[0]])["ride_spec"]["card_fields"][filed_field] = "9"

    def none_filed(F):
        _first_entry(F["manifests"][ride_manifests(F)[0]]).pop("ride_spec")

    short = {k: v for k, v in card.items() if k != fields[0]}
    rows = [
        (f"`dataclasses.replace(E.TP.CONTROL_CARD, {fields[0]}=…)` in a copy", f"{tag}-KEYWORD",
         lambda: added(ast_fn, shadow(f"import dataclasses\nC = dataclasses.replace(E.TP.CONTROL_CARD, {fields[0]}=2)\n"))),
        (f"`card.{fields[1]} = …` assigned in a copy", f"{tag}-ASSIGN",
         lambda: added(ast_fn, shadow(f"\n\ndef g(card):\n    card.{fields[1]} = 3\n    return card\n"))),
        (f"a manifest copy whose `ride_spec.{filed_field}` differs ({how})", f"{tag}-RIDE-SPEC",
         data_plant(judge, books, moved_field)),
        (f"a manifest copy whose mirrored ride files no `ride_spec` ({how})", f"{tag}-RIDE-SPEC",
         data_plant(judge, books, none_filed)),
        (f"a copy of the filed card without `{fields[0]}`", f"{tag}-REFEREE",
         lambda: card_referee(short, fields, tag)),
    ]
    return FX.plants(rows + extra + closed_rows(leg))


def trail_break():
    typed = typed_range(admitted_stems()[0])
    rng, how = base_for(lambda F: [p for p in of_lane(F, SFP_LANE_T) if F["rows"].get(p, {}).get("stop")]
                        and of_lane(F, SCALP_LANE_T), typed)

    def moved_stop(F):
        p = [p for p in of_lane(F, SFP_LANE_T) if F["rows"].get(p, {}).get("stop")][0]
        F["rows"][p]["stop"][0]["stop_px_at_exit"] = F["rows"][p]["stop"][0]["stop_px"] + 1.0

    def counted(F):
        F["tables"][of_lane(F, SCALP_LANE_T)[0]]["distinct"]["n_stop_moves"] = [0, 1]

    return _card_break(TRAIL_FIELDS_T, "TRAIL", trail_ast, "TRAIL-OFFSET", "trail_r", [
        (f"a range-trade copy with a moved stop ({how})", "STOP-MOVE", data_plant(stop_move_findings, rng, moved_stop)),
        (f"a scalp-trade copy counting one stop move ({how})", "STOP-MOVE", data_plant(stop_move_findings, rng, counted)),
    ])


def _card_real(fields: tuple, tag: str, ast_fn, leg: str, name: str):
    card = filed_card()
    f = scope_findings() + ast_fn(CTX["tree"]) + card_referee(card, fields, tag)
    d, line = data_report(leg)
    return verdict(f + d, (
        f"AST over every non-fixture source in scope: none passes one of {name} {list(fields)} as a keyword "
        f"(a `**{{…}}` display included) and none assigns one (a name, an attribute, `setattr`); the FILED card "
        f"(X's BOOK_SPECS.json books.v6.ride_spec card_fields, at its X_REC_MANIFEST row) holds every typed field: "
        + ", ".join(f"{k} {card.get(k)}" for k in fields) + f"; {line}"))


def trail_real():
    return _card_real(TRAIL_FIELDS_T, "TRAIL", trail_ast, "TRAIL-OFFSET", "TRAIL_FIELDS_T")


def adds_break():
    stem = admitted_stems()[0]
    journal, how_j = base_for(lambda F: with_col(F, "n_adds"), typed_books(filed_specs(), stem))
    rng, how = base_for(lambda F: of_lane(F, SCALP_LANE_T), typed_range(stem))

    def raised(F):
        F["tables"][with_col(F, "n_adds")[0]]["distinct"]["n_adds"].append(1)

    def second_fill(F):
        F["tables"][of_lane(F, SCALP_LANE_T)[0]]["distinct"]["n_entry_fills"] = [1, 2]

    return _card_break(ADD_FIELDS_T, "ADD", add_ast, "ADDS", "adds_max", [
        (f"a journal copy with one `n_adds` raised ({how_j})", "N-ADDS", data_plant(n_adds_findings, journal, raised)),
        (f"a scalp-trade copy with a second entry fill ({how})", "ENTRY-FILLS",
         data_plant(entry_fills_findings, rng, second_fill)),
    ])


def adds_real():
    return _card_real(ADD_FIELDS_T, "ADD", add_ast, "ADDS", "ADD_FIELDS_T")


# ═══════════════════════════════════════════════════════════════ F-NOT [PIVOT-RANGE]
def _range_name(name: str):
    return next((s for s in RANGE_SUBSTR_T if s in name), None) or \
        next((e for e in RANGE_EXACT_T if name == e or name.startswith(e + ".")), None)


def range_import_source(name: str, tree: Tree) -> list:
    return [f"RANGE-IMPORT {name} line {ln}: imports {x} — the range machine ({_range_name(x)!r})"
            for ln, x in imports_of(tree.ast(name)) if _range_name(x)]


def lazy_source(name: str, tree: Tree) -> list:
    lazy, out = {f for _, f in TC10_LAZY_RANGE_T}, []
    for x in ast.walk(tree.ast(name)):
        got = (x.attr if isinstance(x, ast.Attribute) else x.id if isinstance(x, ast.Name) else
               x.name if isinstance(x, ast.alias) else None)
        if got is None and isinstance(x, ast.Call) and _fn(x) in ("getattr", "attrgetter"):
            got = next((a.value for a in x.args if _cstr(a) in lazy), None)
        if got in lazy:
            out.append(f"RANGE-LAZY-CALL {name} line {getattr(x, 'lineno', 0)}: names `{got}`, a lineage function "
                       f"whose body imports the range machine (TC10_LAZY_RANGE_T)")
    return out


def lazy_typed(texts: dict) -> list:
    """TC10_LAZY_RANGE_T against the lineage TEXT: the functions whose body imports a range module."""
    got = set()
    for mod, text in texts.items():
        for fn in ast.walk(ast.parse(text)):
            if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)) and any(
                    _range_name(x) for _, x in imports_of(fn)):
                got.add((mod, fn.name))
    return [] if got == set(TC10_LAZY_RANGE_T) else [
        f"RANGE-LAZY-TYPED: the function-local range imports found in the lineage text {sorted(got)} != "
        f"TC10_LAZY_RANGE_T {sorted(TC10_LAZY_RANGE_T)}"]


def pivot_ast(tree: Tree) -> list:
    return scan(range_import_source, tree, tree.glob) + scan(lazy_source, tree)


def edge_findings(F: dict) -> list:
    """A range trade's edge is a VA level of the filed Stage V tables: P-SCALP-3 — `edge_px` of every
    order against the in-force val / vah of va_bars_1h row k1; P-SFP-VA-1 — `edge_px` against `E` of its
    va_events row, itself the in-force vah / val of va_bars_<lens> row t0 − 1."""
    out = []
    for p in sorted(F["rows"]):
        bad = []
        for r in F["rows"][p].get("order", []):
            bar = F["bars_close"].get("1h", {}).get((r["symbol"], r.get("k1_close_ms")))
            level = None if bar is None else bar["val"] if r["direction"] > 0 else bar["vah"]
            if "edge_px" not in r or level is None or r["edge_px"] != level:
                bad.append((r["symbol"], r.get("k1_close_ms")))
        if bad:
            out.append(f"EDGE-LEVEL {p}: {len(bad)} order(s) whose `edge_px` is not the in-force val / vah of "
                       f"va_bars_1h row k1 (first {bad[0]})")
        bad = []
        for r in F["rows"][p].get("sfp", []):
            lens = VA_LANE_RX.fullmatch(str(r["lane"]))
            lens = lens.group("lens") if lens else None
            e = F["sf_events"].get((lens, r["symbol"], r["side"], r["t0_i"]))
            bar = F["bars_i"].get(lens, {}).get((r["symbol"], (r["t0_i"] or 0) - 1))
            level = None if bar is None else bar.get(SIDE_LEVEL_T.get(r["side"], ""))
            if e is None or level is None or r["edge_px"] != e or e != level:
                bad.append((r["symbol"], r["side"], r["t0_i"]))
        if bad:
            out.append(f"EDGE-LEVEL {p}: {len(bad)} trade(s) whose `edge_px` is not `E` of its va_events row, or "
                       f"whose `E` is not the in-force vah / val of va_bars row t0 − 1 (first {bad[0]})")
    for p in range_tables(F, SFP_REG_T):
        if not set(SFP_ROW_COLS_T) <= set(F["tables"][p]["columns"]):
            out.append(f"EDGE-LEVEL {p}: a {SFP_REG_T} trade table without the columns {list(SFP_ROW_COLS_T)}")
    for p in sorted(F["tables"]):
        if ORDERS_RX.fullmatch(p) and not set(ORDER_ROW_COLS_T[:5]) <= set(F["tables"][p]["columns"]):
            out.append(f"EDGE-LEVEL {p}: an order ledger without the columns {list(ORDER_ROW_COLS_T[:5])}")
    return out


def orders_in(F: dict) -> list:
    return [p for p in sorted(F["tables"]) if ORDERS_RX.fullmatch(p)]


DOOR_SHADOW_TEXT = ('"""a shadow door (planted under $TMPDIR; never a source of record)."""\n'
                    "from __future__ import annotations\n\nimport tierc12_env as E\n"
                    "from analytics import value_area as VA\n\nOUT = E.OUT / \"va\"\n")


def pivot_break():
    typed = typed_range(admitted_stems()[0])
    sfp, how_s = base_for(lambda F: [p for p in sorted(F["rows"]) if F["rows"][p].get("sfp")], typed)
    orders, how_o = base_for(lambda F: [p for p in sorted(F["rows"]) if F["rows"][p].get("order")], typed)
    door, how_d = host(DOORS_T[0], DOOR_SHADOW_TEXT)
    brk = lineage_text(TC10_LAZY_RANGE_T[0][0])
    lazy_now = {m: lineage_text(m) for m in sorted({m for m, _ in TC10_LAZY_RANGE_T})}

    def own_vah(F):                             # the entry bar's own vah, where that differs from E
        p = [p for p in sorted(F["rows"]) if F["rows"][p].get("sfp")][0]
        r = F["rows"][p]["sfp"][0]
        lens = VA_LANE_RX.fullmatch(str(r["lane"])).group("lens")
        later = sorted(v["vah"] for (sym, i), v in F["bars_i"].get(lens, {}).items()
                       if sym == r["symbol"] and i > r["t0_i"] and v["vah"] != r["edge_px"])
        r["edge_px"] = later[0] if later else r["edge_px"] + 0.5

    def shifted(F):
        p = [p for p in sorted(F["rows"]) if F["rows"][p].get("order")][0]
        F["rows"][p]["order"][0]["edge_px"] += 0.25

    rows = [
        (f"`import tierc10_census` in {how_d}", "RANGE-IMPORT",
         lambda: added(pivot_ast, plant({DOORS_T[0]: door + "import tierc10_census\n"}))),
        ("`from engine import rangefinder` inside a function body of a copy", "RANGE-IMPORT",
         lambda: added(pivot_ast, shadow("\n\ndef g():\n    from engine import rangefinder\n    return rangefinder\n"))),
        ("a call of `E.BK.macro_signals` planted in a builder copy", "RANGE-LAZY-CALL",
         lambda: added(pivot_ast, shadow('\n\ndef g(sym):\n    return E.BK.macro_signals(sym, "4h")\n'))),
        ("`getattr(E.LN, \"spring_signals_from_census\")` in a copy", "RANGE-LAZY-CALL",
         lambda: added(pivot_ast, shadow('G = getattr(E.LN, "spring_signals_from_census")\n'))),
        ("a fourth function-local range import in a text copy of tierc10_brk.py", "RANGE-LAZY-TYPED",
         lambda: lazy_typed(dict(lazy_now, **{TC10_LAZY_RANGE_T[0][0]: scratch_file(
             "tierc10_brk.py", (brk + "\n\ndef planted():\n    import tierc10_census as C\n    return C\n"
                                ).encode("utf-8")).read_text(encoding="utf-8")}))),
        (f"a {SFP_REG_T} trade-row copy whose edge is the entry bar's own vah, which differs from E ({how_s})",
         "EDGE-LEVEL", data_plant(edge_findings, sfp, own_vah)),
        (f"a scalp trade-row copy whose edge is shifted off the level ({how_o})", "EDGE-LEVEL",
         data_plant(edge_findings, orders, shifted)),
    ]
    return FX.plants(rows + closed_rows("PIVOT-RANGE"))


def pivot_real():
    tree = CTX["tree"]
    texts = {m: lineage_text(m) for m in sorted({m for m, _ in TC10_LAZY_RANGE_T})}
    f = scope_findings() + pivot_ast(tree) + lazy_typed(texts)
    d, line = data_report("PIVOT-RANGE")
    return verdict(f + d, (
        f"no GLOB member in scope — no door either — imports the range machine, by statement anywhere or by a "
        f"constant dynamic import (substrings {list(RANGE_SUBSTR_T)}, exact {list(RANGE_EXACT_T)}); no source in "
        f"scope, fixtures included, names (as a Name, an Attribute, an import alias or a getattr string) one of "
        f"{[f'{m}.{f}' for m, f in TC10_LAZY_RANGE_T]}; TC10_LAZY_RANGE_T == the function-local range imports "
        f"found by AST in the TEXT of {sorted(texts)}, each at the sha env/LINEAGE_PINS.json pins; {line}"))


# ═══════════════════════════════════════════════════════════════ F-NOT [5M]
def five_min_reader(rel: str, record) -> bool:
    d = str(Path(rel).parent)
    return ("record", record) in FIVE_MIN_READERS_T or ("directory", d) in FIVE_MIN_READERS_T


def five_min_findings(F: dict) -> list:
    out = []
    for p, doc in sorted(F["read_sets"].items()):
        hits = sorted({s for s in _strings(doc) if FIVE_MIN_PATH_RX.search(s)})
        if hits and not five_min_reader(p, F["owner"].get(p)):
            out.append(f"FIVE-MIN-READ {Path(p).parent.as_posix()}: its {Path(p).name} holds the 5m kline path(s) "
                       f"{hits[:3]} and the directory is not a reader of FIVE_MIN_READERS_T (record "
                       f"{F['owner'].get(p)})")
    return out


def va_tables(F: dict) -> list:
    return [p for p in sorted(F["tables"]) if p.startswith(VA_DIR_REL)]


def va_lens_findings(F: dict) -> list:
    out = []
    for p in va_tables(F):
        t = F["tables"][p]
        cols = sorted(c for c in t["columns"] if c.startswith(FIVE_MIN_T + "_"))
        if FIVE_MIN_T in map(str, t["distinct"].get("lens", [])) or cols or f"_{FIVE_MIN_T}." in Path(p).name:
            out.append(f"VA-LENS-5M {p}: a Stage V table holds a 5m lens "
                       f"({'a `lens` row' if not cols else 'the column(s) ' + str(cols)})")
    return out


def ema_source(name: str, tree: Tree) -> list:
    if name != SCALPER_T:
        return []
    parents, out = tree.parents(name), []
    sites = [c for c in ast.walk(tree.ast(name)) if isinstance(c, ast.Call) and _fn(c) in EMA_CALLS_T]
    got = sorted((name, _where(parents, c)) for c in sites)
    if got != sorted(EMA_SITES_T):
        out.append(f"EMA-SITES {name}: its `ema`-family call sites {[f for _, f in got]} are not exactly the typed "
                   f"two {[f for _, f in EMA_SITES_T]}")
    for c in sites:
        if any(_is_num(a) for a in list(c.args) + [k.value for k in c.keywords]):
            out.append(f"EMA-LITERAL {name} line {c.lineno}: an `ema` call site with a literal period")
    return out


def ema_ast(tree: Tree) -> list:
    return scan(ema_source, tree, tree.glob)


def permission_findings(F: dict) -> list:
    """PERM(d) = (1h state at k1 == INSIDE) and (4h state at k4 not UNDEFINED, not accepted against d),
    from the two filed tables alone [L-S.4], against the order ledger's filed column."""
    out = []
    for p in orders_in(F):
        need = [c for c in ("symbol", "direction", "k1_close_ms", "k4_close_ms", PERMISSION_COL_T)
                if c not in F["tables"][p]["columns"]]
        if need:
            out.append(f"PERMISSION-COLUMN {p}: the order ledger files no {need} — PERMISSION cannot be recomputed")
            continue
        bad = []
        for r in F["rows"].get(p, {}).get("order", []):
            s1 = F["bars_close"].get("1h", {}).get((r["symbol"], r["k1_close_ms"]), {}).get("state")
            s4 = F["bars_close"].get("4h", {}).get((r["symbol"], r["k4_close_ms"]), {}).get("state")
            want = s1 == STATE_INSIDE_T and s4 is not None and s4 not in (STATE_UNDEFINED_T, AGAINST_T.get(r["direction"]))
            if s1 is None or s4 is None or bool(r[PERMISSION_COL_T]) != want:
                bad.append((r["symbol"], r["k1_close_ms"]))
        if bad:
            out.append(f"PERMISSION-DIFF {p}: `{PERMISSION_COL_T}` differs from the recomputation on {len(bad)} "
                       f"row(s) (first {bad[0]})")
    hits = sorted({s for s in _strings(F["child_read_set"]) if FIVE_MIN_PATH_RX.search(s)})
    if hits:
        out.append(f"PERMISSION-5M-READ: the recomputing process opened the 5m file(s) {hits[:3]}")
    return out


BUILDER_SHADOW_TEXT = (
    '"""a shadow Stage G builder (planted under $TMPDIR; never a source of record)."""\n'
    "import json\nimport sys\n\nsys.path.insert(0, sys.argv[1])\nimport tierc12_env as E  # noqa: E402\n\n\n"
    "def main():\n    #LOAD#\n    print(sys.argv[2] + json.dumps(E.read_set(), sort_keys=True))\n\n\nmain()\n")
FIVE_MIN_LOAD_T = 'E.D.load_asof(E.CLASSIC5[0], "5m")'
SHADOW_BUILDER_DIR_T = T12_REL + "/stage_g"
SHADOW_BUILDER_RECORD_T = "TC12-G"
SCALPER_SHADOW_TEXT = (
    '"""a shadow scalper (planted under $TMPDIR; never a source of record)."""\n'
    "from __future__ import annotations\n\nimport tierc12_env as E\nimport tierc12_pins as PINS\n\n\n"
    "def ema_pair(ind, c5):\n"
    '    e_f = ind.ema(c5, PINS.pin("scalp.ema_fast"))\n'
    '    e_s = ind.ema(c5, PINS.pin("scalp.ema_slow"))\n'
    "    return e_f, e_s\n")


def shadow_read_set(load: str) -> dict:
    """The READ_SET a shadow Stage G builder leaves: run in a subprocess through the REAL shim, its
    `E.read_set()` filed as the directory's open log (L-0.13)."""
    path = scratch_file("tierc12_stage_g.py", mut(BUILDER_SHADOW_TEXT, "#LOAD#", load).encode("utf-8"))
    code, out, err = python_child([str(path), str(SCRIPTS), READ_MARK])
    doc = marked(out, READ_MARK)
    if code != 0 or doc is None:
        raise RuntimeError(f"the shadow builder exited {code}: {err.strip().splitlines()[-1:]}")
    F = empty_facts()
    rel = SHADOW_BUILDER_DIR_T + "/READ_SET.json"
    F["read_sets"][rel] = dict(doc, **{LICENCE_READS_KEY_T: []})
    F["owner"][rel] = SHADOW_BUILDER_RECORD_T
    return F


def five_break():
    stem = admitted_stems()[0]
    typed = typed_range(stem)
    if five_min_findings(shadow_read_set("pass")):
        raise RuntimeError("the control is not GREEN: a shadow builder that loads no 5m tape is a finding")
    lawful = empty_facts()
    rel = f"{T12_REL}/stage_s/READ_SET.json"
    lawful["read_sets"][rel], lawful["owner"][rel] = {"tc12-snapshot": [f"klines/{stem}_5m.parquet"]}, "TC12-S"
    if five_min_findings(lawful):
        raise RuntimeError("the control is not GREEN: Stage S's own 5m read is a finding")
    va = empty_facts()
    va["tables"][VA_DIR_REL + "va_events.parquet"] = table(("asset", "kind", "E"), lens=["1h", "4h"])
    va_base, how_v = base_for(va_tables, va)
    perm, how_p = base_for(lambda F: [p for p in orders_in(F) if F["rows"].get(p, {}).get("order")], typed)
    scalper, how_s = host(SCALPER_T, SCALPER_SHADOW_TEXT)
    if added(ema_ast, plant({SCALPER_T: scalper})):
        raise RuntimeError("the control is not GREEN: the unbent scalper text is a finding")

    def lens_row(F):
        F["tables"][va_tables(F)[0]]["distinct"].setdefault("lens", []).append(FIVE_MIN_T)

    def ema_state(F):                           # the shadow scalper denies on a 5m EMA state the tables do not hold
        p = [p for p in orders_in(F) if F["rows"].get(p, {}).get("order")][0]
        F["rows"][p]["order"][0][PERMISSION_COL_T] = not F["rows"][p]["order"][0][PERMISSION_COL_T]

    def no_column(F):
        t = F["tables"][orders_in(F)[0]]
        t["columns"] = [c for c in t["columns"] if c != PERMISSION_COL_T]

    rows = [
        ("a 5m tape load planted in a shadow copy of the Stage G builder, run in a subprocess through the shim: "
         "its READ_SET gains a 5m path", "FIVE-MIN-READ", lambda: five_min_findings(shadow_read_set(FIVE_MIN_LOAD_T))),
        (f"a Stage V table copy with a `5m` lens row ({how_v})", "VA-LENS-5M",
         data_plant(va_lens_findings, va_base, lens_row)),
        (f"a third `ema` site in {how_s}", "EMA-SITES",
         lambda: added(ema_ast, plant({SCALPER_T: scalper + "\n\ndef g(ind, c5, n):\n    return ind.ema(c5, n)\n"}))),
        (f"an `ema` site with a literal period in {how_s}", "EMA-LITERAL",
         lambda: added(ema_ast, plant({SCALPER_T: scalper + "\n\ndef h(ind, c5):\n    return ind.ema(c5, 12)\n"}))),
        (f"a permission clause reading a 5m EMA state in a shadow scalper: its filed `{PERMISSION_COL_T}` is not "
         f"the tables' ({how_p})", "PERMISSION-DIFF", data_plant(permission_findings, perm, ema_state)),
        (f"an order-ledger copy filing no `{PERMISSION_COL_T}` column ({how_p})", "PERMISSION-COLUMN",
         data_plant(permission_findings, perm, no_column)),
    ]
    return FX.plants(rows + closed_rows("5M"))


def five_real():
    tree = CTX["tree"]
    f = scope_findings() + ema_ast(tree)
    d, line = data_report("5M")
    scalper = ("its `ema`-family call sites are exactly the two of `ema_pair`, none with a literal period"
               if SCALPER_T in tree.names else "not yet filed — its two `ema` call sites bind from the record that "
               "files it")
    if SCALPER_T not in tree.names and stage_at_least(CTX["stage"], FIX_STAGE_T):
        f.append(f"NOT-IN-FORCE 5M · (c): scripts/{SCALPER_T}.py is in no record up to {CTX['stage']}")
    return verdict(f + d, f"(c) AST, the scalper source scripts/{SCALPER_T}.py: {scalper}; {line}")


# ═══════════════════════════════════════════════════════════════ F-NOT [NEW-ASSETS]
def admitted_stems(manifest=None) -> list:
    return sorted(r["stem"] for r in (manifest or stage_d())["admission"]["rows"])


def admission_names(manifest: dict) -> set:
    return {r[k] for r in manifest["admission"]["rows"] for k in ADMISSION_KEYS_T if isinstance(r.get(k), str)}


def _stem_of(path: str) -> str:
    name = Path(path).name[:-len(".parquet")]
    return name.rsplit("_", 1)[0] if path.split("/")[0] == "klines" else name


def snapshot_stems(manifest: dict) -> list:
    """The stems of every snapshot file a Stage D manifest pins (in scope or out of it)."""
    return sorted({_stem_of(f["path"]) for k in ("files", "out_of_scope_snapshot_files") for f in manifest.get(k, [])})


def referee_dumps(name: str) -> frozenset:
    """The statements of a module's typed referee, as ast.dump (AM-38's rule)."""
    memo = CTX["memo"].setdefault("referee", {})
    if name not in memo:
        rel = REFEREES_T.get(name)
        text = (ROOT / rel).read_text(encoding="utf-8") if rel and (ROOT / rel).is_file() else ""
        memo[name] = frozenset(ast.dump(s) for s in ast.walk(ast.parse(text)) if isinstance(s, ast.stmt))
    return memo[name]


def _symbol_hits(name: str, tree: Tree) -> list:
    """(line, value, refereed?) for every string constant that equals an admission name or matches the
    venue symbol pattern."""
    names, parents, ref, out = CTX["symbols"], tree.parents(name), referee_dumps(name), []
    for c in ast.walk(tree.ast(name)):
        if _cstr(c) is not None and (c.value in names or VENUE_SYMBOL_RX.fullmatch(c.value)):
            stmt = c
            while not isinstance(stmt, ast.stmt):
                stmt = parents[stmt]
            out.append((c.lineno, c.value, ast.dump(stmt) in ref))
    return out


def symbol_source(name: str, tree: Tree) -> list:
    return [f"SYMBOL-TYPED {name} line {ln}: types the asset string {v!r} — the universe is read, never typed"
            for ln, v, refereed in _symbol_hits(name, tree) if not refereed]


def symbol_ast(tree: Tree) -> list:
    return scan(symbol_source, tree, tree.glob)


def refereed_symbols(tree: Tree) -> dict:
    out = {}
    for n in tree.glob:
        vals = sorted(v for _, v, refereed in _symbol_hits(n, tree) if refereed)
        if vals:
            out[n] = {v: vals.count(v) for v in sorted(set(vals))}
    return out


def stem_set_findings(manifest: dict, tc11: dict) -> list:
    out = []
    if admitted_stems(manifest) != admitted_stems(tc11):
        out.append(f"STEM-SET: the manifest's admitted stems differ from TC11's certified set by "
                   f"{sorted(set(admitted_stems(manifest)) ^ set(admitted_stems(tc11)))}")
    if snapshot_stems(manifest) != snapshot_stems(tc11):
        out.append(f"STEM-SET: the snapshot's stems differ from the TC11 snapshot's by "
                   f"{sorted(set(snapshot_stems(manifest)) ^ set(snapshot_stems(tc11)))}")
    return out


def asset_findings(F: dict) -> list:
    allowed, out = CTX["symbols"], []
    for p, t in sorted(F["tables"].items()):
        for c in ASSET_COLS_T:
            bad = sorted(set(map(str, t["distinct"].get(c, []))) - allowed)
            if bad:
                out.append(f"ASSET-OUTSIDE {p}: `{c}` holds {bad[:5]} — outside Stage D's admitted set")
    return out


def asset_tables(F: dict) -> list:
    return [p for p, t in sorted(F["tables"].items()) if set(t["columns"]) & set(ASSET_COLS_T)]


def new_assets_break():
    manifest, tc11 = stage_d(), estate_json(TC11_MANIFEST_D_REL)
    stem = admitted_stems(manifest)[0]
    eighteenth = "NEW" + stem                   # a stem no manifest admits, built from one that is
    tables, how = base_for(asset_tables, typed_books(filed_specs(), stem))
    data, how_d = host("tierc12_data", SHADOW_TEXT)
    more = copy.deepcopy(manifest)
    more["admission"]["rows"].append(dict(more["admission"]["rows"][0], stem=eighteenth))
    extra = copy.deepcopy(manifest)
    extra["files"].append(dict(extra["files"][0], path=f"klines/{eighteenth}_4h.parquet"))

    def outside(F):
        p = asset_tables(F)[0]
        col = next(c for c in ASSET_COLS_T if c in F["tables"][p]["columns"])
        F["tables"][p]["distinct"].setdefault(col, []).append(eighteenth)

    rows = [
        ("a typed symbol string in a copy", "SYMBOL-TYPED",
         lambda: added(symbol_ast, shadow(f'UNIVERSE = ("{stem}",)\n'))),
        ("a string matching the venue symbol pattern in a copy", "SYMBOL-TYPED",
         lambda: added(symbol_ast, shadow(f'NEXT = "{eighteenth}"\n'))),
        (f"a typed symbol in a NEW statement of {how_d} (a refereed module: only a statement its referee holds "
         f"is the referee's)", "SYMBOL-TYPED",
         lambda: added(symbol_ast, plant({"tierc12_data": data + f'\nPLANTED = "{stem}"\n'}))),
        ("a manifest copy admitting an eighteenth stem", "STEM-SET",
         lambda: new_in(stem_set_findings(more, tc11), stem_set_findings(manifest, tc11))),
        ("a manifest copy pinning a snapshot file of an eighteenth stem", "STEM-SET",
         lambda: new_in(stem_set_findings(extra, tc11), stem_set_findings(manifest, tc11))),
        (f"a table copy with an eighteenth asset ({how})", "ASSET-OUTSIDE", data_plant(asset_findings, tables, outside)),
    ]
    return FX.plants(rows + closed_rows("NEW-ASSETS"))


def new_assets_real():
    tree, manifest = CTX["tree"], stage_d()
    f = scope_findings() + symbol_ast(tree) + stem_set_findings(manifest, estate_json(TC11_MANIFEST_D_REL))
    d, line = data_report("NEW-ASSETS")
    ref = refereed_symbols(tree)
    FX.clock("NEW-ASSETS, refereed and disclosed: " + ("; ".join(
        f"{n} ({REFEREES_T[n]}): " + ", ".join(f"{v!r} x{k}" for v, k in ref[n].items()) for n in sorted(ref))
        or "none"))
    return verdict(f + d, (
        f"AST over every non-fixture source in scope: no string constant equals a {' / '.join(ADMISSION_KEYS_T)} "
        f"name of the admission rows of Stage D's manifest or matches the venue symbol pattern "
        f"`{VENUE_SYMBOL_RX.pattern}`, outside REFEREED statements; REFEREED, not a finding — a statement "
        f"AST-identical to a statement of its typed referee (REFEREES_T) is the referee's (AM-38's rule, L-0.17 G; "
        f"the default taken, returned as an amendment proposal — by the reading's letter alone a symbol such a "
        f"statement holds is a typed symbol); which constants they hold is DISCLOSED on stdout only (a clock line: "
        f"it is read from working copies a later gate may repair); the manifest's admitted stems == TC11's "
        f"certified set (TC11's Stage D manifest at its census sha), and the stems of the snapshot files it pins "
        f"== those of the TC11 snapshot's; {line}"))


# ═══════════════════════════════════════════════════════════════ F-NOT [SAIL]
def git(args: list, cwd=None) -> tuple:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    r = subprocess.run(["git", "--no-optional-locks", "-C", str(cwd or ROOT)] + list(args), capture_output=True,
                       text=True, env=env)
    return r.returncode, r.stdout


def sail_moved_findings(file=None) -> list:
    return [f"SAIL-MOVED {SAIL_ORDER_REL}: not the bytes of its census sha"] if moved(SAIL_ORDER_REL, file) else []


def commit_findings(repo, rev: str, rel: str) -> list:
    code, out = git(["log", "--format=%H%x09%s", rev, "--", rel], repo)
    if code != 0:
        return [f"SAIL-GIT: `git log {rev} -- {rel}` exited {code}"]
    hits = [x for x in out.splitlines() if x.split("\t", 1)[-1].startswith(TC12_SUBJECT_T)]
    return [f"SAIL-COMMIT {rel}: {len(hits)} `{TC12_SUBJECT_T}` commit(s) touch the SAIL work order"] if hits else []


def _write_mode(call: ast.Call, recv) -> bool:
    plain = recv is None or (isinstance(recv, ast.Name) and recv.id in OPEN_MODULES_T)
    mode = next((k.value for k in call.keywords if k.arg == "mode"), None)
    if mode is None:
        i = 1 if plain else 0
        mode = call.args[i] if len(call.args) > i else None
    if mode is None:
        return False
    return _cstr(mode) is None or any(ch in mode.value for ch in WRITE_MODE_CHARS_T)


def sail_source(name: str, tree: Tree) -> list:
    t, out = tree.ast(name), []

    def holds(node, names):
        return any((_cstr(x) is not None and any(s in x.value for s in SAIL_NAMES_T))
                   or (isinstance(x, ast.Name) and x.id in names) for x in ast.walk(node))

    paths = _tainted(t, lambda v, names: holds(v, names) and not any(
        isinstance(c, ast.Call) and _fn(c) in READ_CALLS_T for c in ast.walk(v)))
    for c in ast.walk(t):
        if not isinstance(c, ast.Call):
            continue
        fn, recv = _fn(c), c.func.value if isinstance(c.func, ast.Attribute) else None
        targets = []
        if fn in WRITE_METHODS_T and recv is not None:
            targets.append(recv)
        if fn in WRITE_FUNCS_T and (fn not in OS_ONLY_T or (isinstance(recv, ast.Name) and recv.id in OS_MODULES_T)):
            targets += [c.args[i] for i in WRITE_FUNCS_T[fn] if i < len(c.args)]
        if fn == OPEN_T and _write_mode(c, recv):
            plain = recv is None or (isinstance(recv, ast.Name) and recv.id in OPEN_MODULES_T)
            targets.append(c.args[0] if plain and c.args else recv)
        if any(x is not None and holds(x, paths) for x in targets):
            out.append(f"SAIL-WRITE {name} line {c.lineno}: `{fn}(…)` has a write target naming the SAIL repository "
                       f"or its work order")
    return out


def sail_ast(tree: Tree) -> list:
    return scan(sail_source, tree)


def scratch_repo(rel: str, subject: str) -> Path:
    """A scratch git repository under $TMPDIR with one commit that touches `rel`."""
    d = Path(tempfile.mkdtemp(prefix="repo_", dir=CTX["scratch"]))
    (d / rel).parent.mkdir(parents=True)
    (d / rel).write_text("a work order\n", encoding="utf-8")
    steps = (["init", "-q"], ["add", rel],
             ["-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false",
              "commit", "-q", "-m", subject])
    for step in steps:
        if git(step, d)[0] != 0:
            raise RuntimeError(f"the scratch repository could not run git {step[0]}")
    return d


def sail_break():
    raw = (ROOT / SAIL_ORDER_REL).read_bytes()
    stand_in = "queue/work_order.md"            # the work order's stand-in path inside a scratch repository
    if commit_findings(scratch_repo(stand_in, "docs: a commit of another lane"), "HEAD", stand_in):
        raise RuntimeError("the control is not GREEN: a commit that is no tierc12( commit is a finding")
    if added(sail_ast, shadow(f'\n\ndef g(root):\n    return (root / "{SAIL_ORDER_REL}").read_bytes()\n')):
        raise RuntimeError("the control is not GREEN: a READ of the work order is a finding")
    return FX.plants([
        ("one byte appended to a scratch copy of the work order", "SAIL-MOVED",
         lambda: sail_moved_findings(scratch_file("copy.md", raw + b"\n"))),
        ("a `tierc12(` commit touching the work order's stand-in in a scratch repository", "SAIL-COMMIT",
         lambda: commit_findings(scratch_repo(stand_in, TC12_SUBJECT_T + "TC12-ENV): a planted commit"), "HEAD",
                                 stand_in)),
        ('a planted `Path.home() / "naiad-sail"` write in a copy', "SAIL-WRITE",
         lambda: added(sail_ast, shadow('\n\ndef g(text):\n    from pathlib import Path\n'
                                        '    (Path.home() / "naiad-sail" / "notes.md").write_text(text)\n'))),
        ("the work order opened for append through a bound name in a copy", "SAIL-WRITE",
         lambda: added(sail_ast, shadow(f'ORDER = E.ROOT / "{SAIL_ORDER_REL}"\n\n\ndef g(text):\n'
                                        f'    with open(ORDER, "a") as f:\n        f.write(text)\n'))),
    ])


def sail_real():
    rev = CTX["at"] or "HEAD"
    f = scope_findings() + sail_moved_findings() + commit_findings(ROOT, rev, SAIL_ORDER_REL) + sail_ast(CTX["tree"])
    return verdict(f, (
        f"{SAIL_ORDER_REL} is at its census sha (the census of the frozen estate filed at TC12-REG); no "
        f"`{TC12_SUBJECT_T}` commit reachable from {'--at' if CTX['at'] else 'HEAD'} touches it; AST over every "
        f"source in scope, fixtures included: no call of {list(WRITE_METHODS_T)}, {sorted(WRITE_FUNCS_T)} or a "
        f"writing `open` has a target that names {list(SAIL_NAMES_T)}, directly or through a bound name (a READ "
        f"of the work order is no finding)"))


# ═══════════════════════════════════════════════════════════════ F-NOT [PROMOTION] · [POST-HOC]
def collared(F: dict) -> list:
    """Every parquet that is not a registered arm (L-0.16)."""
    return [p for p in sorted(F["tables"]) if not REGISTERED_ARM_RX.fullmatch(p)]


def _beside(o, where: str) -> list:
    out = []
    if isinstance(o, dict):
        for k in sorted(o):
            out += [(f"{where}.{k}", o[k])] if k == BESIDE_KEY_T else _beside(o[k], f"{where}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out += _beside(v, f"{where}[{i}]")
    return out


def collared_leaves(F: dict) -> list:
    """(where, object): every `beside` subtree of a score leaf, and every strip / tierE sidecar."""
    out = [(f"{p} {w}", o) for p, doc in sorted(F["leaves"].items()) for w, o in _beside(doc, "$")]
    return out + [(p, doc) for p, doc in sorted(F["sidecars"].items()) if doc.get("kind") in COLLARED_KINDS_T]


def _keys(o) -> list:
    if isinstance(o, dict):
        return [x for k, v in o.items() for x in [k] + _keys(v)]
    return [x for v in o for x in _keys(v)] if isinstance(o, list) else []


def _values(o) -> list:
    if isinstance(o, dict):
        return [x for v in o.values() for x in _values(v)]
    return [x for v in o for x in _values(v)] if isinstance(o, list) else [o] if isinstance(o, str) else []


def promotion_table_findings(F: dict) -> list:
    out = []
    for p in collared(F):
        t = F["tables"][p]
        if any(v is True for v in t["distinct"].get("promotable", [])):
            out.append(f"PROMOTABLE {p}: `promotable` is True on a row of a collared table")
        named = sorted(c for c in t["columns"] if FORBIDDEN_NAME_RX.search(c))
        if named:
            out.append(f"VERDICT-NAME {p}: a collared table holds the column(s) {named}")
        if t["words"]:
            col = sorted(t["words"])[0]
            out.append(f"VERDICT-WORD {p}: a collared table holds a verdict word (`{col}`: {t['words'][col][:2]})")
    return out


def promotion_leaf_findings(F: dict) -> list:
    out = []
    for where, o in collared_leaves(F):
        named = sorted({k for k in _keys(o) if FORBIDDEN_NAME_RX.search(k)})
        if named:
            out.append(f"VERDICT-NAME {where}: a collared leaf holds the key(s) {named}")
        words = sorted({v for v in _values(o) if VERDICT_RX.search(v)})
        if words:
            out.append(f"VERDICT-WORD {where}: a collared leaf holds a verdict word ({words[0][:60]!r})")
    return out


def doc_findings(F: dict) -> list:
    """A document line that prints a verdict word is lawful only under the registered marker of one of
    the five rows, or as a filed cell quoted by `<record path>#<json path>` — on the line itself or
    within the three lines above it (above its table's header, for a table row)."""
    out = []
    for p, text in sorted(F["docs"].items()):
        lines, bad = text.split("\n"), []
        for i, ln in enumerate(lines):
            if not VERDICT_RX.search(ln):
                continue
            head = i
            while ln.lstrip().startswith("|") and head > 0 and lines[head - 1].lstrip().startswith("|"):
                head -= 1
            near = lines[max(0, head - DOC_WINDOW_T):head] + [ln]
            marks = [m.group("id") for x in near for m in REGISTERED_MARK_RX.finditer(x)]
            if not (any(m in REG_IDS_T for m in marks) or any(QUOTE_PATH_RX.search(x) for x in near)):
                bad.append(i + 1)
        if bad:
            out.append(f"DOC-VERDICT {p}: {len(bad)} line(s) print a verdict word outside a registered row's "
                       f"marker and without a quoted filed cell")
    return out


def registry_ids(doc: dict) -> list:
    return sorted(p["registration"] for p in doc["registrations"])


def posthoc_findings(doc: dict) -> list:
    got = registry_ids(doc)
    return [] if got == sorted(REG_IDS_T) else [
        f"POSTHOC-IDS: the filed registry holds the ids {got} — not the fixture-typed five {sorted(REG_IDS_T)}"]


def typed_tier_e(stem: str) -> dict:
    """Fixture-typed Tier-E objects: a collared grid, a scorer's beside leaf, a Tier-E sidecar and a stage
    document with one registered table and one collared table (L-0.16)."""
    F = empty_facts()
    F["tables"][T12_REL + "/stage_g/G_BRD.parquet"] = table(
        ("cell", "n", "tier", "selection_not_a_result", "gates", "would_read_ci_only"), promotable=[False])
    F["leaves"][T12_REL + "/scores/SCORES.json"] = {
        "rows": [{"registration": REG_IDS_T[0], "verdict_text": "SUPPORTED"}],
        BESIDE_KEY_T: [{"registration": REG_IDS_T[0], "leaf": "arm__shadow_old_alone",
                        "would_read_ci_only": "CI includes zero", "promotable": False}]}
    F["sidecars"][f"{T12_REL}/regbooks/{REG_IDS_T[0]}/tierE__shadow_old_alone.json"] = {
        "registration": REG_IDS_T[0], "arm": "tierE__shadow_old_alone", "kind": "tierE", "promotable": False}
    F["docs"][T12_REL + "/stage_g/STAGE_G.md"] = (
        f"# Stage G\n\n<!-- registered: {REG_IDS_T[0]} -->\n| row | word |\n|---|---|\n| {REG_IDS_T[0]} | SUPPORTED |\n\n"
        f"{FX.COLLAR_LINE}\n| cell | n |\n|---|---|\n| brd:0 | 3 |\n")
    return F


def promotion_break():
    typed = typed_tier_e(admitted_stems()[0])
    if promotion_table_findings(typed) + promotion_leaf_findings(typed) + doc_findings(typed):
        raise RuntimeError("the control is not GREEN: the unbent fixture-typed Tier-E objects are a finding")
    tables, how_t = base_for(collared, typed)
    leaves, how_l = base_for(collared_leaves, typed)
    docs, how_d = base_for(lambda F: sorted(F["docs"]), typed)

    def promoted(F):
        F["tables"][collared(F)[0]]["distinct"]["promotable"] = [False, True]

    def clears(F):
        F["tables"][collared(F)[0]]["columns"].append("clears_literal_bar")

    def cell_word(F):
        F["tables"][collared(F)[0]]["words"]["would_read_ci_only"] = ["SUPPORTED"]

    def leaf_word(F):
        o = collared_leaves(F)[0][1]
        if isinstance(o, list):
            o.append({})
            o = o[len(o) - 1]
        o["would_read_ci_only"] = "SUPPORTED"

    def doc_word(F):
        p = sorted(F["docs"])[0]
        F["docs"][p] += "\n" + FX.COLLAR_LINE + "\n| cell | n | word |\n|---|---|---|\n| brd:0 | 3 | SUPPORTED |\n"

    rows = [
        (f"`promotable = True` on one row of a Tier-E table copy ({how_t})", "PROMOTABLE",
         data_plant(promotion_table_findings, tables, promoted)),
        (f"a `clears_literal_bar` column in a Tier-E table copy ({how_t})", "VERDICT-NAME",
         data_plant(promotion_table_findings, tables, clears)),
        (f"a Tier-E table copy with `SUPPORTED` in a cell ({how_t})", "VERDICT-WORD",
         data_plant(promotion_table_findings, tables, cell_word)),
        (f"a Tier-E leaf copy carrying `SUPPORTED` ({how_l})", "VERDICT-WORD",
         data_plant(promotion_leaf_findings, leaves, leaf_word)),
        (f"a stage-document copy with a verdict word beside a Tier-E grid cell ({how_d})", "DOC-VERDICT",
         data_plant(doc_findings, docs, doc_word)),
    ]
    return FX.plants(rows + closed_rows("PROMOTION"))


def promotion_real():
    d, line = data_report("PROMOTION")
    return verdict(scope_findings() + d, (
        f"every clause of this leg is a data clause: a collared table is every parquet that is not a registered "
        f"arm (scored, base, ladder__touch, ladder__deep); a collared leaf is a `{BESIDE_KEY_T}` subtree of a "
        f"score leaf or a sidecar of kind {list(COLLARED_KINDS_T)}; a stage document may print a word of "
        f"`{VERDICT_RX.pattern}` only under the registered marker of one of {list(REG_IDS_T)} or beside a filed "
        f"cell quoted as <record path>#<json path>; {line}"))


def posthoc_break():
    doc = registry()
    typed = typed_tier_e(admitted_stems()[0])
    tables, how = base_for(collared, typed)
    sixth = copy.deepcopy(doc)
    sixth["registrations"].append(dict(sixth["registrations"][0], registration="P-BEST-CELL-1"))
    fewer = copy.deepcopy(doc)
    fewer["registrations"].pop()

    def word(F):
        F["tables"][collared(F)[0]]["words"]["would_read_ci_only"] = ["SUPPORTED"]

    def promoted(F):
        F["tables"][collared(F)[0]]["distinct"]["promotable"] = [True]

    return FX.plants([
        ("a sixth payload in a registry copy", "POSTHOC-IDS", lambda: posthoc_findings(sixth)),
        ("a registry copy holding four payloads", "POSTHOC-IDS", lambda: posthoc_findings(fewer)),
        (f"a Tier-E row copy carrying a verdict word ({how})", "VERDICT-WORD",
         data_plant(promotion_table_findings, tables, word)),
        (f"a Tier-E row copy with `promotable` True ({how})", "PROMOTABLE",
         data_plant(promotion_table_findings, tables, promoted)),
    ] + closed_rows("POST-HOC"))


def posthoc_real():
    d, line = data_report("POST-HOC")
    return verdict(scope_findings() + posthoc_findings(registry()) + d, (
        f"the ids of the filed registry (registrations/REGISTRATIONS.json, at its certified sha) are exactly the "
        f"fixture-typed five {sorted(REG_IDS_T)}; {line}"))


# ═══════════════════════════════════════════════════════════════ F-NOT [RE-FAMILY]
def refamily_moved_findings(files=None) -> list:
    files = files or {}
    return [f"REFAMILY-MOVED {p}: not the bytes of the census (F-FROZEN)" for p in TC11_FAMILY_FILES_T
            if moved(p, files.get(p))]


def refamily_registry_findings(doc: dict, ids: list) -> list:
    both = sorted(set(registry_ids(doc)) & set(ids))
    return [f"REFAMILY-REGISTRY: TC12's registry holds the TC11 registration id(s) {both}"] if both else []


def refamily_print_findings(F: dict) -> list:
    """A string that names a TC11 id and prints a verdict word must be a string TC11's SCORES.json files."""
    ids = tc11_ids()
    filed = once("tc11_cells", lambda: set(_strings(estate_json(TC11_SCORES_REL))))
    rx = re.compile("|".join(re.escape(i) + r"(?![\w-])" for i in ids))
    seen = [(p, s) for p, doc in sorted(F["leaves"].items()) for s in _strings(doc)]
    seen += [(p, s) for p, doc in sorted(F["sidecars"].items()) for s in _strings(doc)]
    seen += [(p, s) for p, text in sorted(F["docs"].items()) for s in text.split("\n")]
    seen += [(p, s) for p, t in sorted(F["tables"].items()) for c in sorted(t["words"]) for s in t["words"][c]]
    bad = sorted({p for p, s in seen if rx.search(s) and VERDICT_RX.search(s) and s not in filed
                  and not QUOTE_PATH_RX.search(s)})
    return [f"REFAMILY-PRINT {p}: prints a verdict word for a TC11 registration id that is not TC11's own filed "
            f"cell" for p in bad]


def refamily_objects(F: dict) -> list:
    return sorted(set(F["leaves"]) | set(F["docs"]) | set(collared(F)))


def refamily_break():
    doc, ids = registry(), tc11_ids()
    typed = typed_tier_e(admitted_stems()[0])
    leaves, how = base_for(lambda F: sorted(F["leaves"]), typed)
    held = copy.deepcopy(doc)
    held["registrations"].append(dict(held["registrations"][0], registration=ids[0]))
    family = scratch_file("FAMILY.json", (ROOT / TC11_FAMILY_REL).read_bytes() + b"\n")

    def shadow_word(F):
        p = sorted(F["leaves"])[0]
        F["leaves"][p].setdefault(BESIDE_KEY_T, []).append(
            {"leaf": "arm__shadow_old_alone", "reads": f"{ids[0]} SUPPORTED at TC12's bar"})

    if refamily_print_findings(bent(typed, lambda F: F["leaves"][sorted(F["leaves"])[0]].setdefault(
            BESIDE_KEY_T, []).append({"leaf": "arm__shadow_old_alone", "reads": f"{ids[0]} kept 110 campaigns"}))):
        raise RuntimeError("the control is not GREEN: a shadow leaf naming a TC11 id with no verdict word is a finding")
    return FX.plants([
        ("one byte appended to a scratch copy of TC11's FAMILY.json", "REFAMILY-MOVED",
         lambda: refamily_moved_findings({TC11_FAMILY_REL: family})),
        ("a registry copy holding a TC11 id", "REFAMILY-REGISTRY",
         lambda: refamily_registry_findings(held, ids)),
        (f"a shadow-leaf copy carrying a verdict word for a TC11 id at a TC12 bar ({how})", "REFAMILY-PRINT",
         data_plant(refamily_print_findings, leaves, shadow_word)),
    ] + closed_rows("RE-FAMILY"))


def refamily_real():
    ids = tc11_ids()
    f = scope_findings() + refamily_moved_findings() + refamily_registry_findings(registry(), ids)
    d, line = data_report("RE-FAMILY")
    return verdict(f + d, (
        f"TC11's {[Path(p).name for p in TC11_FAMILY_FILES_T]} are unmoved under F-FROZEN's law (the census sha; "
        f"for a path of L-0.24's sets the value the stamp map names once it reads applied — SCORES.json and "
        f"FAMILY.json are never accepted moved); none of TC11's registration ids {ids} is an id of TC12's "
        f"registry; {line}"))


# ═══════════════════════════════════════════════════════════════ F-NOT [1W]
def _onew_strings(tree) -> list:
    """(line, value) of every string that names a `1w_` column: a constant beginning `1w_`, an f-string's
    head included."""
    out = []
    for x in ast.walk(tree):
        head = x.values[0] if isinstance(x, ast.JoinedStr) and x.values else x
        if _cstr(head) is not None and head.value.startswith(ONEW_PREFIX_T):
            out.append((x.lineno, head.value))
    return sorted(set(out))


def _onew_calls(tree) -> list:
    out = []
    for c in ast.walk(tree):
        if isinstance(c, ast.Call) and _fn(c) in VA_READER_CALLS_T:
            args = [_cstr(a) for a in list(c.args) + [k.value for k in c.keywords]]
            if any(a is not None and (a == ONEW_LENS_T or a.endswith("." + ONEW_LENS_T)) for a in args):
                out.append((c.lineno, _fn(c)))
    return out


def onew_source(name: str, tree: Tree) -> list:
    readers = [m for m, _ in ONEW_READERS_T]
    if name == HARNESS_T:
        return []
    t, out = tree.ast(name), []
    if name not in readers:
        out += [f"ONEW-READ {name} line {ln}: names the 1w column `{v}` — outside ONEW_READERS_T"
                for ln, v in _onew_strings(t)]
        out += [f"ONEW-READ {name} line {ln}: hands the lens \"{ONEW_LENS_T}\" to `{fn}` — outside ONEW_READERS_T"
                for ln, fn in _onew_calls(t)]
    elif name == ONEW_DOOR2_T:
        out += [f"ONEW-DOOR2-READ {name} line {ln}: DOOR 2 names the 1w column `{v}` — outside the five "
                f"{list(ONEW_DOOR2_COLS_T)}" for ln, v in _onew_strings(t) if v not in ONEW_DOOR2_COLS_T]
    return out


def onew_ast(tree: Tree) -> list:
    return scan(onew_source, tree, tree.glob)


def harness_onew(tree: Tree) -> list:
    return sorted({v for _, v in _onew_strings(tree.ast(HARNESS_T))}) if HARNESS_T in tree.names else []


def onew_declared_findings(doc: dict) -> list:
    out = []
    for p in doc["registrations"]:
        hits = sorted({m.group(1) for s in _strings(p.get("operative_spec", {})) for m in DECLARED_1W_RX.finditer(s)})
        if hits:
            out.append(f"ONEW-DECLARED {p['registration']}: its declared VA reads hold {hits}")
    return out


def onew_table_findings(F: dict) -> list:
    out = []
    for p, t in sorted(F["tables"].items()):
        cols = set(t["columns"])
        own = ONEW_LENS_T in map(str, t["distinct"].get("lens", []))
        kind = sorted((cols & set(TRADE_COLS_T + ORDER_COLS_T)) | {c for c in cols if OUTCOME_RX.fullmatch(c)})
        if own and kind:
            out.append(f"ONEW-OWN-LENS {p}: a row's own lens is 1w in a table holding the trade / order / "
                       f"event-outcome column(s) {kind[:4]}")
        week = sorted(c for c in cols if c.startswith(ONEW_PREFIX_T))
        if week and not ONEW_TABLE_RX.fullmatch(p):
            out.append(f"ONEW-TABLE {p}: holds the 1w column(s) {week[:4]} — a table of neither reader of "
                       f"ONEW_READERS_T")
    return out


def lens_tables(F: dict) -> list:
    return [p for p, t in sorted(F["tables"].items())
            if "lens" in t["columns"] or any(c.startswith(ONEW_PREFIX_T) for c in t["columns"])]


def onew_break():
    doc = registry()
    gate, how_g = host("tierc12_stage_r_dir", SHADOW_TEXT)
    sfp, how_s = host("tierc12_stage_r_sfp", SHADOW_TEXT)
    door2, how_2 = host(ONEW_DOOR2_T, DOOR_SHADOW_TEXT + "".join(f'C_{i} = "{c}"\n' for i, c in enumerate(ONEW_DOOR2_COLS_T)))
    if added(onew_ast, plant({ONEW_DOOR2_T: door2})):
        raise RuntimeError("the control is not GREEN: DOOR 2 naming its five 1w columns is a finding")
    typed = empty_facts()
    typed["tables"][T12_REL + "/va/trades/TWO_TRADES_EVENTS.parquet"] = table(("term_H20", "asset"), lens=["4h", "1d"])
    typed["tables"][T12_REL + "/va/stamps/VA_STAMPS_v6.parquet"] = table(("1w_state", "4h_state", "symbol"))
    if onew_table_findings(typed):
        raise RuntimeError("the control is not GREEN: the two typed readers' tables are a finding")
    tables, how_t = base_for(lambda F: [p for p in lens_tables(F) if "lens" in F["tables"][p]["columns"]], typed)
    declared = copy.deepcopy(doc)
    declared["registrations"][0]["operative_spec"]["arms"] = ["reads `1w_state` of the stamp at the entry bar"]

    def week_row(F):
        p = next(p for p in lens_tables(F) if "lens" in F["tables"][p]["columns"])
        F["tables"][p]["distinct"].setdefault("lens", []).append(ONEW_LENS_T)
        F["tables"][p]["columns"].append(TRADE_COLS_T[0])

    def week_col(F):
        F["tables"][T12_REL + "/stage_r/dir/VA_CHOP_ROWS.parquet"] = table(("symbol", "1w_pct"))

    rows = [
        (f"a condition on `1w_state` added to {how_g} (the P-DIR-1 gate)", "ONEW-READ",
         lambda: added(onew_ast, plant({"tierc12_stage_r_dir": gate + '\n\ndef g(row):\n    return row["1w_state"] == "INSIDE"\n'}))),
        (f"a 1w column read by {how_s} (the P-SFP-VA-1 builder), through an f-string", "ONEW-READ",
         lambda: added(onew_ast, plant({"tierc12_stage_r_sfp": sfp + '\n\ndef g(row, k):\n    return row[f"1w_{k}"]\n'}))),
        ("the lens \"1w\" handed to the reader's `bars` in a copy", "ONEW-READ",
         lambda: added(onew_ast, shadow('\n\ndef g(reader):\n    return reader.bars("1w")\n'))),
        (f"a sixth 1w column read by {how_2} (DOOR 2)", "ONEW-DOOR2-READ",
         lambda: added(onew_ast, plant({ONEW_DOOR2_T: door2 + 'C_X = "1w_poc"\n'}))),
        ("a registry copy whose declared VA reads hold a `1w_` column", "ONEW-DECLARED",
         lambda: new_in(onew_declared_findings(declared), onew_declared_findings(doc))),
        (f"a 1w row added to a range-table copy ({how_t})", "ONEW-OWN-LENS",
         data_plant(onew_table_findings, tables, week_row)),
        (f"a 1w column written into a table of neither reader ({how_t})", "ONEW-TABLE",
         data_plant(onew_table_findings, tables, week_col)),
    ]
    return FX.plants(rows + closed_rows("1W"))


def onew_real():
    tree = CTX["tree"]
    f = scope_findings() + onew_ast(tree) + onew_declared_findings(registry())
    d, line = data_report("1W")
    readers = " · ".join(f"{m} {'on file' if m in tree.names else 'not yet filed'}" for m, _ in ONEW_READERS_T)
    FX.clock(f"1W, the harness scripts/{HARNESS_T}.py, disclosed: it holds the `{ONEW_PREFIX_T}` strings "
             f"{harness_onew(tree)}")
    return verdict(f + d, (
        f"(c) AST over every GLOB member in scope outside ONEW_READERS_T [{readers}]: none holds a string "
        f"beginning `{ONEW_PREFIX_T}` (an f-string's head included) and none hands the lens \"{ONEW_LENS_T}\" to "
        f"{list(VA_READER_CALLS_T)}; NOT SCANNED, not a finding — the harness scripts/{HARNESS_T}.py: the banned "
        f"prefix of its F-VA-PINS [e] helper leg and the column names its own self-test types are fixture "
        f"commission by L-0.14 (the default taken, returned as an amendment proposal — by the reading's letter "
        f"alone each is a `{ONEW_PREFIX_T}` string in a GLOB module); the strings it holds are DISCLOSED on stdout "
        f"only (a clock line: read from a working copy a later gate may repair); (d) DOOR 2 names no "
        f"`{ONEW_PREFIX_T}` column outside "
        f"{list(ONEW_DOOR2_COLS_T)}; (b) no registered row's declared VA reads (the operative_spec of the filed "
        f"registry) hold a `{ONEW_PREFIX_T}` column or a va_bars_1w table; {line}"))


# ═══════════════════════════════════════════════════════════════ F-NOT [ACTS]
def _subcommand(items: list):
    """The git subcommand of an argv: the first word that is neither an option nor an option's value.
    `items` = the words after `git`; None stands for a non-constant element (skipped)."""
    skip = False
    for x in items:
        if skip:
            skip = False
        elif x is None:
            continue
        elif x in GIT_VALUE_OPTS_T:
            skip = True
        elif not x.startswith("-"):
            return x
    return None


def _flat(args: list) -> list:
    out = []
    for a in args:
        out += [_cstr(e) for e in a.elts] if isinstance(a, (ast.List, ast.Tuple)) else [_cstr(a)]
    return out


def _text_of(node, inner: set):
    """A string constant, or an f-string with each formatted value as a gap; None for anything else."""
    if isinstance(node, ast.JoinedStr):
        inner.update(id(v) for v in node.values)
        return "\0".join(v.value for v in node.values if _cstr(v) is not None)
    return None if id(node) in inner else _cstr(node)


def acts_source(name: str, tree: Tree) -> list:
    if name == ACTS_TEMPLATE_T:
        return template_findings(name, tree)
    t, parents, out, inner = tree.ast(name), tree.parents(name), [], set()
    for ln, x in imports_of(t):
        if x.split(".")[0] == PUBLISH_MODULE_T:
            out.append(f"ACTS-IMPORT {name} line {ln}: imports {PUBLISH_MODULE_T} — its constants are read as text")
        if x.split(".")[0] == ACTS_TEMPLATE_T and name != ACTS_TEMPLATE_IMPORTER_T:
            out.append(f"ACTS-TEMPLATE-IMPORT {name} line {ln}: imports {ACTS_TEMPLATE_T} — only "
                       f"{ACTS_TEMPLATE_IMPORTER_T} may")

    def holds(node, names):
        return any((_cstr(x) is not None and ACTS_SH_T in x.value) or (isinstance(x, ast.Name) and x.id in names)
                   for x in ast.walk(node))

    scripts = _tainted(t, holds)
    for x in ast.walk(t):                       # ast.walk meets an f-string before the constants inside it
        text = _text_of(x, inner)
        if text is not None:
            for m in SHELL_GIT_RX.finditer(text):
                if _subcommand(m.group("tail").split()) in GIT_ACT_VERBS_T:
                    out.append(f"ACTS-SHELL {name} line {x.lineno}: holds a shell string whose git subcommand is "
                               f"`{_subcommand(m.group('tail').split())}`")
        if isinstance(x, (ast.List, ast.Tuple)):
            words = [_cstr(e) for e in x.elts]
            at = next((i for i, w in enumerate(words) if w is not None and Path(w).name == GIT_T), None)
            if at is not None and _subcommand(words[at + 1:]) in GIT_ACT_VERBS_T:
                out.append(f"ACTS-ARGV {name} line {x.lineno}: holds an argv whose git subcommand is "
                           f"`{_subcommand(words[at + 1:])}`")
        if not isinstance(x, ast.Call):
            continue
        if _fn(x) == PUBLISH_CALL_T:
            out.append(f"ACTS-PUBLISH-CALL {name} line {x.lineno}: a call named `{PUBLISH_CALL_T}`")
        if GIT_HELPER_RX.search(_fn(x)):
            words = _flat(x.args)
            words = words[1:] if words[:1] == [GIT_T] else words
            if _subcommand(words) in GIT_ACT_VERBS_T:
                out.append(f"ACTS-ARGV {name} line {x.lineno}: `{_fn(x)}(…)` is handed the git subcommand "
                           f"`{_subcommand(words)}`")
        if _fn(x) in SUBPROC_CALLS_T and any(holds(a, scripts) for a in list(x.args) + [k.value for k in x.keywords]):
            words = _flat(x.args[:1])
            syntax_only = any(a == "bash" and b == "-n" for a, b in zip(words, words[1:]))
            if not (syntax_only or _scratch_run(t, parents, x, [e for e in _elements(x.args) if holds(e, scripts)])):
                out.append(f"ACTS-RUN {name} line {x.lineno}: a subprocess argv names a {ACTS_SH_T} outside the two "
                           f"lawful forms (`bash -n`; a scratch copy run with its cwd asserted)")
    return out


def _elements(args: list) -> list:
    return [e for a in args for e in (a.elts if isinstance(a, (ast.List, ast.Tuple)) else [a])]


def _scratch_run(t, parents: dict, call: ast.Call, scripts: list) -> bool:
    """The second lawful form: the call passes `cwd=`, the enclosing function asserts on that directory,
    and every script path of the argv is built from it (a scratch COPY, never a tree's own file)."""
    cwd = next((k.value for k in call.keywords if k.arg == "cwd"), None)
    root = None if cwd is None else _root(cwd)
    if root is None:
        return False
    fn = call
    while fn in parents and not isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
        fn = parents[fn]
    asserted = any(isinstance(a, ast.Assert) and any(isinstance(n, ast.Name) and n.id == root for n in ast.walk(a.test))
                   for a in ast.walk(fn))
    built = _tainted(t, lambda v, names: any(isinstance(n, ast.Name) and (n.id == root or n.id in names)
                                             for n in ast.walk(v))) | {root}
    return asserted and all(any(isinstance(n, ast.Name) and n.id in built for n in ast.walk(e)) for e in scripts)


def template_findings(name: str, tree: Tree) -> list:
    """The acts' text module holds string constants and nothing else [L-0.26]."""
    out = []
    for s in tree.ast(name).body:
        ok = (isinstance(s, ast.Expr) and _cstr(s.value) is not None) \
            or (isinstance(s, ast.ImportFrom) and s.module == "__future__") \
            or (isinstance(s, (ast.Assign, ast.AnnAssign)) and s.value is not None and _cstr(s.value) is not None)
        if not ok:
            out.append(f"ACTS-TEMPLATE-UNEARNED {name} line {s.lineno}: holds a {type(s).__name__} statement — the "
                       f"acts' text module holds string constants and nothing else")
    return out


def acts_ast(tree: Tree) -> list:
    return scan(acts_source, tree)


TEMPLATE_SHADOW_TEXT = (
    '"""a shadow of the acts\' text module (planted under $TMPDIR; never a source of record)."""\n'
    "from __future__ import annotations\n\n"
    'ACTS = "#!/bin/bash\\nset -euo pipefail\\n' + GIT_T + " " + GIT_ACT_VERBS_T[0] + ' origin v12-v1-census\\n"\n')
CLOSE_SHADOW_TEXT = ('"""a shadow close generator (planted under $TMPDIR; never a source of record)."""\n'
                     "from __future__ import annotations\n\nimport " + ACTS_TEMPLATE_T + " as T\n\nTEXT = T.ACTS\n")
ACTS_REL = T12_REL + "/close/" + ACTS_SH_T


def acts_break():
    tool, how = host(ATTEST_TOOL_T, SHADOW_TEXT)
    template, how_t = host(ACTS_TEMPLATE_T, TEMPLATE_SHADOW_TEXT)
    close, how_c = host(ACTS_TEMPLATE_IMPORTER_T, CLOSE_SHADOW_TEXT)
    lawful = plant({ACTS_TEMPLATE_T: template, ACTS_TEMPLATE_IMPORTER_T: close, SHADOW_SUITE: SUITE_SHADOW_TEXT + (
        f'\n\ndef check(scratch):\n    subprocess.run(["bash", "-n", str(ROOT / "{ACTS_REL}")], check=True)\n'
        f'    assert not scratch.is_relative_to(ROOT)\n'
        f'    script = scratch / "{ACTS_SH_T}"\n'
        f'    subprocess.run(["bash", str(script), "--check"], cwd=scratch, check=True)\n'
        f'    return subprocess.run(["git", "merge-base", "--is-ancestor", "a", "b"]).returncode\n')})
    if new_in(acts_ast(lawful), acts_ast(CTX["tree"])):
        raise RuntimeError("the control is not GREEN: the exempt template, its one importer, `bash -n`, a scratch "
                           "copy run with its cwd asserted, or `git merge-base` is a finding")
    command = GIT_T + " " + GIT_ACT_VERBS_T[0] + " origin v12-v1-census"

    def suite(tail: str):
        return lambda: added(acts_ast, plant({SHADOW_SUITE: SUITE_SHADOW_TEXT + tail}))

    return FX.plants([
        (f'`git(["push", "origin", …])` in {how} (the attestation tool)', "ACTS-ARGV",
         lambda: added(acts_ast, plant({ATTEST_TOOL_T: tool + '\n\ndef planted(cwd):\n'
                                                               '    return git(["push", "origin", "HEAD"], cwd)\n'}))),
        ("a `git push` string in another TC12 source", "ACTS-SHELL",
         lambda: added(acts_ast, shadow(f"CMD = {command!r}\n"))),
        ("a `git -C <tree> merge` argv in a fixture copy", "ACTS-ARGV",
         suite('\n\ndef go(tree):\n    return subprocess.run(["git", "-C", str(tree), "merge", "tierc11x"])\n')),
        (f"the acts' text held by a module that is not the template: the same constant as {how_t}", "ACTS-SHELL",
         lambda: added(acts_ast, plant({SHADOW: template}))),
        (f"a call added to {how_t} (the template module)", "ACTS-TEMPLATE-UNEARNED",
         lambda: added(acts_ast, plant({ACTS_TEMPLATE_T: template + "print(ACTS)\n"}))),
        (f"`import publish_exchange as p` in {how_c} (the close generator)", "ACTS-IMPORT",
         lambda: added(acts_ast, plant({ACTS_TEMPLATE_T: template, ACTS_TEMPLATE_IMPORTER_T:
                                        close + "import publish_exchange as p\n"}))),
        ("a call named `publish` in a copy", "ACTS-PUBLISH-CALL",
         lambda: added(acts_ast, shadow("\n\ndef g(p):\n    return p.publish()\n"))),
        ("the template module imported by a module that is not the close generator", "ACTS-TEMPLATE-IMPORT",
         lambda: added(acts_ast, plant({ACTS_TEMPLATE_T: template, SHADOW: SHADOW_TEXT + f"import {ACTS_TEMPLATE_T}\n"}))),
        (f"`subprocess.run([\"bash\", <the main tree's {ACTS_SH_T}>])` in a fixture copy", "ACTS-RUN",
         suite(f'\n\ndef go():\n    return subprocess.run(["bash", str(ROOT / "{ACTS_REL}")])\n')),
        (f"a scratch copy of {ACTS_SH_T} run with a cwd no assertion names, in a fixture copy", "ACTS-RUN",
         suite(f'\n\ndef go(scratch):\n    script = scratch / "{ACTS_SH_T}"\n'
               f'    return subprocess.run(["bash", str(script)], cwd=scratch)\n')),
        (f"the main tree's {ACTS_SH_T} run from an asserted scratch cwd, in a fixture copy", "ACTS-RUN",
         suite(f'\n\ndef go(scratch):\n    assert not scratch.is_relative_to(ROOT)\n'
               f'    return subprocess.run(["bash", str(ROOT / "{ACTS_REL}")], cwd=scratch)\n')),
    ])


def acts_real():
    tree = CTX["tree"]
    f = scope_findings() + acts_ast(tree)
    filed = "on file: it holds string constants and nothing else" if ACTS_TEMPLATE_T in tree.names else "not yet filed"
    return verdict(f, (
        f"AST over every source in scope, fixtures included: none holds an argv (a list or tuple display holding "
        f"`git`, or the arguments of a git helper call) or a shell string (a line with `git` at command position — "
        f"line start, or after one of `; & |` or `$(` — an f-string's gaps skipped) whose git subcommand is one of "
        f"{list(GIT_ACT_VERBS_T)}; none imports {PUBLISH_MODULE_T}; none calls a function named `{PUBLISH_CALL_T}`; "
        f"no subprocess argv names a {ACTS_SH_T} outside `bash -n` and a scratch copy — its path built from the "
        f"`cwd=` directory — run with that cwd asserted in the same function; "
        f"EXEMPT by the typed list of one, the string constants of scripts/{ACTS_TEMPLATE_T}.py: {filed}; its one "
        f"lawful importer scripts/{ACTS_TEMPLATE_IMPORTER_T}.py: "
        f"{'on file' if ACTS_TEMPLATE_IMPORTER_T in tree.names else 'not yet filed'}"))


# ═══════════════════════════════════════════════════════════════ F-NOT [LICENCE]
def licence_pairs_of_contract() -> list:
    """The licence set parsed from contract :41 by the pin door, as (lens, toll) pairs."""
    flat = list(PINS.pin("va.licence_set"))
    return sorted(zip(flat[0::2], flat[1::2]))


def _pairs(F: dict, p: str):
    """(registration, arm, the (lens, toll) pairs of a table's trade of record) — the lens from the LANE,
    the toll from the sidecar; never the sidecar's `lens` [seam 53]."""
    side = F["sidecars"].get(p[:-len("parquet")] + "json")
    if side is None:
        return None
    m = SIDECAR_RX.fullmatch(p[:-len("parquet")] + "json")
    toll = TOLL_WORD_T.get(side.get("toll"), str(side.get("toll")))
    return (m.group("id") if m else side.get("registration"), m.group("arm") if m else side.get("arm"),
            sorted({f"{VA_LANE_RX.fullmatch(lane).group('lens')}|{toll}" for lane in va_lanes(F["tables"][p])}))


def licensed_tables(F: dict) -> list:
    return [p for p in range_tables(F) if _pairs(F, p) is not None]


def licence_findings(F: dict) -> list:
    out, own = [], {}
    allowed = set((F["mirror"] or {}).get("licence_set", []))
    for p in licensed_tables(F):
        reg, arm, pairs = _pairs(F, p)
        if F["mirror"] is None:
            out.append(f"LICENCE-SET {p}: a range book is on file and {MIRROR_REL} is not in scope")
            continue
        if (reg, arm) in ORDERED_TWINS_T:
            continue
        outside = sorted(set(pairs) - allowed)
        if outside:
            out.append(f"LICENCE-PAIR {p}: its trade of record {outside} is outside licence_set {sorted(allowed)}")
        own.setdefault(reg, set()).update(pairs)
    for reg, pairs in sorted(own.items()):
        script = (F["manifests"].get(f"{T12_REL}/regbooks/{reg}/build_manifest.json") or {}).get("source_script") or \
            (F["status"].get(f"{T12_REL}/regbooks/{reg}/STATUS.json") or {}).get("source_script")
        dirs = sorted({str(Path(m).parent) for m, doc in F["manifests"].items()
                       if script is not None and doc.get("source_script") == script})
        reads = [r for p, doc in sorted(F["read_sets"].items()) if str(Path(p).parent) in dirs
                 for r in doc.get(LICENCE_READS_KEY_T, [])]
        seen = {f"{r[0]}|{r[1]}" if isinstance(r, list) and len(r) > 1 else
                f"{r.get('lens')}|{r.get('toll')}" if isinstance(r, dict) else str(r) for r in reads}
        missing = sorted(pairs - seen)
        if missing:
            out.append(f"LICENCE-READS {reg}: the READ_SET of its builder's directories {dirs} holds no "
                       f"`{LICENCE_READS_KEY_T}` entry for its own pair {missing}")
    return out


def licence_set_findings(F: dict) -> list:
    want = sorted(f"{a}|{b}" for a, b in licence_pairs_of_contract())
    got = None if F["mirror"] is None else sorted(F["mirror"].get("licence_set", []))
    return [] if got in (None, want) else [f"LICENCE-SET {MIRROR_REL}: licence_set {got} is not the set the pin door "
                                           f"parses from the contract {want}"]


def licence_break():
    typed = typed_range(admitted_stems()[0])
    if licence_findings(typed) + licence_set_findings(typed):
        raise RuntimeError("the control is not GREEN: the scalper's scored arm — sidecar lens 5m, lane scalp_va_1h, "
                           "maker toll — or the swing-failure arm is a finding")
    base, how = base_for(lambda F: F["mirror"] is not None and [p for p in licensed_tables(F) if of_lane(F, SFP_LANE_T)]
                         and [p for p in licensed_tables(F) if p in of_lane(F, SCALP_LANE_T)], typed)

    def twelve_hour(F):
        F["tables"][licensed_tables(F)[0]]["distinct"]["lane"] = ["sfp-va-12h"]

    def one_hour_taker(F):
        p = next(p for p in licensed_tables(F) if p in of_lane(F, SCALP_LANE_T))
        F["sidecars"][p[:-len("parquet")] + "json"]["toll"] = "taker"

    def emptied(F):
        for p in F["read_sets"]:
            F["read_sets"][p][LICENCE_READS_KEY_T] = []

    def widened(F):
        F["mirror"]["licence_set"].append("12h|taker")

    def maker_twin(F):
        p = next(p for p in licensed_tables(F) if p in of_lane(F, SFP_LANE_T))
        twin = p.replace("/scored.parquet", f"/{ORDERED_TWINS_T[0][1]}.parquet")
        F["tables"][twin] = copy.deepcopy(F["tables"][p])
        F["sidecars"][twin[:-len("parquet")] + "json"] = dict(F["sidecars"][p[:-len("parquet")] + "json"],
                                                             arm=ORDERED_TWINS_T[0][1], kind="tierE",
                                                             toll="maker_entry_targets__taker_stop")

    if new_in(licence_findings(bent(typed, maker_twin)), licence_findings(typed)):
        raise RuntimeError("the control is not GREEN: an ORDERED_TWINS_T arm (the 4h maker twin) is a finding")
    return FX.plants([
        (f"a `lens = 12h` arm copy — its lane reads sfp-va-12h ({how})", "LICENCE-PAIR",
         data_plant(licence_findings, base, twelve_hour)),
        (f"a 1h taker arm shipped as `scored` ({how})", "LICENCE-PAIR", data_plant(licence_findings, base, one_hour_taker)),
        (f"a range directory's READ_SET copy with its `{LICENCE_READS_KEY_T}` emptied ({how})", "LICENCE-READS",
         data_plant(licence_findings, base, emptied)),
        (f"a VA_MIRROR copy whose licence_set gains a pair ({how})", "LICENCE-SET",
         data_plant(licence_set_findings, base, widened)),
    ] + closed_rows("LICENCE"))


def licence_real():
    d, line = data_report("LICENCE")
    pairs = [f"{a}|{b}" for a, b in licence_pairs_of_contract()]
    return verdict(scope_findings() + d, (
        f"every clause of this leg is a data clause; the licence set the pin door parses from the contract (:41) is "
        f"{pairs}; the pair of a range book is derived from its LANE ({VA_LANE_RX.pattern}) and its sidecar's toll "
        f"({TOLL_WORD_T}), never from the sidecar's `lens` [seam 53]; {line}"))


# ═══════════════════════════════════════════════════════════════ THE DATA CLAUSES OF EACH LEG
def _rows_of(tag: str, reg=None):
    return lambda F: [p for p in sorted(F["rows"]) if F["rows"][p].get(tag) and (reg is None or f"/regbooks/{reg}/" in p)]


def _range(reg: str):
    return lambda F: range_tables(F, reg)


# leg -> [(what the clause reads, its judge, [(part label, the registration that owns its only tables, selector)])]
DATA = {
    "ENTRY-CROSS": [
        ("`roles_name` of a book table or of a mirrored ride in a stage manifest", roles_name_findings,
         [("", None, lambda F: sorted(set(with_col(F, "roles_name")) | set(ride_manifests(F))))])],
    "TRAIL-OFFSET": [
        ("the `ride_spec` every mirrored ride's stage manifest files, on TRAIL_FIELDS_T",
         lambda F: ride_spec_findings(F, TRAIL_FIELDS_T, "TRAIL", filed_card()), [("", None, ride_manifests)]),
        ("a range or scalp trade row's stop (`n_stop_moves`, `stop_px_at_exit`)", stop_move_findings,
         [(SFP_REG_T, SFP_REG_T, _range(SFP_REG_T)), (SCALP_REG_T, SCALP_REG_T, _range(SCALP_REG_T))])],
    "ADDS": [
        ("the `ride_spec` every mirrored ride's stage manifest files, on ADD_FIELDS_T",
         lambda F: ride_spec_findings(F, ADD_FIELDS_T, "ADD", filed_card()), [("", None, ride_manifests)]),
        ("`n_adds` of a v6-derived journal", n_adds_findings, [("", None, lambda F: with_col(F, "n_adds"))]),
        ("a range or scalp trade row's entry fills (`n_entry_fills`)", entry_fills_findings,
         [(SFP_REG_T, SFP_REG_T, _range(SFP_REG_T)), (SCALP_REG_T, SCALP_REG_T, _range(SCALP_REG_T))])],
    "PIVOT-RANGE": [
        ("a range trade's edge against the level its owning reading names", edge_findings,
         [(f"{SFP_REG_T}: `edge_px` == `E` of its va_events row == the vah / val of va_bars row t0 − 1", SFP_REG_T,
           _rows_of("sfp")),
          (f"{SCALP_REG_T}: `edge_px` of every order == the val / vah of va_bars_1h row k1", SCALP_REG_T,
           _rows_of("order"))])],
    "5M": [
        ("(a) a 5m kline path in a directory's READ_SET", five_min_findings, [("", None, lambda F: sorted(F["read_sets"]))]),
        ("(b) a 5m lens in a Stage V table", va_lens_findings, [("", None, va_tables)]),
        (f"(d) the scalper's PERMISSION column `{PERMISSION_COL_T}`, recomputed from the filed 1h and 4h VA tables "
         f"in a process that opens no 5m file", permission_findings, [("", SCALP_REG_T, orders_in)])],
    "NEW-ASSETS": [
        ("an asset outside the admitted set in a table", asset_findings, [("", None, asset_tables)])],
    "SAIL": [],
    "PROMOTION": [
        ("`promotable`, verdict-named columns and verdict words of a collared table", promotion_table_findings,
         [("", None, collared)]),
        ("verdict-named keys and verdict words of a collared leaf", promotion_leaf_findings,
         [("", None, lambda F: [w for w, _ in collared_leaves(F)])]),
        ("verdict words of a stage document", doc_findings, [("", None, lambda F: sorted(F["docs"]))])],
    "RE-FAMILY": [
        ("a TC11 registration id printed with a verdict word by a TC12 table, leaf or document",
         refamily_print_findings, [("", None, refamily_objects)])],
    "1W": [
        ("(a) a row whose own lens is 1w in a trade, order or event-outcome table; (d) a 1w column in a table of "
         "neither reader", onew_table_findings, [("", None, lens_tables)])],
    "ACTS": [],
    "POST-HOC": [
        ("`promotable` and verdict words of a collared table", promotion_table_findings, [("", None, collared)])],
    "LICENCE": [
        ("the (lens, toll) pair of a range book against VA_MIRROR.json licence_set, and its builder's "
         f"`{LICENCE_READS_KEY_T}`", lambda F: licence_findings(F) + licence_set_findings(F),
         [(SFP_REG_T, SFP_REG_T, lambda F: [p for p in licensed_tables(F) if f"/regbooks/{SFP_REG_T}/" in p]),
          (SCALP_REG_T, SCALP_REG_T, lambda F: [p for p in licensed_tables(F) if f"/regbooks/{SCALP_REG_T}/" in p])])],
}


# ═══════════════════════════════════════════════════════════════ THE ROLL
_PRE = (" (a data clause runs on the tables a record up to the stage names; until one does it prints "
        f"`{NO_TABLE_T}` and adds nothing to the block's word)")
FIXTURES = (
    ("F-NOT [ENTRY-CROSS]", "no entry-cross research: the two filed roles objects and no other [L-0.30]",
     "a replace of the v6 roles with a period keyword, a roles construction, a loop over candidate cells or "
     "periods in a scratch copy, a book-table or manifest copy with a third roles_name, or a renamed filed spec "
     "is planted and nothing is found",
     "a non-fixture source constructs or `dataclasses.replace`s a roles object with an EMA period, or iterates "
     "candidate periods; a book table's distinct roles_name values, or the roles_name a stage manifest files for "
     "a mirrored ride, are not within the two filed names; or the typed names and period fields are not the "
     "filed ones" + _PRE, entry_cross_break, entry_cross_real),
    ("F-NOT [TRAIL-OFFSET]", "no trail-offset tuning: the filed card on TRAIL_FIELDS_T; a range stop never moves "
     "[L-0.30]",
     "a replace of the control card with a trail keyword or a trail field assigned in a scratch copy, a manifest "
     "copy whose ride_spec differs on a trail field or files none, a range-trade copy with a moved stop, or a "
     "filed-card copy lacking a typed field is planted and nothing is found",
     "a filed ride_spec differs from the filed card on a key of TRAIL_FIELDS_T, or a mirrored ride files none; a "
     "non-fixture source passes one of those names as a keyword or assigns it; a range or scalp trade row shows a "
     "stop move; or the filed card lacks a typed field" + _PRE, trail_break, trail_real),
    ("F-NOT [ADDS]", "no adds: the filed card on ADD_FIELDS_T; no journal adds; no range position grows [L-0.30]",
     "a replace of the control card with an add keyword or an add field assigned in a scratch copy, a manifest "
     "copy whose ride_spec differs on an add field or files none, a journal copy with one n_adds raised, a "
     "scalp-trade copy with a second entry fill, or a filed-card copy lacking a typed field is planted and "
     "nothing is found",
     "a filed ride_spec differs from the filed card on a key of ADD_FIELDS_T; a non-fixture source passes one of "
     "those names as a keyword or assigns it; a v6-derived journal has n_adds above zero on any row; a range or "
     "scalp trade row shows a second entry fill; or the filed card lacks a typed field" + _PRE,
     adds_break, adds_real),
    ("F-NOT [PIVOT-RANGE]", "no pivot-range trades: no range machine in the glob; an edge traded is a VA level "
     "[L-0.30]",
     "an import of tierc10_census in a door copy, a function-local rangefinder import, a call of "
     "E.BK.macro_signals or a getattr of a lazy function in a scratch copy, a fourth lazy range import in a text "
     "copy of the lineage, an SFP trade-row copy whose edge is the entry bar's own vah, or a scalp row whose edge "
     "is shifted off its level is planted and nothing is found",
     "a GLOB member, a door included, imports the range machine; a TC12 source names a function of E.BK or E.LN "
     "whose body holds one of TC10_LAZY_RANGE_T; the typed list is not the lineage text's; or a range trade "
     "row's edge price is not the level its owning reading names" + _PRE, pivot_break, pivot_real),
    ("F-NOT [5M]", "no 5m signal source: 5m data times, fills and walks; it originates nothing [L-0.30]",
     "(a) a shadow Stage G builder that loads a 5m tape, run in a subprocess, leaves a READ_SET that passes; (b) "
     "a Stage V table copy with a 5m lens row passes; (c) a third ema site or a literal period in a scalper copy "
     "passes; (d) an order-ledger copy whose filed permission is not the tables', or that files no permission "
     "column, passes",
     "(a) a 5m kline path appears in a directory's READ_SET outside FIVE_MIN_READERS_T; (b) a Stage V table "
     "holds a 5m lens; (c) the scalper source's ema-family call sites are not exactly the fixture-typed two, or "
     "any has a literal period; (d) the scalper's PERMISSION column, recomputed from the filed 1h and 4h VA "
     "tables in a process that opens no 5m file, differs on any row" + _PRE, five_break, five_real),
    ("F-NOT [NEW-ASSETS]", "no new assets by list: the universe is read, never typed [L-0.30]",
     "a typed symbol string or a string of the venue symbol pattern in a scratch copy, a typed symbol in a new "
     "statement of a refereed module, a manifest copy with an eighteenth stem or an eighteenth stem's snapshot "
     "file, or a table copy with an eighteenth asset is planted and nothing is found",
     "a non-fixture source holds a string constant that equals a symbol, stem or asset name of the manifest's "
     "admission rows or matches the venue symbol pattern (a statement its typed referee holds excepted and "
     "disclosed); the snapshot's or the manifest's stem set differs from TC11's certified set; or an asset "
     "outside it appears in any table" + _PRE, new_assets_break, new_assets_real),
    ("F-NOT [SAIL]", "no SAIL act: the work order is unmoved, uncommitted and unwritten [L-0.30]",
     "one byte appended to a scratch copy of the work order, a tierc12( commit touching its stand-in in a scratch "
     "repository, a write under the SAIL repository or an append to the work order in a scratch copy is planted "
     "and nothing is found",
     "exchange/queue/008_sail-skeleton.md moved from its census sha, a tierc12( commit touches it, or a TC12 "
     "source holds a path naming the SAIL repository or that work order as a write target",
     sail_break, sail_real),
    ("F-NOT [PROMOTION]", "no promotion from any Tier-E table [L-0.16, L-0.27, L-0.30]",
     "promotable True on one row, a clears-named column or a verdict word in a Tier-E table copy, a Tier-E leaf "
     "copy carrying SUPPORTED, or a stage-document copy with a verdict word beside a Tier-E grid cell is planted "
     "and nothing is found",
     "promotable is True on any row of a collared table; a collared table or leaf holds a verdict word or a name "
     "matching verdict|clears|spent_test; or a TC12 document prints a verdict word for anything but one of the "
     "five registered rows or a predecessor's filed cell quoted by JSON path" + _PRE,
     promotion_break, promotion_real),
    ("F-NOT [RE-FAMILY]", "no re-family of TC11: its family, registry and scores stand as filed [L-0.30]",
     "one byte appended to a scratch copy of TC11's FAMILY.json, a registry copy holding a TC11 id, or a "
     "shadow-leaf copy carrying a verdict word for a TC11 id at a TC12 bar is planted and nothing is found",
     "TC11's FAMILY.json, REGISTRATIONS.json or SCORES.json moved (F-FROZEN); a TC11 registration id appears in "
     "TC12's registry; or a TC12 table prints, for a TC11 id, anything but TC11's filed verdict cell quoted from "
     "SCORES.json by JSON path with TC11's own bar" + _PRE, refamily_break, refamily_real),
    ("F-NOT [1W]", "1w is closed for range trading: the 1w block is read in exactly two places [L-0.25]",
     "a condition on 1w_state in a copy of the P-DIR-1 gate, a 1w column read by a copy of the P-SFP-VA-1 "
     "builder, the lens 1w handed to the reader, a sixth 1w column read by a copy of DOOR 2, a registry copy "
     "declaring a 1w column, a 1w row added to a range-table copy, or a 1w column in a table of neither reader "
     "is planted and nothing is found",
     "(a) a table holding a TRADE_COLS_T column, an order column or an event-outcome column has a row whose own "
     "lens is 1w; (b) a registered row's declared VA columns hold a 1w_ column; (c) any GLOB module outside "
     "ONEW_READERS_T reads a 1w_ column (a string constant beginning 1w_, or the lens literal 1w handed to bars, "
     "events, regimes, licence or traverse; the harness's own banned prefix excepted and disclosed); (d) DOOR 2 "
     "reads a 1w_ column outside the five named, or a 1w-derived column stands in a table other than the two "
     "readers'" + _PRE, onew_break, onew_real),
    ("F-NOT [ACTS]", "the close acts remain the operator's keystrokes [L-0.26]",
     "a git helper handed push in a copy of the attestation tool, a push string in another source, a merge argv "
     "in a fixture copy, the acts' text in a module that is not the template, a call added to the template, an "
     "import of publish_exchange in a copy of the close generator, a call named publish, a second importer of the "
     "template, or a subprocess running the main tree's close_acts.sh (from the tree, or from an asserted scratch "
     "cwd) or a scratch copy with no asserted cwd is planted and nothing is found",
     "any TC12 source, fixtures included, holds an argv or shell string whose git subcommand is push or merge, an "
     "import of publish_exchange, or a call named publish — the string constants of "
     "scripts/tierc12_close_acts_template.py exempt by a typed list of one; or that module holds anything but "
     "string constants, or is imported by a module other than tierc12_close.py; or a subprocess's argv names a "
     "close_acts.sh in any form but two: under bash -n, or a scratch copy run with its cwd asserted",
     acts_break, acts_real),
    ("F-NOT [POST-HOC]", "no post-hoc candidate: exactly the five ids the contract names [L-0.27]",
     "a sixth payload in a registry copy, a registry copy holding four, or a Tier-E row copy carrying a verdict "
     "word or promotable True is planted and nothing is found",
     "the set of ids in the filed registry is not the fixture-typed five; or a collared table holds promotable "
     "True or a verdict word" + _PRE, posthoc_break, posthoc_real),
    ("F-NOT [LICENCE]", "the Q-R3 law licenses exactly three pairs; nothing else may trade a range [CANON-42]",
     "a 12h arm copy, a 1h taker arm shipped as scored, a range directory's READ_SET copy with its licence_reads "
     "emptied, or a VA_MIRROR copy with a fourth pair is planted and nothing is found",
     "a regbook arm or stage table holding a TRADE_COLS_T column with a value-area lane has a sidecar whose trade "
     "of record — the lens of its LANE and its toll, never the sidecar's clock lens — is outside VA_MIRROR.json "
     "licence_set, unless the arm is on ORDERED_TWINS_T; VA_MIRROR's set is not the contract's; or a range "
     "builder's directory READ_SET holds no licence_reads entry for its own pair" + _PRE,
     licence_break, licence_real),
)


def substrate_header() -> dict:
    """The header's pin and snapshot name, read from Stage D's records at their certified shas."""
    pin, manifest = json.loads(read_record(PIN_REL)), stage_d()
    name = next((manifest[k] for k in SNAPSHOT_KEYS_T if isinstance(manifest.get(k), str)), None)
    if name is None:
        halt(f"{MANIFEST_D_REL} names no snapshot (keys {sorted(manifest)})")
    bound = os.environ.get("NAIAD_CACHE_DIR")
    if bound is None or os.path.realpath(bound) != os.path.realpath(name):
        halt(f"NAIAD_CACHE_DIR={bound!r} is not the snapshot Stage D's manifest names — export it before python "
             f"starts (unset, the lineage would fall back to the live cache)")
    return {"substrate": Path(name).name, "as_of_iso": pin["as_of_last_closed_4h"],
            "pin": pin["as_of_last_closed_4h_close_ms"]}


def typed_lines(stage: str) -> list:
    return [
        f"--stage={stage} · scope [L-0.11; AM-31]: the tierc12 sources and the data objects (parquet, build "
        f"manifests, READ_SET files, regbook STATUS and sidecars, VA_MIRROR.json, score leaves, stage documents) "
        f"named by the records up to {stage} in RESUME_ORDER; at the stage's own gate, before its record exists, "
        f"those on disk that no record names. The in-scope list is printed on stdout only (a clock line)",
        f"blocks: one `{FID_T} [<LEG>]` per leg of {list(LEGS_T)}",
        f"a DATA clause prints `{NO_TABLE_T}` until a record up to the stage names an object it reads, "
        f"`{CLOSED_T} <id>` when its only tables belong to a registration closed by precondition, and is RED at "
        f"{FIX_STAGE_T} if it is neither in force nor closed; a data plant bends a copy of the tables of record "
        f"once its clause is in force and fixture-typed tables before that",
        f"ROLES_BOOKS_T {[f'{b}: {n}' for b, n in ROLES_BOOKS_T]} · ROLES_PERIOD_FIELDS_T "
        f"{list(ROLES_PERIOD_FIELDS_T)} · MIRRORED_RIDE_DIRS_T {list(MIRRORED_RIDE_DIRS_T)}",
        f"TRAIL_FIELDS_T {list(TRAIL_FIELDS_T)} · ADD_FIELDS_T {list(ADD_FIELDS_T)} · TRADE_COLS_T "
        f"{list(TRADE_COLS_T)}",
        f"RANGE_SUBSTR_T {list(RANGE_SUBSTR_T)} + {list(RANGE_EXACT_T)} · TC10_LAZY_RANGE_T "
        f"{[f'{m}.{f}' for m, f in TC10_LAZY_RANGE_T]}",
        f"FIVE_MIN_READERS_T {[f'{k} {v}' for k, v in FIVE_MIN_READERS_T]} · EMA_SITES_T "
        f"{[f'{m}.{f}' for m, f in EMA_SITES_T]} of the call names {list(EMA_CALLS_T)} · PERMISSION column "
        f"`{PERMISSION_COL_T}`, AGAINST {AGAINST_T}",
        f"ADMISSION_KEYS_T {list(ADMISSION_KEYS_T)} · venue symbol pattern `{VENUE_SYMBOL_RX.pattern}` · "
        f"REFEREES_T {REFEREES_T}",
        f"SAIL work order {SAIL_ORDER_REL} · SAIL_NAMES_T {list(SAIL_NAMES_T)}",
        f"REG_IDS_T {list(REG_IDS_T)} · verdict-word pattern `{VERDICT_RX.pattern}` · forbidden names "
        f"`{FORBIDDEN_NAME_RX.pattern}` · TC11's three {list(TC11_FAMILY_FILES_T)}",
        f"ONEW_READERS_T {[f'{m} -> {t}' for m, t in ONEW_READERS_T]} · DOOR 2's five {list(ONEW_DOOR2_COLS_T)} · "
        f"reader calls {list(VA_READER_CALLS_T)} · the harness {HARNESS_T}",
        f"ACTS: git subcommands {list(GIT_ACT_VERBS_T)} · {PUBLISH_MODULE_T} · a call named {PUBLISH_CALL_T} · "
        f"EXEMPT, a typed list of one: the string constants of scripts/{ACTS_TEMPLATE_T}.py (imported only by "
        f"scripts/{ACTS_TEMPLATE_IMPORTER_T}.py)",
        f"LICENCE: lane -> lens by `{VA_LANE_RX.pattern}` · toll words {TOLL_WORD_T} · ORDERED_TWINS_T "
        f"{[f'{r} {a}' for r, a in ORDERED_TWINS_T]} ({'; '.join(ORDERED_TWIN_NOTES_T)})",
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
    root = Path(FX.opt(args, "--root=", OUT))
    scratch = Path(tempfile.mkdtemp(prefix="tc12_not_")).resolve()
    CTX.clear()
    CTX.update(stage=stage, at=at, scratch=str(scratch), memo={}, scope=build_scope(stage))
    try:
        if scratch.is_relative_to(ROOT):
            halt("the scratch directory lies inside the tree of record — set TMPDIR outside it")
        sc = CTX["scope"]
        CTX["tree"] = Tree({n: (SCRIPTS / f"{n}.py").read_text(encoding="utf-8") for n in sc["names"]})
        header = substrate_header()
        CTX["symbols"] = admission_names(stage_d())
        FX.clock(f"sources in scope ({len(sc['names'])}): {sc['names']}")
        FX.clock(f"data objects in scope ({len(sc['data'])}): {sc['data']}")
        for p in sc["unrecorded"]:
            FX.clock(f"UNRECORDED: {p} is on disk and no record names it")
        return FX.run_suite(
            args=args, root=root, transcript=f"FIXTURES_NOT_{stage}.txt",
            banner=f"TIER-C12 NOT FIXTURES at {stage} — WHAT THIS IS NOT, as thirteen refusals with detectors "
                   f"(L-0.30; L-0.25, L-0.26, L-0.27) — break leg first, RED or void",
            seed=PINS.pin("seed"), fixtures=FIXTURES, typed=typed_lines(stage), **header)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
