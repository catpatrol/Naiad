#!/usr/bin/env python
"""TIER-C11-X · X-FOUND (b) — X's OWN BOOKS: the v6 book, the 9/12 twin, the v6 inputs X1 rides,
and the tide stamps X5 gates on [LEANS_X LX-1.1 (TC11 L-1.6, L-1.7, L-1.3 adopted) · LX-X1.1 ·
LX-X1.2 · LX-X4.1 · LX-X5.1 · LX-0.3 · LX-0.8 · LX-1.4 · LX-0.9].

Contract of record: exchange/queue/2026-09-25_TC11X_APOLLO.md (sha256 40e0c4b7…3c3d, STEP Q
6948316).  Executor HEPHAESTUS; seed 20260925.  Executor readings: research_outputs/tierc11x/
LEANS_X.md (sha 74a989ee…, frozen at c2da417); the stage is REGISTRATION_PLAN.md §3 row 3
(X-FOUND), part (b).  Substrate and lineage code reach this module ONLY through scripts/
tc11x_env.py (`E`, the vendored range-free shim, imported FIRST: the hook arms before any I/O).
This module is in the DECISION CLOSURE (LX-0.4): it imports no range module and nothing under
`analytics` (F-CLOSURE-X legs (i), (ii)); its source carries no hook escape (leg (iv)).
The readings this module builds:
  LX-1.1 / TC11 L-1.6  X's OWN twins.  BASE v6 = TP.run_cell_n(TP.CONTROL_CARD, T9.V6_ROLES,
          CLASSIC5, lo, hi) over (lo, hi) = TP.corridor_n(CLASSIC5), clamped to the pin (hi + 1 ==
          1790294400000).  9/12 = T9.replay9(s, TP.CONTROL_CARD, T9.SWEEP_CELLS[-1], lo, hi) per
          CLASSIC5 asset; SWEEP_CELLS[-1] must be Roles('trigger-9/12', trg_f=9, trg_s=12), all
          else v6's, or HALT; anchored by TP._book_sha over the TC10 window (hi + 1 = TC10's pin,
          READ from research_outputs/tierc10/STEP0_RECORD.json) == P-TRG-2's full-arm b2276fa4….
          TC11's CERTIFIED books are the referees, never inputs.
  LX-1.1 / TC11 L-1.7  F-CTRL, held here as build anchors (a RED anchor writes nothing):
          (a) in process vs tierc6.run_cell(CARD_V6) at FULL FLOAT on the 12 CTRL_COLS (from the
          Trade objects), n == 200, identical exit reasons, window == TP.control_window(), book
          sha f3c68f54…9132 == TC11's certified manifest book_sha.v6; (b) vs TC10's filed
          control_journal.parquet (absolute main path, sha fcbf5db0… typed: TC10 is closed) at
          its 6 dp, the ETH continuation rule, entries after TC10's pin listed as new; (c) vs
          TC11's CERTIFIED books/v6_journal.parquet at 6 dp, its sha == the sha TC11's PROGRESS
          certifies at X-FOUND.  "Differs by > 0" is read cell by cell as NOT EXACTLY EQUAL: a NaN
          against a number (or against a NaN) differs, and the worst |Δ| counts it as inf, never
          dropped by a max() [repair XFB-V1]; (a) also counts the NaN cells of both frames
          (CTRL-A-NAN) beside TP.ctrl_diff; (c) also gates on every shared column being equal
          (CTRL-C-WHOLE, a builder's clause beyond the roll).
  LX-1.1 / TC11 L-1.3  era = the entry bar's CLOSE (E.era_of(entry_close_ms)).
  LX-X4.1  entry_ms is the entry-bar OPEN; the decision instant is entry_close_ms = entry_ms + 4h.
  LX-X1.1  THE v6 INPUTS X1's ride_x consumes, one row per campaign: (symbol, direction,
          entry_i, entry_px = close[entry_i], stop0, r_dist, hi_i), the arm fields (arm_i, arm_ms,
          disp_at_arming) and the anchor, with struct_stop_4h RE-DERIVED at the entry bar and
          asserted equal to the book's (stop_px, r_dist) — HALT otherwise.  The written floats are
          6 dp by the write law, so every float X1 needs rides beside it EXACTLY as float.hex().
  LX-X1.2  window_end_i (the first counter 12/89 cross after arm_i AS KNOWN at the as-of: a cross
          after hi_i is a future bar and is never written; the window is then OPEN and carries
          hi_i + 1) and bound_i = min(window_end_i, hi_i).
  LX-X5.1  THE TIDE STAMPS: the ENTRY-bar tierc7_lab_regime.tide_streak; the trailing CLASSIC5
          q25/q50/q75 edges of T9._trailing_edges over 4h bars with open <= the entry bar (>= 30
          bars, RC.PROVISIONAL_MIN_N, read by object), the band (LR._streak_band; B4 OLD = streak
          >= the trailing q75); the absolute cut (> 206, read BY OBJECT from TC11's P-AGE-1 text of
          record in data/tc11_rec/) as a STAMP ONLY; the arm-bar tierc9.tide_streak_age (the
          rival) as a stamp.  pool_lo_ms (corridor_n's panel start) is recorded for BOOK_SPECS.
  LX-0.3  every TC11 record this module reads is a TC11-FILE row read by ABSOLUTE MAIN path; the
          expected sha is the one TC11's PROGRESS certifies AT X-FOUND (PROGRESS read once, through
          the hook, sha recorded), filed with tc11x_data.record_reads('X-FOUND', …) under keys
          '<path> · tc11x_books'; a resumed run never re-reads PROGRESS, and a later TC11
          re-certification is never re-read (every read asserts the filed sha: HALT on drift).
  LX-0.8 / LX-0.3  PROGRESS is read ONCE at X-FOUND: every PROGRESS read the X-FOUND record files
          (part (a)'s first act and this module's) must carry ONE sha and ONE pin — a fresh read
          HALTs before it is filed if it disagrees with a PROGRESS read already filed, and a resumed
          run HALTs if the filed reads disagree ('PROGRESS-ONCE') [repair XFB-V6].
  LX-1.4  every descriptive table of BOOKS_X.md carries the whole collar: tier, selection_not_a_
          result, gates, would_read_ci_only, m_looks_this_table (the CI-bearing cells: 0 here) and
          m_note (LX-1.4's wording) [repair XFB-V5].
  LX-0.9  one process, no worker pool; nothing clock-like is written.
DECLARED BEFORE THE LOOK: this module computes no X1 variant, no SFP trade, no VA event, no era
cut and no gated book; of the gated book it prints membership counts only (the band counts).

WHAT IT DOES, IN ORDER (compute(), then build() writes)
  1. REFEREES pinned by value before anything is ridden: the filed TC10 control journal (sha
     typed, 200 rows), P-TRG-2's full arm (book_sha256 typed b2276fa4…), TC10's pin read from
     STEP0_RECORD.json (a 4h close before TC11's), X's pin record (TP.stage_d_pin() == the pin).
  2. TC11 READS: PROGRESS (fresh run only) and the three certified TC11 books files F-CTRL (c),
     F-BOOKS-912 (b) and F-TIDE-X compare against, each asserted at its certified sha.
  3. RIDES v6 and 9/12 over the TC11 corridor and over the TC10 window; tierc6.run_cell(CARD_V6).
  4. HOLDS THE ANCHORS: F-CTRL (a)(b)(c); F-BOOKS-912 (a)(b) (+ the v6 base of the same filed
     arm); F-TIDE-X (the TC10-window v6 book's band MEMBERSHIP reproduces P_AGE_1_TIDE_YOUTH
     on its outcome-free columns; every campaign's tide stamps == TC11's certified v6_campaigns;
     the bands prefix-stable); the v6 inputs (struct_stop_4h re-derived).  Any RED -> HALT.
  5. BUILDS the tables; build() writes books/v6_x_{journal,campaigns}.parquet,
     books/trg912_x_{journal,campaigns}.parquet, books/v6_inputs.parquet through TP.make_put
     (6 dp, keyed, the nine as-of stamps), books/build_manifest.json and books/BOOKS_X.md.

WHAT WOULD MAKE THIS WRONG: a corridor whose end is not TC11's pin; a TC10 pin typed instead of
read; F-CTRL (a) at 6 dp only (the reading asks full float); a comparator that lets a NaN pass as
"no difference" (`NaN > 0` is False and `max(0.0, nan)` is 0.0); a TC11 record read without its
certified sha, or re-read after TC11 moved it; two PROGRESS reads at X-FOUND that disagree; an
input stop taken from the book rather than
re-derived; a 6-dp input handed to a ride that must reproduce v6 at 0.000e+00 (use the hex
columns); a window end past the as-of posing as known; the absolute 206 cut used as the band;
any outcome of a gated partition beyond its counts.

Run:  export NAIAD_CACHE_DIR=$HOME/.cache/naiad/snapshots/tc11_20260925 PYTHONDONTWRITEBYTECODE=1
      cd /Users/luis/Naiad/.claude/worktrees/tierc11x
      ~/venvs/naiad/bin/python -B scripts/tc11x_books.py                      # the build of record
      ~/venvs/naiad/bin/python -B scripts/tc11x_books.py --out-dir=research_outputs/tierc11x/books/_det_books/seed_1
                                                                              # F-DET's twin
HALTS IF any referee or anchor above is RED (nothing is written).
"""
from __future__ import annotations

import dataclasses
import hashlib
import io
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import tc11x_env as E                        # noqa: E402  (substrate guard + shim + hook, FIRST)
import tc11x_data as X                       # noqa: E402  (record_reads, certified: plain helpers)

import numpy as np                           # noqa: E402
import pandas as pd                          # noqa: E402

TP, T9, T7, T6, TB, LR = E.TP, E.T9, E.T7, E.T6, E.TB, E.LAB
RC = T9.RC                                   # tierc7_rules: struct_stop_4h as replay9 reads it
V6RULES = E.R6                               # tierc6_rules (CARD_V6)
iso, r6 = TB.iso, TB.r6
MS_4H = TP.MS_4H

# ══════════════════════════════════════════════════════════ CONSTANTS OF RECORD
TIER = "TIER-C11-X"
STAGE = "X-FOUND"
PART = "(b) trailing_pct and X's own books"
PIN_MS = E.PIN_MS                            # 2026-09-25T00:00:00Z [LX-0.1]
PIN_ISO = E.PIN_ISO
SEED = E.SEED                                # nothing here draws
LEAN_TAG = "[LEAN-HEPHAESTUS]"
FLOAT_DP = 6                                 # tierc2_baseline._round_floats at write
M_NOTE = ("m is logged so a reader who later turns a cell into a claim can see how many ways the "
          "tape was cut first")              # LX-1.4 (the TC10 census collar's own wording, as quoted)
COLLAR = {"tier": "TIER-E", "selection_not_a_result": "a SELECTION, not a result",
          "gates": "nothing", "would_read_ci_only": "no CI: descriptive",
          "m_looks_this_table": 0,           # the CI-bearing cells of the table: none in BOOKS_X.md
          "m_note": M_NOTE}                  # LX-1.4, on every descriptive table of BOOKS_X.md
COLLAR_COLS = ("tier", "selection_not_a_result", "gates", "would_read_ci_only",
               "m_looks_this_table", "m_note")                     # LX-1.4's order

OUT = E.OUT / "books"
DET_ROOT = OUT / "_det_books"
JOURNALS = ("v6_x_journal", "trg912_x_journal")
CAMPAIGNS = ("v6_x_campaigns", "trg912_x_campaigns")
INPUTS = "v6_inputs"
PARQUETS = JOURNALS + CAMPAIGNS + (INPUTS,)
MANIFEST = "build_manifest.json"
REPORT = "BOOKS_X.md"
OUTPUT_FILES = tuple(f"{p}.parquet" for p in PARQUETS) + (MANIFEST, REPORT)
JOURNAL_KEY = ["asset", "entry_ms"]
CAMPAIGN_KEY = ["symbol", "entry_ms"]
INPUT_KEY = ["symbol", "entry_ms"]

# the TC10 records read (each on TC10_ALLOW, by absolute main-tree path; TC10 is closed, so the
# referee shas are TYPED, like TC11's L-1.7 / L-1.6 pins) [LX-0.3]
JOURNAL_REL = "research_outputs/tierc10/panel/control_journal.parquet"
TRG2_REL = "research_outputs/tierc10/registrations/P-TRG-2.scored.json"
PAGE1_REL = "research_outputs/tierc10/close/P_AGE_1_TIDE_YOUTH.parquet"
STEP0_REL = "research_outputs/tierc10/STEP0_RECORD.json"
TRG2_FULL_ARM = "trg-9/12 vs card v6 · CLASSIC5 · full"
PAGE1_BAND_ALL = "99-ALL"
FILED_JOURNAL_SHA = "fcbf5db0480416b0a5c7f704987980aea220650cb0764d5dd4095611fae64c1c"
FILED_JOURNAL_N = 200                        # TC11 L-1.7 "(200 rows, sha fcbf5db0…)"
TRG2_BOOK_SHA = "b2276fa487119ef12a8e0434e54f9b77efbfb7ee387b3cb35d2955043c371a8f"  # L-1.6
N_V6 = 200                                   # LX-F.2 F-CTRL (a): "n ≠ 200" fails
V6_BOOK_SHA_ABBREV = ("f3c68f54", "9132")    # LX-F.2 F-CTRL: "book sha f3c68f54…9132"

