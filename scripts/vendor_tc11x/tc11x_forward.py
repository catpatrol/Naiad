#!/usr/bin/env python
"""TIER-C11-X · X5 — THE FORWARD LEDGER, THIRD BOOK [LEANS_X LX-X5.1 · LX-X5.2 · LX-X5.3 · LX-X5.4 ·
LX-X5.5 · LX-X5.6 · LX-1.1 (TC11 L-1.5, L-1.6, L-T.6 adopted) · LX-1.4 · LX-0.3 · LX-0.4 · LX-0.9].

Contract of record: exchange/queue/2026-09-25_TC11X_APOLLO.md (sha256 40e0c4b7…3c3d, STEP Q
6948316), lines 39-41: "Add the gated card (v6 + OLD-tide refusal, trailing definition) as a frozen
book beside the base and the 9/12; re-ride on new bars only; unscored until n >= 30 per book."
Executor HEPHAESTUS; seed 20260925 (nothing here draws).  Executor readings: research_outputs/
tierc11x/LEANS_X.md (sha 74a989ee…, frozen at c2da417), amendments of record LEANS_X_AMENDMENTS.md
(AM-X1..X4; none touches X5); the stage is REGISTRATION_PLAN.md §3 row 8 (X5).  Substrate and
lineage code reach this module ONLY through scripts/tc11x_env.py (`E`, imported FIRST: the audit
hook arms before any I/O) and X's own books module scripts/tc11x_books.py (`B`, X-FOUND's F-CTRL
path).  This module is in the DECISION CLOSURE (LX-0.4): it imports no range module and nothing
under `analytics`; its source carries no hook escape (F-CLOSURE-X legs (i), (ii), (iv)).

A DIARY, NOT A SCOREBOARD (LX-X5.5, forward_log.py's own law): no aggregate, win rate,
expectancy, P&L summary or any statistic is computed over ledger rows — no sum, mean or rate over
row values.  n is COUNTED per book, never combined.  Per-row net R is diary-keeping and is printed.
Recording an exit is diary-keeping; aggregating exits is a statistic (F-FWD-NOSTAT scans this code).

The readings this module builds:
  LX-X5.1  THE THIRD BOOK `gated-v6-oldtide` = P-AGE-1's scored arm, VERBATIM from TC11's
           REGISTRATIONS.json operative_spec.scored_arm (X's extraction data/tc11_rec/, certified at
           X-D): the v6 book minus the campaigns whose ENTRY-bar tide_streak >= the trailing q75 edge
           (B4 OLD; tierc9._trailing_edges over CLASSIC5 4h bars with open <= the entry bar, >= 30
           bars).  A POST-FILTER (TC11 L-1.5): no re-ride into a freed slot.  The absolute cut
           (> 206, read by object) is a STAMP only; the arm-bar tide_streak_age (the rival) is a
           stamp.  pool_lo_ms is PINNED in BOOK_SPECS.json (X-FOUND's value, corridor_n's panel
           start) and every refresh asserts it: a change HALTs.
  LX-X5.2  THE OPENING 2026-09-21T16:00:00Z, TC11 L-T.6's: read by object (TC10's pin from
           STEP0_RECORD.json, asserted equal to L-T.6's text in data/tc11_rec/LEANS.md).  The rival,
           TC11's pin, is printed beside (membership under it).
  LX-X5.3  THE BOOK SPEC AND THE REFRESH.  forward/BOOK_SPECS.json, per book: the card
           (TP.CONTROL_CARD + T9.V6_ROLES; the 9/12 adds T9.SWEEP_CELLS[-1]), the gate text and
           lineage functions, the opening, the shas of every module on the path; its sha goes into
           the chain's first lines.  --refresh re-rides each frozen book over the WHOLE tape (bar 0
           to the refresh pin) on the F-CTRL path (tc11x_books.v6_book / trg912_book) and admits only
           campaigns whose entry close > the opening; a campaign is appended ONCE, when closed; one
           open at the refresh pin is listed OPEN and not counted; a refresh that would change an
           appended row HALTs; a gated row is appended iff its base row is and its band is not B4 (a
           None band HALTs).  n_reride_differs (the gated card re-ridden as its own card — base minus
           B4 at entry, one position per asset — against the post-filter rows) is recorded on every
           refresh line.  At TC11's pin the books hold 0 appended rows; NO refresh past TC11's pin is
           run here (a data spend, the operator's Q-O2).
  LX-X5.4  THE HASH CHAIN forward/FORWARD_LEDGER.jsonl: GENESIS "0"*64; line kinds book_open /
           refresh / row; each line carries prev_sha256 and entry_sha256, computed by
           forward_log.canonical and forward_log.chain_hash REUSED VERBATIM (forward_log.append_entry
           writes, forward_log.verify_chain verifies).
  LX-X5.5  UNSCORED UNTIL n >= 30 PER BOOK (the n is read by object from L-T.6's text).
  LX-X5.6  BESIDE: forward/FORWARD_LEDGER.md prints three columns — base (X twin), 9/12 (X twin),
           gated (of record); the twins are labelled "X twin — TC11's ledger not yet opened".
           When TC11's ledger lands, the landing printer `scripts/tc11x_land.py --tc11-land` (LX-C.6)
           reads it — a TC11-INVENTORY record only tc11x_land may open (LX-0.3; the hook attributes a
           read to the nearest tc11x_* frame, so THIS module never opens a TC11 path, even when
           called) — and hands its certified bytes to tc11_land() here, which asserts the sha,
           verifies the chain with forward_log's own functions, holds X's twin rows equal to TC11's
           by key on the 12 CTRL_COLS (F-FWD-TWIN) and returns TC11's base and 9/12 beside X's
           gated book for the landing record.
  LX-1.4   the Tier-E collar on every table of FORWARD_LEDGER.md; the nine as-of stamps
           (TP.stamp_n) on every refresh line.
  LX-0.9   one process (the stage cap is 1), no worker pool; nothing clock-like is written.
DECLARED BEFORE THE LOOK: this module prints no outcome of the gated partition beyond membership,
no statistic over any row, and no verdict word.

WHAT IT DOES, IN ORDER (build(): freeze_spec -> open_books -> refresh at TC11's pin -> write_report)
  1. FREEZES forward/BOOK_SPECS.json (write-once: an existing file must be rebuilt byte-equal).
  2. OPENS the three books: one book_open line each (base, 9/12, gated), chained from GENESIS.
  3. REFRESHES at TC11's pin: verifies the chain and the spec sha; rides v6 and 9/12 over the whole
     tape; asserts pool_lo_ms; holds the rides to X-FOUND's book shas (the F-CTRL path anchor);
     re-derives every appended row (a change HALTs); appends each newly closed forward campaign once
     (0 at TC11's pin); re-rides the gated card as its own card (n_reride_differs); appends one
     refresh line (a second refresh at the same pin appends nothing and must agree with it).
  4. WRITES forward/FORWARD_LEDGER.md from the spec and the chain alone.

WHAT WOULD MAKE THIS WRONG: a refresh past TC11's pin (a data spend); a pool whose lower bound moves
(it re-bands past entries); a band read at the arm bar or by the absolute cut; a gated row not
derived from its base row; a re-ride into a freed slot inside the book of record; a chain hashed
by any function but forward_log's own, or on a field other than entry_sha256; a ledger row that
carries a pin-dependent field (hi_i, the window end as known) and so "changes" at the next refresh;
any aggregate over row values; a typed opening, n_min, pin or cut.

Run:  export NAIAD_CACHE_DIR=$HOME/.cache/naiad/snapshots/tc11_20260925 PYTHONDONTWRITEBYTECODE=1
      cd /Users/luis/Naiad/.claude/worktrees/tierc11x
      ~/venvs/naiad/bin/python -B scripts/tc11x_forward.py              # the build of record
      ~/venvs/naiad/bin/python -B scripts/tc11x_forward.py --refresh    # re-ride at the substrate's pin
      ~/venvs/naiad/bin/python -B scripts/tc11x_forward.py --out-dir=research_outputs/tierc11x/forward/_det_forward/seed_1
HALTS IF any clause above fails (each HALT message names its detector: FWD-…).
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import tc11x_env as E                        # noqa: E402  (substrate guard + shim + hook, FIRST)
import tc11x_data as X                       # noqa: E402  (contract / LEANS_X shas: plain constants)
import tc11x_books as B                      # noqa: E402  (X's own books: the F-CTRL path)
import forward_log as FL                     # noqa: E402  (THE chain law, reused verbatim)

import numpy as np                           # noqa: E402
import pandas as pd                          # noqa: E402

TP, T9, TB, LR = E.TP, E.T9, E.TB, E.LAB
RC = T9.RC
iso = TB.iso
MS_4H = TP.MS_4H

# ══════════════════════════════════════════════════════════ CONSTANTS OF RECORD
TIER = "TIER-C11-X"
STAGE = "X5"
PIN_MS = E.PIN_MS                            # TC11's pin, 2026-09-25T00:00:00Z [LX-0.1]
PIN_ISO = E.PIN_ISO
SEED = E.SEED                                # nothing here draws
LEAN_TAG = "[LEAN-HEPHAESTUS]"

OUT = E.OUT / "forward"
DET_ROOT = OUT / "_det_forward"              # F-FWD-DET's twins (gitignored `_det_*/`)
FX_ROOT = OUT / "_det_fixtures"              # the fixtures' scratch ledgers (gitignored)
SPECS = "BOOK_SPECS.json"
LEDGER = "FORWARD_LEDGER.jsonl"
REPORT = "FORWARD_LEDGER.md"
OUTPUT_FILES = (SPECS, LEDGER, REPORT)

BOOK_V6, BOOK_912, BOOK_GATED = "v6", "trg912", "gated-v6-oldtide"
BOOK_ORDER = (BOOK_V6, BOOK_912, BOOK_GATED)  # LX-X5.6's column order: base, 9/12, gated
TWIN_ROLE = "X twin — TC11's ledger not yet opened"
ROLE = {BOOK_V6: TWIN_ROLE, BOOK_912: TWIN_ROLE, BOOK_GATED: "of record"}
TITLE = {BOOK_V6: "base v6 (X twin)", BOOK_912: "9/12 (X twin)",
         BOOK_GATED: "gated-v6-oldtide (of record)"}
KINDS = ("book_open", "refresh", "row")
CHAIN_FIELDS = ("prev_sha256", "entry_sha256")
OPEN_EXIT = "corridor_end"                   # tierc9._ride_leg9's exit reason for a ride the pin cut
OLD_BAND = B.BAND_CODES[-1]                  # "B4" (LR.STREAK_LABELS[-1] = B4 OLD tide)
T11_LEANS = E.TC11_REC / "LEANS.md"          # TC11's LEANS certified at X-D (L-T.6)
T11_REGS = E.TC11_REC / "registrations" / "REGISTRATIONS.json"   # P-AGE-1 (certified at X-D)
X_BOOKS_MANIFEST = E.OUT / "books" / B.MANIFEST                   # X-FOUND's books manifest
TC11_LEDGER_REL = "research_outputs/tierc11/forward/FORWARD_LEDGER.jsonl"   # INVENTORY, tc11x_land's
M_NOTE = B.M_NOTE                            # LX-1.4's wording
COLLAR = {"tier": "TIER-E", "selection_not_a_result": "a SELECTION, not a result",
          "gates": "nothing",
          "would_read_ci_only": "no CI: a diary, unscored until n >= 30 per book (LX-X5.5)",
          "m_looks_this_table": 0,           # no table here carries a CI
          "m_note": M_NOTE}
COLLAR_COLS = B.COLLAR_COLS

# THE MODULES ON THE PATH [LX-X5.3 "the shas of every module on the path"]: the ride (TP.run_cell_n /
# T9.replay9 and what they call), the tide stamps (tierc7_lab_regime, tierc9), X's books (the F-CTRL
# path), the env, the chain law and this module.  F-FWD-SPEC traces a fresh ride and holds every
# repository code file it executes inside this set.
PATH_MODULES = ("engine.indicators", "engine.s1", "tierc2_baseline", "tierc2_rules", "tierc3_rules",
                "tierc4_rules", "tierc5", "tierc5_rules", "tierc6", "tierc6_rules", "tierc7",
                "tierc7_rules", "tierc7_lab_regime", "tierc8", "tierc9", "tierc10_data",
                "tierc10_panel", "tc11x_env", "tc11x_books", "forward_log")
SELF_REL = "scripts/tc11x_forward.py"

# THE ROW [LX-X5.4 "book, key, the 12 CTRL_COLS, exit fields, tide stamps, lag"].  Every field is
# fixed once the campaign has CLOSED: no pin-dependent field (hi_i, the window end AS KNOWN, the
# open-at-as-of flag) is carried, so an appended row re-derives byte-equal at every later pin.
ROW_FIELDS = (
    "kind", "book", "symbol", "entry_ms", "direction", "lane", "roles_name",
    "arm_i", "arm_ms", "lag", "entry_i", "entry_close_ms",
    "exit_i", "exit_ms", "exit_close_ms", "exit_reason", "bars_held",
    "entry_px", "exit_px", "stop_px", "r_dist", "atr_at_entry",
    "net_r", "gross_r", "fee_r", "funding_r", "mfe_r", "n_advances",
    "harvested", "harvest_ms", "reached_1r", "era_of_entry",
) + tuple(B.TIDE_COLS)
ROW_NULLABLE = ("harvest_ms", "tide_trailing_edge_q25", "tide_trailing_edge_q50",
                "tide_trailing_edge_q75", "tide_band", "tide_band_label")

# ═══════════════════════════════════════════════════════════════ TEXTS OF RECORD
_TXT: dict = {}


def _halt(msg: str) -> None:
    raise SystemExit(f"HALT: {msg}")


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def lt6_block() -> str:
    """TC11 L-T.6 FORWARD LEDGER, verbatim, from X's extraction of TC11's LEANS.md (certified at
    X-D; the env re-hashes data/tc11_rec/ at import).  HALTS unless exactly one block exists."""
    if "lt6" not in _TXT:
        text = T11_LEANS.read_text(encoding="utf-8")
        m = re.findall(r"\*\*L-T\.6 FORWARD LEDGER\*\*\n(.*?)\n\n", text, flags=re.S)
        if len(m) != 1:
            _halt(f"FWD-TEXT: {len(m)} L-T.6 blocks in data/tc11_rec/LEANS.md, not one")
        _TXT["lt6"] = m[0]
    return _TXT["lt6"]


def lt6_opening_iso() -> str:
    m = re.findall(r"It opens at \*\*(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\*\* \(TC10's pin\)", lt6_block())
    if len(m) != 1:
        _halt(f"FWD-TEXT: L-T.6 names {len(m)} openings, not one")
    return m[0]


def lt6_n_min() -> int:
    """LX-X5.5's n, read by object from L-T.6: 'each book stays unscored until its own n ≥ N'."""
    m = re.findall(r"unscored until its own n ≥ (\d+)", lt6_block())
    if len(m) != 1:
        _halt(f"FWD-TEXT: L-T.6 names {len(m)} unscored-until n values, not one")
    return int(m[0])


