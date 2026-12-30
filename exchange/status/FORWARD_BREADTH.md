# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 4 (through 2026-12-29)
generated: 2026-12-30T10:05:06Z · this run took 4.4 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 4 row(s) · pin 2026-12-30T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 4 | +0.92 | +0.27 | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 4 | -0.07 | -0.04 | its own daily sd |
| BINANCE-46 | BREAK | 46 | 4 | -0.22 | -0.26 | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 4 | -2.07 | -0.39 | its own daily sd |

## Hyperliquid, class by class

this run: appended 22 row(s) · pin 2026-12-30T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 4 | +59.6 | +29.9 | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 4 | -11.9 | -7.1 | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 4 | -21.1 | -29.5 | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 4 | -33.0 | +9.7 | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 4 | -0.34 | +0.32 | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 4 | -49.1 | -12.4 | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 4 | -0.12 | -0.18 | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 4 | +0.03 | +0.07 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 4 | -0.16 | +0.03 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 4 | -34.2 | -23.7 | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 4 | +0.00 | +0.00 | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 4 | -14.0 | +7.4 | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 4 | +0.76 | +1.06 | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 4 | -35.9 | -23.3 | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 4 | -0.87 | -1.02 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 4 | +2.82 | +1.99 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 4 | +0.0 | +0.0 | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 4 | +0.00 | +0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 4 | -0.07 | +0.39 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 4 | -43.2 | -15.7 | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 4 | -0.22 | -0.28 | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 4 | +0.50 | +0.49 | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 105 lines · head `8121977514f9f3a3…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
