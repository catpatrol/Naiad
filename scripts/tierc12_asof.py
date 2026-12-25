#!/usr/bin/env python
"""TIER-C12 · THE AS-OF LAW [LEANS L-0.28; ruling O-14; CANON-38] — one implementation for every
cross-lens join in the tier.

"Q9 ratify the executor's readings of L-W.4 / L-W.1." (contract :16).  VISIBILITY, read as <=:
a quantity of lens L — a bar's values, an indicator at that bar, a value-area row stamped at that
bar — is visible at an instant tau iff that bar's CLOSE <= tau.

    asof_index(closes_ms, tau)          numpy.searchsorted(closes_ms, tau, side="right") - 1
                                        the index of the LAST bar closed at or before tau;
                                        -1 (nothing visible) before the first close; a bar closing
                                        EXACTLY at tau is visible; a bar still forming is never read.
                                        `closes_ms` = the bars' CLOSE instants in ms, ASCENDING (one
                                        asset, one lens — a filed `close_ms` column, or closes_of()).
                                        `tau` = one instant or an array of instants (ms); the result
                                        has tau's shape.
    closes_of(open_ms, lens)            the CLOSE instants of a tape handed as its bars' OPEN
                                        instants: open_ms + E.TP.LENS_MS[lens] (the lineage's own
                                        step table, read by object; an unknown lens HALTs).
    asof_index_open(open_ms, lens, tau) THE OPEN-OF-BAR FORM: asof_index(closes_of(open_ms, lens), tau)
                                        — for a tape as the loaders return it (`open_time`).

tau is the instant the owning reading names (an entry bar's close, a 5m close, a 4h bar's open).
The result indexes the array handed in: the caller reads row k of the SAME tape or table, and
treats -1 as "no bar is visible" (never as a position counted from the end).

It is a MIRROR of `tierc10_census.asof_index` (scripts/tierc10_census.py), which a decision module
may not import (L-0.22: the range machine's module).  It is NOT the lineage's exec-open law
(`engine.htf.map_htf_to_exec`: a higher-lens close <= the exec bar's OPEN), which stays as it is
inside the v6 ride and is used for no new TC12 join.

A PURE module: it imports the env shim (for the step table) and numpy, opens no file and holds no
state.  Proven by F-ASOF [a], [b], [c] in scripts/tierc12_tables_fixtures.py: against a
from-scratch linear scan on seeded instants of every (home asset, lens) tape; at ties with a
higher-lens close; and on full tapes against tapes cut at tau.
"""
from __future__ import annotations

import tierc12_env as E               # FIRST: the shim arms the process before any other import

import numpy as np


def halt(tag: str, msg: str):
    raise SystemExit(f"HALT {tag}: {msg}")


def asof_index(closes_ms, tau):
    """The index of the last bar whose CLOSE is at or before `tau`; -1 when none is."""
    return np.searchsorted(closes_ms, np.asarray(tau, dtype=np.int64), side="right") - 1


def closes_of(open_ms, lens: str):
    """The close instants (ms, int64) of a tape handed as its bars' open instants."""
    if lens not in E.TP.LENS_MS:
        halt("ASOF-LENS", f"unknown lens {lens!r}; one of {list(E.TP.LENS_MS)} [L-0.28]")
    closes_ms = np.asarray(open_ms, dtype=np.int64) + E.TP.LENS_MS[lens]
    return closes_ms


def asof_index_open(open_ms, lens: str, tau):
    """The open-of-bar form: `asof_index` on a tape handed as its bars' open instants."""
    return asof_index(closes_of(open_ms, lens), tau)