def opening_of_record() -> int:
    """LX-X5.2: TC10's pin READ from STEP0_RECORD.json (tc11x_books.tc10_pin, a TC10_ALLOW record),
    equal to L-T.6's 'It opens at …' and to the env's TC10_PIN_MS — never typed here."""
    ms = B.tc10_pin()
    if iso(ms) != lt6_opening_iso() or ms != E.TC10_PIN_MS:
        _halt(f"FWD-OPENING: TC10's pin {iso(ms)} is not L-T.6's opening {lt6_opening_iso()} "
              f"(env TC10_PIN_MS {iso(E.TC10_PIN_MS)})")
    return int(ms)


def gate_text_of_record() -> tuple[str, str, str]:
    """(scored_arm text VERBATIM, the P-AGE-1 payload sha256, the file's sha256) from X's extraction
    of TC11's REGISTRATIONS.json [LX-X5.1].  HALTS unless one P-AGE-1 carries a scored_arm that names
    B4 OLD and the trailing edges."""
    raw = T11_REGS.read_bytes()
    doc = json.loads(raw.decode("utf-8"))
    regs = [r for r in doc.get("registrations") or [] if r.get("registration") == "P-AGE-1"]
    if len(regs) != 1:
        _halt(f"FWD-GATE-TEXT: {len(regs)} P-AGE-1 registrations in TC11's REGISTRATIONS.json")
    arm = str((regs[0].get("operative_spec") or {}).get("scored_arm") or "")
    if "B4 OLD" not in arm or "tierc9._trailing_edges" not in arm:
        _halt(f"FWD-GATE-TEXT: P-AGE-1's scored_arm does not name B4 OLD on the trailing edges: {arm!r}")
    return arm, str(regs[0].get("sha256")), sha_bytes(raw)


def x_books_manifest() -> tuple[dict, str]:
    """X-FOUND's books/build_manifest.json (X's own): pool_lo_ms, book_sha, as_of_close_ms."""
    raw = X_BOOKS_MANIFEST.read_bytes()
    return json.loads(raw.decode("utf-8")), sha_bytes(raw)


def module_file(name: str) -> Path:
    if name == "tc11x_forward":
        return Path(__file__).resolve()
    mod = sys.modules.get(name)
    if mod is None or not getattr(mod, "__file__", None):
        _halt(f"FWD-SPEC: path module {name} is not loaded in this process")
    return Path(mod.__file__).resolve()


def module_shas() -> dict:
    """{repo-relative path: sha256} of every module on the path (PATH_MODULES) and of this module."""
    out = {}
    for name in PATH_MODULES + ("tc11x_forward",):
        p = module_file(name)
        rel = p.relative_to(ROOT.resolve()).as_posix()
        out[rel] = sha_bytes(p.read_bytes())
    return dict(sorted(out.items()))