# the TC11 records read (TC11-FILE rows of TC11_ALLOW, source "main"; certified at X-FOUND)
T11 = "research_outputs/tierc11/"
PROGRESS_REL = T11 + "PROGRESS.json"
TC11_BOOKS_READ = ("books/v6_journal.parquet", "books/v6_campaigns.parquet",
                   "books/build_manifest.json")
TC11_BOOKS_USE = {
    "books/v6_journal.parquet": "F-CTRL (c) referee at 6 dp",
    "books/v6_campaigns.parquet": "F-TIDE-X referee (TC11's certified band per campaign)",
    "books/build_manifest.json": "F-CTRL (a) book_sha.v6; F-BOOKS-912 (b) book_sha.trg912",
}
READER = "tc11x_books"
KEY_SUFFIX = " · " + READER
PAGE1_MEMBERSHIP = ("n", "n_assets", "n_left_censored", "streak_bars_at_entry_min",
                    "streak_bars_at_entry_median", "streak_bars_at_entry_max")
BAND_CODES = ("B1", "B2", "B3", "B4")        # LR.STREAK_LABELS order; B4 = OLD

CAMPAIGN_COLUMNS = (
    "symbol", "entry_ms", "book", "roles_name", "lane", "direction",
    "arm_i", "arm_open_ms", "arm_close_ms",
    "entry_i", "entry_open_ms", "entry_close_ms",
    "exit_i", "exit_ms", "exit_close_ms", "exit_reason", "open_at_asof",
    "entry_px", "stop_px", "r_dist", "atr_at_entry",
    "hi_i", "window_end_i", "window_end_close_ms", "window_open_at_asof", "bound_i",
    "n_advances", "harvested", "harvest_i", "harvest_close_ms", "reached_1r",
    "net_r", "gross_r", "fee_r", "funding_r",
    "era_of_entry", "entry_bar_straddles_era_cut",
    "tide_state_entry", "tide_streak_entry", "tide_left_censored",
    "tide_trailing_edge_q25", "tide_trailing_edge_q50", "tide_trailing_edge_q75",
    "tide_band", "tide_band_label", "tide_abs_gt206",
    "tide_streak_age_arm", "tide_streak_age_arm_censored",
    "entered_after_tc10_pin", "continuation",
)
NULL_IFF = {                                 # column -> (flag column, flag value when null)
    "window_end_close_ms": ("window_open_at_asof", True),
    "harvest_i": ("harvested", False),
    "harvest_close_ms": ("harvested", False),
    "tide_trailing_edge_q25": ("tide_band", None),
    "tide_trailing_edge_q50": ("tide_band", None),
    "tide_trailing_edge_q75": ("tide_band", None),
    "tide_band_label": ("tide_band", None),
}
TIDE_COLS = ("tide_state_entry", "tide_streak_entry", "tide_left_censored",
             "tide_trailing_edge_q25", "tide_trailing_edge_q50", "tide_trailing_edge_q75",
             "tide_band", "tide_band_label", "tide_abs_gt206",
             "tide_streak_age_arm", "tide_streak_age_arm_censored")
HEX_OF = {"entry_px": "entry_px_hex", "stop0": "stop0_hex", "r_dist": "r_dist_hex",
          "atr_at_entry": "atr_at_entry_hex", "disp_at_arming": "disp_at_arming_hex",
          "anchor": "anchor_hex"}
INPUT_COLUMNS = (
    "symbol", "entry_ms", "direction", "lane", "roles_name",
    "arm_i", "arm_ms", "disp_at_arming",
    "entry_i", "entry_close_ms", "entry_px", "stop0", "r_dist", "atr_at_entry",
    "anchor", "anchor_bar", "anchor_bar_ms",
    "hi_i", "window_end_i", "window_open_at_asof", "bound_i",
) + tuple(HEX_OF.values())
JOURNAL_REQUIRED = ("asset", "lane", "entry_ms", "direction", "arm_ms", "exit_reason",
                    "exit_ts") + tuple(TP.CTRL_COLS)

READINGS = (
    f"{LEAN_TAG} LX-1.1 (TC11 L-1.6 adopted as X's OWN twins) BASE v6 = TP.run_cell_n("
    f"TP.CONTROL_CARD, T9.V6_ROLES, CLASSIC5, lo, hi) over (lo, hi) = TP.corridor_n(CLASSIC5), "
    f"clamped to the pin: hi + 1 == {PIN_MS} ({PIN_ISO}).",
    f"{LEAN_TAG} LX-1.1 (TC11 L-1.6) 9/12 = T9.replay9(s, TP.CONTROL_CARD, T9.SWEEP_CELLS[-1], lo, "
    f"hi) per CLASSIC5 asset (SWEEP_CELLS[-1] must be Roles('trigger-9/12', trg_f=9, trg_s=12), "
    f"else HALT); anchored by TP._book_sha over the TC10 window (hi + 1 = TC10's pin, READ from "
    f"{STEP0_REL}) == P-TRG-2.scored.json's full-arm book_sha256 {TRG2_BOOK_SHA[:8]}….",
    f"{LEAN_TAG} LX-1.1 (TC11 L-1.7 + X's leg (c)) F-CTRL: (a) vs tierc6.run_cell(CARD_V6) at FULL "
    f"FLOAT on the 12 CTRL_COLS (the Trade objects), n == {N_V6}, exit reasons identical, window "
    f"== TP.control_window(), book sha {V6_BOOK_SHA_ABBREV[0]}…{V6_BOOK_SHA_ABBREV[1]} == TC11's "
    f"certified book_sha.v6; (b) vs TC10's filed control_journal.parquet (sha "
    f"{FILED_JOURNAL_SHA[:8]}…, absolute main path) at 6 dp — closed campaigns exact, the "
    f"corridor_end row a continuation (entry/stop/r_dist exact, live exit at or after TC10's pin, "
    f"n_advances and mfe_r no smaller), entries after TC10's pin listed as new; (c) vs TC11's "
    f"CERTIFIED books/v6_journal.parquet at 6 dp, its sha == the sha TC11's PROGRESS certifies at "
    f"X-FOUND.  'Differs by > 0' is read per cell as NOT EXACTLY EQUAL (a NaN on either side "
    f"differs; the worst |Δ| counts it as inf); (a) also counts NaN cells in both frames; (c) also "
    f"requires every shared column equal.  A RED anchor writes nothing.",
    f"{LEAN_TAG} LX-1.1 (TC11 L-1.3) era = the entry bar's CLOSE (E.era_of(entry_close_ms)); "
    f"LX-X4.1 entry_ms is the entry-bar OPEN, entry_close_ms = entry_ms + 4h.",
    f"{LEAN_TAG} LX-X1.1 THE v6 INPUTS (books/{INPUTS}.parquet), one row per v6 campaign: symbol, "
    f"direction, entry_i, entry_px = close[entry_i], stop0, r_dist, hi_i, the arm fields (arm_i, "
    f"arm_ms, disp_at_arming) and the anchor; struct_stop_4h RE-DERIVED at the entry bar "
    f"(min_stop_atr = CONTROL_CARD.entry_rail_atr, forbidden=None, as replay9) and asserted equal "
    f"to the book's (stop_px, r_dist) — HALT otherwise; every float ride_x needs rides beside its "
    f"6-dp column EXACTLY as float.hex() (the *_hex columns).",
    f"{LEAN_TAG} LX-X1.2 window_end_i = the first counter 12/89 cross after arm_i AS KNOWN at the "
    f"as-of (a cross after hi_i is never written: the window is OPEN and carries hi_i + 1); "
    f"bound_i = min(window_end_i, hi_i).",
    f"{LEAN_TAG} LX-X5.1 THE TIDE STAMPS: the ENTRY-bar tide_streak (tierc7_lab_regime); the "
    f"trailing CLASSIC5 q25/q50/q75 of T9._trailing_edges over 4h bars with open <= the entry bar "
    f"(>= RC.PROVISIONAL_MIN_N bars); the band by LR._streak_band, B4 OLD = streak >= trailing "
    f"q75; the absolute cut (read BY OBJECT from TC11's P-AGE-1 text of record) as a STAMP ONLY; "
    f"the arm-bar tierc9.tide_streak_age (the rival) as a stamp; pool_lo_ms = corridor_n's panel "
    f"start, recorded for BOOK_SPECS (X5).",
    f"{LEAN_TAG} LX-0.3 THE SHA-FIRST READ LAW at X-FOUND: TC11's {', '.join(TC11_BOOKS_READ)} "
    f"read by ABSOLUTE MAIN path (TC11-FILE rows), each asserted at the sha TC11's PROGRESS "
    f"certifies at X-FOUND (PROGRESS read once through the hook, its sha recorded), filed with "
    f"tc11x_data.record_reads('X-FOUND', …) under keys '<path>{KEY_SUFFIX}'; a resumed run never "
    f"re-reads PROGRESS; a later TC11 re-certification is never re-read (HALT on drift). "
    f"Comparators, never inputs.",
    f"{LEAN_TAG} LX-0.8 / LX-0.3 PROGRESS READ ONCE AT X-FOUND: every PROGRESS read filed in "
    f"data/TC11_READS_X-FOUND.json (the ranges first act's and {READER}'s) carries one sha and one "
    f"pin; a fresh read that disagrees with a filed one HALTs before it is filed, and a resumed run "
    f"HALTs on filed reads that disagree (PROGRESS-ONCE).",
    f"{LEAN_TAG} LX-1.4 THE COLLAR on every descriptive table of {REPORT}: "
    + ", ".join(f"{k} = {COLLAR[k]!r}" for k in COLLAR_COLS)
    + " (no table here carries a CI, so no cell is CI-bearing).",
    f"{LEAN_TAG} LX-0.9 COMPUTE: one process, no worker pool; no clock field is written.",
    f"{LEAN_TAG} DECLARED BEFORE THE LOOK: no X1 variant, SFP trade, VA event, era cut or gated "
    f"book is computed here; of the gated book only its membership counts (the band counts) are "
    f"printed; F-TIDE-X compares P_AGE_1 on its outcome-free columns {list(PAGE1_MEMBERSHIP)}.",
)


def _halt(msg: str) -> None:
    raise SystemExit(f"HALT: {msg}")


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


# ═══════════════════════════════════════════════════════════════ THE REFEREES
_TC10: dict = {}


def tc10_pin() -> int:
    """TC10's pin, READ from STEP0_RECORD.json key as_of_last_closed_4h_close_ms (a TC10_ALLOW
    record) — never typed [LX-F.2 F-BOOKS-912 (a)].  HALTS IF it is not a 4h close before TC11's
    pin or its ISO twin disagrees."""
    if "pin" not in _TC10:
        rec = json.loads(E.tc10_record(STEP0_REL).read_text(encoding="utf-8"))
        ms = rec.get("as_of_last_closed_4h_close_ms")
        if not isinstance(ms, int) or ms % MS_4H or not ms < PIN_MS \
                or iso(ms) != rec.get("as_of_last_closed_4h"):
            _halt(f"{STEP0_REL}: as_of_last_closed_4h_close_ms {ms!r} is not a 4h close before "
                  f"{PIN_ISO} matching its ISO twin {rec.get('as_of_last_closed_4h')!r}")
        _TC10["pin"] = int(ms)
    return _TC10["pin"]


def filed_control_journal() -> tuple[pd.DataFrame, str, int]:
    """TC10's filed control journal (TC10_ALLOW; absolute main path): (frame, sha256, bytes), the
    frame parsed from the very bytes hashed."""
    b = E.tc10_record(JOURNAL_REL).read_bytes()
    return pd.read_parquet(io.BytesIO(b)), sha_bytes(b), len(b)


def filed_trg2() -> dict:
    """P-TRG-2.scored.json's full arm {book_sha256, base_sha256, n, …} (TC10_ALLOW)."""
    rec = json.loads(E.tc10_record(TRG2_REL).read_text(encoding="utf-8"))
    return rec["arms"][TRG2_FULL_ARM]


def filed_page1() -> pd.DataFrame:
    return pd.read_parquet(io.BytesIO(E.tc10_record(PAGE1_REL).read_bytes()))


