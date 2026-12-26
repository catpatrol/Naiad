# BUILD · ENGINE-3 · THE ORDER DESK, AGAINST A PRETEND EXCHANGE

Run date 2026-12-26 · builder HEPHAESTUS (Claude Code, local) · contract `exchange/queue/2026-12-26_ENGINE3_APOLLO.md` (sha256 as received `e7a1347a…0580cc46`) · everything here is paper and play money: no key, no account, no wallet, no order address exists.

## 1 · The answers

| question | answer |
|---|---|
| Fixtures | **19 of 19 GREEN**, each with its red legs, in one pass on committed code `afdef92` (`research_outputs/engine3/FIXTURES_ENGINE3.txt`) |
| In service? | **IN SERVICE `2635bf0`** — `~/NaiadEngine` fast-forwarded from `bc3250f` at 16:25:31 UTC, between bells; `verify` ALL INTACT; 39 earlier files of records, status, keel, configuration and setups kept their sha256 |
| Restore point | `~/NaiadEngine.backups/before-ENGINE3_bc3250f.bundle`, verified, sha256 `fa280e381cc779cceb244ebc5c7e9f746998b9befe09538e4130edaedd9c2d44` |
| Rehearsal | **REHEARSAL OPEN** — 1,000 play dollars, every coin set to 1× and read back, 16:25:44 UTC |
| Stop line | **STOP LINE OPEN** — on paper only; it begins with the levels of the next bell |
| Second copy | **SECOND COPY** — first set `~/NaiadEngine.backups/2026-12-26_dff51d7/`, written by the timer's 16:30 UTC run; that same run noted a copy outside too |
| The timer's next three runs | `backup ok · no request to the outside · 9.8 s` · `nothing due` · `nothing due`; last exit code 0; the timer itself was not touched |
| First bell the new code ticks | the candle that closes at **20:00 UTC = 17:00 Buenos Aires, Saturday 26 December 2026** (twin, shadow, stop line and desk alike) |
| Blind audit G1, the stops | 31 of 35 rows within tolerance |
| Blind audit G2, real coins through the desk | 20 of 20 rows within tolerance |
| Both audits | **51 of 55; DIFFERS: four rows, one reading** — the "twenty most violent days" row at no stop and at fills (a), (b), (e) (section 4) |
| Reviewer's copy | `_reviewer_box/engine_mirror/2635bf0/`, 110 files, `helm/__init__.py helm/calls.py helm/keelseal.py helm/orders.py` (git-ignored) |
| Build copy | `~/NaiadEngine.build` removed after promotion |

Before the rest, the operator should know:

- **The checkers earned their place.** Three readers blind to the builders' notes proved 5 serious defects in the first writing (a late order reopening a position after a flatten; a distrusted reading taken as the baseline; the way out silent when two clocks disagreed; a deposit read as profit by the brake; the desk freezing a coin on its own fill). All five are fixed, each with a green leg and a red leg. Section 13 lists all 40 findings: 28 fixed, 7 partly, 5 not.
- **The way out has two stops, not one.** `flatten` sends nothing when the code differs from its commit (as the contract says), and also when the pretend exchange's own ledger is broken — then it says `WAS NOT FLATTENED`. With a real exchange the second cannot arise; here it can.
- **The stop line costs.** On the sealed tape it was hit 29 times and beat the bar's close twice. It is a measurement on paper, not a recommendation.
- **Not run anywhere:** the code's return to ENGINE-2 by `git revert` on the real engine (rehearsed on a toy repository only); the way back from a backup set on the real folders (steps 2–4 ran in scratch).
- **ENGINE-2's fixtures F-E2-8 and F-E2-13** are no longer green as written: their texts quote wording and a transcript format this session changed. ENGINE-3's F-E3-14 and F-E3-19 carry the same ground.
- **The gate:** ENGINE-2 was in service at `52c4b8f`, `verify` ALL INTACT, timer loaded with last exit code 0, attendance words `ON TIME` only, no REFUSED, TROUBLE or GAVE UP in the watch log's last twenty lines. Stage 1's board: not begun; day 1 is 2026-12-27, day 14 2027-01-09.

## 2 · What was built, part by part

**Part 0 · The gate and the copy.** The engine in service was checked (`verify` ALL INTACT, commit `52c4b8f`) and copied to `~/NaiadEngine.build`. All work and every test happened in that copy and in scratch folders; the engine in service and its timer ran on untouched.

**Part A · Readings and repairs.** The rulings are in `research_outputs/engine3/RULINGS_2026-12-26.md`. Four repairs. (a) Exits pass: a coin blocked by a bad second price or a broken tape takes nothing new but may now shrink or close; each new twin page names its rule, and old pages replay by the old one. The rule lives in a wrapper file, `core/blockrule.py`, so the frozen `core/tick.py` keeps its bytes. (b) Every new test switch is refused in service. (c) An order that replaces a longer one of the same verb says so before it is recorded. (d) The lists of what is checked, committed and promoted learn the new folders and records. `verify` prints an `ADD-ONS` line just above its verdict, so `ALL INTACT` stays the last line.

**Part B · The pretend exchange.** A small world of play dollars with its own chained ledger, `pretend/LEDGER.jsonl`. It answers the same few questions a real venue would: state, prices, fills, funding, transfers, order, status, cancel, leverage. It keeps the venue's rules (lots, the 10-dollar minimum, a fee of 4.5 bps, no borrowing at 1×). It misbehaves only on a script, never by chance. It can reach no venue.

**Part C · The desk.** The one module that may send orders. At a bell, after the shadow's page, it reads the account, compares it with its own fills, writes its plan (an INTENT page), sends reductions before additions, reads again and writes a closing page in `logbook/DESK.jsonl`. Each order fills at once or vanishes, lives ten seconds, pays at most 0.25 % through the mid, and gets up to three tries. Its first tick is the first bell that closes after the rehearsal opens. It never rounds a size up, never sends a name twice, never uses a reading older than five seconds, and never corrects a position it cannot explain: that coin is frozen until the operator types `release`. The typed `flatten` closes the play account under any stop of the machine.

**Part D · The accounts.** From the desk's pages alone: each day's fills, fees, funding and transfers, which must equal the exchange's statement line for line, to the cent. A deposit or withdrawal is never result and never moves the brake. Each closed day the gap to the shadow is written in two named parts, EXECUTION and POSITION. A difference stops additions and is never smoothed.

**Part E · The stop line.** A paper line: what the shadow would have earned with a stop under every position, ten times the coin's 4h volatility away. At a bell it sets fresh levels; at every shadow tick it looks for hits and books each one five ways, from a kind fill to the bar's extreme. Nothing rests at any exchange, and no book reads this line.

**Part F · The second copy.** `bin/naiad backup` writes one dated set: the engine's whole repository as a bundle, the tape store, the timer's file and a manifest of digests, then checks what it wrote. The machine writes one a day, in a run with nothing else due, into `~/NaiadEngine.backups` (newest seven kept), and copies it to the LaCie volume when that is mounted. It is cut after sixty seconds. It never writes to GitHub or `~/Naiad`.

**Part G · Two blind audits.** The reviewer's tables on stops and on a book held in real coins were recomputed, sealed by sha256, and only then compared: 51 of 55 rows within tolerance. The four that differ are one finding, a question of wording (section 4).

**Part H · The rehearsal and the board.** At a bell the watch writes the shadow's page, then starts the stop line (cut after 10 seconds) and the desk (90 seconds), each a process of its own, then writes the twin's pages. A failure there is one alert and never touches the twin or the shadow. In scratch, two homes ran the same 13 bells, one with the add-ons and one without: the twin's and the shadow's records were byte-identical (a typed `flatten` is recorded a few seconds later with a rehearsal, because the account is closed first). Idle runs asked the network nothing; the slowest took 0.28 s. One live scratch run: the shadow's page at 7.1 s, the desk's plan at 8.2 s, its closing page at 14.1 s, the twin's pages at 67.6 s, the whole run 75.4 s; 81 requests, 14 of them the desk's. The board gains three blocks: the rehearsal (labelled PLAY MONEY), the stop line and the second copy.