def snapshot_block() -> dict:
    sd = E.TC11_REC / "data" / "STAGE_D_MANIFEST.json"
    sv = E.OUT / "data" / "SUBSTRATE_VERIFY.json"
    return {"substrate": Path(E.SNAPSHOT).name,
            "stage_d_manifest": sd.relative_to(ROOT).as_posix(),
            "stage_d_manifest_sha256": sha_bytes(sd.read_bytes()),
            "substrate_verify": sv.relative_to(ROOT).as_posix(),
            "substrate_verify_sha256": sha_bytes(sv.read_bytes())}


def _fn(f) -> str:
    return f"{f.__module__}.{f.__qualname__}"


# ═══════════════════════════════════════════════════════════════ THE READINGS
READINGS = (
    f"{LEAN_TAG} LX-X5.1 THE THIRD BOOK {BOOK_GATED} = P-AGE-1's scored arm VERBATIM "
    f"(data/tc11_rec/registrations/REGISTRATIONS.json operative_spec.scored_arm): the v6 book minus "
    f"the campaigns whose ENTRY-bar tide_streak >= the trailing q75 edge ({OLD_BAND} OLD; "
    f"tierc9._trailing_edges over CLASSIC5 4h bars with open <= the entry bar, >= "
    f"RC.PROVISIONAL_MIN_N bars) — a POST-FILTER (TC11 L-1.5): no re-ride into a freed slot; a None "
    f"band HALTs; the absolute cut (read by object) and the arm-bar tide_streak_age are stamps only.",
    f"{LEAN_TAG} LX-X5.1 pool_lo_ms PINNED in {SPECS}: X-FOUND's value (books/build_manifest.json "
    f"pool_lo_ms == TP.corridor_n's panel start); every refresh asserts it and HALTs on a change "
    f"(FWD-LO-MOVED).",
    f"{LEAN_TAG} LX-X5.2 THE OPENING = TC11 L-T.6's, read by object: TC10's pin from "
    f"research_outputs/tierc10/STEP0_RECORD.json == L-T.6's 'It opens at …' (data/tc11_rec/LEANS.md); "
    f"the rival (TC11's pin {PIN_ISO}) is printed beside.",
    f"{LEAN_TAG} LX-X5.3 THE FROZEN SPEC {SPECS} (per book: TP.ride_spec of the card and roles — "
    f"TP.CONTROL_CARD + T9.V6_ROLES, the 9/12 T9.SWEEP_CELLS[-1] — the gate text and lineage "
    f"functions, the opening, the shas of every module on the path); its sha opens the chain.",
    f"{LEAN_TAG} LX-X5.3 --refresh RE-RIDES each frozen book over the WHOLE tape (bar 0 to the refresh "
    f"pin) on the F-CTRL path (tc11x_books.v6_book / trg912_book; held to X-FOUND's book shas at "
    f"TC11's pin) and admits only campaigns whose entry close > the opening; each is appended ONCE, "
    f"when closed; one open at the pin is listed OPEN and not counted; a change to an appended row "
    f"HALTs (FWD-ROW-CHANGED); a gated row is appended iff its base row is and its band is not "
    f"{OLD_BAND}.  n_reride_differs (the gated card re-ridden as its own card through T9.replay9, "
    f"base minus {OLD_BAND} at entry, one position per asset, vs the post-filter rows) on every "
    f"refresh line.  No refresh past TC11's pin is run (a data spend: Q-O2).",
    f"{LEAN_TAG} LX-X5.4 THE CHAIN {LEDGER}: GENESIS '0'*64; kinds {', '.join(KINDS)}; "
    f"entry_sha256 = forward_log.chain_hash(line, prev) = sha256(forward_log.canonical(line) + prev), "
    f"canonical stripping only entry_sha256; forward_log.append_entry writes, forward_log.verify_chain "
    f"verifies — REUSED VERBATIM.",
    f"{LEAN_TAG} LX-X5.5 UNSCORED until n >= the L-T.6 n PER BOOK, counted per book and never "
    f"combined; no sum, mean or rate over row values anywhere in this module (F-FWD-NOSTAT, "
    f"forward_log's F-F3); per-row net R is diary-keeping and is printed.",
    f"{LEAN_TAG} LX-X5.6 {REPORT} prints three columns beside each other: {TITLE[BOOK_V6]}, "
    f"{TITLE[BOOK_912]}, {TITLE[BOOK_GATED]}; the twins read '{TWIN_ROLE}'.  TC11's ledger is a "
    f"TC11-INVENTORY record read only by tc11x_land (X-SCORE / X-CLOSE, LX-0.3; LX-C.6): its "
    f"--tc11-land hands the certified bytes to tc11x_forward.tc11_land, which verifies the chain "
    f"with forward_log's functions and holds X's twin rows equal by key on the 12 CTRL_COLS "
    f"(F-FWD-TWIN, conditional); this module never opens a TC11 path.",
    f"{LEAN_TAG} LX-1.4 the Tier-E collar on every table of {REPORT}; the nine as-of stamps "
    f"(TP.stamp_n) on every refresh line.",
    f"{LEAN_TAG} LX-0.9 COMPUTE: one process (stage cap 1), no worker pool; no clock field is written.",
)


# ═══════════════════════════════════════════════════════════════ THE SPEC
def spec_doc(opening_ms: int) -> dict:
    """BOOK_SPECS.json's content [LX-X5.3].  Pure description: nothing is ridden.  HALTS IF X-FOUND's
    pool_lo_ms is not TP.corridor_n's panel start now, or X-FOUND's as-of is not TC11's pin."""
    man, man_sha = x_books_manifest()
    lo, hi, meta = B.corridor()
    if int(man.get("pool_lo_ms", -1)) != int(lo) or int(man.get("as_of_close_ms", -1)) != PIN_MS:
        _halt(f"FWD-LO-MOVED: X-FOUND's pool_lo_ms {man.get('pool_lo_ms')} / as-of "
              f"{man.get('as_of_close_ms')} are not corridor_n's panel start {lo} / the pin {PIN_MS}")
    arm_text, arm_payload_sha, regs_sha = gate_text_of_record()
    r912 = B.r912()
    card = TP.CONTROL_CARD

    def book(name: str, roles, runner: str, gate) -> dict:
        return {"role": ROLE[name], "title": TITLE[name], "card_name": card.name,
                "roles_name": roles.name, "ride_spec": TP.ride_spec(card, roles),
                "runner": runner, "panel": list(E.CLASSIC5), "gate": gate}

    gate = {
        "kind": "admission gate, POST-FILTER (TC11 L-1.5): gated = base minus the refused; no re-ride "
                "into a freed slot",
        "text_of_record": arm_text,
        "text_source": "research_outputs/tierc11x/data/tc11_rec/registrations/REGISTRATIONS.json "
                       "P-AGE-1 operative_spec.scored_arm (certified at X-D)",
        "registrations_sha256": regs_sha, "p_age_1_payload_sha256": arm_payload_sha,
        "base_book": BOOK_V6,
        "refuse": f"tide_band == '{OLD_BAND}' ({LR.STREAK_LABELS[-1]}): the ENTRY-bar tide_streak "
                  f">= the trailing q75 edge",
        "none_band": "HALT",
        "lineage_functions": [_fn(LR.tide_streak), _fn(T9._trailing_pool), _fn(T9._trailing_edges),
                              _fn(LR._streak_band)],
        "band_quantiles": [float(q) for q in LR.STREAK_BAND_QUANTILES],
        "min_pool_bars": int(RC.PROVISIONAL_MIN_N),
        "pool_lo_ms": int(lo),
        "stamps_only": {"absolute_cut": {"value": int(B.abs_tide_cut()),
                                         "column": "tide_abs_gt206",
                                         "law": "streak > the cut (read by object from TC11's P-AGE-1 "
                                                "text); a stamp, never the band"},
                        "arm_bar_age": {"function": _fn(T9.tide_streak_age),
                                        "columns": ["tide_streak_age_arm",
                                                    "tide_streak_age_arm_censored"]}},
        "rivals": ["the absolute cut (a stamp)", "the arm-bar tide_streak_age (a stamp)",
                   "the re-ride (n_reride_differs, recorded on every refresh line)"],
    }
    return {
        "tier": TIER, "stage": STAGE, "contract_sha256": X.CONTRACT_SHA,
        "leans_x_sha256": X.LEANS_X_SHA,
        "readings": ["LX-X5.1", "LX-X5.2", "LX-X5.3", "LX-X5.4", "LX-X5.5", "LX-X5.6"],
        "book_order": list(BOOK_ORDER),
        "books": {
            BOOK_V6: book(BOOK_V6, T9.V6_ROLES, "TP.run_cell_n(TP.CONTROL_CARD, T9.V6_ROLES, "
                          "CLASSIC5, lo, hi) (tc11x_books.v6_book)", None),
            BOOK_912: book(BOOK_912, r912, "T9.replay9(s, TP.CONTROL_CARD, T9.SWEEP_CELLS[-1], lo, "
                           "hi) per CLASSIC5 asset (tc11x_books.trg912_book)", None),
            BOOK_GATED: book(BOOK_GATED, T9.V6_ROLES, f"the {BOOK_V6} ride, post-filtered", gate),
        },
        "opening": {"ms": int(opening_ms), "iso": iso(int(opening_ms)),
                    "source": "TC10's pin, read from research_outputs/tierc10/STEP0_RECORD.json "
                              "(tc11x_books.tc10_pin) == TC11 L-T.6's 'It opens at' "
                              "(data/tc11_rec/LEANS.md) [LX-X5.2]"},
        "opening_rival": {"ms": PIN_MS, "iso": PIN_ISO, "why": "LX-X5.2's rival (TC11's pin), "
                          "printed beside; it decides nothing"},
        "admission": "entry_close_ms > opening ms (the entry bar's CLOSE; TC11 L-T.6)",
        "append_law": f"once, when closed (exit_reason != '{OPEN_EXIT}'); OPEN at the refresh pin is "
                      f"listed, not appended, not counted; a change to an appended row HALTs",
        "n_min": lt6_n_min(),
        "n_law": "n is counted per book and never combined; unscored until n >= n_min [LX-X5.5]",
        "pool_lo_ms": int(lo), "pool_lo_iso": iso(int(lo)),
        "pool_lo_source": "research_outputs/tierc11x/books/build_manifest.json pool_lo_ms (X-FOUND) "
                          "== TP.corridor_n(CLASSIC5)'s panel start",
        "refresh_law": "re-ride each frozen book over the whole tape (bar 0 to the refresh pin) on "
                       "the F-CTRL path; no refresh past the snapshot's pin (a data spend)",
        "row_fields": list(ROW_FIELDS), "ctrl_cols": list(TP.CTRL_COLS),
        "lag": "entry_i - arm_i in 4h bars (the P-WIN-1 lag, TC11 L-G.2), a stamp",
        "path_modules": module_shas(),
        "chain": {"module": "scripts/forward_log.py", "genesis": FL.GENESIS,
                  "law": "entry_sha256 = forward_log.chain_hash(line, prev) = sha256(forward_log."
                         "canonical(line) + prev); canonical strips only entry_sha256; written by "
                         "forward_log.append_entry, verified by forward_log.verify_chain",
                  "kinds": list(KINDS)},
        "x_found_books": {"manifest": X_BOOKS_MANIFEST.relative_to(ROOT).as_posix(),
                          "manifest_sha256": man_sha, "book_sha": dict(man.get("book_sha") or {}),
                          "as_of_close_ms": int(man["as_of_close_ms"])},
    }