def referee_findings(filed: pd.DataFrame, fsha: str, trg2: dict) -> list[str]:
    """The TC10 referees, pinned BY VALUE: CTRL-B-REFEREE the filed control journal is not
    sha256 FILED_JOURNAL_SHA with FILED_JOURNAL_N rows; 912-REFEREE P-TRG-2's full arm is not
    book_sha256 TRG2_BOOK_SHA; ASOF-REFEREE X's pin record (TP.stage_d_pin) does not name the
    pin, or TC10's pin (STEP0_RECORD) is not the filed journal's as-of."""
    out = []
    if fsha != FILED_JOURNAL_SHA or len(filed) != FILED_JOURNAL_N:
        out.append(f"CTRL-B-REFEREE: the filed control journal is sha256 {fsha[:16]}… with "
                   f"{len(filed)} rows, not the typed {FILED_JOURNAL_SHA[:16]}… / "
                   f"{FILED_JOURNAL_N} rows")
    if str(trg2.get("book_sha256")) != TRG2_BOOK_SHA:
        out.append(f"912-REFEREE: P-TRG-2's full arm binds {str(trg2.get('book_sha256'))[:16]}…, "
                   f"not the typed {TRG2_BOOK_SHA[:16]}…")
    if TP.stage_d_pin() != PIN_MS:
        out.append(f"ASOF-REFEREE: X's pin record names {TP.stage_d_pin()}, not {PIN_MS}")
    asof = sorted(set(str(x) for x in filed["as_of_last_closed_4h"]))
    if asof != [iso(tc10_pin())]:
        out.append(f"ASOF-REFEREE: the filed journal's as-of {asof} is not TC10's pin "
                   f"{iso(tc10_pin())} (STEP0_RECORD)")
    return out


def abs_tide_cut() -> int:
    """LX-X5.1's absolute cut, READ BY OBJECT from TC11's P-AGE-1 registration (the text of record
    'refuse age > N bars' and its SHADOW tier-E arm 'refuse streak > N bars'), in X's extraction
    data/tc11_rec/registrations/REGISTRATIONS.json (certified at X-D).  HALTS unless both say one N."""
    p = E.TC11_REC / "registrations" / "REGISTRATIONS.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    regs = [r for r in doc.get("registrations") or [] if r.get("registration") == "P-AGE-1"]
    if len(regs) != 1:
        _halt(f"TC11's REGISTRATIONS.json holds {len(regs)} P-AGE-1 registrations, not one")
    a = re.findall(r"refuse age > (\d+) bars", str(regs[0].get("text_of_record", "")))
    b = [x for arm in (regs[0].get("operative_spec") or {}).get("tier_e_arms") or []
         for x in re.findall(r"^SHADOW absolute: refuse streak > (\d+) bars", str(arm))]
    if len(a) != 1 or len(b) != 1 or a[0] != b[0]:
        _halt(f"P-AGE-1's absolute cut is not one number (text {a}, SHADOW arm {b}) [LX-X5.1]")
    return int(a[0])


# ═════════════════════════════════════════════ THE TC11 READS (LX-0.3, at X-FOUND)
_GOT: dict[str, str] = {}          # path -> sha256 of the bytes THIS reader used (F-TC11-READ)
_TC11_BYTES: dict[str, bytes] = {}


def reads_key(path: str) -> str:
    return path + KEY_SUFFIX


def progress_once_findings(entries: dict, fresh: dict | None = None) -> list[str]:
    """PROGRESS-ONCE [LX-0.8 'decided ONCE, at X-FOUND'; LX-0.3]: every PROGRESS read the X-FOUND
    record files — whichever part filed it (the ranges first act's, this module's) — and, when
    given, a FRESH read about to be filed, carry ONE sha256 and ONE pin value.  Pure: `entries`
    is the record's whole `entries` map; `fresh` is {"sha256", "pin_value"} of a read not yet
    filed.  A record with a single PROGRESS read (or none) is clean."""
    reads = {k: v for k, v in sorted(entries.items()) if v.get("path") == PROGRESS_REL}
    if fresh is not None:
        reads = dict(reads, **{"<the fresh read, not yet filed>": fresh})
    shas = sorted({str(v.get("sha256")) for v in reads.values()})
    pins = sorted({repr(v.get("pin_value")) for v in reads.values()})
    out = []
    if len(shas) > 1 or len(pins) > 1:
        out.append("PROGRESS-ONCE: the PROGRESS reads of X-FOUND disagree — "
                   + "; ".join(f"{k}: sha {str(v.get('sha256'))[:12]}… pin {v.get('pin_value')!r}"
                               for k, v in reads.items())
                   + " — X-FOUND reads PROGRESS once [LX-0.8; LX-0.3]")
    return out


def tc11_reads(fresh_ok: bool = True) -> tuple[dict, str]:
    """This module's X-FOUND TC11 reads: resumed from data/TC11_READS_X-FOUND.json (its own keys
    only), or — the first build — TC11's PROGRESS read NOW through the hook (a TC11-FILE row,
    sha recorded at the read) and the certifying stage and sha of each file in TC11_BOOKS_READ
    filed with X.record_reads.  HALTS IF the record holds a partial set of this module's keys,
    PROGRESS names another pin, no COMPLETE TC11 stage certifies a file, or the PROGRESS reads of
    X-FOUND disagree (PROGRESS-ONCE: a fresh read is checked against the filed ones BEFORE it is
    filed; a resumed run checks the filed ones) [repair XFB-V6]."""
    p = X.reads_path(STAGE)
    have, every = {}, {}
    if p.is_file():
        doc = json.loads(p.read_text(encoding="utf-8"))
        every = dict(doc.get("entries") or {})
        have = {k: v for k, v in every.items() if k.endswith(KEY_SUFFIX)}
    need = [reads_key(PROGRESS_REL)] + [reads_key(T11 + r) for r in TC11_BOOKS_READ]
    got = [k for k in need if k in have]
    if len(got) == len(need):
        once = progress_once_findings(every)
        if once:
            _halt(" | ".join(once))
        return {k: have[k] for k in need}, "resumed from the filed X-FOUND record (PROGRESS not re-read)"
    if got:
        _halt(f"{X.rel(p)} holds {len(got)}/{len(need)} of {READER}'s reads — a partial record; "
              f"never rewritten [LX-0.3]")
    if not fresh_ok:
        _halt("F-DET's rebuild needs the filed X-FOUND reads — run the build of record first")
    praw = _read_main(PROGRESS_REL)
    psha = sha_bytes(praw)
    prog = json.loads(praw.decode("utf-8"))
    if prog.get(X.PIN_KEY) != PIN_MS:
        _halt(f"TC11's PROGRESS names {X.PIN_KEY} {prog.get(X.PIN_KEY)!r}, not {PIN_MS} [LX-0.1]")
    once = progress_once_findings(every, fresh={"sha256": psha, "pin_value": prog.get(X.PIN_KEY)})
    if once:
        _halt(" | ".join(once) + " — nothing filed")
    new = {reads_key(PROGRESS_REL): {
        "class": "TC11-FILE", "path": PROGRESS_REL, "tree": "main (absolute, read-only)",
        "sha256": psha, "bytes": len(praw), "sha_law": "recorded at the read",
        "reader": "scripts/tc11x_books.py (armed; E.tc11_record)",
        "purpose": "the shas TC11-BOOKS certifies at X-FOUND [LX-0.3]",
        "pin_key": X.PIN_KEY, "pin_value": prog.get(X.PIN_KEY)}}
    for r in TC11_BOOKS_READ:
        stage, sha, nbytes = X.certified(prog, T11 + r)
        new[reads_key(T11 + r)] = {
            "class": "TC11-FILE", "path": T11 + r, "tree": "main (absolute, read-only)",
            "certifying_stage": stage, "certified_sha256": sha, "certified_bytes": nbytes,
            "progress_sha256": psha,
            "byte_source": "main working copy, absolute path (a comparator; never extracted)",
            "reader": "scripts/tc11x_books.py (armed; E.tc11_record; sha asserted at every read)",
            "used_by": TC11_BOOKS_USE[r]}
    X.record_reads(STAGE, new)
    return new, "fresh: PROGRESS read now and filed"


def _read_main(path: str) -> bytes:
    """The bytes of a TC11-FILE row (source main) by absolute main path; their sha is kept in
    _GOT for F-TC11-READ's FILE clause."""
    if path not in _TC11_BYTES:
        with open(E.tc11_record(path), "rb") as f:
            b = f.read()
        _TC11_BYTES[path] = b
        _GOT[path] = sha_bytes(b)
    return _TC11_BYTES[path]


def read_certified(rel: str, reads: dict) -> bytes:
    """A certified TC11 books file, asserted at the sha filed at X-FOUND.  HALTS on any drift:
    a later TC11 re-certification is printed by the landing printer, never re-read [LX-0.3]."""
    e = reads[reads_key(T11 + rel)]
    b = _read_main(T11 + rel)
    if sha_bytes(b) != e["certified_sha256"] or len(b) != int(e["certified_bytes"]):
        _halt(f"{T11 + rel}: the main working copy hashes to {sha_bytes(b)[:12]}… ({len(b)} B), not "
              f"the {e['certifying_stage']}-certified {e['certified_sha256'][:12]}… filed at X-FOUND "
              f"— never re-read after a re-certification [LX-0.3; LX-C.6]")
    return b


def tc11_frames(reads: dict) -> dict:
    return {"v6_journal": pd.read_parquet(io.BytesIO(read_certified("books/v6_journal.parquet",
                                                                    reads))),
            "v6_campaigns": pd.read_parquet(io.BytesIO(read_certified(
                "books/v6_campaigns.parquet", reads))),
            "manifest": json.loads(read_certified("books/build_manifest.json",
                                                  reads).decode("utf-8"))}


# ═══════════════════════════════════════════════════════════════ THE CORRIDORS
def corridor(pin_close_iso: str | None = None) -> tuple[int, int, dict]:
    """(lo, hi, meta) = TP.corridor_n(CLASSIC5[, pin]).  With no pin: the full TC11 corridor,
    HALT unless its end is the pin; a pin may only look back."""
    lo, hi, meta = TP.corridor_n(E.CLASSIC5, pin_close_iso=pin_close_iso)
    want = PIN_MS if pin_close_iso is None else TP._iso_ms(pin_close_iso)
    if hi + 1 != want:
        _halt(f"corridor end {iso(hi + 1)} != {iso(want)}")
    return lo, hi, meta


def tc10_window() -> tuple[int, int, dict]:
    return corridor(iso(tc10_pin()))


# ══════════════════════════════════════════════════════════════════ THE BOOKS
def r912():
    """T9.SWEEP_CELLS[-1], PROVEN to be the 9/12 trigger cell: exactly Roles(name='trigger-9/12',
    trg_f=9, trg_s=12) with every other field v6's.  HALTS otherwise."""
    cell = T9.SWEEP_CELLS[-1]
    want = dataclasses.replace(T9.V6_ROLES, name="trigger-9/12", trg_f=9, trg_s=12)
    if type(cell) is not T9.Roles or cell != want:
        _halt(f"T9.SWEEP_CELLS[-1] is {cell!r}, not {want!r} — the 9/12 book would ride another "
              f"trigger under its name [LX-1.1 L-1.6]")
    return cell


def _check_window(lo: int, hi: int) -> None:
    lo_c, hi_c, _ = TP.corridor_n(E.CLASSIC5)
    if hi > hi_c or (hi + 1) % MS_4H or lo > hi:
        _halt(f"window [{iso(lo)}, {iso(hi + 1)}) — the end must be a 4h bar close no later than "
              f"the corridor end {iso(hi_c + 1)}")


def v6_book(lo: int, hi: int) -> list:
    """BASE v6 [LX-1.1 L-1.6]: the known control, unfiled (TP.is_control_book)."""
    return TP.run_cell_n(TP.CONTROL_CARD, T9.V6_ROLES, E.CLASSIC5, lo, hi)


def trg912_book(lo: int, hi: int) -> list:
    """9/12 [LX-1.1 L-1.6]: T9.replay9 per CLASSIC5 asset, in CLASSIC5 order."""
    roles = r912()
    _check_window(lo, hi)
    out = []
    for s in E.CLASSIC5:
        _, t = T9.replay9(s, TP.CONTROL_CARD, roles, lo, hi)
        out += t
    return out


def book_sha(book) -> str:
    """TP._book_sha: sha256 of the sorted [symbol, lane, entry_ms, repr(net_r)] rows."""
    return TP._book_sha(book)


def full_float_frame(book) -> pd.DataFrame:
    """The 12 CTRL_COLS at FULL FLOAT from the Trade objects (n_advances = len(advances)), with
    asset, entry_ms and exit_reason — F-CTRL (a)'s comparand [LX-F.2 "at full float"]."""
    rows = []
    for t in book:
        r = {"asset": str(t.symbol), "entry_ms": int(t.entry_ms), "exit_reason": str(t.exit_reason)}
        for c in TP.CTRL_COLS:
            r[c] = float(len(t.advances)) if c == "n_advances" else float(getattr(t, c))
        rows.append(r)
    return pd.DataFrame(rows, columns=["asset", "exit_reason"] + list(TP.CTRL_COLS))


def written_journal(book) -> pd.DataFrame:
    """The journal as it is written: TP.journal_frame, then the lineage's _round_floats (6 dp)."""
    return TB._round_floats(TP.journal_frame(book), FLOAT_DP)


