# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 3 (through 2026-12-28)
generated: 2026-12-29T10:05:04Z · this run took 4.3 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 4 row(s) · pin 2026-12-29T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 3 | +0.64 | +0.16 | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 3 | -0.03 | +0.00 | its own daily sd |
| BINANCE-46 | BREAK | 46 | 3 | +0.04 | -0.00 | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 3 | -1.67 | -0.32 | its own daily sd |

## Hyperliquid, class by class

this run: appended 22 row(s) · pin 2026-12-29T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 3 | +29.7 | -3.2 | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 3 | -4.8 | +0.8 | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 3 | +8.4 | -0.1 | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 3 | -42.7 | -9.3 | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 3 | -0.65 | -0.61 | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 3 | -36.7 | -32.0 | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 3 | +0.06 | +0.08 | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 3 | -0.03 | +0.01 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 3 | -0.19 | -0.26 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 3 | -10.6 | -2.9 | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 3 | +0.00 | +0.00 | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 3 | -21.4 | -8.6 | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 3 | -0.30 | -0.42 | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 3 | -12.6 | -1.8 | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 3 | +0.14 | +0.00 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 3 | +0.83 | +0.74 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 3 | +0.0 | +0.0 | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 3 | +0.00 | +0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 3 | -0.47 | -0.48 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 3 | -27.5 | -21.6 | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 3 | +0.06 | +0.05 | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 3 | +0.01 | +0.05 | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 79 lines · head `c000abde5db9cdc6…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
