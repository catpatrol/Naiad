#!/usr/bin/env python
"""ENGINE-1 · PART A3 — one more census of Hyperliquid, on a US trading day.  A routine job that fires ONCE.

The first census (research_outputs/tierc14/CENSUS.json) was taken on Christmas Day 2026: its 24h volumes
were a holiday's.  This job waits for the first routine run on a Tuesday-Saturday (UTC) whose previous UTC
day was a US trading day, then takes the census again with TC14's OWN code and class table
(tierc14_census.capture / build, tierc14_classes) and writes two files:

    research_outputs/forward1/census/CENSUS_DIFF.md     plain words: then and now, who entered, who left, why
    research_outputs/forward1/census/CENSUS_2.json      both readings; written LAST, so a half-written run repeats

FIRST reading  = TC14's rules, unchanged.
SECOND reading = the first, plus two rules owed to TC14 (RULINGS 2026-12-25b):
    (8)  a leveraged or inverse fund is a duplicate of its plain fund where the venue lists one  (FUNDS below)
    (12) listing day: bars before the underlying's listing day are pre-listing  (LISTING_DAYS below; the
         census reads no tape, so the day is only recorded, as `tape_starts_at`)

No signal, no panel, no change to any book.  It never writes into research_outputs/tierc14/ or a sealed
snapshot.  After CENSUS_2.json exists every later run prints one line and exits 0 at once.

Exit 0: written, or waiting.  Exit 1: failed (venue unreachable, time limit, ...) with a plain last line
and no CENSUS_2.json; the next routine run that falls on a qualifying day tries again.

Environment overrides (tests and the builder's fixture):
    NAIAD_RECHECK_OUT          output folder instead of research_outputs/forward1/census
    NAIAD_RECHECK_NOW          an ISO UTC time used as "now" for the day test (and the raw folder's name)
    NAIAD_RECHECK_RAW          a folder of raw venue answers to READ instead of fetching; never written to
    NAIAD_RECHECK_TIME_LIMIT   seconds (default 600)
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get("NAIAD_RECHECK_OUT") or ROOT / "research_outputs" / "forward1" / "census")
DONE = OUT / "CENSUS_2.json"
DIFF = OUT / "CENSUS_DIFF.md"

# ── (1) written once: leave before anything heavy is imported or the network is touched
if __name__ == "__main__" and DONE.exists():
    print("census_recheck · CENSUS_2.json exists — the second census was taken; nothing to do", flush=True)
    raise SystemExit(0)

import datetime as dt                                      # noqa: E402

TIME_LIMIT = float(os.environ.get("NAIAD_RECHECK_TIME_LIMIT") or 600)
RAW_GIVEN = os.environ.get("NAIAD_RECHECK_RAW") or None
RAW_HOME = Path.home() / ".cache" / "naiad" / "census2_raw"
FIRST = ROOT / "research_outputs" / "tierc14" / "CENSUS.json"
CLASS_TABLE = ROOT / "scripts" / "tierc14_classes.py"
UNIVERSE = ROOT / "research_outputs" / "tierc13" / "UNIVERSE_NEWCOINS.json"
CONTRACT = "exchange/queue/2026-12-25_ENGINE1_APOLLO.md"

# US market holidays inside the window this job can fire in (the contract names exactly these two)
US_CLOSED = (dt.date(2026, 12, 25), dt.date(2027, 1, 1))
# rule (8): leveraged / inverse fund -> its plain fund.  Applied only when the plain fund is listed and live.
FUNDS = {"SOXL": "SMH", "SOXS": "SMH", "KORU": "EWY"}
# rule (12): the underlying's listing day (the reviewer's, from news reports; this script cannot confirm them)
LISTING_DAYS = {"SPCX": "2026-06-12", "ANT": "2026-11-19", "UNITREE": "2026-08-19", "CXMT": "2026-07-27"}
FIRST_BOARD = "(first board)"
ABSENT = "not in the builder's table"                      # tierc14_classes.classify's word for an unknown ticker
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


class Failed(Exception):
    pass


def now_utc() -> dt.datetime:
    s = os.environ.get("NAIAD_RECHECK_NOW")
    if not s:
        return dt.datetime.now(dt.timezone.utc)
    try:
        t = dt.datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    except ValueError:
        raise Failed(f"NAIAD_RECHECK_NOW is not an ISO time: {s!r}")
    return (t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)).astimezone(dt.timezone.utc)


def is_the_day(today: dt.date) -> tuple:
    """(yes/no, the reason in plain words).  Tuesday-Saturday UTC, and yesterday was a US trading day."""
    prev = today - dt.timedelta(days=1)
    if today.weekday() not in (1, 2, 3, 4, 5):
        return False, f"{today} is a {DAYS[today.weekday()]} (UTC); the day before was not a US trading day"
    if prev.weekday() >= 5:
        return False, f"the day before {today} was a {DAYS[prev.weekday()]}"
    if prev in US_CLOSED:
        return False, f"the day before, {prev}, was a US market holiday"
    return True, f"{today} is a {DAYS[today.weekday()]} (UTC) and {prev}, a {DAYS[prev.weekday()]}, was a US trading day"


def tilde(p) -> str:
    """A path for the record, without the home folder's name."""
    s, home = str(p), str(Path.home())
    if s.startswith(str(ROOT) + os.sep):
        return s[len(str(ROOT)) + 1:]
    return "~" + s[len(home):] if s.startswith(home) else s