# ══════════════════════════════════════════════════════ CAMPAIGN-FIELD SOURCES
def ride_bounds(sym: str, roles, lo_ms: int, hi_ms: int) -> tuple[int, int, int]:
    """replay9's own (lo_i, hi_i) (tierc9.py:381-383) and the tape length."""
    f = T9.frame(sym)["f"]
    lo_i, hi_i = T7._idx_range(f.open_ms, lo_ms, hi_ms)
    return max(lo_i, roles.floor_bars), hi_i, len(f.c)


def arm_index(sym: str, roles, lo_ms: int, hi_ms: int) -> tuple[dict, int, int]:
    """{(arm_i, direction): Arming} over the ride's window (T9.armings9 with replay9's bounds)."""
    lo_i, hi_i, n = ride_bounds(sym, roles, lo_ms, hi_ms)
    idx = {}
    for a in T9.armings9(sym, roles, lo_i, hi_i):
        k = (int(a.arm_i), int(a.direction))
        if k in idx:
            _halt(f"{sym}: two armings at arm_i {k[0]} direction {k[1]}")
        idx[k] = a
    return idx, hi_i, n


def known_window_end(end_i: int, hi_i: int) -> int:
    """The window end AS KNOWN at the ride's as-of [LX-X1.2]: armings9's first counter cross if it
    closed by the as-of (end_i <= hi_i); otherwise hi_i + 1 — the window is OPEN."""
    return int(end_i) if int(end_i) <= int(hi_i) else int(hi_i) + 1


def entry_streak(t) -> tuple[int, bool, int]:
    """(run, left_censored, state) at the ENTRY bar [LX-X5.1]: LR.tide_streak, read as
    tc7g_tables' _tag_trailing reads it (left-censored iff start == TIDE_WARM_BARS)."""
    state, run, start = LR.tide_streak(t.symbol)
    i = int(t.entry_i)
    return int(run[i]), bool(int(start[i]) == int(LR.TIDE_WARM_BARS)), int(state[i])


def tide_pool(lo: int, hi: int) -> dict:
    """The CLASSIC5 bar pool of the tide streak, WITH TIMES, bars with lo <= open <= hi."""
    return T9._trailing_pool(lo, hi)


def trailing_edges(t, pool: dict):
    """[q25, q50, q75] over the pool prefix open_ms <= the entry bar's open (inclusive), or None
    while that prefix holds < RC.PROVISIONAL_MIN_N bars [LX-X5.1]."""
    f = T9.frame(t.symbol)["f"]
    return T9._trailing_edges(pool, int(f.open_ms[int(t.entry_i)]))["streak_bar"]


def band_of(run: int, edges) -> int | None:
    """LR._streak_band (np.digitize, right=False): 0 B1 … 3 B4 OLD (streak >= q75); the lab's
    no-null-under-warm-edges HALT kept."""
    if edges is None:
        return None
    sb = LR._streak_band(int(run), edges)
    if sb is None:
        _halt("a campaign has no tide streak band under warm trailing edges")
    return int(sb)


def campaign_rows(book, roles, lo: int, hi: int, pool: dict, name: str, abs_cut: int,
                  tc10_ms: int) -> pd.DataFrame:
    """ONE ROW PER CAMPAIGN (CAMPAIGN_COLUMNS), keyed (symbol, entry_ms), at full precision."""
    arms_of: dict = {}
    rows = []
    for t in book:
        s = t.symbol
        if s not in arms_of:
            arms_of[s] = arm_index(s, roles, lo, hi)
        arms, hi_i, _n = arms_of[s]
        f = T9.frame(s)["f"]
        d = int(t.direction)
        a = arms.get((int(t.arm_i), d))
        if a is None:
            _halt(f"{s} {iso(int(t.entry_ms))}: no arming at arm_i {t.arm_i}")
        if int(f.open_ms[int(t.entry_i)]) != int(t.entry_ms) or \
                int(f.open_ms[int(t.arm_i)]) != int(t.arm_ms) or \
                int(f.open_ms[int(t.exit_i)]) != int(t.exit_ms):
            _halt(f"{s} {iso(int(t.entry_ms))}: an index does not open at its ms")
        if not (int(t.arm_i) <= int(t.entry_i) <= int(t.exit_i) <= hi_i):
            _halt(f"{s} {iso(int(t.entry_ms))}: arm/entry/exit outside the ride [.., hi_i {hi_i}]")
        we = known_window_end(int(a.window_end_i), hi_i)
        if not (int(t.entry_i) < we <= hi_i + 1):
            _halt(f"{s} {iso(int(t.entry_ms))}: entry outside its window, or a window end after "
                  f"the as-of (look-ahead)")
        closed = we <= hi_i
        if t.harvested and int(f.open_ms[int(t.harvest_i)]) != int(t.harvest_ms):
            _halt(f"{s} {iso(int(t.entry_ms))}: harvest_i does not open at harvest_ms")
        run, cens, state = entry_streak(t)
        ed = trailing_edges(t, pool)
        sb = band_of(run, ed)
        age_arm, age_cens = T9.tide_streak_age(t, roles)
        entry_close = int(t.entry_ms) + MS_4H
        rows.append({
            "symbol": s, "entry_ms": int(t.entry_ms), "book": name,
            "roles_name": roles.name, "lane": str(t.lane), "direction": d,
            "arm_i": int(t.arm_i), "arm_open_ms": int(t.arm_ms),
            "arm_close_ms": int(t.arm_ms) + MS_4H,
            "entry_i": int(t.entry_i), "entry_open_ms": int(t.entry_ms),
            "entry_close_ms": entry_close,
            "exit_i": int(t.exit_i), "exit_ms": int(t.exit_ms),
            "exit_close_ms": int(t.exit_ms) + MS_4H,
            "exit_reason": str(t.exit_reason),
            "open_at_asof": str(t.exit_reason) == "corridor_end",
            "entry_px": float(t.entry_px), "stop_px": float(t.stop_px),
            "r_dist": float(t.r_dist), "atr_at_entry": float(t.atr_at_entry),
            "hi_i": int(hi_i), "window_end_i": int(we),
            "window_end_close_ms": (int(f.open_ms[we]) + MS_4H if closed else None),
            "window_open_at_asof": not closed, "bound_i": int(min(we, hi_i)),
            "n_advances": int(len(t.advances)),
            "harvested": bool(t.harvested),
            "harvest_i": int(t.harvest_i) if t.harvested else None,
            "harvest_close_ms": (int(t.harvest_ms) + MS_4H if t.harvested else None),
            "reached_1r": bool(t.reached_1r),
            "net_r": float(t.net_r), "gross_r": float(t.gross_r),
            "fee_r": float(t.fee_r), "funding_r": float(t.funding_r),
            "era_of_entry": str(E.era_of(entry_close)),
            "entry_bar_straddles_era_cut": bool(int(t.entry_ms) <= E.ERA_CUT_MS < entry_close),
            "tide_state_entry": state, "tide_streak_entry": run, "tide_left_censored": cens,
            "tide_trailing_edge_q25": (float(ed[0]) if ed is not None else None),
            "tide_trailing_edge_q50": (float(ed[1]) if ed is not None else None),
            "tide_trailing_edge_q75": (float(ed[2]) if ed is not None else None),
            "tide_band": (BAND_CODES[sb] if sb is not None else None),
            "tide_band_label": (LR.STREAK_LABELS[sb] if sb is not None else None),
            "tide_abs_gt206": bool(int(run) > int(abs_cut)),
            "tide_streak_age_arm": int(age_arm),
            "tide_streak_age_arm_censored": bool(age_cens),
            "entered_after_tc10_pin": bool(entry_close > tc10_ms),
            "continuation": bool(entry_close <= tc10_ms <= int(t.exit_ms)),
        })
    df = pd.DataFrame(rows, columns=list(CAMPAIGN_COLUMNS))
    for c in ("window_end_close_ms", "harvest_i", "harvest_close_ms"):
        df[c] = df[c].astype("Int64")
    for c in ("tide_trailing_edge_q25", "tide_trailing_edge_q50", "tide_trailing_edge_q75"):
        df[c] = df[c].astype(float)
    return df


# ═══════════════════════════════════════════════════════════ THE v6 INPUTS (LX-X1.1)
def v6_inputs(book, lo: int, hi: int) -> list[dict]:
    """One dict per v6 campaign, at FULL precision: what X1's ride_x consumes [LX-X1.1].  The stop
    is RE-DERIVED through RC.struct_stop_4h at the entry bar exactly as replay9 calls it and must
    equal the book's (stop_px, r_dist) — HALT otherwise ('INPUTS-STOP'); so must entry_px ==
    close[entry_i], atr, the anchor, the lane ('card') and the exit bar (<= hi_i)."""
    card = TP.CONTROL_CARD
    arms_of: dict = {}
    out = []
    for t in book:
        s = t.symbol
        st = T9.frame(s)
        f = st["f"]
        if s not in arms_of:
            arms_of[s] = arm_index(s, T9.V6_ROLES, lo, hi)
        arms, hi_i, _n = arms_of[s]
        ti, d = int(t.entry_i), int(t.direction)
        e = float(f.c[ti])
        atr = float(f.atr[ti])
        stp = RC.struct_stop_4h(st["pv4"], ti, e, d, atr, min_stop_atr=card.entry_rail_atr,
                                forbidden=None)
        why = []
        if str(t.lane) != "card":
            why.append(f"lane {t.lane!r}")
        if int(f.open_ms[ti]) != int(t.entry_ms):
            why.append("entry_ms is not the entry bar's open")
        if e != float(t.entry_px):
            why.append(f"entry_px {t.entry_px!r} != close[entry_i] {e!r}")
        if stp is None or stp.stop_px != float(t.stop_px) or stp.r_dist != float(t.r_dist):
            why.append(f"INPUTS-STOP: the stop {t.stop_px!r}/{t.r_dist!r} does not re-derive "
                       f"({None if stp is None else (stp.stop_px, stp.r_dist)})")
        if atr != float(t.atr_at_entry):
            why.append("atr_at_entry differs")
        if stp is not None and float(stp.anchor) != float(t.anchor):
            why.append("the anchor differs")
        ab_ms = (int(f.open_ms[stp.anchor_bar]) if (stp is not None and stp.anchor_bar >= 0)
                 else -1)
        if stp is not None and ab_ms != int(t.anchor_bar_ms):
            why.append("anchor_bar_ms differs")
        if int(t.exit_i) > hi_i:
            why.append("exit beyond the corridor edge")
        a = arms.get((int(t.arm_i), d))
        if a is None:
            why.append(f"no arming at arm_i {t.arm_i}")
        if why:
            _halt(f"v6_inputs — {s} {iso(int(t.entry_ms))} is not a v6 campaign of this "
                  f"card/corridor: {why}")
        we = known_window_end(int(a.window_end_i), hi_i)
        row = {"symbol": s, "entry_ms": int(t.entry_ms), "direction": d, "lane": str(t.lane),
               "roles_name": T9.V6_ROLES.name, "arm_i": int(t.arm_i), "arm_ms": int(t.arm_ms),
               "disp_at_arming": float(t.disp_at_arming),
               "entry_i": ti, "entry_close_ms": int(t.entry_ms) + MS_4H, "entry_px": e,
               "stop0": float(stp.stop_px), "r_dist": float(stp.r_dist), "atr_at_entry": atr,
               "anchor": float(stp.anchor), "anchor_bar": int(stp.anchor_bar),
               "anchor_bar_ms": ab_ms, "hi_i": int(hi_i), "window_end_i": int(we),
               "window_open_at_asof": bool(we > hi_i), "bound_i": int(min(we, hi_i))}
        for c, h in HEX_OF.items():
            row[h] = float(row[c]).hex()
        out.append(row)
    return out


def inputs_frame(rows: list[dict]) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=list(INPUT_COLUMNS))


def exact_input(row) -> dict:
    """The full-precision floats of one written v6_inputs row, from its *_hex columns (the 6-dp
    columns are the write law's, never a ride's input) [LX-X1.1]."""
    r = dict(row)
    return {c: float.fromhex(str(r[h])) for c, h in HEX_OF.items()}


# ═════════════════════════════════════════════════════════════ F-CTRL (a)(b)(c)
def cell_delta(x, y) -> float:
    """One cell judged EXACTLY [LX-F.2 'differs by > 0'; repair XFB-V1]: 0.0 iff x == y; otherwise
    |x − y|, or inf when that is not finite — a NaN on either side (NaN != NaN, so two NaNs differ
    too) or ±inf against another value.  The result is never a NaN, so it can never be dropped by
    a max() (`max(0.0, nan)` is 0.0) nor pass a `> 0` test (`nan > 0` is False)."""
    x, y = float(x), float(y)
    if x == y:
        return 0.0
    d = abs(x - y)
    return d if math.isfinite(d) else math.inf