**Part J · The checkers.** Three readers, blind to the builders' notes, read the desk, the pretend exchange with the accounts, and the door. Their findings were fixed, each with a passing and a failing test, or are listed as not fixed in section 13.

## 3 · The pretend exchange — its honest rules and its misbehaviour

The pretend exchange is a small world in its own folder (`pretend/`), with its own chained ledger. The desk never reads that ledger; it only asks the ten questions it will one day put to the venue. Each honest rule was read on the venue's documentation on 2026-12-26; `pretend/DOCS.md` quotes the sentences. Its own check passes 198 of 198.

**The honest rules.** "Silent" means the page does not say; each is a question for ENGINE-4.

| Rule | As built | Page (by title) |
|---|---|---|
| Lot | A size must be a multiple of the coin's lot (decimals: BTC 5, ETH 4, SOL 2, NEAR 1, ZEC 2); else refused | "Tick and lot size" |
| Price | At most five significant figures and 6 − (size decimals) decimals; a whole number always passes | "Tick and lot size" |
| 10-dollar minimum | Under 10 dollars: refused, a reduce-only order too. Silent on which price values the order (taken: coins × mark) and on whether a small closing order is exempt (taken: no, the contract's strict reading) | "Error responses" |
| Fill-or-vanish | A buy fills at the ask while the ask is at or under its limit, up to the depth at hand; the rest is cancelled; a sell mirrors it | "Order types"; the developers' page on placing orders |
| Reduce-only | Never opens or enlarges. Silent on one larger than the position (taken: trimmed to the position) | "Order types"; "Error responses" |
| Expiry | An order arriving after its expiry is refused; at the very millisecond it passes | the developers' page on placing orders |
| Leverage | A whole number from 1 to the coin's maximum. Silent on the default (six pages read): each coin opens at its maximum — BTC 40, ETH 25, SOL 20, NEAR 10, ZEC 10 | "Margining" and five others |
| Margin | Margin asked = sum of \|coins × mark\| ÷ the coin's setting; an order lifting it above the account value is refused. No liquidation | "Margining"; "Contract specifications" |
| Fees | 4.5 bps of the value of every fill | "Fees" |
| Funding | Each print × the coins held × a price. The venue uses the oracle price; the contract says the mark. The contract was followed | "Funding" |
| Names | 32 hexadecimal digits; a name can be asked about afterwards. Silent on a repeated name (taken: refused) | the developers' page on placing orders; "Info endpoint" |

Seven refusal sentences are ours, since the pages give none; each refusal also carries a plain cause.

**The misbehaviours.** Each is switched on by a script, never by chance. Figures are from scratch fixtures.

| The exchange… | What the desk did | Fixture |
|---|---|---|
| fills only part | Read again and sent the rest as a second try; three tries a leg at most | F-E3-7 |
| refuses, for each of seven causes | Wrote down the exchange's word; one alert a coin a tick (3 alerts for 7 refusals) | F-E3-7 |
| stays silent after an order that filled | Waited out the 10-second expiry, asked about the name, found it filled; no second order | F-E3-6 |
| stays silent after an order that never arrived | Asked, found it unknown; the second try, under another name, filled | F-E3-6 |
| lets an order land late | Landed 8 s late, asked about at 12 s; held 0.23 ZEC (a double would be 0.46) | F-E3-6 |
| gives an answer twice | The fill was booked once; cash 660.716887 on both sides | F-E3-6 |
| serves the state of a minute ago | Saw the stamp 60 s off its clock; one alert, nothing sent; done at the next bell from fresh readings | F-E3-4 |
| gives no answer for minutes | One alert, nothing sent; the first run that gets an answer finishes the job (a four-minute outage during a flatten) | F-E3-10, F-E3-18 |
| has a position changed behind the desk | Coin FROZEN, one alert, no order in it until the operator types `release` | F-E3-8 |
| holds an open order that is not ours | Coin frozen; the order left standing, not cancelled | F-E3-8 |
| holds a coin outside the book (500 DOGE) | Reported and alerted; not frozen, not touched | F-E3-8 |
| takes a deposit (500) and a withdrawal (300) | Booked as transfers, never as result; the brake's index did not move (0.999733379 before and after the deposit) | F-E3-12, F-E3-15 |
| moves the mid 5 % after the reading | The buy limited at 88,220 met 92,400 and vanished; the second try filled 2.00 bps through its mid (cap 25) | F-E3-7 |
| runs a clock 30 s off ours | Nothing sent, one alert. Up to two seconds is tolerated: 1.5 s passes, 2.5 s does not | F-E3-4 |
| refuses for asking too often | The tick ends with its alert after one order; the rest is left for a later run. At the opening, the read-back showed leverage not set and nothing was added | F-E3-7, F-E3-13 |
| says the trade key has expired | The tick ends with its alert after one order | F-E3-7 |

**Changed in the fix round** (three blind checkers; each fix has a passing and a failing leg, save the second):

- **One clock for every stamp.** Every time the exchange gives — a reading, a fill, a funding payment, a transfer — is now on its own one clock. Before, a clock 1.5 s off put a funding payment in the wrong reading: cash 800.610463 against 800.510833 (F-E3-12).
- **A name refused at the door may be sent again.** An order refused for asking too often, or for an expired key, never arrived, so its name stays unknown. Shown in the exchange's own check, not in a fixture.
- **Funding prints known late.** A print is charged on the coins held at its own time, even if a trade came between. Before, 6 of 8 payments were charged; now all eight (F-E3-12). One limit stays: a print learnt only after a later print of the same coin was booked is still lost.

## 4 · The two blind audits — every row

The reviewer gave 55 target figures. The builder computed its own without seeing them, and the two were then laid side by side. **51 of 55 within tolerance; four rows DIFFER**, and the four are one finding. Both audits run on the sealed tape (15,988 bells, 2019-09-08 to 2026-12-25; 2,449 scored days from 2020-04-12). The file's word for "within tolerance" is PASS. Each row's tolerance is in `AUDIT.json`. The interval is the builder's 90 % range for a Sharpe difference (the frozen ruler's bootstrap over days: blocks of 30 days on average, 1,000 draws).

**G1 · The stops (book T-1).** Would a stop on every position have helped? "Stop line" rows are made by the stop line's own code, with the stop 10 × volatility away; the others by a throwaway replay. Fill (a) is 0.5 % worse than the stop's level, (b) 2 % worse, (e) the bar's extreme.

