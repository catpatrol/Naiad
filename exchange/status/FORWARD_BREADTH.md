# FORWARD BREADTH — paper books, not trades

first day 2026-12-26 · days elapsed: 5 (through 2026-12-30)
generated: 2026-12-31T10:05:12Z · this run took 4.4 minutes

Paper only: no keys, no orders, no wallet. The Hyperliquid universe is frozen at the census of 2026-12-25; a new listing waits for a new census. A few days of P&L say nothing about a rule.

## Binance, forty-six coins

this run: appended 4 row(s) · pin 2026-12-31T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| BINANCE-46 | TREND BASE long/short | 46 | 5 | -0.13 | -1.05 | its own daily sd |
| BINANCE-46 | TREND BASE long/flat | 46 | 5 | -0.01 | +0.06 | its own daily sd |
| BINANCE-46 | BREAK | 46 | 5 | +0.19 | +0.41 | its own daily sd |
| BINANCE-46 | CARRY-FULL | 46 | 5 | -2.60 | -0.53 | its own daily sd |

## Hyperliquid, class by class

this run: appended 22 row(s) · pin 2026-12-31T08:00:00Z

| panel | stream | markets | days | cumulative P&L | last day | unit |
|---|---|---:|---:|---:|---:|---|
| HL-HOME | TREND BASE long/short | 25 | 5 | -52.8 | -112.4 | raw, in bps of a unit |
| HL-HOME | TREND BASE long/flat | 25 | 5 | -2.4 | +9.5 | raw, in bps of a unit |
| HL-HOME | BREAK | 25 | 5 | +26.6 | +47.6 | raw, in bps of a unit |
| HL-HOME | CARRY-FULL | 25 | 5 | -51.6 | -18.5 | raw, in bps of a unit |
| HL-STOCKS | TREND BASE long/short | 25 | 5 | -0.17 | +0.17 | its own daily sd |
| HL-STOCKS | TREND BASE long/flat | 25 | 5 | -79.0 | -29.9 | raw, in bps of a unit |
| HL-STOCKS | BREAK | 25 | 5 | -0.65 | -0.53 | its own daily sd |
| HL-STOCKS | CARRY-FULL | 25 | 5 | +0.67 | +0.64 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/short | 8 | 5 | +0.08 | +0.24 | its own daily sd |
| HL-INDICES-AND-FUNDS | TREND BASE long/flat | 8 | 5 | -65.6 | -31.3 | raw, in bps of a unit |
| HL-INDICES-AND-FUNDS | BREAK | 8 | 5 | +0.00 | +0.00 | its own daily sd |
| HL-INDICES-AND-FUNDS | CARRY-FULL | 8 | 5 | -22.0 | -8.0 | raw, in bps of a unit |
| HL-COMMODITIES | TREND BASE long/short | 5 | 5 | +1.75 | +0.99 | its own daily sd |
| HL-COMMODITIES | TREND BASE long/flat | 5 | 5 | -57.2 | -21.3 | raw, in bps of a unit |
| HL-COMMODITIES | BREAK | 5 | 5 | -1.22 | -0.35 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/short | 1 | 5 | +4.19 | +1.38 | its own daily sd |
| HL-CURRENCIES | TREND BASE long/flat | 1 | 5 | +0.0 | +0.0 | raw, in bps of a unit |
| HL-CURRENCIES | BREAK | 1 | 5 | +0.00 | +0.00 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/short | 39 | 5 | +0.27 | +0.34 | its own daily sd |
| HL-OUTSIDE | TREND BASE long/flat | 39 | 5 | -71.4 | -28.2 | raw, in bps of a unit |
| HL-OUTSIDE | BREAK | 39 | 5 | -0.60 | -0.38 | its own daily sd |
| HL-OUTSIDE | CARRY-FULL | 39 | 5 | +0.97 | +0.47 | its own daily sd |

No book (no eligible market at the census): HL-RATES.

Unit: where a stream has a history (sealed Binance history; the first reading on Hyperliquid) its P&L is shown in units of that history's daily sd, so +1.0 is one ordinary day's swing. Where it has none the P&L is raw and says so.

- ledger `research_outputs/forward1/LEDGER_BREADTH.jsonl` · 131 lines · head `177328f19b91e2a4…`
- rules `research_outputs/tierc14/SPECS_BREADTH.json` · a changed rule makes this job refuse to run
- each row carries gross, funding and turnover, so any other cost can be applied later