def sha(p: Path) -> str:
    import hashlib
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def atomic(p: Path, text: str) -> None:
    tmp = p.with_name(p.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, p)


def usd(v) -> str:
    return f"{float(v):,.0f}"


def ticker(name: str) -> str:
    return name.split(":", 1)[1] if ":" in name else name


# ── the census itself: TC14's code, called, not copied ─────────────────────────────────────────────────
def take(raw: Path, fetch: bool) -> dict:
    sys.path.insert(0, str(ROOT / "scripts"))
    import tierc14_census as TC                            # imports tierc14_classes as C and tierc14_hl as H
    H, C = TC.H, TC.C
    H.DEADLINE = T0 + TIME_LIMIT
    if fetch:
        TC.capture(raw)                                    # every request goes through tierc14_hl's shared throttle
    if H.DEADLINE is not None and __import__("time").time() > H.DEADLINE:
        raise H.Stalled("past the time limit after the capture")
    for need in ("perpDexs.json", "perpConciseAnnotations.json", "metaAndAssetCtxs_FIRST.json", "CAPTURED_UTC.txt"):
        if not (raw / need).exists():
            raise Failed(f"the raw census folder has no {need}: {tilde(raw)}")
    # the forty-seven, read exactly as tierc14_census.main reads them
    import json
    uni = json.loads(UNIVERSE.read_text())
    thirty = uni.get("thirty") or uni.get("universe") or uni.get("selected")
    thirty = [x["symbol"] if isinstance(x, dict) else x for x in thirty]
    if len(thirty) != 30:
        raise Failed(f"UNIVERSE_NEWCOINS.json gives {len(thirty)} coins, not 30")
    # classify(): an unknown builder-board ticker already comes back ('unsure', "not in the builder's table"),
    # and build() keeps an unsure market out of the duplicate rule and out of the eligible set without raising.
    # The one way it CAN raise is a builder-board name with no "board:" prefix (IndexError in the split).
    # That is closed here, at call time, for this process only; neither TC14 file is edited.
    original = C.classify

    def classify(market, first_board):
        try:
            return original(market, first_board)
        except (IndexError, KeyError):
            return "unsure", ABSENT

    C.classify = classify
    try:
        doc = TC.build(raw, list(TC.HOME5 + TC.OTHER12) + thirty)
    finally:
        C.classify = original
    return doc


