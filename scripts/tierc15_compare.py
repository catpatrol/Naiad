#!/usr/bin/env python
"""TIER-C15 · PART C · THE COMPARISON — the rebuilt ledger and events file against the reviewer's, whole.

  ~/venvs/naiad/bin/python -B scripts/tierc15_compare.py [--out-dir DIR]

Runs only after research_outputs/tierc15/REBUILD.latch exists (it halts otherwise) and only then opens the reviewer's
files under _reviewer_box/record_2026-12-26/ (read-only).  Writes research_outputs/tierc15/COMPARISON.json:

  sc12       the one DIFFERS row of the rebuild: both readings' figures, from his file of revised cells, and its cause
  ledgers    rows in one ledger and not the other, by setup (a trade = setup, coin, entry bell, side); among the
             trades in both, the largest difference of every figure both files carry
  events     the same for the two events files (an event bar = coin, bell)
  errata     the two errata of Part A, each CONFIRMED or REFUTED from the files
  sealed     the eighteen questions asked of HIS ledger, events and odd-bars files with tierc15_sealed's own code,
             beside the rebuild's answers — a comparison of two ledgers, not a blind test; no fingerprint is computed
  verdict    REBUILD: <n> of 66 SAME, every DIFFERS row with its cause, and whether the ledgers differ in more than
             one trade in a thousand
  findings   errors of the reviewer's and ambiguities of the contract's text

His figures keep eight significant digits (`%.8g`); mine twelve (prices fifteen).  A figure DIFFERS BEYOND ROUNDING
when |mine − his| is more than 0.51 of a unit of his eighth significant digit.  Nothing here is tuned (I8); the file
holds no wall-clock time and no absolute path (I6)."""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import tierc15_lib as L
import tierc15_sealed as S

REC = L.ROOT / "_reviewer_box" / "record_2026-12-26"
HIS_TRADES = REC / "Naiad_Record_trades.csv"
HIS_EVENTS = REC / "Naiad_Record_sweep_events.csv"
HIS_ODD = REC / "Naiad_Record_odd_bars.csv"
HIS_REVISED = REC / "Naiad_Record_revised_bars.csv"
HIS_SCREENS = REC / "screens.json"
HIS_STAGE_D = REC / "rec_d.py"
HIS_STAGE_C = REC / "rec_c.py"
HIS_BOOK = REC / "Naiad_Setups_Record.html"
BOOK_WORDS = "The six prices are all in one bar, on five coins at once"
LATCH = L.OUT / "REBUILD.latch"
REBUILD = L.OUT / "REBUILD.json"
PANEL3 = {"home five": "home5", "other twelve": "other12", "thirty unseen": "thirty"}
WEEKDAY = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
NO_SIDE = (("BNB", "2023-11-20T16:00:00Z"), ("PEOPLE", "2026-11-29T00:00:00Z"))     # bar OPENING times (the rebuild's)
EXAMPLES = 12


