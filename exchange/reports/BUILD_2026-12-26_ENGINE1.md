# BUILD 2026-12-26 · ENGINE-1 — the core, the twin and the call log

executor HEPHAESTUS · contract `exchange/queue/2026-12-25_ENGINE1_APOLLO.md` · engine repository `~/NaiadEngine` at `3df859a` (local, no remote) · frozen ruler sha256 `b38210637491ba47…`

**BRIDGE HOLDS. The new engine, fed the sealed tapes one closed candle at a time, lands on the audited ruler's numbers to the last printed digit, and on TC14's Hyperliquid numbers to ten decimals. The reviewer's ENGINE-0 figures reproduce blind, 91 rows of 91. Paper books are open from 2026-12-26. Nothing is live: no key, no account, no wallet, no order path exists, and `live` prints NOT BUILT.**

## 1. The answers

| question | answer | what it rests on |
|---|---|---|
| Does the engine equal the audited ruler? | **BRIDGE HOLDS** | 15,988 bells of the sealed seventeen replayed bar by bar through the tick: TREND BASE Sharpe 0.958172659, BREAK 1.739148539, the ruler's own; largest daily difference 1.4e-17; wishes differ from the ruler's signals by 0 on every coin-bar |
| Does it reproduce TC14 on the venue? | **yes, to ten decimals** | RULER books on `hl_20261225`, the seventeen, 2026, TC14's coin-bar rule: 1.0761484194 and 1.4490646783, `REPLAY.json`'s Hyperliquid Sharpes |
| The blind audit of the reviewer's numbers | **91 of 91 rows within tolerance** | DIFFERS rows: none. Builder's numbers written and hashed before any target was read |
| First day of the paper books | **2026-12-26** | page 1 of the logbook is the bell of 2026-12-26T00:00:00Z; see the note in section 6 |
| Fixtures | **14/14 GREEN** | fourteen, each with its deliberate break shown |

What this is, in one paragraph: a small program in its own folder, `~/NaiadEngine`, that wakes at each 4-hour close, asks six rule-modules what they wish to hold, mixes the wishes into positions by fixed shares, lets a toy broker fill them on paper at the close for 5 bps, and writes one page of a chained logbook. Beside it: a daily job that keeps four families of paper books, and a command with which the operator records a RANGE or TREND call that is scored later and moves no money.

Two things the reader should know before the rest: (1) page 1 of the real logbook was written earlier than intended, by a defect that is described and fixed in section 6; (2) four independent checkers attacked the build before publication and found real defects, which were fixed and are listed in section 9.

## 2. What was built, part by part

**Part 0 — the gate.** Folder, commit `602fa81`, branch and the absence of `~/NaiadEngine` checked; the contract filed verbatim in the queue.

**Part A — tying down.** A1: the twelve rulings written to `research_outputs/engine1/RULINGS_2026-12-25b.md`; rule 12's bar counts reproduce (151, 141, 81, 72). A2: the sealed Hyperliquid snapshot `hl_20261225` copied to the LaCie and re-read against its seal — 435 files, 18,112,013 bytes, no mismatch, three passes. A3: `scripts/census_recheck.py`, the one-time second census; it waits for a Tuesday-to-Saturday that follows a US trading day (first such day: 2026-12-29), writes `CENSUS_2.json` and `CENSUS_DIFF.md` once, and afterwards exits at once.

**Part B — the core.** The tape reader (closed candles only, sealed snapshots checked before every read, zero-trade candles treated as missing); six attachments — TIDE and BREAK call the frozen ruler's own functions, SWEEP and three BOX setups are written from the reviewer's text; the mixer; the toy broker; the chained logbook; the tick that joins them. The frozen ruler is a byte-identical copy, its sha256 checked at every start, together with every setup's fingerprint and the frozen configuration.

**Part C — the blind audit.** The reviewer's 91 ENGINE-0 numbers recomputed by the engine's own code, written and hashed before the targets were opened, then compared (section 4).

**Part D — the twin and the call log.** Thirteen paper streams in four families; the `call` command; the score page; the operator's page `~/NaiadEngine/docs/OPERATOR.md` (section 5).

**Part E — one live tick and the daily job.** Page 1 at the bell of 2026-12-26T00:00Z; the job `engine_twin` and the job `census_recheck` added to the routine's registry, neither required (sections 6 and 7).

**Part F — this report.** Fourteen fixtures, each with its break shown (section 8); four independent checkers (section 9).

## 3. The bridge and the two-ways check

**The bridge (F-E1-1).** Two books that each hold one attachment at the ruler's own size were run through the tick on the sealed seventeen coins, 15,988 bells, one at a time. Their daily results against the ruler's own: largest difference 1.4e-17 on any day. Sharpe of the trend base 0.958172659 (ruler 0.958172659), of BREAK 1.739148539 (ruler 1.739148539). Before that, wish against signal on every coin-bar: largest difference 0. Shift the signal by one bar and the Sharpes become 0.974 and 1.578 — the check fails as it should.

**The venue (F-E1-2).** The same two books on Hyperliquid's sealed tapes, the seventeen, 2026, with TC14's rule for which coin-bars count: 1.0761484194 and 1.4490646783, the numbers in TC14's `REPLAY.json`.

**Two ways (F-E1-8).** T-1 and T-2 through the tick, 15,988 bells on the sealed home five, against a separate vectorised calculation of the mixer and the broker written for the test: largest difference 6.9e-18. One checker wrote a third implementation from the contract's sentences alone and ran it on Hyperliquid's tapes: positions identical, results within 8.7e-19. Against B × the ruler-convention series the books differ by design (the 10 % band, and the count of coins taken at the bell rather than on the earning bar): largest daily difference 0.0034 (T-1) and 0.0056 (T-2); Sharpe 1.156 here against 1.109 there for T-1, 1.601 against 1.540 for T-2; swing a year 19.9 % and 19.8 % against the 20 % target. The count of valid coins changes on five bars (2020-04-12, 2020-06-30, 2020-09-09, 2021-04-18, 2021-05-20).

**Sizing, declared and not searched.** 20 % swing a year, 10 % band, 60 / 40, 5 bps:

| constant | value | from |
|---|---:|---|
| kappa TIDE = 1 ÷ sd of the trend base's daily panel P&L | 69.6278 (sd 0.01436) | home five, `fwd_20261225`, past warm-up 1,300 |
| kappa BREAK | 113.9748 (sd 0.00877) | same |
| B of T-1 (TIDE alone) | 0.010468 (B × kappa = 0.7289) | 0.20 ÷ (book sd × √365) |
| B of T-2 (TIDE 60 / BREAK 40) | 0.011967 (book sd × √365 = 16.71) | same |

The same books replayed on Hyperliquid's sealed tapes (about 5,000 bars a coin; a unit for reading the status page, not a result of record):

| stream | days | swing a year | Sharpe on that history |
|---|---:|---:|---:|
| R-ALWAYS · BOX-DEVIATION | 734 | 1.7 % | +0.16 |
| R-ALWAYS · BOX-EDGE | 734 | 15.3 % | -1.12 |
| R-ALWAYS · BOX-WICK | 734 | 3.5 % | -0.84 |
| R-ALWAYS · SWEEP | 734 | 16.8 % | -0.27 |
| T-1 | 617 | 21.2 % | +0.74 |
| T-2 | 617 | 20.7 % | +1.18 |