# ── the second reading: rules (8) and (12) beside the unchanged first ──────────────────────────────────
def second_reading(doc: dict, underlying_of: dict) -> dict:
    rows = doc["markets"]
    live = [r for r in rows if r["board"] != FIRST_BOARD and not r["delisted"]]
    by_name = {r["name"]: r for r in rows}
    changed, funds = {}, []
    for fund, plain in sorted(FUNDS.items()):
        plains = [r for r in live if ticker(r["name"]) == plain]
        theirs = [r for r in live if ticker(r["name"]) == fund]
        if not plains:
            funds.append({"fund": fund, "plain_fund": plain, "applied": False, "markets": [r["name"] for r in theirs],
                          "why": f"the venue lists no live {plain}; rule (8) does not apply and the first reading stands"})
            continue
        keep = by_name[plains[0]["duplicate_of"] or plains[0]["name"]]       # the one kept under TC14's own rule
        for r in theirs:
            why = [f"duplicate of {keep['name']} (rule 8: {fund} is a leveraged or inverse fund of {plain})"]
            if r["volume_24h_usd"] < doc["floor_usd"]:
                why.append("24h volume under 1,000,000 USD")
            if r["kind"] is None:
                why.append(f"class {r['class']}")
            changed[r["name"]] = {"duplicate_of": keep["name"], "first_reading_duplicate_of": r["duplicate_of"],
                                  "eligible": False, "first_reading_eligible": r["eligible"],
                                  "not_eligible_because": why, "rule": 8}
        funds.append({"fund": fund, "plain_fund": plain, "applied": True, "kept": keep["name"],
                      "kept_is_eligible": keep["eligible"], "kept_volume_24h_usd": keep["volume_24h_usd"],
                      "kept_not_eligible_because": keep["not_eligible_because"],
                      "markets": [r["name"] for r in theirs]})
    listing = []
    for tk, day in sorted(LISTING_DAYS.items()):
        plain_name = underlying_of.get(tk)
        hit = [r for r in rows if r["board"] != FIRST_BOARD
               and (ticker(r["name"]) == tk or (plain_name and r["class"] != "unsure" and r["underlying"] == plain_name))]
        for r in hit:
            changed.setdefault(r["name"], {})["tape_starts_at"] = day
            listing.append({"market": r["name"], "ticker_named_by_the_rule": tk, "underlying": r["underlying"],
                            "tape_starts_at": day, "matched_by": "ticker" if ticker(r["name"]) == tk else "same underlying",
                            "delisted": r["delisted"], "eligible_first_reading": r["eligible"]})
        if not hit:
            listing.append({"market": None, "ticker_named_by_the_rule": tk, "tape_starts_at": day,
                            "matched_by": "the venue lists no such market now"})
    out_now = set(doc["eligible"]["OUTSIDE"]) - {n for n, c in changed.items() if c.get("rule") == 8}
    return {
        "rules": {"8": "a leveraged or inverse fund is a duplicate of its plain fund or index where the venue lists "
                       "one; applied only when the plain fund is itself listed and live (not delisted)",
                  "12": "listing day: where the underlying listed after the market's first trade, bars before the "
                        "listing day are pre-listing and are not part of the tape. The census reads no tape; the day "
                        "is recorded per market as tape_starts_at"},
        "funds_table": FUNDS, "listing_days_table": LISTING_DAYS,
        "listing_days_source": "the reviewer, from news reports (contract Part A1 rule 12); UNVERIFIED by this script",
        "funds": funds, "listing": listing, "market_overrides": changed,
        "eligible": {"HOME": list(doc["eligible"]["HOME"]), "OUTSIDE": sorted(out_now)},
        "left_under_rule_8": sorted(set(doc["eligible"]["OUTSIDE"]) - out_now),
    }


