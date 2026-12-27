#!/usr/bin/env python
"""TIER-C15 · F-15-8 ONE LOOK FORWARD — the legs of the forward judge's fixture.

The judge (scripts/tierc15_forward.py) is frozen by its sha256 in DECLARED_TC15.json; its fixture lives here so
that the judge's file never has to change.  The harness may call either tierc15_forward.fixture_8(say) (a
delegate) or tierc15_forward_fixture.fixture_8(say).

THE SCRIPTED TAPES (made in a scratch folder, in the snapshot layout <dir>/klines/<symbol>_4h.parquet): 47 tapes
that begin 2026-08-01 00:00 UTC and rise 0.05 % a bar; a scripted BREAK event is a bar that opens at the close
before it and closes at its high 3 % above; for the 18 bars after an event the close falls (a Sunday event) or
rises (another day's) by 0.10–0.16 % a bar.  The script:
    coin 0   an event at the bell Sunday 2026-12-20 12:00  — before the starting bell: not in the sample
    coin 5   an event at the bell Sunday 2026-12-27 20:00  — one bar before the starting bell: not in the sample
    coin 1   an event at the bell 2026-12-28 00:00 (the starting bell itself, a Monday): in the sample, not Sunday
    every coin   S1: Sunday 2027-01-03 (even coins; coin 3 too) or Sunday 2027-01-10 (odd coins), hour 4·(i mod 6)
    every coin but 3   W1: 2027-01-14 + (i mod 3) days (Thu, Fri, Sat), hour 4·(i mod 6)
    coin 3   STOPPED: its tape ends at the bell 2027-01-10 12:00 with an event at the bell 2027-01-10 04:00 (open)
    coin 2   an event at the bell Tuesday 2027-01-19 16:00 (open when the tapes end at 2027-01-20 00:00)
    coins 4…23   S2: Sunday 2027-01-24, hour 4·(i mod 6)
What the judge should count is worked here from the script alone (a trade is closed when its entry bell plus 18
bars is at or before its tape's end; a stopped tape is one more than 42 bars behind the latest), and the gap and
the chance are recomputed here trade by trade — neither uses the library's trade rule.

Nothing is written outside the scratch folder; the real FORWARD_VERDICT.json and FORWARD.latch are never named.
"""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import datetime as dt
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc13_ruler as R  # noqa: E402
import tierc15_forward as F  # noqa: E402
import tierc15_lib as L  # noqa: E402

H4 = 14_400_000
N_COINS = 47


