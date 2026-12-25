#!/usr/bin/env python
"""TIER-C12 · THE TABLES SUITE [LEANS L-0.13, L-0.15, L-0.16, L-0.20, L-0.21, L-0.28; CANON-06, CANON-24,
CANON-28] — record TC12-ENV, transcript research_outputs/tierc12/env/FIXTURES_TABLES.txt.

It proves the two table writers, the collar, the manifest helper and the open log of
scripts/tierc12_tables.py, and the as-of law of scripts/tierc12_asof.py — and it runs the harness's
helper legs (F-COLLAR, F-GRID, F-KEY, F-DET) on SYNTHETIC tables with their own plants, so that each
helper is itself proven before a stage relies on it.  One block per leg:

  F-WARRANTY [a IMPORT-SAFETY]  a fresh `import tierc12_env` moves no byte of the frozen estate
  F-WARRANTY [b STAMPS]         E.TP is the pinned panel module; the nine stamp columns
  F-WARRANTY [c GUARDS]         the roots, metas, lenses, kinds and keys the writers refuse
  F-WARRANTY [d AST]            two writers and no third; one door to the panel module
  F-WARRANTY [e FULL-FLOAT]     a regbook arm is written bit for bit; an empty arm is written
  F-WARRANTY [f OPEN-LOG]       READ_SET.json holds what the spawn workers opened; its twin's bytes
  F-ASOF [a] [b] [c]            asof_index against a linear scan · at ties · full tape against cut tape
  F-COLLAR [MIRROR]             the collar's columns and strings are TC11-X's and TC11's, by text
  F-COLLAR [synthetic]          the collar helper legs on synthetic tables, a leaf and a document
  F-GRID [SYNTH_GRID]           a declared grid, whole, printed whole, pointed to
  F-KEY [synthetic] · [synthetic_regbook]   keys, columns, nulls, stamp truth, collar totality, order
  F-DET [synthetic] · [synthetic_regbook]   two hash-seed twins, byte for byte

THE SYNTHETIC DIRECTORIES.  This file is also their ONE writer: `synthetic_main(["--synthetic=tables"
| "--synthetic=regbook", "--out-dir=DIR"])` builds one directory through production's writers and
manifest helper (the tables directory with a spawn pool, each worker returning E.read_set()).  The
suite launches it in fresh subprocesses — a canonical build and two PYTHONHASHSEED twins per
directory (the harness holds no subprocess site, AM-4) — under a `_det_*` root in $TMPDIR, removed
at exit.  The numbers in those tables are seeded draws and tape row counts: NO BOOK IS RIDDEN and
nothing here is an outcome.
THE WRITER IS ENTERED AS A MODULE, never as a script (`python -c "import tierc12_env as E; import
tierc12_tables_fixtures as F; F.synthetic_main(…)"`).  A build fact met here: a spawn worker
re-imports its parent's script as `__mp_main__`, and the shim's lineage clause (post-shim P6) counts
that module — its file stands in scripts/ and its name is neither `__main__` nor `tierc12_*` — as an
estate module outside LINEAGE_PINS.json and HALTs the worker at `import tierc12_env`.  A pool whose
parent has no script file (`-c`) has no such module.  Reported to the orchestrator; no source of the
shim is touched here.

HOW A LEG IS BUILT [L-0.14].  Every FAILS-IF clause is one `*_findings` function; the REAL leg runs
it on production, the BREAK leg plants a sabotage INSIDE production — a mutated COPY of
scripts/tierc12_tables.py, tierc12_asof.py or tierc12_env.py under $TMPDIR, loaded as a shadow module
or put first on a subprocess's path — or bends a COPY of the data the detector reads; the comparator
is never touched.  A caught plant prints its detector in THIS suite's own fixed words, never
production's message text (AM-73).  Hook plants and the watched import run in subprocesses: an audit
hook cannot be removed, and this process is armed from its first import.  The guard cases run with
the tables module's T12 re-bound to a scratch tree, so that a guard a shadow has lost can write
nowhere but $TMPDIR.

A TRANSCRIPT OF RECORD STATES THE ESTATE AS OF ITS GATE.  Nothing printed here is read from a file
that grows or is re-recorded later: no sha of a tierc12 script, no count of records or amendments, no
list of the scripts on disk (those go to the stdout-only clock lines).  The sources leg [d] scans the
non-fixture scripts the records up to TC12-ENV name (AM-31's scope law) and prints the law, not the list.

Run:  export NAIAD_CACHE_DIR="$HOME/.cache/naiad/snapshots/tc12_20261008" PYTHONDONTWRITEBYTECODE=1
      ~/venvs/naiad/bin/python -B /Users/luis/Naiad/scripts/tierc12_tables_fixtures.py \\
          [leg-substring ...] [--refile-transcript] [--root=DIR]
Exit 0 = every leg GREEN, every break RED · 1 = a RED or VOID leg, a transcript finding, or a HALT.
"""
from __future__ import annotations

import ast
import contextlib
import importlib.util
import inspect
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import tierc12_env as E               # FIRST: the shim arms the process before any other import

import multiprocessing

import numpy as np
import pandas as pd

import tierc12_asof as A
import tierc12_fx as FX
import tierc12_pins as PINS
import tierc12_progress as PG
import tierc12_tables as T

SUITE = Path(__file__).resolve()
ROOT = SUITE.parents[1]
TAG = "tables"                                # FX.suite_tag(SUITE): the stream tag of this suite [L-0.14 F]

# ═══════════════════════════════════════════════════════ THE TYPED COMMISSION (second objects)
STAGE_T = "TC12-ENV"
T12_T = "research_outputs/tierc12"
ENV_T = T12_T + "/env"
TRANSCRIPT_T = "FIXTURES_TABLES.txt"
PIN_T = T12_T + "/data/AS_OF_PIN.json"
MANIFEST_D_T = T12_T + "/data/STAGE_D_MANIFEST.json"
SNAPSHOT_KEYS_T = ("snapshot_root", "snapshot_name", "snapshot")
SNAPSHOT_NAME_T = "tc12_20261008"
PIN_ISO_T = "2026-10-08T20:00:00Z"            # O-7: the pin
EDGE_ISO_T = "2026-09-25T00:00:00Z"           # O-9: the score edge = TC11's pin
THIRD_ISO_T = "2026-10-09T00:00:00Z"          # one 4h step after the pin: no instant of this corridor
SHIM_T, TABLES_T, ASOF_T = "tierc12_env", "tierc12_tables", "tierc12_asof"
SCRIPT_RX_T = re.compile(r"scripts/(tierc12_\w+)\.py")
FIXTURE_SUFFIX_T = "_fixtures"
# L-0.13: the nine columns — the four of tierc8.stamp, the five stamp_n adds
AS_OF_T = ("as_of_last_closed_4h", "as_of_panel_start", "as_of_span_days", "warranty", "as_of_lens",
           "as_of_last_closed_bar", "as_of_panel", "as_of_n_assets", "as_of_substrate")
REQUIRED_META_T = ("last_closed_4h_close", "panel_start", "span_days", "panel_name", "n_assets", "substrate")
PANEL_MODULE_T = "scripts/tierc10_panel.py"
PANEL_NAME_T = "tierc10_panel"
PANEL_SHA_PREFIX_T = "40b660cd"               # L-0.13: "read from the source (sha256 `40b660cd…`)"
LINEAGE_PINS_T = ENV_T + "/LINEAGE_PINS.json"
# F-WARRANTY (a): the census roots, and what `import tierc12_env` opens of the frozen estate (L-0.6's estate
# and X's copies) — ESTABLISHED by this leg at TC12-ENV, as L-0.13's UNVERIFIED line says it would be
CENSUS_ROOTS_T = ("research_outputs/tierc10", "research_outputs/tierc11", "scripts", "analytics")
FROZEN_PREFIX_T = ("research_outputs/tierc10/", "research_outputs/tierc11/", T12_T + "/x_rec/",
                   "scripts/tierc10_", "scripts/tierc11_", "scripts/tc11x_")
FROZEN_OPENS_T = ("research_outputs/tierc10/data/STAGE_D_MANIFEST.json",
                  "research_outputs/tierc11/PROGRESS.json",
                  "research_outputs/tierc11/data/AS_OF_PIN.json",
                  T12_T + "/x_rec/X_REC_MANIFEST.json",
                  T12_T + "/x_rec/tierc11x/forward/BOOK_SPECS.json",
                  "scripts/tierc10_brk.py", "scripts/tierc10_data.py", "scripts/tierc10_lanes.py",
                  "scripts/tierc10_panel.py")
UNDECLARED_FROZEN_T = "research_outputs/tierc11/LEANS.md"          # the plant's tenth frozen read
SHIM_ROOT_LINE_T = "ROOT = Path(__file__).resolve().parents[1]"
SHIM_PANEL_LINE_T = "    import tierc10_panel as TP"
SHIM_POST_T = "\n_post_shim()\n"
PANEL_STAMP_T = '"as_of_substrate"'
PANEL_STAMP_BENT_T = '"as_of_snapshot"'
# L-0.16: the collar
TIER_T, SELECTION_T, GATES_T = "TIER-E", "a SELECTION, not a result", "nothing"
COLLAR_COLS_T = ("tier", "selection_not_a_result", "gates", "would_read_ci_only", "m_looks_this_table",
                 "m_note", "promotable")
CI_T = ("CI above zero (lo > 0)", "CI includes zero", "CI wholly below zero (hi < 0)", "no interval")
FORBIDDEN_T = "verdict|clears|spent_test"
FORBIDDEN_TC11_T = "verdict|clears_bar|spent_test"
X_BOOKS_T, X_EXIT_T = "scripts/tc11x_books.py", "scripts/tc11x_exit.py"       # under x_rec/, through E.x_rec
SCORE_T = "scripts/tierc11_score.py"                                         # frozen-estate TEXT, never run
VERDICT_WORDS_T = ("SUPPORTED", "NOT SUPPORTED", "CLOSED", "CLOSED FOR GOOD")   # a leaf plant's words (L-X.9)
# L-0.16 / L-X.14 / L-V.17: the tables a frozen reading names as rows of record (T12-relative patterns)
REGISTERED_T = ("scores/SCORES.json#rows", "scores/FAMILY.json", "scores/S0_VERDICTS.md", "va/VA_MIRROR.json",
                "regbooks/*/scored.parquet", "regbooks/*/base.parquet", "regbooks/*/ladder__touch.parquet",
                "regbooks/*/ladder__deep.parquet")
REGISTERED_YES_T = ("regbooks/P-DIR-1/scored.parquet", "regbooks/P-ADM-1/base.parquet",
                    "regbooks/P-SCALP-3/ladder__touch.parquet", "regbooks/P-SCALP-3/ladder__deep.parquet",
                    "va/VA_MIRROR.json", "scores/FAMILY.json")
REGISTERED_NO_T = ("regbooks/P-DIR-1/strip.parquet", "regbooks/P-ADM-1/tierE__shadow_abs206.parquet",
                   "books/v6_journal.parquet", "stage_g/g_brd17.parquet", "scores/DRAWS.parquet",
                   "va/va_bars_4h.parquet", "regbooks/P-DIR-1/scored.json")
# L-0.13 / L-X.24: the regbook writer
REG_T = "P-DIR-1"
KINDS_T = ("base", "scored", "ladder", "strip", "tierE")
ARM_KINDS_T = (("base", "base"), ("scored", "scored"), ("ladder__touch", "ladder"), ("ladder__deep", "ladder"),
               ("strip", "strip"), ("tierE__synthetic", "tierE"))
COLLARED_KINDS_T = ("strip", "tierE")
MANIFEST_KEYS_T = ("amendments_of_record", "as_of", "code_sha", "contract_sha256", "input_sha", "keys",
                   "leans_sha256", "not_built", "pins", "registrations_sha256", "registry_head", "seed", "sha",
                   "skipped_empty", "source_script", "substrate")
SHARED_T = ("va", "stamps")                   # L-0.9: SHARED_DIRS_T, under T12
SHARED_RECORD_T = "TC12-V.stamps.c"
SCRATCH_BUILDER_T = "tierc12_synth_builder.py"
# F-WARRANTY (d): the typed sites
TABLE_SITES_T = {"to_parquet": ((TABLES_T, "put_regbook"),), "write_table": (),
                 "make_put": ((TABLES_T, "make_put"),), "stamp_n": ((TABLES_T, "put_regbook"),)}
LINEAGE_ALIASES_T = ("TP", "TB")              # a receiver ending in one of these is the lineage, through the door
PANEL_ALIAS_T = "TP"
REGISTRY_DOORS_T = ("register", "_mark_scored", "run")              # tierc10_panel's writers (L-0.13 fact iii)
CALLER_T = ("tierc12_regbook", "write_arm")                        # put_regbook's only caller (L-X.24)
# Stage D's tape writer: the ONE `.to_parquet` of the SUBSTRATE (L-D.11's VERBATIM port of TC11's Stage D
# derive writer) — a tape of the snapshot, never a table of the tier.  Typed, closed, held narrow by AST.
SUBSTRATE_SITE_T = ("tierc12_data", "_write_if_changed")
SUBSTRATE_PATH_T = "kline_path"
DYN_IMPORTS_T = ("import_module", "__import__", "tc10_import")
# L-0.28 / F-ASOF: the tapes, the steps (ms) and the lineage's own sample (tierc10_census_fixtures.py:1293-1294)
HOME_T = ("BTCUSDT", "ETHUSDT", "SOLUSDT", "NEARUSDT", "ZECUSDT")
LENSES_T = ("5m", "1h", "4h", "12h", "1d", "1w")                    # ascending: every pair (lower, higher)
STEP_T = {"5m": 300_000, "1h": 3_600_000, "4h": 14_400_000, "12h": 43_200_000, "1d": 86_400_000,
          "1w": 604_800_000}
N_DRAW_T = 400                                # instants drawn per tape
N_HEAD_T = 50                                 # + the first 50 bar closes, and the 50 instants 1 ms before them
N_AFTER_T = 3                                 # drawn from one step before the first open to three after the last
N_SCALAR_T = 8                                # the scalar form of tau, on the first instants of each tape
QUICK_T = ("BTCUSDT",)                        # the scope a SABOTAGED as-of module is judged on
# the synthetic directories (this suite's own; never a record)
WORKER_STEMS_T = ("BNBUSDT", "DOGEUSDT", "LTCUSDT")                 # three of the twelve: the parent opens none
WORKER_LENS_T = "1d"
WORKER_PATHS_T = tuple(f"klines/{s}_{WORKER_LENS_T}.parquet" for s in WORKER_STEMS_T)
POOL_T = 2                                    # spawn workers of the synthetic builder (inside O-5's cap at any load)
POOL_WAIT_T = 300                             # seconds: a pool whose workers die at import must not respawn forever
LICENCE_T = {"lens": "4h", "toll": "taker", "era": "holdout"}       # a synthetic licence call, handed twice
LEDGER_PREFIX_T = T12_T + "/progress/"
GRID_ID_T = "SYNTH_GRID"
AXES_T = {"band": ("YOUNG", "EARLY", "OLD"), "side": ("long", "short")}
CELLS_T = ("band:YOUNG¦side:long", "band:YOUNG¦side:short", "band:EARLY¦side:long", "band:EARLY¦side:short",
           "band:OLD¦side:long", "band:OLD¦side:short")
N_CELLS_T = 6
EMPTY_CELL_T = "band:OLD¦side:short"
N_ROWS_T = 40
N_ARM_T = 24
N_STRIP_T = 6
N_FF_T = 64                                   # rows of the full-float arm of F-WARRANTY (e)
NOT_BUILT_T = "synth_unbuildable"
AMENDMENTS_T = ("AM-3", "AM-4")               # named by the synthetic builder: NOT BUILT, and the twins' launcher
ROWS_COLS_T = ("symbol", "entry_close_ms", "band", "side", "cell", "x", "harvested", "harvest_x")
GRID_COLS_T = ("cell", "band", "side", "n", "empty", "mean_x", "lo", "hi", "nan_reason")
GRID_STATS_T = ("mean_x", "lo", "hi")
ARM_COLS_T = ("symbol", "entry_ms", "entry_close_ms", "direction", "x_a", "x_b", "label", "era", "lane")
ROWS_KEY_T = ["symbol", "entry_close_ms"]
STRIP_KEY_T = ["arm", "symbol", "entry_close_ms"]
DOC_T = "SYNTH.md"
FILES_S_T = ("READ_SET.json", DOC_T, "build_manifest.json", "synth_empty.parquet", "synth_grid.parquet",
             "synth_panel17.parquet", "synth_rows.parquet", "synth_tapes.parquet")
FILES_R_T = ("READ_SET.json", "base.parquet", "build_manifest.json", "scored.parquet", "strip.parquet",
             "tierE__empty.parquet")
SKIPPED_T = {"synth_empty": 0}                # the fixture's own count of the skipped frame's rows

CTX: dict = {}                                # the run: scratch, source texts, the synthetic directories


def halt(msg: str):
    raise SystemExit(f"HALT: {msg}")


# ═══════════════════════════════════════════════════════ PLUMBING
def scrub(s) -> str:
    """No scratch path, no tree path, no home path and no line break in a transcript line [L-0.14 I]."""
    s = str(s).replace("\n", " ")
    tmp = CTX.get("tmp")
    for real, shown in ([(os.path.realpath(tmp), "<tmp>"), (str(tmp), "<tmp>")] if tmp else []) + \
            [(str(ROOT), "<repo>"), (str(Path.home()), "~")]:
        s = s.replace(real, shown)
    return s


def said(found, want: str, words: str) -> list:
    """What a caught plant PRINTS [AM-73]: its detector, in this suite's own fixed words.  A finding
    that does not name `want` is handed back as it is (scrubbed): the harness then reads the wrong
    detector."""
    return [f"{want} — {words}" if want in str(x) else scrub(x) for x in found]


def tail(found) -> str:
    return (f" — {len(found)} finding(s): " + " | ".join(scrub(x)[:200] for x in found[:6])) if found else ""


@contextlib.contextmanager
def quiet():
    """Production's own log lines (the lineage prints each write) stay off the screen."""
    with contextlib.redirect_stdout(io.StringIO()):
        yield


@contextlib.contextmanager
def argv(args: list):
    old, sys.argv = sys.argv, list(args)
    try:
        yield
    finally:
        sys.argv = old