# ── then against now ───────────────────────────────────────────────────────────────────────────────────
def compare(then: dict, now: dict) -> dict:
    t_rows = {r["name"]: r for r in then["markets"]}
    n_rows = {r["name"]: r for r in now["markets"]}
    floor = now["floor_usd"]

    def tag(reasons: list) -> list:
        tags = []
        for w in reasons:
            tags.append("delisted" if w == "delisted" else "became a duplicate" if w.startswith("duplicate of") else
                        "below the 1,000,000 USD floor" if w.startswith("24h volume under") else
                        "class unsure" if w == "class unsure" else w)
        return tags

    moves = {}
    for kind in ("HOME", "OUTSIDE"):
        was, is_ = set(then["eligible"][kind]), set(now["eligible"][kind])
        left, entered = [], []
        for n in sorted(was - is_):
            t, r = t_rows[n], n_rows.get(n)
            if r is None:
                left.append({"market": n, "class": t["class"], "why": ["no longer in the venue's lists"],
                             "volume_then_usd": t["volume_24h_usd"], "volume_now_usd": None})
            else:
                left.append({"market": n, "class": r["class"], "why": tag(r["not_eligible_because"]),
                             "detail": r["not_eligible_because"], "volume_then_usd": t["volume_24h_usd"],
                             "volume_now_usd": r["volume_24h_usd"]})
        for n in sorted(is_ - was):
            r, t = n_rows[n], t_rows.get(n)
            if t is None:
                entered.append({"market": n, "class": r["class"], "why": ["new listing (not in the first census)"],
                                "volume_then_usd": None, "volume_now_usd": r["volume_24h_usd"]})
            else:
                entered.append({"market": n, "class": r["class"],
                                "why": ["then: " + w for w in tag(t["not_eligible_because"])] or ["then: not eligible"],
                                "detail": t["not_eligible_because"], "volume_then_usd": t["volume_24h_usd"],
                                "volume_now_usd": r["volume_24h_usd"]})
        moves[kind] = {"then": len(was), "now": len(is_), "stayed": len(was & is_), "left": left, "entered": entered}

    def by_class(doc):
        out = {}
        for r in doc["markets"]:
            if r["eligible"]:
                b = out.setdefault(r["class"], {"eligible": 0, "volume_24h_usd": 0.0, "names": []})
                b["eligible"] += 1
                b["volume_24h_usd"] += r["volume_24h_usd"]
                b["names"].append(r["name"])
        for b in out.values():
            b["names"].sort()
        return out

    new = sorted(set(n_rows) - set(t_rows))
    return {
        "eligible_by_class": {"then": by_class(then), "now": by_class(now)},
        "HOME": moves["HOME"], "OUTSIDE": moves["OUTSIDE"],
        "markets": {"then": len(t_rows), "now": len(n_rows),
                    "live_then": sum(not r["delisted"] for r in t_rows.values()),
                    "live_now": sum(not r["delisted"] for r in n_rows.values())},
        "new_listings": [{"market": n, "board": n_rows[n]["board"], "class": n_rows[n]["class"],
                          "underlying": n_rows[n]["underlying"], "delisted": n_rows[n]["delisted"],
                          "volume_24h_usd": n_rows[n]["volume_24h_usd"], "eligible": n_rows[n]["eligible"],
                          "not_eligible_because": n_rows[n]["not_eligible_because"]} for n in new],
        "gone_from_the_lists": sorted(set(t_rows) - set(n_rows)),
        "newly_delisted": sorted(n for n in set(t_rows) & set(n_rows) if n_rows[n]["delisted"] and not t_rows[n]["delisted"]),
        "relisted": sorted(n for n in set(t_rows) & set(n_rows) if t_rows[n]["delisted"] and not n_rows[n]["delisted"]),
        "class_changed": sorted(n for n in set(t_rows) & set(n_rows) if t_rows[n]["class"] != n_rows[n]["class"]),
        "new_boards": sorted({b["board"] for b in now["boards"]} - {b["board"] for b in then["boards"]}),
        "boards_gone": sorted({b["board"] for b in then["boards"]} - {b["board"] for b in now["boards"]}),
        "floor_usd": floor,
    }