def exact_frame_diff(got: pd.DataFrame, want: pd.DataFrame, cols) -> tuple[dict, float]:
    """Two frames ALIGNED ROW FOR ROW (same length): {column: cells not EXACTLY equal, NaN
    included} and the worst cell_delta over `cols` (inf for a NaN; never a NaN)."""
    bad, worst = {}, 0.0
    for c in cols:
        x = got[c].to_numpy(dtype=float)
        y = want[c].to_numpy(dtype=float)
        neq = ~(x == y)
        with np.errstate(invalid="ignore"):
            d = np.abs(x - y)
        d = np.where(neq, np.where(np.isfinite(d), d, np.inf), 0.0)
        if int(neq.sum()):
            bad[c] = int(neq.sum())
        if d.size:
            worst = max(worst, float(d.max()))
    return bad, worst


def nan_cells(df: pd.DataFrame, cols) -> int:
    """The NaN cells of `df` over `cols` (an explicit isnan census, beside every comparator)."""
    return int(sum(int(np.isnan(df[c].to_numpy(dtype=float)).sum()) for c in cols if c in df.columns))


def ctrl_a_findings(got_book, want_book, lo: int, hi: int, tc11_v6_sha: str | None
                    ) -> tuple[list[str], dict]:
    """F-CTRL (a) [LX-F.2]: CTRL-A-DIFF any of the 12 CTRL_COLS differs by > 0 at FULL FLOAT (the
    Trade objects), exit reasons or the count differ — TP.ctrl_diff AND a NaN-aware exact
    compare on TP.ctrl_diff's own alignment (TP.ctrl_diff's Python max() over per-column np.max
    drops a NaN column that follows a finite one [repair XFB-V1]); CTRL-A-NAN a NaN cell in either
    frame's CTRL_COLS; CTRL-A-N n != 200; CTRL-A-WINDOW (lo, hi) != TP.control_window();
    CTRL-A-SHA the book sha is not f3c68f54…9132 or not TC11's certified book_sha.v6."""
    out = []
    win = (lo, hi) == tuple(TP.control_window())
    if not win:
        out.append(f"CTRL-A-WINDOW: corridor_n {(lo, hi)} != control_window {TP.control_window()}")
    fg, fw = full_float_frame(got_book), full_float_frame(want_book)
    ok, worst_tp, why_tp = TP.ctrl_diff(fg, fw)
    if len(fg) == len(fw):
        g = fg.sort_values(["asset", "entry_ms"], kind="mergesort").reset_index(drop=True)
        w = fw.sort_values(["asset", "entry_ms"], kind="mergesort").reset_index(drop=True)
        bad, worst = exact_frame_diff(g, w, TP.CTRL_COLS)
    else:
        bad, worst = {"n": abs(len(fg) - len(fw))}, math.inf
    ng, nw = nan_cells(fg, TP.CTRL_COLS), nan_cells(fw, TP.CTRL_COLS)
    why = (f"{why_tp}; NaN-aware exact compare: {sum(bad.values())} cell(s) not exactly equal"
           f"{(' ' + str(bad)) if bad else ''}, worst {worst:.3e}; NaN cells in the CTRL_COLS: X "
           f"{ng} / tierc6 {nw}")
    if not ok or bad:
        out.append(f"CTRL-A-DIFF: run_cell_n vs tierc6.run_cell at full float — {why} "
                   f"(TP.ctrl_diff alone: ok {ok}, worst {worst_tp:.3e})")
    if ng or nw:
        out.append(f"CTRL-A-NAN: NaN cell(s) in the 12 CTRL_COLS — X's book {ng}, "
                   f"tierc6.run_cell's {nw}")
    if len(got_book) != N_V6:
        out.append(f"CTRL-A-N: n {len(got_book)} != {N_V6}")
    sha = book_sha(got_book)
    if not (sha.startswith(V6_BOOK_SHA_ABBREV[0]) and sha.endswith(V6_BOOK_SHA_ABBREV[1])) \
            or sha != tc11_v6_sha:
        out.append(f"CTRL-A-SHA: TP._book_sha {sha[:16]}… is not {V6_BOOK_SHA_ABBREV[0]}…"
                   f"{V6_BOOK_SHA_ABBREV[1]} == TC11's certified book_sha.v6 "
                   f"{str(tc11_v6_sha)[:16]}…")
    return out, {"worst": float(worst), "worst_tp": float(worst_tp), "why": why,
                 "window_ok": win, "n": len(got_book), "sha": sha, "n_cells_differ": sum(bad.values()),
                 "nan_cells_x": ng, "nan_cells_ref": nw}


def ctrl_b_findings(live: pd.DataFrame, filed: pd.DataFrame, tc10_close_ms: int
                    ) -> tuple[list[str], dict]:
    """F-CTRL (b) [LX-F.2; TC11 L-1.7], cross-process, at the filed journal's 6 dp (the live
    journal as written: TP.journal_frame then _round_floats).
      CTRL-B-MISSING       a filed campaign absent live (on (asset, entry_ms));
      CTRL-B-CLOSED        a campaign the filed journal CLOSED differs live on any of the 12
                           CTRL_COLS (EXACT: a cell differs unless x == y, so a NaN on either side
                           differs; the worst counts it as inf [repair XFB-V1]) or on exit_reason;
      CTRL-B-CONTINUATION  a filed corridor_end row differs on entry_px / stop_px / r_dist (the
                           same exact law); its live exit bar opens before TC10's pin; or its live
                           n_advances / mfe_r are not >= the filed (a NaN is not >=; the filed ride
                           is a prefix of the live one);
      CTRL-B-EARLY         a live-only campaign whose entry closed at or before TC10's pin."""
    out = []
    ks = ["asset", "entry_ms"]
    lv, fl = live.copy(), filed.copy()
    lv["entry_ms"] = lv["entry_ms"].astype(int)
    fl["entry_ms"] = fl["entry_ms"].astype(int)
    kl = set(zip(lv["asset"], lv["entry_ms"]))
    kf = set(zip(fl["asset"], fl["entry_ms"]))
    for a, m in sorted(kf - kl):
        out.append(f"CTRL-B-MISSING: filed campaign {a} {iso(m)} absent live")
    mg = lv.merge(fl, on=ks, suffixes=("", "_filed"))
    closed = mg[mg["exit_reason_filed"] != "corridor_end"]
    cont = mg[mg["exit_reason_filed"] == "corridor_end"]
    cmp_cols = [c for c in TP.CTRL_COLS if c not in ks]
    worst = 0.0
    for r in closed.itertuples(index=False):
        rr = r._asdict()
        bad = []
        for c in cmp_cols:
            dlt = cell_delta(rr[c], rr[c + "_filed"])
            worst = max(worst, dlt)
            if dlt != 0.0:
                bad.append(c)
        if rr["exit_reason"] != rr["exit_reason_filed"]:
            bad.append("exit_reason")
        if bad:
            out.append(f"CTRL-B-CLOSED: {rr['asset']} {iso(rr['entry_ms'])} differs on {bad} "
                       f"(e.g. {bad[0]} live {rr[bad[0]]} vs filed {rr[bad[0] + '_filed']})")
    for r in cont.itertuples(index=False):
        rr = r._asdict()
        bad = [c for c in ("entry_px", "stop_px", "r_dist")
               if cell_delta(rr[c], rr[c + "_filed"]) != 0.0]
        if bad:
            out.append(f"CTRL-B-CONTINUATION: {rr['asset']} {iso(rr['entry_ms'])} differs on "
                       f"{bad} (e.g. {bad[0]} live {rr[bad[0]]} vs filed {rr[bad[0] + '_filed']})")
        if int(rr["exit_ms"]) < int(tc10_close_ms):
            out.append(f"CTRL-B-CONTINUATION: {rr['asset']} {iso(rr['entry_ms'])} live exit bar "
                       f"opens {iso(int(rr['exit_ms']))} ({rr['exit_reason']}), before the filed "
                       f"as-of {iso(tc10_close_ms)} — inside the window the filed journal says it "
                       f"was open through")
        for c in ("n_advances", "mfe_r"):
            if not (float(rr[c]) >= float(rr[c + "_filed"])):
                out.append(f"CTRL-B-CONTINUATION: {rr['asset']} {iso(rr['entry_ms'])} live {c} "
                           f"{rr[c]} is not >= filed {rr[c + '_filed']} — the filed ride is not a "
                           f"prefix of the live one")
    new = sorted(kl - kf)
    for a, m in new:
        if m + MS_4H <= tc10_close_ms:
            out.append(f"CTRL-B-EARLY: live-only campaign {a} {iso(m)} entered at or before the "
                       f"filed as-of {iso(tc10_close_ms)} — drift inside the filed window")
    info = {"n_live": len(live), "n_filed": len(filed), "n_shared": len(mg),
            "n_closed_compared": len(closed), "n_continuation": len(cont), "worst": worst,
            "nan_cells_live": nan_cells(lv, cmp_cols), "nan_cells_filed": nan_cells(fl, cmp_cols),
            "continuations": [
                {"asset": r.asset, "entry_ts": iso(int(r.entry_ms)),
                 "filed_exit": f"{iso(int(r.exit_ms_filed))} {r.exit_reason_filed} net "
                               f"{float(r.net_r_filed):+.6f}",
                 "live_exit": f"{iso(int(r.exit_ms))} {r.exit_reason} net {float(r.net_r):+.6f}"}
                for r in cont.itertuples(index=False)],
            "new": [[a, iso(m)] for a, m in new]}
    return out, info


def ctrl_c_findings(live: pd.DataFrame, tc11_j: pd.DataFrame, file_sha: str, certified_sha: str
                    ) -> tuple[list[str], dict]:
    """F-CTRL (c) [LX-F.2; LX-1.1 L-1.7 X's leg]: X's v6 journal as written (6 dp) vs TC11's
    CERTIFIED books/v6_journal.parquet.  CTRL-C-SHA the file's sha != the sha certified at
    X-FOUND; CTRL-C-KEY a key missing on either side; CTRL-C-DIFF any CTRL_COL differs by > 0
    (EXACT: a cell differs unless x == y, NaN included; the worst counts a NaN as inf [repair
    XFB-V1]) or an exit reason differs; CTRL-C-WHOLE (a builder's clause beyond the roll, gated
    [repair XFB-V1]) the shared columns, sorted on the key, are not all equal
    (TB._content_sha, the lineage's content law)."""
    out = []
    if file_sha != certified_sha:
        out.append(f"CTRL-C-SHA: TC11's v6_journal.parquet hashes to {file_sha[:12]}…, not the "
                   f"sha certified at X-FOUND {certified_sha[:12]}…")
    ks = ["asset", "entry_ms"]
    lv, tv = live.copy(), tc11_j.copy()
    lv["entry_ms"] = lv["entry_ms"].astype(int)
    tv["entry_ms"] = tv["entry_ms"].astype(int)
    kl, kt = set(zip(lv["asset"], lv["entry_ms"])), set(zip(tv["asset"], tv["entry_ms"]))
    for a, m in sorted(kl - kt):
        out.append(f"CTRL-C-KEY: X campaign {a} {iso(m)} absent from TC11's certified journal")
    for a, m in sorted(kt - kl):
        out.append(f"CTRL-C-KEY: TC11 campaign {a} {iso(m)} absent from X's journal")
    mg = lv.merge(tv, on=ks, suffixes=("", "_tc11"))
    cmp_cols = [c for c in TP.CTRL_COLS if c not in ks]
    worst = 0.0
    n_bad = 0
    for r in mg.itertuples(index=False):
        rr = r._asdict()
        bad = []
        for c in cmp_cols:
            dlt = cell_delta(rr[c], rr[c + "_tc11"])
            worst = max(worst, dlt)
            if dlt != 0.0:
                bad.append(c)
        if rr["exit_reason"] != rr["exit_reason_tc11"]:
            bad.append("exit_reason")
        if bad:
            n_bad += 1
            out.append(f"CTRL-C-DIFF: {rr['asset']} {iso(rr['entry_ms'])} differs on {bad} "
                       f"(e.g. {bad[0]} X {rr[bad[0]]} vs TC11 {rr[bad[0] + '_tc11']})")
    shared = [c for c in lv.columns if c in tv.columns]
    ls = lv[shared].sort_values(ks, kind="mergesort").reset_index(drop=True)
    ts = tv[shared].sort_values(ks, kind="mergesort").reset_index(drop=True)
    whole = TB._content_sha(ls) == TB._content_sha(ts)
    moved = [] if whole else [c for c in shared if len(ls) != len(ts)
                              or ls[[c]].to_csv(index=False) != ts[[c]].to_csv(index=False)]
    if not whole:
        out.append(f"CTRL-C-WHOLE: the {len(shared)} shared columns of X's journal and TC11's "
                   f"certified journal are not all equal (TB._content_sha, sorted on {ks}): "
                   f"{len(moved)} column(s) differ {moved[:8]}")
    return out, {"n_x": len(lv), "n_tc11": len(tv), "n_shared": len(mg), "worst": worst,
                 "n_rows_differ": n_bad, "shared_columns": len(shared),
                 "all_shared_columns_equal": bool(whole),
                 "nan_cells_x": nan_cells(lv, cmp_cols), "nan_cells_tc11": nan_cells(tv, cmp_cols)}


