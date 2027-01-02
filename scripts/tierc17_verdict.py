#!/usr/bin/env python
"""TIER-C17 · Part F · THE 51 WORDS, from the rebuild's own latched rows, by the contract's rules and nothing else.
The printed figures are compared as decimal numbers, exactly; an end of an interval printed -0.00 is 0."""
import tierc17_audit  # noqa: F401  (first: the log of opened paths)
import json
import sys
from decimal import Decimal as N
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tierc17_latch as LT  # noqa: E402
import tierc17_rules as B  # noqa: E402
import tierc17_toy as T  # noqa: E402

OUT = ROOT / "research_outputs" / "tierc17"
PANELS = ("17", "30", "5")


def low(iv) -> N:
    return N(iv[0]) + 0                                          # -0.00 + 0 = 0.00


def high(iv) -> N:
    return N(iv[1]) + 0


def below(ivs) -> int:
    """How many of the intervals have their high end below 0."""
    return sum(high(v) < 0 for v in ivs)


def lows_at_least(ivs, floor: str) -> bool:
    return all(low(v) >= N(floor) for v in ivs)


def word_check(s17, s30, b17, b30, b5, neighbours, losers, deep) -> str:
    """losers, deep: [(PX_3_0's figure, CLOCK's figure)] on 17 and on 30."""
    if below([s17, s30, b17, b30, b5]) > 0:
        return "STRUCK"
    ok = (lows_at_least([s17, s30], "-0.30") and lows_at_least([b17, b30, b5], "-0.20")
          and all(abs(N(a)) <= N("0.70") * abs(N(c)) for a, c in losers)
          and all(N(a) <= N("0.50") * N(c) for a, c in deep)
          and below(neighbours) == 0)
    return "KEEPS ITS PLACE" if ok else "NOT SHOWN"


def word_floor(ivs) -> str:
    if lows_at_least(ivs, "-0.10"):
        return "NEARLY FREE"
    return "COSTS" if below(ivs) >= 2 else "NOT SHOWN"


def word_take_profit(t17, t30, b17, b30, b5) -> str:
    if below([t17, t30, b17, b30, b5]) == 0 and lows_at_least([b17, b30, b5], "-0.10"):
        return "FREE"
    return "COSTS" if below([b17, b30, b5]) >= 2 else "NOT SHOWN"


def word_trail(ivs, falls, book_falls, flat17) -> str:
    if (below(ivs) == 0 and lows_at_least(ivs, "-0.15") and sum(N(a) <= N(b) for a, b in zip(falls, book_falls)) >= 2
            and N(flat17) >= N("5.0")):
        return "EARNS A PAPER LINE"
    return "COSTS" if below(ivs) >= 2 else "NOT SHOWN"


def word_long_only(ivs, shorts) -> str:
    if below(ivs) == 0 and all(low(v) < 0 for v in shorts):
        return "SHORTS NOT SHOWN TO PAY"
    return "SHORTS PAY" if below(ivs) >= 2 else "NOT SHOWN"


def word_market(ivs) -> str:
    if below(ivs) >= 2:
        return "COSTS"
    return "FREE" if below(ivs) == 0 and lows_at_least(ivs, "-0.10") else "NOT SHOWN"


