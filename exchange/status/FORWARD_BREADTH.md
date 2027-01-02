# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 7 (through 2027-01-01)
generated: 2027-01-02T10:05:10Z · this run took 4.4 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 4 row(s) · pin 2027-01-02T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 7 | +0.43 | +0.42 | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 7 | -0.17 | -0.10 | its own daily sd |
| BINANCE-46 | BREAK | 46 | 7 | -0.51 | -0.31 | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 7 | -4.64 | -0.42 | its own daily sd |

## Hyperliquid, class by class

this run: appended 22 row(s) · pin 2027-01-02T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 7 | +6.5 | +52.8 | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 7 | -28.0 | -15.4 | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 7 | -55.7 | -35.4 | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 7 | -122.6 | -24.6 | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 7 | +0.55 | +0.42 | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 7 | -88.8 | -6.8 | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 7 | -0.61 | +0.01 | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 7 | +0.95 | -0.15 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 7 | +0.81 | +0.38 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 7 | -67.7 | +0.0 | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 7 | +0.00 | +0.00 | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 7 | -19.9 | -2.3 | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 7 | -1.68 | -0.19 | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 7 | -48.2 | +2.6 | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 7 | +0.70 | -0.08 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 7 | +6.39 | -0.25 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 7 | +0.0 | +0.0 | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 7 | +0.00 | +0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 7 | +0.44 | +0.33 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 7 | -76.9 | -4.1 | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 7 | -0.26 | -0.01 | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 7 | -0.20 | -0.62 | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 183 lines · head `abb00315fdb58ca3…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