# ═════════════════════════════════════════════════════════════ F-BOOKS-912 (a)(b)
def trg912_anchor_findings(book10: list, filed: dict, book11: list, tc11_912_sha: str | None,
                           base10: list | None = None) -> tuple[list[str], dict]:
    """F-BOOKS-912 [LX-F.2]: BOOKS-912(a) TP._book_sha of the 9/12 book over the TC10 window !=
    the typed b2276fa4… or != the filed full-arm book_sha256, or its n != the arm's n;
    BOOKS-912(b) the full-corridor 9/12 sha != TC11's certified book_sha.trg912; 912-BASE (beside)
    the v6 book over the TC10 window != the same arm's filed base_sha256."""
    out = []
    s10, s11 = book_sha(book10), book_sha(book11)
    if s10 != TRG2_BOOK_SHA or s10 != filed.get("book_sha256"):
        out.append(f"BOOKS-912(a): TP._book_sha {s10[:16]}… over the TC10 window != the typed "
                   f"{TRG2_BOOK_SHA[:16]}… / the filed full-arm {str(filed.get('book_sha256'))[:16]}…")
    if len(book10) != int(filed.get("n", -1)):
        out.append(f"BOOKS-912(a): n {len(book10)} != the filed arm's n {filed.get('n')}")
    if s11 != tc11_912_sha:
        out.append(f"BOOKS-912(b): the full-corridor 9/12 TP._book_sha {s11[:16]}… != TC11's "
                   f"certified book_sha.trg912 {str(tc11_912_sha)[:16]}…")
    bsha = book_sha(base10) if base10 is not None else None
    if base10 is not None and bsha != filed.get("base_sha256"):
        out.append(f"912-BASE: the v6 book over the TC10 window {bsha[:16]}… != the arm's filed "
                   f"base_sha256 {str(filed.get('base_sha256'))[:16]}…")
    return out, {"sha10": s10, "n10": len(book10), "sha11": s11, "n11": len(book11),
                 "base_sha10": bsha}


# ═══════════════════════════════════════════════════════════════════ F-TIDE-X
def page1_membership_rows(c10: pd.DataFrame) -> pd.DataFrame:
    """The P_AGE_1 table's OUTCOME-FREE columns re-derived from the TC10-window v6 campaign rows:
    per band 01..04 and 99-ALL (every banded campaign): n, n_assets, n_left_censored, and the
    entry-bar streak min / median / max (TC10's shape()).  DECLARED BEFORE THE LOOK: no R, no
    rate — the gated partition's statistics beyond its membership are not computed."""
    rows = []
    for code, sel in [(f"{b + 1:02d}", BAND_CODES[b]) for b in range(len(BAND_CODES))] + \
            [(PAGE1_BAND_ALL, None)]:
        sub = c10[c10["tide_band"].notna()] if sel is None else c10[c10["tide_band"] == sel]
        v = sub["tide_streak_entry"].to_numpy(dtype=float)
        rows.append({"band": code, "n": int(len(sub)),
                     "n_assets": int(sub["symbol"].nunique()),
                     "n_left_censored": int(sub["tide_left_censored"].sum()),
                     "streak_bars_at_entry_min": (int(v.min()) if len(v) else None),
                     "streak_bars_at_entry_median": (float(np.median(v)) if len(v) else None),
                     "streak_bars_at_entry_max": (int(v.max()) if len(v) else None)})
    return pd.DataFrame(rows)


def page1_findings(live: pd.DataFrame, filed: pd.DataFrame) -> list[str]:
    """TIDE-PAGE1: every filed band row (01..04, 99-ALL; card v6) reproduced EXACTLY on the
    outcome-free columns PAGE1_MEMBERSHIP; no band missing or extra."""
    out = []
    f = filed[(filed["dimension"] == "tide_streak_band") & (filed["card"] == "v6")]
    fb, lb = sorted(f["band"].astype(str)), sorted(live["band"].astype(str))
    if fb != lb:
        out.append(f"TIDE-PAGE1 bands: live {lb} != filed {fb}")
    fi = f.set_index(f["band"].astype(str))
    for r in live.itertuples(index=False):
        rr = r._asdict()
        if rr["band"] not in fi.index:
            continue
        fr = fi.loc[rr["band"]]
        for c in PAGE1_MEMBERSHIP:
            x, y = rr[c], fr[c]
            same = (x is None and pd.isna(y)) or (x is not None and not pd.isna(y)
                                                   and float(x) == float(y))
            if not same:
                out.append(f"TIDE-PAGE1 band {rr['band']} {c}: live {x} != filed {y}")
    return out


def _cell_eq(x, y) -> bool:
    xn = x is None or (not isinstance(x, str) and pd.isna(x))
    yn = y is None or (not isinstance(y, str) and pd.isna(y))
    if xn or yn:
        return xn and yn
    if isinstance(x, str) or isinstance(y, str):
        return str(x) == str(y)
    return float(x) == float(y)


def tc11_campaign_findings(c_x: pd.DataFrame, c_tc11: pd.DataFrame) -> tuple[list[str], dict]:
    """F-TIDE-X vs TC11's CERTIFIED v6_campaigns (6 dp): TIDE-TC11-KEY the key sets differ;
    TIDE-TC11 any tide stamp (TIDE_COLS) differs on any campaign, X's value at the write law's
    6 dp; CAMP-TC11 any other shared column differs (beside, same law)."""
    out = []
    xr = TB._round_floats(c_x, FLOAT_DP).copy()
    tr = c_tc11.copy()
    for d in (xr, tr):
        d["entry_ms"] = d["entry_ms"].astype(int)
    kx, kt = set(zip(xr["symbol"], xr["entry_ms"])), set(zip(tr["symbol"], tr["entry_ms"]))
    if kx != kt:
        out.append(f"TIDE-TC11-KEY: X {len(kx)} keys vs TC11 {len(kt)} (X only "
                   f"{sorted(kx - kt)[:3]}, TC11 only {sorted(kt - kx)[:3]})")
    shared = [c for c in xr.columns if c in tr.columns and c not in CAMPAIGN_KEY
              and not c.startswith("as_of_") and c != "warranty"]
    ti = tr.set_index(["symbol", "entry_ms"])
    n_tide_bad, n_other_bad = 0, 0
    for r in xr.itertuples(index=False):
        rr = r._asdict()
        k = (rr["symbol"], int(rr["entry_ms"]))
        if k not in ti.index:
            continue
        t = ti.loc[k]
        bad_t = [c for c in TIDE_COLS if not _cell_eq(rr[c], t[c])]
        bad_o = [c for c in shared if c not in TIDE_COLS and not _cell_eq(rr[c], t[c])]
        if bad_t:
            n_tide_bad += 1
            out.append(f"TIDE-TC11: {k[0]} {iso(k[1])} differs on {bad_t} (e.g. {bad_t[0]} X "
                       f"{rr[bad_t[0]]} vs TC11 {t[bad_t[0]]})")
        if bad_o:
            n_other_bad += 1
            out.append(f"CAMP-TC11: {k[0]} {iso(k[1])} differs on {bad_o} (e.g. {bad_o[0]} X "
                       f"{rr[bad_o[0]]} vs TC11 {t[bad_o[0]]})")
    return out, {"n_x": len(xr), "n_tc11": len(tr), "shared_columns": len(shared),
                 "tide_columns": len(TIDE_COLS), "n_tide_differ": n_tide_bad,
                 "n_other_differ": n_other_bad}


def prefix_band_findings(c10: pd.DataFrame, c11: pd.DataFrame) -> tuple[list[str], int]:
    """TIDE-PREFIX: a TC10-window campaign carries another band in the TC11-corridor table (the
    trailing band is prefix-causal: adding bars at the END cannot move a past band)."""
    m = c10.merge(c11, on=CAMPAIGN_KEY, suffixes=("_10", ""))
    moved = int((m["tide_band_10"].astype(str) != m["tide_band"].astype(str)).sum())
    out = []
    if len(m) != len(c10) or moved:
        out.append(f"TIDE-PREFIX: {len(m)}/{len(c10)} TC10-window campaigns shared, {moved} moved band")
    return out, len(m)


# ═══════════════════════════════════════════════════════════════════ F-KEY
def key_findings(name: str, df: pd.DataFrame, key: list, required: tuple,
                 null_iff: dict | None = None) -> list[str]:
    """KEY-DUP a duplicated key · KEY-NULL a null in a key / required column (or it is absent) ·
    KEY-ASOF an as-of stamp absent or null · KEY-FLAG a nullable column null where its flag says it
    must not be, or filled where it must be null."""
    out = []
    miss = [c for c in list(key) + list(required) if c not in df.columns]
    if miss:
        out.append(f"KEY-NULL {name}: required column(s) absent {miss}")
    dup = int(df.duplicated(subset=[c for c in key if c in df.columns]).sum())
    if dup:
        out.append(f"KEY-DUP {name}: {dup} duplicated {key} row(s)")
    for c in [c for c in list(key) + list(required) if c in df.columns]:
        k = int(df[c].isna().sum())
        if k:
            out.append(f"KEY-NULL {name}: {k} null(s) in required column {c}")
    lack = [c for c in TP.AS_OF_COLUMNS if c not in df.columns]
    nul = [c for c in TP.AS_OF_COLUMNS if c in df.columns and df[c].isna().any()]
    if lack or nul:
        out.append(f"KEY-ASOF {name}: as-of stamp(s) absent {lack} / null {nul}")
    for c, (flag, val) in (null_iff or {}).items():
        if c not in df.columns or flag not in df.columns:
            out.append(f"KEY-FLAG {name}: {c} or its flag {flag} absent")
            continue
        isnull = df[c].isna().to_numpy()
        should = (df[flag].isna().to_numpy() if val is None else (df[flag] == val).to_numpy())
        k = int((isnull != should).sum())
        if k:
            out.append(f"KEY-FLAG {name}: {c} null on {int(isnull.sum())} row(s) but "
                       f"{flag}{' is null' if val is None else ' == ' + repr(val)} on "
                       f"{int(should.sum())} ({k} disagree)")
    return out


def table_specs() -> dict:
    """{parquet stem: (key, required columns, null_iff)} — the F-KEY commission."""
    creq = tuple(c for c in CAMPAIGN_COLUMNS if c not in NULL_IFF and c != "tide_band")
    return {"v6_x_journal": (JOURNAL_KEY, JOURNAL_REQUIRED, None),
            "trg912_x_journal": (JOURNAL_KEY, JOURNAL_REQUIRED, None),
            "v6_x_campaigns": (CAMPAIGN_KEY, creq, NULL_IFF),
            "trg912_x_campaigns": (CAMPAIGN_KEY, creq, NULL_IFF),
            INPUTS: (INPUT_KEY, INPUT_COLUMNS, None)}