def words(R: dict) -> dict:
    out = {}
    f = {"s17": R["17.K.PX_3_0.minus_clock"], "s30": R["30.K.PX_3_0.minus_clock"]}
    f.update({f"b{p}": R[f"{p}.B.CHECK.minus_book"] for p in PANELS})
    nb = {f"{p}.K.PX_{K}_0.minus_clock": R[f"{p}.K.PX_{K}_0.minus_clock"] for p in ("17", "30") for K in (2, 4)}
    duo = {m: [(R[f"{p}.K.PX_3_0.{m}"], R[f"{p}.K.CLOCK.{m}"]) for p in ("17", "30")] for m in ("mean_loser_atr", "le_minus3_pct")}
    out["CHECK"] = {"word": word_check(f["s17"], f["s30"], f["b17"], f["b30"], f["b5"], list(nb.values()), duo["mean_loser_atr"],
                                       duo["le_minus3_pct"]),
                    **f, "neighbours": nb, **{f"{m}, PX_3_0 and CLOCK, on 17 and 30": [list(x) for x in v] for m, v in duo.items()}}
    for D in (6, 8, 10, 12, 16):
        iv = {p: R[f"{p}.B.F{D}_P6.minus_check"] for p in PANELS}
        out[f"FLOOR {D}"] = {"word": word_floor(list(iv.values())), "minus_check": iv}
    for X in B.TAKE_PROFIT:
        against = "minus_check" if X in B.CHECK_TP else "minus_book"
        t = {p: R[f"{p}.K.{X}.minus_clock"] for p in ("17", "30")}
        b = {p: R[f"{p}.B.{X}.{against}"] for p in PANELS}
        out[f"TAKE-PROFIT {X}"] = {"word": word_take_profit(t["17"], t["30"], b["17"], b["30"], b["5"]), "minus_clock": t, against: b}
    for m in B.TRAILS:
        iv = {p: R[f"{p}.B.BT{m}.minus_book"] for p in PANELS}
        dd = {p: R[f"{p}.B.BT{m}.max_dd_pct"] for p in PANELS}
        bk = {p: R[f"{p}.B.BOOK.max_dd_pct"] for p in PANELS}
        flat = R[f"17.B.BT{m}.flat_pct"]
        out[f"TRAIL {m}"] = {"word": word_trail(list(iv.values()), list(dd.values()), list(bk.values()), flat), "minus_book": iv,
                             "max_dd_pct": dd, "BOOK.max_dd_pct": bk, "flat_pct on 17": flat}
    iv, sh = {p: R[f"{p}.B.LONG.minus_book"] for p in PANELS}, {p: R[f"{p}.B.SHORT.ci"] for p in PANELS}
    out["LONG-ONLY"] = {"word": word_long_only(list(iv.values()), list(sh.values())), "minus_book": iv, "SHORT.ci": sh}
    for k in ("REG_M", "REG_T", "SH2", "SH3", "SH4"):
        iv = {p: R[f"{p}.B.{k}.minus_book"] for p in PANELS}
        out[k] = {"word": word_market(list(iv.values())), "minus_book": iv}
    return out


def lines(V: dict) -> list:
    """The four lines of the close."""
    tp = {k.split(" ")[1]: v["word"] for k, v in V.items() if k.startswith("TAKE-PROFIT")}
    free = [k for k, w in tp.items() if w == "FREE"]
    n = {w: sum(x == w for x in tp.values()) for w in ("COSTS", "NOT SHOWN")}
    return ["CHECK " + V["CHECK"]["word"] + " · FLOOR " + " · ".join(f"{D} {V[f'FLOOR {D}']['word']}" for D in (6, 8, 10, 12, 16)),
            f"TAKE-PROFIT: {len(free)} FREE ({', '.join(free) or 'none'}) · {n['COSTS']} COSTS · {n['NOT SHOWN']} NOT SHOWN",
            "TRAIL " + " · ".join(f"{m} {V[f'TRAIL {m}']['word']}" for m in B.TRAILS),
            "LONG-ONLY " + V["LONG-ONLY"]["word"] + " · " + " · ".join(f"{k} {V[k]['word']}" for k in ("REG_M", "REG_T", "SH2", "SH3", "SH4"))]


def main() -> int:
    if LT.broken():
        raise SystemExit("REFUSED: a latched file changed")
    V = words(json.loads((OUT / "REBUILD.json").read_text()))
    if len(V) != 51:
        raise SystemExit(f"PART F FAILED: {len(V)} words, not 51")
    (OUT / "VERDICT.json").write_text(T.text_of({"lines": lines(V), "words": V}), encoding="utf-8")
    for k, v in V.items():
        print(f"{k}: {v['word']}  " + json.dumps({a: b for a, b in v.items() if a != 'word'}, ensure_ascii=False))
    print("\n".join(lines(V)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