def ms(text: str) -> int:
    return int(dt.datetime.strptime(text, "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc).timestamp() * 1000)


T0 = ms("2026-08-01 00:00")
STAGE1_END = ms("2027-01-20 00:00")          # the bell at which the tapes of stage 1 end
STAGE2_END = ms("2027-02-01 00:00")
STOP_END = ms("2027-01-10 12:00")            # coin 3's tape ends here in every set
DAY = 6 * H4


# ═════════════════════════════════════════════════════════ the script
def script(s1_coins=range(N_COINS), s2_coins=range(4, 24), flat=False) -> dict:
    """coin index -> [(entry bell ms, kind)], kind 'S' (the close falls after) or 'O' (rises after)."""
    sk = "O" if flat else "S"
    ev = {i: [] for i in range(N_COINS)}
    ev[0].append((ms("2026-12-20 12:00"), sk))
    ev[5].append((ms("2026-12-27 20:00"), sk))
    ev[1].append((ms("2026-12-28 00:00"), "O"))
    for i in range(N_COINS):
        hour = 4 * (i % 6) * 3_600_000
        if i in s1_coins:
            day = "2027-01-03 00:00" if (i % 2 == 0 or i == 3) else "2027-01-10 00:00"
            ev[i].append((ms(day) + hour, sk))
        if i != 3:
            ev[i].append((ms("2027-01-14 00:00") + (i % 3) * DAY + hour, "O"))
        if i in s2_coins:
            ev[i].append((ms("2027-01-24 00:00") + hour, sk))
    ev[3].append((ms("2027-01-10 04:00"), sk))
    ev[2].append((ms("2027-01-19 16:00"), "O"))
    return ev


def ends(latest: int) -> dict:
    return {i: (STOP_END if i == 3 else latest) for i in range(N_COINS)}


def synth(i: int, events: list, end_bell: int) -> pd.DataFrame:
    n = int((end_bell - T0) // H4)
    bars = {int((b - T0) // H4) - 1: k for b, k in events if b <= end_bell}
    d = 0.0010 + 0.0001 * (i % 7)
    c = np.empty(n)
    o = np.empty(n)
    hi = np.empty(n)
    lo = np.empty(n)
    c[0] = o[0] = 10.0 * (i + 1)
    hi[0], lo[0] = c[0] * 1.0004, c[0] * 0.9996
    mode, left = 0.0005, 0
    for t in range(1, n):
        o[t] = c[t - 1]
        if t in bars:
            c[t] = o[t] * 1.03
            hi[t], lo[t] = c[t], o[t]
            mode, left = (-d if bars[t] == "S" else d), 18
            continue
        step = mode if left > 0 else 0.0005
        left = max(0, left - 1)
        c[t] = o[t] * (1 + step)
        hi[t], lo[t] = max(o[t], c[t]) * 1.0004, min(o[t], c[t]) * 0.9996
    return pd.DataFrame({"open_time": T0 + H4 * np.arange(n, dtype=np.int64), "open": o, "high": hi, "low": lo,
                         "close": c, "volume": np.full(n, 1000.0)})


def build(folder: Path, sc: dict, end_of: dict) -> Path:
    (folder / "klines").mkdir(parents=True, exist_ok=True)
    for i, s in enumerate(F.SYMBOLS):
        synth(i, sc[i], end_of[i]).to_parquet(folder / "klines" / f"{s}_4h.parquet", index=False)
    return folder


def expected(sc: dict, end_of: dict) -> dict:
    """The sample by the script alone: {(symbol, entry bell ms): (sunday, counted open)} and the open ones not counted."""
    latest = max(end_of.values())
    rows, left_open = {}, []
    for i, s in enumerate(F.SYMBOLS):
        stopped = (latest - end_of[i]) // H4 > 42
        for bell, _ in sc[i]:
            if bell > end_of[i] or bell < F.START_BELL_MS:
                continue
            sunday = int(dt.datetime.fromtimestamp(bell / 1000, dt.timezone.utc).weekday() == 6)
            if bell + 18 * H4 <= end_of[i]:
                rows[(s, bell)] = (sunday, 0)
            elif bell == end_of[i]:
                continue                                        # the last bar alone: dropped
            elif stopped:
                rows[(s, bell)] = (sunday, 1)
            else:
                left_open.append((s, bell))
    return {"rows": rows, "open": left_open, "sunday": sum(v[0] for v in rows.values()),
            "other": sum(1 - v[0] for v in rows.values())}


def by_hand(trades: list) -> dict:
    """The gap and the chance again, trade by trade (same draws: default_rng(20261226), a permutation's first k)."""
    sw = [(t["date"], float(t["swings"]), dt.date.fromisoformat(t["date"]).weekday() == 6) for t in trades]
    sun = [x for _, x, s in sw if s]
    oth = [x for _, x, s in sw if not s]
    gap = sum(sun) / len(sun) - sum(oth) / len(oth)
    dates = sorted({d for d, _, _ in sw})
    k = sum(1 for d in dates if dt.date.fromisoformat(d).weekday() == 6)
    per = {d: [x for dd, x, _ in sw if dd == d] for d in dates}
    rng = np.random.default_rng(20261226)
    lo = hi = 0
    for _ in range(10_000):
        pick = set(rng.permutation(len(dates))[:k].tolist())
        a = [x for j, d in enumerate(dates) if j in pick for x in per[d]]
        b = [x for j, d in enumerate(dates) if j not in pick for x in per[d]]
        st = sum(a) / len(a) - sum(b) / len(b)
        lo += st <= gap - 1e-9
        hi += st <= gap + 1e-9
    return {"gap": gap, "low": lo, "high": hi, "dates": len(dates), "sunday_dates": k}


# ═════════════════════════════════════════════════════════ the checks (each returns True when the judge behaves)
def check_not_due(a: dict, exp: dict, verdict: Path, latch: Path) -> bool:
    return (a.get("status") == "NOT DUE" and a.get("result") is None and "verdict" not in a and "trades" not in a
            and a.get("sunday_trades_closed") == exp["sunday"] and a.get("other_trades_closed") == exp["other"]
            and "gap" not in json.dumps(a) and not verdict.exists() and not latch.exists())


def check_refused_second(a: dict, verdict: Path, before: bytes) -> bool:
    return a.get("status") == "REFUSED" and a.get("code") == 3 and verdict.read_bytes() == before


def check_counts_stopped_open(a: dict, want_sunday: int) -> bool:
    st = a.get("stopped_tapes", [])
    return (a.get("sunday_trades_closed") == want_sunday and len(st) == 1 and st[0]["symbol"] == F.SYMBOLS[3]
            and st[0]["open_trades_counted_as_closed"] == 1)


def check_refuses_declaration(a: dict) -> bool:
    return a.get("status") == "REFUSED" and a.get("code") == 2


# ═════════════════════════════════════════════════════════ the fixture
def fixture_8(say) -> bool:
    tmp = Path(tempfile.mkdtemp(prefix="tc15_f8_"))
    try:
        return _fixture_8(say, tmp)
    except Exception as e:                                      # a fixture that raises is a failing fixture
        say(f"F-15-8 FAIL: raised {type(e).__name__}: {e}")
        return False
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _fixture_8(say, tmp: Path) -> bool:
    ok_all = True

    def leg(name: str, good: bool, detail: str = "", red: bool = False) -> None:
        nonlocal ok_all
        if red:
            passed = not good                                   # a red leg must show the check FAILING
            say(f"F-15-8 RED  {name}: the check {'FAILS as it must' if passed else 'PASSED — the red leg is not red'}"
                f"{' · ' + detail if detail else ''}")
        else:
            passed = bool(good)
            say(f"F-15-8 {'pass' if passed else 'FAIL'} {name}{' · ' + detail if detail else ''}")
        ok_all &= passed

    decl, side = tmp / "DECLARED_TC15.json", tmp / "DECLARED_TC15.sha256"
    raw = F.declaration_bytes()
    decl.write_bytes(raw)
    side.write_text(hashlib.sha256(raw).hexdigest() + "  DECLARED_TC15.json\n", encoding="utf-8")
    real_decl = F.DECLARATION.is_file() and F.SIDECAR.is_file()
    say(f"F-15-8 the scratch declaration is the judge's own text, sha256 {hashlib.sha256(raw).hexdigest()}"
        + (f"; the committed one is {'the same bytes' if F.DECLARATION.read_bytes() == raw else 'DIFFERENT'}"
           if real_decl else "; no committed declaration yet"))
    if real_decl:
        leg("the committed declaration is the text this judge makes", F.DECLARATION.read_bytes() == raw)

    def call(snap, tag, **kw):
        return F.judge([str(snap)], declaration=kw.pop("declaration", decl), sidecar=kw.pop("sidecar", side),
                       verdict=tmp / f"{tag}.verdict.json", latch=tmp / f"{tag}.latch", **kw)

    sc = script()
    # ── the scripted tapes give exactly the scripted events
    s1 = build(tmp / "stage1", sc, ends(STAGE1_END))
    s2 = build(tmp / "stage2", sc, ends(STAGE2_END))
    same = True
    for i, s in enumerate(F.SYMBOLS):
        d = F.load_tape(s2 / "klines" / f"{s}_4h.parquet", s)
        got = (np.flatnonzero(R.break_events(d, 20) != 0)).tolist()
        want = sorted(int((b - T0) // H4) - 1 for b, _ in sc[i] if b <= ends(STAGE2_END)[i])
        same &= (got == want)
    leg("the scripted tapes hold exactly the scripted BREAK events (47 tapes)", same)

    # ── before the condition: NOT DUE, counts, no result
    e1 = expected(sc, ends(STAGE1_END))
    a1 = call(s1, "main", answer=tmp / "answer1.json")
    leg("stage 1 (tapes end 2027-01-20 00:00): NOT DUE with the two counts and no result; no verdict, no latch",
        check_not_due(a1, e1, tmp / "main.verdict.json", tmp / "main.latch"),
        f"judge {a1.get('sunday_trades_closed')} Sunday / {a1.get('other_trades_closed')} other; by the script "
        f"{e1['sunday']} / {e1['other']}; line: {a1.get('line', '')[:70]}")
    ans = json.loads((tmp / "answer1.json").read_text()) if (tmp / "answer1.json").is_file() else {}
    leg("the NOT DUE answer holds the sha256 of each of the 47 tapes read and no figure of the result",
        len(ans.get("tapes", {})) == 47 and ans.get("result", 0) is None
        and all(ans["tapes"][s]["sha256"] == F.sha_file(s1 / "klines" / f"{s}_4h.parquet") for s in F.SYMBOLS)
        and not any(k in ans for k in ("verdict", "trades", "other_reading")))
    # ── the open trades: the stopped tape's counts, the other does not
    leg("the open trade of the tape that stopped (coin 3, 57 bars behind) counts as closed and the coin is named",
        check_counts_stopped_open(a1, e1["sunday"]) and e1["sunday"] == 48,
        f"stopped: {[(x['symbol'], x['bars_behind_the_latest'], x['open_trades_counted_as_closed']) for x in a1.get('stopped_tapes', [])]}")
    leg("the open trade of a tape that did not stop (coin 2, entered 2027-01-19 16:00) is not counted",
        a1.get("open_trades_not_counted") == 1 and len(e1["open"]) == 1 and a1.get("other_trades_closed") == 47
        and a1.get("tapes", {}).get(F.SYMBOLS[2], {}).get("other_trades_closed") == 1)
    e43 = expected(sc, ends(STOP_END + 43 * H4))
    a43 = call(build(tmp / "b43", sc, ends(STOP_END + 43 * H4)), "b43")
    leg("43 bars behind the latest is stopped: its open trade counts",
        a43.get("status") == "NOT DUE" and check_counts_stopped_open(a43, e43["sunday"])
        and a43.get("other_trades_closed") == e43["other"],
        f"judge {a43.get('sunday_trades_closed')} / {a43.get('other_trades_closed')}; script {e43['sunday']} / {e43['other']}")
    e42 = expected(sc, ends(STOP_END + 42 * H4))
    a42 = call(build(tmp / "b42", sc, ends(STOP_END + 42 * H4)), "b42")
    leg("exactly 42 bars behind is not stopped: its open trade is not counted",
        a42.get("status") == "NOT DUE" and a42.get("sunday_trades_closed") == e42["sunday"] == e43["sunday"] - 1
        and a42.get("stopped_tapes") == [] and a42.get("other_trades_closed") == e42["other"],
        f"judge {a42.get('sunday_trades_closed')} / {a42.get('other_trades_closed')}; script {e42['sunday']} / {e42['other']}")
    leg("the check `counts the stopped tape's open trade`, on the tape 42 bars behind",
        check_counts_stopped_open(a42, e43["sunday"]), red=True,
        detail=f"{a42.get('sunday_trades_closed')} Sunday trades where 43 bars behind gives {e43['sunday']}")
    # ── red: the NOT DUE check shown failing on tapes that are due (own scratch latch)
    ar = call(s2, "red_due")
    leg("the check `NOT DUE, no result`, on the tapes of stage 2",
        check_not_due(ar, expected(sc, ends(STAGE2_END)), tmp / "red_due.verdict.json", tmp / "red_due.latch"),
        red=True, detail=f"the judge said {ar.get('status')}")

    # ── a declaration with one threshold changed is refused (before any judgment)
    bad = json.loads(raw.decode())
    bad["thresholds"]["confirmed_gap_at_or_below"] = -0.20
    bad_raw = F.canonical(bad)
    bd, bs = tmp / "bad" / "DECLARED_TC15.json", tmp / "bad" / "DECLARED_TC15.sha256"
    bd.parent.mkdir()
    bd.write_bytes(bad_raw)
    bs.write_text(side.read_text())
    r1 = call(s2, "bad1", declaration=bd, sidecar=bs)
    leg("a declaration with one threshold changed (−0.21 → −0.20), the recorded sha256 kept: REFUSED",
        check_refuses_declaration(r1) and "not the one recorded" in r1.get("why", "")
        and not (tmp / "bad1.latch").exists(), r1.get("why", "")[:110])
    bs.write_text(hashlib.sha256(bad_raw).hexdigest() + "  DECLARED_TC15.json\n")
    r2 = call(s2, "bad2", declaration=bd, sidecar=bs)
    leg("the same with the sidecar rewritten to match: REFUSED all the same, and the threshold is named",
        check_refuses_declaration(r2) and "/thresholds/confirmed_gap_at_or_below" in r2.get("why", "")
        and not (tmp / "bad2.latch").exists(), r2.get("why", "")[:120])
    r3 = call(s2, "bad3", expect_sha256="0" * 64)
    leg("the true declaration against another expected sha256 (--expect-sha256): REFUSED",
        check_refuses_declaration(r3) and "not the one expected" in r3.get("why", ""))
    keep = F.GAP_CONFIRMED
    try:
        F.GAP_CONFIRMED = -0.20                                  # a judge whose own threshold was changed, in memory
        r4 = call(s2, "bad4")
    finally:
        F.GAP_CONFIRMED = keep
    leg("a judge whose own threshold differs from the declaration's (in memory): REFUSED",
        check_refuses_declaration(r4) and "/thresholds/confirmed_gap_at_or_below" in r4.get("why", ""))
    r5 = call(s1, "red_decl")
    leg("the check `refuses the declaration`, on the unchanged declaration", check_refuses_declaration(r5), red=True,
        detail=f"the judge said {r5.get('status')}")

    # ── the condition met: judged once
    e2 = expected(sc, ends(STAGE2_END))
    a2 = call(s2, "main")
    vp, lp = tmp / "main.verdict.json", tmp / "main.latch"
    wrote = vp.is_file() and lp.is_file()
    v = json.loads(vp.read_text()) if wrote else {}
    got_rows = {(t["symbol"], t["entry_bell_ms"]): (t["sunday"], t["counted_open_on_a_stopped_tape"])
                for t in v.get("trades", [])}
    leg("stage 2 (tapes end 2027-02-01 00:00): JUDGED, once, behind its latch; the sample is the script's, trade for trade",
        a2.get("status") == "JUDGED" and wrote and got_rows == e2["rows"] and e2["sunday"] == 68 and e2["other"] == 48
        and a2.get("sunday_trades_closed") == 68 and a2.get("other_trades_closed") == 48
        and a2.get("due_by") == "SIXTY SUNDAY TRADES CLOSED",
        f"{a2.get('line', '')[:120]}")
    leg("the latch holds the verdict file's sha256",
        wrote and f"verdict_sha256 {hashlib.sha256(vp.read_bytes()).hexdigest()}" in lp.read_text())
    names = {k[0] for k in got_rows}
    leg("entries before the starting bell are out (coin 0's of 2026-12-20, coin 5's of 2026-12-27 20:00); the "
        "entry at the starting bell itself is in, and is not a Sunday's",
        (F.SYMBOLS[0], ms("2026-12-20 12:00")) not in got_rows and (F.SYMBOLS[5], ms("2026-12-27 20:00")) not in got_rows
        and got_rows.get((F.SYMBOLS[1], F.START_BELL_MS)) == (0, 0) and len(names) == 47)
    if wrote:
        h = by_hand(v["trades"])
        res = v["result"]
        leg("the gap and the chance equal the figures recomputed trade by trade; the word follows the rule",
            abs(res["gap"] - h["gap"]) < 1e-9 and h["low"] <= res["chance"]["at_or_below"] <= h["high"]
            and res["chance"]["draws"] == 10_000 and res["chance"]["seed"] == 20261226
            and res["chance"]["dates"] == h["dates"] and res["chance"]["sunday_dates"] == h["sunday_dates"]
            and abs(res["chance"]["chance"] - res["chance"]["at_or_below"] / 10_000) < 1e-12
            and v["verdict"] == "CONFIRMED" and res["gap"] <= -0.21 and res["chance"]["chance"] <= 0.10,
            f"gap {res['gap']:.6f} (by hand {h['gap']:.6f}); at or below {res['chance']['at_or_below']} of 10,000 "
            f"(by hand {h['low']}…{h['high']}); {h['sunday_dates']} Sunday dates of {h['dates']}; word {v['verdict']}")
    else:
        leg("the gap and the chance equal the figures recomputed trade by trade", False, "no verdict was written")

    # ── the second time: refused
    before = vp.read_bytes() if wrote else b""
    b1 = call(s2, "main")
    leg("a second judgment on the same tapes: REFUSED, the verdict untouched",
        wrote and check_refused_second(b1, vp, before), b1.get("line", "")[:110])
    b2 = call(s1, "main")
    leg("after the judgment even tapes that are not due get no answer: REFUSED",
        wrote and check_refused_second(b2, vp, before))
    lp_text = lp.read_text() if wrote else ""
    lp.unlink(missing_ok=True)
    b3 = call(s2, "main")
    leg("the latch removed but the verdict there: REFUSED still",
        wrote and check_refused_second(b3, vp, before) and not lp.exists())
    vp.unlink(missing_ok=True)
    b4 = call(s2, "main")
    leg("the check `refuses the second time`, with the latch AND the verdict taken away between the two",
        (tmp / "main.verdict.json").is_file() and b4.get("status") == "REFUSED", red=True,
        detail=f"the judge said {b4.get('status')} — the latch is what holds the one look")
    del lp_text

    # ── the rule's words, cell by cell
    cases = [(60, -0.21, 0.10, "CONFIRMED"), (60, -0.2100001, 0.1000001, "UNDECIDED"), (60, -0.2099, 0.0, "UNDECIDED"),
             (60, -0.50, 0.11, "UNDECIDED"), (60, -0.10, 0.5, "UNDECIDED"), (60, -0.0999, 0.5, "REFUTED"),
             (60, 0.3, 0.9, "REFUTED"), (29, -0.9, 0.0, "TOO FEW"), (30, -0.9, 0.0, "CONFIRMED"),
             (29, 0.5, 0.9, "TOO FEW"), (45, -0.15, 0.01, "UNDECIDED"), (60, None, None, "UNDECIDED"),
             (60, -0.5, None, "UNDECIDED")]
    got = [F.word_of(n, g, c) for n, g, c, _ in cases]
    leg("the rule's words on thirteen cells (the edges −0.21, 0.10, −0.10, thirty)", got == [w for *_, w in cases],
        " ".join(got))
    def moved(n, g, c):                                         # the deliberate break: "above −0.10" read as "at or above"
        w = F.word_of(n, g, c)
        return "REFUTED" if (w == "UNDECIDED" and g is not None and g >= -0.10) else w
    leg("the same thirteen cells with REFUTED's edge moved (a gap of exactly −0.10 called REFUTED)",
        [moved(n, g, c) for n, g, c, _ in cases] == [w for *_, w in cases], red=True)

    # ── a sample with no gap built in: the word is whatever the rule gives on the by-hand figures
    scf = script(flat=True)
    af = call(build(tmp / "flat", scf, ends(STAGE2_END)), "flat")
    vf = json.loads((tmp / "flat.verdict.json").read_text()) if (tmp / "flat.verdict.json").is_file() else None
    if vf:
        hf = by_hand(vf["trades"])
        leg("tapes on which Sunday entries pay like the others: judged, and not CONFIRMED",
            af.get("status") == "JUDGED" and abs(vf["result"]["gap"] - hf["gap"]) < 1e-9
            and hf["low"] <= vf["result"]["chance"]["at_or_below"] <= hf["high"] and vf["verdict"] != "CONFIRMED"
            and vf["verdict"] == F.word_of(vf["result"]["sunday_trades"], vf["result"]["gap"], vf["result"]["chance"]["chance"]),
            f"gap {vf['result']['gap']:.6f}, chance {vf['result']['chance']['chance']:.4f}, word {vf['verdict']}")
    else:
        leg("tapes on which Sunday entries pay like the others: judged", False, str(af.get("line")))

    # ── the last date: one bar short NOT DUE; at the date, TOO FEW
    scl = script(s1_coins=range(10), s2_coins=())
    last = F.LAST_DATE_MS
    el0 = expected(scl, ends(last - H4))
    al0 = call(build(tmp / "last0", scl, ends(last - H4)), "last0")
    leg("tapes whose last bar closes 2027-12-27 20:00 with 11 Sunday trades: NOT DUE",
        check_not_due(al0, el0, tmp / "last0.verdict.json", tmp / "last0.latch") and el0["sunday"] == 11,
        f"{al0.get('sunday_trades_closed')} / {al0.get('other_trades_closed')}")
    al1 = call(build(tmp / "last1", scl, ends(last)), "last1")
    leg("tapes whose last bar closes 2027-12-28 00:00 with 11 Sunday trades: judged by THE LAST DATE, TOO FEW, closed",
        al1.get("status") == "JUDGED" and al1.get("verdict") == "TOO FEW" and al1.get("due_by") == "THE LAST DATE"
        and al1.get("closed") is True and al1.get("sunday_trades_closed") == 11 and (tmp / "last1.latch").is_file(),
        al1.get("line", "")[:110])

    # ── a tape missing, a tape with a hole: refused, nothing written
    miss = tmp / "missing"
    shutil.copytree(s1, miss)
    (miss / "klines" / f"{F.SYMBOLS[46]}_4h.parquet").unlink()
    am = call(miss, "missing")
    leg("46 tapes where 47 are declared: REFUSED", check_refuses_declaration(am) and F.SYMBOLS[46] in am.get("why", ""))
    hole = pd.read_parquet(s1 / "klines" / f"{F.SYMBOLS[7]}_4h.parquet").drop(index=700)
    hp = tmp / "hole_4h.parquet"
    hole.to_parquet(hp, index=False)
    ah = F.judge([str(s1)], tapes={F.SYMBOLS[7]: str(hp)}, declaration=decl, sidecar=side,
                 verdict=tmp / "hole.verdict.json", latch=tmp / "hole.latch")
    leg("a tape with a missing bar: REFUSED", check_refuses_declaration(ah) and F.SYMBOLS[7] in ah.get("why", ""))

    # ── today's snapshots
    try:
        seals = L.check_seals()
        today_syms = tuple(L.symbols("ALL47")) == tuple(F.SYMBOLS)
        at = F.judge(home=str(L.SNAP_HOME), others=str(L.SNAP_42), declaration=F.DECLARATION if real_decl else decl,
                     sidecar=F.SIDECAR if real_decl else side, verdict=tmp / "today.verdict.json",
                     latch=tmp / "today.latch")
        leg("on today's snapshots (fwd_20261225, tc13_20261225; seals checked first): NOT DUE, zero and zero"
            + (" — with the committed declaration" if real_decl else " — with the scratch declaration"),
            at.get("status") == "NOT DUE" and at.get("sunday_trades_closed") == 0 and at.get("other_trades_closed") == 0
            and at.get("result") is None and len(at.get("tapes", {})) == 47 and today_syms and len(seals) == 4
            and not (tmp / "today.latch").exists() and at.get("stopped_tapes") == [],
            at.get("line", at.get("why", ""))[:100])
    except SystemExit as e:
        leg("on today's snapshots: NOT DUE, zero and zero", False, f"halted: {e}")
    both = F.judge([str(L.SNAP_HOME), str(L.SNAP_42)], declaration=decl, sidecar=side,
                   verdict=tmp / "both.verdict.json", latch=tmp / "both.latch")
    leg("a symbol held by two snapshots and placed by neither --home nor --others: REFUSED",
        check_refuses_declaration(both) and "more than one snapshot" in both.get("why", ""))
    leg("the real FORWARD_VERDICT.json and FORWARD.latch do not exist", not F.VERDICT.exists() and not F.LATCH.exists())
    say(f"F-15-8 {'PASS' if ok_all else 'FAIL'}: ONE LOOK FORWARD")
    return ok_all


if __name__ == "__main__":
    sys.exit(0 if fixture_8(print) else 1)