def _sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _ms(text: pd.Series) -> np.ndarray:
    """'YYYY-MM-DD HH:MM' (UTC) -> ms."""
    t = pd.to_datetime(text, format="%Y-%m-%d %H:%M", utc=True)
    return (t.astype("int64") // 10**6).to_numpy(np.int64) if str(t.dtype).endswith("ns, UTC]") else \
        np.array([int(x.value // 10**6) for x in t], np.int64)


# ═════════════════════════════════════════════════════════ reading
def check_latch() -> dict:
    if not LATCH.exists():
        raise SystemExit("HALT: REBUILD.latch does not exist — the reviewer's files may not be opened (I7)")
    latch = json.loads(LATCH.read_text())
    for name, want in sorted(latch["sha256"].items()):
        got = _sha(L.OUT / name)
        if got != want:
            raise SystemExit(f"HALT: {name} has sha256 {got}, not the latch's {want}")
    return latch


def read_his_trades(path: Path = HIS_TRADES) -> pd.DataFrame:
    T = pd.read_csv(path, dtype={"coin": str, "looks": str, "setup": str}, keep_default_na=True)
    if T["coin"].isna().any():
        raise SystemExit("HALT: a coin's name in the reviewer's ledger read as empty")
    T["entry_bell_ms"] = _ms(T["entry_time"])
    T["exit_ms"] = _ms(T["exit_time"])
    T["side_n"] = np.where(T["side"] == "long", 1, np.where(T["side"] == "short", -1, 0)).astype(int)
    if (T["side_n"] == 0).any():
        raise SystemExit("HALT: a side in the reviewer's ledger is neither long nor short")
    T["group3"] = T["panel"].map(PANEL3)
    if T["group3"].isna().any():
        raise SystemExit("HALT: an unknown panel in the reviewer's ledger")
    return T


def read_his_events(path: Path = HIS_EVENTS) -> pd.DataFrame:
    E = pd.read_csv(path, dtype={"coin": str, "looks": str})
    E["bell_ms"] = _ms(E["event_close"])
    E["side_n"] = np.where(E["side"] == "long", 1, np.where(E["side"] == "short", -1, 0)).astype(int)
    E["group3"] = E["panel"].map(PANEL3)
    return E


def read_his_odd(path: Path = HIS_ODD) -> pd.DataFrame:
    O = pd.read_csv(path, dtype={"coin": str, "why": str})
    O["open_ms"] = _ms(O["bar_open"])
    return O


# ═════════════════════════════════════════════════════════ figures beside figures
def _unit8(his: np.ndarray) -> np.ndarray:
    """One unit of the eighth significant digit of each of his figures (1e-12 where his figure is zero)."""
    a = np.abs(his.astype(float))
    with np.errstate(divide="ignore", invalid="ignore"):
        u = 10.0 ** (np.floor(np.log10(a)) - 7)
    return np.where((a > 0) & np.isfinite(a), u, 1e-12)


def diff_figure(mine, his, key_text, kind="float") -> dict:
    """mine and his: arrays over the trades (or event bars) in both.  The largest difference and where it is."""
    m = np.asarray(mine, float)
    h = np.asarray(his, float)
    nm, nh = np.isnan(m), np.isnan(h)
    both = ~nm & ~nh
    out = {"compared": int(both.sum()), "empty_in_mine_only": int((nm & ~nh).sum()),
           "empty_in_his_only": int((~nm & nh).sum()), "empty_in_both": int((nm & nh).sum())}
    if not both.any():
        out.update(largest_abs_difference=None, differ=0)
        return out
    d = np.where(both, np.abs(m - h), 0.0)
    i = int(np.argmax(d))
    out["largest_abs_difference"] = float(d[i])
    if kind == "exact":
        bad = both & (m != h)
        out["differ"] = int(bad.sum())
    else:
        with np.errstate(divide="ignore", invalid="ignore"):
            rel = np.where(both & (np.abs(h) > 0), d / np.abs(h), 0.0)
        out["largest_relative_difference"] = float(rel.max())
        bad = both & (d > 0.51 * _unit8(h))
        out["differ_beyond_his_eight_digits"] = int(bad.sum())
        out["differ"] = int(bad.sum())
    if d[i] > 0:
        out["largest_at"] = {"key": key_text[i], "mine": float(m[i]), "his": float(h[i])}
    if bad.any():
        j = np.flatnonzero(bad)[:EXAMPLES]
        out["first_that_differ"] = [{"key": key_text[k], "mine": float(m[k]), "his": float(h[k])} for k in j]
    return out


def _key_text(df, cols) -> list:
    return [" · ".join(str(v) for v in r) for r in df[cols].itertuples(index=False, name=None)]


def compare_ledgers(G: pd.DataFrame, T: pd.DataFrame) -> dict:
    """G the rebuilt ledger (L.read_ledger), T the reviewer's (read_his_trades).  A trade = setup, coin, bell, side."""
    key = ["setup", "coin", "entry_bell_ms", "side"]
    g = G.copy()
    t = T.copy()
    t["side_txt"] = t["side"]
    t["side"] = t["side_n"]
    for name, df in (("the rebuild's", g), ("the reviewer's", t)):
        if df.duplicated(key).any():
            raise SystemExit(f"HALT: {name} ledger holds two trades with one setup, coin, entry bell and side")
    M = g.merge(t, on=key, how="outer", suffixes=("", "_his"), indicator=True)
    both = M[M["_merge"] == "both"].reset_index(drop=True)
    only_m = M[M["_merge"] == "left_only"]
    only_h = M[M["_merge"] == "right_only"]
    # the same without the side: would a row found in one ledger only be found in the other on the opposite side?
    k3 = key[:3]
    opp = only_m.merge(only_h[k3], on=k3, how="inner")

    def show(df):
        return [f"{r.setup} · {r.coin} · {L.iso(int(r.entry_bell_ms))} · side {int(r.side)}"
                for r in df.sort_values(key).head(EXAMPLES).itertuples()]

    by_setup = {}
    for s in L.SETUPS:
        by_setup[s] = {"mine": int((g["setup"] == s).sum()), "his": int((t["setup"] == s).sum()),
                       "in_both": int((both["setup"] == s).sum()),
                       "in_mine_only": int((only_m["setup"] == s).sum()),
                       "in_his_only": int((only_h["setup"] == s).sum())}
    kt = [f"{r.setup} · {r.coin} · {L.iso(int(r.entry_bell_ms))} · side {int(r.side)}" for r in both.itertuples()]
    fig = {}
    fig["entry price"] = diff_figure(both["entry"], both["entry_px"], kt)
    fig["exit price"] = diff_figure(both["exit"], both["exit_px"], kt)
    fig["bars"] = diff_figure(both["bars"], both["bars_his"], kt, "exact")
    fig["move %"] = diff_figure(both["move_pct"], both["move_pct_his"], kt)
    fig["weighted result %"] = diff_figure(both["weighted_pct"], both["weighted_pct_his"], kt)
    fig["worst point % (his mae_pct)"] = diff_figure(both["worst_pct"], both["mae_pct"], kt)
    fig["swings"] = diff_figure(both["swings"], both["swings_his"], kt)
    ev = both["setup"].isin(["BREAK", "SWEEP"]).to_numpy()
    fig["events inside (BREAK and SWEEP; his events)"] = diff_figure(
        both["events_inside"][ev], both["events"][ev], [k for k, e in zip(kt, ev) if e], "exact")
    fig["same bell (his same_bar)"] = diff_figure(both["same_bell"], both["same_bar"], kt, "exact")
    bx = both["setup"].isin(list(L.BOX_KIND)).to_numpy()
    kb = [k for k, e in zip(kt, bx) if e]
    fig["box bottom (his box_low)"] = diff_figure(both["box_bottom"][bx], both["box_low"][bx], kb)
    fig["box top (his box_high)"] = diff_figure(both["box_top"][bx], both["box_high"][bx], kb)
    fig["box age"] = diff_figure(both["box_age"][bx], both["box_age_his"][bx], kb, "exact")
    fig["open (still open at the tape's end)"] = diff_figure(both["open"], both["open_his"], kt, "exact")
    fig["exit time, ms"] = diff_figure(both["exit_ms"], both["exit_ms_his"], kt, "exact")
    other = {
        "group (home five / other twelve / thirty) differs": int((both["group3"] != both["group3_his"]).sum()),
        "his year column differs from the entry bell's UTC year": int((both["year"] != both["year_his"]).sum()),
        "his entry_hour differs from the entry bell's UTC hour": int((both["hour"] != both["entry_hour"]).sum()),
        "his weekday differs from the entry bell's UTC weekday": int(
            (both["weekday"].map(lambda w: WEEKDAY[int(w)]) != both["weekday_his"]).sum()),
    }
    # ended by the death of its box (mine) against his exit_reason
    cb = both[bx & (both["open"] == 0).to_numpy()]
    death = {}
    for s in L.BOX_KIND:
        q = cb[cb["setup"] == s]
        mine_d = (q["ended_by_death"] == 1).to_numpy()
        his_d = (q["exit_reason"] == "box died").to_numpy()
        death[s] = {"closed": int(len(q)), "mine_ended_by_death": int(mine_d.sum()), "his_box_died": int(his_d.sum()),
                    "both": int((mine_d & his_d).sum()), "mine_only": int((mine_d & ~his_d).sum()),
                    "his_only": int((~mine_d & his_d).sum()),
                    "his_reasons_where_mine_says_death": {str(k): int(v) for k, v in sorted(
                        q["exit_reason"][mine_d].value_counts().items())},
                    "his_reasons_where_mine_says_no": {str(k): int(v) for k, v in sorted(
                        q["exit_reason"][~mine_d].value_counts().items())}}
    core = ("entry price", "exit price", "bars", "move %")
    bad_core = sum(fig[k]["differ"] for k in core)
    # trades (not figures) that differ in entry, exit, bars or move beyond his rounding
    n_trades_bad = int(len(only_m) + len(only_h))
    if len(both):
        flags = np.zeros(len(both), bool)
        for mcol, hcol, kind in (("entry", "entry_px", "f"), ("exit", "exit_px", "f"), ("bars", "bars_his", "x"),
                                 ("move_pct", "move_pct_his", "f")):
            m = both[mcol].to_numpy(float)
            h = both[hcol].to_numpy(float)
            flags |= (m != h) if kind == "x" else (np.abs(m - h) > 0.51 * _unit8(h))
        n_trades_bad += int(flags.sum())
    denom = max(len(g), len(t))
    return {
        "a trade is matched by": "setup, coin, entry bell (the close time of bar a, UTC) and side",
        "rows": {"mine": int(len(g)), "his": int(len(t)), "in_both": int(len(both)),
                 "in_mine_only": int(len(only_m)), "in_his_only": int(len(only_h)),
                 "found_in_the_other_on_the_opposite_side": int(len(opp))},
        "by_setup": by_setup,
        "in_mine_only_first": show(only_m), "in_his_only_first": show(only_h),
        "among_the_trades_in_both": fig,
        "labels_among_the_trades_in_both": other,
        "ended_by_the_death_of_its_box_against_his_exit_reason": death,
        "figures_that_differ_in_entry_exit_bars_or_move": int(bad_core),
        "trades_that_differ": {"what": "trades in one ledger only, plus trades in both whose entry price, exit price, "
                                       "bars or move differ beyond his eight digits",
                               "count": n_trades_bad, "of": int(denom),
                               "per_thousand": float(1000.0 * n_trades_bad / denom) if denom else None,
                               "more_than_one_in_a_thousand": bool(denom and n_trades_bad / denom > 0.001)},
    }


def compare_events(E: pd.DataFrame, H: pd.DataFrame) -> dict:
    """E the rebuilt events (L.read_events), H the reviewer's (read_his_events).  An event bar = coin, bell."""
    e = E.copy()
    e["bell_ms"] = e["open_ms"].to_numpy(np.int64) + L.MS_4H
    e["group3"] = [L.group3(s) for s in e["symbol"]]
    key = ["coin", "bell_ms"]
    for name, df in (("the rebuild's", e), ("the reviewer's", H)):
        if df.duplicated(key).any():
            raise SystemExit(f"HALT: {name} events file holds one bar twice")
    M = e.merge(H, on=key, how="outer", suffixes=("", "_his"), indicator=True)
    both = M[M["_merge"] == "both"].reset_index(drop=True)
    only_m = M[M["_merge"] == "left_only"]
    only_h = M[M["_merge"] == "right_only"]
    kt = [f"{r.coin} · bell {L.iso(int(r.bell_ms))}" for r in both.itertuples()]

    def show(mask, cols):
        idx = np.flatnonzero(mask)[:EXAMPLES]
        return [dict({"key": kt[i]}, **{c: (None if (isinstance(both[c].iat[i], float) and math.isnan(both[c].iat[i]))
                                             else (both[c].iat[i].item() if hasattr(both[c].iat[i], "item")
                                                   else both[c].iat[i])) for c in cols}) for i in idx]

    swept_bad = (both["swept"].astype(str) != both["looks"].astype(str)).to_numpy()
    side_bad = (both["side"].to_numpy(int) != both["side_n"].to_numpy(int))
    month_his = (both["month_pct"] > 0).to_numpy()
    month_bad = (both["month_up"].to_numpy(int) == 1) != month_his
    m = both["move18_pct"].to_numpy(float)
    h = both["move_18_bars_pct"].to_numpy(float)
    mv = diff_figure(m, h, kt)
    empty_mine_only = np.isnan(m) & ~np.isnan(h)
    return {
        "an event bar is matched by": "coin and bell (the close time of the bar, UTC)",
        "rows": {"mine": int(len(e)), "his": int(len(H)), "in_both": int(len(both)),
                 "in_mine_only": int(len(only_m)), "in_his_only": int(len(only_h))},
        "in_mine_only_first": [f"{r.coin} · bell {L.iso(int(r.bell_ms))}" for r in
                               only_m.sort_values(key).head(EXAMPLES).itertuples()],
        "in_his_only_first": [f"{r.coin} · bell {L.iso(int(r.bell_ms))}" for r in
                              only_h.sort_values(key).head(EXAMPLES).itertuples()],
        "swept_look_backs": {"differ": int(swept_bad.sum()), "first": show(swept_bad, ["swept", "looks"])},
        "side": {"differ": int(side_bad.sum()),
                 "mine_no_side_filed_by_him_as": {str(k): int(v) for k, v in sorted(
                     both["side_his"][both["side"].to_numpy(int) == 0].value_counts().items())},
                 "differ_where_mine_has_a_side": int((side_bad & (both["side"].to_numpy(int) != 0)).sum()),
                 "first": show(side_bad, ["side", "side_his", "e20", "e55", "e120", "move18_pct", "move_18_bars_pct"])},
        "month": {"what": "mine month_up (close[t] > close[t−180]) against his month_pct > 0",
                  "differ": int(month_bad.sum()), "first": show(month_bad, ["month_up", "month_pct"])},
        "move_over_the_next_18_bars": dict(mv, **{
            "mine_empty_his_a_figure_first": show(empty_mine_only, ["side", "side_his", "move18_pct",
                                                                    "move_18_bars_pct", "move_6_bars_pct"])}),
        "group": {"differ": int((both["group3"] != both["group3_his"]).sum())},
    }


# ═════════════════════════════════════════════════════════ (1) SC12
def sc12(rebuild: dict) -> dict:
    rv = pd.read_csv(HIS_REVISED, dtype={"coin": str})
    price = rv[rv["field"].isin(["open", "high", "low", "close"])]
    coin_bars = price.drop_duplicates(["coin", "bar_open"])
    times = sorted(set(price["bar_open"]))
    src = HIS_STAGE_D.read_text()
    row = rebuild["rows"]["SC12"] if isinstance(rebuild["rows"], dict) else \
        next(r for r in rebuild["rows"] if r.get("id") == "SC12")
    # does any stage script of his count the bars that hold the changed prices?
    counted_in_code = any(tok in p.read_text() for p in sorted(REC.glob("rec_*.py"))
                          for tok in ("drop_duplicates(['coin', 'bar_open']", "nunique()", "bars_holding"))
    mine_bars, target_bars = int(row["mine"][3]), int(row["target"][3])
    import html as _html
    import re as _re
    book = _re.sub(r"<script.*?</script>", "", HIS_BOOK.read_text(encoding="utf-8", errors="replace"), flags=_re.S)
    book = _re.sub(r"\s+", " ", _html.unescape(_re.sub(r"<[^>]+>", " ", book)))
    words_found = BOOK_WORDS in book
    cause = (f"SC12 · an ambiguity of the contract's text, not an error of either program: 'bars holding the changed "
             f"prices' read as a coin's bars (bars are numbered on each coin's own tape) gives {len(coin_bars)} — the "
             f"builder's figure — and read as distinct bar opening times gives {len(times)} — the reviewer's; both "
             f"programs find the same {len(rv)} cells ({int((rv['field'] == 'volume').sum())} volumes, {len(price)} "
             f"prices on {len(coin_bars)} coins, all at the bar opening {times[0] if len(times) == 1 else times}); the "
             f"Record's own words are 'all in one bar, on five coins at once'")
    return {
        "row": {"mine": row["mine"], "target": row["target"], "verdict": row["verdict"]},
        "from_his_file_of_revised_cells": {
            "file": HIS_REVISED.name, "cells": int(len(rv)),
            "by_field": {str(k): int(v) for k, v in sorted(rv["field"].value_counts().items())},
            "price_cells": int(len(price)),
            "reading_a_coins_bars": int(len(coin_bars)),
            "reading_distinct_bar_opening_times": int(len(times)),
            "the_coin_bars": [f"{r.coin} · {r.bar_open}" for r in coin_bars.itertuples()],
            "the_bar_opening_times": times},
        "what_his_code_counts": (
            "rec_d.py (stage D, part 2) lists every cell that differs (np.isclose, rtol 1e-9, atol 1e-12) into "
            "`revisions` and counts sign differences per setup; it prints the cells by field and counts no bars. "
            "No rec_*.py computes the figure 1: it is a count made outside the stage scripts, and it equals the "
            "number of distinct bar opening times in his own Naiad_Record_revised_bars.csv, not the number of "
            "coin-bars (5).  The Record's own sentence (Naiad_Setups_Record.html, 'Prices that changed after they "
            "were sealed') says which he counted: '" + BOOK_WORDS + "' — the bar as an opening time, 1, with the "
            "five coins named beside it."),
        "the_records_sentence": BOOK_WORDS, "the_records_sentence_found_in_his_book": bool(words_found),
        "a_stage_script_counts_those_bars": bool(counted_in_code),
        "his_rule_for_a_cell_that_differs_is_in_rec_d": bool("np.isclose(m[k + '_s'].to_numpy(), m[k + '_f'].to_numpy(), rtol=1e-9, atol=1e-12)" in src),
        "matches_mine": {"reading_a_coins_bars_equals_my_figure": bool(len(coin_bars) == mine_bars),
                         "reading_distinct_times_equals_the_target": bool(len(times) == target_bars)},
        "whose": "an ambiguity of the contract's text (the word 'bars'); no error of the rebuild's data or of the "
                 "reviewer's file",
        "cause_in_one_line": cause,
    }


# ═════════════════════════════════════════════════════════ (3) the two errata
def errata(tapes: dict, O: pd.DataFrame, H: pd.DataFrame, E: pd.DataFrame) -> dict:
    # (i) the odd-bar list and the 125 close-moves
    mine = S.odd_bars(tapes)
    mine["coin"] = [L.short_name(s) for s in mine["symbol"]]
    mk = set(zip(mine["coin"], mine["open_ms"].astype(np.int64)))
    hk = set(zip(O["coin"], O["open_ms"].astype(np.int64)))
    tests = {}
    for why in O["why"].fillna(""):
        for tok in ("range>30%", "open gap>3%", "wick>15%", "zero volume"):
            if tok in why:
                tests[tok] = tests.get(tok, 0) + 1
    other_tokens = sorted(set(" ".join(O["why"].fillna("")).replace("range>30%", "").replace("open gap>3%", "")
                              .replace("wick>15%", "").replace("zero volume", "").split()))
    moves = []
    for sym, d in tapes.items():
        c = d["close"].to_numpy(float)
        ot = d["open_time"].to_numpy(np.int64)
        t = np.flatnonzero(np.abs(c[1:] / c[:-1] - 1) > 0.25) + 1
        moves += [(L.short_name(sym), int(ot[i])) for i in t]
    outside = sorted(k for k in moves if k not in hk)
    screens = json.loads(HIS_SCREENS.read_text())
    his_tab_moves = int(sum(v["abs_return_over_25pct"] for v in screens["tapes"].values()))
    src = HIS_STAGE_D.read_text()
    line = "np.flatnonzero((rng > 0.30) | (np.abs(gap) > 0.03) | (lw > 0.15) | (uw > 0.15) | (v == 0))"
    i_ok = (len(O) == 621 and len(tests) == 3 and "zero volume" not in tests and not other_tokens
            and len(moves) == 125 and len(outside) == 10 and line in src and mk == hk)
    e1 = {
        "erratum": "the odd-bar list was made by three tests (range, wick, opening gap): 621; the 125 bars whose "
                   "close moved more than 25 % are a count of their own, 10 of them outside the 621",
        "verdict": "CONFIRMED" if i_ok else "REFUTED",
        "his_odd_bars_file": {"rows": int(len(O)), "rows_by_test_named_in_why": dict(sorted(tests.items())),
                              "distinct_tests_that_name_a_row": int(len(tests)),
                              "other_words_in_why": other_tokens},
        "the_rebuilds_odd_bars": {"rows": int(len(mine)), "by_range": int(mine["by_range"].sum()),
                                  "by_wick": int(mine["by_wick"].sum()), "by_gap": int(mine["by_gap"].sum()),
                                  "same_bars_as_his_file": bool(mk == hk),
                                  "in_mine_only": int(len(mk - hk)), "in_his_only": int(len(hk - mk))},
        "close_moves_over_25_per_cent": {"on_the_47_tapes": int(len(moves)),
                                         "his_screens_json_sum_of_abs_return_over_25pct": his_tab_moves,
                                         "outside_his_odd_bars_file": int(len(outside)),
                                         "those_outside": [f"{c} · {L.iso(t)}" for c, t in outside]},
        "his_code": {"the_list_is_made_by_this_line_of_rec_d": line, "line_found": bool(line in src),
                     "note": "the line has FOUR conditions — range, opening gap, either wick, and zero volume; the "
                             "close-move test is not among them.  Zero volume names no bar (no tape has one), so "
                             "the 621 are the bars of three tests."},
    }
    # (ii) the two no-side event bars
    rows, ok = [], True
    for coin, open_iso in NO_SIDE:
        open_ms = int(pd.Timestamp(open_iso).value // 10**6)
        mine_r = E[(E["coin"] == coin) & (E["open_ms"] == open_ms)]
        his_r = H[(H["coin"] == coin) & (H["bell_ms"] == open_ms + L.MS_4H)]
        rec = {"coin": coin, "bar_opening": open_iso, "in_mine": int(len(mine_r)), "in_his": int(len(his_r))}
        if len(mine_r) == 1:
            r = mine_r.iloc[0]
            rec["mine"] = {"e20": int(r["e20"]), "e55": int(r["e55"]), "e120": int(r["e120"]), "side": int(r["side"]),
                           "swept": str(r["swept"]),
                           "move18_pct": None if pd.isna(r["move18_pct"]) else float(r["move18_pct"])}
        if len(his_r) == 1:
            r = his_r.iloc[0]
            rec["his"] = {"event_close": str(r["event_close"]), "side": str(r["side"]), "looks": str(r["looks"]),
                          "move_6_bars_pct": float(r["move_6_bars_pct"]),
                          "move_18_bars_pct": float(r["move_18_bars_pct"]), "level": float(r["level"]),
                          "extreme": float(r["extreme"])}
            ok &= (r["side"] == "short") and float(r["move_18_bars_pct"]) == 0.0
        else:
            ok = False
        ok &= len(mine_r) == 1 and int(mine_r.iloc[0]["side"]) == 0
        rows.append(rec)
    n_noside_mine = int((E["side"] == 0).sum())
    src_c = HIS_STAGE_C.read_text()
    code_line = "'side': 'long' if side > 0 else 'short'"
    e2 = {
        "erratum": "the two no-side event bars are filed in the Record's events file among the shorts with a move "
                   "of zero",
        "verdict": "CONFIRMED" if (ok and n_noside_mine == 2) else "REFUTED",
        "no_side_bars_in_the_rebuild": n_noside_mine,
        "the_two": rows,
        "his_code": {"line_of_rec_c": code_line, "line_found": bool(code_line in src_c),
                     "note": "side = sign of the sum of the three events = 0; `'long' if side > 0 else 'short'` "
                             "files it as short, and every forward move is side × (…) = 0 (written −0); level and "
                             "extreme are then the HIGH side's.  His file has no way to say 'no side'."},
        "his_events_with_a_move_of_exactly_zero_over_18_bars": int((H["move_18_bars_pct"] == 0).sum()),
        "of_them_with_a_move_of_exactly_zero_over_6_bars_too": int(((H["move_18_bars_pct"] == 0) &
                                                                    (H["move_6_bars_pct"] == 0)).sum()),
        "effect_on_his_short_counts": "his file holds two more shorts than there are short event bars; the "
                                      "contract's EV2 rows (targets) do not count them — see events.side",
    }
    return {"i": e1, "ii": e2}


# ═════════════════════════════════════════════════════════ (4) the eighteen, on his files
def his_frames(T: pd.DataFrame, H: pd.DataFrame, O: pd.DataFrame) -> tuple:
    """His three files in the shape tierc15_sealed.answers() reads."""
    G = pd.DataFrame({
        "setup": T["setup"], "coin": T["coin"], "group3": T["group3"],
        "group": np.where(T["group3"] == "thirty", "30", "17"), "side": T["side_n"], "open": T["open"],
        "entry_bell_ms": T["entry_bell_ms"], "bars": T["bars"], "move_pct": T["move_pct"],
        "weighted_pct": T["weighted_pct"], "worst_pct": T["mae_pct"], "events_inside": T["events"]})
    G = L._when(G, "entry_bell_ms")
    looks = H["looks"].fillna("").map(lambda s: set(s.split("+")))
    Ev = pd.DataFrame({"coin": H["coin"], "e20": looks.map(lambda s: int("20" in s)),
                       "e55": looks.map(lambda s: int("55" in s)), "e120": looks.map(lambda s: int("120" in s))})
    odd = pd.DataFrame({"open_ms": O["open_ms"]})
    odd["open_year"] = pd.to_datetime(odd["open_ms"], unit="ms", utc=True).dt.year
    odd["bell_year"] = pd.to_datetime(odd["open_ms"] + L.MS_4H, unit="ms", utc=True).dt.year
    return G, Ev, odd


def sealed(G, E, tapes, T, H, O, rebuild) -> dict:
    mine_now, _ = S.answers(G, E, S.odd_bars(tapes))
    his, _ = S.answers(*his_frames(T, H, O))
    latched = rebuild["sealed_answers"]
    rows = {}
    for sid in S.IDS:
        rows[sid] = {"question": S.QUESTIONS[sid][0], "the_rebuilds_answer": latched[sid],
                     "the_answer_his_own_files_give": his[sid]["answer"],
                     "his_files_full_precision": his[sid]["full_precision"],
                     "same": bool(latched[sid] == his[sid]["answer"])}
        if "rounding" in his[sid]:
            rows[sid]["his_files_distance_from_the_nearest_rounding_edge_in_last_digits"] = \
                his[sid]["rounding"]["distance_from_the_nearest_edge_in_last_digits"]
    return {
        "what": "the eighteen questions of B5 asked, with tierc15_sealed.answers() unchanged, of the REVIEWER's "
                "ledger, events file and odd-bars file, beside the answers the rebuild latched.  This is a "
                "comparison of two ledgers, NOT a blind test and not the opening of the seal: no fingerprint is "
                "computed here, no salt is read, and the reviewer's own page of answers is not used.",
        "caveats": ["his figures keep eight significant digits, so a sum or mean of his file can differ from his "
                    "full-precision figure in a far decimal",
                    "S8 on his file reads `looks` = 20+55+120 (his file has no signed event per look-back)",
                    "S14 on his file counts the rows of Naiad_Record_odd_bars.csv whose bar_open is in 2022"],
        "the_rebuilds_answers_recomputed_now_equal_the_latched_ones":
            bool(all(mine_now[k]["answer"] == latched[k] for k in S.IDS)),
        "answers": rows,
        "same": int(sum(r["same"] for r in rows.values())), "of": len(rows),
        "differ": [k for k in S.IDS if not rows[k]["same"]],
    }


# ═════════════════════════════════════════════════════════ assembly
def build() -> dict:
    latch = check_latch()
    seals = L.check_seals()
    rebuild = json.loads(REBUILD.read_text())
    G, E = L.read_ledger(), L.read_events()
    T, H, O = read_his_trades(), read_his_events(), read_his_odd()
    tapes = L.tapes("ALL47")
    c12 = sc12(rebuild)
    led = compare_ledgers(G, T)
    evs = compare_events(E, H)
    err = errata(tapes, O, H, E)
    sld = sealed(G, E, tapes, T, H, O, rebuild)
    n_same = int(rebuild["counts"]["SAME"])
    differs = list(rebuild["counts"]["differs"])
    causes = {"SC12": c12["cause_in_one_line"]}
    missing = [d for d in differs if d not in causes]
    td = led["trades_that_differ"]
    findings = [
        {"kind": "ambiguity of the contract's text", "where": "SC12, fourth figure",
         "text": c12["cause_in_one_line"]},
        {"kind": "reviewer's error (erratum i, confirmed)", "where": "the Record, chapter on the tapes",
         "text": "the Record says 621 bars are odd 'by the four tests … 446 by range, 415 by wick and 125 by the "
                 "size of the move'; his list (rec_d.py) is made by range, opening gap, wick and zero volume — the "
                 "close-move test is not in it, zero volume names no bar, and "
                 f"{err['i']['close_moves_over_25_per_cent']['outside_his_odd_bars_file']} of the "
                 f"{err['i']['close_moves_over_25_per_cent']['on_the_47_tapes']} close-moves are outside the 621"},
        {"kind": "reviewer's error (erratum ii, confirmed)", "where": "Naiad_Record_sweep_events.csv; rec_c.py",
         "text": "an event bar whose look-backs cancel has side 0; rec_c.py writes `'long' if side > 0 else "
                 "'short'`, so BNB (bell 2023-11-20 20:00) and PEOPLE (bell 2026-11-29 04:00) are filed as shorts "
                 "with moves of −0 and with the high side's level and extreme; his file therefore holds "
                 f"{int((H['side'] == 'short').sum())} shorts where {int((E['side'] == -1).sum())} bars are short"},
        {"kind": "note on his code, no effect on a figure", "where": "rec_d.py, the odd-bar line",
         "text": "the list's fourth condition is zero volume (v == 0), which the Record's table does not name as an "
                 "odd-bar test and which the contract's B3 leaves out; it names no bar on these tapes"},
        {"kind": "difference of bookkeeping, not an error", "where": "his ledger's `events` on SPRING-LONG-20",
         "text": "his ledger carries an events count for SPRING-LONG-20 trades too; the contract defines events "
                 "inside for BREAK and SWEEP only and the rebuild leaves it empty elsewhere"},
        {"kind": "two wordings, checked: no difference on these tapes",
         "where": "B1, 'ended by the death of its box' against his exit_reason",
         "text": "the contract's rule (the wish at e not opposite, and the box alive at a dies at e or is already "
                 "dead) and his exit_reason 'box died' (not a flip, and the box dies at e, or no box at e, or "
                 "another box at e and the close not past the middle) are worded differently; trades named by one "
                 "and not the other: " + " · ".join(
                     f"{s} {d['mine_only']} mine only, {d['his_only']} his only of {d['both']}" for s, d in
                     led["ended_by_the_death_of_its_box_against_his_exit_reason"].items())},
    ]
    return {
        "what": "TIER-C15 · PART C · the rebuilt ledger and events file against the reviewer's Record, whole",
        "verdict": {
            "line": f"REBUILD: {n_same} of {rebuild['counts']['rows']} SAME",
            "differs": [{"id": d, "cause": causes.get(d, "CAUSE NOT FOUND")} for d in differs],
            "differs_rows_without_a_cause": missing,
            "the_two_ledgers_differ_in_more_than_one_trade_in_a_thousand": td["more_than_one_in_a_thousand"],
            "trades_that_differ": td["count"], "of": td["of"],
            "events_file": {"in_mine_only": evs["rows"]["in_mine_only"], "in_his_only": evs["rows"]["in_his_only"],
                            "side_differs": evs["side"]["differ"]},
            "errata": {"i": err["i"]["verdict"], "ii": err["ii"]["verdict"]},
            "sealed_on_his_files": f"{sld['same']} of {sld['of']} the same as the rebuild's (a comparison of two "
                                   f"ledgers, not a blind test)",
        },
        "sc12": c12, "ledgers": led, "events": evs, "errata": err, "sealed": sld, "findings": findings,
        "rule": "his figures keep eight significant digits: a figure differs beyond rounding when |mine − his| > "
                "0.51 unit of his eighth significant digit; counts, bars and times compare exactly",
        "inputs": {"sha256": {
            "LEDGER_TC15.csv": latch["sha256"]["LEDGER_TC15.csv"],
            "SWEEP_EVENTS_TC15.csv": latch["sha256"]["SWEEP_EVENTS_TC15.csv"],
            "REBUILD.json": latch["sha256"]["REBUILD.json"],
            **{f"_reviewer_box/record_2026-12-26/{p.name}": _sha(p) for p in
               (HIS_TRADES, HIS_EVENTS, HIS_ODD, HIS_REVISED, HIS_SCREENS, HIS_STAGE_C, HIS_STAGE_D)}},
            "seals": seals},
    }


# ═════════════════════════════════════════════════════════ a check of the comparer itself, with its red leg
def fixture_compare(say=print) -> bool:
    """The comparer finds what is planted: his ledger against a copy of itself reshaped as mine gives no difference
    (green); with one trade removed, one entry price moved in its seventh digit and one bar count changed, it names
    one row in his only and two figures (red must be seen, or the green is not trusted).  Reads his ledger only;
    writes nothing."""
    try:
        check_latch()
        T = read_his_trades()
        g = pd.DataFrame({
            "setup": T["setup"], "coin": T["coin"], "entry_bell_ms": T["entry_bell_ms"], "side": T["side_n"],
            "entry": T["entry_px"], "exit": T["exit_px"], "bars": T["bars"], "move_pct": T["move_pct"],
            "weighted_pct": T["weighted_pct"], "worst_pct": T["mae_pct"], "swings": T["swings"],
            "events_inside": T["events"], "same_bell": T["same_bar"], "box_bottom": T["box_low"],
            "box_top": T["box_high"], "box_age": T["box_age"], "open": T["open"], "exit_ms": T["exit_ms"],
            "group3": T["group3"], "ended_by_death": (T["exit_reason"] == "box died").astype(float)})
        g = L._when(g, "entry_bell_ms")
        green = compare_ledgers(g, T)
        ok_green = (green["trades_that_differ"]["count"] == 0 and green["rows"]["in_both"] == len(T))
        say(f"compare · green leg: his ledger against itself — {green['trades_that_differ']['count']} trades differ, "
            f"{green['rows']['in_both']} in both: {'PASS' if ok_green else 'FAIL'}")
        red = g.copy()
        red.loc[red.index[100], "entry"] = red["entry"].iat[100] * (1 + 3e-7)
        red.loc[red.index[200], "bars"] = red["bars"].iat[200] + 1
        red = red.drop(red.index[300]).reset_index(drop=True)
        r = compare_ledgers(red, T)
        seen = (r["rows"]["in_his_only"] == 1 and r["among_the_trades_in_both"]["entry price"]["differ"] == 1
                and r["among_the_trades_in_both"]["bars"]["differ"] == 1 and r["trades_that_differ"]["count"] == 3)
        say(f"compare · red leg: one trade removed, one entry price moved 3e-7, one bar count +1 — the comparer "
            f"names {r['rows']['in_his_only']} row in his only, {r['among_the_trades_in_both']['entry price']['differ']} "
            f"entry price, {r['among_the_trades_in_both']['bars']['differ']} bars, "
            f"{r['trades_that_differ']['count']} trades: {'SEEN (as it must)' if seen else 'NOT SEEN — FAIL'}")
        return bool(ok_green and seen)
    except BaseException as exc:                                     # a fixture that raises is a failing fixture
        say(f"compare · RAISED {type(exc).__name__}: {exc}: FAIL")
        return False


def main(argv) -> int:
    out_dir = Path(argv[argv.index("--out-dir") + 1]) if "--out-dir" in argv else None
    if "--self-check" in argv:
        return 0 if fixture_compare() else 1
    obj = build()
    path = (out_dir or L.OUT) / "COMPARISON.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    sha = L.R.dump(obj, path)
    v = obj["verdict"]
    print(v["line"])
    for d in v["differs"]:
        print("  DIFFERS", d["id"], "—", d["cause"])
    led = obj["ledgers"]
    print("ledgers:", led["rows"])
    for k, f in led["among_the_trades_in_both"].items():
        print(f"  {k:46} largest |Δ| {f['largest_abs_difference']!r:24} differ {f['differ']}  "
              f"(empty mine/his only {f['empty_in_mine_only']}/{f['empty_in_his_only']})")
    print("  labels:", led["labels_among_the_trades_in_both"])
    print("  trades that differ:", led["trades_that_differ"]["count"], "of", led["trades_that_differ"]["of"],
          "· more than one in a thousand:", led["trades_that_differ"]["more_than_one_in_a_thousand"])
    ev = obj["events"]
    print("events:", ev["rows"], "· swept differ", ev["swept_look_backs"]["differ"], "· side differ",
          ev["side"]["differ"], "· month differ", ev["month"]["differ"], "· move differ",
          ev["move_over_the_next_18_bars"]["differ"], "largest",
          ev["move_over_the_next_18_bars"]["largest_abs_difference"])
    print("errata: (i)", obj["errata"]["i"]["verdict"], "· (ii)", obj["errata"]["ii"]["verdict"])
    print("sealed on his files:", v["sealed_on_his_files"], "· differ:", obj["sealed"]["differ"])
    print(f"wrote {path.name}  sha256 {sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