def render_json(doc: dict) -> bytes:
    return (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


# ═══════════════════════════════════════════════════════════════ THE RIDE
def _native(v, field: str):
    """A ledger value as a plain JSON scalar.  A NaN or NA is null only in a nullable field; anywhere
    else it HALTs (the ledger holds no NaN)."""
    if v is None or v is pd.NA:
        out = None
    elif isinstance(v, (bool, np.bool_)):
        out = bool(v)
    elif isinstance(v, (int, np.integer)):
        out = int(v)
    elif isinstance(v, (float, np.floating)):
        out = None if math.isnan(float(v)) else float(v)
        if out is not None and not math.isfinite(out):
            _halt(f"FWD-ROW: {field} is {v!r}")
    elif isinstance(v, str):
        out = v
    else:
        _halt(f"FWD-ROW: {field} holds a {type(v).__name__}")
        out = None
    if out is None and field not in ROW_NULLABLE:
        _halt(f"FWD-ROW: {field} is null")
    return out


def row_of(t, c: dict, book: str) -> dict:
    """ONE LEDGER ROW [LX-X5.4]: the Trade's key, the 12 CTRL_COLS at full float, the exit fields,
    the tide stamps (tc11x_books.campaign_rows, the F-TIDE-X-anchored source) and the lag."""
    if (str(c["symbol"]), int(c["entry_ms"])) != (str(t.symbol), int(t.entry_ms)):
        _halt(f"FWD-ROW: campaign row {c['symbol']} {c['entry_ms']} is not the Trade's")
    r = {"kind": "row", "book": book, "symbol": str(t.symbol), "entry_ms": int(t.entry_ms),
         "direction": int(t.direction), "lane": str(t.lane),
         "roles_name": str(getattr(t, "roles_name")),
         "arm_i": int(t.arm_i), "arm_ms": int(t.arm_ms), "lag": int(t.entry_i) - int(t.arm_i),
         "entry_i": int(t.entry_i), "entry_close_ms": int(c["entry_close_ms"]),
         "exit_i": int(t.exit_i), "exit_ms": int(t.exit_ms),
         "exit_close_ms": int(c["exit_close_ms"]), "exit_reason": str(t.exit_reason),
         "bars_held": int(t.bars_held),
         "atr_at_entry": float(t.atr_at_entry),
         "n_advances": int(len(t.advances)),
         "harvested": bool(t.harvested),
         "harvest_ms": (int(t.harvest_ms) if t.harvested else None),
         "reached_1r": bool(t.reached_1r),
         "era_of_entry": str(c["era_of_entry"])}
    for col in TP.CTRL_COLS:
        if col not in r:
            r[col] = float(getattr(t, col))
    for col in B.TIDE_COLS:
        r[col] = c[col]
    if set(r) != set(ROW_FIELDS):
        _halt(f"FWD-ROW: the row's fields {sorted(set(r) ^ set(ROW_FIELDS))} are not ROW_FIELDS")
    return {k: _native(r[k], k) for k in ROW_FIELDS}


def rows_of(book_list, crows: pd.DataFrame, name: str) -> dict:
    """{(symbol, entry_ms): row} for every campaign of a ride (campaign_rows keeps the book's order)."""
    recs = crows.to_dict("records")
    if len(recs) != len(book_list):
        _halt(f"FWD-ROW: {len(recs)} campaign rows for {len(book_list)} trades")
    out = {}
    for t, c in zip(book_list, recs):
        r = row_of(t, c, name)
        k = (r["symbol"], r["entry_ms"])
        if k in out:
            _halt(f"FWD-DUP-KEY: the {name} ride holds {k} twice")
        out[k] = r
    return out


def band_at(sym: str, i: int, pool: dict):
    """The P-AGE-1 band index at bar i of sym (the entry bar of a candidate): LR.tide_streak's run at
    i on the trailing edges of the pool prefix open <= open[i] — tc11x_books' own law."""
    f = T9.frame(sym)["f"]
    _st, run, _start = LR.tide_streak(sym)
    ed = T9._trailing_edges(pool, int(f.open_ms[int(i)]))["streak_bar"]
    return B.band_of(int(run[int(i)]), ed)


def refuses_band(band) -> bool:
    """The re-ride's gate at entry: refuse B4 OLD (index 3) [LX-X5.3]."""
    return band is not None and B.BAND_CODES[int(band)] == OLD_BAND


def reride_gated(lo: int, hi: int, pool: dict, refuse=None) -> list:
    """THE RE-RIDE RIVAL [LX-X5.3; TC11 L-1.5]: the gated card as its OWN card — T9.replay9's own
    loop (via TP.run_cell_n, the F-CTRL path) with every candidate whose ENTRY-bar band is refused
    dropped BEFORE the one-position-per-asset check, so a refused campaign never holds the slot and a
    later candidate may enter.  tierc9.replay9 reads card_candidates9 by global name at call time;
    the substitution is restored in `finally`.  refuse(band) -> bool (default refuses_band)."""
    rf = refuses_band if refuse is None else refuse
    orig = T9.card_candidates9

    def gated_candidates(sym, roles, lo_i, hi_i):
        arms, cc = orig(sym, roles, lo_i, hi_i)
        keep = []
        for ti, d, a in cc:
            if rf(band_at(sym, ti, pool)):
                a.reject = "gate_" + OLD_BAND
                continue
            keep.append((ti, d, a))
        return arms, keep

    T9.card_candidates9 = gated_candidates
    try:
        book = TP.run_cell_n(TP.CONTROL_CARD, T9.V6_ROLES, E.CLASSIC5, lo, hi)
    finally:
        T9.card_candidates9 = orig
    return list(book)


def ride_at(pin_ms: int) -> dict:
    """Ride the frozen books over the whole tape to `pin_ms` (a 4h close, no later than TC11's pin),
    on the F-CTRL path, with every campaign's ledger row; and the gated re-ride."""
    lo, hi, meta = B.corridor(None if int(pin_ms) == PIN_MS else iso(int(pin_ms)))
    v6 = B.v6_book(lo, hi)
    b912 = B.trg912_book(lo, hi)
    pool = B.tide_pool(lo, hi)
    abs_cut = B.abs_tide_cut()
    tc10 = B.tc10_pin()
    c6 = B.campaign_rows(v6, T9.V6_ROLES, lo, hi, pool, BOOK_V6, abs_cut, tc10)
    c9 = B.campaign_rows(b912, B.r912(), lo, hi, pool, BOOK_912, abs_cut, tc10)
    rr = reride_gated(lo, hi, pool)
    crr = B.campaign_rows(rr, T9.V6_ROLES, lo, hi, pool, BOOK_V6, abs_cut, tc10)
    return {"pin_ms": int(pin_ms), "lo": int(lo), "hi": int(hi), "meta": meta,
            "book_sha": {BOOK_V6: B.book_sha(v6), BOOK_912: B.book_sha(b912)},
            "rows": {BOOK_V6: rows_of(v6, c6, BOOK_V6), BOOK_912: rows_of(b912, c9, BOOK_912)},
            "reride": rows_of(rr, crr, BOOK_GATED)}


def as_of_block(meta: dict) -> dict:
    """The nine TP.AS_OF_COLUMNS of the refresh's corridor (TP.stamp_n on one row) [LX-1.4]."""
    d = TP.stamp_n(pd.DataFrame(index=[0]), meta, lens="4h")
    return {c: _native(d[c].iloc[0], "as_of") for c in TP.AS_OF_COLUMNS}


# ═══════════════════════════════════════════════════════════════ THE GATE
def refuses(row: dict) -> bool:
    """P-AGE-1's scored arm on a ledger row: refuse B4 OLD.  A None band HALTs [LX-X5.3]."""
    b = row.get("tide_band")
    if b is None:
        _halt(f"FWD-BAND-NONE: {row.get('symbol')} {iso(int(row.get('entry_ms')))} carries no tide "
              f"band — the gate cannot decide [LX-X5.3]")
    return b == OLD_BAND


def post_filter(base: dict) -> dict:
    """THE GATED BOOK = base minus the refused, row for row (only `book` changes) [LX-X5.1]."""
    return {k: dict(r, book=BOOK_GATED) for k, r in base.items() if not refuses(r)}


def admitted(rows: dict, opening_ms: int) -> dict:
    """The campaigns admitted to a forward book: entry close > the opening [TC11 L-T.6]."""
    return {k: r for k, r in rows.items() if int(r["entry_close_ms"]) > int(opening_ms)}


def split_closed(rows: dict) -> tuple[dict, list]:
    """(closed {key: row}, OPEN [keys]) — OPEN = the ride the pin cut (exit_reason corridor_end)."""
    closed = {k: r for k, r in rows.items() if r["exit_reason"] != OPEN_EXIT}
    return closed, sorted(k for k, r in rows.items() if r["exit_reason"] == OPEN_EXIT)


def forward_books(R: dict, opening_ms: int) -> dict:
    """{book: {key: row}} of the forward window (closed and OPEN alike), the gated book derived from
    the base book's rows by the post-filter."""
    fwd = {BOOK_V6: admitted(R["rows"][BOOK_V6], opening_ms),
           BOOK_912: admitted(R["rows"][BOOK_912], opening_ms)}
    fwd[BOOK_GATED] = post_filter(fwd[BOOK_V6])
    return fwd


def reride_differs(pf: dict, rr: dict) -> int:
    """|keys(pf) Δ keys(rr)| + the shared keys whose rows differ (forward_log.canonical)."""
    shared = sorted(set(pf) & set(rr))
    moved = [k for k in shared if FL.canonical(pf[k]) != FL.canonical(rr[k])]
    return len(set(pf) ^ set(rr)) + len(moved)


# ═══════════════════════════════════════════════════════════════ THE CHAIN
def chained(body: dict, prev: str) -> dict:
    """A ledger line: body + prev_sha256, entry_sha256 = forward_log.chain_hash (verbatim)."""
    line = dict(body, prev_sha256=prev)
    line["entry_sha256"] = FL.chain_hash(line, prev)
    return line


def body_of(line: dict) -> dict:
    return {k: v for k, v in line.items() if k not in CHAIN_FIELDS}


def append(path: Path, bodies: list) -> list:
    """Append each body, chained on the current head, through forward_log.append_entry (it refuses
    a stale prev or a line whose sha is not its own content)."""
    out = []
    for b in bodies:
        out.append(FL.append_entry(chained(b, FL.last_sha(path)), path))
    return out


def book_open_body(book: str, spec_sha: str, opening_ms: int, n_min: int) -> dict:
    return {"kind": "book_open", "tier": TIER, "book": book, "role": ROLE[book],
            "spec_sha256": spec_sha, "opening_ms": int(opening_ms), "opening_iso": iso(int(opening_ms)),
            "n_min": int(n_min), "scored": False}


def chain_findings(path: Path, spec_sha: str | None = None) -> list[str]:
    """FWD-CHAIN: forward_log.verify_chain fails; a line kind is not in KINDS; the first lines are not
    one book_open per book in BOOK_ORDER; a book_open names another spec sha; a book_open after
    line len(BOOK_ORDER); a row of an unknown book."""
    out = []
    try:
        v = FL.verify_chain(path)
    except ValueError as e:
        return [f"FWD-CHAIN: the ledger does not parse ({e})"]
    if not v["ok"]:
        return [f"FWD-CHAIN: forward_log.verify_chain breaks at line {v['first_bad_line']}: "
                f"{v['reason']}"]
    lines = FL.read_lines(path)
    kinds = [str(x.get("kind")) for x in lines]
    bad = [f"{i + 1}:{k}" for i, k in enumerate(kinds) if k not in KINDS]
    if bad:
        out.append(f"FWD-CHAIN: line kind(s) outside {KINDS}: {bad}")
    head = [x.get("book") for x in lines[:len(BOOK_ORDER)] if x.get("kind") == "book_open"]
    if head != list(BOOK_ORDER):
        out.append(f"FWD-CHAIN: the first lines open {head}, not one book_open per book {list(BOOK_ORDER)}")
    late = [i + 1 for i, x in enumerate(lines) if x.get("kind") == "book_open" and i >= len(BOOK_ORDER)]
    if late:
        out.append(f"FWD-CHAIN: book_open line(s) after the opening block: {late}")
    if spec_sha is not None:
        other = [x.get("book") for x in lines[:len(BOOK_ORDER)] if x.get("spec_sha256") != spec_sha]
        if other:
            out.append(f"FWD-SPEC: book_open line(s) {other} name another spec sha than {SPECS}'s "
                       f"{spec_sha[:12]}…")
    unknown = [i + 1 for i, x in enumerate(lines) if x.get("kind") == "row"
               and x.get("book") not in BOOK_ORDER]
    if unknown:
        out.append(f"FWD-CHAIN: row line(s) of an unknown book: {unknown}")
    return out


def ledger_state(path: Path, spec_sha: str | None = None) -> dict:
    """The chain, verified, and what it holds.  HALTS IF chain_findings finds anything, or a book
    holds one key twice (FWD-DUP-KEY)."""
    bad = chain_findings(path, spec_sha)
    if bad:
        _halt(" | ".join(bad))
    lines = FL.read_lines(path)
    rows: dict = {b: {} for b in BOOK_ORDER}
    for x in lines:
        if x.get("kind") != "row":
            continue
        k = (str(x["symbol"]), int(x["entry_ms"]))
        if k in rows[x["book"]]:
            _halt(f"FWD-DUP-KEY: {x['book']} holds {k[0]} {iso(k[1])} twice — a campaign is appended "
                  f"exactly once [LX-X5.3]")
        rows[x["book"]][k] = x
    refreshes = [x for x in lines if x.get("kind") == "refresh"]
    pins = [int(x["pin_ms"]) for x in refreshes]
    twice = [iso(b) for a, b in zip(pins, pins[1:]) if b <= a]
    if twice:
        _halt(f"FWD-REFRESH-TWICE: refresh line(s) at {twice} do not advance the pin — a second "
              f"refresh at one pin appends nothing [LX-X5.3]")
    return {"lines": lines, "head": lines[-1]["entry_sha256"] if lines else FL.GENESIS,
            "opens": {x["book"]: x for x in lines if x.get("kind") == "book_open"},
            "rows": rows, "refreshes": refreshes,
            "last_pin": (int(refreshes[-1]["pin_ms"]) if refreshes else None)}


# ═══════════════════════════════════════════════════════════════ BUILD STEPS
def _guard_out(out: Path, opening_ms: int | None = None, pin_ms: int | None = None) -> Path:
    """OUT, a direct child of DET_ROOT (F-FWD-DET), or a directory under FX_ROOT (the fixtures'
    scratch).  Only a scratch ledger may take another opening or an earlier pin."""
    o = Path(out).resolve()
    scratch = FX_ROOT.resolve() in o.parents
    if not (o == OUT.resolve() or o.parent == DET_ROOT.resolve() or scratch):
        _halt(f"FWD-OUT: output dir {o} is neither {OUT}, an F-FWD-DET dir under {DET_ROOT}, nor a "
              f"fixture scratch dir under {FX_ROOT}")
    if not scratch and opening_ms is not None and int(opening_ms) != opening_of_record():
        _halt("FWD-OPENING: only a fixture scratch ledger may open at another instant")
    if not scratch and pin_ms is not None and int(pin_ms) != PIN_MS:
        _halt(f"FWD-PIN: the ledger of record refreshes at the substrate's pin {PIN_ISO} only — no "
              f"refresh past it (a data spend) and none behind it")
    return o


def freeze_spec(out: Path, opening_ms: int | None = None) -> tuple[bytes, str]:
    """Write BOOK_SPECS.json once; an existing file must be rebuilt byte-equal (FWD-SPEC-FROZEN)."""
    out = _guard_out(out, opening_ms)
    op = opening_of_record() if opening_ms is None else int(opening_ms)
    body = render_json(spec_doc(op))
    p = out / SPECS
    if p.exists():
        if p.read_bytes() != body:
            _halt(f"FWD-SPEC-FROZEN: {SPECS} exists and the spec rebuilt now differs — the book spec "
                  f"is frozen; a changed module or text needs an AMENDMENT and a re-opened ledger")
    else:
        out.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body)
    return body, sha_bytes(body)


