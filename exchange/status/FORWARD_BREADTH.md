# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 0
generated: 2026-12-26T10:05:06Z · this run took 4.4 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 0 row(s) · pin 2026-12-26T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 0 | +0.00 | — | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 0 | +0.00 | — | its own daily sd |
| BINANCE-46 | BREAK | 46 | 0 | +0.00 | — | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 0 | +0.00 | — | its own daily sd |

## Hyperliquid, class by class

this run: appended 0 row(s) · pin 2026-12-26T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 0 | +0.00 | — | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 0 | +0.00 | — | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 0 | +0.00 | — | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 0 | +0.00 | — | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 0 | +0.00 | — | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 0 | +0.00 | — | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 0 | +0.00 | — | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 0 | +0.00 | — | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 0 | +0.00 | — | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 0 | +0.00 | — | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 0 | +0.0 | — | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 0 | +0.00 | — | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 0 | +0.00 | — | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 1 lines · head `97b454cdda5a2c90…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