| row | target | builder | difference | word | 90 % interval |
|---|---|---|---|---|---|
| No stop · Sharpe | 1.156 | 1.1565 | +0.0005 | PASS | |
| No stop · worst day, % | -6.26 | -6.2594 | +0.0006 | PASS | |
| No stop · ten worst days summed, % | -40.30 | -40.2959 | +0.0041 | PASS | |
| Stop 20 % away · stops hit | 34 | 34 | 0 | PASS | |
| Stop 20 % · Sharpe minus no stop | -0.116 | -0.1158 | +0.0002 | PASS | -0.183 … -0.054 |
| Stop 20 % · the ten worst days, % | -40.16 | -40.1610 | -0.0010 | PASS | |
| Stop 30 % away · stops hit | 7 | 7 | 0 | PASS | |
| Stop 30 % · Sharpe minus no stop | -0.032 | -0.0316 | +0.0004 | PASS | -0.066 … -0.005 |
| Stop 30 % · the ten worst days, % | -40.52 | -40.5164 | +0.0036 | PASS | |
| Stop 15 × volatility · stops hit | 7 | 7 | 0 | PASS | |
| 15 × volatility · Sharpe minus no stop | -0.072 | -0.0716 | +0.0004 | PASS | -0.143 … -0.020 |
| 15 × volatility · the ten worst days, % | -40.30 | -40.2959 | +0.0041 | PASS | |
| From 2021-05-20 · no-stop Sharpe | 0.951 | 0.9510 | +0.00004 | PASS | |
| From 2021-05-20 · 20 % minus no stop | -0.074 | -0.0736 | +0.0004 | PASS | -0.131 … -0.028 |
| From 2021-05-20 · 30 % minus no stop | -0.020 | -0.0199 | +0.0001 | PASS | -0.053 … -0.0002 |
| Frozen book, 42 bars, worst, % · no stop | -15.69 | -15.6917 | -0.0017 | PASS | |
| Frozen book · stop 10 × volatility | -8.94 | -8.9354 | +0.0046 | PASS | |
| Frozen book · stop 30 % | -16.41 | -16.4076 | +0.0024 | PASS | |
| Stop line · hits | 29 | 29 | 0 | PASS | |
| Stop line · Sharpe minus no stop, (a) | -0.153 | -0.1531 | -0.0001 | PASS | -0.236 … -0.076 |
| Stop line · Sharpe minus no stop, (b) | -0.191 | -0.1911 | -0.0001 | PASS | -0.295 … -0.097 |
| Stop line · the ten worst days, (a), % | -44.55 | -44.5502 | -0.0002 | PASS | |
| Stop line · hits that beat holding to the close, (a) | 2 | 2 | 0 | PASS | |
| Stop line · hits whose break-even slip is negative | 27 | 27 | 0 | PASS | |
| Stop line · whole record minus no stop, points · (a) | -17.50 | -17.4989 | +0.0011 | PASS | |
| … · (b) | -21.75 | -21.7489 | +0.0011 | PASS | |
| … · (e) | -29.67 | -29.6705 | -0.0005 | PASS | |
| Stop line · the day 2025-10-10, % · no stop | -2.046 | -2.0460 | -0.00005 | PASS | |
| … · (a) | -2.225 | -2.2246 | +0.0004 | PASS | |
| … · (b) | -2.392 | -2.3916 | +0.0004 | PASS | |
| … · (e) | -4.550 | -4.5496 | +0.0004 | PASS | |
| Stop line · twenty most violent days, % · no stop | -1.22 | -4.1582 | -2.9382 | DIFFERS | |
| … · (a) | -11.02 | -16.4717 | -5.4517 | DIFFERS | |
| … · (b) | -13.50 | -19.4206 | -5.9206 | DIFFERS | |
| … · (e) | -21.40 | -26.9964 | -5.5964 | DIFFERS | |

**G2 · The book held in real coins, through the desk and the pretend exchange themselves.** Play account 10,000 (and 1,000), fee 5 bps, the keel, brake, helm and order guard off.

| row | target | builder | difference | word | 90 % interval |
|---|---|---|---|---|---|
| T-1 · Sharpe | 1.154 | 1.1544 | +0.0004 | PASS | |
| T-1 · Sharpe minus the twin's | -0.002 | -0.0021 | -0.0001 | PASS | -0.019 … +0.015 |
| T-1 · tracking gap a year, % | 0.59 | 0.5888 | -0.0012 | PASS | |
| T-1 · orders | 14,147 | 14,147 | 0 | PASS | |
| T-1 · share of orders that are DRIFT | 0.034 | 0.0345 | +0.0005 | PASS | |
| T-1 · skipped under 10 dollars | 5 | 5 | 0 | PASS | |
| T-1 · value traded a year, in accounts | 39.39 | 39.3925 | +0.0025 | PASS | |
| T-1 · account at the end | 40,882 | 40,881.67 | -0.33 | PASS | |
| T-2 · Sharpe | 1.581 | 1.5820 | +0.0010 | PASS | |
| T-2 · Sharpe minus the twin's | -0.020 | -0.0186 | +0.0014 | PASS | -0.039 … +0.001 |
| T-2 · tracking gap a year, % | 0.77 | 0.7664 | -0.0036 | PASS | |
| T-2 · orders | 7,086 | 7,085 | -1 | PASS | |
| T-2 · share of orders that are DRIFT | 0.030 | 0.0301 | +0.0001 | PASS | |
| T-2 · skipped under 10 dollars | 3 | 3 | 0 | PASS | |
| T-2 · value traded a year, in accounts | 32.48 | 32.4749 | -0.0051 | PASS | |
| T-2 · account at the end | 71,661 | 71,787.78 | +126.78 | PASS | |
| T-1 from 1,000 · Sharpe minus the twin's | 0.009 | 0.0098 | +0.0008 | PASS | -0.011 … +0.028 |
| T-1 from 1,000 · tracking gap a year, % | 0.63 | 0.6378 | +0.0078 | PASS | |
| T-1 from 1,000 · orders | 13,704 | 13,697 | -7 | PASS | |
| T-1 from 1,000 · skipped under 10 dollars | 858 | 972 | +114 | PASS | |

The last row is inside its ±15 %. Of the 972, 110 are turns of sign whose closing order filled and whose opening order was then worth under 10 dollars; the reviewer turns in one order and does not skip those.

**The protocol.** The builder's figures were sealed in `AUDIT_BLIND.json`, and its sha256 `c6759a8b27afcceb71cbbb40758a5cbdcb94d481303085f006a874ec65670a5d` was printed before the targets file was opened. Only then was `AUDIT.json` written (sha256 `65f8d1ac8f528a94195257e84a5b2dd238c1fe7c508b9b715692c6aa583f6f5b`). After the fix round both were made again on the fixed code: both files byte-identical.

**The four DIFFERS rows are one reading.** The row sums the book's results over the twenty most violent days, and "violent" is an average over "the valid coins". The builder counted the book's own valid coins: those past its warm-up of 1,300 bars. The reviewer counted every coin with a candle that day. Read the reviewer's way, the builder's same code gives the targets to the digit: -1.2185, -11.0201, -13.5034, -21.3995. The two lists share 17 of 20 days. Neither sum is wrong; the contract's wording should say which coins. Either way the stop costs about ten to twelve points on those days at fill (a). **The rows stay DIFFERS on the record. They were not re-cut.**

**Fill (c), no target** (the venue's bound: 10 % worse, or the bar's extreme if the price never went that far). Sharpe minus no stop -0.2424 (90 %: -0.390 … -0.118) · whole record -27.38 points · ten worst days -44.99 % · 2025-10-10 -3.082 % · violent days, the builder's reading, -24.70 %.

**The stop line checked by a second hand.** The auditor's throwaway replay shares no code with the stop line. At 10 × volatility it finds the same 29 hits in the same bars; the largest fill difference is 0.

**Readings the auditor took** (all listed in the file):
- A stop is fresh at every bell and judged on the next bar only; the fill is not held back at the bar's extreme.
- Every "ten worst days" figure uses the no-stop book's ten days.
- "From 2021-05-20" is the same run cut to those days, not a rerun.
- The frozen book adds its 42 bars without compounding.
- G2: an order is one coin at one bell with at least one fill; a turn's two legs count once.
- G2: skipped means the page says SKIPPED or DUST.
- G2: the account at the end is read before the last bell's orders.

**The limit of the blindness.** The auditor had to read the contract's Part G tables to know what each row means. It was blind to the targets file, not to those tables. Nothing was tuned: the first full run is the sealed file.

**The auditor's accident.** Cleaning its temp folders with a wildcard, the auditor deleted another builder's temp folder: a stateless-and-same-twice fixture (F-E3-18) still running. No record was touched: not the tape store, not the engine in service, not the backups. That fixture was rerun and came back green.

## 5 · One order, from a fraction to a fill, by hand

From F-E3-3, in scratch, play money. One order: a buy of BTC, on an account of 1,000, at the mid of 2026-12-25 on the sealed tape (the 20:00 UTC close).

| step | the rule | the arithmetic | result |
|---|---|---|---|
| 1 · the fraction | what the twin wants of BTC | given | 0.20 |
| 2 · dollars | fraction × account value of the reading | 0.20 × 1,000 | 200 |
| 3 · coins | dollars ÷ mid | 200 ÷ 49,446 | 0.0040448 |
| 4 · the lot | BTC trades in steps of 0.00001; cut toward zero, never up | 0.0040448 → | **0.00404** |
| 5 · the limit | a buy may pay at most 0.25 % over the mid; then the price rule (five figures), cut **down** | 49,446 × 1.0025 = 49,569.615 → | **49,569** |
| 6 · the minimum | size × mid must reach 10 dollars | 0.00404 × 49,446 = 199.76 | passes |
| 7 · the fill | at the ask, 2 bps over the mid, under the limit | 49,446 × 1.0002 | 49,455.8892 |
| 8 · the value | size × fill price | 0.00404 × 49,455.8892 | 199.801792 |
| 9 · the fee | 4.5 bps of the value | 199.801792 × 0.00045 | 0.089911 |