# ═══════════════════════════════════════════════════════════════════ COMPUTE
def compute(fresh_ok: bool = True) -> dict:
    """Ride both books over the TC11 corridor and the TC10 window, build the tables, hold every
    anchor.  The referees are checked FIRST, before anything is ridden; a RED anchor HALTs and
    nothing is written."""
    filed, fsha, fbytes = filed_control_journal()
    trg2 = filed_trg2()
    fr = referee_findings(filed, fsha, trg2)
    if fr:
        _halt("a referee is not the one of record — nothing is compared: " + " | ".join(fr))
    tc10_ms = tc10_pin()
    abs_cut = abs_tide_cut()
    reads, reads_how = tc11_reads(fresh_ok=fresh_ok)
    tc11 = tc11_frames(reads)
    lo, hi, meta = corridor()
    lo10, hi10, _ = tc10_window()
    if lo10 != lo:
        _halt(f"the TC10 window starts {iso(lo10)} != {iso(lo)}")
    r912_ = r912()
    v6 = v6_book(lo, hi)
    b912 = trg912_book(lo, hi)
    v6_10 = v6_book(lo10, hi10)
    b912_10 = trg912_book(lo10, hi10)
    t6 = T6.run_cell(V6RULES.CARD_V6, lo, hi)
    # F-CTRL (a) (b) (c)
    fa, ia = ctrl_a_findings(v6, t6, lo, hi, (tc11["manifest"].get("book_sha") or {}).get("v6"))
    jv6 = written_journal(v6)
    fb, ib = ctrl_b_findings(jv6, filed, tc10_ms)
    e_j = reads[reads_key(T11 + "books/v6_journal.parquet")]
    fc, ic = ctrl_c_findings(jv6, tc11["v6_journal"], _GOT[T11 + "books/v6_journal.parquet"],
                             e_j["certified_sha256"])
    # F-BOOKS-912 (a) (b)
    f9, i9 = trg912_anchor_findings(b912_10, trg2, b912,
                                    (tc11["manifest"].get("book_sha") or {}).get("trg912"), v6_10)
    # the tables
    pool = tide_pool(lo, hi)
    pool10 = tide_pool(lo10, hi10)
    c6 = campaign_rows(v6, T9.V6_ROLES, lo, hi, pool, "v6", abs_cut, tc10_ms)
    c9 = campaign_rows(b912, r912_, lo, hi, pool, "trg912", abs_cut, tc10_ms)
    c6_10 = campaign_rows(v6_10, T9.V6_ROLES, lo10, hi10, pool10, "v6", abs_cut, tc10_ms)
    # F-TIDE-X
    p1_live = page1_membership_rows(c6_10)
    ft = page1_findings(p1_live, filed_page1())
    ft2, it2 = tc11_campaign_findings(c6, tc11["v6_campaigns"])
    ft3, n_prefix = prefix_band_findings(c6_10, c6)
    # the v6 inputs (struct_stop_4h re-derived; HALTs inside on a mismatch)
    inp = v6_inputs(v6, lo, hi)
    bad = fa + fb + fc + f9 + ft + ft2 + ft3
    if bad:
        _halt("an anchor is RED — nothing is written: " + " | ".join(bad[:8]))
    return {"lo": lo, "hi": hi, "meta": meta, "lo10": lo10, "hi10": hi10, "tc10_ms": tc10_ms,
            "abs_cut": abs_cut, "reads": reads, "reads_how": reads_how,
            "v6": v6, "trg912": b912, "v6_10": v6_10, "trg912_10": b912_10, "roles912": r912_,
            "j_v6": jv6, "j_912": TP.journal_frame(b912),
            "c_v6": c6, "c_912": c9, "c_v6_10": c6_10, "inputs": inp,
            "ctrl_a": ia, "ctrl_b": ib, "ctrl_c": ic, "anchor_912": i9,
            "page1": p1_live, "tide_tc11": it2, "prefix_band_shared": n_prefix,
            "filed_sha": fsha, "filed_bytes": fbytes, "filed_rows": len(filed),
            "trg2_filed": trg2, "tc11_manifest_book_sha": dict(tc11["manifest"].get("book_sha") or {})}


# ═══════════════════════════════════════════════════════════════════ THE REPORT
def _stats(df: pd.DataFrame) -> tuple[int, float, float, float]:
    n = len(df)
    s = float(df["net_r"].sum()) if n else 0.0
    return n, s, (s / n if n else float("nan")), (100.0 * float((df["net_r"] > 0).sum()) / n
                                                   if n else float("nan"))


def _f(x: float, nd: int = 4) -> str:
    return "—" if x != x else f"{x:+.{nd}f}"


def _collar_head() -> tuple[str, str]:
    """The LX-1.4 collar's header cells, in COLLAR_COLS order (all six) [repair XFB-V5]."""
    return ("".join(f" {c} |" for c in COLLAR_COLS),
            "".join("---:|" if c == "m_looks_this_table" else "---|" for c in COLLAR_COLS))


def _collar() -> str:
    return "".join(f" {COLLAR[c]} |" for c in COLLAR_COLS)


def render_md(R: dict, shas: dict) -> str:
    """BOOKS_X.md — deterministic (no clock, no temp path)."""
    c6, c9 = R["c_v6"], R["c_912"]
    ch, cr = _collar_head()
    ia, ib, ic, i9 = R["ctrl_a"], R["ctrl_b"], R["ctrl_c"], R["anchor_912"]
    rd = R["reads"]
    L = ["# TIER-C11-X · X-FOUND (b) — X's own books (control / descriptive)", "",
         f"as_of_last_closed_4h: {PIN_ISO} · substrate {R['meta']['substrate']} · corridor "
         f"{iso(R['lo'])} → {iso(R['hi'] + 1)} · CLASSIC5 · TC10 window end (STEP0_RECORD) "
         f"{iso(R['tc10_ms'])} · seed {SEED}", "",
         "**These are CONTROL / DESCRIPTIVE numbers of the two books the estate has already seen "
         "(v6 and 9/12), not registration scores.**  No CI, no p, no verdict word.  DECLARED "
         "BEFORE THE LOOK: no X1 variant, SFP trade, VA event, era cut or gated book is computed; "
         "of the gated book (v6 minus B4 OLD, LX-X5.1) only its membership counts are printed.  "
         "Every descriptive table carries the LX-1.4 collar; the anchor table gates this BUILD "
         "(a RED anchor writes nothing), so it carries none.", "",
         f"**Precision.** Every float column of the five parquet tables is rounded to {FLOAT_DP} dp "
         f"at write (tierc2_baseline._round_floats via TP.make_put); flags and bands were computed "
         f"at full precision first.  `{INPUTS}.parquet` carries every float X1's ride_x needs "
         f"EXACTLY as float.hex() in its *_hex columns (tc11x_books.exact_input); the 6-dp columns "
         f"are the write law's, never a ride's input.", "",
         "## Readings built", ""]
    L += [f"- {x}" for x in READINGS]
    L += ["", "## Anchors (held before any file was written)", "",
          "| anchor | result |", "|---|---|",
          f"| referees pinned by value | control_journal.parquet sha256 {R['filed_sha'][:16]}… rows "
          f"{R['filed_rows']} == typed {FILED_JOURNAL_SHA[:16]}… / {FILED_JOURNAL_N}; P-TRG-2 full "
          f"arm {R['trg2_filed']['book_sha256'][:16]}… == typed {TRG2_BOOK_SHA[:16]}…; X's pin "
          f"record TP.stage_d_pin() == {PIN_MS}; TC10's pin {R['tc10_ms']} read from {STEP0_REL} "
          f"== the filed journal's as-of |",
          f"| F-CTRL (a) run_cell_n vs tierc6.run_cell(CARD_V6), TC11 corridor, FULL FLOAT on the 12 "
          f"CTRL_COLS | {ia['why']}; window == TP.control_window(): {ia['window_ok']}; n {ia['n']}; "
          f"book sha {ia['sha']} == TC11's certified book_sha.v6 |",
          f"| F-CTRL (b) vs filed TC10 control_journal.parquet (6 dp) | filed {ib['n_filed']} · live "
          f"{ib['n_live']} · shared {ib['n_shared']} · closed compared exact "
          f"{ib['n_closed_compared']} (worst {ib['worst']:.3e}) · continuations "
          f"{ib['n_continuation']} · new {len(ib['new'])} |",
          f"| F-CTRL (c) vs TC11's CERTIFIED books/v6_journal.parquet (6 dp; certified by "
          f"{rd[reads_key(T11 + 'books/v6_journal.parquet')]['certifying_stage']} at "
          f"{rd[reads_key(T11 + 'books/v6_journal.parquet')]['certified_sha256'][:16]}…) | X {ic['n_x']} · "
          f"TC11 {ic['n_tc11']} · shared {ic['n_shared']} · worst {ic['worst']:.3e} on the 12 "
          f"CTRL_COLS · rows differing {ic['n_rows_differ']} · all {ic['shared_columns']} shared "
          f"columns equal {ic['all_shared_columns_equal']} |",
          f"| F-BOOKS-912 (a) 9/12 over the TC10 window | TP._book_sha {i9['sha10']} n {i9['n10']} "
          f"== typed / filed full arm {TRG2_BOOK_SHA[:16]}… |",
          f"| F-BOOKS-912 (b) 9/12 over the TC11 corridor | TP._book_sha {i9['sha11']} n "
          f"{i9['n11']} == TC11's certified book_sha.trg912 |",
          f"| 912-BASE (beside) v6 over the TC10 window | TP._book_sha {i9['base_sha10']} n "
          f"{len(R['v6_10'])} == the arm's filed base_sha256 |",
          "| F-TIDE-X vs TC10's P_AGE_1_TIDE_YOUTH (TC10 window; outcome-free columns "
          f"{', '.join(PAGE1_MEMBERSHIP)}) | reproduced exactly, bands 01..04 + 99-ALL |",
          f"| F-TIDE-X vs TC11's CERTIFIED books/v6_campaigns.parquet | {R['tide_tc11']['n_x']}/"
          f"{R['tide_tc11']['n_tc11']} campaigns: the {R['tide_tc11']['tide_columns']} tide stamps "
          f"equal on every one ({R['tide_tc11']['n_tide_differ']} differ); the other "
          f"{R['tide_tc11']['shared_columns'] - R['tide_tc11']['tide_columns']} shared columns "
          f"equal ({R['tide_tc11']['n_other_differ']} differ) |",
          f"| trailing band prefix-stable | {R['prefix_band_shared']} TC10-window campaigns carry the "
          f"same band in the TC11-corridor table |",
          f"| v6 inputs (LX-X1.1) | struct_stop_4h re-derived at the entry bar == the book's "
          f"(stop_px, r_dist) on {len(R['inputs'])}/{len(R['v6'])} campaigns |", ""]
    L += ["## Books", "",
          "| book | n | ΣR (net) | mean R | win % | open at pin | book sha (TP._book_sha) |" + ch,
          "|---|---:|---:|---:|---:|---:|---|" + cr]
    for name, c in (("v6", c6), ("trg912", c9)):
        n, s, m, w = _stats(c)
        L.append(f"| {name} | {n} | {_f(s)} | {_f(m)} | {w:.2f} | {int(c['open_at_asof'].sum())} | "
                 f"{shas[name]} |" + _collar())
    L += ["", "### Per asset", "", "| book | asset | n | ΣR | mean R |" + ch,
          "|---|---|---:|---:|---:|" + cr]
    for name, c in (("v6", c6), ("trg912", c9)):
        for s_ in E.CLASSIC5:
            n, s, m, _ = _stats(c[c["symbol"] == s_])
            L.append(f"| {name} | {s_} | {n} | {_f(s)} | {_f(m)} |" + _collar())
    L += ["", "### Membership by era (entry bar's CLOSE, LX-1.1 L-1.3) — counts only (no era-cut "
          "outcome is computed here)", "", "| book | tuning | holdout | entry bars straddling the "
          "cut |" + ch, "|---|---:|---:|---:|" + cr]
    for name, c in (("v6", c6), ("trg912", c9)):
        L.append(f"| {name} | {int((c['era_of_entry'] == 'tuning').sum())} | "
                 f"{int((c['era_of_entry'] == 'holdout').sum())} | "
                 f"{int(c['entry_bar_straddles_era_cut'].sum())} |" + _collar())
    L += ["", f"## Entered after TC10's pin (entry close > {iso(R['tc10_ms'])})", "",
          "| book | asset | dir | entry (bar open) | exit (bar open) | exit_reason | net R |" + ch,
          "|---|---|---:|---|---|---|---:|" + cr]
    for name, c in (("v6", c6), ("trg912", c9)):
        sub = c[c["entered_after_tc10_pin"]]
        if not len(sub):
            L.append(f"| {name} | (none) | | | | | |" + _collar())
        for r in sub.itertuples(index=False):
            L.append(f"| {name} | {r.symbol} | {r.direction:+d} | {iso(r.entry_ms)} | "
                     f"{iso(r.exit_ms)} | {r.exit_reason}{' (OPEN)' if r.open_at_asof else ''} | "
                     f"{r.net_r:+.6f} |" + _collar())
    L += ["", "## Continuations (entered at or before TC10's pin, still open at it)", "",
          "| book | asset | dir | entry (bar open) | exit now (bar open) | exit_reason | net R |" + ch,
          "|---|---|---:|---|---|---|---:|" + cr]
    for name, c in (("v6", c6), ("trg912", c9)):
        sub = c[c["continuation"]]
        if not len(sub):
            L.append(f"| {name} | (none) | | | | | |" + _collar())
        for r in sub.itertuples(index=False):
            L.append(f"| {name} | {r.symbol} | {r.direction:+d} | {iso(r.entry_ms)} | "
                     f"{iso(r.exit_ms)} | {r.exit_reason} | {r.net_r:+.6f} |" + _collar())
    L.append("")
    for x in ib["continuations"]:
        L.append(f"- v6 continuation vs TC10's filed journal: {x['asset']} entered {x['entry_ts']} — "
                 f"filed exit {x['filed_exit']} · live exit {x['live_exit']}")
    L += ["", "## Tide stamps (LX-X5.1) — MEMBERSHIP COUNTS ONLY", "",
          "| book | B1 | B2 | B3 | B4 OLD | unbanded | gated membership (v6 minus B4) | "
          f"streak > {R['abs_cut']} (ABSOLUTE, a stamp only) | left-censored | arm-bar age > "
          f"{R['abs_cut']} (rival, a stamp) |" + ch,
          "|---|" + "---:|" * 9 + cr]
    for name, c in (("v6", c6), ("trg912", c9)):
        tb = [int((c["tide_band"] == b).sum()) for b in BAND_CODES]
        L.append(f"| {name} | " + " | ".join(str(x) for x in tb)
                 + f" | {int(c['tide_band'].isna().sum())} | "
                 + (f"{len(c) - tb[3]}" if name == "v6" else "—")
                 + f" | {int(c['tide_abs_gt206'].sum())} | {int(c['tide_left_censored'].sum())} | "
                 f"{int((c['tide_streak_age_arm'] > R['abs_cut']).sum())} |" + _collar())
    L += ["", f"- pool_lo_ms (the tide pool's lower bound, corridor_n's panel start; pinned for X5's "
          f"BOOK_SPECS, LX-X5.1): {R['lo']} = {iso(R['lo'])}",
          f"- the absolute cut {R['abs_cut']} is read BY OBJECT from TC11's P-AGE-1 text of record "
          f"(data/tc11_rec/registrations/REGISTRATIONS.json); it is the whole-corridor median edge, "
          f"not the OLD edge, and reads the corridor ahead — a stamp, never the band.", ""]
    ii = inputs_frame(R["inputs"])
    L += ["## The v6 inputs (LX-X1.1, LX-X1.2)", "",
          f"- rows {len(ii)}; windows OPEN at the as-of (bound_i = hi_i) "
          f"{int(ii['window_open_at_asof'].sum())}; campaigns whose v6 exit is already the bound "
          f"{int(sum(1 for t, r in zip(R['v6'], R['inputs']) if int(t.exit_i) == r['bound_i']))}; "
          f"hi_i per asset "
          + ", ".join(f"{s_} {int(ii[ii['symbol'] == s_]['hi_i'].iloc[0])}" for s_ in E.CLASSIC5
                      if (ii["symbol"] == s_).any()), ""]
    L += ["## TC11 reads (LX-0.3, certified at X-FOUND; data/TC11_READS_X-FOUND.json, keys "
          f"'<path>{KEY_SUFFIX}')", ""]
    pe = rd[reads_key(PROGRESS_REL)]
    L.append(f"- {PROGRESS_REL}: sha {pe['sha256'][:16]}… recorded at the read")
    for r in TC11_BOOKS_READ:
        e = rd[reads_key(T11 + r)]
        L.append(f"- {T11 + r}: certified by {e['certifying_stage']} at {e['certified_sha256'][:16]}… "
                 f"({e['certified_bytes']} B) — {e['used_by']}")
    L += ["", "## Files", ""]
    for k in sorted(shas["content"]):
        L.append(f"- `{k}.parquet` content sha {shas['content'][k]} (key {shas['keys'][k]}; floats "
                 f"at {FLOAT_DP} dp)")
    return "\n".join(L) + "\n"