def read_spec(out: Path) -> tuple[dict, str]:
    p = Path(out) / SPECS
    if not p.is_file():
        _halt(f"FWD-OPEN: {SPECS} is absent — freeze the spec and open the books first")
    b = p.read_bytes()
    return json.loads(b.decode("utf-8")), sha_bytes(b)


def open_books(out: Path) -> list:
    """One book_open line per book (BOOK_ORDER), from GENESIS; an open ledger must already carry
    exactly these lines (FWD-OPEN)."""
    spec, ssha = read_spec(out)
    lp = Path(out) / LEDGER
    want = [book_open_body(b, ssha, spec["opening"]["ms"], spec["n_min"]) for b in spec["book_order"]]
    if lp.exists():
        st = ledger_state(lp, ssha)
        have = [body_of(x) for x in st["lines"][:len(want)]]
        if [FL.canonical(x) for x in have] != [FL.canonical(x) for x in want]:
            _halt("FWD-OPEN: the ledger's book_open lines are not the ones this spec opens")
        return []
    return append(lp, want)


def _pending(closed: dict, appended: dict) -> list:
    """The closed forward campaigns not yet appended, in (entry_close_ms, symbol) order."""
    return sorted((k for k in closed if k not in appended),
                  key=lambda k: (int(closed[k]["entry_close_ms"]), k[0]))