The exchange received exactly this: buy 0.00404 at limit 49,569, filled. A sell runs as a mirror: size −0.00404, limit 49,446 × 0.9975 = 49,322.385 cut **up** to 49,323, filled at the bid. On an account of 10,000 the same steps give 0.040448 → 0.04044.

**The name.** The order carried a name of 32 characters, starting `fe0ef21076`. It is worked out from five things only: the book (L-0), the cause (the bell of 2026-12-26 00:00 UTC), the coin (BTC), the leg (a plain move) and the try (the first). No size, price or clock reading goes into it. A desk restarted after a kill works out the same name, asks the exchange about it, and never sends it twice.

**Under the minimum: skipped, never enlarged.** A target worth exactly 10 dollars is 0.0002022 BTC, cut to 0.0002 at the lot, worth 9.8892 dollars. On both accounts it became SKIPPED: orders received 0, alerts 0, nothing left over. Of the 20 orders the exchange received in the fixture's thirty homes, 0 were larger than the target asked and 0 had a limit past the cap; on a grid of 9,600 sizes and 400 limits, 0 rounded up.

**What the red legs broke.** With sizes rounded to the nearest lot instead of toward zero, all five checks failed: ETH came out 0.0952 against the hand's 0.0951; the exchange received 1.64 SOL, not 1.63; the 10-dollar target became 4.5 NEAR, worth 10.00575, and was sent instead of skipped; 4,736 of the 9,600 grid sizes rose above the target; 20 of 24 orders reached the exchange too large.

## 6 · The twenty kills

F-E3-5 shows twenty kill points, all green: four jobs, each killed at five places. The desk then started twice: one minute after the INTENT page, and five minutes after. Every job ended where its unbroken run ends, with nothing left over: buy, BTC 0.00113 to 0.00227; sell, BTC 0.00227 to 0.00113; turn of sign, ETH -0.0508 to 0.0338; part fill, a BTC buy of 0.00114 half filled (0.00057) and finished by a second try. Each also bought 0.11 ZEC.

| Where the desk was killed | What the restart found (orders the exchange knew) | What the page says | Fills counted once? |
|---|---|---|---|
| Buy · before the order | INTENT open; 0 known | 0 found, 2 sent, 2 fills | yes |
| Buy · sent, no answer yet | INTENT open; 1 known | 1 found, 1 sent, 2 fills | yes |
| Buy · answered, no page yet | INTENT open; 2 known | 2 found, 0 sent, 2 fills | yes |
| Buy · page written, no commit | no INTENT open | written by the killed run: 2 fills | yes |
| Buy · between two coins | INTENT open; 1 known | 1 found, 1 sent, 2 fills | yes |
| Sell · before the order | INTENT open; 0 known | 0 found, 2 sent, 2 fills | yes |
| Sell · sent, no answer yet | INTENT open; 1 known | 1 found, 1 sent, 2 fills | yes |
| Sell · answered, no page yet | INTENT open; 2 known | 2 found, 0 sent, 2 fills | yes |
| Sell · page written, no commit | no INTENT open | written by the killed run: 2 fills | yes |
| Sell · between two coins | INTENT open; 1 known | 1 found, 1 sent, 2 fills | yes |
| Turn of sign · before the order | INTENT open; 0 known | 0 found, 3 sent, 3 fills | yes |
| Turn of sign · sent, no answer yet | INTENT open; 1 known | 1 found, 2 sent, 3 fills | yes |
| Turn of sign · answered, no page yet | INTENT open; 3 known | 3 found, 0 sent, 3 fills | yes |
| Turn of sign · page written, no commit | no INTENT open | written by the killed run: 3 fills | yes |
| Turn of sign · between two coins | INTENT open; 1 known | 1 found, 2 sent, 3 fills | yes |
| Part fill · before the order | INTENT open; 0 known | 0 found, 3 sent, 3 fills | yes |
| Part fill · sent, no answer yet | INTENT open; 1 known | 1 found, 2 sent, 3 fills | yes |
| Part fill · answered, no page yet | INTENT open; 3 known | 3 found, 0 sent, 3 fills | yes |
| Part fill · page written, no commit | no INTENT open | written by the killed run: 3 fills | yes |
| Part fill · between two coins | INTENT open; 2 known | 2 found, 1 sent, 3 fills | yes |

"Found" means an order the dead run had sent, taken as it stood, not sent again. At one minute the desk asked nothing and wrote nothing in all twenty. In the four "answered, no page yet" cases a half-written line (put there by the fixture) was set aside and reported. Across the twenty homes 70 orders reached the exchange, no name twice; 70 fills, each on one page; books equal the statement to the cent.

**The rule that makes it safe.** An INTENT page is written before any order. Order names are computed from the cause, so a restart makes the same names and can ask about them. A fill bearing our name is ours, whatever page was written. An INTENT older than two minutes covers nothing (the fix-round leg): a later run writes its own, and one order of 0.00303 BTC went out under one name.

**A twenty-first case.** Three tries used up, killed after the third: the restart sent no fourth and left BTC at 0.0017.

**The red legs.** Names made from the clock: the restart sent a second order for the same try, and in the twenty-first case a fourth try (BTC 0.00227, not 0.0017). Any old INTENT taken as covering: two names, BTC 0.00606 held instead of 0.00303. All three were caught.

## 7 · Hands off, exits pass, the turn of sign, the way out

Scratch homes, play money. Fixtures 8 to 11 are GREEN, each with its break shown.

**Hands off (F-E3-8).** The desk had sold 0.001 BTC; a hand bought 0.004. The exchange shows 0.003; the desk's own fills explain -0.001. BTC is FROZEN: no order in BTC at that bell or the next, one alert per UTC day. An open order not ours (sell 1 SOL at 90) freezes SOL at -0.77 and is not cancelled. 500 DOGE, outside the book, is reported, not touched. `risk 0.5`, typed meanwhile, halves ETH and NEAR only. `release BTC` is refused without a terminal and with `yes` piped in (exit 2, log unchanged). At a terminal `yes` records one order. Nothing moves before the next bell; there BTC goes from the +0.003 found to -0.00049 in two orders (sell 0.003 to close, sell 0.00049 to open). Break: a desk that "corrects" sells the hand's BTC down to -0.00099; caught.

Fix round:
- **A distrusted reading never becomes the baseline** (printed under F-E3-4). The desk bought 0.0951 ETH; a hand adds 0.02; a bell runs with the exchange's clock 3 s off and judges nothing. Its page keeps 0.0951. Next bell: ETH FROZEN at 0.1151. Break: the page takes 0.1151 for its own and the desk sells 0.0517.
- **A release is spent only when applied.** `release ETH` is typed; the next bell judges nothing (clock 3 s off) and the release is not used up. The bell after applies it: sell 0.0734, from 0.1051 to 0.0317. Break: the release marked seen too early; ETH stays frozen.

**Exits pass (F-E3-9).** The twin wished BTC to shrink, ETH to close, SOL to grow, NEAR to turn. Under a bad second price (-4.76 % where 1 % is allowed) and under a tape lacking 60 of about 3,562 bars (1.68 %), the same result:

| coin | twin's tick and shadow (share of account) | desk (coins) | |
|---|---|---|---|
| BTC | +0.0952943 → +0.0721685 | +1.23847 → +0.94941 | shrinks |
| ETH | +0.0233886 → 0 | +10.2797 → 0 | closes |
| SOL | -0.103377 → -0.103377 | -1222.47 → -1222.47 | does not grow |
| NEAR | +0.0205045 → 0 | +15021.3 → 0 | does not turn |

