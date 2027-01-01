# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 6 (through 2026-12-31)
generated: 2027-01-01T10:05:20Z · this run took 4.4 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 4 row(s) · pin 2027-01-01T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 6 | +0.00 | +0.13 | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 6 | -0.07 | -0.06 | its own daily sd |
| BINANCE-46 | BREAK | 46 | 6 | -0.21 | -0.40 | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 6 | -4.21 | -1.61 | its own daily sd |

## Hyperliquid, class by class

this run: appended 22 row(s) · pin 2027-01-01T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 6 | -46.3 | +6.5 | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 6 | -12.7 | -10.3 | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 6 | -20.2 | -46.8 | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 6 | -98.0 | -46.4 | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 6 | +0.13 | +0.30 | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 6 | -82.0 | -3.0 | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 6 | -0.62 | +0.03 | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 6 | +1.11 | +0.44 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 6 | +0.43 | +0.34 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 6 | -67.7 | -2.1 | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 6 | +0.00 | +0.00 | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 6 | -17.7 | +4.4 | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 6 | -1.49 | -3.24 | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 6 | -50.8 | +6.5 | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 6 | +0.77 | +1.99 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 6 | +6.63 | +2.44 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 6 | +0.0 | +0.0 | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 6 | +0.00 | +0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 6 | +0.11 | -0.16 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 6 | -72.9 | -1.5 | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 6 | -0.25 | +0.35 | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 6 | +0.43 | -0.54 | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 157 lines · head `4575a8937fa366d0…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