## 4. The blind audit — every row

Protocol: `AUDIT_BLIND.json` (sha256 `fc59b8ee786e2000a8a18eb6164af2565e88855a40beb84320144f1dd053e9d6`) was written and its sha256 printed before the targets file was opened; the comparison is `AUDIT.json` (sha256 `ceb633e99df0d03016a0d1368429c77c63741d971e1c461a84bb6a5bb1b870cd`). Tolerances as the contract states them.

| row | target | builder | difference | tolerance | word |
|---|---:|---:|---:|---|---|
| C1.01 · sd of d(s_T) | 0.01436 | 0.01436 | +0.0000 | ±1 % | PASS |
| C1.02 · sd of d(s_B) | 0.00877 | 0.00877 | +0.0000 | ±1 % | PASS |
| C1.03 · TIDE ALONE: sd(d) x sqrt(365) | 0.2744 | 0.2744 | -0.0000 | ±1 % | PASS |
| C1.04 · TIDE ALONE: B = 0.20 / that | 0.7290 | 0.7289 | -0.0001 | ±1 % | PASS |
| C1.05 · TIDE ALONE: Sharpe | 1.1100 | 1.1094 | -0.0006 | ±0.03 | PASS |
| C1.06a · exposure, sum over coins: mean | 0.3100 | 0.3058 | -0.0042 | ±0.5 point (0.005) | PASS |
| C1.06b · exposure, sum over coins: median | 0.2900 | 0.2943 | +0.0043 | ±0.5 point (0.005) | PASS |
| C1.06c · exposure, sum over coins: 95th percentile | 0.5500 | 0.5498 | -0.0002 | ±0.5 point (0.005) | PASS |
| C1.06d · exposure, sum over coins: max | 0.9600 | 0.9600 | -0.0000 | ±0.5 point (0.005) | PASS |
| C1.06e · exposure: share of bars above 1 | 0.00000 | 0.00000 | +0.0000 | ±0.5 point (0.005) | PASS |
| C1.07a · signed sum: 5th percentile | -0.4300 | -0.4322 | -0.0022 | ±0.5 point (0.005) | PASS |
| C1.07b · signed sum: 95th percentile | 0.4900 | 0.4872 | -0.0028 | ±0.5 point (0.005) | PASS |
| C1.07c · signed sum: min | -0.7700 | -0.7707 | -0.0007 | ±0.5 point (0.005) | PASS |
| C1.07d · signed sum: max | 0.9600 | 0.9600 | -0.0000 | ±0.5 point (0.005) | PASS |
| C1.08a · largest coin, all bars: median | 0.1000 | 0.1034 | +0.0034 | ±0.5 point (0.005) | PASS |
| C1.08b · largest coin, all bars: 95th percentile | 0.2400 | 0.2361 | -0.0039 | ±0.5 point (0.005) | PASS |
| C1.08c · largest coin, all bars: max | 0.6500 | 0.6499 | -0.0001 | ±0.5 point (0.005) | PASS |
| C1.09a · largest coin, bars with all five valid: median | 0.1000 | 0.09939 | -0.0006 | ±0.5 point (0.005) | PASS |
| C1.09b · largest coin, bars with all five valid: 95th percentile | 0.1900 | 0.1889 | -0.0011 | ±0.5 point (0.005) | PASS |
| C1.09c · largest coin, bars with all five valid: max | 0.2700 | 0.2718 | +0.0018 | ±0.5 point (0.005) | PASS |
| C1.10a · change per coin per bell: share of coin-bells with a change | 0.9050 | 0.9055 | +0.0005 | ±0.5 point (0.005) | PASS |
| C1.10b · change per coin per bell: median when non-zero, % of equity | 0.3170 | 0.3173 | +0.0003 | ±0.5 point | PASS |
| C1.11a · turnover a year (mean per bell of the sum over coins x 2,190) | 57.50 | 57.51 | +0.0093 | ±1 % | PASS |
| C1.11b · fees at 4.5 bps, % a year | 2.5900 | 2.5879 | -0.0021 | ±0.5 point | PASS |
| C1.12a · worst day, % | -6.2000 | -6.1587 | +0.0413 | ±0.5 point | PASS |
| C1.12b · worst week, % | -4.8000 | -4.8380 | -0.0380 | ±0.5 point | PASS |
| C1.12c · best week, % | 11.80 | 11.85 | +0.0475 | ±0.5 point | PASS |
| C1.12d · deepest drawdown of the summed B x d, % | 17.90 | 17.89 | -0.0095 | ±0.5 point | PASS |
| C1.12e · mean year, % | 22.20 | 22.19 | -0.0113 | ±0.5 point | PASS |
| C1.12f · weeks positive, % | 42.20 | 42.41 | +0.2069 | ±0.5 point | PASS |
| C1.13 · median unit on valid coin-bars | 0.5900 | 0.5879 | -0.0021 | ±1 % | PASS |
| C1.14a · TIDE 60 / BREAK 40: Sharpe | 1.5400 | 1.5402 | +0.0002 | ±0.03 | PASS |
| C1.14b · TIDE 60 / BREAK 40: sd(d) x sqrt(365) | 16.71 | 16.71 | +0.0025 | ±1 % | PASS |
| C1.14c · TIDE 60 / BREAK 40: B | 0.01200 | 0.01197 | -0.0000 | ±1 % | PASS |
| C1.15a · exposure, sum over coins: mean | 0.2800 | 0.2806 | +0.0006 | ±0.5 point (0.005) | PASS |
| C1.15c · exposure, sum over coins: 95th percentile | 0.6300 | 0.6308 | +0.0008 | ±0.5 point (0.005) | PASS |
| C1.15d · exposure, sum over coins: max | 0.9800 | 0.9797 | -0.0003 | ±0.5 point (0.005) | PASS |
| C1.15t · TIDE 60 / BREAK 40: turnover a year | 53.20 | 53.17 | -0.0346 | ±1 % | PASS |
| C1.16a · worst day, % | -7.0000 | -7.0368 | -0.0368 | ±0.5 point | PASS |
| C1.16b · worst week, % | -7.6000 | -7.5624 | +0.0376 | ±0.5 point | PASS |
| C1.16d · deepest drawdown of the summed B x d, % | 17.00 | 17.04 | +0.0398 | ±0.5 point | PASS |
| C1.16f · weeks positive, % | 44.40 | 44.70 | +0.2991 | ±0.5 point | PASS |
| C1.17 band 0.00 · dead-band 0.00: Sharpe | 1.1090 | 1.1094 | +0.0004 | ±0.03 | PASS |
| C1.18 band 0.00 · dead-band 0.00: turnover in units x 2,190 | 78.50 | 78.46 | -0.0397 | ±1 % | PASS |
| C1.19 band 0.00 · dead-band 0.00: share of coin-bells on which held changes, % | 95.20 | 95.22 | +0.0247 | ±0.5 point | PASS |
| C1.17 band 0.02 · dead-band 0.02: Sharpe | 1.1130 | 1.1128 | -0.0002 | ±0.03 | PASS |
| C1.18 band 0.02 · dead-band 0.02: turnover in units x 2,190 | 76.60 | 76.58 | -0.0221 | ±1 % | PASS |
| C1.19 band 0.02 · dead-band 0.02: share of coin-bells on which held changes, % | 58.20 | 58.20 | +0.0013 | ±0.5 point | PASS |
| C1.17 band 0.05 · dead-band 0.05: Sharpe | 1.1320 | 1.1321 | +0.0001 | ±0.03 | PASS |
| C1.18 band 0.05 · dead-band 0.05: turnover in units x 2,190 | 65.60 | 65.60 | +0.0018 | ±1 % | PASS |
| C1.19 band 0.05 · dead-band 0.05: share of coin-bells on which held changes, % | 36.30 | 36.33 | +0.0344 | ±0.5 point | PASS |
| C1.17 band 0.10 · dead-band 0.10: Sharpe | 1.1590 | 1.1588 | -0.0002 | ±0.03 | PASS |
| C1.18 band 0.10 · dead-band 0.10: turnover in units x 2,190 | 52.20 | 52.24 | +0.0394 | ±1 % | PASS |
| C1.19 band 0.10 · dead-band 0.10: share of coin-bells on which held changes, % | 19.60 | 19.61 | +0.0147 | ±0.5 point | PASS |
| C1.17 band 0.20 · dead-band 0.20: Sharpe | 1.1690 | 1.1689 | -0.0001 | ±0.03 | PASS |
| C1.18 band 0.20 · dead-band 0.20: turnover in units x 2,190 | 38.00 | 38.05 | +0.0461 | ±1 % | PASS |
| C1.19 band 0.20 · dead-band 0.20: share of coin-bells on which held changes, % | 9.1000 | 9.1258 | +0.0258 | ±0.5 point | PASS |
| C2 SWEEP ALL17 Sharpe · SWEEP · ALL17 · Sharpe | -0.7300 | -0.7323 | -0.0023 | ±0.03 | PASS |
| C2 SWEEP ALL17 Sharpe before costs · SWEEP · ALL17 · Sharpe before costs | -0.5400 | -0.5350 | +0.0050 | ±0.03 | PASS |
| C2 BOX-WICK ALL17 Sharpe · BOX-WICK · ALL17 · Sharpe | -0.7500 | -0.7534 | -0.0034 | ±0.03 | PASS |
| C2 BOX-WICK ALL17 Sharpe before costs · BOX-WICK · ALL17 · Sharpe before costs | -0.6300 | -0.6301 | -0.0001 | ±0.03 | PASS |
| C2 BOX-WICK ALL17 trades · BOX-WICK · ALL17 · trades | 704 | 704 | +0.0000 | exact | PASS |
| C2 BOX-WICK ALL17 winners · BOX-WICK · ALL17 · winners, % | 38.40 | 38.35 | -0.0477 | ±0.5 point | PASS |
| C2 BOX-DEVIATION ALL17 Sharpe · BOX-DEVIATION · ALL17 · Sharpe | -0.5800 | -0.5806 | -0.0006 | ±0.03 | PASS |
| C2 BOX-DEVIATION ALL17 Sharpe before costs · BOX-DEVIATION · ALL17 · Sharpe before costs | -0.4800 | -0.4843 | -0.0043 | ±0.03 | PASS |
| C2 BOX-DEVIATION ALL17 trades · BOX-DEVIATION · ALL17 · trades | 307 | 307 | +0.0000 | exact | PASS |
| C2 BOX-DEVIATION ALL17 winners · BOX-DEVIATION · ALL17 · winners, % | 41.70 | 41.69 | -0.0062 | ±0.5 point | PASS |
| C2 BOX-EDGE ALL17 Sharpe · BOX-EDGE · ALL17 · Sharpe | -0.8000 | -0.7964 | +0.0036 | ±0.03 | PASS |
| C2 BOX-EDGE ALL17 Sharpe before costs · BOX-EDGE · ALL17 · Sharpe before costs | -0.7100 | -0.7141 | -0.0041 | ±0.03 | PASS |
| C2 BOX-EDGE ALL17 trades · BOX-EDGE · ALL17 · trades | 1,231 | 1,231 | +0.0000 | exact | PASS |
| C2 BOX-EDGE ALL17 winners · BOX-EDGE · ALL17 · winners, % | 44.40 | 44.35 | -0.0458 | ±0.5 point | PASS |
| C2 established ALL17 · share of coin-bars past warm-up with an ESTABLISHED box · ALL17 | 0.6460 | 0.6462 | +0.0002 | ±0.5 point (0.005) | PASS |
| C3 rank correlation ALL17 · rank correlation of efficiency with efficiency 55 bars later · ALL17 (3244 pairs) | -0.02300 | -0.02281 | +0.0002 | ±0.03 | PASS |
| C3 tercile low · efficiency, lower tercile over coin-bars past warm-up · ALL17 | 0.07910 | 0.07911 | +0.0000 | ±1 % | PASS |
| C3 tercile high · efficiency, upper tercile over coin-bars past warm-up · ALL17 | 0.1767 | 0.1767 | +0.0000 | ±1 % | PASS |
| C2 SWEEP NEW30 Sharpe · SWEEP · NEW30 · Sharpe | -0.8600 | -0.8647 | -0.0047 | ±0.03 | PASS |
| C2 SWEEP NEW30 Sharpe before costs · SWEEP · NEW30 · Sharpe before costs | -0.6800 | -0.6789 | +0.0011 | ±0.03 | PASS |
| C2 BOX-WICK NEW30 Sharpe · BOX-WICK · NEW30 · Sharpe | -0.4700 | -0.4698 | +0.0002 | ±0.03 | PASS |
| C2 BOX-WICK NEW30 Sharpe before costs · BOX-WICK · NEW30 · Sharpe before costs | -0.3600 | -0.3571 | +0.0029 | ±0.03 | PASS |
| C2 BOX-WICK NEW30 trades · BOX-WICK · NEW30 · trades | 1,212 | 1,212 | +0.0000 | exact | PASS |
| C2 BOX-WICK NEW30 winners · BOX-WICK · NEW30 · winners, % | 36.70 | 36.72 | +0.0162 | ±0.5 point | PASS |
| C2 BOX-DEVIATION NEW30 Sharpe · BOX-DEVIATION · NEW30 · Sharpe | -0.2500 | -0.2543 | -0.0043 | ±0.03 | PASS |
| C2 BOX-DEVIATION NEW30 Sharpe before costs · BOX-DEVIATION · NEW30 · Sharpe before costs | -0.1600 | -0.1585 | +0.0015 | ±0.03 | PASS |
| C2 BOX-DEVIATION NEW30 trades · BOX-DEVIATION · NEW30 · trades | 540 | 540 | +0.0000 | exact | PASS |
| C2 BOX-DEVIATION NEW30 winners · BOX-DEVIATION · NEW30 · winners, % | 36.90 | 36.85 | -0.0481 | ±0.5 point | PASS |
| C2 BOX-EDGE NEW30 Sharpe · BOX-EDGE · NEW30 · Sharpe | -0.6400 | -0.6448 | -0.0048 | ±0.03 | PASS |
| C2 BOX-EDGE NEW30 Sharpe before costs · BOX-EDGE · NEW30 · Sharpe before costs | -0.5800 | -0.5831 | -0.0031 | ±0.03 | PASS |
| C2 BOX-EDGE NEW30 trades · BOX-EDGE · NEW30 · trades | 2,057 | 2,057 | +0.0000 | exact | PASS |
| C2 BOX-EDGE NEW30 winners · BOX-EDGE · NEW30 · winners, % | 43.10 | 43.12 | +0.0211 | ±0.5 point | PASS |
| C2 established NEW30 · share of coin-bars past warm-up with an ESTABLISHED box · NEW30 | 0.6710 | 0.6713 | +0.0003 | ±0.5 point (0.005) | PASS |
| C3 rank correlation NEW30 · rank correlation of efficiency with efficiency 55 bars later · NEW30 (5826 pairs) | -0.06100 | -0.06129 | -0.0003 | ±0.03 | PASS |