def unsure_of(doc: dict) -> dict:
    rows = [r for r in doc["markets"] if r["class"] == "unsure"]
    absent = [r for r in rows if r["underlying"] == ABSENT]
    return {"count": len(rows), "names": sorted(r["name"] for r in rows),
            "live": sorted(r["name"] for r in rows if not r["delisted"]),
            "absent_from_class_table": sorted(r["name"] for r in absent),
            "in_the_table_as_unsure": sorted(r["name"] for r in rows if r["underlying"] != ABSENT),
            "live_over_the_floor": sorted(r["name"] for r in rows if not r["delisted"]
                                          and r["volume_24h_usd"] >= doc["floor_usd"])}


# ── the plain-words diff ───────────────────────────────────────────────────────────────────────────────
def diff_md(rec: dict) -> str:
    then_utc, now_utc_ = rec["compared_with"]["captured_utc"], rec["captured_utc"]
    cmp_, sec, uns = rec["diff"], rec["second_reading"], rec["unsure"]
    L = ["# CENSUS 2 against the first census — who is eligible, then and now", "",
         f"Contract: `{CONTRACT}`, Part A3. Written by `scripts/census_recheck.py`; it fires once.",
         "", f"- first census captured **{then_utc}** — `research_outputs/tierc14/CENSUS.json`, sha256 `{rec['compared_with']['sha256']}`",
         f"- this census captured **{now_utc_}** — raw venue answers: {rec['raw']['source']} `{rec['raw']['folder']}` ({rec['raw']['files']} files)",
         f"- class table `scripts/tierc14_classes.py`, sha256 `{rec['class_table_sha256']}` — "
         + ("the same table the first census used" if rec["class_table_same_as_first_census"] else
            "**NOT the table the first census used**; class changes below may come from the table, not the venue"),
         f"- markets in the venue's lists: {cmp_['markets']['then']} then, {cmp_['markets']['now']} now; live: "
         f"{cmp_['markets']['live_then']} then, {cmp_['markets']['live_now']} now",
         "", "No signal was computed, no panel built, no book changed. Nothing under `research_outputs/tierc14/` was written.",
         "", "## The holiday note", ""]
    L += [rec["holiday_note"], ""]
    if rec["raw"]["source"] != "fetched into":
        L += ["**This run read stored venue answers instead of asking the venue** (`NAIAD_RECHECK_RAW`); the capture "
              "time above is the stored answers' own.", ""]
    L += ["## First reading — TC14's rules, unchanged", "",
          "Eligible = live, not a duplicate of a larger market on the same underlying, 24h volume at least "
          "1,000,000 USD, and either one of TC13's forty-seven on the first board (HOME) or a stock, index-or-fund, "
          "commodity, currency or rates market on a builder board (OUTSIDE).", "",
          "| class | eligible then | eligible now | 24h volume of the eligible then (USD) | now (USD) |", "|---|---:|---:|---:|---:|"]
    t, n = cmp_["eligible_by_class"]["then"], cmp_["eligible_by_class"]["now"]
    for c in sorted(set(t) | set(n)):
        a, b = t.get(c, {"eligible": 0, "volume_24h_usd": 0}), n.get(c, {"eligible": 0, "volume_24h_usd": 0})
        L.append(f"| {c}{' (HOME)' if c == 'crypto' else ''} | {a['eligible']} | {b['eligible']} | {usd(a['volume_24h_usd'])} | {usd(b['volume_24h_usd'])} |")
    L.append(f"| **all** | {sum(x['eligible'] for x in t.values())} | {sum(x['eligible'] for x in n.values())} | "
             f"{usd(sum(x['volume_24h_usd'] for x in t.values()))} | {usd(sum(x['volume_24h_usd'] for x in n.values()))} |")
    L.append("")
    for kind in ("HOME", "OUTSIDE"):
        m = cmp_[kind]
        L += [f"### {kind}: {m['then']} then, {m['now']} now ({m['stayed']} in both)", ""]
        for word, key in (("Entered", "entered"), ("Left", "left")):
            if not m[key]:
                L += [f"{word}: nobody.", ""]
                continue
            L += [f"{word} ({len(m[key])}):", ""]
            for e in m[key]:
                vt = "not listed" if e["volume_then_usd"] is None else usd(e["volume_then_usd"])
                vn = "not listed" if e["volume_now_usd"] is None else usd(e["volume_now_usd"])
                extra = [d for d in e.get("detail", []) if d.startswith("duplicate of")]
                L.append(f"- `{e['market']}` ({e['class']}) — {'; '.join(e['why'])}"
                         + (f" ({'; '.join(extra)})" if extra else "") + f" — 24h volume {vt} then, {vn} now")
            L.append("")
    L += ["### The venue's lists", ""]
    nl = cmp_["new_listings"]
    L.append(f"- new listings since the first census: {len(nl)}" + ("" if nl else " (none)"))
    for e in nl:
        L.append(f"  - `{e['market']}` — class {e['class']}"
                 + (" (ABSENT from the class table, so `unsure`)" if e["underlying"] == ABSENT else f", {e['underlying']}")
                 + f"; 24h volume {usd(e['volume_24h_usd'])}; "
                 + ("eligible" if e["eligible"] else "not eligible: " + "; ".join(e["not_eligible_because"])))
    for word, key in (("gone from the venue's lists", "gone_from_the_lists"), ("delisted since", "newly_delisted"),
                      ("live again after being delisted", "relisted"), ("class changed", "class_changed"),
                      ("new builder boards", "new_boards"), ("builder boards gone", "boards_gone")):
        L.append(f"- {word}: " + (", ".join(f"`{x}`" for x in cmp_[key]) if cmp_[key] else "none"))
    L += ["", "### Class unsure", "",
          f"{uns['count']} market(s) are classed `unsure` and are eligible for nothing: "
          + (", ".join(f"`{x}`" for x in uns["names"]) or "none") + ".",
          f"- absent from the class table (classed `unsure` by rule): " + (", ".join(f"`{x}`" for x in uns["absent_from_class_table"]) or "none"),
          f"- in the table as `unsure`: " + (", ".join(f"`{x}`" for x in uns["in_the_table_as_unsure"]) or "none"),
          f"- live with 24h volume over the floor — these would be candidates if someone classed them: "
          + (", ".join(f"`{x}`" for x in uns["live_over_the_floor"]) or "none"), ""]
    L += ["## Second reading — the first, plus rules (8) and (12)", "",
          f"Eligible under the second reading: HOME {len(sec['eligible']['HOME'])}, OUTSIDE {len(sec['eligible']['OUTSIDE'])} "
          f"(first reading: HOME {len(rec['first_reading']['eligible']['HOME'])}, OUTSIDE {len(rec['first_reading']['eligible']['OUTSIDE'])}).", "",
          "**Rule (8) — a leveraged or inverse fund is a duplicate of its plain fund where the venue lists one.** "
          "The table is in the script: SOXL and SOXS of SMH; KORU of EWY. It applies only when the plain fund is "
          "itself listed and live.", ""]
    for f in sec["funds"]:
        if not f["applied"]:
            L.append(f"- {f['fund']} of {f['plain_fund']}: NOT applied — {f['why']}.")
            continue
        who = ", ".join(f"`{x}`" for x in f["markets"]) or "no live market of that fund"
        L.append(f"- {f['fund']} of {f['plain_fund']}: {who} → duplicate of `{f['kept']}`"
                 + ("" if f["kept_is_eligible"] else f" — NOTE: `{f['kept']}` is itself not eligible ("
                    + "; ".join(f["kept_not_eligible_because"]) + f"; 24h volume {usd(f['kept_volume_24h_usd'])}), "
                    "so under this reading nothing on that underlying is eligible"))
    L += ["", "Left the eligible set under rule (8): " + (", ".join(f"`{x}`" for x in sec["left_under_rule_8"]) or "nobody") + ".", "",
          "**Rule (12) — listing day.** Where the underlying listed after the market's first trade, bars before the "
          "listing day are pre-listing and are not part of the tape. A census reads no tape — no candle was fetched or "
          "cut here — so the day is only recorded beside each market as `tape_starts_at`, for whoever next builds a "
          "tape. The days are the reviewer's, from news reports, and are UNVERIFIED by this script.", ""]
    for e in sec["listing"]:
        if e["market"] is None:
            L.append(f"- {e['ticker_named_by_the_rule']}: {e['matched_by']}; listing day {e['tape_starts_at']} recorded in the table only")
        else:
            L.append(f"- `{e['market']}` ({e['underlying']}): tape starts at **{e['tape_starts_at']}**; bars before it are "
                     f"pre-listing" + ("" if e["matched_by"] == "ticker" else f" — same underlying as {e['ticker_named_by_the_rule']}")
                     + (" — delisted" if e["delisted"] else "") + ("" if e["eligible_first_reading"] else " — not eligible"))
    L += ["", "Rule (12) moves nobody in or out of the eligible set.", ""]
    return "\n".join(L)


