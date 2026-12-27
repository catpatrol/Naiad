# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 1 (through 2026-12-26)
generated: 2026-12-27T10:05:19Z · this run took 4.5 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 4 row(s) · pin 2026-12-27T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 1 | +0.20 | +0.20 | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 1 | -0.03 | -0.03 | its own daily sd |
| BINANCE-46 | BREAK | 46 | 1 | -0.05 | -0.05 | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 1 | -0.41 | -0.41 | its own daily sd |

## Hyperliquid, class by class

this run: appended 22 row(s) · pin 2026-12-27T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 1 | +9.5 | +9.5 | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 1 | -4.8 | -4.8 | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 1 | -2.4 | -2.4 | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 1 | -13.1 | -13.1 | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 1 | +0.02 | +0.02 | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 1 | -3.5 | -3.5 | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 1 | -0.02 | -0.02 | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 1 | -0.05 | -0.05 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 1 | +0.03 | +0.03 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 1 | -2.6 | -2.6 | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 1 | +0.00 | +0.00 | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 1 | -6.8 | -6.8 | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 1 | -0.03 | -0.03 | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 1 | -0.4 | -0.4 | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 1 | +0.14 | +0.14 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 1 | -0.11 | -0.11 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 1 | +0.0 | +0.0 | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 1 | +0.00 | +0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 1 | +0.02 | +0.02 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 1 | -2.8 | -2.8 | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 1 | +0.01 | +0.01 | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 1 | -0.15 | -0.15 | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 27 lines · head `4001a9918a955c81…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