Where the contract left the tolerance class open the builder chose one; every such row also passes the stricter class: C1.10b and C1.11b (small percentages, classed ±0.5 point), the two C3 rank correlations (classed ±0.03), the dead-band Sharpes (±0.03), exposures (±0.005). Weeks are whole Monday-to-Sunday weeks. No number was tuned to meet a target: the first comparison was 91 of 91. After the checkers' fixes the audit was rerun and both files came out byte-identical (F-E1-12).

The readings of the reviewer's C2 text that his trade counts decide (704, 307, 1,231 reproduce exactly): an entry may happen on the bar of an exit; age is 0 on the entry bar; a box is not ESTABLISHED on its dying bar; a new box may be born on the bar after a death. Readings his counts cannot decide, taken by the builder and confirmed bar for bar by a checker's independent implementation on six coins: an opposite entry flips the position and counts as two trades; a same-side entry resets the age; BOX-EDGE's zone needs the close inside the box.

## 5. The twin and the call log

**The books.** Thirteen streams, all on Hyperliquid's tape, all paper. **T-1**: TIDE alone on BTC, ETH, SOL, NEAR, ZEC, sized to a 20 % swing a year. **T-2**: TIDE 60 %, BREAK 40 % by risk, same coins, same target. **R-ALWAYS** (four streams — SWEEP, BOX-WICK, BOX-DEVIATION, BOX-EDGE): the range setups always on, on the 25 home coins; this is the control. **R-OPERATOR** (four streams): the same four, awake only on a coin under a RANGE call. **R-OPERATOR-TWIN** (three streams): the three BOX setups under a call, where the box also dies on three closes in a row outside it. Each stream gets one row per closed UTC day in a chained ledger: gross, funding, turnover, cost, net.

