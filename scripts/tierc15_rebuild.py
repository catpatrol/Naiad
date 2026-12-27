#!/usr/bin/env python
"""TIER-C15 · the assembly of Part B — research_outputs/tierc15/REBUILD.json from parts/b1.json … b5.json.

  ~/venvs/naiad/bin/python -B scripts/tierc15_rebuild.py [--out-dir DIR] [--parts-dir DIR]

Holds: every open row of the contract's tables (66: LG 30 · EV 5 · SC 14 · ST 14 · BK 3) with the target, this
tier's figure, the difference and SAME or DIFFERS; the eighteen sealed answers; the counts of SAME and DIFFERS; the
readings of every part; the sha256 of the ledger, the events file, the parts, the programs (scripts/tierc15_*.py),
the ruler, the box program and the contract.  No wall-clock time and nothing that changes between runs (I6).

It FAILS LOUDLY (exit 1, nothing written) when: a part is missing or is not of the row shape · a row of the
contract is missing, or stands in two parts, or in the wrong part · a part carries a row the contract does not
have · a row's lists differ in length · a row's verdict is not the one its own figures give under the rule
(exact = equal; ±x = |mine − target| <= x + 1e-9; text compared as text) · a sealed answer is missing, is not in
the form asked, or its fingerprint is not the contract's · the row ids of the contract's tables are not the 66 this
program expects · the ruler or the box program does not have its pinned sha256.

This program writes no latch.  After REBUILD.latch exists it refuses to write REBUILD.json in place and writes only
with --out-dir (the rerun of F-15-9); it then hashes the same programs the latched REBUILD.json names, so that a
program written later (Part D) does not change the bytes."""
import tierc15_audit  # noqa: F401  (first: the log of opened paths)
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import tierc15_lib as L

CONTRACT = L.ROOT / "exchange" / "queue" / "2026-12-26_TC15_APOLLO.md"
CONTRACT_SHA = "74a3afe975572f35d80585c24315e978a4558a7ff59a4586f840bf272e30bda8"
LATCH = L.OUT / "REBUILD.latch"

LG = tuple([f"LG{i}" for i in range(1, 11)] + ["LG11a", "LG11b", "LG11c", "LG11d", "LG12", "LG13.2", "LG13.5",
           "LG13.12", "LG13.20", "LG14", "LG15", "LG16a", "LG16b", "LG16c", "LG16d", "LG17a", "LG17b", "LG17c",
           "LG18", "LG19"])
EV = ("EV1", "EV2a", "EV2b", "EV2c", "EV2d")
SC = tuple(f"SC{i}" for i in range(1, 15))
ST = ("ST BREAK F17", "ST BREAK N30", "ST TIDE F17", "ST TIDE N30", "ST SWEEP", "ST BOX-WICK", "ST BOX-DEVIATION",
      "ST BOX-EDGE", "ST NULL", "ST ALWAYS LONG", "ST CARRY-FULL", "ST CARRY-47", "ST EXCESS F17", "ST EXCESS N30")
BK = ("BK1", "BK2", "BK3")
TABLES = (("LG", LG, "b1"), ("EV", EV, "b2"), ("SC", SC, "b3"), ("ST", ST, "b4"), ("BK", BK, "b4"))
ROW_IDS = LG + EV + SC + ST + BK
PART_OF = {rid: part for _, ids, part in TABLES for rid in ids}
STAGES = ("b1", "b2", "b3", "b4", "b5")
SEALED = tuple(f"S{i}" for i in range(1, 19))
N_ROWS = 66
ROW_KEYS = ("what", "target", "tolerance", "mine", "difference", "verdict", "notes")


class Halt(Exception):
    pass


def sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def contract_tables(text: str) -> tuple:
    """(row ids of the open tables in the contract's order with their cells, the sealed ids with question and
    fingerprint) — read from PART B only (from its heading to PART C's)."""
    a = text.index("\n## PART B")
    b = text.index("\n## PART C")
    rows, sealed = {}, {}
    for line in text[a:b].splitlines():
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rid = cells[0]
        if re.fullmatch(r"S\d+", rid):
            if len(cells) != 3:
                raise Halt(f"the contract's sealed row {rid} has {len(cells)} cells, not 3")
            sealed[rid] = {"question": cells[1], "fingerprint": cells[2].strip("`")}
        elif re.match(r"(LG|EV|SC|ST|BK)", rid):
            if rid in rows:
                raise Halt(f"the contract names the row {rid} twice")
            if len(cells) != 4:
                raise Halt(f"the contract's row {rid} has {len(cells)} cells, not 4")
            rows[rid] = {"what": cells[1], "figure": cells[2], "tolerance": cells[3]}
    return rows, sealed


def verdict_of(rid: str, r: dict) -> tuple:
    """(verdict, differences) recomputed from the row's own target, tolerance and mine — the rule of the rows."""
    for k in ROW_KEYS:
        if k not in r:
            raise Halt(f"row {rid}: no '{k}'")
    t, tol, m, d = r["target"], r["tolerance"], r["mine"], r["difference"]
    if not all(isinstance(x, list) for x in (t, tol, m, d)):
        raise Halt(f"row {rid}: target, tolerance, mine and difference must be lists")
    if not (len(t) == len(tol) == len(m) == len(d)) or not t:
        raise Halt(f"row {rid}: {len(t)} targets, {len(tol)} tolerances, {len(m)} figures, {len(d)} differences")
    same, diffs = True, []
    for i, (ti, toli, mi) in enumerate(zip(t, tol, m)):
        if toli != "exact" and (isinstance(toli, bool) or not isinstance(toli, (int, float)) or toli < 0):
            raise Halt(f"row {rid}, figure {i + 1}: tolerance {toli!r} is neither \"exact\" nor a number")
        if isinstance(ti, bool) or isinstance(mi, bool):
            raise Halt(f"row {rid}, figure {i + 1}: a true/false is not a figure")
        if isinstance(ti, str) or isinstance(mi, str) or mi is None or ti is None:
            diffs.append(None)
            same &= (mi is not None and ti is not None and str(ti) == str(mi))
            continue
        if not (isinstance(ti, (int, float)) and isinstance(mi, (int, float))) or not math.isfinite(mi):
            raise Halt(f"row {rid}, figure {i + 1}: target {ti!r} / mine {mi!r} is not a figure")
        dd = mi - ti
        diffs.append(dd)
        same &= (dd == 0) if toli == "exact" else (abs(dd) <= float(toli) + 1e-9)
    v = "SAME" if same else "DIFFERS"
    if r["verdict"] != v:
        raise Halt(f"row {rid}: the part says {r['verdict']}, its own figures give {v}")
    for i, (x, y) in enumerate(zip(d, diffs)):
        if (x is None) != (y is None) or (x is not None and abs(x - y) > 1e-9 * max(1.0, abs(y))):
            raise Halt(f"row {rid}, figure {i + 1}: the part's difference {x!r} is not mine − target = {y!r}")
    return v, diffs


def check_sealed(sid: str, s: dict, want: dict) -> dict:
    for k in ("question", "answer", "full_precision", "fingerprint_of_the_reviewers"):
        if k not in s:
            raise Halt(f"sealed {sid}: no '{k}'")
    if s["fingerprint_of_the_reviewers"] != want["fingerprint"]:
        raise Halt(f"sealed {sid}: the fingerprint is not the contract's")
    if s["question"] != want["question"]:
        raise Halt(f"sealed {sid}: the question is not the contract's, word for word")
    q, ans = want["question"], s["answer"]
    if not isinstance(ans, str):
        raise Halt(f"sealed {sid}: the answer must be text")
    m = re.search(r"(one|two) decimals?$", q)
    if m:
        nd = {"one": 1, "two": 2}[m.group(1)]
        if not re.fullmatch(r"-?\d+\.\d{%d}" % nd, ans):
            raise Halt(f"sealed {sid}: '{ans}' is not a figure with {nd} decimal(s)")
    elif not re.fullmatch(r"\d+", ans):
        raise Halt(f"sealed {sid}: '{ans}' is not a count in digits only")
    return s