# ═══════════════════════════════════════════════════════════════════ BUILD
def _guard_out(out: Path) -> Path:
    """OUT, or a direct child of DET_ROOT (F-DET's twins; gitignored `_det_*/`)."""
    o = Path(out).resolve()
    if o == OUT.resolve() or o.parent == DET_ROOT.resolve():
        return o
    _halt(f"output dir {o} is neither {OUT} nor an F-DET run dir under {DET_ROOT}")
    return o


def snapshot_opened() -> list[str]:
    """The snapshot files this process opened since arming, relative to the snapshot root
    (F-SNAP-X (b): each must be in data/SUBSTRATE_VERIFY.json's verified set)."""
    snap = str(Path(E.SNAPSHOT).resolve())
    out = set()
    for p, c in E.opened_paths().items():
        if c == "tc11-snapshot":
            rp = str(Path(p).resolve())
            out.add(rp[len(snap) + 1:] if rp.startswith(snap + "/") else rp)
    return sorted(out)


def build(out: Path = OUT) -> dict:
    """Compute, then write the seven files into `out` (guarded)."""
    out = _guard_out(out)
    R = compute(fresh_ok=(out == OUT.resolve()))
    put, W, K, SK = TP.make_put(out, R["meta"], lens="4h")
    put(R["j_v6"], "v6_x_journal", JOURNAL_KEY)
    put(TB._round_floats(R["j_912"], FLOAT_DP), "trg912_x_journal", JOURNAL_KEY)
    put(R["c_v6"], "v6_x_campaigns", CAMPAIGN_KEY)
    put(R["c_912"], "trg912_x_campaigns", CAMPAIGN_KEY)
    put(inputs_frame(R["inputs"]), INPUTS, INPUT_KEY)
    if SK:
        _halt(f"an empty table: {SK}")
    shas = {"v6": book_sha(R["v6"]), "trg912": book_sha(R["trg912"]),
            "content": dict(W), "keys": dict(K)}
    rd = R["reads"]
    man = {
        "tier": TIER, "stage": STAGE, "part": PART, "seed": SEED,
        "contract_sha256": X.CONTRACT_SHA, "leans_x_sha256": X.LEANS_X_SHA,
        "as_of": PIN_ISO, "as_of_close_ms": PIN_MS,
        "float_precision": {
            "dp": FLOAT_DP,
            "law": "every float column of the five parquet tables is rounded to 6 dp at write "
                   "(tierc2_baseline._round_floats via TP.make_put); flags and bands are computed "
                   "at full precision before rounding; identity-law checks read the Trade objects "
                   "(tc11x_books.v6_book / trg912_book) or the *_hex columns of v6_inputs"},
        "collar": {"applies_to": "every descriptive table of BOOKS_X.md [LX-1.4]", **COLLAR},
        "column_notes": {
            "window_end_i": "the window end AS KNOWN at the as-of (known_window_end): armings9's "
                            "first counter 12/89 cross after arm_i if it is <= the ride's hi_i, "
                            "else hi_i + 1 (OPEN; window_end_close_ms null) [LX-X1.2]",
            "bound_i": "min(window_end_i, hi_i): every X1 cell exits at or before it [LX-X1.2]",
            "tide_band": "B4 OLD = entry-bar tide_streak >= the trailing CLASSIC5 q75 "
                         "(T9._trailing_edges, open <= the entry bar, >= RC.PROVISIONAL_MIN_N "
                         "bars) [LX-X5.1]",
            "tide_abs_gt206": f"streak > {R['abs_cut']}: the ABSOLUTE cut, a STAMP ONLY (read by "
                              f"object from TC11's P-AGE-1 text of record) [LX-X5.1]",
            "*_hex": "the exact float (float.hex) of the 6-dp column of the same stem; X1's ride "
                     "reads these [LX-X1.1]"},
        "substrate": R["meta"]["substrate"],
        "corridor": {"lo": iso(R["lo"]), "hi_close": iso(R["hi"] + 1), "panel": list(E.CLASSIC5)},
        "tc10_window": {"lo": iso(R["lo10"]), "hi_close": iso(R["hi10"] + 1),
                        "pin_source": STEP0_REL, "pin_ms": R["tc10_ms"]},
        "pool_lo_ms": int(R["lo"]), "pool_lo_iso": iso(R["lo"]),
        "abs_tide_cut": {"value": R["abs_cut"],
                         "source": "data/tc11_rec/registrations/REGISTRATIONS.json P-AGE-1"},
        "sha": W, "keys": K, "skipped_empty": SK,
        "input_sha": TP.input_sha(E.CLASSIC5),
        "book_sha": {"v6": shas["v6"], "trg912": shas["trg912"]},
        "n": {"v6": len(R["v6"]), "trg912": len(R["trg912"])},
        "net_r_sum": {"v6": r6(sum(float(t.net_r) for t in R["v6"])),
                      "trg912": r6(sum(float(t.net_r) for t in R["trg912"]))},
        "roles": {"v6": dataclasses.asdict(T9.V6_ROLES),
                  "trg912": dataclasses.asdict(R["roles912"])},
        "anchors": {
            "referees": {"filed_journal_sha256_typed": FILED_JOURNAL_SHA,
                         "filed_journal_rows_typed": FILED_JOURNAL_N,
                         "filed_journal_rows": R["filed_rows"],
                         "trg2_book_sha256_typed": TRG2_BOOK_SHA,
                         "as_of_close_ms": PIN_MS, "tc10_pin_ms": R["tc10_ms"], "held": True},
            "f_ctrl_a": {"worst_full_float": R["ctrl_a"]["worst"], "n": R["ctrl_a"]["n"],
                         "window_ok": R["ctrl_a"]["window_ok"], "book_sha": R["ctrl_a"]["sha"],
                         "tc11_certified_book_sha_v6": R["tc11_manifest_book_sha"].get("v6"),
                         "cell_law": "a cell differs unless x == y (NaN included); worst counts "
                                     "a NaN as inf [XFB-V1]",
                         "n_cells_differ": R["ctrl_a"]["n_cells_differ"],
                         "nan_cells_x": R["ctrl_a"]["nan_cells_x"],
                         "nan_cells_tierc6": R["ctrl_a"]["nan_cells_ref"]},
            "f_ctrl_b": {"filed": JOURNAL_REL, "filed_sha256": R["filed_sha"],
                         "filed_bytes": R["filed_bytes"], "n_filed": R["ctrl_b"]["n_filed"],
                         "n_closed_compared": R["ctrl_b"]["n_closed_compared"],
                         "worst_6dp": R["ctrl_b"]["worst"],
                         "nan_cells_live": R["ctrl_b"]["nan_cells_live"],
                         "nan_cells_filed": R["ctrl_b"]["nan_cells_filed"],
                         "continuations": R["ctrl_b"]["continuations"],
                         "new": R["ctrl_b"]["new"]},
            "f_ctrl_c": {"tc11": T11 + "books/v6_journal.parquet",
                         "certified_sha256": rd[reads_key(T11 + "books/v6_journal.parquet")][
                             "certified_sha256"],
                         "n_shared": R["ctrl_c"]["n_shared"], "worst_6dp": R["ctrl_c"]["worst"],
                         "all_shared_columns_equal": R["ctrl_c"]["all_shared_columns_equal"],
                         "all_shared_columns_equal_gated": True,
                         "nan_cells_x": R["ctrl_c"]["nan_cells_x"],
                         "nan_cells_tc11": R["ctrl_c"]["nan_cells_tc11"]},
            "f_books_912": {"filed": TRG2_REL, "arm": TRG2_FULL_ARM,
                            "a_book_sha256_tc10_window": R["anchor_912"]["sha10"],
                            "a_n": R["anchor_912"]["n10"],
                            "b_book_sha256_tc11_corridor": R["anchor_912"]["sha11"],
                            "b_tc11_certified_book_sha_trg912":
                                R["tc11_manifest_book_sha"].get("trg912"),
                            "base_v6_tc10_window": R["anchor_912"]["base_sha10"]},
            "f_tide_x": {"page1": PAGE1_REL, "compared_columns": list(PAGE1_MEMBERSHIP),
                         "page1_reproduced": True,
                         "tc11_v6_campaigns": T11 + "books/v6_campaigns.parquet",
                         "tide_columns": list(TIDE_COLS),
                         "n_campaigns_equal": R["tide_tc11"]["n_x"],
                         "prefix_band_shared": R["prefix_band_shared"]},
            "v6_inputs": {"struct_stop_rederived": len(R["inputs"])},
        },
        "tc11_reads": {"record": "research_outputs/tierc11x/data/TC11_READS_X-FOUND.json",
                       "keys": sorted(rd), "progress_sha256": rd[reads_key(PROGRESS_REL)]["sha256"],
                       "progress_read_once": "every PROGRESS read filed at X-FOUND carries this "
                                             "sha (PROGRESS-ONCE, checked at every run) [XFB-V6]",
                       "certified": {r: {"stage": rd[reads_key(T11 + r)]["certifying_stage"],
                                         "sha256": rd[reads_key(T11 + r)]["certified_sha256"]}
                                     for r in TC11_BOOKS_READ}},
        "snapshot_files_opened": snapshot_opened(),
        "readings": list(READINGS),
    }
    (out / MANIFEST).write_text(json.dumps(man, indent=2, sort_keys=True, default=str) + "\n",
                                encoding="utf-8")
    (out / REPORT).write_text(render_md(R, shas), encoding="utf-8")
    R["manifest"] = man
    R["shas"] = shas
    return R


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    od = next((a.split("=", 1)[1] for a in args if a.startswith("--out-dir=")), None)
    R = build(Path(od) if od else OUT)
    print(f"as_of_last_closed_4h: {PIN_ISO}")
    for ln in READINGS:
        print(ln)
    print(f"TC11 reads: {R['reads_how']}")
    for name in ("v6", "trg912"):
        c = R["c_v6"] if name == "v6" else R["c_912"]
        print(f"{name}: n {len(c)} · ΣR {float(c['net_r'].sum()):+.6f} · book sha "
              f"{R['shas'][name]}")
    print(f"F-CTRL worst: (a) {R['ctrl_a']['worst']:.3e} full float · (b) "
          f"{R['ctrl_b']['worst']:.3e} at 6 dp · (c) {R['ctrl_c']['worst']:.3e} at 6 dp")
    return 0


__all__ = ["compute", "build", "v6_book", "trg912_book", "v6_inputs", "exact_input", "corridor",
           "tc10_window", "tc10_pin", "campaign_rows", "READINGS", "OUT", "INPUT_COLUMNS",
           "CAMPAIGN_COLUMNS", "HEX_OF"]


if __name__ == "__main__":
    raise SystemExit(main())