**Calls change nothing in T-1 and T-2.** Proven on 240 bells with and without 29 scratch calls: their pages are byte-identical (F-E1-11). R-OPERATOR is zero without calls and non-zero with them.

**The three commands.** The operator's page gives the exact text; in short:

- `~/NaiadEngine/bin/naiad status` prints two pages: the paper twin (last bell, tape age, whether the chains are intact, what each book holds, each book's result since the first day) and the score of the calls, which begins and ends with the sentence *A few calls prove nothing.*
- `~/NaiadEngine/bin/naiad call BTC RANGE <low> <high>` reads the call back in plain words — coin, state, box, days, first bell and end in Buenos Aires time, and that it is paper — and records it only when the operator types `yes` at a real terminal. Other forms: no box (the 55-bar channel is taken), `--days N`, `ALL`, `TREND`, `CLEAR`. Without a terminal it refuses, even with `yes` piped in. A malformed call is refused with one plain sentence.
- `~/NaiadEngine/bin/naiad verify` prints one line per check — the ruler, the six setups, the configuration, the three chains, the tape store — and ends `ALL INTACT`, or names what is broken.

**The score.** For each ended call: what the market did (RANGE, TREND or MIXED by the efficiency of its path against fixed terciles), whether the box held, and what the four range setups made on that coin on paper while the call stood. Totals; from ten ended RANGE calls on, the place of the operator's calls among 1,000 seeded re-deals; progress toward the graduation rule (60 ended RANGE calls, 12 weeks). The real call log holds no call: the builder never wrote one, and the library refuses to write the real log without the operator's hand.

## 6. The live tick

**A slip, disclosed.** While building, the builder tested the refusal of `live` with the words `tick --mode live`. The command's option reader understood only `--mode=live`, so instead of refusing it ran a real paper tick: page 1 of the real logbook and the ledger's opening line were written then, at 03:06:44Z, before the fixtures existed and from code no commit holds (the page records commit `e0887de` and code `022735cb…`). Nothing was sent anywhere — there is no order path to send by. The defect was fixed (every form of `live` now prints NOT BUILT and exits 2; F-E1-13), and the builder kept page 1 rather than delete a chained record: it is a correct paper tick of the 00:00Z bell, its arithmetic is the arithmetic the fixtures later proved. Two consequences the reader should weigh: the gate order ("Parts C, D and E need F-E1-1 GREEN") was met in substance — an ad-hoc bridge check was green before — but not in form; and the first day is read by the bell (the opening bell is exactly 00:00Z, so the first day is 2026-12-26) although by the clock the tick ran three hours into that day. Page 1 also predates two additions made after the checkers' review: it carries TIDE and BREAK wishes for the home five only (later pages carry all six attachments on all 25) and no `wanted` field for the single-attachment books. From now on the real record is written only by committed code: the twin stops if the engine's code differs from its last commit.

Page 1: bell 2026-12-26T00:00:00Z, mode `tick`, tape fingerprint `e231aae740cf6612…`, code `022735cbc1ad1579…`, configuration `8063ee8487f2a346…`. It read the 25 home coins' closed candles and funding from Hyperliquid's public data and the home five's closes from Binance.

| home coin | TIDE wish | BREAK wish | T-1 wanted | T-1 holds | T-2 wanted | T-2 holds | gap to Binance at the bell |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | -0.143 | +0 | -0.0133 | -0.0133 | -0.0091 | +0.0000 | -0.1 bps |
| ETH | -0.048 | +0 | -0.0040 | +0.0000 | -0.0027 | +0.0000 | +0.3 bps |
| SOL | -0.190 | +0 | -0.0171 | -0.0171 | -0.0117 | +0.0000 | -1.0 bps |
| NEAR | -0.667 | +0 | -0.0421 | -0.0421 | -0.0289 | -0.0289 | +10.6 bps |
| ZEC | +0.095 | +0 | +0.0039 | +0.0000 | +0.0027 | +0.0000 | -8.3 bps |

A coin whose wanted position is inside the 10 % band of a full position stays where it is — at page 1, at zero. Positions are fractions of a paper account of 1.

The witness over 2026, from the sealed tapes — |Hyperliquid close ÷ Binance close − 1| at every 4h close:

| coin | bars | median | 99th | 99.9th | largest | bars above 1 % |
|---|---:|---:|---:|---:|---:|---:|
| BTC | 2,150 | 1.1 bps | 9.3 bps | 12.4 bps | 13.0 bps | 0 |
| ETH | 2,150 | 1.3 bps | 9.4 bps | 11.6 bps | 17.1 bps | 0 |
| SOL | 2,150 | 1.5 bps | 9.9 bps | 13.4 bps | 14.6 bps | 0 |
| NEAR | 2,150 | 5.6 bps | 23.1 bps | 31.2 bps | 62.5 bps | 0 |
| ZEC | 2,150 | 4.3 bps | 16.3 bps | 24.7 bps | 28.1 bps | 0 |
| ALL FIVE | 10,750 | 2.1 bps | 18.2 bps | 27.1 bps | 62.5 bps | 0 |

## 7. What the two new jobs cost

Both jobs are registered after `forward_breadth` and before `forward_commit`, `required: false`; registry version 8 → 9, a seven-line change.

| job | what it does | measured | its own limit |
|---|---|---|---|
| `census_recheck` | waits; on 2026-12-29 or the first later eligible day takes the second census once; then exits at once | 0.01 s while waiting; the capture itself is not yet measured live (the first census stored 235 answers from the venue) | 10 minutes |
| `engine_twin` | tops up 25 tapes from Hyperliquid's public data, reads the Binance witness, processes every unprocessed bell in order, writes the day's rows, rewrites two status pages, commits inside `~/NaiadEngine` | the opening tick with a full top-up: 1.1 min; a run with nothing new: 0.8 s; six bells offline: under 3 s | 20 minutes |

The routine's own runner has no time limit; the limits live inside the two scripts and bound their calls to the venue. Neither job has yet run under launchd — both were run once by hand exactly as the routine launches them (same interpreter, no arguments), exit 0. `engine_twin` is registered by absolute path through a small wrapper, `~/NaiadEngine/bin/twin_job`, because the routine launches a script with no arguments. With the venue unreachable the twin writes no page, says so in its last line and exits non-zero; the next run catches up (F-E1-14).

## 8. Fixtures — each with its break shown

```
ENGINE-1 · FIXTURES · contract exchange/queue/2026-12-25_ENGINE1_APOLLO.md
engine code sha256 e0417c5014e7415d1c01d3a34ecbba2634980644cdb7b3694d1791eb19e42e52 · frozen ruler b38210637491ba47…

F-E1-1 THE BRIDGE
  GREEN (a) TIDE v1 and BREAK v1 against the ruler's signals on every coin-bar of the sealed seventeen: largest difference 0.0: True
  GREEN (b) RULER TIDE: 15988 bells through the tick; daily P&L against the ruler's, largest difference 1.4e-17; Sharpe 0.958172659 against 0.958172659: True
  GREEN (b) RULER BREAK: 15988 bells through the tick; daily P&L against the ruler's, largest difference 1.4e-17; Sharpe 1.739148539 against 1.739148539: True
  RED   the signal shifted by one bar: wish difference 1.38; Sharpes 0.974155 and 1.577684, not 0.958173 and 1.739149: True
  => BRIDGE HOLDS
  => GREEN

F-E1-2 THE VENUE
  GREEN RULER TIDE on hl_20261225, the seventeen, 2026, a coin-bar counted only past warm-up on both venues: Sharpe 1.0761484194 against REPLAY.json's 1.0761484194: True
  GREEN RULER BREAK on hl_20261225, the seventeen, 2026, a coin-bar counted only past warm-up on both venues: Sharpe 1.4490646783 against REPLAY.json's 1.4490646783: True
  RED   without the 2026 window (the whole Hyperliquid record) BREAK reads 1.477428, not REPLAY.json's number: True
  => GREEN

F-E1-3 NO PEEKING
  GREEN twelve random bells on BTC, SOL, XMR: every attachment's wish from the tape cut at the bell equals its wish from the full tape — 0 of 72 differ: True
  GREEN a tape whose last candle has not closed is served without it (asked at 2025-08-13T02:00:00Z: last bar opens 2025-08-12T20:00:00Z): True
  GREEN the replay's cache against recomputing from the cut tape at every bell: 400 consecutive bells, six attachments, pages byte-identical (478da344e4d00d75… twice): True
  GREEN the same for the armed forms under five scratch calls (seven armed streams, positions taken: True): pages byte-identical: True
  GREEN 61 missing bars placed only after a bell leave that bell's page unchanged; a bell after them carries the 1 % block: True
  RED   an attachment that reads the next close, registered and pushed through the same cache-against-cut-tape check: the pages differ — caught: True
  => GREEN

F-E1-4 PURE
  GREEN every attachment run twice on one tape returns identical bytes: True
  GREEN with the clock, the network, file access and the random generator patched to raise, all six attachments still answer, and the same: True
  RED   an attachment that asks the clock: "an attachment touched time.time": True
  => GREEN

F-E1-5 STATELESS
  GREEN 300 bells in one process, and again with the process restarted before every bell (81 s of restarts): pages byte-identical — 6b47fedde111ba50… and 6b47fedde111ba50…: True
  RED   a tick that is not handed the broker's record (the page before) writes a different page: True
  => GREEN

F-E1-6 THE CHAINS
  GREEN a scratch engine with 13 pages, a twin ledger and three calls runs clean: "engine twin · pages written 12 · last bell 2026-12-26T00:00:00Z · ledger rows 26 · tape whole · 0.0 min": True
  RED   logbook, a line removed: exit 1 · "HALT: the logbook LOGBOOK.jsonl is broken at line 2: a line was removed, inserted or reordered before it": True
  RED   logbook, two lines reordered: exit 1 · "HALT: the logbook LOGBOOK.jsonl is broken at line 2: a line was removed, inserted or reordered before it": True
  RED   logbook, a line edited: exit 1 · "HALT: the logbook LOGBOOK.jsonl is broken at line 2: the line was edited": True
  RED   logbook, the last line removed: exit 1 · "HALT: the logbook LOGBOOK.jsonl is broken at line 13: it holds 12 line(s), its head says 13": True
  RED   twin ledger, a line removed: exit 1 · "HALT: the twin ledger TWIN.jsonl is broken at line 2: a line was removed, inserted or reordered before it": True
  RED   twin ledger, two lines reordered: exit 1 · "HALT: the twin ledger TWIN.jsonl is broken at line 2: a line was removed, inserted or reordered before it": True
  RED   twin ledger, a line edited: exit 1 · "HALT: the twin ledger TWIN.jsonl is broken at line 2: the line was edited": True
  RED   twin ledger, the last line removed: exit 1 · "HALT: the twin ledger TWIN.jsonl is broken at line 27: it holds 26 line(s), its head says 27": True
  RED   call log, a line removed: exit 1 · "HALT: the call log CALLS.jsonl is broken at line 2: a line was removed, inserted or reordered before it": True
  RED   call log, two lines reordered: exit 1 · "HALT: the call log CALLS.jsonl is broken at line 2: a line was removed, inserted or reordered before it": True
  RED   call log, a line edited: exit 1 · "HALT: the call log CALLS.jsonl is broken at line 2: the line was edited": True
  RED   call log, the last line removed: exit 1 · "HALT: the call log CALLS.jsonl is broken at line 3: it holds 2 line(s), its head says 3": True
  GREEN with the files restored the run is clean again: exit 0: True
  GREEN a kill between a page's append and its head file: the next run adopts the sealed line and goes on (exit 0): True
  RED   a last line cut short: exit 1 · "HALT: the logbook LOGBOOK.jsonl is broken at line 13: its last line is cut short (a write was interrupted); nothing after line 12 can be trusted until"; the status …
  GREEN a ledger day left half written (5 of 13 streams): the next run writes the missing 8 and no row twice — 26 rows: True
  RED   one close edited in the tape store: exit 1, named: True; the store's record deleted: exit 1, refused: True
  RED   a setup whose text no longer matches its fingerprint: "HALT: setup SWEEP is no longer the rule on record (v1) — a changed rule is a new version with an empty record": True
  => GREEN

F-E1-7 THE MIXER BY HAND
  By hand.  Two coins A, B; two attachments X, Y with shares 0.5 / 0.5, kappa 2 and 4, B = 0.1, band 0.10, units A 1 and B 2, n = 2.
    bell 1: wishes X(A +1, B -1), Y(A +0.5, B 0).  g_A = 0.5*2*1 + 0.5*4*0.5 = 2 -> f_A = 0.1*2*1/2 = +0.1;  g_B = -1 -> f_B = 0.1*-1*2/2 = -0.1.
            both leave zero by more than the band -> changes +0.1 and -0.1; cost 0.0005*0.2 = 0.0001, booked to the next bar.
    bell 2: A 100->110 (+10 %), B 50->50; funding A 0.001, B 0.  gross 0.1*0.10 = 0.01; funding 0.1*0.001 = 0.0001; result 0.01-0.0001-0.0001 = 0.0098.
            wishes X(A +1, B -0.5), Y(A +0.45, B 0): f_A = 0.095, band 0.10*0.15 = 0.015 > |0.095-0.1| -> A keeps 0.1;
            f_B = -0.05, band 0.10*0.3 = 0.03 <= 0.05 -> B trades to -0.05, change +0.05, cost 0.000025.
    bell 3: A 110->99 (-10 %), B 50->55 (+10 %); funding A 0, B -0.002.  gross 0.1*-0.1 + -0.05*0.1 = -0.015; funding -0.05*-0.002 = 0.0001;
            result -0.015 - 0.0001 - 0.000025 = -0.015125.
  GREEN the tick on that tape: bell 1 holds A +0.100, B -0.100: True; bell 2 result 0.009800, A kept inside the band, B changed +0.050: True; bell 3 result -0.015125: True
  RED   shares 0.5 and 0.6: "HALT: a book's risk shares must be non-negative and sum to 1, not 1.1": True
  GREEN helpers, off on paper: lot rounding 0.123456@3 -> 0.123, -7.89@0 -> -7, 2.5@1 -> 2.5; minimum order 5 USD refused, 10 USD taken, 12 USD short taken: True
  => GREEN

F-E1-8 TWO WAYS
  GREEN T-1: 15988 bells through the tick against a vectorised reference of the mixer and the toy broker, largest difference 6.9e-18: True
        against B x the ruler-convention series (no band, n counted on the earning bar): largest daily difference 0.00344; Sharpe 1.156 here, 1.109 there; swing a year 0.199 here, 0.200 there
  GREEN T-2: 15988 bells through the tick against a vectorised reference of the mixer and the toy broker, largest difference 6.9e-18: True
        against B x the ruler-convention series (no band, n counted on the earning bar): largest daily difference 0.00564; Sharpe 1.601 here, 1.540 there; swing a year 0.198 here, 0.200 there
  REPORT bars where the count of valid coins changes: 2020-04-12T08:00:00Z (0->1), 2020-06-30T20:00:00Z (1->2), 2020-09-09T00:00:00Z (2->3), 2021-04-18T20:00:00Z (3->4), 2021-05-20T00:00:00Z (4->5)
  RED   the dead-band taken out of the engine's mixer: T-2 departs from the reference by 4.3e-03 — the check fails: True
  => GREEN

F-E1-9 FUNDING AT THE INSTANT
  RED   the boundary print given to the next bar: [6.0, 22.0, 38.0] is not [10.0, 26.0, 42.0]: True
  GREEN twelve hourly prints on three bars, each bar the sum of its prints, the print at the boundary going to the bar that ends there: [10.0, 26.0, 42.0] (x1e-5): True
  => GREEN

F-E1-10 THE WITNESS
  GREEN Binance's SOL close doctored 2 % away: SOL takes no new position, the page says "SOL: no new position on this tick — its close is -1.96 % from Binance's (the witness allows 1 %)"; the other four tr…
  RED   with the true close (gap 0%) SOL trades like the rest — the block is the witness's doing: True
  => GREEN

F-E1-11 CALLS MOVE NOTHING, AND ONLY A HAND MAKES ONE
  GREEN 240 bells with and without 29 scratch calls: T-1's and T-2's pages byte-identical: True; R-ALWAYS (the control) too: True
  GREEN R-OPERATOR's streams are zero without calls: True; non-zero under the scratch calls: True; calls in force on the last page: 0
  GREEN five malformed calls are each refused with a plain sentence, e.g. "REFUSED: the state must be RANGE, TREND or CLEAR, not 'SIDEWAYS'": True
  GREEN `call` without a terminal — even with the word yes piped in — refuses: "REFUSED: a call is made by hand at a terminal; this is not an interactive terminal, so nothing was recorded"; nothing recorde…
  GREEN the library refuses to write the real call log without the operator's hand: True; the real log holds 0 line(s)
  GREEN text shaped like a call planted in the configuration, in the tape's notes and in a file beside the logbook creates no call: True
  GREEN a position opened under one call (BOX-EDGE +1) does not survive that call's replacement by a new RANGE call (then +0): True
  RED   a book that does read the calls writes different pages with and without them — the comparison can fail: True
  => GREEN

F-E1-12 SAME TWICE
  GREEN 600 bells replayed twice: first 3a08bc425f3f8f20878d30aa98147e9f7d787d367b8d26aab6ea194a25cf863f · rerun 3a08bc425f3f8f20878d30aa98147e9f7d787d367b8d26aab6ea194a25cf863f · identical: True
  GREEN AUDIT_BLIND.json: first fc59b8ee786e2000a8a18eb6164af2565e88855a40beb84320144f1dd053e9d6 · rerun fc59b8ee786e2000a8a18eb6164af2565e88855a40beb84320144f1dd053e9d6 · identical: True
  GREEN AUDIT.json: first ceb633e99df0d03016a0d1368429c77c63741d971e1c461a84bb6a5bb1b870cd · rerun ceb633e99df0d03016a0d1368429c77c63741d971e1c461a84bb6a5bb1b870cd · identical: True
  RED   one character changed in a copy changes the digest: True
  NOTE  the rerun copies are deleted.
  => GREEN

F-E1-13 NO HAND ON THE EXCHANGE
  GREEN 54 files of ~/NaiadEngine searched for the venue's exchange endpoint, a signing call or a path to a key: 0 found : True
  RED   a planted file naming the exchange endpoint is found: True
  GREEN `naiad tick --mode live` prints "NOT BUILT" and exits 2: True
  GREEN `naiad tick --mode=live` prints "NOT BUILT" and exits 2: True
  GREEN `naiad live` prints "NOT BUILT" and exits 2: True
  REPORT every address in the engine's code: ['https://api.hyperliquid.xyz/info', 'https://fapi.binance.com']
  => GREEN

F-E1-14 THE JOBS
  GREEN a scratch engine opened five days earlier (2026-12-21T00:00:00Z): the twin writes 30 pages after the opening one and the ledger rows of 5 days (65 rows, 13 streams; net = gross - funding - cost on …
        "engine twin · pages written 30 · last bell 2026-12-26T00:00:00Z · ledger rows 65 · tape whole · 0.0 min"
  GREEN a same-day rerun appends nothing (digest 0654765d0c8fd9b1… twice): True
  GREEN with the venue unreachable: no page, exit 1: True
        "engine twin · pages written 0 · last bell 2026-12-26T00:00:00Z · ledger rows 0 · TROUBLE: the venue did not answer (RuntimeError: failed after 4 attempts: candleSnapshot: <urlopen error [Errno 61]…
  RED   (the same run with the tape at hand exits 0 and reports no trouble: the failure above is the venue's absence): True
  GREEN forward_setups beside it: exit 0 · "forward_setups · pin 2026-12-26T00:00:00Z · appended 0 row(s) · days elapsed 0 · ledger lines 1"
  GREEN forward_breadth beside it: exit 0 · "forward_breadth · Binance: appended 0 row(s) · Hyperliquid: appended 0 row(s) · days elapsed 0 · ledger lines 1 · 0.4 min"
        their code and specs keep their sha256, and every earlier ledger line is unchanged: True
  GREEN the registry: forward_breadth, then census_recheck, then engine_twin, then forward_commit; the two new jobs are not required: True
  GREEN census_recheck before its day (the day after Christmas; a Monday): does nothing — "census_recheck · waiting — the day before, 2026-12-25, was a US market holiday; the second census is taken on ": T…
  GREEN on a pretended trading day in scratch (stored venue answers): writes CENSUS_2.json and CENSUS_DIFF.md: True; the next run exits at once — "census_recheck · CENSUS_2.json exists — the second census …
  => GREEN

SUMMARY 14/14 GREEN · F-E1-1 GREEN · F-E1-2 GREEN · F-E1-3 GREEN · F-E1-4 GREEN · F-E1-5 GREEN · F-E1-6 GREEN · F-E1-7 GREEN · F-E1-8 GREEN · F-E1-9 GREEN · F-E1-10 GREEN · F-E1-11 GREEN · F-E1-12 GREEN · …
```

## 9. Findings — reported and not fixed, and those fixed after review

1. **The early page 1** and the `live` flag defect — section 6. Fixed; the page was kept.
2. **Fixed after the checkers' review, before publication:** (a) the rule "a market with more than 1 % missing bars takes no new position" read the missing share of the whole tape, bars after the bell included — a look-ahead, latent (no home coin has a missing bar); it now reads bars up to the bell. (b) A ledger day half written by a killed run was skipped for ever; rows are now completed per day and stream. (c) A position opened under one RANGE call survived that call's replacement by a new one; it now closes at the new call's first bell. (d) No run compared the setups' fingerprints with the record; every start now does, and halts. (e) A kill between a line and its head file locked the twin out; a finished line is now adopted, a torn one is named. (f) Deleting the tape store's record disabled its check; a file without a record now halts, and the store is checked at every start. (g) The score read the box one bar early and kept one stray bar of SWEEP. (h) The call command printed a traceback on Ctrl-D and could record a later first bell than it had read back. (i) The daily commit ignored its own failure and staged a whole folder. (j) A held coin dropped from a book's list vanished without the broker; it now halts.
3. **The setups' fingerprints were re-recorded once**, after fix (c) and after adding the shared helper file to what is fingerprinted. All six changed; the version stays 1. The record at that moment held page 1 and no call. The always-on rules did not change: the bridge and the audit reran byte-identical.
4. **Reading — the count of coins.** In T-1 and T-2 a position is divided by the number of coins past warm-up at the bell where it is sized; the ruler counts on the bar where it earns. A coin's first position therefore earns one bar later than under the ruler. The difference is the one shown in section 3.
5. **Reading — costs.** The cost of a change made at a bell appears on the next page, with the first bar the new position earns — the ruler's convention. A page's `cost` is the cost of the previous page's `changes`.
6. **Reading — B of T-2** is 0.20 over the swing of the combined position's P&L (costs on the netted change), not of the weighted sum of the two attachments' separate P&Ls (that would give 0.011968 instead of 0.011967). BREAK's kappa uses coin-bars past 1,300, as the contract's B5 says.
7. **Reading — armed attachments.** Under R-OPERATOR the SWEEP and BOX modules are handed the windows of the RANGE calls as an argument. They read no call log, but this is a softer "no knowledge of calls" than I1's words; moving the gate into the tick is the alternative.
8. **Reading — the called box.** Under a call the box is ESTABLISHED from its first bar (no 55-bar wait); warm-up 600 still applies. The call's first bar is the bar that closes at the first bell, so that bar's wick can trigger an entry at the first bell. A call that names no box takes the channel of the 55 bars before that bar. A missing bar under a call kills the called box for the rest of the call.
9. **Reading — the score.** The box is judged on the closes after the call took effect through its end. The paper column closes everything at the call's end, cost included; the R-OPERATOR book itself lets a SWEEP position run to its own expiry, as D2 says. The column is four sleeves of 1 on one coin, not the book's sizing. Re-deals always use the 55-bar channel, may overlap on a coin, and count draws left out for want of room.
10. **Reading — the call grammar.** Coin and state are accepted in any case; `--days` runs from 1 to 60; `CLEAR --days N` is accepted and the days ignored; box numbers are read as plain numbers with no check against the price.
11. **Reading — the witness.** If Binance does not answer, no coin is held back and the page says so. The witness is read at every bell of the twin, not only the first tick.
12. **Funding before December 2025.** Hyperliquid's sealed funding files begin 2025-12-01; candles begin 2024-09. A replay of the whole Hyperliquid record carries zero funding before that date. Pages now say so on each such bar. It touches the units table of section 3 (a reading aid) and no result of record; the bridge, the venue check and the audit are unaffected (the first two are on Binance or on 2026).
13. **Listing days marked CONFIRMED on headlines only.** The four listing days of rule 12 were confirmed from web-search result headlines; the articles were not opened. A web search is outside the contract's list of permitted requests (Hyperliquid, Binance). The operator may prefer UNVERIFIED.
14. **The second census.** Rule 12 is recorded per market, not applied (a census reads no tape); rule 8 removes a leveraged fund only when its plain fund is listed and live. A failed capture is never mixed with a later one (a fresh folder per attempt).
15. **The tape fingerprint** covers prices, volume and funding, not the `filled` flag by name; a filled bar has zero volume, which is covered.
16. **Fixtures that still lean on a simple break:** F-E1-2's red leg changes the window rather than break the engine; F-E1-12's flips a byte. The "one bar unanswered" leg of E2 is not shown offline (offline, the tape's own last bell is the clock); the unreachable-venue leg is. F-E1-14 runs the real `forward_setups` and `forward_breadth` as the contract asks; that rewrote the `generated:` line of their two status pages and appended no row.
17. **Outside the manifest, created by this build:** `research_outputs/engine1/MIRROR_ATTEST_hl_20261225.json` (A2's attestation; the mirror was driven by importing the committed mirror function, with the attestation placed here because `tierc14/data/` is frozen); in the engine, `config/`, `tests/`, `docs/`, `bin/twin_job`, and a head file beside each chain; `~/.cache/naiad/census2_raw/.lock`; the engine repository's local git name and address (copied from `~/Naiad`'s, so its daily commit cannot fail for want of one).
18. **PROGRESS.json** was not rewritten part by part: parts 0 to C carry one time, D to F another.
19. **Not done:** no run under launchd yet; no ENGINE-2 or ENGINE-3 work; the close acts of TC10, TC11 and TC11-X and `research_outputs/tierc10/close/` were not touched; no root `LEDGER.md` entry.
20. **Workflows used:** three agents for Part A in parallel, four read-only checkers after the build. The checkers' full findings are answered above; nothing they found is left unlisted.

## 10. File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/reports/BUILD_2026-12-26_ENGINE1.md` | yes | yes | by publish() | by publish() | git + remote | 50,192 B · 0.31 % |
| `exchange/queue/2026-12-25_ENGINE1_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 35,159 B · 0.22 % |
| `exchange/status/LEDGER_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 179,737 B · 1.12 % · **FLAGGED** (over the trip-wire before this session) |
| `scripts/census_recheck.py` | yes | yes | c8f2ff7 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine1/AUDIT_BLIND.json` | yes | yes | c8f2ff7 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine1/AUDIT.json` | yes | yes | c8f2ff7 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine1/RULINGS_2026-12-25b.md` | yes | yes | c8f2ff7 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine1/FIXTURES_ENGINE1.txt` | yes | yes | c8f2ff7 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine1/PROGRESS.json` | yes | yes | c8f2ff7 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine1/MIRROR_ATTEST_hl_20261225.json` | yes | yes | c8f2ff7 | with this publish | git + remote | n/a, not synced |
| `scripts/routine_jobs.json` | yes | yes | cd9dc88 | with this publish | git + remote | n/a, not synced |
| `~/NaiadEngine/` (the engine: code, configuration, logbook, ledger, status, docs) | yes | its own repository | 3df859a | never — no remote, by contract | local git only; **no second copy** | n/a |
| `~/.cache/naiad/engine_tape/` (50 tape files and their record) | yes | no | no | no | rebuilt from the sealed snapshot and the venue | n/a |
| `/Volumes/LaCie/Naiad/snapshots/hl_20261225/` | yes (435 files) | no | no | no | the LaCie; seal re-read three times | n/a |
| `research_outputs/forward1/census/CENSUS_2.json`, `CENSUS_DIFF.md` | not yet — written by the routine on 2026-12-29 or after | — | — | — | — | — |
| `exchange/status/FORWARD_SETUPS.md`, `FORWARD_BREADTH.md` | yes | yes | by publish() (their `generated:` line) | by publish() | git + remote | already in the box |

By sha256:

| file | sha256 |
|---|---|
| `research_outputs/engine1/AUDIT_BLIND.json` | `fc59b8ee786e2000a8a18eb6164af2565e88855a40beb84320144f1dd053e9d6` |
| `research_outputs/engine1/AUDIT.json` | `ceb633e99df0d03016a0d1368429c77c63741d971e1c461a84bb6a5bb1b870cd` |
| `research_outputs/engine1/RULINGS_2026-12-25b.md` | `d52579fec077f4aaab45ff76a45f598f851bbdb5a0434d2628f8fdc5200234bb` |
| `research_outputs/engine1/FIXTURES_ENGINE1.txt` | `67031434709e74b2bd4395e447b913ae2ad8b2f36c73db1eff53ce50ad93d55f` |
| `research_outputs/engine1/MIRROR_ATTEST_hl_20261225.json` | `77db629cebd32c99216b058d7e7e6ca763974bdb43ce05794cc04c923c95e5dc` |
| `scripts/census_recheck.py` | `11141eaa0fd017b36c657e1ee3489df4958125257a0be9668b179d8bbda495ac` |
| `~/NaiadEngine/config/SIZING.json` | `3190a2f1ac3a9866d7652a7a13d02f9db8fccf510c29fa2d09aa24bd6056ae52` |
| `~/NaiadEngine/config/BOOKS.json` | `b598b4f2987ffbb9b9f99bd44d194b17409add29a4c283ececc5237234474bf7` |
| `~/NaiadEngine/config/SETUPS.json` | `3c884ec760eab949503b3689a367f8a5f83bcec97288fed59fa268191937cb40` |
| `~/NaiadEngine/config/LOCK.json` | `d564ab85460137c54ba1d502920acdc70425fe033644907a86cf0f112d6ec968` |

## 11. STATUS

```
=== STATUS_APOLLO — 2026-12-26 — ENGINE-1 · THE CORE, THE TWIN AND THE CALL LOG ===
NOW: a paper engine exists in ~/NaiadEngine; it equals the audited ruler and runs paper books daily; nothing is live and no key exists.
LAST EVENT: ENGINE-1 built by HEPHAESTUS in one session; build document exchange/reports/BUILD_2026-12-26_ENGINE1.md.
FACTS (max 6):
  [CONFIRMED] BRIDGE HOLDS: the tick replays the sealed seventeen to the ruler's Sharpes 0.958172659 and 1.739148539 (daily diff 1.4e-17).
  [CONFIRMED] the engine reproduces TC14's Hyperliquid replay to ten decimals: 1.0761484194 and 1.4490646783.
  [CONFIRMED] blind audit of the reviewer's ENGINE-0 numbers: 91 of 91 rows within tolerance; no DIFFERS row.
  [CONFIRMED] paper books T-1, T-2, R-ALWAYS, R-OPERATOR opened at the bell of 2026-12-26T00:00Z; first day 2026-12-26.
  [CONFIRMED] fixtures 14 of 14 GREEN, each with its break shown; four independent checkers' defects fixed before publication.
  [CONFIRMED] two jobs added to the routine (census_recheck, engine_twin), neither required; the second census waits for 2026-12-29.
PENDING: operator rulings on the readings listed in section 9; close acts TC10, TC11, X; the routine has not yet run the twin under launchd.
NEXT: type ~/NaiadEngine/bin/naiad status after the morning routine; make a first paper call when a range is seen; ENGINE-2 is not started.
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