def assemble(parts_dir: Path, programs: list | None) -> dict:
    if sha(CONTRACT) != CONTRACT_SHA:
        raise Halt(f"{CONTRACT} does not have the sha256 {CONTRACT_SHA}")
    if sha(L.ROOT / "scripts" / "tierc13_ruler.py") != L.RULER_SHA:
        raise Halt("the ruler does not have its pinned sha256")
    if sha(L.BX_PATH) != L.BX_SHA:
        raise Halt("the box program's working copy does not have its pinned sha256")
    c_rows, c_sealed = contract_tables(CONTRACT.read_text(encoding="utf-8"))
    if tuple(c_rows) != ROW_IDS:
        raise Halt(f"the contract's tables give {len(c_rows)} rows, not the {len(ROW_IDS)} this program expects: "
                   f"{sorted(set(c_rows) ^ set(ROW_IDS)) or 'another order'}")
    if tuple(c_sealed) != SEALED:
        raise Halt(f"the contract's sealed table gives {list(c_sealed)}")
    per_table = {name: len(ids) for name, ids, _ in TABLES}
    if len(ROW_IDS) != N_ROWS or len(set(ROW_IDS)) != N_ROWS:
        raise Halt(f"{len(ROW_IDS)} row ids, not {N_ROWS}")

    parts = {}
    for st in STAGES:
        p = parts_dir / f"{st}.json"
        if not p.exists():
            raise Halt(f"the part {p} is missing")
        obj = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(obj, dict) or not isinstance(obj.get("rows"), dict) or not isinstance(obj.get("readings"), list):
            raise Halt(f"{p}: not of the shape {{\"rows\": {{…}}, \"readings\": […]}}")
        parts[st] = obj

    found = {}
    for st in STAGES:
        for rid, r in parts[st]["rows"].items():
            if rid not in PART_OF:
                raise Halt(f"parts/{st}.json carries the row '{rid}', which the contract's tables do not have")
            if rid in found:
                raise Halt(f"the row {rid} stands in parts/{found[rid]}.json and in parts/{st}.json")
            if PART_OF[rid] != st:
                raise Halt(f"the row {rid} belongs to parts/{PART_OF[rid]}.json, not parts/{st}.json")
            found[rid] = st
    missing = [rid for rid in ROW_IDS if rid not in found]
    if missing:
        raise Halt(f"{len(missing)} row(s) missing: {', '.join(missing)}")

    rows, counts = {}, {"SAME": 0, "DIFFERS": 0}
    by_table = {name: {"rows": len(ids), "SAME": 0, "DIFFERS": 0} for name, ids, _ in TABLES}
    for name, ids, st in TABLES:
        for rid in ids:
            r = parts[st]["rows"][rid]
            v, _ = verdict_of(rid, r)
            counts[v] += 1
            by_table[name][v] += 1
            rows[rid] = {"part": st, "what": r["what"], "target": r["target"], "tolerance": r["tolerance"],
                         "mine": r["mine"], "difference": r["difference"], "verdict": v, "notes": r["notes"],
                         "the_contracts_cell": c_rows[rid]}
    if counts["SAME"] + counts["DIFFERS"] != N_ROWS or len(rows) != N_ROWS:
        raise Halt("the rows do not add up to 66")

    sealed_in = parts["b5"].get("sealed")
    if not isinstance(sealed_in, dict):
        raise Halt("parts/b5.json has no 'sealed'")
    if sorted(sealed_in) != sorted(SEALED):
        raise Halt(f"parts/b5.json: sealed answers {sorted(set(sealed_in) ^ set(SEALED))} missing or not asked")
    sealed = {sid: check_sealed(sid, sealed_in[sid], c_sealed[sid]) for sid in SEALED}

    if programs is None:
        programs = sorted(p.name for p in (L.ROOT / "scripts").glob("tierc15_*.py"))
    for must in ("tierc15_audit.py", "tierc15_lib.py", "tierc15_ledger.py", "tierc15_events.py", "tierc15_sealed.py",
                 "tierc15_rebuild.py"):
        if must not in programs:
            raise Halt(f"scripts/{must} is not among the programs")
    for name in programs:
        if not (L.ROOT / "scripts" / name).exists():
            raise Halt(f"scripts/{name} is missing")
    for p in (L.LEDGER, L.EVENTS):
        if not p.exists():
            raise Halt(f"{p} is missing")

    readings = {st: parts[st]["readings"] for st in STAGES}
    other = {st: parts[st]["other_readings"] for st in STAGES if "other_readings" in parts[st]}
    return {
        "what": "TIER-C15 Part B, the rebuild written blind: every open row against the reviewer's figure as the "
                "contract prints it, and the eighteen sealed answers",
        "verdict_line": f"REBUILD (before the comparison): {counts['SAME']} of {N_ROWS} SAME",
        "counts": {"rows": N_ROWS, "SAME": counts["SAME"], "DIFFERS": counts["DIFFERS"],
                   "rows_per_table_in_the_contract": per_table, "by_table": by_table,
                   "differs": [rid for rid in ROW_IDS if rows[rid]["verdict"] == "DIFFERS"]},
        "row_order": list(ROW_IDS),
        "rows": rows,
        "sealed": sealed,
        "sealed_answers": {sid: sealed[sid]["answer"] for sid in SEALED},
        "readings": readings,
        "other_readings": other,
        "rule": "SAME = every figure of the cell inside its tolerance: exact = equal; ±x = |mine − target| <= x + "
                "1e-9, the full-precision figure against the target as printed; text compared as text",
        "sha256": {
            "contract": CONTRACT_SHA,
            "LEDGER_TC15.csv": sha(L.LEDGER),
            "SWEEP_EVENTS_TC15.csv": sha(L.EVENTS),
            "parts": {f"{st}.json": sha(parts_dir / f"{st}.json") for st in STAGES},
            "programs": {name: sha(L.ROOT / "scripts" / name) for name in programs},
            "the_ruler scripts/tierc13_ruler.py": L.RULER_SHA,
            "the_box_program engine_2635bf0/setups/_box.py": L.BX_SHA,
        },
    }


