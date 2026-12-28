# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 2 (through 2026-12-27)
generated: 2026-12-28T10:52:01Z · this run took 26.4 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 4 row(s) · pin 2026-12-28T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 2 | +0.48 | +0.29 | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 2 | -0.03 | -0.00 | its own daily sd |
| BINANCE-46 | BREAK | 46 | 2 | +0.04 | +0.08 | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 2 | -1.35 | -0.94 | its own daily sd |

## Hyperliquid, class by class

this run: appended 22 row(s) · pin 2026-12-28T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 2 | +32.9 | +23.4 | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 2 | -5.6 | -0.9 | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 2 | +8.5 | +10.9 | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 2 | -33.4 | -20.4 | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 2 | -0.05 | -0.07 | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 2 | -4.7 | -1.2 | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 2 | -0.02 | +0.00 | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 2 | -0.04 | +0.01 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 2 | +0.07 | +0.03 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 2 | -7.6 | -5.0 | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 2 | +0.00 | +0.00 | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 2 | -12.8 | -6.0 | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 2 | +0.11 | +0.15 | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 2 | -10.8 | -10.4 | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 2 | +0.14 | +0.00 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 2 | +0.09 | +0.20 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 2 | +0.0 | +0.0 | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 2 | +0.00 | +0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 2 | +0.01 | -0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 2 | -5.9 | -3.1 | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 2 | +0.01 | +0.00 | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 2 | -0.04 | +0.11 | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 53 lines · head `fd140760c401404e…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