Said openly: **a silent witness is no block in the twin's tick.** There SOL grows, -0.103377 → -0.135435, and NEAR turns, +0.0205045 → -0.0135442. The keel blocks instead: the shadow and the desk give the table above, with "NO WITNESS" on SOL and NEAR at both bells. Break: the old rule put back leaves BTC and ETH exactly as held in all three layers; caught.

**The turn of sign (F-E3-11).** Two orders: close (reduce-only, all that is held), read, open. ETH: buy 0.0508 to close; three fresh readings; the mid had moved from 2,950 to 3,010, and the open is sized from the last: 0.10 × 997.95 / 3,010 → buy 0.0331. Only dust turns in one order: 7.2 NEAR worth 9.36 dollars (minimum 10), sell 83.9 = 7.2 + 76.7. When a hand closes the position between the two, the coin is FROZEN and no open is sent. Break: a single order leaves BTC at -0.00226, twice the wanted -0.00113. Fix round: the close fills (buy 0.0951 ETH), the open of 0.0031 ETH is under the minimum and is not sent; the page says 'CLOSED, OPEN SKIPPED' where it said 'SKIPPED'.

**The way out (F-E3-10).** `flatten`, typed, ends flat in the five coins by reduce-only orders, opens nothing and leaves DOGE at 500, under each stop (orders sent):