def main(argv) -> int:
    out_dir = Path(argv[argv.index("--out-dir") + 1]) if "--out-dir" in argv else None
    parts_dir = Path(argv[argv.index("--parts-dir") + 1]) if "--parts-dir" in argv else L.PARTS
    programs = None
    try:
        if LATCH.exists():
            if out_dir is None:
                raise Halt("REBUILD.latch exists: REBUILD.json does not change after the latch; "
                           "a rerun is written with --out-dir")
            latched = json.loads((L.OUT / "REBUILD.json").read_text(encoding="utf-8"))
            programs = sorted(latched["sha256"]["programs"])
        obj = assemble(parts_dir, programs)
    except Halt as e:
        print(f"HALT: {e}", file=sys.stderr)
        return 1
    path = (out_dir or L.OUT) / "REBUILD.json"
    digest = L.R.dump(obj, path)
    c = obj["counts"]
    print("rows per table in the contract: " + " · ".join(f"{k} {v}" for k, v in c["rows_per_table_in_the_contract"].items())
          + f" · in all {c['rows']}")
    print(obj["verdict_line"] + f" · DIFFERS {c['DIFFERS']}" + (": " + ", ".join(c["differs"]) if c["differs"] else ""))
    print("sealed: " + " · ".join(f"{k} {v}" for k, v in obj["sealed_answers"].items()))
    print(f"wrote {path}  sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