def run() -> int:
    import fcntl
    import hashlib
    import json
    import time

    now = now_utc()
    yes, why = is_the_day(now.date())
    if not yes:
        print(f"census_recheck · waiting — {why}; the second census is taken on the first run on a Tuesday-Saturday "
              f"(UTC) that follows a US trading day", flush=True)
        return 0
    for p in (OUT.resolve(),):
        bad = [x for x in ((ROOT / "research_outputs" / "tierc14").resolve(),
                           (Path.home() / ".cache" / "naiad" / "snapshots").resolve()) if p == x or x in p.parents]
        if bad:
            raise Failed(f"refused: the output folder is inside {tilde(bad[0])}")
    if not FIRST.exists():
        raise Failed("research_outputs/tierc14/CENSUS.json is absent — there is nothing to compare with")
    first_bytes = FIRST.read_bytes()
    then = json.loads(first_bytes)

    RAW_HOME.mkdir(parents=True, exist_ok=True)
    with open(RAW_HOME / ".lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise Failed("another census_recheck is running")
        if DONE.exists():
            print("census_recheck · CENSUS_2.json exists — the second census was taken; nothing to do", flush=True)
            return 0
        raw = Path(RAW_GIVEN).expanduser() if RAW_GIVEN else RAW_HOME / now.strftime("%Y%m%dT%H%M%SZ")   # a fresh folder per attempt: a failed capture is never mixed with a later one
        if RAW_GIVEN and not raw.is_dir():
            raise Failed(f"NAIAD_RECHECK_RAW is not a folder: {tilde(raw)}")
        doc = take(raw, fetch=not RAW_GIVEN)

        import tierc14_classes as C
        underlying_of = {k: v[1] for k, v in C.table().items()}
        files = sorted(p for p in raw.iterdir() if p.is_file() and p.name.endswith((".json", ".txt")))
        listing = hashlib.sha256("".join(f"{p.name} {sha(p)}\n" for p in files).encode()).hexdigest()
        cap_t = dt.datetime.strptime(doc["captured_utc"], "%Y-%m-%dT%H:%M:%SZ")
        t_cap = then["captured_utc"]
        # which whole US cash sessions (14:30-21:00 UTC, a weekday that is not a holiday) lie inside the 24 hours read
        held = [str(d) for d in (cap_t.date() - dt.timedelta(days=1), cap_t.date())
                if d.weekday() < 5 and d not in US_CLOSED
                and dt.datetime.combine(d, dt.time(14, 30)) >= cap_t - dt.timedelta(hours=24)
                and dt.datetime.combine(d, dt.time(21, 0)) <= cap_t]
        note = (f"The first census was captured at {t_cap}. 2026-12-25 was Christmas Day: US markets were shut, and a "
                f"24h volume read that evening is a holiday's. Eligibility has a 1,000,000 USD floor on exactly that "
                f"number, so that day's eligible set may be smaller than an ordinary day's, most of all for stocks, "
                f"funds and indices. This census was captured at {doc['captured_utc']}; its 24h volume is the venue's "
                f"dayNtlVlm at that moment — one moment, not an average. ")
        note += (f"The 24 hours before it hold the whole US session of {held[-1]}, a trading day." if held else
                 "The 24 hours before it hold NO whole US trading session (weekend or holiday), so the holiday "
                 "caveat is not lifted by this file.")
        sec = second_reading(doc, underlying_of)
        rec = {
            "contract": CONTRACT, "part": "A3", "script": "scripts/census_recheck.py",
            "captured_utc": doc["captured_utc"],
            "run_utc_day": str(now.date()), "why_this_day": why,
            "raw": {"source": "read, not fetched, from" if RAW_GIVEN else "fetched into", "folder": tilde(raw),
                    "files": len(files), "sha256_of_name_and_sha256_lines": listing},
            "compared_with": {"file": "research_outputs/tierc14/CENSUS.json", "sha256": hashlib.sha256(first_bytes).hexdigest(),
                              "captured_utc": t_cap, "class_table_sha256": then.get("class_table_sha256")},
            "class_table": "scripts/tierc14_classes.py", "class_table_sha256": sha(CLASS_TABLE),
            "class_table_same_as_first_census": sha(CLASS_TABLE) == then.get("class_table_sha256"),
            "census_code": "scripts/tierc14_census.py", "census_code_sha256": sha(ROOT / "scripts" / "tierc14_census.py"),
            "unsure": unsure_of(doc),
            "holiday_note": note, "us_sessions_inside_the_24h_read": held,
            "first_reading": doc,
            "second_reading": sec,
            "diff": compare(then, doc),
            "law": "no signal, no panel, no change to any book; nothing under research_outputs/tierc14/ is written; "
                   "this file is written once",
        }
        if time.time() > T0 + TIME_LIMIT:
            raise TimeoutError("past the time limit before writing")
        OUT.mkdir(parents=True, exist_ok=True)
        atomic(DIFF, diff_md(rec))
        txt = json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
        atomic(DONE, txt)                                  # LAST: its presence is the "done" mark
        d = rec["diff"]
        print(f"census_recheck · CENSUS_2.json written · captured {doc['captured_utc']} · {len(doc['markets'])} markets · "
              f"eligible HOME {d['HOME']['then']} -> {d['HOME']['now']}, OUTSIDE {d['OUTSIDE']['then']} -> {d['OUTSIDE']['now']} "
              f"(second reading {len(sec['eligible']['OUTSIDE'])}) · unsure {rec['unsure']['count']} · sha256 "
              f"{hashlib.sha256(txt.encode()).hexdigest()} · {(time.time() - T0) / 60:.1f} min", flush=True)
    return 0


T0 = 0.0


def main() -> int:
    global T0
    import time
    T0 = time.time()
    lim = f"{TIME_LIMIT / 60:.0f}-minute" if TIME_LIMIT >= 60 else f"{TIME_LIMIT:.0f}-second"
    try:
        return run()
    except Failed as e:
        line = f"census_recheck FAILED: {e}"
    except TimeoutError as e:                              # tierc14_hl.Stalled is a TimeoutError
        line = f"census_recheck FAILED: gave up at the {lim} limit ({e})"
    except RuntimeError as e:                              # tierc14_hl.post after four attempts
        line = f"census_recheck FAILED: the venue could not be reached ({str(e)[:200]})"
    except BaseException as e:                             # noqa: BLE001 — the routine reads the last line
        if isinstance(e, KeyboardInterrupt):
            line = "census_recheck FAILED: interrupted"
        else:
            import traceback
            traceback.print_exc()
            line = f"census_recheck FAILED: {type(e).__name__}: {str(e)[:200]}"
    for p in (DONE.with_name(DONE.name + ".tmp"), DIFF.with_name(DIFF.name + ".tmp")):
        try:
            p.unlink()
        except OSError:
            pass
    print(line + " — no CENSUS_2.json written; the next qualifying run tries again", flush=True)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