def refresh(out: Path = OUT, pin_ms: int | None = None) -> dict:
    """THE REFRESH [LX-X5.3].  Verifies the chain and the frozen spec, rides at `pin_ms` (default:
    the substrate's pin), asserts pool_lo_ms, anchors the rides to X-FOUND's book shas at X-FOUND's
    as-of, re-derives every appended row (a change HALTs), appends each newly closed forward
    campaign once, then one refresh line.  A refresh at the pin of the last refresh appends nothing
    and must agree with that line (FWD-REFRESH-DISAGREES)."""
    pin = PIN_MS if pin_ms is None else int(pin_ms)
    out = _guard_out(out, None, pin)
    spec, ssha = read_spec(out)
    lp = out / LEDGER
    if not lp.is_file():
        _halt(f"FWD-OPEN: {LEDGER} is absent — open the books first")
    st = ledger_state(lp, ssha)
    if sorted(st["opens"]) != sorted(BOOK_ORDER):
        _halt(f"FWD-OPEN: the ledger opens {sorted(st['opens'])}, not {sorted(BOOK_ORDER)}")
    if pin % MS_4H or pin > PIN_MS:
        _halt(f"FWD-PIN: {pin} is not a 4h close at or before the substrate's pin {PIN_ISO}")
    if st["last_pin"] is not None and pin < st["last_pin"]:
        _halt(f"FWD-PIN-BACK: a refresh at {iso(pin)} is behind the last refresh {iso(st['last_pin'])}")
    opening = int(spec["opening"]["ms"])
    R = ride_at(pin)
    if R["lo"] != int(spec["pool_lo_ms"]):
        _halt(f"FWD-LO-MOVED: the refresh's pool lower bound {R['lo']} ({iso(R['lo'])}) is not the "
              f"pinned pool_lo_ms {spec['pool_lo_ms']} ({iso(int(spec['pool_lo_ms']))}) — a moved lo "
              f"re-bands past entries [LX-X5.1]")
    xf = spec["x_found_books"]
    anchored = pin == int(xf["as_of_close_ms"])
    if anchored and R["book_sha"] != {k: xf["book_sha"][k] for k in (BOOK_V6, BOOK_912)}:
        _halt(f"FWD-ANCHOR: at X-FOUND's as-of the rides {R['book_sha']} are not X-FOUND's books "
              f"{xf['book_sha']} — not the F-CTRL path")
    fwd = forward_books(R, opening)
    closed, open_keys = {}, {}
    for b in BOOK_ORDER:
        closed[b], open_keys[b] = split_closed(fwd[b])
    # every appended row re-derives byte-equal (and is still a closed forward campaign)
    for b in BOOK_ORDER:
        for k, line in sorted(st["rows"][b].items()):
            now = closed[b].get(k)
            if now is None:
                _halt(f"FWD-ROW-CHANGED: {b} {k[0]} {iso(k[1])} was appended but is "
                      f"{'OPEN' if k in open_keys[b] else 'absent'} at {iso(pin)} [LX-X5.3]")
            if FL.canonical(body_of(line)) != FL.canonical(now):
                moved = sorted(f for f in ROW_FIELDS if body_of(line).get(f) != now.get(f))
                _halt(f"FWD-ROW-CHANGED: {b} {k[0]} {iso(k[1])} re-derives with other values on "
                      f"{moved} — an appended row never changes [LX-X5.3]")
    for k in st["rows"][BOOK_GATED]:
        if k not in st["rows"][BOOK_V6]:
            _halt(f"FWD-SUBSET: gated {k} is appended without its base row [LX-X5.3]")
    new = {b: _pending(closed[b], st["rows"][b]) for b in BOOK_ORDER}
    rr_fwd = admitted(R["reride"], opening)
    whole_pf = post_filter(R["rows"][BOOK_V6])
    rival = forward_books(R, int(spec["opening_rival"]["ms"]))
    rival_split = {b: split_closed(rival[b]) for b in BOOK_ORDER}
    abs_col = spec["books"][BOOK_GATED]["gate"]["stamps_only"]["absolute_cut"]["column"]
    abs_cut = int(spec["books"][BOOK_GATED]["gate"]["stamps_only"]["absolute_cut"]["value"])
    base_fwd = fwd[BOOK_V6]
    books_block = {}
    for b in BOOK_ORDER:
        appended_after = len(st["rows"][b]) + len(new[b])
        blk = {"n_appended": appended_after, "n_appended_this_refresh": len(new[b]),
               "appended_keys_this_refresh": [[k[0], k[1]] for k in new[b]],
               "open_keys": [[k[0], k[1]] for k in open_keys[b]], "n_open": len(open_keys[b]),
               "n_min": int(spec["n_min"]), "scored": False}
        if b == BOOK_GATED:
            ref = sorted(k for k, r in base_fwd.items() if refuses(r))
            blk["refused_keys"] = [[k[0], k[1]] for k in ref]
            blk["rival_absolute_refused_keys"] = [[k[0], k[1]] for k in sorted(base_fwd)
                                                  if base_fwd[k][abs_col]]
            blk["rival_arm_age_gt_cut_keys"] = [[k[0], k[1]] for k in sorted(base_fwd)
                                                if int(base_fwd[k]["tide_streak_age_arm"]) > abs_cut]
        books_block[b] = blk
    body = {
        "kind": "refresh", "pin_ms": pin, "pin_iso": iso(pin), "spec_sha256": ssha,
        "opening_ms": opening, "pool_lo_ms": R["lo"],
        "snapshot": snapshot_block(), "code_shas": module_shas(),
        "as_of": as_of_block(R["meta"]),
        "anchor_x_found_books": ({"held": True, "book_sha": R["book_sha"]} if anchored
                                 else {"held": None, "why": "the pin is not X-FOUND's as-of"}),
        "books": books_block,
        "n_reride_differs": reride_differs(fwd[BOOK_GATED], rr_fwd),
        "n_reride_differs_whole_tape": reride_differs(whole_pf, R["reride"]),
        "opening_rival": {"opening_ms": int(spec["opening_rival"]["ms"]),
                          "books": {b: {"n_closed_admitted": len(rival_split[b][0]),
                                        "open_keys": [[k[0], k[1]] for k in rival_split[b][1]]}
                                    for b in BOOK_ORDER}},
    }
    body["code_drift_vs_spec"] = sorted(k for k in set(body["code_shas"]) | set(spec["path_modules"])
                                        if body["code_shas"].get(k) != spec["path_modules"].get(k))
    if st["last_pin"] == pin:
        last = body_of(st["refreshes"][-1])
        same = ["pin_ms", "spec_sha256", "opening_ms", "pool_lo_ms", "snapshot", "as_of",
                "n_reride_differs", "n_reride_differs_whole_tape", "opening_rival"]
        diff = [f for f in same if FL.canonical({"v": last.get(f)}) != FL.canonical({"v": body[f]})]
        diff += [f"books.{b}.open_keys" for b in BOOK_ORDER
                 if last["books"][b]["open_keys"] != body["books"][b]["open_keys"]]
        diff += [f"books.{b}: {len(new[b])} new closed row(s)" for b in BOOK_ORDER if new[b]]
        if diff:
            _halt(f"FWD-REFRESH-DISAGREES: a second refresh at {iso(pin)} disagrees with the one "
                  f"recorded on {diff}")
        return {"pin_ms": pin, "appended": 0, "rows_appended": {b: 0 for b in BOOK_ORDER},
                "refresh_line": None, "body": body, "ride": R, "same_pin": True}
    lines = append(lp, [closed[b][k] for b in BOOK_ORDER for k in new[b]] + [body])
    return {"pin_ms": pin, "appended": len(lines) - 1,
            "rows_appended": {b: len(new[b]) for b in BOOK_ORDER},
            "refresh_line": lines[-1], "body": body, "ride": R, "same_pin": False}