def swap(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise RuntimeError(f"a mutation's needle stands {text.count(old)}x in its source, not once: {old[:70]!r}")
    return text.replace(old, new, 1)


def scratch(prefix: str) -> Path:
    return Path(tempfile.mkdtemp(prefix=prefix, dir=CTX["tmp"]))


def det_root() -> Path:
    """A `_det_*` root of this run's scratch: a lawful writer's root that is no record's directory."""
    return scratch("x_") / "_det_fx"


def shadow_dir(stem: str, *mutations) -> Path:
    """A mutated COPY of a source of record under $TMPDIR: (old, new) pairs, each `old` standing once."""
    text = CTX["src"][stem]
    for old, new in mutations:
        text = swap(text, old, new)
    d = scratch("shadow_")
    (d / f"{stem}.py").write_text(text, encoding="utf-8")
    return d


def shadow(stem: str, *mutations):
    """… loaded as a module of its own name: the sabotage stands INSIDE production's function."""
    d = shadow_dir(stem, *mutations)
    CTX["n_shadow"] = CTX.get("n_shadow", 0) + 1
    spec = importlib.util.spec_from_file_location(f"{stem}__shadow_{CTX['n_shadow']}", d / f"{stem}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_py(code: str, args=(), env=None, timeout: int = 900):
    """A fresh interpreter (never armed unless `code` imports the shim)."""
    e = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    e.update(env or {})
    return subprocess.run([sys.executable, "-B", "-c", code, *map(str, args)], capture_output=True, text=True,
                          env=e, cwd=str(ROOT), timeout=timeout)


def marked(out: str, mark: str):
    line = next((x for x in out.splitlines() if x.startswith(mark)), None)
    return None if line is None else json.loads(line[len(mark):])


def own_json(rel: str) -> dict:
    """A TC12 record at its certified sha, read by this suite's own code."""
    return json.loads(PG.read_certified(rel, ROOT))


def substrate_header() -> dict:
    pin, manifest = own_json(PIN_T), own_json(MANIFEST_D_T)
    name = next((manifest[k] for k in SNAPSHOT_KEYS_T if isinstance(manifest.get(k), str)), None)
    if name is None:
        halt(f"{MANIFEST_D_T} names no snapshot")
    return {"substrate": Path(name).name, "as_of_iso": pin["as_of_last_closed_4h"],
            "pin": pin["as_of_last_closed_4h_close_ms"]}


def meta_t(edge: str = EDGE_ISO_T) -> dict:
    """A corridor meta typed by the fixture (no corridor is resolved): the six keys stamp_n is handed."""
    return {"last_closed_4h_close": edge, "panel_start": "2019-09-08T16:00:00Z", "span_days": 1.0,
            "panel_name": "CLASSIC5", "n_assets": len(HOME_T), "substrate": SNAPSHOT_NAME_T}


def nd() -> int:
    """The 6-dp writer's decimals, read from the lineage's own signature [L-0.17]."""
    return int(inspect.signature(E.TB._round_floats).parameters["nd"].default)


def own_sha(df) -> str:
    """This suite's own content sha: sha256 of to_csv(index=False), by hashlib — never production's."""
    return FX.sha_bytes(df.to_csv(index=False).encode("utf-8"))


# ═══════════════════════════════════════════════════════ THE SYNTHETIC BUILDER (this file's writer mode)
SYNTH_AXES = {"band": ("YOUNG", "EARLY", "OLD"), "side": ("long", "short")}     # the BUILDER's declaration
SYNTH_GRID_ID = "SYNTH_GRID"
SYNTH_ROWS, SYNTH_ARM, SYNTH_STRIP = 40, 24, 6
# the shim puts scripts/ first on the path when it is imported, so a shadow directory is put first AGAIN after it
_BOOT = ("import sys\nsys.path[:0] = {path!r}\nimport tierc12_env as E\nsys.path[:0] = {first!r}\n"
         "import tierc12_tables_fixtures as F\nraise SystemExit(F.synthetic_main({args!r}))\n")


def worker_read(stem: str) -> dict:
    """ONE SPAWN WORKER of the synthetic builder: it opens one tape through the shim and returns what
    it measured WITH its read set [seam 15] — the call that also holds it to the VA-wall predicate."""
    d = E.D.load_asof(stem, WORKER_LENS_T)
    return {"symbol": stem, "n_bars": int(len(d)), "read_set": E.read_set()}


def synth_rows() -> pd.DataFrame:
    rng = FX.stream(np, E.SEED, TAG, "F-DET [synthetic]")
    x = rng.standard_normal(SYNTH_ROWS) / 3.0
    bands, sides, step = SYNTH_AXES["band"], SYNTH_AXES["side"], E.TP.LENS_MS["4h"]
    rows = []
    for i in range(SYNTH_ROWS):
        band = bands[i % len(bands)]
        # the last band's second side is left with NO member: an empty cell, printed
        side = sides[0] if band == bands[len(bands) - 1] else sides[(i // len(bands)) % len(sides)]
        harvested = i % 4 == 0
        rows.append({"symbol": E.CLASSIC5[i % len(E.CLASSIC5)],
                     "entry_close_ms": E.TC11_PIN_MS - (i // len(E.CLASSIC5)) * step,
                     "band": band, "side": side, "cell": T.CELL_SEP.join((f"band:{band}", f"side:{side}")),
                     "x": float(x[i]), "harvested": harvested,
                     "harvest_x": float(x[i]) * 2.0 if harvested else None})
    return pd.DataFrame(rows)


def synth_grid(rows: pd.DataFrame) -> tuple:
    """(the grid: one row per DECLARED cell, an empty cell printed; m = the intervals it holds)."""
    out = []
    for cell in T.grid_cells(SYNTH_AXES):
        band, side = (tok.split(":")[1] for tok in cell.split(T.CELL_SEP))
        x = rows.loc[rows["cell"] == cell, "x"].to_numpy()
        row = {"cell": cell, "band": band, "side": side, "n": int(len(x)), "empty": not len(x)}
        if len(x):
            lo, hi = float(x.min()), float(x.max())
            row.update(mean_x=float(x.mean()), lo=lo, hi=hi, nan_reason=None, would_read_ci_only=(
                T.CI_READINGS[0] if lo > 0 else T.CI_READINGS[2] if hi < 0 else T.CI_READINGS[1]))
        else:
            row.update(mean_x=None, lo=None, hi=None, nan_reason="no member in the synthetic population",
                       would_read_ci_only=T.NO_INTERVAL)
        out.append(row)
    g = pd.DataFrame(out)
    for c in ("mean_x", "lo", "hi"):
        g[c] = g[c].astype("float64")
    return g, int((~g["empty"]).sum())


def synth_doc(grid: pd.DataFrame, n_rows: int) -> str:
    def num(v) -> str:
        return "" if v != v else f"{v:.6f}"
    L = ["# SYNTHETIC TABLES — the tables suite's own directory (never a record of the tier)", "",
         f"Rows: {n_rows} synthetic rows in synth_rows.parquet — pointed to, never printed (rows are not a grid).",
         "", FX.COLLAR_LINE, f"<!-- grid: {SYNTH_GRID_ID} cells={len(grid)} -->",
         "| cell | n | mean_x | lo | hi | would_read_ci_only | nan_reason |", "|---|---|---|---|---|---|---|"]
    for r in grid.itertuples():
        L.append(f"| {r.cell} | {r.n} | {num(r.mean_x)} | {num(r.lo)} | {num(r.hi)} | {r.would_read_ci_only} | "
                 f"{r.nan_reason or ''} |")
    return "\n".join(L) + "\n"


def synthetic_tables(out: Path, hashorder: bool) -> int:
    ctx = multiprocessing.get_context("spawn")
    with ctx.Pool(POOL_T) as pool:                      # workers import E first; results in the typed order
        got = pool.map_async(worker_read, WORKER_STEMS_T).get(timeout=POOL_WAIT_T)
    _, _, edge = E.TP.corridor_n(E.CLASSIC5, pin_close_iso=E.TC11_PIN_ISO)
    _, _, meta17 = E.TP.corridor_n(E.PANEL17)
    rows = synth_rows()
    grid, m = synth_grid(rows)
    panel = pd.DataFrame({"symbol": list(E.PANEL17), "n_4h": [int(meta17["per_asset_n_4h"][s]) for s in E.PANEL17]})
    tapes = pd.DataFrame({"symbol": [g["symbol"] for g in got], "n_bars": [g["n_bars"] for g in got]})
    put, W, K, SK = T.make_put(out, edge, "4h")
    put(T.collar(rows, T.NO_INTERVAL, 0), "synth_rows", ROWS_KEY_T)      # the scored window: the SCORE EDGE
    put(T.collar(grid, None, m), "synth_grid", ["cell"])
    put(T.collar(panel, T.NO_INTERVAL, 0), "synth_panel17", ["symbol"], meta_=meta17)     # the PIN, 17 assets
    put(T.collar(tapes, T.NO_INTERVAL, 0), "synth_tapes", ["symbol"], lens_=WORKER_LENS_T, meta_=meta17)
    put(rows.iloc[:0], "synth_empty", ROWS_KEY_T)                        # skipped, and listed
    doc = synth_doc(grid, len(rows))
    if hashorder:                                       # the SABOTAGE twin: a line built from iterating a set
        doc += "set order: " + ",".join(set(E.PANEL17)) + "\n"
    (out / DOC_T).write_text(doc, encoding="utf-8")
    T.write_manifest(out, source_script=SUITE, sha=W, keys=K, skipped_empty=SK, as_of=E.PIN_ISO,
                     input_sha=E.TP.input_sha(E.CLASSIC5), pins={"seed": E.SEED}, amendments=AMENDMENTS_T,
                     code_files=("scripts/tierc12_tables.py", "scripts/tierc12_asof.py"),
                     worker_read_sets=[g["read_set"] for g in got], licence_reads=[LICENCE_T, dict(LICENCE_T)],
                     not_built={NOT_BUILT_T: "an empty frame: the synthetic window holds no member "
                                             "(tier-e-never-halts)"},
                     extra={"grid_cells": {SYNTH_GRID_ID: T.grid_count(SYNTH_AXES)},
                            "axes": {SYNTH_GRID_ID: {a: list(v) for a, v in SYNTH_AXES.items()}}})
    return 0


def synth_arm() -> pd.DataFrame:
    rng = FX.stream(np, E.SEED, TAG, "F-DET [synthetic_regbook]")
    a, b = rng.standard_normal(SYNTH_ARM) / 3.0, rng.standard_normal(SYNTH_ARM) / 7.0
    i, step, n = np.arange(SYNTH_ARM), E.TP.LENS_MS["4h"], len(E.CLASSIC5)
    close = (E.TC11_PIN_MS - (i // n) * step).astype(np.int64)
    return pd.DataFrame({"symbol": [E.CLASSIC5[k % n] for k in i], "entry_ms": close - step,
                         "entry_close_ms": close, "direction": np.where(i % 2 == 0, 1, -1).astype(np.int8),
                         "x_a": a, "x_b": b, "label": ["first" if k % 3 == 0 else "later" for k in i],
                         "era": [str(E.era_of(int(c))) for c in close], "lane": "card"})


def synth_strip(base: pd.DataFrame) -> pd.DataFrame:
    step, n, parts = E.TP.LENS_MS["4h"], len(E.CLASSIC5), []
    for arm in ("base", "scored"):
        d = base.iloc[:SYNTH_STRIP].copy()
        k = np.arange(SYNTH_STRIP)
        d["entry_close_ms"] = (E.TC11_PIN_MS + (k // n + 1) * step).astype(np.int64)   # after the edge, at the pin
        d["entry_ms"] = d["entry_close_ms"] - step
        d["arm"] = arm
        parts.append(d)
    return pd.concat(parts, ignore_index=True)


def synthetic_regbook(out: Path) -> int:
    _, _, edge = E.TP.corridor_n(E.CLASSIC5, pin_close_iso=E.TC11_PIN_ISO)
    _, _, pin = E.TP.corridor_n(E.CLASSIC5)
    base = synth_arm()
    arms = (("base", "base", base, edge), ("scored", "scored", base[base["direction"] == 1], edge),
            ("strip", "strip", synth_strip(base), pin), ("tierE__empty", "tierE", base.iloc[:0], edge))
    res = {arm: T.put_regbook(out, arm, df, meta=meta, lens="4h", kind=kind) for arm, kind, df, meta in arms}
    T.write_manifest(out, source_script=SUITE, sha={a: r["content_sha"] for a, r in res.items()},
                     keys={arm: (STRIP_KEY_T if kind == "strip" else ROWS_KEY_T) for arm, kind, _, _ in arms},
                     skipped_empty=[], as_of=E.PIN_ISO, input_sha=E.TP.input_sha(E.CLASSIC5),
                     pins={"seed": E.SEED}, extra={"n": {a: r["n"] for a, r in res.items()}})
    return 0


def synthetic_main(args) -> int:
    """`--synthetic=tables|regbook --out-dir=DIR [--hashorder]`: ONE directory, through production.
    Entered as a module function from a `-c` process (see the module docstring), never as a script."""
    if Path(str(getattr(sys.modules.get("__main__"), "__file__", ""))).name == SUITE.name:
        halt("the synthetic writer is entered as a module (run_writer), never as this script: a spawn worker "
             "of a script in scripts/ cannot import the shim (its __mp_main__ trips the lineage clause)")
    kind, out = FX.opt(args, "--synthetic="), Path(FX.opt(args, "--out-dir="))
    with quiet():
        if kind == "tables":
            return synthetic_tables(out, "--hashorder" in args)
        if kind == "regbook":
            return synthetic_regbook(out)
    halt(f"--synthetic={kind!r}: this file writes `tables` or `regbook`")


def run_writer(kind: str, out: Path, hashseed=None, hashorder: bool = False, shadow_path=None) -> int:
    """The writer in a FRESH subprocess that imports E before any I/O (this file entered as a
    module); `shadow_path` puts a mutated copy of a production module first on its path."""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTHONHASHSEED", None)
    if hashseed is not None:
        env["PYTHONHASHSEED"] = str(hashseed)
    args = [f"--synthetic={kind}", f"--out-dir={out}"] + (["--hashorder"] if hashorder else [])
    first = [str(shadow_path)] if shadow_path is not None else []
    cmd = [sys.executable, "-B", "-c", _BOOT.format(path=[str(ROOT / "scripts"), str(ROOT)], first=first, args=args)]
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=str(ROOT), timeout=900)
    if r.returncode != 0:
        FX.clock(f"the synthetic writer ({kind}) exit {r.returncode}: {scrub(r.stderr[-400:])}")
    return r.returncode


def launch(kind: str, hashorder: bool = False):
    """The SUITE's twin launcher, as the harness's det_twins wants it [AM-4]: one twin at a time."""
    return lambda twin_dir, hashseed: run_writer(kind, twin_dir, hashseed=hashseed, hashorder=hashorder)


# ═══════════════════════════════════════════════════════ THE SOURCES IN SCOPE [AM-31]
def scope_sources() -> dict:
    """{stem: text} of the NON-FIXTURE scripts/tierc12_*.py the records up to TC12-ENV name — and, while
    that record is not on file, of those on disk that no record names (the gated record's own)."""
    order = list(PG.RESUME_ORDER)
    upto = order[:order.index(STAGE_T) + 1]
    recs = PG.records(ROOT)
    named_all = {p for r in recs.values() for p in r.get("artifact_shas", {})}
    paths = {p for rid in upto if rid in recs for p in recs[rid].get("artifact_shas", {})}
    if STAGE_T not in recs:
        paths |= {FX.rel(p, ROOT) for p in (ROOT / "scripts").glob("tierc12_*.py")
                  if FX.rel(p, ROOT) not in named_all}
    stems = sorted(m.group(1) for m in map(SCRIPT_RX_T.fullmatch, sorted(paths)) if m)
    return {s: (ROOT / "scripts" / f"{s}.py").read_text(encoding="utf-8") for s in stems
            if not s.endswith(FIXTURE_SUFFIX_T) and (ROOT / "scripts" / f"{s}.py").is_file()}


# ═══════════════════════════════════════════════════════ F-WARRANTY [a IMPORT-SAFETY]
_CENSUS = r"""
import json, os, sys
root, out = sys.argv[1], []
for sub in sys.argv[2:]:
    for d, dirs, files in os.walk(os.path.join(root, sub)):
        dirs.sort()
        out.append([os.path.relpath(d, root) + "/", -1, -1])
        for f in sorted(files):
            st = os.lstat(os.path.join(d, f))
            out.append([os.path.relpath(os.path.join(d, f), root), st.st_size, st.st_mtime_ns])
print("@@CENSUS " + json.dumps(out))
"""
_WATCH = r"""
import json, os, sys
REC = []
WF = os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC
MUT = {"os.remove": (0,), "os.rename": (0, 1), "os.mkdir": (0,), "os.rmdir": (0,), "os.truncate": (0,),
       "os.chmod": (0,), "os.chown": (0,), "os.utime": (0,), "os.link": (0, 1), "os.symlink": (1,),
       "shutil.copyfile": (1,), "shutil.move": (0, 1), "shutil.rmtree": (0,), "shutil.copytree": (1,)}
def _rec(ev, args):                     # THIS suite's recorder, armed BEFORE the shim
    if ev == "open":
        p, mode, flags = args[0], args[1], args[2]
        w = (isinstance(mode, str) and any(c in mode for c in "wax+")) or (isinstance(flags, int) and bool(flags & WF))
        if not isinstance(p, int):
            REC.append([ev, os.path.realpath(os.fsdecode(p)), bool(w)])
    elif ev in MUT:
        for i in MUT[ev]:
            if i < len(args) and isinstance(args[i], (str, bytes, os.PathLike)):
                REC.append([ev, os.path.realpath(os.fsdecode(args[i])), True])
sys.addaudithook(_rec)
sys.path[:0] = json.loads(sys.argv[1])
import tierc12_env as E
n = len(REC)
print("@@WATCH " + json.dumps({"events": REC[:n],
    "protected_writes": sorted(p for r in E.import_audit() for p in r["protected_writes"]),
    "blocked": [r for r in E.audit_log() if str(r["class"]).startswith("BLOCKED")]}))
"""


def census(estate: Path):
    """The (path, bytes, mtime_ns) census of the four roots under `estate`, taken by a process that
    never imports the shim (the armed hook refuses a listing of a TC11 directory)."""
    got = marked(run_py(_CENSUS, [estate, *CENSUS_ROOTS_T]).stdout, "@@CENSUS ")
    if got is None:
        raise RuntimeError("the census process did not answer")
    return {tuple(x) for x in got}


def import_findings(estate: Path, shim_dir=None) -> list:
    """(a) on one estate: the census before and after a watched, fresh `import tierc12_env`."""
    path = ([str(shim_dir)] if shim_dir else []) + [str(ROOT / "scripts"), str(ROOT)]
    before = census(estate)
    r = run_py(_WATCH, [json.dumps(path)])
    after = census(estate)
    run = marked(r.stdout, "@@WATCH ")
    if run is None or r.returncode != 0:
        return [f"IMPORT-EXIT: the fresh import did not finish clean (exit {r.returncode}): {scrub(r.stderr[-200:])}"]
    out = []
    moved = sorted({x[0] for x in before ^ after})
    if moved:
        out.append(f"IMPORT-CENSUS: the (path, bytes, mtime_ns) census of {list(CENSUS_ROOTS_T)} differs across "
                   f"the import on {len(moved)} path(s), e.g. {moved[:3]}")
    roots = [os.path.realpath(estate / sub) for sub in CENSUS_ROOTS_T]
    wrote = sorted({os.path.relpath(p, os.path.realpath(estate)) for _, p, w in run["events"]
                    if w and any(p == r_ or p.startswith(r_ + os.sep) for r_ in roots)})
    if wrote:
        out.append(f"IMPORT-WRITE: a write-class event at import on path(s) under the census roots: {wrote[:3]}")
    if run["protected_writes"] or run["blocked"]:
        out.append(f"IMPORT-WRITE-LOG: the shim's own log is not empty (protected writes "
                   f"{run['protected_writes'][:3]}, blocked {[b['class'] for b in run['blocked']][:3]})")
    real = os.path.realpath(ROOT)
    opened = {os.path.relpath(p, real) for ev, p, _ in run["events"] if ev == "open" and p.startswith(real + os.sep)}
    frozen = tuple(sorted(p for p in opened if p.startswith(FROZEN_PREFIX_T)))
    if frozen != tuple(sorted(FROZEN_OPENS_T)):
        out.append(f"IMPORT-OPENS: the frozen-estate files opened at import are not the typed set (extra "
                   f"{sorted(set(frozen) - set(FROZEN_OPENS_T))}, absent {sorted(set(FROZEN_OPENS_T) - set(frozen))})")
    return out


def scratch_estate() -> Path:
    d = scratch("estate_")
    for sub in CENSUS_ROOTS_T:
        (d / sub).mkdir(parents=True)
        (d / sub / "a_file_of_the_estate.txt").write_text("frozen\n", encoding="utf-8")
    return d


def a_break():
    estate = scratch_estate()
    target = estate / CENSUS_ROOTS_T[0] / "planted_by_the_shadow_env.txt"
    if not str(target).startswith(str(CTX["tmp"])):
        raise RuntimeError("the plant's target is not inside this run's scratch")
    pinned = f"ROOT = Path({str(ROOT)!r})"            # a copy of the shim stands in $TMPDIR: its ROOT is this tree
    writer = shadow_dir(SHIM_T, (SHIM_ROOT_LINE_T, pinned + f"\nPath({str(target)!r}).write_text('planted')"))
    reader = shadow_dir(SHIM_T, (SHIM_ROOT_LINE_T, pinned + f"\n(ROOT / {UNDECLARED_FROZEN_T!r}).read_bytes()"))
    return FX.plants([
        ("a shadow env that writes a file under research_outputs/tierc10/ (of a scratch estate) at import",
         "IMPORT-CENSUS", lambda: said(import_findings(estate, writer), "IMPORT-CENSUS",
                                       "the census of the estate differs across the import")),
        ("the same shadow env, by the write log", "IMPORT-WRITE",
         lambda: said(import_findings(estate, writer), "IMPORT-WRITE",
                      "this suite's recorder saw a write-class event under a census root")),
        ("a shadow env that opens a tenth frozen-estate file at import (a TC11 record, raw)", "IMPORT-OPENS",
         lambda: said(import_findings(scratch_estate(), reader), "IMPORT-OPENS",
                      "the frozen-estate files opened at import are not the typed nine")),
    ])


def a_real():
    f = import_findings(ROOT)
    return (not f), (
        f"a fresh subprocess imports tierc12_env under this suite's own recorder (armed before the shim): the "
        f"(path, bytes, mtime_ns) census of {list(CENSUS_ROOTS_T)}, taken before and after by two processes that "
        f"never import the shim (the armed hook refuses a listing of a TC11 directory), is identical; no "
        f"write-class event on a path under those roots; the shim's import windows logged no protected write and "
        f"its hook no BLOCKED row; the frozen-estate files opened at import are exactly the {len(FROZEN_OPENS_T)} "
        f"typed — {', '.join(FROZEN_OPENS_T)} — which settles L-0.13's UNVERIFIED line: beyond the one TC10 record "
        f"`tierc10_panel` reads at its own import, the shim reads TC11's ledger and pin, X's manifest and book "
        f"spec, and the four TC10-layer sources it imports" + tail(f))


# ═══════════════════════════════════════════════════════ F-WARRANTY [b STAMPS]
def own_panel_pin() -> str:
    return own_json(LINEAGE_PINS_T)["modules"][PANEL_MODULE_T]


def stamp_module_findings(env) -> list:
    """(b) on one env: the panel module behind `env.TP`, its pinned sha, the nine columns — by the
    tuple and by what stamp_n WRITES."""
    out, tp = [], env.TP
    want = (ROOT / PANEL_MODULE_T).resolve()
    got = Path(str(getattr(tp, "__file__", ""))).resolve()
    if got != want or sys.modules.get(PANEL_NAME_T) is not tp:
        out.append(f"STAMP-MODULE: E.TP is not the module loaded from {PANEL_MODULE_T}")
    pinned = own_panel_pin()
    sha = FX.sha_bytes(got.read_bytes()) if got.is_file() else None
    if sha != pinned or not pinned.startswith(PANEL_SHA_PREFIX_T) or env.lineage_shas().get(PANEL_MODULE_T) != pinned:
        out.append(f"STAMP-SHA: the file behind E.TP is not at the sha {LINEAGE_PINS_T} pins for {PANEL_MODULE_T} "
                   f"(the reading's {PANEL_SHA_PREFIX_T}…), or the shim's own re-hash is another")
    if tuple(tp.AS_OF_COLUMNS) != AS_OF_T:
        out.append(f"STAMP-COLUMNS: E.TP.AS_OF_COLUMNS {list(tp.AS_OF_COLUMNS)} is not the fixture-typed tuple")
    wrote = tuple(c for c in tp.stamp_n(pd.DataFrame({"k": [0, 1]}), meta_t(), "4h").columns if c != "k")
    if wrote != AS_OF_T:
        out.append(f"STAMP-COLUMNS: stamp_n writes {list(wrote)}, not the nine typed columns in their order")
    return out


def panel_copy() -> Path:
    """A COPY of the panel module's TEXT with one stamp column renamed (ROOT pinned to this tree)."""
    text = (ROOT / PANEL_MODULE_T).read_text(encoding="utf-8")
    if text.count(PANEL_STAMP_T) < 2:
        raise RuntimeError("the stamp column's name does not stand in the panel text as this suite types it")
    text = swap(text, SHIM_ROOT_LINE_T, f"ROOT = Path({str(ROOT)!r})").replace(PANEL_STAMP_T, PANEL_STAMP_BENT_T)
    d = scratch("panel_")
    (d / f"{PANEL_NAME_T}.py").write_text(text, encoding="utf-8")
    return d


def shadow_env_check(call: str, *mutations) -> list:
    """Import a mutated shim copy in a fresh interpreter, then run one of THIS file's findings
    functions against it (`call`, an expression over F and E)."""
    d = shadow_dir(SHIM_T, (SHIM_ROOT_LINE_T, f"ROOT = Path({str(ROOT)!r})"), (SHIM_POST_T, "\n"), *mutations)
    code = (f"import json, sys\nsys.path[:0] = {[str(d), str(ROOT / 'scripts'), str(ROOT)]!r}\n"
            f"import tierc12_env as E\nimport tierc12_tables_fixtures as F\n"
            f"print('@@CHECK ' + json.dumps({call}))\n")
    r = run_py(code)
    got = marked(r.stdout, "@@CHECK ")
    if got is None:
        raise RuntimeError(f"the shadow env + check did not answer (exit {r.returncode}): {scrub(r.stderr[-300:])}")
    return list(got)


def b_break():
    copy = panel_copy()
    bent = (SHIM_PANEL_LINE_T, f"    sys.path.insert(0, {str(copy)!r}); import tierc10_panel as TP")
    return FX.plants([
        ("a shadow env binding TP to a copy of the panel module with one stamp column renamed", "STAMP-COLUMNS",
         lambda: said(shadow_env_check("F.stamp_module_findings(E)", bent), "STAMP-COLUMNS",
                      "the nine stamp columns are not the fixture-typed tuple")),
        ("the same shadow env, by the module behind TP", "STAMP-MODULE",
         lambda: said(shadow_env_check("F.stamp_module_findings(E)", bent), "STAMP-MODULE",
                      "E.TP is not the module loaded from scripts/tierc10_panel.py")),
    ])


def b_real():
    f = stamp_module_findings(E)
    return (not f), (
        f"E.TP is sys.modules['{PANEL_NAME_T}'], loaded from {PANEL_MODULE_T}; that file's sha256 {own_panel_pin()} "
        f"== the pin of {LINEAGE_PINS_T} (read at its certified sha) == the shim's own re-hash, and carries the "
        f"reading's prefix {PANEL_SHA_PREFIX_T}; E.TP.AS_OF_COLUMNS == the {len(AS_OF_T)} fixture-typed columns, "
        f"and stamp_n WRITES exactly those, in that order, on a two-row frame" + tail(f))


# ═══════════════════════════════════════════════════════ F-WARRANTY [c GUARDS]
def scratch_tree(registry: bool = True) -> Path:
    """A scratch TREE holding what the tables module reads of T12: the record ledger, the amendments
    and — unless `registry` is False — the registry and the frozen LEANS, each a byte copy."""
    d = scratch("tree_")
    t12 = d / T12_T
    (t12 / "progress").mkdir(parents=True)
    for p in sorted((ROOT / T12_T / "progress").glob("*.json")):
        shutil.copy(p, t12 / "progress" / p.name)
    rels = [T.AMENDMENTS_REL] + ([T.REGISTRY_REL, T.REGISTRY_PIN_REL, T.LEANS_REL] if registry else [])
    for rel in rels:
        (t12 / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / T12_T / rel, t12 / rel)
    (d / "scripts").mkdir()
    (d / "scripts" / SCRATCH_BUILDER_T).write_text("# a stand-in writer script of the scratch tree\n", encoding="utf-8")
    return d


@contextlib.contextmanager
def bound(Tm, tree: Path):
    """The tables module's T12 re-bound to a scratch tree: a lost guard can write nowhere else."""
    old, Tm._t12 = Tm._t12, (lambda: tree / T12_T)
    try:
        yield tree / T12_T
    finally:
        Tm._t12 = old


def plain_frame() -> pd.DataFrame:
    return pd.DataFrame({"symbol": ["B", "A", "A"], "entry_close_ms": np.array([3, 2, 1], dtype=np.int64),
                         "x": [1.0 / 3.0, 2.0 / 3.0, 0.1 + 0.2]})


def guard_cases(Tm, t12: Path, det: Path) -> tuple:
    """(refusals, controls) on ONE tables module: refusals = (case, detector, thunk) the module must
    HALT on, naming the detector; controls = (case, thunk -> problems) it must accept."""
    meta, key, frame = meta_t(), list(ROWS_KEY_T), plain_frame()
    reg, away = t12 / "regbooks" / REG_T, t12.parent / "elsewhere"
    src = t12.parents[1] / "scripts" / SCRATCH_BUILDER_T
    W, K = {"t": "0" * 64}, {"t": ["symbol"]}
    dup = pd.concat([frame, frame.iloc[[0]]], ignore_index=True)

    def collared(df=frame):
        return Tm.collar(df, CI_T[3], 0)

    def put_of(sub: str):
        return Tm.make_put(det / sub, meta, "4h")[0]

    def arm(d, name="scored", df=frame, kind="scored", m=meta, lens="4h"):
        return Tm.put_regbook(d, name, df, meta=m, lens=lens, kind=kind)

    def man(root, **kw):
        a = dict(source_script=src, sha=W, keys=K, skipped_empty=[], as_of=PIN_ISO_T, input_sha={}, pins={})
        a.update(kw)
        return Tm.write_manifest(root, **a)

    def with_argv(args, thunk):
        with argv(args):
            return thunk()

    refusals = [
        ("make_put: a root outside T12", "TABLES-ROOT", lambda: Tm.make_put(away / "books", meta, "4h")),
        ("make_put: a root under regbooks/", "TABLES-UNDER-REGBOOKS", lambda: Tm.make_put(reg, meta, "4h")),
        ("make_put: a root inside a quarantine", "TABLES-ROOT",
         lambda: Tm.make_put(t12 / "_det_partial_20261009T0000Z" / "books", meta, "4h")),
        ("make_put: a --root=DIR on the command line of a script that is no fixture suite", "TABLES-ROOT",
         lambda: with_argv(["tierc12_books.py", f"--root={away}"], lambda: Tm.make_put(away / "books", meta, "4h"))),
        ("make_put: the lens 15m (a key of the shim's own table, not of the lineage's)", "TABLES-LENS",
         lambda: Tm.make_put(det / "g", meta, "15m")),
        ("make_put: the lens 3h", "TABLES-LENS", lambda: Tm.make_put(det / "g", meta, "3h")),
        ("put: a table name with a path in it", "TABLES-NAME", lambda: put_of("g")(collared(), "regbooks/x", key)),
        ("put: an empty key", "TABLES-KEY", lambda: put_of("g")(collared(), "t", [])),
        ("put: a key naming an absent column", "TABLES-KEY", lambda: put_of("g")(collared(), "t", ["symbol", "nope"])),
        ("put: a frame without the collar", "TABLES-COLLAR", lambda: put_of("g")(frame, "t", key)),
        ("put: a duplicated key", "HALT (F-KEY)", lambda: put_of("g")(collared(dup), "t", key)),
        ("put: a per-table meta_ without substrate", "TABLES-META",
         lambda: put_of("g")(collared(), "t", key, meta_={k: v for k, v in meta.items() if k != "substrate"})),
        ("put_regbook: a root under T12/books/", "TABLES-NOT-REGBOOK", lambda: arm(t12 / "books")),
        ("put_regbook: regbooks/<no registration id>/", "TABLES-NOT-REGBOOK", lambda: arm(t12 / "regbooks" / "P-NONE-0")),
        ("put_regbook: a root outside T12", "TABLES-ROOT", lambda: arm(away / "regbooks" / REG_T)),
        ("put_regbook: a kind outside the five", "TABLES-KIND", lambda: arm(reg, kind="twin")),
        ("put_regbook: the arm `scored` handed as kind base", "TABLES-KIND", lambda: arm(reg, kind="base")),
        ("put_regbook: the arm `tierE__x` handed as kind strip", "TABLES-KIND",
         lambda: arm(reg, name="tierE__x", df=frame.assign(arm="scored"), kind="strip")),
        ("put_regbook: an arm name outside the grammar", "TABLES-KIND",
         lambda: arm(reg, name="tierE__Bad-Name", kind="tierE")),
        ("put_regbook: a duplicated key", "HALT (F-KEY)", lambda: arm(reg, df=dup)),
        ("put_regbook: a strip without its arm column", "TABLES-KEY", lambda: arm(reg, name="strip", kind="strip")),
        ("put_regbook: a frame that arrives stamped", "TABLES-STAMP",
         lambda: arm(reg, df=E.TP.stamp_n(frame, meta, "4h"))),
        ("put_regbook: a registered arm that arrives collared", "TABLES-COLLAR", lambda: arm(reg, df=collared())),
        ("put_regbook: a meta without substrate", "TABLES-META",
         lambda: arm(reg, m={k: v for k, v in meta.items() if k != "substrate"})),
        ("put_regbook: the lens 15m", "TABLES-LENS", lambda: arm(reg, lens="15m")),
        ("write_manifest: a root outside T12", "TABLES-ROOT", lambda: man(away / "books")),
        ("write_manifest: as_of a third instant", "MANIFEST-ASOF", lambda: man(t12 / "books", as_of=THIRD_ISO_T)),
        ("write_manifest: an elapsed_s key", "MANIFEST-CLOCK", lambda: man(t12 / "books", extra={"elapsed_s": 1.5})),
        ("write_manifest: the corridor meta's wall_clock_at_run, nested", "MANIFEST-CLOCK",
         lambda: man(t12 / "books", extra={"corridor": {"wall_clock_at_run": PIN_ISO_T}})),
        ("write_manifest: a worker count", "MANIFEST-CLOCK", lambda: man(t12 / "books", extra={"n_workers": 6})),
        ("write_manifest: a table with a content sha and no declared key", "MANIFEST-KEYS",
         lambda: man(t12 / "books", keys={})),
        ("write_manifest: a table both written and skipped", "MANIFEST-KEYS",
         lambda: man(t12 / "books", skipped_empty=["t"])),
        ("write_manifest: a skipped arm in a regbook directory", "MANIFEST-SKIPPED",
         lambda: man(reg, skipped_empty=["tierE__empty"])),
        ("write_manifest: a source_script that is no scripts/tierc12_*.py", "MANIFEST-SOURCE",
         lambda: man(t12 / "books", source_script=t12 / T.AMENDMENTS_REL)),
        ("write_manifest: a pin name that is no row of the register", "PIN-UNKNOWN",
         lambda: man(t12 / "books", pins={"scalp.rr_min": "1.5"})),
        ("write_manifest: an amendment id with no heading on file", "MANIFEST-AMENDMENT",
         lambda: man(t12 / "books", amendments=["AM-0"])),
        ("write_manifest: `extra` shadowing the manifest's own key", "MANIFEST-EXTRA",
         lambda: man(t12 / "books", extra={"registry_head": "0" * 64})),
        ("write_manifest: a record id for a directory that is not shared", "MANIFEST-RECORD",
         lambda: man(t12 / "books", record=SHARED_RECORD_T)),
        ("write_manifest: the shared directory va/stamps without its record id", "MANIFEST-RECORD",
         lambda: man(t12.joinpath(*SHARED_T))),
        ("write_manifest: a worker read set that is no mapping", "READ-SET",
         lambda: man(t12 / "books", worker_read_sets=[["klines/BTCUSDT_4h.parquet"]])),
        ("write_manifest: a NaN in the document", "MANIFEST-JSON",
         lambda: man(t12 / "books", extra={"worst": float("nan")})),
    ]
    refusals += [(f"make_put: a meta without {k}", "TABLES-META",
                  (lambda k=k: Tm.make_put(det / "g", {a: b for a, b in meta.items() if a != k}, "4h")))
                 for k in REQUIRED_META_T]

    def c_t12():
        got = Tm.make_put(t12 / "books", meta, "4h")
        return [] if len(got) == 4 else ["make_put does not return (put, W, K, SK)"]

    def c_fixture_root():
        with argv([SUITE.name, f"--root={away}"]):
            Tm.make_put(away / "books", meta, "4h")
        return []

    def c_put():
        root = det / "tables"
        put, W_, K_, SK_ = Tm.make_put(root, meta, "4h")
        put(collared(), "t", key)
        put(frame.iloc[:0], "t_empty", key)
        back = pd.read_parquet(root / "t.parquet")
        bad = []
        if tuple(back.columns) != ("symbol", "entry_close_ms", "x") + COLLAR_COLS_T + AS_OF_T:
            bad.append("the columns are not the frame's, the collar, the nine stamps")
        if bool(back[[c for c in AS_OF_T if c in back.columns]].isna().any().any()):
            bad.append("a null stamp")
        if back["symbol"].tolist() != ["A", "A", "B"] or back["entry_close_ms"].tolist() != [1, 2, 3]:
            bad.append("the rows are not mergesorted on the key")
        if back["x"].tolist() != [round(0.1 + 0.2, nd()), round(2.0 / 3.0, nd()), round(1.0 / 3.0, nd())]:
            bad.append("the floats are not at the lineage's decimals")
        if own_sha(back) != W_.get("t") or K_.get("t") != key:
            bad.append("W / K do not carry the table's content sha and key")
        if list(SK_) != ["t_empty"] or (root / "t_empty.parquet").exists():
            bad.append("an empty frame was not skipped and listed")
        return bad

    def c_regbook():
        bad = []
        for name, kind in ARM_KINDS_T:
            got = arm(reg, name=name, df=frame.assign(arm="scored") if kind == "strip" else frame, kind=kind)
            back = pd.read_parquet(reg / f"{name}.parquet")
            worn = tuple(c for c in back.columns if c in COLLAR_COLS_T)
            if worn != (COLLAR_COLS_T if kind in COLLARED_KINDS_T else ()):
                bad.append(f"{name}: the collar is not `iff kind is strip or tierE`")
            if [c for c in AS_OF_T if c not in back.columns] or got["n"] != len(back) \
                    or Path(got["path"]).resolve() != (reg / f"{name}.parquet").resolve():
                bad.append(f"{name}: stamps, n or path")
        arm(reg / "_det_TC12-ENV" / "seed_1")
        if not (reg / "_det_TC12-ENV" / "seed_1" / "scored.parquet").is_file():
            bad.append("the regbook directory's F-DET twin was not written")
        return bad

    def c_manifest():
        doc = man(t12 / "books", source_script=f"scripts/{SCRATCH_BUILDER_T}")
        raw = (t12 / "books" / "build_manifest.json").read_bytes()
        pin = json.loads((ROOT / T12_T / T.REGISTRY_PIN_REL).read_text(encoding="utf-8"))
        want = {"registry_head": pin["head"],
                "registrations_sha256": FX.sha_bytes((ROOT / T12_T / T.REGISTRY_REL).read_bytes()),
                "leans_sha256": FX.sha_bytes((ROOT / T12_T / T.LEANS_REL).read_bytes()),
                "contract_sha256": PG.contract_of_record(ROOT)["prefix_sha256"], "seed": PINS.pin("seed"),
                "substrate": SNAPSHOT_NAME_T, "as_of": PIN_ISO_T, "source_script": f"scripts/{SCRATCH_BUILDER_T}"}
        bad = [f"{k} is not read from the files" for k, v in sorted(want.items()) if doc.get(k) != v]
        if tuple(sorted(doc)) != MANIFEST_KEYS_T:
            bad.append("the manifest's keys are not the typed sixteen")
        if raw != (json.dumps(json.loads(raw), indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"):
            bad.append("the manifest is not sorted-key JSON with a trailing newline")
        if not (t12 / "books" / "READ_SET.json").is_file():
            bad.append("no READ_SET.json beside the manifest")
        shared = t12.joinpath(*SHARED_T)
        man(shared, record=SHARED_RECORD_T)
        if not (shared / f"READ_SET_{SHARED_RECORD_T}.json").is_file() or (shared / "READ_SET.json").exists():
            bad.append("a shared directory's open log is not READ_SET_<record id>.json")
        return bad

    controls = [("make_put under T12 returns (put, W, K, SK)", c_t12),
                ("make_put under a fixture's --root", c_fixture_root),
                ("put under a _det_* twin root: stamped, collared, rounded, sorted; an empty frame skipped", c_put),
                ("put_regbook under regbooks/<id>/ for every kind, and into its twin directory", c_regbook),
                ("write_manifest: the registry stamps read from the files; a shared directory's open log", c_manifest)]
    return refusals, controls


def guard_findings(Tm) -> list:
    """(c) on one tables module — every refusal case HALTs by its named detector, every control is
    accepted.  GUARD-ACCEPTS · GUARD-WRONG · GUARD-CRASH · GUARD-REFUSES · GUARD-CONTROL."""
    out, tree, bare, det = [], scratch_tree(), scratch_tree(registry=False), det_root()
    with argv([SUITE.name]), quiet():
        with bound(Tm, tree) as t12:
            refusals, controls = guard_cases(Tm, t12, det)
            for name, want, thunk in refusals:
                try:
                    thunk()
                except SystemExit as e:
                    if want not in str(e):
                        out.append(f"GUARD-WRONG {name}: refused, but not as {want} ({scrub(e)[:140]})")
                    continue
                except Exception as e:
                    out.append(f"GUARD-CRASH {name}: {type(e).__name__} instead of a HALT ({scrub(e)[:140]})")
                    continue
                out.append(f"GUARD-ACCEPTS {name}")
            for name, thunk in controls:
                try:
                    out += [f"GUARD-CONTROL {name}: {b}" for b in thunk()]
                except SystemExit as e:
                    out.append(f"GUARD-REFUSES {name}: {scrub(e)[:140]}")
        with bound(Tm, bare) as t12:
            absent = [("put_regbook: the registry absent",
                       lambda: Tm.put_regbook(t12 / "regbooks" / REG_T, "scored", plain_frame(), meta=meta_t(),
                                              lens="4h", kind="scored")),
                      ("write_manifest: the registry absent",
                       lambda: Tm.write_manifest(t12 / "books", source_script=f"scripts/{SCRATCH_BUILDER_T}",
                                                 sha={}, keys={}, skipped_empty=[], as_of=PIN_ISO_T, input_sha={},
                                                 pins={}))]
            for name, thunk in absent:
                try:
                    thunk()
                    out.append(f"GUARD-ACCEPTS {name}")
                except SystemExit as e:
                    if "TABLES-REGISTRY" not in str(e):
                        out.append(f"GUARD-WRONG {name}: refused, but not as TABLES-REGISTRY ({scrub(e)[:140]})")
    CTX["n_guard"] = (len(refusals) + len(absent), len(controls))
    return out


# the guards a shadow copy loses, one at a time: (plant, the case it must then accept, the mutation)
GUARD_PLANTS_T = (
    ("`put` called with a root under regbooks/, in a copy without that refusal",
     "make_put: a root under regbooks/",
     ('    if REGBOOKS in root.parts:\n        halt("TABLES-UNDER-REGBOOKS"',
      '    if False:\n        halt("TABLES-UNDER-REGBOOKS"')),
    ("`put_regbook` called with a root under T12/books/, in a copy without the directory law",
     "put_regbook: a root under T12/books/",
     ("    if n < 2 or parts[n - 2] != REGBOOKS or parts[n - 1] not in ids:", "    if False:")),
    ("a meta without substrate, in a copy without the meta law", "make_put: a meta without substrate",
     ("    lack = [k for k in REQUIRED_META if not isinstance(meta, dict) or meta.get(k) is None]", "    lack = []")),
    ("an unknown lens, in a copy without the lens law", "make_put: the lens 3h",
     ('    if lens not in E.TP.LENS_MS:\n        halt("TABLES-LENS"', '    if False:\n        halt("TABLES-LENS"')),
    ("a root outside T12, in a copy whose root law accepts everything", "make_put: a root outside T12",
     ('    halt("TABLES-ROOT", f"{who}: {p} resolves neither under',
      '    return p\n    halt("TABLES-ROOT", f"{who}: {p} resolves neither under')),
    ("a kind at odds with the arm's name, in a copy without the kind law",
     "put_regbook: the arm `scored` handed as kind base",
     ("    if kind not in KINDS_T or kind_of(arm) != kind:", "    if False:")),
    ("a duplicated key, in a copy of put_regbook without its key assertion", "put_regbook: a duplicated key",
     ('    E.TB.assert_key(d, key, f"{reg_id}/{arm}")\n', "")),
    ("a collar-less table, in a copy of put without the collar law", "put: a frame without the collar",
     ("            bad = collar_findings(df)\n", "            bad = []\n")),
)


def c_break():
    return FX.plants([(name, f"GUARD-ACCEPTS {case}",
                       (lambda case=case, mut=mut: said(guard_findings(shadow(TABLES_T, mut)),
                                                        f"GUARD-ACCEPTS {case}", "the writer no longer refuses it")))
                      for name, case, mut in GUARD_PLANTS_T])


def c_real():
    f = guard_findings(T)
    n_ref, n_ctl = CTX["n_guard"]
    live = []
    if T._t12() != Path(E.OUT) or Path(E.OUT).resolve() != (ROOT / T12_T).resolve():
        live.append("GUARD-BINDING: the tables module's T12 is not the shim's OUT, this tree's research_outputs/tierc12")
    with quiet():
        T.make_put(Path(E.OUT) / "books", meta_t(), "4h")          # accepted; make_put itself writes nothing
        try:
            T.make_put(ROOT / "research_outputs" / "tierc11" / "books", meta_t(), "4h")
            live.append("GUARD-ACCEPTS make_put: a root under research_outputs/tierc11 (the live binding)")
        except SystemExit as e:
            live += [] if "TABLES-ROOT" in str(e) else [f"GUARD-WRONG the live binding: {scrub(e)[:140]}"]
    f += live
    return (not f), (
        f"{n_ref} refusal cases, each a HALT naming its detector — make_put: a root outside T12, under regbooks/, "
        f"inside a quarantine, a --root of a non-fixture script, each of the {len(REQUIRED_META_T)} required meta "
        f"keys absent, the lenses 15m and 3h; put: a pathed name, an empty or absent key, no collar, a duplicated "
        f"key, a bad per-table meta; put_regbook: a root under T12/books/, a directory that is no registration "
        f"id, a root outside T12, a kind outside {list(KINDS_T)} or at odds with the arm's name, a duplicated key, "
        f"a strip without `arm`, a frame arriving stamped or collared, a bad meta or lens, the registry absent; "
        f"write_manifest: the registry absent, a third instant, three clock keys, sha without key, a skipped "
        f"regbook arm, a foreign source_script, an unknown pin, an unfiled amendment, a shadowed key, the shared-"
        f"directory record law, a malformed worker read set, a NaN — and {n_ctl} controls accepted: make_put under "
        f"T12 and under a fixture's --root; put under a _det_* root (stamped, collared, rounded to "
        f"{nd()} dp, mergesorted, an empty frame skipped and listed); put_regbook for every kind and into its "
        f"twin directory (the collar iff strip or tierE); the manifest's registry_head / registrations_sha256 / "
        f"leans_sha256 / contract prefix sha read from the files, sixteen sorted keys, READ_SET beside it. The "
        f"cases ran with the module's T12 re-bound to a scratch tree; the live binding is the shim's OUT and "
        f"refuses a root under research_outputs/tierc11" + tail(f))


# ═══════════════════════════════════════════════════════ F-WARRANTY [d AST]
def _outer(parents: dict, node) -> str:
    """The MODULE-LEVEL function a node stands in (`<module>` outside any)."""
    name = "<module>"
    while node in parents:
        node = parents[node]
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            name = node.name
    return name


def _called(call: ast.Call) -> str:
    f = call.func
    return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")


def _receiver(call: ast.Call) -> str:
    """The last name of the receiver chain (`E.TP.make_put` -> TP; `df.to_parquet` -> df)."""
    v = call.func.value if isinstance(call.func, ast.Attribute) else None
    return v.id if isinstance(v, ast.Name) else v.attr if isinstance(v, ast.Attribute) else ""


def ast_findings(sources: dict) -> list:
    """(d) over {stem: text} of non-fixture sources.  WARRANTY-IMPORT · WARRANTY-WRITER ·
    WARRANTY-REGISTRY · WARRANTY-CALLER · WARRANTY-SUBSTRATE."""
    out = []
    for mod in sorted(sources):
        tree = ast.parse(sources[mod])
        parents = {c: p for p in ast.walk(tree) for c in ast.iter_child_nodes(p)}
        names = []
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                names += [a.name for a in n.names]
            elif isinstance(n, ast.ImportFrom) and n.module:
                names += [n.module] + [f"{n.module}.{a.name}" for a in n.names]
            elif isinstance(n, ast.Call) and _called(n) in DYN_IMPORTS_T and n.args \
                    and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str):
                names.append(n.args[0].value)
        if mod != SHIM_T and any(x == PANEL_NAME_T or x.startswith(PANEL_NAME_T + ".") for x in names):
            out.append(f"WARRANTY-IMPORT {mod}: imports {PANEL_NAME_T} — the env door is the ONE module that does")
        sites = {k: [] for k in TABLE_SITES_T}
        for n in [n for n in ast.walk(tree) if isinstance(n, ast.Call)]:
            fn, where = _called(n), _outer(parents, n)
            lineage = _receiver(n) in LINEAGE_ALIASES_T
            if fn in ("to_parquet", "write_table") or (fn in ("make_put", "stamp_n") and lineage):
                sites[fn].append(where)
                if (mod, where) not in TABLE_SITES_T[fn] and (fn, mod, where) != ("to_parquet",) + SUBSTRATE_SITE_T:
                    out.append(f"WARRANTY-WRITER {mod}.{where}: calls {fn} outside the wrapper's two writers")
            if fn in REGISTRY_DOORS_T and _receiver(n) == PANEL_ALIAS_T:
                out.append(f"WARRANTY-REGISTRY {mod}.{where}: calls the panel's registry door {fn}")
            if fn == "put_regbook" and (mod, where) != CALLER_T:
                out.append(f"WARRANTY-CALLER {mod}.{where}: calls put_regbook — its only caller is "
                           f"{CALLER_T[0]}.{CALLER_T[1]}")
            if fn == SUBSTRATE_SITE_T[1] and not (
                    mod == SUBSTRATE_SITE_T[0] and len(n.args) == 2 and isinstance(n.args[1], ast.Call)
                    and _called(n.args[1]) == SUBSTRATE_PATH_T):
                out.append(f"WARRANTY-SUBSTRATE {mod}.{where}: the substrate's tape writer is handed a path that "
                           f"is not {SUBSTRATE_PATH_T}(…) — a tape of the snapshot")
        if mod == TABLES_T and sites["to_parquet"] != [CALLER_SITE_T]:
            out.append(f"WARRANTY-WRITER {mod}: holds `.to_parquet` in {sites['to_parquet']} — not the ONE site, "
                       f"{CALLER_SITE_T}")
        if mod == SUBSTRATE_SITE_T[0] and sites["to_parquet"] != [SUBSTRATE_SITE_T[1]]:
            out.append(f"WARRANTY-SUBSTRATE {mod}: holds `.to_parquet` in {sites['to_parquet']} — not the one "
                       f"substrate site, {SUBSTRATE_SITE_T[1]}")
    return out


CALLER_SITE_T = "put_regbook"
BUILDER_T = "tierc12_zz_builder"
BUILDER_HEAD = ('"""a shadow builder (planted in memory; never a source of record)."""\n'
                "import tierc12_env as E\nimport tierc12_tables as T\n\n\n")
REGBOOK_SHADOW = ('"""a shadow regbook interface (in memory): the lawful caller."""\n'
                  "import tierc12_tables as T\n\n\ndef write_arm(reg_dir, arm, df, *, meta, lens, sidecar):\n"
                  "    return T.put_regbook(reg_dir, arm, df, meta=meta, lens=lens, kind=sidecar['kind'])\n")


def d_break():
    base = CTX["scope"]
    held = set(ast_findings(base))
    if set(ast_findings({**base, CALLER_T[0]: REGBOOK_SHADOW})) - held:
        raise RuntimeError("the control — tierc12_regbook.write_arm calling put_regbook — is not GREEN")

    def added(over: dict):
        return [x for x in ast_findings({**base, **over}) if x not in held]

    def builder(body: str):
        return {BUILDER_T: BUILDER_HEAD + body}

    tables, data = base[TABLES_T], base[SUBSTRATE_SITE_T[0]]
    return FX.plants([
        ("a `df.to_parquet(…)` bypass in a shadow builder", "WARRANTY-WRITER",
         lambda: said(added(builder("def build(df, root):\n    df.to_parquet(root / 't.parquet', index=False)\n")),
                      "WARRANTY-WRITER", "a parquet written outside the wrapper's two writers")),
        ("`E.TB.write_table(…)` called by a shadow builder", "WARRANTY-WRITER",
         lambda: said(added(builder("def build(df, key, root):\n    return E.TB.write_table(df, 't', key, root)\n")),
                      "WARRANTY-WRITER", "the lineage's table writer reached outside the wrapper")),
        ("`E.TP.make_put(…)` called by a shadow builder, past the wrapper's guards", "WARRANTY-WRITER",
         lambda: said(added(builder("def build(root, meta):\n    return E.TP.make_put(root, meta, '4h')\n")),
                      "WARRANTY-WRITER", "the lineage's put factory reached outside the wrapper")),
        ("`E.TP.stamp_n(…)` called by a shadow builder", "WARRANTY-WRITER",
         lambda: said(added(builder("def build(df, meta):\n    return E.TP.stamp_n(df, meta, '4h')\n")),
                      "WARRANTY-WRITER", "the stamps reached outside the two writers")),
        ("`import tierc10_panel as TP` in a shadow builder", "WARRANTY-IMPORT",
         lambda: said(added(builder("import tierc10_panel as TP\n")), "WARRANTY-IMPORT",
                      "a second module imports the panel")),
        ("`E.TP.register(…)` called by a shadow builder", "WARRANTY-REGISTRY",
         lambda: said(added(builder("def file(spec):\n    return E.TP.register(spec)\n")), "WARRANTY-REGISTRY",
                      "a registry door of the panel is called")),
        ("`T.put_regbook(…)` called by a shadow stage builder", "WARRANTY-CALLER",
         lambda: said(added(builder("def build(d, arm, df, meta):\n    return T.put_regbook(d, arm, df, meta=meta, "
                                    "lens='4h', kind='scored')\n")), "WARRANTY-CALLER",
                      "put_regbook has a caller other than tierc12_regbook.write_arm")),
        ("a third writer added to a copy of the wrapper", "WARRANTY-WRITER",
         lambda: said(added({TABLES_T: tables + "\n\ndef put_fast(df, p):\n    df.to_parquet(p)\n"}),
                      "WARRANTY-WRITER", "the wrapper holds a second `.to_parquet` site")),
        ("a second `.to_parquet` site in a copy of the Stage D source", "WARRANTY-SUBSTRATE",
         lambda: said(added({SUBSTRATE_SITE_T[0]: data + "\n\ndef dump(df, p):\n    df.to_parquet(p)\n"}),
                      "WARRANTY-SUBSTRATE", "the substrate's source holds a second parquet site")),
        ("the substrate's tape writer handed a table path in a copy of the Stage D source", "WARRANTY-SUBSTRATE",
         lambda: said(added({SUBSTRATE_SITE_T[0]: data + "\n\ndef leak(df, out):\n    return _write_if_changed(df, "
                                                         "out / 't.parquet')\n"}),
                      "WARRANTY-SUBSTRATE", "the tape writer is handed a path that is no tape of the snapshot")),
    ])


def d_real():
    base = CTX["scope"]
    f = ast_findings(base)
    control = [x for x in ast_findings({**base, CALLER_T[0]: REGBOOK_SHADOW}) if x not in f]
    FX.clock(f"F-WARRANTY [d]: {len(base)} non-fixture source(s) in scope at {STAGE_T}: {sorted(base)}")
    return (not f and not control), (
        f"by AST over every non-fixture scripts/tierc12_*.py in scope at {STAGE_T} (the scripts the records up to "
        f"{STAGE_T} name; AM-31's scope law): no source but {SHIM_T} imports {PANEL_NAME_T}, statically or by a "
        f"constant-string dynamic import; `.to_parquet` stands at ONE site of the tier's tables, "
        f"{TABLES_T}.put_regbook, and `write_table` is called nowhere (the 6-dp writer is the lineage's own put "
        f"closure, reached through E.TP.make_put inside {TABLES_T}.make_put and nowhere else); E.TP.stamp_n is "
        f"called inside put_regbook only; no call of a panel registry door {list(REGISTRY_DOORS_T)}; put_regbook "
        f"has no caller but {CALLER_T[0]}.{CALLER_T[1]} (filed at TC12-ENV.score-build — control GREEN: a shadow "
        f"of that caller raises no finding). DISCLOSED, typed and held "
        f"narrow: {SUBSTRATE_SITE_T[0]}.{SUBSTRATE_SITE_T[1]} — Stage D's VERBATIM port of TC11's tape writer — is "
        f"the one other `.to_parquet` in TC12 code; it writes a derived lens TAPE of the snapshot (its every call "
        f"is handed {SUBSTRATE_PATH_T}(…)), never a table of the tier, and a second site or another path is RED"
        + tail(f + control))


# ═══════════════════════════════════════════════════════ F-WARRANTY [e FULL-FLOAT]
def ff_frame() -> pd.DataFrame:
    """Floats a rounding writer cannot keep: seeded draws at full precision and the edge cases."""
    rng = FX.stream(np, PINS.pin("seed"), TAG, "F-WARRANTY [e FULL-FLOAT]")
    a, b = rng.standard_normal(N_FF_T) / 3.0, rng.standard_normal(N_FF_T) * 1e-9
    a[:6] = [0.1 + 0.2, 1.0 / 3.0, 5e-324, -0.0, 1e300, 2.0 / 3.0]
    b[:2] = [np.nan, np.nextafter(1.0, 2.0)]
    i = np.arange(N_FF_T)
    return pd.DataFrame({"symbol": [HOME_T[k % len(HOME_T)] for k in i],
                         "entry_close_ms": (STEP_T["4h"] * (N_FF_T - i)).astype(np.int64), "x_a": a, "x_b": b})


def full_float_findings(Tm) -> list:
    """(e) on one tables module: an arm read back bit for bit; a zero-row arm on file, full schema."""
    reg, frame, out = det_root() / "regbooks" / REG_T, ff_frame(), []
    with quiet():
        got = Tm.put_regbook(reg, "scored", frame, meta=meta_t(), lens="4h", kind="scored")
        full = Tm.put_regbook(reg, "tierE__full", frame, meta=meta_t(), lens="4h", kind="tierE")
        none = Tm.put_regbook(reg, "tierE__empty", frame.iloc[:0], meta=meta_t(), lens="4h", kind="tierE")
    back = pd.read_parquet(reg / "scored.parquet")
    order = np.lexsort((frame["entry_close_ms"].to_numpy(), frame["symbol"].to_numpy().astype(str)))   # own sort
    want = frame.iloc[order].reset_index(drop=True)
    if back["symbol"].tolist() != want["symbol"].tolist() \
            or back["entry_close_ms"].tolist() != want["entry_close_ms"].tolist():
        out.append("FULL-FLOAT: the arm read back is not the frame's rows in key order")
    else:
        for c in ("x_a", "x_b"):
            k = int((back[c].to_numpy().view(np.uint64) != want[c].to_numpy().view(np.uint64)).sum())
            if k:
                out.append(f"FULL-FLOAT: {c} differs from the frame handed in on {k} of {len(want)} float bit patterns")
    if got["n"] != len(frame) or got["content_sha"] != own_sha(back):
        out.append("FULL-FLOAT: the writer's n / content_sha are not the arm's as read back")
    p = reg / "tierE__empty.parquet"
    if not p.is_file():
        out.append("REGBOOK-EMPTY: a zero-row frame left no file")
    else:
        empty, ref = pd.read_parquet(p), pd.read_parquet(reg / "tierE__full.parquet")
        if len(empty) or list(empty.columns) != list(ref.columns) or none.get("n") != 0 \
                or [str(t) for t in empty.dtypes] != [str(t) for t in ref.dtypes]:
            out.append("REGBOOK-EMPTY: the zero-row arm does not carry the full schema of a filled arm "
                       "(columns, dtypes, the nine stamps, the collar)")
    if full["n"] != len(frame):
        out.append("FULL-FLOAT: the collared arm lost rows")
    return out


ROUND_MUT_T = ("    sha = E.TB._content_sha(d)\n    reg_dir.mkdir(parents=True, exist_ok=True)",
               "    d = E.TB._round_floats(d)\n    sha = E.TB._content_sha(d)\n    reg_dir.mkdir(parents=True, exist_ok=True)")
SKIP_MUT_T = ('    reg_id = _regbook_id(reg_dir, registry()["registration_ids"])\n',
              '    reg_id = _regbook_id(reg_dir, registry()["registration_ids"])\n'
              '    if not len(df):\n        return {"path": "", "content_sha": "", "n": 0}\n')


def e_break():
    return FX.plants([
        ("`_round_floats` applied inside a put_regbook copy", "FULL-FLOAT",
         lambda: said(full_float_findings(shadow(TABLES_T, ROUND_MUT_T)), "FULL-FLOAT",
                      "the arm read back differs from the frame handed in on float bits")),
        ("a put_regbook copy that skips an empty frame (the lineage's law, which stops at regbooks/)",
         "REGBOOK-EMPTY", lambda: said(full_float_findings(shadow(TABLES_T, SKIP_MUT_T)), "REGBOOK-EMPTY",
                                       "a zero-row frame left no file")),
    ])


def e_real():
    f = full_float_findings(T)
    return (not f), (
        f"an arm of n = {N_FF_T} seeded rows (stream default_rng([seed, crc32(\"{TAG}|F-WARRANTY [e FULL-FLOAT]\")]); "
        f"draws at full precision beside 0.1 + 0.2, 1/3, the smallest subnormal, -0.0, 1e300, a NaN and the float "
        f"after 1.0) written by put_regbook and read back: rows in (symbol, entry_close_ms) order by this suite's "
        f"own lexsort, EVERY float bit pattern equal, n and content_sha equal to this suite's own hash of the arm "
        f"read back; a zero-row frame leaves a file with the columns and dtypes of a filled arm, the nine stamps "
        f"and the collar" + tail(f))


# ═══════════════════════════════════════════════════════ F-WARRANTY [f OPEN-LOG]
def open_log_findings(raw: bytes, twins: list) -> list:
    """(f) on one READ_SET.json (bytes) and its twins' — OPEN-LOG (a worker's path omitted) ·
    OPEN-LOG-TWIN · OPEN-LOG-LEDGER · OPEN-LOG-LICENCE."""
    doc, out = json.loads(raw), []
    held = [p for v in doc.values() if isinstance(v, list) for p in v if isinstance(p, str)]
    lost = [p for p in WORKER_PATHS_T if p not in doc.get("tc12-snapshot", [])]
    if lost:
        out.append(f"OPEN-LOG: READ_SET.json omits path(s) a spawn worker opened: {lost}")
    if any(raw != t for t in twins):
        out.append("OPEN-LOG-TWIN: READ_SET.json differs from its F-DET twin's")
    if any(p.startswith(LEDGER_PREFIX_T) for p in doc.get("tc12-record", [])) or LEDGER_PREFIX_T not in held:
        out.append("OPEN-LOG-LEDGER: the record ledger's paths are filed, or the exclusion is not stated")
    if doc.get("licence_reads") != [LICENCE_T]:
        out.append(f"OPEN-LOG-LICENCE: licence_reads {doc.get('licence_reads')} is not the one call, united")
    return out


MERGE_MUT_T = ("    doc = merge_read_sets([E.read_set(), *worker_read_sets])", "    doc = merge_read_sets([E.read_set()])")


def f_break():
    def dropped_at_merge():
        out = det_root() / "synthetic"
        if run_writer("tables", out, shadow_path=shadow_dir(TABLES_T, MERGE_MUT_T)) != 0:
            raise RuntimeError("the synthetic writer did not finish under the shadow helper")
        raw = (out / "READ_SET.json").read_bytes()
        return open_log_findings(raw, [raw])

    def twin_bent():
        raw = CTX["S_files"]["READ_SET.json"]
        doc = json.loads(raw)
        doc["tc12-snapshot"] = doc["tc12-snapshot"][1:]
        return open_log_findings(raw, [(json.dumps(doc, indent=2, sort_keys=True) + "\n").encode("utf-8")])

    return FX.plants([
        ("a worker's read set dropped at the merge in a shadow helper (the builder run with it)", "OPEN-LOG:",
         lambda: said(dropped_at_merge(), "OPEN-LOG:", "READ_SET.json omits the paths the spawn workers opened")),
        ("one path dropped from a twin's READ_SET.json", "OPEN-LOG-TWIN",
         lambda: said(twin_bent(), "OPEN-LOG-TWIN", "READ_SET.json differs from its F-DET twin's")),
    ])


def f_real():
    raw = CTX["S_files"]["READ_SET.json"]
    twins = [(d / "READ_SET.json").read_bytes() for _, d in CTX["S_twins"].values()]
    f = open_log_findings(raw, twins)
    return (not f), (
        f"the synthetic builder ran {len(WORKER_STEMS_T)} tasks in a spawn pool of {POOL_T}; each worker imported "
        f"the shim first, opened one tape and returned E.read_set() with its result; the manifest helper filed "
        f"READ_SET.json = the sorted union over the builder and its workers: it holds the {len(WORKER_PATHS_T)} "
        f"paths only a worker opened ({', '.join(WORKER_PATHS_T)}), is byte-identical in both F-DET twins, files "
        f"no path of the record ledger (the exclusion {LEDGER_PREFIX_T} is stated in the file) and holds the one "
        f"licence call handed twice, once" + tail(f))


# ═══════════════════════════════════════════════════════ F-ASOF [a] [b] [c]
def asof_tapes() -> dict:
    """{(stem, lens): the tape's bar OPENS} and the seeded instants of (a), drawn once, in tape order."""
    if "asof" not in CTX:
        rng = FX.stream(np, PINS.pin("seed"), TAG, "F-ASOF [a]")
        opens, inst = {}, {}
        for stem in HOME_T:
            for lens in LENSES_T:
                o = E.D.load_asof(stem, lens)["open_time"].to_numpy(np.int64)
                if len(o) <= N_HEAD_T or bool((np.diff(o) <= 0).any()):
                    raise RuntimeError(f"{stem} {lens}: the tape is too short or not strictly ascending")
                step = STEP_T[lens]
                draw = rng.integers(int(o[0]) - step, int(o[len(o) - 1]) + N_AFTER_T * step, size=N_DRAW_T)
                head = o[:N_HEAD_T] + step
                opens[(stem, lens)] = o
                inst[(stem, lens)] = np.concatenate([draw, head, head - 1]).astype(np.int64)
        CTX["asof"] = {"opens": opens, "inst": inst}
    return CTX["asof"]


def scan_last(closes: np.ndarray, q: int) -> int:
    """FROM SCRATCH: a linear pass over every close for the last one at or before q; -1 when none."""
    hit = np.flatnonzero(closes <= q)
    return int(hit[len(hit) - 1]) if len(hit) else -1


def asof_scan_findings(Am, stems=HOME_T) -> list:
    """(a) ASOF-SCAN: both forms against the linear scan, on the seeded instants of every tape."""
    tapes, out, n = asof_tapes(), [], 0
    if {k: int(v) for k, v in E.TP.LENS_MS.items()} != STEP_T:
        out.append(f"ASOF-STEP: E.TP.LENS_MS {dict(E.TP.LENS_MS)} is not the fixture-typed step table")
    for stem in stems:
        for lens in LENSES_T:
            o, inst = tapes["opens"][(stem, lens)], tapes["inst"][(stem, lens)]
            closes = o + STEP_T[lens]
            want = np.array([scan_last(closes, int(q)) for q in inst], dtype=np.int64)
            forms = (("asof_index", np.asarray(Am.asof_index(closes, inst))),
                     ("asof_index_open", np.asarray(Am.asof_index_open(o, lens, inst))),
                     ("asof_index on a scalar tau", np.array([int(Am.asof_index(closes, int(q)))
                                                              for q in inst[:N_SCALAR_T]])))
            for label, got in forms:
                bad = int((got != want[:len(got)]).sum()) if got.shape == want[:len(got)].shape else len(inst)
                if bad:
                    out.append(f"ASOF-SCAN {stem} {lens}: {label} differs from the linear scan for the last close "
                               f"<= tau at {bad} of {len(got)} instants")
            n += len(inst)
    CTX["n_asof_a"] = n
    return out


def asof_tie_findings(Am, stems=HOME_T) -> list:
    """(b) ASOF-TIE: at a tau equal to a higher-lens close, the lower-lens bar closing at tau."""
    tapes, out, n = asof_tapes(), [], 0
    for stem in stems:
        for i, lo in enumerate(LENSES_T):
            for hi in LENSES_T[i + 1:]:
                o_lo = tapes["opens"][(stem, lo)]
                c_lo, c_hi = o_lo + STEP_T[lo], tapes["opens"][(stem, hi)] + STEP_T[hi]
                tau, at, _ = np.intersect1d(c_lo, c_hi, assume_unique=True, return_indices=True)
                if not len(tau):
                    out.append(f"ASOF-TIE {stem} {lo}|{hi}: no {hi} close is a {lo} close — the leg has no subject")
                    continue
                bad = int((np.asarray(Am.asof_index(c_lo, tau)) != at).sum()) \
                    + int((np.asarray(Am.asof_index_open(o_lo, lo, tau)) != at).sum())
                if bad:
                    out.append(f"ASOF-TIE {stem} {lo}|{hi}: at {bad} of {len(tau)} ties the bar returned is not the "
                               f"{lo} bar closing at tau")
                n += len(tau)
    CTX["n_asof_b"] = n
    return out


def asof_cut_findings(Am, stems=HOME_T) -> list:
    """(c) ASOF-CUT, production against production: the join on the full tape against the join on the
    tape cut at tau (E.load_asof_at, fresh arrays), on the instants of (a)."""
    tapes, out, n_cut, n_past = asof_tapes(), [], 0, 0
    for stem in stems:
        for lens in LENSES_T:
            o, inst = tapes["opens"][(stem, lens)], tapes["inst"][(stem, lens)]
            full = np.asarray(Am.asof_index_open(o, lens, inst)).tolist()
            bad = 0
            for q, k in zip(inst.tolist(), full):
                if q > E.PIN_MS:                # past the pin no cut exists (the door HALTs): the whole tape is closed
                    n_past += 1
                    bad += k != len(o) - 1
                    continue
                cut = E.load_asof_at(stem, lens, int(q))["open_time"].to_numpy(np.int64)
                kc = int(Am.asof_index_open(cut, lens, int(q)))
                n_cut += 1
                bad += kc != k or kc != len(cut) - 1 or (k >= 0 and int(o[k]) != int(cut[kc]))
            if bad:
                out.append(f"ASOF-CUT {stem} {lens}: at {bad} of {len(inst)} instants the join on the full tape is "
                           f"not the join on the tape cut at tau (the cut's last bar)")
    CTX["n_asof_c"] = (n_cut, n_past)
    return out


LEFT_MUT_T = ('    return np.searchsorted(closes_ms, np.asarray(tau, dtype=np.int64), side="right") - 1',
              '    return np.searchsorted(closes_ms, np.asarray(tau, dtype=np.int64), side="left") - 1')
LATE_MUT_T = ('    return np.searchsorted(closes_ms, np.asarray(tau, dtype=np.int64), side="right") - 1',
              '    return np.searchsorted(closes_ms, np.asarray(tau, dtype=np.int64) + 1, side="right") - 1')
FORMING_MUT_T = ("    closes_ms = np.asarray(open_ms, dtype=np.int64) + E.TP.LENS_MS[lens]",
                 "    closes_ms = np.asarray(open_ms, dtype=np.int64)")


def asof_a_break():
    return FX.plants([
        ("`closes_ms = open_ms` inside the production function (the bar still forming is read)", "ASOF-SCAN",
         lambda: said(asof_scan_findings(shadow(ASOF_T, FORMING_MUT_T), QUICK_T), "ASOF-SCAN",
                      "the open-of-bar form differs from the linear scan")),
        ("an off-by-one inside the production function: a bar closing 1 ms after tau read as visible", "ASOF-SCAN",
         lambda: said(asof_scan_findings(shadow(ASOF_T, LATE_MUT_T), QUICK_T), "ASOF-SCAN",
                      "asof_index differs from the linear scan")),
    ])


def asof_a_real():
    f = asof_scan_findings(A)
    return (not f), (
        f"on {len(HOME_T)} home assets x {len(LENSES_T)} lenses = {len(HOME_T) * len(LENSES_T)} tapes "
        f"(E.D.load_asof), {N_DRAW_T + 2 * N_HEAD_T} instants each ({CTX['n_asof_a']} in all): asof_index(closes, "
        f"tau) with closes = open + this fixture's typed step, the open-of-bar form asof_index_open(open, lens, "
        f"tau), and the scalar form on the first {N_SCALAR_T}, each == a from-scratch linear pass over every close "
        f"for the last one <= tau (-1 before the first close); E.TP.LENS_MS == the typed step table" + tail(f))


def asof_b_break():
    return FX.plants([
        ('`side="left"` inside the production function', "ASOF-TIE",
         lambda: said(asof_tie_findings(shadow(ASOF_T, LEFT_MUT_T), QUICK_T), "ASOF-TIE",
                      "at a tie the bar returned is not the one closing at tau")),
    ])


def asof_b_real():
    f = asof_tie_findings(A)
    pairs = len(LENSES_T) * (len(LENSES_T) - 1) // 2
    return (not f), (
        f"on each home asset and each of the {pairs} (lower, higher) lens pairs, at EVERY tau that is both a "
        f"higher-lens close and a lower-lens close ({CTX['n_asof_b']} ties in all, found by intersecting the two "
        f"close arrays): asof_index and asof_index_open return the lower-lens bar CLOSING at tau — a bar closing "
        f"exactly at tau is visible" + tail(f))


def asof_c_break():
    return FX.plants([
        ("`closes_ms = open_ms` inside the production function (L-W.1's own sabotage)", "ASOF-CUT",
         lambda: said(asof_cut_findings(shadow(ASOF_T, FORMING_MUT_T), QUICK_T), "ASOF-CUT",
                      "the join on the full tape is not the join on the tape cut at tau")),
    ])


def asof_c_real():
    f = asof_cut_findings(A)
    n_cut, n_past = CTX["n_asof_c"]
    return (not f), (
        f"production against production on the instants of (a): for the {n_cut} instants at or before the pin, "
        f"asof_index_open on the FULL tape == asof_index_open on the tape cut at tau (E.load_asof_at, a fresh "
        f"frame per instant), which is that cut's last bar, the same open instant (-1 on an empty cut); for the "
        f"{n_past} instants past the pin no cut exists (the door HALTs) and the full tape's last bar is read"
        + tail(f))


# ═══════════════════════════════════════════════════════ F-COLLAR [MIRROR]
def rx_of(text: str, name: str) -> str:
    """The pattern of a module-level `NAME = re.compile("…", …)`, read from TEXT."""
    for n in ast.parse(text).body:
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in n.targets) \
                and isinstance(n.value, ast.Call) and n.value.args and isinstance(n.value.args[0], ast.Constant):
            return str(n.value.args[0].value)
    raise KeyError(f"no module-level re.compile assignment to {name!r}")


def collar_order(text: str, fn: str = "collar") -> tuple:
    """The string keys a function assigns into its frame, in source order, read from TEXT."""
    node = next(n for n in ast.parse(text).body if isinstance(n, ast.FunctionDef) and n.name == fn)
    hits = [(t.lineno, t.slice.value) for n in ast.walk(node) if isinstance(n, ast.Assign) for t in n.targets
            if isinstance(t, ast.Subscript) and isinstance(t.slice, ast.Constant) and isinstance(t.slice.value, str)]
    return tuple(v for _, v in sorted(hits))


def node_sha(text: str, name: str) -> str:
    """sha256(ast.dump(node)) of the last module-level assignment to `name` [L-0.24: by node, never by file]."""
    node = [n.value for n in ast.parse(text).body if isinstance(n, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == name for t in n.targets)]
    return FX.sha_bytes(ast.dump(node[len(node) - 1]).encode("utf-8"))


def mirror_refs() -> dict:
    """The referees, read as TEXT and never executed: X's two scripts through E.x_rec, TC11's scorer."""
    if "refs" not in CTX:
        xb = E.x_rec(X_BOOKS_T).read_text(encoding="utf-8")
        xe = E.x_rec(X_EXIT_T).read_text(encoding="utf-8")
        sc = (ROOT / SCORE_T).read_text(encoding="utf-8")
        CTX["refs"] = {"x_cols": tuple(FX.literal_from_text(xb, "COLLAR_COLS")),
                       "x_sel": FX.literal_from_text(xb, "COLLAR", key="selection_not_a_result"),
                       "x_note": FX.literal_from_text(xb, "M_NOTE"), "x_order": collar_order(xe),
                       "t11_collar": FX.literal_from_text(sc, "COLLAR"),
                       "t11_ci": tuple(FX.literal_from_text(sc, "CI_READINGS")),
                       "t11_rx": rx_of(sc, "FORBIDDEN_TIER_E_KEY_RX"),
                       "t11_nodes": (node_sha(sc, "COLLAR"), node_sha(sc, "CI_READINGS"))}
    return CTX["refs"]


def collar_mirror_findings(Tm) -> list:
    """COLLAR-MIRROR: what the helper WRITES against X's and TC11's texts and this fixture's types."""
    R, out = mirror_refs(), []
    try:
        with quiet():
            d = Tm.collar(pd.DataFrame({"k": [0, 1]}), CI_T[3], 0)
    except SystemExit as e:
        return [f"COLLAR-MIRROR: the helper HALTs on a plain frame ({scrub(e)[:120]})"]
    cols = tuple(c for c in d.columns if c != "k")
    vals = {c: d[c].iloc[0] for c in cols}
    nx = len(R["x_cols"])
    if cols[:nx] != R["x_cols"] or cols[:nx] != R["x_order"]:
        out.append(f"COLLAR-MIRROR: the helper writes {list(cols)}; X's COLLAR_COLS / collar() order is {list(R['x_cols'])}")
    if cols != COLLAR_COLS_T or cols[nx:] != ("promotable",) or vals.get("promotable") is not False \
            and bool(vals.get("promotable", True)):
        out.append("COLLAR-MIRROR: the helper's columns are not X's six and `promotable` = False, in that order")
    if vals.get("selection_not_a_result") != R["x_sel"] or R["x_sel"] != SELECTION_T \
            or R["t11_collar"].get("selection_not_a_result") != SELECTION_T:
        out.append("COLLAR-MIRROR: the SELECTION string is not X's COLLAR['selection_not_a_result'] (and TC11's)")
    if vals.get("m_note") != R["x_note"]:
        out.append("COLLAR-MIRROR: m_note is not X's M_NOTE, verbatim")
    if vals.get("tier") != R["t11_collar"].get("tier") or vals.get("gates") != R["t11_collar"].get("gates") \
            or (vals.get("tier"), vals.get("gates")) != (TIER_T, GATES_T):
        out.append("COLLAR-MIRROR: the tier / gates strings are not TC11's COLLAR")
    if tuple(Tm.CI_READINGS) != R["t11_ci"] or R["t11_ci"] != CI_T:
        out.append("COLLAR-MIRROR: the four readings are not TC11's CI_READINGS")
    taken = []
    for w in CI_T + ("SUPPORTED",):
        try:
            with quiet():
                Tm.collar(pd.DataFrame({"k": [0]}), w, 0)
            taken.append(w)
        except SystemExit:
            pass
    if tuple(taken) != CI_T:
        out.append(f"COLLAR-MIRROR: the helper accepts {taken} as would_read_ci_only — the four readings and nothing else")
    if Tm.FORBIDDEN_NAME_RX.pattern != FORBIDDEN_T or R["t11_rx"] != FORBIDDEN_TC11_T \
            or R["t11_rx"].replace("clears_bar", "clears") != FORBIDDEN_T \
            or FX.FORBIDDEN_NAME_RX.pattern != FORBIDDEN_T or SELECTION_T not in FX.COLLAR_LINE:
        out.append("COLLAR-MIRROR: the forbidden-name pattern is not TC11's, widened from clears_bar to clears")
    return out


def cm_break():
    def plant(*mut):
        return lambda: said(collar_mirror_findings(shadow(TABLES_T, *mut)), "COLLAR-MIRROR",
                            "the helper's collar is not the mirrored one")
    return FX.plants([
        ("the helper's m_note changed by one word", "COLLAR-MIRROR",
         plant(('          "tape was cut first")', '          "tape was cut before")'))),
        ("the helper's SELECTION string changed in case", "COLLAR-MIRROR",
         plant(('SELECTION = "a SELECTION, not a result"', 'SELECTION = "a selection, not a result"'))),
        ("one of the four readings reworded", "COLLAR-MIRROR",
         plant(('"CI includes zero", "CI wholly', '"CI spans zero", "CI wholly'))),
        ("two collar columns written in the other order", "COLLAR-MIRROR",
         plant(('    d[M_COL] = n\n    d["m_note"] = M_NOTE\n', '    d["m_note"] = M_NOTE\n    d[M_COL] = n\n'))),
        ("`promotable` not written", "COLLAR-MIRROR", plant(("    d[PROMOTABLE_COL] = False\n", ""))),
        ("the forbidden-name pattern narrowed back to clears_bar", "COLLAR-MIRROR",
         plant(('re.compile(r"verdict|clears|spent_test"', 're.compile(r"verdict|clears_bar|spent_test"'))),
    ])


def cm_real():
    f = collar_mirror_findings(T)
    R = mirror_refs()
    return (not f), (
        f"what collar() WRITES on a plain frame — its last {len(COLLAR_COLS_T)} columns, in order — is X's "
        f"COLLAR_COLS (the six of x_rec/{X_BOOKS_T}, and the order X's collar() assigns them in x_rec/{X_EXIT_T}) "
        f"plus `promotable` = False; its SELECTION string == X's COLLAR['selection_not_a_result'] and its m_note "
        f"== X's M_NOTE (both read by ast.literal_eval through E.x_rec, never executed); tier / gates == TC11's "
        f"COLLAR and the four readings == TC11's CI_READINGS (text of {SCORE_T}; the literals' AST nodes "
        f"{R['t11_nodes'][0][:12]}… and {R['t11_nodes'][1][:12]}…, never that file's sha); the helper accepts each "
        f"of the four readings and refuses a fifth; the forbidden-name pattern is TC11's `{FORBIDDEN_TC11_T}` "
        f"widened to `{FORBIDDEN_T}`, in the helper and in the harness" + tail(f))


# ═══════════════════════════════════════════════════════ THE SYNTHETIC DIRECTORIES, AS THE HELPERS READ THEM
def stamp_t(panel: str, n: int, edge: str, lens: str = "4h") -> dict:
    return {"as_of_panel": panel, "as_of_n_assets": n, "as_of_last_closed_4h": edge, "as_of_lens": lens,
            "as_of_substrate": SNAPSHOT_NAME_T}


def specs_s() -> dict:
    """F-KEY's commission for the synthetic tables: key, columns in order, required, null-iff, stamp."""
    tail_cols = COLLAR_COLS_T + AS_OF_T         # a `put` table: the builder collars, then the writer stamps
    return {
        "synth_rows": {"key": ROWS_KEY_T, "required": tuple(c for c in ROWS_COLS_T if c != "harvest_x"),
                       "null_iff": {"harvest_x": ("harvested", False)}, "columns": ROWS_COLS_T + tail_cols,
                       "stamp": stamp_t("CLASSIC5", len(HOME_T), EDGE_ISO_T)},
        "synth_grid": {"key": ["cell"], "required": ("cell", "band", "side", "n", "empty"),
                       "null_iff": {"nan_reason": ("empty", False), "mean_x": ("empty", True),
                                    "lo": ("empty", True), "hi": ("empty", True)},
                       "columns": GRID_COLS_T + tail_cols,
                       "stamp": stamp_t("CLASSIC5", len(HOME_T), EDGE_ISO_T)},
        "synth_panel17": {"key": ["symbol"], "required": ("symbol", "n_4h"), "null_iff": None,
                          "columns": ("symbol", "n_4h") + tail_cols, "stamp": stamp_t("PANEL17", 17, PIN_ISO_T)},
        "synth_tapes": {"key": ["symbol"], "required": ("symbol", "n_bars"), "null_iff": None,
                        "columns": ("symbol", "n_bars") + tail_cols,
                        "stamp": stamp_t("PANEL17", 17, PIN_ISO_T, WORKER_LENS_T)},
    }


def specs_r() -> dict:
    edge, pin = stamp_t("CLASSIC5", len(HOME_T), EDGE_ISO_T), stamp_t("CLASSIC5", len(HOME_T), PIN_ISO_T)
    return {
        "base": {"key": ROWS_KEY_T, "required": ARM_COLS_T, "null_iff": None, "columns": ARM_COLS_T + AS_OF_T,
                 "stamp": edge},
        "scored": {"key": ROWS_KEY_T, "required": ARM_COLS_T, "null_iff": None, "columns": ARM_COLS_T + AS_OF_T,
                   "stamp": edge},
        "strip": {"key": STRIP_KEY_T, "required": ARM_COLS_T + ("arm",), "null_iff": None,
                  "columns": ARM_COLS_T + ("arm",) + AS_OF_T + COLLAR_COLS_T, "stamp": pin},
        "tierE__empty": {"key": ROWS_KEY_T, "required": ARM_COLS_T, "null_iff": None,
                         "columns": ARM_COLS_T + AS_OF_T + COLLAR_COLS_T, "stamp": edge},
    }


def intervals(df) -> int:
    """This fixture's own count of the intervals a table holds: rows with both a lo and a hi."""
    return int((df["lo"].notna() & df["hi"].notna()).sum()) if {"lo", "hi"} <= set(df.columns) else 0


def collar_s(root: Path) -> dict:
    m = {s: intervals(pd.read_parquet(root / f"{s}.parquet")) for s in specs_s() if (root / f"{s}.parquet").is_file()}
    return {"cols": COLLAR_COLS_T, "ci_readings": CI_T, "registered": (), "m": m}


COLLAR_R_T = {"cols": COLLAR_COLS_T, "ci_readings": CI_T, "registered": ("base", "scored"),
              "m": {"strip": 0, "tierE__empty": 0}}


def sorted_findings(root: Path, specs: dict) -> list:
    """KEY-SORTED (this suite's own detector): a table whose rows are not in its declared key's order."""
    out = []
    for s in sorted(specs):
        p = root / f"{s}.parquet"
        if not p.is_file():
            continue
        df = pd.read_parquet(p)
        key = list(specs[s]["key"])
        if [k for k in key if k not in df.columns]:
            continue                            # an absent key column is KEY-NULL's finding, not this one's
        want = df.sort_values(key, kind="mergesort")
        if df[key].reset_index(drop=True).to_dict("list") != want[key].reset_index(drop=True).to_dict("list"):
            out.append(f"KEY-SORTED {s}: the rows are not sorted by the declared key {key}")
    return out


def key_findings_s(root: Path) -> list:
    return FX.key_dir_findings(E, pd, root, specs_s(), collar=collar_s(root), not_built=(NOT_BUILT_T,)) \
        + sorted_findings(root, specs_s())


def key_findings_r(root: Path) -> list:
    return FX.key_dir_findings(E, pd, root, specs_r(), collar=COLLAR_R_T) + sorted_findings(root, specs_r())


def copy_of(src: Path, name: str = "copy") -> Path:
    """A scratch COPY of a synthetic directory (its files; never its twins)."""
    d = scratch("copy_") / name
    d.mkdir()
    for p in sorted(src.iterdir()):
        if p.is_file():
            shutil.copy(p, d / p.name)
    return d


def bent(src: Path, stem: str, change) -> Path:
    """A copy of a directory with ONE table changed by `change(df) -> df` (the fixture's own write)."""
    d = copy_of(src)
    change(pd.read_parquet(d / f"{stem}.parquet")).to_parquet(d / f"{stem}.parquet", index=False)
    return d


def bent_manifest(src: Path, change) -> Path:
    d = copy_of(src)
    doc = json.loads((d / "build_manifest.json").read_text(encoding="utf-8"))
    change(doc)
    (d / "build_manifest.json").write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return d


def setcol(col: str, value, row=None):
    def change(df):
        d = df.copy()
        if row is None:
            d[col] = value
        else:
            d.loc[d.index[row], col] = value
        return d
    return change


# ═══════════════════════════════════════════════════════ F-COLLAR [synthetic]
def collar_dir_findings(root: Path, specs: dict, collar: dict) -> list:
    out = []
    for s in sorted(specs):
        if (root / f"{s}.parquet").is_file():
            out += FX.collar_table_findings(s, pd.read_parquet(root / f"{s}.parquet"), collar_cols=collar["cols"],
                                            ci_readings=collar["ci_readings"], registered=s in collar["registered"],
                                            m_expected=collar["m"].get(s))
    return out


def a_leaf() -> dict:
    """A collared JSON leaf: the collar as production writes it, as keys."""
    with quiet():
        d = T.collar(pd.DataFrame({"n": [3]}), CI_T[1], 1)
    return {k: (v.item() if hasattr(v, "item") else v) for k, v in d.iloc[0].to_dict().items()}


def registered_findings(Tm) -> list:
    """COLLAR-LIST: the module's REGISTERED_TABLES_T against the fixture-typed list, and what
    registered() answers on typed examples of both kinds."""
    out = []
    if tuple(Tm.REGISTERED_TABLES_T) != REGISTERED_T:
        out.append("COLLAR-LIST: REGISTERED_TABLES_T is not the fixture-typed list of L-0.16")
    wrong = [r for r in REGISTERED_YES_T if not Tm.registered(r)] + [r for r in REGISTERED_NO_T if Tm.registered(r)]
    if wrong:
        out.append(f"COLLAR-LIST: registered() misjudges {wrong}")
    return out


STRIP_LISTED_T = ('    "regbooks/*/ladder__deep.parquet",\n)', '    "regbooks/*/ladder__deep.parquet",\n    "regbooks/*/strip.parquet",\n)')


def cs_break():
    S, R = CTX["S"], CTX["R"]
    doc = (S / DOC_T).read_text(encoding="utf-8")

    def strip_listed():
        """A copy of the wrapper whose typed list gains the strip: `the collar iff strip or tierE` is no
        longer `the arm is not on the list`, and the regbook writer's own assertion must HALT."""
        Tm = shadow(TABLES_T, STRIP_LISTED_T)
        return halt_of(lambda: Tm.put_regbook(det_root() / "regbooks" / REG_T, "strip", plain_frame().assign(arm="base"),
                                              meta=meta_t(), lens="4h", kind="strip"))

    def table(root, stem, change, collar):
        return lambda: collar_dir_findings(bent(root, stem, change), {stem: None}, collar)

    def more_intervals(df):
        d = df.copy()
        d.loc[d["cell"] == EMPTY_CELL_T, ["lo", "hi"]] = [-1.0, 1.0]
        return d

    cs, cr = collar_s(S), COLLAR_R_T
    return FX.plants([
        ("a collar column dropped", "COLLAR-COL",
         lambda: said(table(S, "synth_rows", lambda d: d.drop(columns=["gates"]), cs)(), "COLLAR-COL",
                      "a collar column is absent")),
        ('`would_read_ci_only = "SUPPORTED"` — a verdict word in a collared table', "COLLAR-CI",
         lambda: said(table(S, "synth_grid", setcol("would_read_ci_only", "SUPPORTED", 0), cs)(), "COLLAR-CI",
                      "would_read_ci_only is outside the four readings")),
        ("`promotable = True` on one row", "COLLAR-PROMOTABLE",
         lambda: said(table(S, "synth_rows", setcol("promotable", True, 0), cs)(), "COLLAR-PROMOTABLE",
                      "promotable is True on a row")),
        ("a `verdict` column added", "COLLAR-NAME",
         lambda: said(table(S, "synth_rows", setcol("verdict", "x"), cs)(), "COLLAR-NAME",
                      "a column named for a verdict, a cleared bar or a spent test")),
        ("a null in a collar column", "COLLAR-NULL",
         lambda: said(table(S, "synth_rows", setcol("m_note", None, 0), cs)(), "COLLAR-NULL",
                      "a null in a collar column")),
        ("an interval-bearing row added with m_looks_this_table left unchanged", "COLLAR-M",
         lambda: said(collar_dir_findings((b := bent(S, "synth_grid", more_intervals)), {"synth_grid": None},
                                          collar_s(b)), "COLLAR-M",
                      "m_looks_this_table is not the fixture's own count of the table's intervals")),
        ("a registered arm (scored) copy carrying the collar", "COLLAR-REGISTERED",
         lambda: said(table(R, "scored", lambda d: d.assign(tier=TIER_T), cr)(), "COLLAR-REGISTERED",
                      "a table on REGISTERED_TABLES_T carries the collar")),
        ("a `clears_literal_bar` key added to a collared leaf", "COLLAR-NAME",
         lambda: said(FX.collar_leaf_findings("leaf", dict(a_leaf(), clears_literal_bar=True)), "COLLAR-NAME",
                      "a key named for a verdict, a cleared bar or a spent test")),
        ("a collared leaf carrying `SUPPORTED`", "COLLAR-WORD",
         lambda: said(FX.collar_leaf_findings("leaf", dict(a_leaf(), reads="SUPPORTED"),
                                              verdict_words=VERDICT_WORDS_T), "COLLAR-WORD",
                      "a verdict word in a collared leaf")),
        ("a document table with its collar line deleted", "COLLAR-DOC",
         lambda: said(FX.collar_doc_findings(DOC_T, doc.replace(FX.COLLAR_LINE + "\n", ""),
                                             registered_marker_ok=False), "COLLAR-DOC",
                      "a table with neither the registered marker nor the collar line")),
        ("the registered marker placed above a Tier-E table of a stage document", "COLLAR-MARKER",
         lambda: said(FX.collar_doc_findings(DOC_T, doc.replace(FX.COLLAR_LINE, f"<!-- registered: {REG_T} -->"),
                                             registered_marker_ok=False), "COLLAR-MARKER",
                      "the registered marker stands where it is not allowed")),
        ("a strip arm added to a copy of REGISTERED_TABLES_T", "COLLAR-LIST",
         lambda: said(registered_findings(shadow(TABLES_T, STRIP_LISTED_T)), "COLLAR-LIST",
                      "the typed list of registered tables is not L-0.16's")),
        ("the same copy, by the regbook writer's own assertion (collar iff not on the list)", "TABLES-REGISTERED",
         lambda: said(strip_listed(), "TABLES-REGISTERED", "the writer HALTs: the collar law and the list disagree")),
        ("a collar-less Tier-E table handed to `put` (the tables helper HALTs)", "TABLES-COLLAR",
         lambda: said(halt_of(lambda: T.make_put(det_root() / "t", meta_t(), "4h")[0](plain_frame(), "t",
                                                                                      list(ROWS_KEY_T))),
                      "TABLES-COLLAR", "the writer refuses a table that neither carries the collar nor is registered")),
    ])


def halt_of(thunk) -> list:
    """Production's HALT on a violating call, as a finding ([] when it accepts)."""
    try:
        with quiet():
            thunk()
    except SystemExit as e:
        return [str(e)]
    return []


def cs_real():
    S, R = CTX["S"], CTX["R"]
    cs = collar_s(S)
    f = collar_dir_findings(S, specs_s(), cs) + collar_dir_findings(R, specs_r(), COLLAR_R_T)
    f += FX.collar_leaf_findings("leaf", a_leaf(), verdict_words=VERDICT_WORDS_T)
    f += FX.collar_doc_findings(DOC_T, (S / DOC_T).read_text(encoding="utf-8"), registered_marker_ok=False)
    f += registered_findings(T)
    return (not f), (
        f"the harness's collar legs on the synthetic directories: the {len(specs_s())} tables written by put carry "
        f"the {len(COLLAR_COLS_T)} collar columns, none null, would_read_ci_only inside the four readings, "
        f"promotable False, no forbidden name, and m_looks_this_table == this fixture's own count of intervals "
        f"(synth_grid {cs['m']['synth_grid']}, the descriptive tables 0); of the regbook arms, base and scored (on "
        f"REGISTERED_TABLES_T) carry NO collar column and strip and tierE__empty carry it; a leaf made of the "
        f"collar's own keys holds no forbidden key and no verdict word; the document's one table stands under "
        f"the collar line; REGISTERED_TABLES_T == the {len(REGISTERED_T)} fixture-typed patterns ({', '.join(REGISTERED_T)}) "
        f"and registered() says yes to {len(REGISTERED_YES_T)} typed rows of record and no to {len(REGISTERED_NO_T)} "
        f"typed Tier-E tables and sidecars" + tail(f))


# ═══════════════════════════════════════════════════════ F-GRID [SYNTH_GRID]
def grid_findings(root: Path, doc: str = None, pointer: dict = None) -> list:
    """The grid whole (the harness's leg), printed whole, and pointed to."""
    grid = pd.read_parquet(root / "synth_grid.parquet")
    man = json.loads((root / "build_manifest.json").read_text(encoding="utf-8"))
    text = (root / DOC_T).read_text(encoding="utf-8") if doc is None else doc
    out = FX.grid_findings(E.TP, CELLS_T, grid, grid_id=GRID_ID_T, axes=AXES_T,
                           built_count=man.get("grid_cells", {}).get(GRID_ID_T),
                           require_cols=("n",) + tuple(c for c in COLLAR_COLS_T) + AS_OF_T,
                           population_n=len(pd.read_parquet(root / "synth_rows.parquet")), stat_cols=GRID_STATS_T)
    if len(CELLS_T) != N_CELLS_T:
        out.append(f"GRID-COUNT {GRID_ID_T}: the fixture types {len(CELLS_T)} cells and the count {N_CELLS_T}")
    cells = [str(c) for c in grid["cell"]]
    out += FX.grid_printed_findings(text, GRID_ID_T, cells)
    ptr = pointer or {"path": DOC_T, "sha256": FX.sha_bytes(text.encode("utf-8")), "cells": len(cells)}
    return out + FX.grid_pointer_findings(GRID_ID_T, ptr, text.encode("utf-8"), cells)


def grid_decl_findings(Tm) -> list:
    """GRID-DECLARED: production's cell list and count for the fixture-typed axes against the typed list."""
    out = []
    if list(Tm.grid_cells(AXES_T)) != list(CELLS_T) or Tm.grid_count(AXES_T) != N_CELLS_T:
        out.append("GRID-DECLARED: grid_cells / grid_count on the typed axes are not the typed cell list and count")
    return out


DECL_MUT_T = ("    return [CELL_SEP.join(f\"{a}:{v}\" for a, v in zip(names, combo))\n"
              "            for combo in itertools.product(*(axes[a] for a in names))]",
              "    return [CELL_SEP.join(f\"{a}:{v}\" for a, v in zip(names, combo))\n"
              "            for combo in itertools.product(*(axes[a] for a in names))][1:]")


def g_break():
    S = CTX["S"]
    doc = (S / DOC_T).read_text(encoding="utf-8")
    row = next(x for x in doc.split("\n") if x.startswith(f"| {CELLS_T[1]} "))
    whole = {"path": DOC_T, "sha256": FX.sha_bytes(doc.encode("utf-8")), "cells": N_CELLS_T}

    def table(change):
        return lambda: grid_findings(bent(S, "synth_grid", change))

    def moved(df):
        d = df.copy()
        d.loc[d.index[0], "n"] = int(d["n"].iloc[0]) - 1
        return d

    return FX.plants([
        ("a copy of the declaration helper that drops the first cell of the product", "GRID-DECLARED",
         lambda: said(grid_decl_findings(shadow(TABLES_T, DECL_MUT_T)), "GRID-DECLARED",
                      "the declared cell list is not the product of the axes")),
        ("a dropped cell", "GRID-WHOLE", lambda: said(table(lambda d: d.iloc[1:])(), "GRID-WHOLE", "a cell is missing")),
        ("an added, undeclared cell", "GRID-WHOLE",
         lambda: said(table(lambda d: pd.concat([d, d.iloc[[0]].assign(cell="band:STALE¦side:long")]))(),
                      "GRID-WHOLE", "a cell is undeclared")),
        ("a duplicated cell", "GRID-WHOLE",
         lambda: said(table(lambda d: pd.concat([d, d.iloc[[0]]]))(), "GRID-WHOLE", "a cell is duplicated")),
        ("the n = 0 row removed", "GRID-WHOLE",
         lambda: said(table(lambda d: d[d["cell"] != EMPTY_CELL_T])(), "GRID-WHOLE", "the empty cell is not printed")),
        ("a NaN with its nan_reason nulled", "GRID-NAN",
         lambda: said(table(setcol("nan_reason", None))(), "GRID-NAN", "a statistic is NaN without nan_reason")),
        ("`promotable = True` on one row", "GRID-WHOLE",
         lambda: said(table(setcol("promotable", True, 0))(), "GRID-WHOLE", "promotable is not False on every row")),
        ("one member row moved to no cell (the partition off by one)", "GRID-PARTITION",
         lambda: said(table(moved)(), "GRID-PARTITION", "the cells' n do not sum to the population")),
        ("a verdict column added to the grid", "GRID-VERDICT",
         lambda: said(table(setcol("clears_bar", False))(), "GRID-VERDICT", "the grid holds a verdict-named column")),
        ("a builder whose computed count is another", "GRID-COUNT",
         lambda: said(grid_findings(bent_manifest(S, lambda m: m["grid_cells"].update({GRID_ID_T: N_CELLS_T + 1}))),
                      "GRID-COUNT", "the builder's computed count is not the fixture's")),
        ("a printed table with one row deleted", "GRID-PRINTED",
         lambda: said(grid_findings(S, doc=doc.replace(row + "\n", "")), "GRID-PRINTED",
                      "the printed table does not hold every cell of the parquet")),
        ("a pointer row whose stage document has that grid truncated", "GRID-POINTER",
         lambda: said(grid_findings(S, doc=doc.replace(row + "\n", ""), pointer=whole), "GRID-POINTER",
                      "the pointer row names a document that does not print the grid whole")),
    ])


def g_real():
    S = CTX["S"]
    f = grid_findings(S) + grid_decl_findings(T)
    grid = pd.read_parquet(S / "synth_grid.parquet")
    with FX.capture() as inner:                         # the paste's leg state, proven without filing a block here
        FX.not_built(f"F-GRID [{GRID_ID_T}]", "a Tier-E grid", "an empty frame")
        FX.not_built(f"F-DET [{GRID_ID_T}]", "another fixture", "an empty frame")
    state = (inner["NOT_BUILT"] == [f"F-GRID [{GRID_ID_T}]"] and not inner["PASSED"]
             and len(inner["FAILED"]) == 1 and inner["FAILED"][0].startswith(f"F-DET [{GRID_ID_T}]"))
    f += [] if state else ["GRID-NOT-BUILT: the harness's NOT BUILT state is not `never PASS, never RED, F-GRID / F-KEY only`"]
    return (not f), (
        f"the builder declares AXES and derives the product (tierc12_tables.grid_cells / grid_count, which on the "
        f"typed axes give the typed list and count); this fixture types the axes ({len(AXES_T['band'])} x "
        f"{len(AXES_T['side'])}), the {N_CELLS_T} cell ids and the count: the cells written == the typed list "
        f"(none missing, undeclared or duplicated), the typed count == the product of the typed cardinalities == "
        f"the builder's computed count; the empty cell {EMPTY_CELL_T} IS a row (n = 0, every statistic NaN, "
        f"nan_reason set); sum of n = {int(grid['n'].sum())} == the population read from synth_rows.parquet; n, the "
        f"collar columns and the nine stamps present and non-null; promotable False on every row; no verdict "
        f"column; the document prints the grid whole under `<!-- grid: {GRID_ID_T} cells={N_CELLS_T} -->`, and a "
        f"pointer row (path, sha, cell count) agrees with it. The paste's NOT BUILT state, held in an inner "
        f"session: lawful for an F-GRID block, never PASS, never RED; refused for another FID" + tail(f))


# ═══════════════════════════════════════════════════════ F-KEY [synthetic] · [synthetic_regbook]
def ks_break():
    S = CTX["S"]

    def table(stem, change):
        return lambda: key_findings_s(bent(S, stem, change))

    def bypass():
        """F-WARRANTY (d)'s `df.to_parquet(…)` bypass, run: the table it leaves fails F-KEY."""
        d = copy_of(S)
        plain_frame().to_parquet(d / "bypass.parquet", index=False)
        return key_findings_s(d)

    def not_built():
        d = copy_of(S)
        shutil.copy(d / "synth_tapes.parquet", d / f"{NOT_BUILT_T}.parquet")
        return key_findings_s(d)

    def ghost_table():
        d = copy_of(S)
        (d / "synth_tapes.parquet").unlink()
        return key_findings_s(d)

    return FX.plants([
        ("a duplicated row", "KEY-DUP",
         lambda: said(table("synth_rows", lambda d: pd.concat([d, d.iloc[[5]]], ignore_index=True))(), "KEY-DUP",
                      "a duplicated key")),
        ("`as_of_last_closed_4h` dropped (a missing stamp column)", "KEY-ASOF",
         lambda: said(table("synth_rows", lambda d: d.drop(columns=["as_of_last_closed_4h"]))(), "KEY-ASOF",
                      "an as-of stamp is absent or null")),
        ("a required column nulled on one row", "KEY-NULL",
         lambda: said(table("synth_rows", setcol("band", None, 7))(), "KEY-NULL", "a null in a required column")),
        ("a null-iff column filled where its flag says null", "KEY-FLAG",
         lambda: said(table("synth_rows", lambda d: d.assign(harvest_x=d["harvest_x"].fillna(1.0)))(), "KEY-FLAG",
                      "a nullable column's nulls disagree with its typed flag")),
        ("an undeclared parquet added — the `to_parquet` bypass of F-WARRANTY (d)", "KEY-UNDECLARED",
         lambda: said(bypass(), "KEY-UNDECLARED", "a parquet the commission does not type")),
        ("a manifest copy with a ghost key", "KEY-TOTALITY",
         lambda: said(key_findings_s(bent_manifest(S, lambda m: m["keys"].update({"ghost": ["k"]}))), "KEY-TOTALITY",
                      "the lineage's totality check: a declared key without its table")),
        ("a typed table deleted from the directory", "KEY-GHOST",
         lambda: said(ghost_table(), "KEY-GHOST", "a typed table with no parquet")),
        ("a 17-asset table copy stamped with the five-asset panel", "KEY-STAMP",
         lambda: said(table("synth_panel17", lambda d: d.assign(as_of_panel="CLASSIC5", as_of_n_assets=len(HOME_T)))(),
                      "KEY-STAMP", "a stamp is untrue of the table")),
        ("a scored-window table copy stamped with the pin", "KEY-STAMP",
         lambda: said(table("synth_rows", setcol("as_of_last_closed_4h", PIN_ISO_T))(), "KEY-STAMP",
                      "a stamp is untrue of the table")),
        ("the column list reordered", "KEY-COLS",
         lambda: said(table("synth_tapes", lambda d: d[list(d.columns[::-1])])(), "KEY-COLS",
                      "the column list is not the typed one, in order")),
        ("one float moved by one unit of the last rounded decimal", "KEY-SHA",
         lambda: said(table("synth_rows", lambda d: d.assign(x=d["x"] + 10.0 ** -nd()))(), "KEY-SHA",
                      "the manifest's content sha is not the table's, read back")),
        ("a manifest copy declaring another key", "KEY-DECL",
         lambda: said(key_findings_s(bent_manifest(S, lambda m: m["keys"].update({"synth_rows": ["symbol"]}))),
                      "KEY-DECL", "the manifest's key is not the typed key")),
        ("a table printed NOT BUILT, yet on disk", "KEY-NOT-BUILT",
         lambda: said(not_built(), "KEY-NOT-BUILT", "a NOT BUILT table is on disk or in the manifest")),
    ])


def ks_real():
    S = CTX["S"]
    f = key_findings_s(S)
    sp = specs_s()
    return (not f), (
        f"the three filed meanings and TC12's two additions on the synthetic directory: every parquet has a "
        f"declared key in build_manifest.json, no ghost, no duplicate, all {len(AS_OF_T)} as-of columns non-null "
        f"(E.TP.check_keys); per table the typed key, column list in order, required columns and null-iff flags "
        f"hold ({', '.join(f'{s} {len(sp[s]['columns'])} cols' for s in sorted(sp))}); each manifest content sha == "
        f"the table read back; STAMP TRUTH — the scored-window tables carry the score edge {EDGE_ISO_T} and "
        f"CLASSIC5 / {len(HOME_T)}, the 17-asset tables the pin {PIN_ISO_T} and PANEL17 / 17, synth_tapes the lens "
        f"{WORKER_LENS_T}, all the substrate {SNAPSHOT_NAME_T}; COLLAR TOTALITY on the same pass; rows in key "
        f"order; the table {NOT_BUILT_T}, filed NOT BUILT in the manifest, is absent from disk and from the keys"
        + tail(f))


SORT_MUT_T = ('    d = d.sort_values(key, kind="mergesort").reset_index(drop=True)\n    sha = E.TB._content_sha(d)',
              "    sha = E.TB._content_sha(d)")


def kr_break():
    R = CTX["R"]

    def unsorted():
        """A sabotaged writer: put_regbook without its mergesort, handed a frame that is not in key order."""
        d = det_root() / "regbooks" / REG_T
        Tm = shadow(TABLES_T, SORT_MUT_T)
        base = pd.read_parquet(R / "base.parquet")[list(ARM_COLS_T)].iloc[::-1].reset_index(drop=True)
        with quiet():
            Tm.put_regbook(d, "base", base, meta=meta_t(), lens="4h", kind="base")
        return sorted_findings(d, {"base": specs_r()["base"]})

    def gone():
        d = copy_of(R)
        (d / "tierE__empty.parquet").unlink()
        return key_findings_r(d)

    return FX.plants([
        ("an unsorted write: a put_regbook copy without its mergesort", "KEY-SORTED",
         lambda: said(unsorted(), "KEY-SORTED", "the rows are not sorted by the declared key")),
        ("a duplicated row in a copy of the scored arm", "KEY-DUP",
         lambda: said(key_findings_r(bent(R, "scored", lambda d: pd.concat([d, d.iloc[[0]]], ignore_index=True))),
                      "KEY-DUP", "a duplicated key")),
        ("a strip copy stamped with the score edge", "KEY-STAMP",
         lambda: said(key_findings_r(bent(R, "strip", setcol("as_of_last_closed_4h", EDGE_ISO_T))), "KEY-STAMP",
                      "a stamp is untrue of the table")),
        ("the empty arm's parquet deleted", "KEY-GHOST",
         lambda: said(gone(), "KEY-GHOST", "a typed table with no parquet")),
    ])


def kr_real():
    R = CTX["R"]
    f = key_findings_r(R)
    n = {s: len(pd.read_parquet(R / f"{s}.parquet")) for s in sorted(specs_r())}
    return (not f), (
        f"a regbook directory is a parquet directory like any other: its manifest declares the key per arm "
        f"([symbol, entry_close_ms]; [arm, symbol, entry_close_ms] on strip) and its EMPTY arm is a table "
        f"(rows {n}); keys unique, the nine stamps non-null, typed columns in order, each manifest content sha == "
        f"the full-float arm read back; STAMP TRUTH — base, scored and the empty arm at the score edge, the strip "
        f"at the pin; COLLAR TOTALITY — none on base and scored, the collar on strip and tierE__empty; rows in key "
        f"order" + tail(f))


# ═══════════════════════════════════════════════════════ F-DET [synthetic] · [synthetic_regbook]
def det_pair(files: dict) -> dict:
    """Two twins holding the same bytes, as det_findings takes them."""
    a, b = FX.det_seeds(PINS.pin("seed"))
    return {f"seed {a}": (0, dict(files)), f"seed {b}": (0, dict(files))}


def over(files: dict, name: str, body: bytes) -> dict:
    d = dict(files)
    d[name] = body
    return d


def parquet_bytes(df) -> bytes:
    buf = io.BytesIO()
    df.to_parquet(buf, index=False)
    return buf.getvalue()


def one_float(raw: bytes, col: str, move) -> bytes:
    d = pd.read_parquet(io.BytesIO(raw))
    d.loc[d.index[0], col] = move(float(d[col].iloc[0]))
    return parquet_bytes(d)


def manifest_with(raw: bytes, change) -> bytes:
    doc = json.loads(raw)
    change(doc)
    return (json.dumps(doc, indent=2, sort_keys=True) + "\n").encode("utf-8")


def ds_break():
    S, canon = CTX["S"], CTX["S_files"]
    expected, _ = FX.det_file_set(list(FILES_S_T), json.loads(canon["build_manifest.json"]), SKIPPED_T)

    def held(files):                                    # a twin pair of `files` against the canonical bytes
        return FX.det_findings(det_pair(files), canon, expected, E=E, pd=pd)

    def hashorder():
        d = det_root() / "hashorder"
        twins = FX.det_twins(launch("tables", hashorder=True), d, STAGE_T, PINS.pin("seed"))
        read = {lab: (rc, FX.read_dir(p)) for lab, (rc, p) in twins.items()}
        first = read[next(iter(read))][1]
        return [x for x in FX.det_findings(read, first, sorted(first), E=E, pd=pd) if " vs seed " in x]

    def check_moved():
        d = copy_of(CTX["S_twins"][next(iter(CTX["S_twins"]))][1])
        doc = json.loads((d / "build_manifest.json").read_text(encoding="utf-8"))
        doc["sha"]["synth_rows"] = "0" * 64
        (d / "build_manifest.json").write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        ok, lines = E.TP.check_det(d, S)
        return [] if ok else [f"DET-CHECK {x}" for x in lines if x.startswith("[BAD]")]

    doc = bytearray(canon[DOC_T])
    doc[len(doc) // 2] ^= 1
    return FX.plants([
        ("one byte bent in a copy of a rendered document", "DET-BYTES",
         lambda: said(held(over(canon, DOC_T, bytes(doc))), "DET-BYTES", "a file's bytes differ from the canonical")),
        ("one float moved by one unit of the last rounded decimal in a parquet copy", "DET-CONTENT-SHA",
         lambda: said(held(over(canon, "synth_rows.parquet",
                                one_float(canon["synth_rows.parquet"], "x", lambda v: v + 10.0 ** -nd()))),
                      "DET-CONTENT-SHA", "the parquet's content sha moved")),
        ("a name listed under skipped_empty in a manifest copy while its frame holds a row", "DET-SKIPPED-EMPTY",
         lambda: said(FX.det_file_set(list(FILES_S_T), {"skipped_empty": ["synth_empty", "synth_rows"]},
                                      dict(SKIPPED_T, synth_rows=N_ROWS_T))[1], "DET-SKIPPED-EMPTY",
                      "a skipped name whose frame is not empty by the fixture's own count")),
        ("one path dropped from a twin's READ_SET.json", "DET-BYTES",
         lambda: said(held(over(canon, "READ_SET.json", manifest_with(
             canon["READ_SET.json"], lambda d: d.update({"tc12-snapshot": d["tc12-snapshot"][1:]})))),
             "DET-BYTES", "a file's bytes differ from the canonical")),
        ("an `elapsed_s` field planted in a manifest copy", "DET-CLOCK",
         lambda: said(held(over(canon, "build_manifest.json", manifest_with(
             canon["build_manifest.json"], lambda d: d.update({"elapsed_s": 1.25})))), "DET-CLOCK",
             "a clock-like key in a manifest")),
        ("HASH-ORDER: a builder twin that appends a line built from iterating a set, under the two hash seeds",
         "DET-BYTES", lambda: said(hashorder(), "DET-BYTES", "the two twins' bytes differ")),
        ("a twin that lost a table", "DET-FILESET",
         lambda: said(held({k: v for k, v in canon.items() if k != "synth_tapes.parquet"}), "DET-FILESET",
                      "a twin's file set is not the typed one")),
        ("a twin manifest whose content sha moved, by the lineage's own comparison", "DET-CHECK",
         lambda: said(check_moved(), "DET-CHECK", "the lineage's check_det is not GREEN on the manifests")),
    ])


def content_shas(files: dict) -> str:
    return ", ".join(f"{k[:-len('.parquet')]} {own_sha(pd.read_parquet(io.BytesIO(v)))[:12]}…"
                     for k, v in sorted(files.items()) if k.endswith(".parquet"))


def ds_real():
    f = FX.det_dir_findings(E, pd, CTX["S_twins"], CTX["S"], list(FILES_S_T), skipped_empty_counts=SKIPPED_T)
    a, b = FX.det_seeds(PINS.pin("seed"))
    return (not f), (
        f"the directory's one writer (this file's synthetic_main, --synthetic=tables) ran twice, each a fresh subprocess that "
        f"imports the shim before any I/O and its own spawn pool, under PYTHONHASHSEED {a} and {b} (the tier seed "
        f"drives every draw in both): both exit 0; each twin's file set == the canonical directory's == the "
        f"{len(FILES_S_T)} typed names minus synth_empty.parquet, which the manifest lists under skipped_empty and "
        f"this fixture counts at 0 rows; every file byte-identical twin to twin and twin to canonical — the "
        f"parquets at the lineage's {nd()} dp, the rendered document, the manifest, READ_SET.json; content shas "
        f"equal ({content_shas(CTX['S_files'])}); E.TP.check_det(each twin, canonical) GREEN; no clock-like key or "
        f"column" + tail(f))


def dr_break():
    canon = CTX["R_files"]

    def held(files, file_set=FILES_R_T):
        return FX.det_findings(det_pair(files), canon, list(file_set), E=E, pd=pd)

    return FX.plants([
        ("the last bit of one float moved in a regbook-arm copy", "DET-CONTENT-SHA",
         lambda: said(held(over(canon, "base.parquet",
                                one_float(canon["base.parquet"], "x_a", lambda v: float(np.nextafter(v, np.inf))))),
                      "DET-CONTENT-SHA", "the arm's full-float content sha moved")),
        ("an empty arm's zero-row parquet deleted from a regbook twin", "DET-FILESET",
         lambda: said(held({k: v for k, v in canon.items() if k != "tierE__empty.parquet"}), "DET-FILESET",
                      "a twin's file set is not the typed one")),
        ("a regbook manifest copy that lists an arm under skipped_empty", "DET-SKIPPED-EMPTY",
         lambda: said(FX.det_file_set(list(FILES_R_T), {"skipped_empty": ["tierE__empty"]}, {"tierE__empty": 0},
                                      skip_empty_law=False)[1], "DET-SKIPPED-EMPTY",
                      "a regbook directory skipped an arm")),
        ("a twin that exits non-zero", "DET-EXIT",
         lambda: said(FX.det_findings({k: (1, v[1]) for k, v in det_pair(canon).items()}, canon, list(FILES_R_T),
                                      E=E, pd=pd), "DET-EXIT", "a twin did not exit 0")),
    ])


def dr_real():
    f = FX.det_dir_findings(E, pd, CTX["R_twins"], CTX["R"], list(FILES_R_T), skip_empty_law=False)
    a, b = FX.det_seeds(PINS.pin("seed"))
    return (not f), (
        f"the regbook directory's one writer (this file's synthetic_main, --synthetic=regbook) ran twice under PYTHONHASHSEED {a} "
        f"and {b}: both exit 0; the file set of each twin == the canonical directory's == the {len(FILES_R_T)} "
        f"typed names — a regbook directory holds EVERY arm, the zero-row tierE__empty.parquet included, and its "
        f"manifest skips nothing; every file byte-identical twin to twin and twin to canonical; every arm's "
        f"FULL-FLOAT content sha equal ({content_shas(CTX['R_files'])}); E.TP.check_det GREEN; no clock-like key "
        f"or column. The twins stand in <regbooks/{REG_T}>/_det_{STAGE_T}/seed_<s>/, which put_regbook accepts as "
        f"that directory's twin" + tail(f))


# ═══════════════════════════════════════════════════════ THE ROLL
def fixtures() -> list:
    return [
        ("F-WARRANTY [a IMPORT-SAFETY]", "a fresh `import tierc12_env` writes nothing and opens the typed frozen files [L-0.13]",
         "a shadow env that writes a file under research_outputs/tierc10/ at import, or opens a tenth frozen-estate "
         "file, is not caught by the census, the write log or the typed set of opens",
         "in a fresh subprocess a (path, bytes, mtime_ns) census of research_outputs/tierc10, research_outputs/tierc11, "
         "scripts/ and analytics/ taken before and after `import tierc12_env` differs; or the write log is non-empty; "
         "or the set of frozen-estate files opened at import is not the typed one", a_break, a_real),
        ("F-WARRANTY [b STAMPS]", "E.TP is the pinned panel module and stamps the nine typed columns [L-0.13]",
         "a shadow env binding TP to a copy of the panel module with one stamp column renamed passes",
         "E.TP is not the module loaded from scripts/tierc10_panel.py at the sha L-D pins, or E.TP.AS_OF_COLUMNS — "
         "or what stamp_n writes — is not the fixture-typed tuple", b_break, b_real),
        ("F-WARRANTY [c GUARDS]", "what the two writers and the manifest helper refuse, and what they accept [L-0.13]",
         "a copy of the wrapper that has lost ONE guard — the regbooks/ refusal of put, the directory law of "
         "put_regbook, the meta law, the lens law, the root law, the kind law, the key assertion, the collar law — "
         "still refuses the case that guard held",
         "make_put accepts a root outside T12 or under regbooks/, a meta missing a required key, or an unknown lens; "
         "put_regbook accepts a directory that is not a regbooks/<registration id>/, a kind outside the five or at "
         "odds with the arm's name, or a duplicated key; the manifest helper builds without the registry, with a "
         "third instant or with a clock; or a lawful call is refused", c_break, c_real),
        ("F-WARRANTY [d AST]", "two writers and no third; one door to the panel module [L-0.13, CANON-06]",
         "a `df.to_parquet(…)` bypass, a write_table / make_put / stamp_n call, an import of tierc10_panel, a "
         "registry-door call or a put_regbook call in a shadow builder — or a third writer in a copy of the wrapper, "
         "a second parquet site or a table path in a copy of the Stage D source — raises no finding",
         "a non-fixture TC12 source other than the env door imports tierc10_panel; any calls .to_parquet / "
         "write_table outside the wrapper's two writers, or calls a TP registry door; put_regbook has a caller other "
         "than tierc12_regbook.write_arm", d_break, d_real),
        ("F-WARRANTY [e FULL-FLOAT]", "a regbook arm is written at full float; an empty arm is written [L-0.13, OD-5]",
         "`_round_floats` applied inside a put_regbook copy, or a copy that skips an empty frame, passes",
         "an arm written by put_regbook and read back differs from the frame handed in on any float bit, or a "
         "zero-row frame leaves no file", e_break, e_real),
        ("F-WARRANTY [f OPEN-LOG]", "READ_SET.json is the union over the builder and its spawn workers [L-0.13, seam 15]",
         "a worker's read set dropped at the merge in a shadow helper, or a twin's log with one path dropped, passes",
         "a directory's READ_SET.json omits a path a spawn worker opened, or differs from its F-DET twin's",
         f_break, f_real),
        ("F-ASOF [a]", "asof_index against a from-scratch linear scan, on seeded instants of every tape [L-0.28]",
         "`closes_ms = open_ms` (the bar still forming is read), or an off-by-one that reads a bar closing 1 ms "
         "after tau, planted inside the production function, passes",
         "on the seeded instants of each (home asset, lens of E.TP.LENS_MS) tape, asof_index differs from a "
         "from-scratch linear scan for the last close <= tau", asof_a_break, asof_a_real),
        ("F-ASOF [b]", "a bar closing exactly at tau is visible [L-0.28, O-14]",
         '`side="left"` planted inside the production function passes',
         "at a tau equal to a higher-lens close, the lower-lens bar closing at tau is not the one returned",
         asof_b_break, asof_b_real),
        ("F-ASOF [c]", "the join on full tapes against the join on tapes cut at tau [L-0.28]",
         "`closes_ms = open_ms` planted inside the production function passes",
         "a join's output on full tapes differs from its output on tapes cut at tau (E.load_asof_at, fresh arrays), "
         "on the instants of (a)", asof_c_break, asof_c_real),
        ("F-COLLAR [MIRROR]", "the collar's columns and strings are TC11-X's and TC11's, read as text [L-0.16]",
         "a copy of the helper with its m_note changed by one word, its SELECTION string, a reading, the column "
         "order, `promotable` or the forbidden-name pattern changed passes",
         "the helper's column tuple, its SELECTION string or its m_note differ from COLLAR_COLS, "
         "COLLAR['selection_not_a_result'] and M_NOTE read by ast.literal_eval from the TEXT of X's tc11x_books.py, "
         "or its tier / gates strings and the four readings differ from COLLAR and CI_READINGS read the same way "
         "from scripts/tierc11_score.py", cm_break, cm_real),
        ("F-COLLAR [synthetic]", "the collar helper legs on synthetic tables, a leaf and a document [L-0.16]",
         "a copy with a collar column dropped, `SUPPORTED` as a reading, promotable True, a `verdict` column, a null, "
         "an uncounted interval, a collared registered arm, a forbidden leaf key, a verdict word in a leaf, a "
         "document table without its collar line, a misplaced registered marker, a strip arm added to the typed "
         "list — or a collar-less table handed to put — is not caught by its named detector",
         "a parquet not on REGISTERED_TABLES_T lacks a collar column, holds a null in one, a would_read_ci_only "
         "outside the four values, promotable True, a column (or, in a collared leaf, a key) matching "
         "verdict|clears|spent_test, or an m_looks_this_table that is not the fixture's own count of the table's "
         "intervals; a table on the typed list carries the collar; a document table has neither marker nor collar "
         "line", cs_break, cs_real),
        ("F-GRID [SYNTH_GRID]", "a declared grid, whole, printed whole, pointed to [L-0.15]",
         "a declaration helper that drops a cell, or a copy with a cell dropped, added or duplicated, the n = 0 row removed, a NaN without its nan_reason, "
         "promotable True, the partition off by one, a verdict column, another computed count, a printed table "
         "with a row deleted, or a pointer to a truncated document is not caught by its named detector",
         "a cell is missing, undeclared or duplicated; a count equality fails; a partition's sum of n differs from "
         "the population; a statistic is NaN without nan_reason; a collar or stamp column is absent or null; "
         "promotable is True on any row; a verdict column exists; a printed grid's row count or cell ids differ from "
         "the parquet's; a pointer row names a document that does not print that grid whole", g_break, g_real),
        ("F-KEY [synthetic]", "declared keys, typed columns, stamp truth, collar totality, order [L-0.21]",
         "a copy with a duplicated row, a dropped stamp column, a nulled required column, a filled null-iff column, "
         "an undeclared parquet, a ghost key, a deleted table, a 17-asset table stamped CLASSIC5, a scored-window "
         "table stamped with the pin, reordered columns, a moved float, another declared key, or a NOT BUILT table "
         "on disk is not caught by its named detector",
         "a table is undeclared, a declared key is a ghost or duplicates, a stamp column is absent or null, a "
         "typed-required column holds a null, a nullable column's nulls disagree with its typed flag, the column "
         "list is not the typed one, a manifest content sha is not the table's, or a stamp is untrue", ks_break,
         ks_real),
        ("F-KEY [synthetic_regbook]", "a regbook directory is a parquet directory like any other [L-0.21]",
         "an unsorted write by a put_regbook copy without its mergesort, a duplicated row, a strip stamped with the "
         "score edge, or a deleted empty arm is not caught by its named detector",
         "an arm is undeclared, its key duplicates, a stamp is absent, null or untrue, the column list is not the "
         "typed one, a manifest content sha is not the full-float arm's, an arm's rows are not in key order, or an "
         "empty arm is not a table", kr_break, kr_real),
        ("F-DET [synthetic]", "two hash-seed twins of a table directory, byte for byte [L-0.20]",
         "a bent document byte, a float moved by one unit of the last rounded decimal, a skipped name whose frame "
         "holds a row, a path dropped from a twin's READ_SET.json, an elapsed_s field, a hash-order-dependent line, "
         "a lost table, or a moved manifest sha is not caught by its named detector",
         "a twin exits non-zero; a twin's file set is not the fixture-typed one and the canonical directory's; a "
         "file is not byte-identical twin to twin and twin to canonical; a parquet's content sha differs; "
         "TP.check_det is not GREEN on the manifest; or a clock-like key or column exists", ds_break, ds_real),
        ("F-DET [synthetic_regbook]", "two hash-seed twins of a regbook directory, at full float [L-0.20]",
         "the last bit of one float moved in an arm copy, an empty arm's parquet deleted from a twin, a manifest "
         "that skips an arm, or a twin that exits non-zero is not caught by its named detector",
         "a twin exits non-zero; a regbook twin does not hold every arm, empty or not; a file is not byte-identical "
         "twin to twin and twin to canonical; an arm's full-float content sha differs; TP.check_det is not GREEN; or "
         "a clock-like key or column exists", dr_break, dr_real),
    ]


def typed_lines() -> list:
    return [
        f"the record {STAGE_T}: scripts/{TABLES_T}.py, scripts/{ASOF_T}.py, this suite — the shim is imported first "
        f"by this process and by every subprocess that writes; scratch under $TMPDIR; NO BOOK IS RIDDEN",
        f"PIN_ISO_T {PIN_ISO_T} · EDGE_ISO_T {EDGE_ISO_T} (the score edge) · THIRD_ISO_T {THIRD_ISO_T} · "
        f"SNAPSHOT_NAME_T {SNAPSHOT_NAME_T}",
        f"AS_OF_T ({len(AS_OF_T)}): {', '.join(AS_OF_T)} · REQUIRED_META_T {list(REQUIRED_META_T)}",
        f"PANEL_MODULE_T {PANEL_MODULE_T} · PANEL_SHA_PREFIX_T {PANEL_SHA_PREFIX_T} · CENSUS_ROOTS_T "
        f"{list(CENSUS_ROOTS_T)} · FROZEN_OPENS_T ({len(FROZEN_OPENS_T)}): {', '.join(FROZEN_OPENS_T)}",
        f"COLLAR_COLS_T {list(COLLAR_COLS_T)} · SELECTION_T {SELECTION_T!r} · TIER_T {TIER_T!r} · GATES_T "
        f"{GATES_T!r} · CI_T {list(CI_T)} · FORBIDDEN_T {FORBIDDEN_T} (TC11's {FORBIDDEN_TC11_T})",
        f"REG_T {REG_T} · KINDS_T {list(KINDS_T)} · ARM_KINDS_T {[a for a, _ in ARM_KINDS_T]} · COLLARED_KINDS_T "
        f"{list(COLLARED_KINDS_T)} · MANIFEST_KEYS_T {list(MANIFEST_KEYS_T)}",
        f"REGISTERED_T {list(REGISTERED_T)} · REGISTERED_YES_T {list(REGISTERED_YES_T)} · REGISTERED_NO_T "
        f"{list(REGISTERED_NO_T)}",
        f"TABLE_SITES_T to_parquet {TABLES_T}.put_regbook · write_table none · make_put {TABLES_T}.make_put · "
        f"stamp_n {TABLES_T}.put_regbook · REGISTRY_DOORS_T {list(REGISTRY_DOORS_T)} · CALLER_T "
        f"{CALLER_T[0]}.{CALLER_T[1]} · SUBSTRATE_SITE_T {SUBSTRATE_SITE_T[0]}.{SUBSTRATE_SITE_T[1]} "
        f"({SUBSTRATE_PATH_T}(…) only)",
        f"F-ASOF: HOME_T {list(HOME_T)} · LENSES_T {list(LENSES_T)} · STEP_T {STEP_T} · n = {N_DRAW_T} instants "
        f"drawn per tape from one step before the first open to {N_AFTER_T} steps after the last, + the first "
        f"{N_HEAD_T} bar closes + the {N_HEAD_T} instants 1 ms before them (the lineage's filed sample, "
        f"tierc10_census_fixtures.py), stream default_rng([seed, crc32(\"{TAG}|F-ASOF [a]\")]) drawn in HOME_T x "
        f"LENSES_T order · N_SCALAR_T {N_SCALAR_T} · a sabotaged module is judged on {list(QUICK_T)}",
        f"the synthetic builder: n = {N_ROWS_T} rows, stream default_rng([seed, crc32(\"{TAG}|F-DET [synthetic]\")]) · "
        f"n = {N_ARM_T} arm rows + {N_STRIP_T} strip rows per arm, stream default_rng([seed, crc32(\"{TAG}|F-DET "
        f"[synthetic_regbook]\")]) · n = {N_FF_T} full-float rows · WORKER_STEMS_T {list(WORKER_STEMS_T)} at "
        f"{WORKER_LENS_T} in a spawn pool of {POOL_T} · AMENDMENTS_T {list(AMENDMENTS_T)}",
        f"GRID_ID_T {GRID_ID_T} · AXES_T {AXES_T} · CELLS_T ({N_CELLS_T}): {', '.join(CELLS_T)} · EMPTY_CELL_T "
        f"{EMPTY_CELL_T}",
        f"FILES_S_T {list(FILES_S_T)} · SKIPPED_T {SKIPPED_T} · FILES_R_T {list(FILES_R_T)} · NOT_BUILT_T "
        f"{NOT_BUILT_T}",
        f"ROWS_COLS_T {list(ROWS_COLS_T)} · GRID_COLS_T {list(GRID_COLS_T)} · ARM_COLS_T {list(ARM_COLS_T)} · keys "
        f"{ROWS_KEY_T} / ['cell'] / ['symbol'] / {STRIP_KEY_T}",
    ]


def load() -> None:
    """The source texts, the sources in scope, and the synthetic directories with their twins."""
    CTX["src"] = {s: (ROOT / "scripts" / f"{s}.py").read_text(encoding="utf-8") for s in (SHIM_T, TABLES_T, ASOF_T)}
    CTX["scope"] = scope_sources()
    if (SYNTH_ROWS, SYNTH_ARM, SYNTH_STRIP, SYNTH_GRID_ID) != (N_ROWS_T, N_ARM_T, N_STRIP_T, GRID_ID_T):
        halt("the builder's sizes are not the fixture's typed counts")
    seed, base = PINS.pin("seed"), det_root()
    for key, kind, d in (("S", "tables", base / "synthetic"), ("R", "regbook", base / "regbooks" / REG_T)):
        if run_writer(kind, d) != 0:
            halt(f"the synthetic writer ({kind}) did not build its canonical directory")
        CTX[key] = d
        CTX[key + "_files"] = FX.read_dir(d)
        CTX[key + "_twins"] = FX.det_twins(launch(kind), d, STAGE_T, seed)


def main(args) -> int:
    root = Path(FX.opt(args, "--root=", str(ROOT / ENV_T)))
    CTX.clear()
    CTX["tmp"] = tempfile.mkdtemp(prefix="tc12_tables_fx_")
    try:
        load()
        return FX.run_suite(
            args=args, root=root, transcript=TRANSCRIPT_T,
            banner=f"TIER-C12 TABLES FIXTURES at {STAGE_T} — the two table writers, the stamps, the collar, the "
                   f"manifest and the as-of law (L-0.13, L-0.15, L-0.16, L-0.20, L-0.21, L-0.28): no book is ridden "
                   f"— break leg first, RED or void",
            seed=PINS.pin("seed"), fixtures=fixtures(), typed=typed_lines(), **substrate_header())
    finally:
        shutil.rmtree(CTX["tmp"], ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