1. keel off its seal: 5
2. a chain of the record broken: 5
3. the twin disagrees: 5
4. a coin frozen (ETH 0.04, a hand's): 5; ETH stays listed frozen until `release`
5. the desk's own chain broken: 5; the page in a file of its own
6. an INTENT 30 s old: 3, the three coins held
7. the rehearsal switched off: 5
8. the order log broken: 5; exit 2, it says "COULD NOT BE RECORDED"
9. the exchange silent: 0 by the command, 5 by the first run in which it answers

Break: ENGINE-2's order of precedence leaves the account open under a broken chain.

Fix round:
- **An order in flight** (buy 0.00303 BTC, landing 8 s after it was sent, after the flatten): the command says it may still land; the run at 300 s sells 0.00303; flat.
- **Clocks six seconds apart**: the flatten judges by this Mac's clock alone; 2 orders, flat. Break: 12 answers refused for their age, nothing sent, and the first words are 'WAS NOT FLATTENED'.
- **Truthful first words**: 'was ONLY PARTLY flattened' with ETH 0.0651 left (the next runs finish it). The old words began "was flattened".
- **Two flattens at once**: the second waits 6.6 s; the first sent 4 orders, the second 0; pages 1 to 6, each once.

**The ONE thing that stops it** is in truth two. Code that differs from its commit: nothing sent, nothing recorded, exit 2; the command names the file and the exchange's own screen. Git not answering in 60 s counts as differing. And a broken ledger of the pretend exchange: the desk is then off until the builder mends it. This second stop is read from the code and the command's own words; F-E3-10 has no leg for it.

## 8 · The accounts — the scripted fortnight's statement beside the books

F-E3-12, script A: 1,000 play dollars, 2027-01-04 to 2027-01-17, 85 bells. The exchange's statement, the desk's books and a ledger kept by hand hold the same 19 lines on the same days; largest difference 0.000000 dollars. Sums added here.

| lines | count | statement | books | difference |
|---|---|---|---|---|
| fills, cash moved (fee inside) | 8, one partial | -247.191668 | -247.191668 | 0.00 |
| fees, one per fill | 8 | 0.361162 | 0.361162 | 0.00 |
| funding | 9 (6 paid, 3 received) | -0.529808 | -0.529808 | 0.00 |
| deposit | 1 | +500.00 | +500.00 | 0.00 |
| withdrawal | 1 | -300.00 | -300.00 | 0.00 |
| closing cash | 15 days | 952.278524 | 952.278524 | 0.00 |

Check: 1000 - 247.191668 - 0.529808 + 200 = 952.278524. Closing coins agree on all 15 days. At 172 readings the desk's own sum equals the account value, to the cent. Alerts: 0.

**D2 · A transfer is never result.** Results are booked per UTC day. The deposit's day reads -0.7611 bps, the withdrawal's -0.5699, the opening day -2.2690, as the hand's. The rows name +500 and -300 as left out.

**D3 · The brake's index ignores transfers.** Fortnight: 0.999733379 before the deposit and at the bell that books it; 0.999557399 before and after the withdrawal; 0.995831683 at the end; brake FULL. The fix round (F-E3-15); red is the first writing put back:

| sequence | index, green | red |
|---|---|---|
| deposit 500 after a bell's first reading | 0.999935, FULL | 1.499935 |
| deposit 200 while at HALF | 0.763187, HALF | 0.963187, FULL, 5 orders that add |
| withdrawal 300 on a flatten page | 0.99987, FULL | 0.69987, HALF |
| deposit 400 on a between-bell page | 0.999831, FULL | 1.399831 |

**D4 · The gap, named.** EXECUTION is trading's cost beyond the paper book's 5 bps: each of the 8 fills cost 1.5 bps of its value (0.120378 dollars in all), -1.047479 bps over the fortnight (days 1, 3, 6, 11: -0.523536, -0.175604, -0.131548, -0.216792). POSITION is the rest of the gap; in script B (fills at the mid, so EXECUTION 0) it is the drift alone: 6.805057 - 35.547291 = -28.742234 bps, the hand's figure.

**Part-day first row.** Script C opens mid-day: its first row sums 4 bars (-2.29167 bps) and is marked. In the fortnight every row has 6 bars; none is marked.

**Red legs, all caught.**
- Deposit read as result: index 1.499733, the day +5000.6 bps, the withdrawal's -2002.4, brake FULL to HALF.
- No funding booked: 4 of 19 lines match; cash off by up to 175.883719 dollars.
- Lines stamped by two clocks: cash 800.610463 against 800.510833; 1 alert.
- Opening row left unmarked.
- Funding search as first written: 6 of 8 payments charged, cash +1.600000; books and exchange agree, so nothing would have alerted.

## 9 · The stop line, by hand

**What it is.** A second paper book, S-1s: what S-1 would have earned with a stop under every position. At each bell, every coin S-1 holds gets a fresh level, ten times the coin's 4h volatility away from that bell's close (below for a long, above for a short; about 17 %). A bell slept through leaves the old level standing. It is arithmetic on paper: no order rests anywhere, and nothing in the engine reads it.

**One hit, worked by hand** (F-E3-16, hand-made tape, distance 17 %). S-1 holds 0.2 of the account in AAA, long, valued at 100. Level: 100 × 0.83 = **83**. The next 4h bar opens 100, high 101, low 70, close 95. The low is under 83: a hit. The bar closed back above 83, so the stop loses at any fill (break-even slip −14.4578 %).

| fill | rule | price | against the close, bps | correction, bps |
|---|---|---|---|---|
| (a) at the level | 83 made 0.5 % worse | 82.585 | −248.30 | **−271.3526** |
| (b) 2 % worse | 83 made 2 % worse | 81.34 | −273.20 | −296.2526 |
| (c) the venue's bound | 83 made 10 % worse | 74.7 | −406.00 | −429.0526 |
| (d) the minute | close of the first minute to reach 83 (04:06) | 82.4 | −252.00 | −275.0526 * |
| (e) the extreme | the bar's low | 70 | −500.00 | −523.0526 |

The correction for (a), term by term:

1. Selling at 82.585, not holding to 95: 0.2 × (82.585 − 95) ÷ 100 = −248.30 bps.
2. Cost of the exit: 0.0005 × 0.2 = −1.00.
3. At the next bell AAA's mid is 96. S-1 gains 0.2 × (96 ÷ 95 − 1) = 21.0526; the line was flat and misses it: −21.0526.
4. Cost of coming back to 0.2: −1.00.

Sum: **−271.3526 bps**. The other fills change only term 1. (* Not printed in the transcript; recomputed the same way.)

**The day row.** 2027-02-01, five hits: S-1 −553.5704 bps; S-1s (a) −1268.6473, (b) −1357.8382, (c) −1718.5228, (e) −1886.7847; (d) has no figure: two of the hits have no minute fill. Check: S-1 plus the day's five (a) corrections gives −1268.6473.

**The two sentences it leans on**, from the venue's page "Take profit and stop loss orders (TP/SL)":

> "TP/SL market orders have a slippage tolerance of 10%."

> "The mark price is used to trigger TP/SL orders."

The first is fill (c). The second is what the line cannot know: a candle shows trades, so a wick the mark did not follow is counted here.

**The sealed-tape audit.** 29 hits; the stop costs 0.153 of Sharpe at fill (a) and 0.191 at (b); it beats holding to the close 2 times of 29. This is a measurement, not a recommendation.

**Honesty flags from the fix round.** Three things the line cannot settle are now said by a mark and an alert, not re-modelled:

- **A level set late.** A hit in the first bar of a level whose bell was acted on late is booked as before and marked (3 of 3 in the fixture).
- **A level dropped between bells.** A coin gone flat at a WATCH page loses its level; if that bar reached it, no hit is booked and one alert says so (AAA, BBB, CCC).
- **A missing bar.** A bar missing from the tape cannot be looked at; an alert says so.

## 10 · The second copy

**What a set holds.** One dated folder, four files: a bundle of the engine's whole repository (code, records, keel, orders, calls); the tape store as one archive; the timer's file; a manifest with each file's digest and size, the engine's commit and every chain's head. A set counts only if it verifies. Because it holds the operator's calls and orders it goes to two places only: a folder beside the engine, and the volume outside. Here the newest seven verified sets are kept; outside the machine removes nothing.

**When.** The first run of a UTC day with nothing else due writes it; a run with a bell never does. A backup is cut after sixty seconds; after a failure the machine waits an hour. The copy outside is made only while the volume is there, by the backup's own process: the watch and the board never look at the volume (0 questions in four runs).

**The way back, as run in scratch** (F-E3-17: 21 green legs, 5 red, 58 s).

| Step | Shown |
|---|---|
| Set written by an idle run | "backup ok"; bundle verifies; 3 of 3 digests match; 13 chains named |
| Clone from the bundle | stands at the manifest's commit |
| Unpack the tape store | 51 files |
| The clone's own verify | "ALL INTACT", "4 of 4 chains intact" |
| Heads against the manifest | 13 of 13 equal |
| The engine's one-command restore | exit 0, the same answer |

Also shown: the volume absent, the set stays here and is copied when it appears (4 of 4 files, byte for byte); the eighth set removes the oldest here, all 8 stay outside (10 by the end); a damaged set is named, not counted, alerted once; the newest verified is never removed; an alert at eight days plus one millisecond.

**Not run anywhere**, because they act on the real folders: stopping the timer, moving the damaged folders aside and the restored ones in, the check in place, starting the timer, reading the board (steps 1 and 5 to 8 of the operator's page).

**Red legs** — each break made the same check say False:

| Break | Result |
|---|---|
| Set made without the tape store | 0 tape files; verify "1 PROBLEM(S)" |
| A damaged set "waits" to be copied | backup started in 3 of 3 idle runs, not 1 |
| The watch asks the volume itself | 32 questions, not 0 |
| The typed backup's cut removed | still hung after six seconds, lock held |
| Refusal of the estate's folder removed | the place handed back |

**Where the first set was written:** `~/NaiadEngine.backups/2026-12-26_dff51d7/` — `engine.bundle` 905,456 B, `tape.tgz` 7,454,178 B, the timer's file, `MANIFEST.json` — by the timer's run of 16:30 UTC on 2026-12-26, in 9.8 seconds with no request to the outside. That run also noted a copy of the set on the outside volume; this session did not read the volume to confirm it. The typed command is `~/NaiadEngine/bin/naiad backup`.

## 11 · The rehearsal's OPEN page, the first bell, and the ways back

The OPEN page is page 1 of `logbook/DESK.jsonl`, written 2026-12-26 16:25:44 UTC under the engine's own lock: cash **1,000.00 play dollars**, no coin held, account value 1,000.0; SET LEVERAGE asked for the five coins and read back as 1× on each; eight questions put to the pretend exchange, one request to the venue's public prices. The stop line's opening line was written in the same act. The timer's 16:30 run committed both (`dff51d7`), then wrote the first backup set and committed what the backup wrote (`b534118`).

**The first bell the new code ticks closes at 20:00 UTC on 2026-12-26.** The desk does not trade the 16:00 bell, which closed before it opened: its first tick is the first bell that closes after its OPEN page, as for the shadow and the stop line. Twin pages from that bell on name the block rule that made them (`exits-pass-1`); older pages name none and replay by ENGINE-1's rule.

Ways back, mildest first:

1. `~/NaiadEngine/bin/naiad rehearsal off` — typed by the operator. The desk stops ticking; the twin, the shadow and the stop line go on. `flatten` still works.
2. The code returns to ENGINE-2 with `git -C ~/NaiadEngine revert --no-edit bc3250f..2635bf0` — ten commits, no merge among them. It keeps every record. Never `git reset`. Not run on the real engine; whether ENGINE-2's code then accepts the four new record files in its folder is untested.
3. Last resort, the restore point: move `~/NaiadEngine` aside, `git clone ~/NaiadEngine.backups/before-ENGINE3_bc3250f.bundle ~/NaiadEngine`, then `bin/naiad verify`. It holds the engine as it stood at 16:25 UTC and nothing written since. `docs/OPERATOR.md`, section "New code, and the way back from it", gives the steps.

## 12 · Fixtures, red legs shown

One pass, on committed code `afdef92` (promoted as `2635bf0`: the same code, brought level with the service's records), begun 2026-12-26T16:04:46Z, 1,214 seconds, all in scratch. 452 legs in all, 116 of them red legs that must fail and did.

| fixture | result | s | green / red | what the green legs showed; the most telling break caught |
|---|---|---|---|---|
| F-E3-1 The old record | GREEN | 18 | 11 / 18 | ruler sha256 `b3821063…` unchanged; ENGINE-1's bridge and two-ways check rerun to the same characters; the gate's 20 record files, the keel's seal and the sizing unchanged. One character changed in a twin page: named by file and line |
| F-E3-2 The pretend exchange is honest | GREEN | 0 | 21 / 2 | every rule on hand-worked figures; the statement reaches 173.095055, the hand's. Fee switched off: 173.72963 |
| F-E3-3 From a fraction to coins | GREEN | 1 | 24 / 5 | section 5 |
| F-E3-4 Read before write | GREEN | 2 | 16 / 12 | 8 orders left the desk, 0 sized from a reading older than five seconds; clock 30 seconds off: nothing sent, one alert. Limits made endless: the 5.2-second reading is traded on |
| F-E3-5 Killed at every point | GREEN | 18 | 38 / 3 | section 6 |
| F-E3-6 Silence | GREEN | 2 | 8 / 1 | four misbehaving orders, every coin at the hand's figure, 7 fills each on one page. Without the wait: ZEC 0.46, twice 0.23 |
| F-E3-7 Partial fills and refusals | GREEN | 8 | 17 / 8 | three tries a leg, leftovers due as the contract says, each refusal with the exchange's word. A cap of 6 %: a fill 502 bps through the mid, where 25 is allowed |
| F-E3-8 Hands off | GREEN | 11 | 10 / 2 | section 7 |
| F-E3-9 Exits pass | GREEN | 9 | 16 / 5 | section 7 |
| F-E3-10 The way out | GREEN | 31 | 21 / 10 | section 7 |
| F-E3-11 The turn of sign | GREEN | 3 | 8 / 2 | section 7 |
| F-E3-12 The accounts | GREEN | 3 | 15 / 5 | section 8 |
| F-E3-13 The exchange's limit and the guard | GREEN | 2 | 14 / 6 | leverage read back at 1x; at 3x additions stop, one alert; the guard passes 220.00 of 1,000 and stops 220.01. Margin rule off, keel removed: 1047.90 dollars of coins on an account worth 999.32 |
| F-E3-14 No hand on a venue, no switch in service | GREEN | 22 | 12 / 8 | 130 files searched, nothing found; one class can send an order, the pretend exchange's; `arm` and `live` print NOT BUILT, exit 2; 9 switches refused in a pretended service. A planted second exchange is named |
| F-E3-15 The helm and the keel, through the desk | GREEN | 37 | 23 / 5 | lowered dial acts between bells, raised one waits for yes; brake to HALF, FULL, BRAKE-HALT at the keel's lines; a deposit of 2,000 does not move it (section 8). A desk deaf to the dial is caught |
| F-E3-16 The stop line, by hand | GREEN | 58 | 22 / 6 | section 9 |
| F-E3-17 The second copy and the way back | GREEN | 58 | 21 / 5 | section 10. A set made without the tape store fails the way back |
| F-E3-18 Stateless and same twice | GREEN | 859 | 9 / 2 | 300 bells, a new process before each of 415 events: 28 files, the same bytes `d4986c12…`; replay and both audit files rerun identical. An engine given a memory: records differ |
| F-E3-19 The add-ons cannot hurt, and build aside | GREEN | 72 | 30 / 11 | a failing or hanging desk, stop line or backup leaves the twin's and shadow's pages byte-identical; a RED build is not promoted, a GREEN one is fast-forwarded, the timer's 7 pages kept. Promote made to read every transcript as GREEN: the RED build goes in, caught |

F-E3-18 ran its full 300 bells in 859 seconds, under fifteen minutes, so no fixture was shortened.

One leg of F-E3-1 reads a read-only copy of the real tape store; nothing there was written, locked or given a temporary file. 10 files and the store's record were copied, each file equal to the sha256 the record gives. The new code replayed 4 of 4 bells on the gate's record, each by the rule its page names; largest difference 0.0e+00, the bound 1e-12.

## 13 · The checkers' findings, fixed and not fixed, and every reading taken

Three checkers read the finished code without the builders' notes: one for the desk, one for the pretend exchange with the accounts and the stop line, one for the door (the watch, promotion, the backup). They gave 40 findings: 5 of rank A, 12 of rank B, 23 of rank C. After the fix round 28 are fixed, 7 partly, 5 not.

### (a) Every finding

A number in the last column is the fixture F-E3-n that shows the fix: a green leg on the checker's own sequence, and a red leg with the old behaviour put back.

| Finding | Rank | What was wrong | Outcome |
|---|---|---|---|
| desk D1 | A | A flatten forgot an order sent seconds before; it landed after "flat" | FIXED · 10 |
| desk D2 | A | A reading the clock check distrusted still became the starting point | FIXED · 4 |
| desk D3 | A | Flatten sent nothing when the two clocks stood over 5 s apart, and said it had flattened | FIXED · 10 |
| desk D4 | B | A typed release was used up by a tick that could not apply it | FIXED · 8 |
| desk D5 | B | The first tick traded a bell that closed before the rehearsal opened | FIXED · 7 |
| desk D6 | B | A frozen coin's leftover started the desk every five minutes | PARTLY · 7; the "coin with no price" half is left: files alone cannot tell a price is back |
| desk D7 | B | What a flatten left was not taken up by the next run | FIXED · 10 |
| desk D8 | C | A leftover addition was forgotten when the next bell fell under a stop | FIXED · 7 |
| desk D9 | C | An old plan of orders could let one name be sent twice | FIXED · 5 |
| desk D10 | C | The clock alert between bells repeated every five minutes | FIXED · 10 |
| desk D11 | C | Six small things | PARTLY: no order leaves after 90 s (7), the fixtures are committed; four left (a cancel not confirmed, a hair of rounding, own open orders at later readings, flatten's door checks) |
| exch F1 | A | The brake read a deposit as gain and a withdrawal as loss | FIXED · 15 |
| exch F2 | A | The exchange spoke two clocks; the desk froze its own coin | FIXED · 12 and 4 |
| exch F3 | B | Funding prints that arrived late were never charged | PARTLY · 12; a print known only after a later print of the same coin is still lost |
| exch C1 | C | The desk's own sum uses the exchange's marks, not the mids it read | NOT FIXED: would change the audited page |
| exch C2 | C | Two extra STATUS words; a name refused at the door was burned | PARTLY: the name is free again (selfcheck only); the two words stay, now written down |
| exch C3 | C | The opening day's row set a part-day against a whole day, unmarked | FIXED · 12 |
| exch C4 | C | A line-for-line difference alerts but stops nothing | NOT FIXED: needs a new record file |
| exch C5 | C | A resume is spent at the first tick, whatever the brake's state | NOT FIXED: holding it could end a later halt unseen |
| exch C6 | C | Two writers did not heal a line cut by a kill | FIXED · 16 for the stop line; the desk's ledger the same way, no leg of its own |
| exch C7 | C | Stop line: a level set late, a level dropped, a missing bar | PARTLY · 16: each is now SAID by a flag and an alert, not re-modelled; the missing bar by selfcheck only |
| exch C8 | C | The same as desk D2, second case | FIXED · 4 |
| exch C9 | C | At opening the desk builds its exchange itself | NOT FIXED: opening only |
| door D-1 | B | Two flattens typed at once cut the desk's chain | FIXED · 10 |
| door D-2 | B | Promotion never checked that the fixtures ran on the code promoted | FIXED · 19 |
| door D-3 | B | A build could change the keel and its seal, and be promoted | FIXED · 19 |
| door D-4 | B | A damaged alerts page could stop the twin's page | FIXED · 19 |
| door D-5 | B | A damaged set kept the backup starting at every idle run | FIXED · 17 |
| door D-6 | B | The stop line's runner had no workbench guard | FIXED · 16 |
| door D-7 | B | The watch itself touched the outside volume | FIXED · 17 |
| door C-1 | C | A line cut by a kill in the exchange's ledger turned the desk off | FIXED · 19 |
| door C-2 | C | One unreadable file turned all three add-ons off | FIXED · 19 |
| door C-3 | C | Flatten's words were untrue when the exchange's ledger is broken | FIXED · 10, and the operator's page |
| door C-4 | C | The operator's page gave the wrong order of a run | FIXED: words only |
| door C-5 | C | The typed backup held the engine's lock with no limit | FIXED · 17 |
| door C-6 | C | The twin's delay can pass "90 and ten" seconds | NOT FIXED, as ruled |
| door C-7 | C | A git that does not answer in 60 s closes the way out | PARTLY: rule kept, as ruled; the sentence now says why and what to do (10) |
| door C-8 | C | The add-ons ran before a page still owed to the shadow | FIXED · 19 |
| door C-9 | C | A set could be placed inside ~/Naiad; a scratch set bundles the code's repository | PARTLY · 17: the first is refused; the second is left by design |
| door C-10 | C | Promotion missed a command typed by a relative path | FIXED · 19 |

### (b) Found by the fixture writers, and fixed

- Slow answers read as a clock that is off. The clock is now judged as each answer arrives (F-E3-4).
- The last addition at a full book was refused for margin three times. It is now sized to fit, toward zero (F-E3-13).
- A dropped addition raised its alert twice. Once now (F-E3-7).
- One refused alert per try. Now one per coin per tick, with the count of tries (F-E3-7).

Also fixed in passing: a crash in the between-bell run under a clock that is off; the leverage alert in plain words; a turn whose close filled and whose opening was too small now reads "CLOSED, OPEN SKIPPED".

### (c) Readings taken where the text was silent

1. The block rule lives in a wrapper, `core/blockrule.py`, so `core/tick.py` keeps its bytes.
2. `verify`'s ADD-ONS line sits above the verdict; the verdict and the exit code are as before.
3. An add-on that failed and already said so exits with its own code (3): one failure, one alert.
4. The backup waits an hour after a failed automatic run; the typed command is never held back.
5. The stop line heals at the next run, by a marker file (`ledger/.stopline.seen`).
6. The shadow page's order count counts only the shadow's own orders; release and rehearsal lines have their own series (D00001…).
7. A typed flatten closes the play account BEFORE its order is recorded, so the shadow's page for it is stamped some seconds later than without a rehearsal.
8. F-E3-1 reads the real tape store through a read-only copy, each file held to its recorded sha256: the gate's four bells lie after the sealed snapshot's end, and the contract forbids writing there.
9. A silent witness is no block in the twin's tick (only the two blocks A2(a) names); F-E3-9 shows this openly.
10. Funding is charged at the mark, as the contract says, though the venue's page says oracle.
11. The desk's first tick is the first bell that closes after its OPEN page.
12. The watch reads only the list of names above the outside volume, never the volume.
13. ENGINE-2's fixtures F-E2-8 and F-E2-13 are no longer green, by construction: one edits text that changed, the other expects ENGINE-2's transcript.
14. `rehearsal off` acts at once; `rehearsal on` and `release` count from their bell.
15. The part-day mark goes by the desk's first tick, not by the day of its OPEN page.
16. A scripted clock that steps back can make a question "since a time" miss one event; fixtures only, written down.
17. A turn of sign killed after its close restarts as a plain move under a second plan; no name goes twice.

### (d) Known and left as it is

- The refused alert repeats every five minutes while a flatten's leftover lasts (`desk/desk.py:540`).
- The outright-failed flatten's sentence shows a raw error name (`bin/naiad:367`).
- "N reduce-only order(s) sent" counts tries.
- The board counts the part-day first row as a day.
- The failed-backup alert lacks a full stop (`backup/backup.py:850`).
- "CLOSED, OPEN SKIPPED" is not counted among skips.
- The rehearsal's cost per question grows with its ledger (now bisected).
- A plain tick writes "follows T-1" even when handed T-2's holdings (audit path only).
- A refusal's word received just before a kill is on no page after the restart.

NOT run anywhere: the watchdog at its real 330 seconds (only with a shortened limit, in scratch); the way-back steps on the real folders; a revert of the promotion on the real engine. Fix legs for the desk drive it directly, not through the watch.

## 14 · File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/reports/BUILD_2026-12-26_ENGINE3.md` | yes | yes | by publish() | by publish() | git + remote | under 64,000 B · 0.40 % |
| `exchange/queue/2026-12-26_ENGINE3_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 66,9xx B · 0.42 % |
| `exchange/status/LEDGER_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | about 183,000 B · 1.14 % · **FLAGGED** (over the trip-wire before this session) |
| `research_outputs/engine3/{PROGRESS.json, RULINGS_2026-12-26.md, AUDIT_BLIND.json, AUDIT.json, FIXTURES_ENGINE3.txt}` | yes | yes | one commit before publish | with this publish | git + remote | n/a, not synced |
| `_reviewer_box/engine_mirror/2635bf0/` (the reviewer's copy, 110 files) | yes | no — git-ignored | never | never | copied from `~/NaiadEngine` at `2635bf0` | n/a |
| `_reviewer_box/engine_mirror/52c4b8f/` (the gate's copy, 72 files) | yes | no — git-ignored | never | never | copied at the gate | n/a |
| `~/NaiadEngine/` code, `docs/OPERATOR.md`, `bin/promote` | yes | its own repository | 2635bf0 | never — no remote, by contract | local git + the daily set | n/a |
| `~/NaiadEngine/` `pretend/LEDGER.jsonl`, `logbook/DESK.jsonl`, `ledger/STOPLINE.jsonl` and their heads | yes | its own repository | dff51d7, then by each run | never | local git + the daily set | n/a |
| `~/NaiadEngine/ledger/DESK.jsonl` | not yet — written when the first UTC day closes | — | by the run that writes it | never | local git + the daily set | n/a |
| `~/NaiadEngine/` `status/BOARD.md`, `status/ALERTS.md` | yes | its own repository | by each run | never | local git + the daily set | n/a |
| `~/NaiadEngine/ledger/.stopline.seen`, lock files, `status/watch.log` | yes | no — ignored | no | no | nothing; remade by the next run | n/a |
| `~/NaiadEngine.backups/before-ENGINE3_bc3250f.bundle` (the restore point) | yes | no | no | no | itself; one file, 359,197 B | n/a |
| `~/NaiadEngine.backups/2026-12-26_dff51d7/` (first set: `engine.bundle`, `tape.tgz`, the timer's file, `MANIFEST.json`) and `SECOND_COPY.json` | yes | no | no | no | the copy outside, when the volume is there; newest seven kept | n/a |
| `/Volumes/LaCie/naiad-backups/engine/` | as the 16:30 run noted it; not read by this session | no | no | no | written only by the machine's own runs | n/a |
| `~/NaiadEngine.build/` | no — removed after promotion | — | its commits are in `~/NaiadEngine` | — | — | — |
| `~/Library/LaunchAgents/com.naiad.engine.watch.plist` (the timer) | yes, loaded, untouched | no | no | no | a copy in each daily set | n/a |
| `scripts/routine_jobs.json`, `scripts/backup_estate.py` | yes | yes | unchanged | — | git + remote | n/a |

By sha256:

| file | sha256 |
|---|---|
| `research_outputs/engine3/AUDIT_BLIND.json` | `c6759a8b27afcceb71cbbb40758a5cbdcb94d481303085f006a874ec65670a5d` |
| `research_outputs/engine3/AUDIT.json` | `65f8d1ac8f528a94195257e84a5b2dd238c1fe7c508b9b715692c6aa583f6f5b` |
| `research_outputs/engine3/RULINGS_2026-12-26.md` | `14cbaa22b2ff8bf7a9b2983cb4b4cfb9b74d6b91a2943e64622930d7475df912` |
| `research_outputs/engine3/FIXTURES_ENGINE3.txt` | `40d7a228c11beff3f7815149bdbcc05ce48a640867fb7ed962c1f7f0939a1b7e` |
| `keel.json` in service, unchanged | `a06d1a269401d8a53ef27b5ce0adb9f8d9617439e46bd9a2c2f37ccf7dc35250` |
| the contract as received | `e7a1347a4fc2e602f3cea21d7fabd49abc341333e2284f952637ed0a0580cc46` |

## 15 · STATUS

Appended in the same act to `exchange/status/LEDGER_APOLLO.md`:

```
=== STATUS_APOLLO — 2026-12-26 — ENGINE-3 · THE ORDER DESK, AGAINST A PRETEND EXCHANGE ===
NOW: the paper engine also rehearses an order desk on a pretend exchange with 1,000 play dollars, keeps a paper stop line and a daily second copy; nothing is live, no key exists.
LAST EVENT: ENGINE-3 built aside, promoted to ~/NaiadEngine at 2635bf0 (from bc3250f); exchange/reports/BUILD_2026-12-26_ENGINE3.md.
FACTS (max 6):
  [CONFIRMED] fixtures 19 of 19 GREEN in one pass on committed code afdef92; 452 legs, 116 of them red legs that failed as they must.
  [CONFIRMED] two blind audits: 51 of 55 rows within tolerance; the 4 DIFFERS rows are one reading (which coins count on the twenty most violent days).
  [CONFIRMED] three blind checkers proved 40 findings, 5 of them serious; 28 fixed, 7 partly, 5 not, each named in section 13.
  [CONFIRMED] promotion by fast-forward at 16:25:31Z; verify ALL INTACT; 39 earlier record files kept their sha256; restore point fa280e38….
  [CONFIRMED] rehearsal and stop line opened 16:25:44Z; the timer's next three runs: backup ok, nothing due, nothing due; first set 2026-12-26_dff51d7.
  [CONFIRMED] on the sealed tape the desk tracks the twin to 0.59 % a year (T-1) and the paper stop line costs 0.153 of Sharpe at its mildest fill.
PENDING: the first desk tick on a real close (20:00Z); rulings on section 13's readings and the DIFFERS reading; the revert and the way back unrehearsed on the real folders; close acts TC10, TC11, X.
NEXT: type ~/NaiadEngine/bin/naiad status after 17:00 Buenos Aires; stage 1 day 1 is 2026-12-27; ENGINE-4 reads the rule of the hand again before any key.
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