# ═══════════════════════════════════════════════════════════════ THE REPORT
def _k(k) -> str:
    return f"{k[0]} {iso(int(k[1]))}"


def _collar_head() -> tuple[str, str]:
    return ("".join(f" {c} |" for c in COLLAR_COLS),
            "".join("---:|" if c == "m_looks_this_table" else "---|" for c in COLLAR_COLS))


def _collar() -> str:
    return "".join(f" {COLLAR[c]} |" for c in COLLAR_COLS)


def diary_status(n: int, n_min: int) -> str:
    return (f"UNSCORED (n {n} < {n_min})" if n < n_min
            else f"n {n} >= {n_min}: eligible for scoring by a filed registration only (not here)")


def render_md(spec: dict, lines: list, verify: dict) -> str:
    """FORWARD_LEDGER.md — a pure function of the spec and the chain (deterministic)."""
    ch, cr = _collar_head()
    books = spec["book_order"]
    rows = {b: [x for x in lines if x.get("kind") == "row" and x.get("book") == b] for b in books}
    refs = [x for x in lines if x.get("kind") == "refresh"]
    last = refs[-1] if refs else None
    n_min = int(spec["n_min"])
    gate = spec["books"][BOOK_GATED]["gate"]
    L = [f"# {TIER} · X5 — the forward ledger, third book (a diary; unscored until n >= {n_min} per "
         f"book)", ""]
    if last is not None:
        a = last["as_of"]
        L += [f"as_of_last_closed_4h: {a['as_of_last_closed_4h']} · substrate {a['as_of_substrate']} · "
              f"panel {a['as_of_panel']} ({a['as_of_n_assets']} assets) from {a['as_of_panel_start']} · "
              f"opening of record {spec['opening']['iso']} (TC11 L-T.6; LX-X5.2) · seed {SEED}", ""]
    L += ["**A DIARY, NOT A SCOREBOARD** (LX-X5.5; forward_log.py's own law).  Nothing is combined "
          "over rows: no total, no average, no win share, no interval, no p, no verdict word.  n is "
          f"counted per book and never combined; each book stays UNSCORED until its own n >= {n_min}.  "
          "Per-row net R is diary-keeping and is printed.  Every table carries the LX-1.4 collar.", "",
          "## Readings built", ""]
    L += [f"- {x}" for x in READINGS]
    L += ["", "## The three books, beside each other (LX-X5.6)", "",
          "| field | " + " | ".join(spec["books"][b]["title"] for b in books) + " |" + ch,
          "|---|" + "---|" * len(books) + cr]

    def line(field: str, vals) -> None:
        L.append(f"| {field} | " + " | ".join(str(v) for v in vals) + " |" + _collar())

    line("role", [spec["books"][b]["role"] for b in books])
    line("card · roles", [f"{spec['books'][b]['card_name']} · {spec['books'][b]['roles_name']}"
                          for b in books])
    line("runner", [spec["books"][b]["runner"] for b in books])
    line("gate", ["—" if spec["books"][b]["gate"] is None
                  else f"POST-FILTER: refuse {OLD_BAND} OLD at entry (P-AGE-1's scored arm)"
                  for b in books])
    line("opening (entry close >)", [spec["opening"]["iso"]] * len(books))
    line("book_open line sha", [next((x["entry_sha256"][:16] + "…" for x in lines
                                      if x.get("kind") == "book_open" and x.get("book") == b), "—")
                                for b in books])
    line(f"rows appended (n; unscored until n >= {n_min})", [len(rows[b]) for b in books])
    line("status", [diary_status(len(rows[b]), n_min) for b in books])
    if last is not None:
        line(f"OPEN at the last refresh ({last['pin_iso']}; listed, not appended, not counted)",
             [(", ".join(_k(k) for k in last["books"][b]["open_keys"]) or "none")
              + f" ({last['books'][b]['n_open']})" for b in books])
        line("n_reride_differs (forward window · whole tape)",
             ["—", "—", f"{last['n_reride_differs']} · {last['n_reride_differs_whole_tape']}"])
        line("refused at entry in the forward window (gated: B4 OLD keys)",
             ["—", "—", (", ".join(_k(k) for k in last["books"][BOOK_GATED]["refused_keys"]) or "none")])
        rv = last["opening_rival"]
        line(f"under the rival opening {iso(int(rv['opening_ms']))} (TC11's pin): closed admitted · OPEN",
             [f"{rv['books'][b]['n_closed_admitted']} · "
              + (", ".join(_k(k) for k in rv["books"][b]["open_keys"]) or "none") for b in books])
    L += ["", "## Rows appended (per-row net R is diary-keeping)", "",
          "| book | asset | dir | entry (bar open) | entry close | exit (bar open) | exit_reason | "
          "net R | tide band | lag (bars) |" + ch,
          "|---|---|---:|---|---|---|---|---:|---|---:|" + cr]
    for b in books:
        if not rows[b]:
            L.append(f"| {b} | (none) | | | | | | | | |" + _collar())
        for x in rows[b]:
            L.append(f"| {b} | {x['symbol']} | {int(x['direction']):+d} | {iso(int(x['entry_ms']))} | "
                     f"{iso(int(x['entry_close_ms']))} | {iso(int(x['exit_ms']))} | {x['exit_reason']} | "
                     f"{float(x['net_r']):+.6f} | {x['tide_band']} | {x['lag']} |" + _collar())
    L += ["", "## Refreshes", "",
          "| pin | rows appended (base · 9/12 · gated) | OPEN (base · 9/12 · gated) | pool_lo_ms | "
          "code drift vs spec | anchor (X-FOUND books) | line sha |" + ch,
          "|---|---|---|---|---|---|---|" + cr]
    for x in refs:
        bk = x["books"]
        L.append(f"| {x['pin_iso']} | " + " · ".join(str(bk[b]["n_appended_this_refresh"]) for b in books)
                 + " | " + " · ".join(str(bk[b]["n_open"]) for b in books)
                 + f" | {x['pool_lo_ms']} ({iso(int(x['pool_lo_ms']))}) | "
                 + (", ".join(x["code_drift_vs_spec"]) or "none")
                 + f" | {'held' if x['anchor_x_found_books']['held'] else 'n/a (not X-FOUND as-of)'} | "
                 + f"{x['entry_sha256'][:16]}… |" + _collar())
    L += ["", "## The gate (LX-X5.1)", "",
          f"- text of record (P-AGE-1 operative_spec.scored_arm, verbatim): \"{gate['text_of_record']}\"",
          f"- source: {gate['text_source']} (sha {gate['registrations_sha256'][:16]}…)",
          f"- refuse: {gate['refuse']}; a None band HALTs; lineage functions: "
          f"{', '.join(gate['lineage_functions'])}; quantiles {gate['band_quantiles']}, >= "
          f"{gate['min_pool_bars']} pool bars",
          f"- pool_lo_ms PINNED: {spec['pool_lo_ms']} = {spec['pool_lo_iso']} ({spec['pool_lo_source']}); "
          f"every refresh asserts it (FWD-LO-MOVED)",
          f"- stamps only: the absolute cut (streak > {gate['stamps_only']['absolute_cut']['value']}, column "
          f"{gate['stamps_only']['absolute_cut']['column']}) and the arm-bar age "
          f"({gate['stamps_only']['arm_bar_age']['function']}); rivals: {'; '.join(gate['rivals'])}", ""]
    if last is not None:
        g = last["books"][BOOK_GATED]
        L += [f"- at the last refresh, forward-window base keys the rivals would refuse: absolute cut "
              f"{len(g['rival_absolute_refused_keys'])}, arm-bar age > "
              f"{gate['stamps_only']['absolute_cut']['value']} {len(g['rival_arm_age_gt_cut_keys'])} "
              f"(membership only)", ""]
    L += ["## TC11's ledger (LX-X5.6; LX-C.6)", "",
          f"- TC11's `{TC11_LEDGER_REL}` is a TC11-INVENTORY record read only by tc11x_land at X-SCORE "
          f"and X-CLOSE (LX-0.3).  This build opens no TC11 path: the twins above stand alone, labelled "
          f"'{TWIN_ROLE}'.",
          "- When it lands, `scripts/tc11x_land.py --tc11-land` hands its certified bytes to "
          "`tc11x_forward.tc11_land`, which verifies its chain with forward_log's own functions, holds "
          "X's twin rows equal to TC11's by key on the 12 CTRL_COLS at 0.000e+00 (F-FWD-TWIN; both "
          "printed where they differ) and returns its base and 9/12 for the landing record, beside the "
          "gated book.", "",
          "## The chain (LX-X5.4)", "",
          f"- forward_log.verify_chain: ok {verify['ok']} · lines {verify['checked']} · head "
          f"{str(verify.get('head'))[:16]}… · GENESIS {spec['chain']['genesis'][:8]}…",
          f"- {spec['chain']['law']}",
          f"- {SPECS}: the frozen spec whose sha every book_open line names; path modules "
          f"{len(spec['path_modules'])} (shas in the spec; each refresh line carries the shas at its "
          f"run and the drift)", ""]
    return "\n".join(L) + "\n"


def write_report(out: Path) -> str:
    spec, ssha = read_spec(out)
    lp = Path(out) / LEDGER
    ledger_state(lp, ssha)
    body = render_md(spec, FL.read_lines(lp), FL.verify_chain(lp))
    (Path(out) / REPORT).write_text(body, encoding="utf-8")
    return body


# ═══════════════════════════════════════════════════════════════ BUILD
def build(out: Path = OUT, opening_ms: int | None = None) -> dict:
    """The build of record: freeze the spec, open the books, refresh at TC11's pin, write the md."""
    out = _guard_out(out, opening_ms)
    _body, ssha = freeze_spec(out, opening_ms)
    opened = open_books(out)
    info = refresh(out)
    md = write_report(out)
    return {"out": out, "spec_sha": ssha, "opened": len(opened), "refresh": info, "md": md}


def snapshot_opened() -> list[str]:
    """The snapshot files this process opened since arming, relative to the snapshot root
    (F-SNAP-X (b): each must be in data/SUBSTRATE_VERIFY.json's verified set)."""
    return B.snapshot_opened()


# ═══════════════════════════════════════════════════════════ THE TC11 LANDING
_TWIN_BOOK = {"v6": BOOK_V6, "base": BOOK_V6, "base-v6": BOOK_V6, "card-v6": BOOK_V6,
              "trg912": BOOK_912, "9/12": BOOK_912, "trg-9/12": BOOK_912, "trigger-9/12": BOOK_912}


def twin_rows(lines: list) -> dict:
    """{(book, symbol, entry_ms): line} of the base and 9/12 row lines (TC11's naming mapped)."""
    out = {}
    for x in lines:
        if x.get("kind") != "row":
            continue
        b = _TWIN_BOOK.get(str(x.get("book")))
        if b is None:
            continue
        sym = x.get("symbol", x.get("asset"))
        out[(b, str(sym), int(x.get("entry_ms")))] = x
    return out


def twin_findings(x_lines: list, tc11_lines: list) -> tuple[list[str], list[dict]]:
    """F-FWD-TWIN's comparator [LX-X5.6]: X's twin rows vs TC11's by key on the 12 CTRL_COLS at
    0.000e+00 (a cell differs unless x == y, so a NaN differs).  FWD-TWIN-KEY a key on one side
    only; FWD-TWIN-SCHEMA a TC11 row without a CTRL_COL; FWD-TWIN-CTRL a CTRL_COL differs.  Returns
    (findings, the rows printed beside where they differ)."""
    xr, tr = twin_rows(x_lines), twin_rows(tc11_lines)
    out, beside = [], []
    for k in sorted(set(xr) ^ set(tr)):
        out.append(f"FWD-TWIN-KEY: {k[0]} {k[1]} {iso(k[2])} is on {'X' if k in xr else 'TC11'}'s "
                   f"side only")
    for k in sorted(set(xr) & set(tr)):
        lack = [c for c in TP.CTRL_COLS if c not in tr[k]]
        if lack:
            out.append(f"FWD-TWIN-SCHEMA: TC11's row {k} lacks {lack}")
            continue
        bad = [c for c in TP.CTRL_COLS if B.cell_delta(xr[k][c], tr[k][c]) != 0.0]
        if bad:
            out.append(f"FWD-TWIN-CTRL: {k[0]} {k[1]} {iso(k[2])} differs on {bad}")
            beside.append({"key": [k[0], k[1], k[2]], "columns": bad,
                           "x": {c: xr[k][c] for c in bad}, "tc11": {c: tr[k][c] for c in bad}})
    return out, beside


def parse_jsonl(raw: bytes) -> list[dict]:
    """JSON lines from bytes already read (forward_log.read_lines' law: blank lines skipped)."""
    out = []
    for i, ln in enumerate(raw.decode("utf-8").splitlines()):
        if not ln.strip():
            continue
        try:
            out.append(json.loads(ln))
        except ValueError as e:
            raise ValueError(f"line {i + 1} is not valid JSON: {e}") from e
    return out


def verify_lines(lines: list[dict]) -> dict:
    """forward_log.verify_chain's walk over lines already in memory (TC11's bytes are read by
    tc11x_land, never here): forward_log.chain_hash reused verbatim, GENESIS forward_log's."""
    prev = FL.GENESIS
    for i, e in enumerate(lines):
        if e.get("prev_sha256") != prev:
            return {"ok": False, "checked": i, "first_bad_line": i + 1,
                    "reason": "prev_sha256 does not match the previous entry's digest"}
        if FL.chain_hash(e, prev) != e.get("entry_sha256"):
            return {"ok": False, "checked": i, "first_bad_line": i + 1,
                    "reason": "entry_sha256 does not match the line's own content"}
        prev = e["entry_sha256"]
    return {"ok": True, "checked": len(lines), "head": prev, "first_bad_line": None, "reason": None}


def book_listing(lines: list[dict]) -> dict:
    """{book: {n_appended, appended keys, OPEN keys at the last refresh}} of a ledger — membership
    only, for printing beside (no value is combined)."""
    out = {}
    for b, rows in {bk: [x for x in lines if x.get("kind") == "row" and
                         _TWIN_BOOK.get(str(x.get("book")), x.get("book")) == bk]
                    for bk in BOOK_ORDER}.items():
        keys = [[str(x.get("symbol", x.get("asset"))), int(x.get("entry_ms"))] for x in rows]
        out[b] = {"n_appended": len(keys), "appended_keys": keys}
    refs = [x for x in lines if x.get("kind") == "refresh"]
    if refs:
        for b in out:
            out[b]["open_keys"] = list(((refs[-1].get("books") or {}).get(b) or {}).get("open_keys") or [])
    return out


def tc11_land(tc11_bytes: bytes, certified_sha: str, x_out: Path = OUT) -> dict:
    """AT TC11's LANDING [LX-X5.6; LX-C.6]: called by `scripts/tc11x_land.py --tc11-land` with the bytes
    of TC11's forward ledger it read as a TC11-INVENTORY record at the sha TC11's PROGRESS certifies.
    Asserts that sha (FWD-LAND-SHA), verifies the chain with forward_log's own functions
    (FWD-TWIN-CHAIN), runs F-FWD-TWIN's comparator against X's ledger, and returns TC11's base and
    9/12 listing beside X's three books.  Opens only X's own ledger."""
    out: list[str] = []
    if sha_bytes(tc11_bytes) != str(certified_sha):
        return {"findings": [f"FWD-LAND-SHA: TC11's ledger bytes hash to {sha_bytes(tc11_bytes)[:12]}…, "
                             f"not the certified {str(certified_sha)[:12]}…"], "beside": [],
                "tc11": {}, "x": {}}
    try:
        theirs = parse_jsonl(tc11_bytes)
    except ValueError as e:
        return {"findings": [f"FWD-TWIN-CHAIN: TC11's ledger does not parse ({e})"], "beside": [],
                "tc11": {}, "x": {}}
    v = verify_lines(theirs)
    if not v["ok"]:
        out.append(f"FWD-TWIN-CHAIN: TC11's ledger chain breaks at line {v['first_bad_line']}: "
                   f"{v['reason']}")
    ours = FL.read_lines(Path(x_out) / LEDGER)
    f, beside = twin_findings(ours, theirs)
    return {"findings": out + f, "beside": beside, "tc11": book_listing(theirs), "x": book_listing(ours),
            "tc11_chain": v}


# ═══════════════════════════════════════════════════════════════ MAIN
def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    od = next((a.split("=", 1)[1] for a in args if a.startswith("--out-dir=")), None)
    print(f"as_of_last_closed_4h: {PIN_ISO}")
    for ln in READINGS:
        print(ln)
    if "--refresh" in args:
        out = _guard_out(Path(od) if od else OUT)
        info = refresh(out)
        write_report(out)
    else:
        R = build(Path(od) if od else OUT)
        info = R["refresh"]
    b = info["body"]["books"]
    print(f"refresh at {iso(info['pin_ms'])}: rows appended "
          + ", ".join(f"{k} {info['rows_appended'][k]}" for k in BOOK_ORDER)
          + " · appended per book " + ", ".join(f"{k} {b[k]['n_appended']}" for k in BOOK_ORDER)
          + " · OPEN " + ", ".join(f"{k} {b[k]['n_open']}" for k in BOOK_ORDER)
          + f" · n_reride_differs {info['body']['n_reride_differs']}"
          + (" · (same pin: nothing appended)" if info["same_pin"] else ""))
    return 0


__all__ = ["build", "refresh", "freeze_spec", "open_books", "write_report", "spec_doc", "ride_at",
           "reride_gated", "post_filter", "refuses", "chain_findings", "ledger_state",
           "twin_findings", "tc11_land", "verify_lines", "READINGS", "OUT", "ROW_FIELDS", "BOOK_ORDER"]


if __name__ == "__main__":
    raise SystemExit(main())
