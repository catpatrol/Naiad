# BUILD · ENGINE-2 · THE KEEL, THE CLOCK AND THE HELM

Run date 2026-12-26 · builder HEPHAESTUS (Claude Code, local) · contract `exchange/queue/2026-12-26_ENGINE2_APOLLO.md` (sha256 as received `4923ec0a…cff438`) · everything here is paper: no key, no account, no order exists.

## 1 · The answers

| question | answer |
|---|---|
| Fixtures | **14 of 14 GREEN**, each with its break shown, in one pass on the committed code (`research_outputs/engine2/FIXTURES_ENGINE2.txt`) |
| In service? | **IN SERVICE `7aa9baa`** — `~/NaiadEngine` fast-forwarded from `a2207c3`; `verify` ALL INTACT; every page and row written before promotion kept its sha256 (26 tracked files of records, status, configuration and setups compared before and after) |
| Keel and shadow book | first seal written (keel sha256 `a06d1a26…c35250`, line 1 of `helm/KEEL.jsonl` names this contract); OPEN page written 2026-12-26 10:48:44 UTC; the books begin flat; commit `5bd84bf` |
| Timer | **TIMER LOADED** — `com.naiad.engine.watch`, every five-minute mark and at load; its first three runs are in section 6 |
| The shadow book's first bell | the candle that closes at **12:00 UTC = 09:00 Buenos Aires, Saturday 26 December 2026** |
| Blind audit (sleep table, keel table) | **53 of 53 within tolerance; DIFFERS rows: none** |
| Build copy | `~/NaiadEngine.build` removed after promotion |
| Reviewer's copy | `_reviewer_box/engine_mirror/7aa9baa/`, 68 files (git-ignored) |
| Stage 1 can first be judged | 2027-01-10 UTC (section 9) |

**What the operator must know before the rest.**

1. The machine now runs by itself every five minutes while this Mac is awake and logged in. With no bell due a run takes a tenth of a second and asks the network nothing. Nothing was changed in the Mac's power settings: a sleeping Mac misses bells, and the attendance page will say so.
2. To look: `~/NaiadEngine/bin/naiad status`. To stop the shadow book: `~/NaiadEngine/bin/naiad halt`. To remove the timer: `launchctl bootout gui/$(id -u)/com.naiad.engine.watch; rm ~/Library/LaunchAgents/com.naiad.engine.watch.plist`.
3. To return the code to ENGINE-1 (untested on the real engine; remove the timer first, because the old code has no `watch`): `git -C ~/NaiadEngine revert --no-edit a2207c3..7aa9baa`. It keeps every record. Never `git reset`.
4. Two things were seen for the first time only in service and only partly: a commit made by a run under the timer worked (`381f373`); a notification raised under the timer has not happened yet, because no alert has.
5. The reviewer's copy leaves out the four files of `helm/*.py`, by the letter of Part 0 step 6 (section 11, item 21).
6. `~/NaiadEngine` still has no second copy anywhere: no remote, by contract.

## 2 · What was built, part by part

**Part 0 · The gate and the copy.** The engine in service was checked (`verify` ALL INTACT, tree clean, commit `3df859a`) and copied to `~/NaiadEngine.build`. Everything below was built and tested in that copy and in scratch folders. The engine in service kept running its daily job on its old code the whole time — it wrote two pages at 10:06 UTC while the build was under way — and received the new code only by the promotion of Part G. A copy refuses to write a record: a folder whose name ends in `.build` will not run `watch`, a helm verb, `call` or `keel seal` unless it is pointed at a scratch home.

**Part A · Readings and repairs.** The operator's rulings on ENGINE-1's findings are on the record (`research_outputs/engine2/RULINGS_2026-12-26.md`). Three repairs: a `call` whose box lies far from the last close says so before asking for `yes`; every command refuses what it does not understand, in one sentence, exit 2, nothing written; `tick` and its `--mode` are gone, `twin` is the daily job's name for `watch`, and `live` prints `NOT BUILT`.

**Part B · The keel.** A small file, `keel.json`, holds the limits the machine cannot edit: no price, no witness, the coin cap (0.30), the largest addition in one bell (0.20), no borrowing (the sum of holdings never above 1), and the brake (half size after a loss of 0.20 from a high, full again at 0.15, halt at 0.40). The file is sealed: its sha256 is written to `keel.seal` and to a chained log by the one command `keel seal`, which needs a terminal and a typed `yes`. A keel that differs from its seal stops the shadow book and raises an alert; the twin is not touched. No helm verb can change a keel value.

**Part C · The shadow book.** S-1 is what a live machine on this Mac would have held: the twin's T-1 wish, cut by the keel, turned by the operator's dial and bias, filled at the price of the moment the machine actually acted, and only at bells the machine actually attended. Two helper books split the difference: S-1a (timing only) and S-1b (timing and keel). Every day the gap S-1 − T-1 is written as TIMING + KEEL + HAND, and the three add up to the last digit. The reviewer's two tables were audited blind (section 5).

**Part D · The clock.** `watch` is the one command the timer and the daily job both run. With no bell due it ends in a fifth of a second and asks the network nothing. At a bell it first serves the shadow book (five home coins, the witness, the mids — about eight seconds), then fetches the rest and writes the twin's pages exactly as ENGINE-1 did. One run at a time, by a lock; a run that overstays four minutes gives up and says so; a run killed at any point leaves a record the next run completes without writing anything twice. Every bell gets a line in the attendance ledger: ON TIME, LATE, MISSED or NOT SERVED, with ASLEEP lines for the stretches the Mac was not running.

**Part E · The helm.** Six verbs typed by a hand at a terminal — `halt`, `flatten`, `resume`, `risk`, `bias`, `book` — each written as an order in a chained log. Orders that take risk away act in the same run with no question; orders that can add risk ask for `yes` and wait for the next bell. The twin never reads an order: its pages are byte-identical with and without forty of them.

**Part F · Alerts, the board, stage 1.** Each event the operator should hear of raises one line in `status/ALERTS.md` and one macOS notification, once. `status/BOARD.md` is the one page that says what the machine is doing now; `status/ATTENDANCE.md` shows the bells. `stage1` prints the five conditions under which the paper machine may be called dependable. `docs/OPERATOR.md` is the operator's manual, its examples pasted from a practice copy.

**Checks beyond the fixtures.** Three checkers, each blind to the builders' notes, read the book, the watch and the door; their findings were fixed by two further builders on disjoint files, and all fourteen fixtures were then run in one pass on the committed code. What was not fixed is in section 11.

**What ENGINE-2 is not.** No key, account, wallet, testnet or order desk; no request to the venue's exchange endpoint (F-E2-12 lists every address in the code: the public info endpoint and Binance's public REST); no tuning — every value is declared; no change to the ruler, the six attachments, T-1, T-2, the sizing file or any page written before promotion; no change to the Mac's power settings.

## 3 · The keel — each rule, with the worked example that shows it biting

The keel is a short list of limits the shadow book cannot cross: all positions 1.00 of the account, one coin 0.30, largest addition 0.20, a witness required, and a brake at 0.20 / 0.15 / 0.40. At each bell the twin states what it wishes to hold. The keel reads each wish as two parts. The KEPT part is what stays of the position already held; it may always shrink. The NEW part is the rest; only this part is refused or cut. When a wish is zero or changes sign, nothing is kept.

Fixture F-E2-2 proves each rule on hand-made tapes, with figures worked in its own text. Tape one: five coins A to E, every price 100, so only the cost of a change moves the account. Tape two (the brake): three coins at one price; the twin wants 0.30 each from bell 2.

| Rule | Hand-made case (wished · held) | What the keel allowed | Word on the page |
|---|---|---|---|
| No price for the coin: nothing changes, in any of the three books | Bell 2: A wished 0.25, held 0.10; B wished 0, held 0.20 | A stays 0.10, B stays 0.20, even in the book with no keel | NO PRICE |
| No answer from the witness: nothing new | Bell 3: A wished 0.25 (held 0.10); B wished 0; C wished -0.10 (held +0.20); D wished 0.05 | A stays 0.10. B closes to zero and ends flat. C turns sign: nothing kept, the new -0.10 refused, flat. D's reduction to 0.05 passes | NO WITNESS |
| One coin at most 0.30 | Bell 4: A wished 0.35, held 0.10 | New part 0.25 cut to 0.20; A = 0.30 | COIN CAP |
| New part at most 0.20; the rest waits one bell | Bell 5: B wished 0.28 from flat. Bell 6: B wished 0.28, held 0.20; A wished 0, held 0.25 | Bell 5: B takes 0.20. Bell 6: B takes the remaining 0.08, no bite; A's exit of 0.25 goes through whole | LARGEST ADDITION |
| Kept plus new over 1.00: every new part times one λ | Bell 8: twin's sum 1.15. Kept 0.85, new 0.10 + 0.05 + 0.15 = 0.30 | λ = (1.00 - 0.85) / 0.30 = 0.5. A 0.25, C -0.275, E 0.195. B's reduction 0.28 to 0.23 untouched. Sum 1.00 | NO BORROWING |
| Loss from the high at or above 0.20: half size | Brake bell 3: price falls 23 % on 0.90 held; loss 0.20745 | Each coin sized 0.15 | HALF |
| Full size again only at loss 0.15 or less | Bell 4: loss 0.162675. Bell 5: loss 0.140175 | Bell 4 still HALF. Bell 5: each coin back to 0.30 | FULL |
| Loss at or above 0.40: flat, and flat until `resume` | Bell 6: falls 30 % on 0.90; loss 0.4104. Bell 7: twin wants 0.30 a coin | Flat at bell 6, flat at bell 7 | BRAKE-HALT |
| `resume` sets the high to the account | Bell 8: `resume` typed | S-1: loss 0, FULL, takes 0.20 a coin (largest addition again). S-1b has no operator and stays flat for good | FULL |
| Under the operator's `halt` the brake counts and alerts, moves nothing | S-1 halted from bell 3, holding 0.30 a coin | Brake goes HALF (bell 3), FULL (bell 4), HALF (bell 6). S-1 holds 0.30 throughout. 3 alert lines for S-1; 6 lines and 6 notifications with S-1b's three | HALT |
| A reduction passes every rule but HALT and NO PRICE | Bell 9: twin goes flat | S-1b exits its whole 1.00. S-1, under `halt`, moves nothing | (none; HALT for S-1) |

Two checks close tape one. The keel never made a position larger than the twin's, except bell 2's B, where a reduction was blocked for want of a price. And S-1b's account after bell 8 is the hand figure: changes of 0.60 + 0 + 0.45 + 0.30 + 0.25 + 0.33 + 0.47 + 0.20 = 2.60, so 1 - 0.0005 x 2.60 = 0.9987.

**Resume after a WATCH page.** A harder case: BRAKE-HALT at bell 6 while coin C has no price, so C stays at 0.30 and A and B go flat. `resume` is typed for bell 8. Bell 8's candle is late; 130 seconds after the close a between-bells run writes a WATCH page that closes C. That page is stamped bell 8 but carries bell 7 as the last bell acted on. The BELL page of bell 8 then honours the resume: FULL, 0.20 a coin.

**Red leg 1: the keel removed.** The same tapes trade through. S-1b holds what the keel-less book holds at every bell: 1.15 of the account at bell 8, and 0.30 a coin through a loss of 0.3424. Of the 18 legs, 13 fail: every one that names a rule of the keel or the brake. The 5 that still hold are not the keel's: bells 1 and 7, where nothing bites; bell 2's NO PRICE; bell 9's HALT; and that S-1b never exceeds the twin. The brake raises 0 alerts, not 6. With the keel back, every leg passes again.

**Red leg 2: the WATCH page as it was before the repair.** Without the last bell acted on, the engine asks "since the last bell" of the WATCH page's own stamp, bell 8. The resume is lost: the order is consumed, the page says RUN, and S-1 stays flat in BRAKE-HALT.

The transcript ends this fixture: `F-E2-2: GREEN`.

## 4 · The shadow tick worked by hand, and the gap that adds up

**The three books.** S-1a takes the twin's T-1 holding and fills it at the mid price of the moment the engine ticks: no keel, no helm. S-1b is the same, passed through the keel and its brake. S-1 is the full shadow: helm, then keel. Per closed day, TIMING = S-1a - T-1 (lateness, sleep, the price of the moment), KEEL = S-1b - S-1a, HAND = S-1 - S-1b. `shadow/book.py` (lines 349-350) computes exactly these three subtractions of daily nets, plus "S-1 minus T-1"; it matches the contract.

**F-E2-4, by hand (GREEN, 69 s).** Two coins, A and B. The twin's holding is given at each tick. S-1 runs under a dial of 0.5 from tick 2. Cost is 0.0005 per unit changed. Accounts start at 1.

| Tick | Bell, lateness | Closes -> mids | Twin wants | Account after: S-1a · S-1b · S-1 |
|---|---|---|---|---|
| 1 | 20:00, 20 s, ON TIME | mids A 100.5, B 49.8 | A +.20, B -.10 | .99985 in all three |
| 2 | 00:00, 20 s | A 102 -> 102.51, B 51 -> 50.49; funding print .0002 on A | A +.20, B -.35 | 1.002260436 · 1.002285436 · 1.002297936 |
| 3 | 04:00, slept through (MISSED) | none | nothing traded | unchanged |
| 4 | 08:00, 30 min, LATE | A 105 then 103.95 -> 104.9895; B 49.5 then 50.49 -> 50.23755; print -.0004 on B | A 0, B -.05 | 1.008341244 · 1.008180852 · 1.005338340 |
| 5 | next midnight, 20 s | B closes 50, 50, 50, 50.5 | no change | closes the day |

The engine's figure equalled the hand's on all 12 legs; each account above is printed in a GREEN leg.

Redo tick 2 with a calculator:
- Carry (mark to close): .20 x (102/100.5 - 1) + -.10 x (51/49.8 - 1) = .002985075 - .002409639 = .000575436. Booked to the 20:00 bar, the day before.
- Slip (close to mid): .20 x (102.51/102 - 1) + -.10 x (50.49/51 - 1) = .001 + .001 = .002. Booked to the 00:00 bar, the new day.
- Funding: .20 x .0002 = .00004, to the print's own bar (20:00).
- Before the change: .99985 + .000575436 + .002 - .00004 = 1.002385436.
- S-1a moves B from -.10 to -.35: .25 changed, cost .000125 -> 1.002260436.
- S-1b: the COIN CAP of .30 stops B at -.30: .20 changed, cost .0001 -> 1.002285436.
- S-1, dial .5: A .20 -> .10, B -.10 -> -.175: .175 changed, cost .0000875 -> 1.002297936.

Tick 4, S-1a (A .20, B -.35): 00:00 bar .011720808; 04:00 bar -.009; slip .00375; funding .00014; then .50 changed, cost .00025. 1.002260436 + .011720808 - .009 + .00375 - .00014 = 1.008591244; less the cost, 1.008341244. After it B is -.05 · -.05 · -.025, marked at 50.23755; A is closed.

| Day | Net S-1a · S-1b · S-1 | T-1 given | TIMING | KEEL | HAND |
|---|---|---|---|---|---|
| the day before | .000385436 each (.000575436 - .00004 - .00015) | .0004 | -.000014564 | 0 | 0 |
| the day itself | .007692234 · .007531842 · .004821117 | .0100 | -.002307766 | -.000160392 | -.002710725 |

The three sum to -.005178883 = .004821117 - .0100. Three red legs (cost taken as 4 bps; slip booked to the bar before the bell; funding not charged) failed 8, 6 and 8 of the 12 legs.

**S-1 = T-1 when nothing differs.** 300 bells of the sealed tape (2026-11-06 00:00 to 2026-12-25 20:00 UTC), mid = close, 300 ticks all ON TIME, 0 bites, no order. Largest difference in a holding 0.0e+00; in a bar's result, over 299 bars, 3.5e-18; in the account, 3.2e-15. The limit is 1e-12. Red leg: a book paying 6 bps where the twin pays 5 departs by 3.8e-05 per bar and 3.3e-04 on the account. The same check through the watch, 60 bells: 60 ON TIME, holdings differ by 0.0e+00, bars by 3.5e-18 over 58 bars. The entry bar differs by -1.765e-04, as the contract requires (the shadow begins flat); it shows as TIMING of -1.7649 bps on the first day.

**F-E2-5, the gap adds up (GREEN, 376 s).** 300 scripted bells, mids up to 12 bps from the closes. Late at bells 17, 58, 101, 150, 222, 271 (by 15, 25, 40, 12, 90, 11 minutes). Nine bells slept through. So 291 ticked: 285 ON TIME, 6 LATE, 9 MISSED. The keel bit S-1b at 2 bells (42 and 179, rule NO WITNESS: Binance was silent). Three orders: risk 0.5 for 3 days, bias ALL long-only for 4, book T-2 for 5.

| Check over the 49 days (6 Nov to 24 Dec) | Printed |
|---|---|
| largest daily TIMING + KEEL + HAND - (S-1 - T-1) | 2.1e-17 |
| each column against the fixture's own accountant | TIMING 2.1e-17 · KEEL 6.9e-18 · HAND 7.8e-18 |
| days with a non-zero column | TIMING 49 · KEEL 3 · HAND 16 |
| totals, bps | TIMING -1.67 · KEEL +9.74 · HAND +35.04 · S-1 minus T-1 +43.11 |

Check: -1.67 + 9.74 + 35.04 = 43.11. These are scratch figures from a scripted world, not a result. No single day is printed.

**The red leg.** On a shorter script (42 bells: one late, one slept, one order) a book that books each change's cost one day late departs by up to 1.3e-04, on 6 of 6 days. The honest book on the same 42 bells: 1.6e-17 over 6 days.

## 5 · The sleep table and the keel table — every row

The reviewer's targets were filed blind: my figures were written to `AUDIT_BLIND.json` and its sha256 printed before any target was read. **53 of 53 within tolerance; no row DIFFERS.** Both tables are computed on the sealed tape (15,988 bells, 2019-09-08 to 2026-12-25; 2,449 scored days from 2020-04-12), through the same shadow-book code the watch runs. Intervals: paired stationary bootstrap over days (the frozen ruler's sharpe_diff_ci): geometric blocks, mean 30 days, 1,000 draws, seed 20261225; 5th and 95th percentile.

**The sleep table (C8) — a body that attends only some bells**

| row | target | builder | difference | tolerance | word | 90 % interval |
|---|---|---|---|---|---|---|
| T-1 · the twin, every bell attended (through the shadow book) · Sharpe | 1.156 | 1.1565 | +0.00049 | ±0.002 | PASS |  |
| T-1 · the twin, every bell attended · mean year, % | 23.01 | 23.0110 | +0.00095 | ±0.02 point | PASS |  |
| T-1 · NIGHT · Sharpe | 1.12 | 1.1202 | +0.00024 | ±0.002 | PASS |  |
| T-1 · NIGHT · Sharpe minus the twin's | -0.036 | -0.0363 | -0.00026 | ±0.002 | PASS | -0.069 … -0.003 |
| T-1 · NIGHT · mean year minus the twin's, points of % | -0.66 | -0.6643 | -0.00427 | ±0.02 point | PASS |  |
| T-1 · NIGHT · turnover, shadow / twin | 0.946 | 0.9463 | +0.00027 | ±0.002 | PASS |  |
| T-1 · LONG NIGHT · Sharpe | 1.114 | 1.1140 | -0.00004 | ±0.002 | PASS |  |
| T-1 · LONG NIGHT · Sharpe minus the twin's | -0.043 | -0.0425 | +0.00046 | ±0.002 | PASS | -0.094 … +0.006 |
| T-1 · LONG NIGHT · mean year minus the twin's, points of % | -0.78 | -0.7788 | +0.00120 | ±0.02 point | PASS |  |
| T-1 · LONG NIGHT · turnover, shadow / twin | 0.892 | 0.8916 | -0.00044 | ±0.002 | PASS |  |
| T-1 · ONCE A DAY · Sharpe | 1.152 | 1.1520 | -0.00004 | ±0.002 | PASS |  |
| T-1 · ONCE A DAY · Sharpe minus the twin's | -0.005 | -0.0045 | +0.00046 | ±0.002 | PASS | -0.112 … +0.094 |
| T-1 · ONCE A DAY · mean year minus the twin's, points of % | -0.09 | -0.0897 | +0.00027 | ±0.02 point | PASS |  |
| T-1 · ONCE A DAY · turnover, shadow / twin | 0.739 | 0.7388 | -0.00023 | ±0.002 | PASS |  |
| T-2 · the twin, every bell attended (through the shadow book) · Sharpe | 1.601 | 1.6006 | -0.00039 | ±0.002 | PASS |  |
| T-2 · the twin, every bell attended · mean year, % | 31.75 | 31.7486 | -0.00135 | ±0.02 point | PASS |  |
| T-2 · NIGHT · Sharpe | 1.565 | 1.5650 | -0.00002 | ±0.002 | PASS |  |
| T-2 · NIGHT · Sharpe minus the twin's | -0.036 | -0.0356 | +0.00038 | ±0.002 | PASS | -0.085 … +0.010 |
| T-2 · NIGHT · mean year minus the twin's, points of % | -0.7 | -0.6982 | +0.00179 | ±0.02 point | PASS |  |
| T-2 · NIGHT · turnover, shadow / twin | 0.988 | 0.9877 | -0.00029 | ±0.002 | PASS |  |
| T-2 · LONG NIGHT · Sharpe | 1.526 | 1.5258 | -0.00022 | ±0.002 | PASS |  |
| T-2 · LONG NIGHT · Sharpe minus the twin's | -0.075 | -0.0748 | +0.00017 | ±0.002 | PASS | -0.149 … -0.008 |
| T-2 · LONG NIGHT · mean year minus the twin's, points of % | -1.35 | -1.3517 | -0.00170 | ±0.02 point | PASS |  |
| T-2 · LONG NIGHT · turnover, shadow / twin | 0.971 | 0.9714 | +0.00043 | ±0.002 | PASS |  |
| T-2 · ONCE A DAY · Sharpe | 1.53 | 1.5301 | +0.00012 | ±0.002 | PASS |  |
| T-2 · ONCE A DAY · Sharpe minus the twin's | -0.07 | -0.0705 | -0.00049 | ±0.002 | PASS | -0.204 … +0.066 |
| T-2 · ONCE A DAY · mean year minus the twin's, points of % | -1.67 | -1.6708 | -0.00081 | ±0.02 point | PASS |  |
| T-2 · ONCE A DAY · turnover, shadow / twin | 0.895 | 0.8952 | +0.00016 | ±0.002 | PASS |  |

**The keel table (C9) — the coin cap and the book it leaves (S-1b)**

| row | target | builder | difference | tolerance | word | 90 % interval |
|---|---|---|---|---|---|---|
| T-1 · coin cap, coin-bells | 472 | 472 | 0 | exact | PASS |  |
| T-1 · largest addition, coin-bells | 2 | 2 | 0 | exact | PASS |  |
| T-1 · no borrowing, bells | 0 | 0 | 0 | exact | PASS |  |
| T-1 · brake changes | 0 | 0 | 0 | exact | PASS |  |
| T-1 · bells with any bite, by year · 2020 | 430 | 430 | 0 | exact | PASS |  |
| T-1 · the twin with all five valid: largest holding of one coin | 0.264 | 0.2636 | -0.00043 | ±0.002 | PASS |  |
| T-1 · the twin with all five valid: largest sum over coins | 0.849 | 0.8492 | +0.00015 | ±0.002 | PASS |  |
| T-1 · the twin's deepest loss from a high, daily, whole record | 0.16 | 0.1603 | +0.00033 | ±0.002 | PASS |  |
| T-1 · S-1b · Sharpe | 1.163 | 1.1628 | -0.00022 | ±0.002 | PASS |  |
| T-1 · S-1b · Sharpe minus the twin's | 0.006 | 0.0063 | +0.00029 | ±0.002 | PASS | -0.035 … +0.043 |
| T-1 · S-1b · mean year minus the twin's, points of % | -0.3 | -0.3033 | -0.00333 | ±0.02 point | PASS |  |
| T-2 · coin cap, coin-bells | 676 | 676 | 0 | exact | PASS |  |
| T-2 · largest addition, coin-bells | 9 | 9 | 0 | exact | PASS |  |
| T-2 · no borrowing, bells | 0 | 0 | 0 | exact | PASS |  |
| T-2 · brake changes | 0 | 0 | 0 | exact | PASS |  |
| T-2 · bells with any bite, by year · 2020 | 464 | 464 | 0 | exact | PASS |  |
| T-2 · bells with any bite, by year · 2023 | 40 | 40 | 0 | exact | PASS |  |
| T-2 · bells with any bite, by year · 2025 | 98 | 98 | 0 | exact | PASS |  |
| T-2 · bells with any bite, by year · 2026 | 1 | 1 | 0 | exact | PASS |  |
| T-2 · the twin with all five valid: largest holding of one coin | 0.337 | 0.3366 | -0.00043 | ±0.002 | PASS |  |
| T-2 · the twin with all five valid: largest sum over coins | 0.943 | 0.9431 | +0.00011 | ±0.002 | PASS |  |
| T-2 · the twin's deepest loss from a high, daily, whole record | 0.174 | 0.1741 | +0.00010 | ±0.002 | PASS |  |
| T-2 · S-1b · Sharpe | 1.645 | 1.6447 | -0.00034 | ±0.002 | PASS |  |
| T-2 · S-1b · Sharpe minus the twin's | 0.044 | 0.0440 | +0.00005 | ±0.002 | PASS | -0.027 … +0.113 |
| T-2 · S-1b · mean year minus the twin's, points of % | -0.84 | -0.8405 | -0.00051 | ±0.02 point | PASS |  |

Readings behind these figures (all in `AUDIT.json`): a bar counts when the twin's does; a booking to the bar that opens at the record's last bell is left out on both sides; a bell's year is that of the UTC day on which its candle opened; a coin-bell counts for the cap by C9's own words, and the keel's own written bites are counted beside it and agree. With every bell attended the shadow book reproduces the twin to 7e-18 a bar. Rerun, both audit files come out byte-identical (F-E2-12).

## 6 · The clock and attendance

**The first three runs under the timer** (`~/NaiadEngine/status/watch.log`, verbatim; loaded 10:49:01 UTC, then the marks of 10:50 and 10:55):

```
engine watch · nothing due · no request to the outside · 0.1 s
engine watch · nothing due · no request to the outside · 0.0 s
engine watch · nothing due · no request to the outside · 0.0 s
```

No bell closed between the load and this document, so no run in service has ticked yet. The run at load also committed the status pages by itself (`381f373`), which shows that a commit works under the timer.

**How long after a close the shadow acts.** The run that starts on a bell's own mark waits inside the run until 20 seconds after the close, then asks. Measured once, live, in scratch during Part D: from the start of the asking to the shadow's page **7.5 s**; the whole run **69.4 s** (57 requests, weight 1,178, at most 884 in any rolling minute). So the expectation in service is a shadow page about half a minute after the close, when the venue serves the candle at once. That has not been measured on a real close in service. A candle not yet served is asked for again inside the run and at the next run; after ten minutes the bell is LATE.

**Words of the attendance ledger** (`ledger/BELLS.jsonl`, one line per bell from the OPEN page on): ON TIME — acted on within ten minutes of the close; LATE — acted on later, with the minutes; MISSED — never acted on, because a later bell had closed by the time the machine was back; NOT SERVED — the venue did not serve the candle. ASLEEP lines record each stretch in which no run happened (the gap between two heartbeats).

**What a slept bell looks like.** From F-E2-6 (scratch): a Mac asleep across three closes that wakes 40 minutes after the third writes the twin's three pages in order, two MISSED lines, and one shadow tick, LATE; waking 5 minutes after the third, that tick is ON TIME. The twin loses nothing by sleep — it is computed from closes; only the shadow book does, and the loss shows as TIMING. On the board a slept bell is an `M` in the strip of the last 84 bells and a line under "The last ten sleeps" (layout in section 8). On the sealed tape, attending only part of the bells costs what the sleep table of section 5 says.

**One run at a time.** A second run started during a run leaves at once and writes nothing. A dead run's lock is taken over after 15 minutes and reported. A run that overstays four minutes gives up and alerts. F-E2-11 kills a run nine times mid-tick over 300 scripted bells: the record comes out the same bytes as an unbroken run (`a3e8d49f09efa05c…`), nothing twice, nothing lost.

## 7 · The helm — every verb, what the operator types and what the operator sees

Every line begins `~/NaiadEngine/bin/naiad`. The read-backs below were typed on a practice copy under a pretended clock (`docs/OPERATOR.md`); none comes from the engine in service. Orders act on S-1 only; the twin is never touched.

| typed after `naiad` | asks yes | takes effect |
|---|---|---|
| `status` | no | prints the board, made at that moment; writes nothing |
| `halt` | no | same run; ends only by `resume` |
| `flatten` | no | same run, at the price of the moment; ends only by `resume` |
| `resume` | yes | next bell |
| `risk 0.5 [--days N]` | lower: no; higher: yes | lower: same run; higher: next bell |
| `bias BTC long-only [--days N]` | narrower: no; wider or `none`: yes | narrower: same run; wider: next bell |
| `book T-2 [--days N]` | yes | next bell |
| `call BTC RANGE 48000 51000` | yes | first bell after it; paper range setups only |
| `keel seal` | yes | the machine's next run |
| `stage1 [--fresh]` | no | read-only; `--fresh` fetches into a temporary folder |
| `verify` | no | read-only |
| `watch` (`twin` is the same) | no | one run of the machine; the timer types it |
| `replay --out <scratch file>` | no | writes a scratch logbook, never inside the engine |
| `live` | no | not built |

`risk`, `bias` and `book` end by themselves after 7 days (`--days` 1 to 60), at the first bell at or after their end. After an order is recorded the command runs the machine once.

**Read-backs, cut short.**

```
HALT — the shadow book S-1 changes no position from now on. It is still marked and funded, and the brake still counts.
  When:  at once (Friday 25 December 2026, 05:44 Buenos Aires time).
[…]
Recorded: order O00001 in ORDERS.jsonl.
engine watch · nothing due · no request to the outside · 0.1 s
```
```
FLATTEN — the shadow book S-1 closes every position at the price of this moment, and stays flat.
[…]
engine watch · 1 shadow pages · a reduction between bells · 0.2 s
```
```
RESUME — the shadow book S-1 starts again. This ends HALT.
  When:  at the next bell, Friday 25 December 2026, 09:00 Buenos Aires time. Nothing moves before it. […]
Type yes to record it, anything else to drop it: yes
```
One line each, seven commands:
```
RISK — the dial goes down from 1 to 0.5: S-1 holds 50 % of what the twin holds.
RISK — the dial goes up from 0.5 to 0.8: S-1 holds 80 % of what the twin holds.
BIAS — BTC: long-only. S-1 holds no short position in BTC. In force now: no bias.
BOOK — S-1 follows the twin book T-2 (now it follows T-1).
You are calling BTC RANGE, inside the box 48000 to 51000, for 9 day(s).
Sealed: keel.json dfcd95cd0d9d…, line 2 of KEEL.jsonl.
(5) THE RECORD IS WHOLE — MET: 9 of 9 chains intact; 0 HALTs on the shadow's pages.
```
`status` begins `# THE BOARD — the machine, on paper`. `verify` ends `ALL INTACT`. `live` prints `NOT BUILT`, exit 2. `replay`: no example pasted.

**Until the order's bell** the more restrictive setting rules: the lower of the two dials, what both biases allow, the old book. So `risk 0.8` after `0.5` reads "until then the dial stays at 0.5".

**Without a terminal** every order, call and `keel seal` is refused, also with `yes` piped in, and writes nothing:

```
REFUSED: an order is given by hand at a terminal; this is not an interactive terminal, so nothing was recorded
```

**Under a machine stop** nothing in S-1 moves, `flatten` included. Orders are still recorded; a `Stop:` line says what ends the stop.

| the stop | ended by |
|---|---|
| keel off its seal | `keel seal` |
| a broken chain | the builder alone |
| the twin's page disagrees | `resume`, at the next bell |

```
FLATTEN — the shadow book S-1 is to close every position and stay flat; it closes nothing now, because S-1 is stopped.
[…]
  Stop:  S-1 is stopped now because the keel is off its seal, and nothing will move until that stop ends: typing keel seal ends the keel's stop.
```

`resume` ends HALT, FLATTEN, the brake's halt and a twin disagreement. It cannot end the first two stops of the table:

```
Resume cannot end what stops S-1 now: S-1 is stopped now because the keel is off its seal, and nothing will move until that stop ends: typing keel seal ends the keel's stop. Nothing was recorded.
```

A `resume` also ends a `flatten` typed before it: to end flat, type `resume` first, then `flatten`.

**Practice copies.** Away from the engine in service every order, call and `keel seal` prints first:

```
PRACTICE COPY: this command writes to /Users/luis/NaiadEngine.build/scratch/board/doc/main, not to the engine in service.
```

The engine in service refuses every command, `status` too, while a test variable is set (from the fixture's pretended service):

```
REFUSED: this is the engine in service, and it takes no test switch — the variable NAIAD_ENGINE_HOME is set in this shell; unset it (unset NAIAD_ENGINE_HOME) and type the command again; nothing was done
```

**Plain ASCII only.** Other digits, underscores and exponents are refused, not guessed:

```
REFUSED: a box is two plain numbers, such as 60000 or 0.25; I cannot read '48_000 5.1e4'
```

## 8 · Alerts and the board — their layout

### Alerts

An alert is one sentence added to `status/ALERTS.md`, plus one macOS notification titled `Naiad`. If the notification cannot be shown, the line is still written and says so. Each line ends with a hidden key. A key already on the page is never written again, so nothing repeats every five minutes. A daily key carries the UTC day, so a lasting condition speaks once a day.

| Raised when | Key | Speaks | Sentence begins |
|---|---|---|---|
| a bell acted on late | `late:<bell>` | per bell | The bell of … was acted on N minutes after its close — LATE. |
| bells slept through | `missed:<first bell>-<n>` | once per sleep | On waking: slept through N bells — … |
| candle not served after ten minutes | `unserved:<bell>` | per bell | The venue has not served the candle that closed at … |
| witness blocked a coin or was silent | `witness:<bell>` | per bell | At the bell of …: … Those coins took nothing new … |
| the keel bit | `keel-bite:<bell>` | per bell | The keel bit at the bell of …: … |
| the brake changed | `brake:<book>:<bell>:<state>` | per change | The brake of the shadow book … went from … to … |
| keel off its seal | `keel-seal` | daily | The keel is off its seal: … |
| a chain broken | `chain:<file>` | daily | the verifier's sentence, then what stops |
| code differs from its commit, or git silent | `dirty` | daily | HALT: the engine's code or configuration differs … |
| twin disagrees with the shadow | `twin-disagrees:<bell>` | per bell | The twin's page for the bell of … holds other … positions … |
| a run gave up | `gave-up:<time>` | per run | The run … that began at … gave up after 4 minutes … |
| order ends tomorrow | `order-ends-tomorrow:<id>` | once | Order … ends at the bell of … |
| order ended | `order-ended:<id>` | once | Order … has ended at the bell of … |
| a dead run's lock taken over | `lock-taken-over:<started>` | once | A run … that began at … died without finishing. |
| shadow side of a run failed | `shadow-error` | daily | The shadow book's side of a run … failed (…). |
| commit of the record failed | `commit-failed` | daily | The machine could not commit its record (…). |

### The board — `status/BOARD.md`, printed by `naiad status`

Eight blocks. From a practice copy; `…` hides what the real page would hold.

```
# THE BOARD — the machine, on paper
[…]
## 1 · Is the machine awake, and is the record intact?

- AWAKE: the machine's last run was 4 minutes before this page was made […]
- the record is INTACT: 9 of 9 chains unbroken […]
- the keel equals its seal.
- FLATTEN: …
[…]
## 2 · Stage 1 — the fourteen-day shadow test
[…]
- (1) ATTENDANCE — MET: 80 of 84 bells ON TIME (95.2 %), 2 LATE, 2 MISSED […]
    - MISSED: the bell of Wednesday 16 December 2026, 05:00 Buenos Aires time
[…]
    - TIMING per unit traded, paper: …
[…]
## 3 · What the shadow book S-1 holds, beside the paper twin T-1
[…]
| coin | S-1 holds (paper) | T-1 holds (paper) | S-1 minus T-1 |
|---|---:|---:|---:|
| BTC | … | … | … |
[…]
- S-1 follows T-1; the dial is …; bias: …
- the brake of S-1: …
- the brake of S-1b: …
[…]
## 4 · S-1 minus T-1 — the gap, and what it is made of (paper)
[…]
| span | days | S-1 minus T-1 (paper) | TIMING | KEEL | HAND |
|---|---:|---:|---:|---:|---:|
| paper, since the start (…) | … | … | … | … | … |
[…]
## 5 · The paper books side by side
[…]
| paper book | days | paper result since the first day |
|---|---:|---|
| T-1 (paper) | … | … |
[…]
| R-OPERATOR (paper, four streams) | … | … |
[…]
## 6 · Orders and calls in force

- order …: …
- call …: …

## 7 · Attendance

- the last bell on the ledger: Friday 25 December 2026, 09:00 Buenos Aires time — ON TIME.
[…]
## 8 · The last five alerts

- …
[…]
Everything above is paper. A few days prove nothing.
```

### Attendance — `status/ATTENDANCE.md`

Four parts: the strip, the on-time share, hours asleep per UTC day, the last ten sleeps. A slept bell is an `M` in the strip, and the sleep has its own line. From scratch:

```
## The last 84 bells
[…]
    2026-12-16   o o M o o o
[…]
## Hours asleep, per UTC day
[…]
    2026-12-16     4.2 hours asleep   (1 sleep began)
[…]
## The last ten sleeps
[…]
- from Wednesday 16 December 2026, 04:50 Buenos Aires time to Wednesday 16 December 2026, 09:05 Buenos Aires time: 4.2 hours
```

## 9 · Stage 1 — its five conditions and the day it can first be judged

Stage 1 is a fourteen-day test of the shadow book: days 1 to 14, 84 bells, no other window (contract F3).

| # | What is counted | Threshold | Read from |
|---|---|---|---|
| 1 ATTENDANCE | bells ON TIME (acted on within ten minutes) | at least 95 %: at most 4 of 84 LATE or MISSED | attendance ledger |
| 2 THE SAME MACHINE | S-1a's holdings against T-1's after every ON TIME tick; a replay from a freshly fetched tape, bell by bell | equal to 1e-12, except bells a drift line names | shadow and twin logbooks; fresh tape |
| 3 THE CANDLES HOLD | candles S-1 acted on whose close later changed | none by more than 5 bps | drift ledger; fresh tape |
| 4 THE GAP ADDS UP | TIMING + KEEL + HAND against S-1 − T-1, each day | equal to 1e-9; TIMING per unit traded has no pass mark | shadow and twin ledgers |
| 5 THE RECORD IS WHOLE | chains; HALTs | every chain intact, no HALT without a cause on the record | all nine chains, order log, alerts page |

`naiad stage1` prints the five lines and writes nothing. On the practice copy (scratch), cut:

```
(1) ATTENDANCE — MET: 80 of 84 bells ON TIME (95.2 %), 2 LATE, 2 MISSED — at most 4 of the 84 may be LATE or MISSED.
[…]
(3) THE CANDLES HOLD — HOLDS SO FAR: 0 drift lines in the window after 16 daily checks; the comparison against a freshly fetched tape has not been run here (naiad stage1 --fresh).
```

`naiad stage1 --fresh` fetches the fortnight's candles again into a temporary folder, then removes it. Only then can lines 2 and 3 say MET:

```
(3) THE CANDLES HOLD — MET: 0 drift lines in the window after 16 daily checks; fetched fresh, 420 closes the shadow acted on were compared: 0 differ.
```

**The first day.** The code starts day 1 at the first UTC midnight strictly after the shadow book's OPEN page. If the OPEN page is written on UTC day D, then day 1 = D + 1, day 14 = D + 14, and the window closes at 00:00 UTC of D + 15. No line can reach its final word before that. So the first day stage 1 can be judged is day 15 = D + 15: **2027-01-10** (UTC), with `stage1 --fresh` run on or after that day.

**What it is.** Stage 1 judges only whether the machine turned up and kept its paper record straight. The command prints no verdict: PASSED or NOT PASSED is the reviewer's word. It authorizes nothing, and nothing trades.

Here D = 2026-12-26: the OPEN page and the timer's load fell on the same UTC day, so the contract's anchor (the first full UTC day after the timer is loaded) and the code's (after the OPEN page) give the same day 1, 2026-12-27.

## 10 · Fixtures, red legs shown

One pass, on committed code `b1712f2` (promoted as `7aa9baa`: the same code, brought level with the service's records), 1,942 seconds, all in scratch. Every leg ran; a fixture that raises counts as failing. 261 legs in all, 48 of them red legs that must fail and did.

| fixture | result | what the green legs showed | the break, and what caught it |
|---|---|---|---|
| F-E2-1 The old record | GREEN | ruler sha256 `b3821063…` unchanged; ENGINE-1's bridge and two-ways check rerun to the same digits (Sharpes 0.958172659, 1.739148539); every twin page and row of the gate byte-identical; `SIZING.json` unchanged | signal shifted one bar: Sharpes 0.974155 and 1.577684; dead-band removed: T-2 departs by 4.3e-03 |
| F-E2-2 The keel bites | GREEN | every rule of the keel and the brake on hand-made tapes (section 3) | keel removed: 13 of 18 legs fail; brake raises 0 alerts, not 6 |
| F-E2-3 The keel is sealed | GREEN | edited keel without a seal: shadow in HALT, one alert, twin unaffected; `keel seal` refuses without a terminal; no helm verb alters a keel value | a watch that does not look at the seal trades on, 0 alerts |
| F-E2-4 The shadow tick by hand | GREEN | 12 hand-worked legs; S-1 = T-1 over 300 bells to 3.5e-18 a bar (section 4) | cost taken as 4 bps: 8 of 12 fail; slip booked to the bar before: 6 of 12; funding not charged: 8 of 12 |
| F-E2-5 The gap adds up | GREEN | 300 bells, six late, nine slept, two bites, three orders: residue 2.1e-17 on every day | a cost booked one day late: off by up to 1.3e-04 on 6 of 6 days |
| F-E2-6 The clock | GREEN | waits to c + 20 s; late candle; unserved candle; three closes slept through (LATE after 40 minutes, ON TIME after 5); second copy leaves; dead lock taken over at 15 minutes; idle run asks nothing; four-minute give-up; SIGTERM; a fault in the shadow leaves the twin whole; leftovers committed | lock ignored: two copies write, the chain check catches it; eight more breaks, one per repair |
| F-E2-7 Attendance and stage 1 | GREEN | scripted fortnight, 84 bells, five sleeps: counts, ASLEEP lines and shares as worked by hand; `stage1` prints the five lines; `--fresh` names a doctored close under (3) and excepts it under (2) | a fifth late bell turns line (1); a foreign replay DIFFERS at 83 of 84 bells |
| F-E2-8 Fail closed | GREEN | fourteen malformed lines each refused in one sentence, exit 2, no file changed; `live` prints NOT BUILT; uncommitted code: `watch` refuses and alerts; test switches refused by a pretended service | ENGINE-1's defect reintroduced: `twin --mode=live` writes 2 pages from uncommitted code — caught |
| F-E2-9 The helm | GREEN | every verb through a pretended terminal; after `risk 0.5` every holding is half the twin's to 1e-12; long-only never short; an ended order returns to autopilot with both alerts; no terminal, no order; planted order-shaped text creates none; twin pages byte-identical with and without forty orders | a twin that reads an order: pages differ — caught |
| F-E2-10 Alerts | GREEN | each event one line and one notification call; three days, three lines; nothing repeats at five minutes | the engine made to forget what it raised: 8 lines where none is allowed |
| F-E2-11 Stateless, everything on | GREEN | 300 bells, 438 events, 19 orders, 6 call lines, 1,528 bites, 237 alerts: one process, a new process per event, and nine kills mid-tick give the same bytes `a3e8d49f09efa05c…` | orders remembered by the process: records differ |
| F-E2-12 Same twice; no hand on the exchange | GREEN | replay digest equal twice; `AUDIT_BLIND.json` `4464a390…` and `AUDIT.json` `2c73c6af…` rerun identical; 78 files searched, 0 hits; the only two addresses in the code are ENVIRONMENT's | wall clock written into a page: digests differ; five planted files each caught |
| F-E2-13 Build aside | GREEN | the service's job writes with old code during a build; a RED build is not promoted, service byte-identical; a GREEN one is brought level and fast-forwarded, the job's records kept; a tree that cannot fast-forward halts | promote made to read every transcript as GREEN: the RED build goes in — caught |
| F-E2-14 The timer | GREEN | scratch label loaded, two runs seen, removed with the documented command, nothing runs after; the real label untouched | the file deleted without `bootout`: one more run in 42 s |

One raw answer of the mids request stands at the head of the transcript. It was captured live in scratch during Part D and placed there by hand after the run; the transcript says so.

## 11 · Findings reported and not fixed, and readings taken where the text was silent

Three independent checkers read the finished code without seeing the builders' notes. Sixteen of their findings were fixed before the final fixture run (the lock, the twin's own witness, a resume lost after a WATCH page, sleep inside a run, records left uncommitted by a killed run, a fault in the shadow book stopping the twin, a run that hangs, git that cannot answer, read-backs that promised what a stopped machine could not do, a board that showed the helm as of the last page, test switches accepted in service, non-ASCII digits, the operator's page). What follows was **not** fixed, or is a reading of mine.

**Behaviour the operator should know**

1. **A bell's run takes about 70 seconds; the shadow book acts about 8 seconds into it.** The fast path (five home coins, the witness, the mids) writes the shadow's page first; the other twenty tapes and the twin's pages follow. Request weight about 1,180 per bell run, largest rolling minute 884, measured once live in scratch.
2. **The keel-bite alert speaks at every bell with a bite**, not once a day. On the sealed tape that is 430 bells in six and a half years for T-1 — rare, but two in a day are two lines.
3. **Daily alerts (keel seal, chain, dirty, shadow-error, commit-failed) speak once per UTC day.** A second, separate episode on the same day is silent.
4. **A WATCH page charges no funding.** Funding printed between bells is charged at the next bell on the position then held.
5. **A catch-up between bells with no order books a non-zero HAND** for that day: the move is the machine's, the column is the hand's. The three columns still add up exactly.
6. **The latest order of a verb governs.** A shorter `risk` order typed after a longer one returns the dial to 1 when it ends, without a `yes`.
7. **A machine halt outranks FLATTEN.** While the keel is off its seal, a chain is broken or the twin disagrees, `flatten` is recorded and carried out at the first run after the stop ends; the read-back says so.
8. **A dead run's lock is honoured for 15 minutes** even when young; a bell falling in that quarter-hour is ticked late.
9. **Day 1 of stage 1 is the first UTC midnight after the OPEN page**; the OPEN day's own row compares a partial shadow day with the twin's whole day.
10. **The first tick after OPEN is under LARGEST ADDITION** like any other: the book cannot take the twin's whole position in one bell, so KEEL is non-zero on the first days.
11. **The witness is asked twice** (once for the shadow at about +30 s, once by the twin). If the two answers ever differ in what they hold back, the shadow halts on a twin disagreement until `resume`. Not seen in any run.
12. **A notification's exit code cannot prove it was shown.** The line in `status/ALERTS.md` is the record; the banner is a courtesy.
13. **`twin/score.py` slows after ten ended RANGE calls** (about a minute for the redeal). Unchanged from ENGINE-1.

**Limits of the build itself**

14. **The hung-run watchdog (an alarm at five and a half minutes) has no fixture leg.** The four-minute give-up has.
15. **The rule that only a hand types an order is enforced at the command**, not below it: Python code calling the record function directly with its hand flag set would write an order. No code in the engine does; F-E2-9 plants order-shaped text in four places and none becomes one.
16. **The helm and the board detect the keel, the chains and a twin disagreement as of now**; "code differs from its commit" and a fingerprint mismatch are detected by the run, and shown from the run's alert.
17. **A line cut short and left so is reported as broken**; only a line being written at that instant is waited out.
18. **The check of the tape store runs only when a bell is due.** An ASLEEP line may be written by a run that then refuses for dirty code.
19. **F-E2-4's 300-bell equality is shown at the book**; through the whole watch it runs 60 bells in the fixture (300 through the watch was run once, GREEN, 433 s). **F-E2-14's scratch timer fires every 30 seconds**, not on five-minute marks. F-E2-6's red leg for leftovers is on the failed-commit case.
20. **ENGINE-1's own fixture file still calls `tick`** in two legs (F-E1-6, F-E1-14), which repair A2(c) removed. F-E2-1 reuses only its bridge and two-ways legs.
21. **The reviewer's copy follows Part 0 step 6 to the letter and so leaves out `helm/*.py`** (the helm's code lives in the folder that holds the helm's records). `git -C ~/NaiadEngine show HEAD:helm/orders.py` shows any of the four files.
22. **`PROGRESS.json` carries one time for Parts A to F.** They were built in parallel by separate agents and committed in the copy in one sitting at 08:52 UTC; I had no honest separate times to give. Ruling 18 is met only from Part F on.
23. **SIGTERM inside a run** raises an exception of its own class rather than the ordinary exit, so that it is not read as a broken chain; the run prints one line, empties its lock and exits 143.

**Readings**

- *"On the five-minute marks"*: `StartCalendarInterval` with the twelve minutes 0, 5, … 55, and `RunAtLoad`. A Mac asleep at a mark runs once on waking.
- *The more restrictive of before and new*, until an order's bell, is taken verb by verb.
- *Mids*: the venue's `allMids`; a coin absent from the answer is NO PRICE for that run.
- *`watch.log` under 1 MB*: the run trims the file from the front when it passes the limit.
- *The PRACTICE COPY banner* is the first line once a command has passed its refusals; a refused line stays one sentence.
- *A bell's lateness* is measured from the candle's close to the shadow page's own time.
- *A holding already above the coin cap* (possible only after the cap is lowered and sealed again) is brought down to the cap at the next bell. No fixture leg covers it.
- *Verbs that need a terminal*: the six orders, `call` and `keel seal`. `status`, `verify`, `stage1`, `watch` and `replay` run without one — the timer has none.
- *`resume`* also ends a twin disagreement; it refuses, recording nothing, when only the keel or a broken chain stops the book.
- *Alert keys beyond F1's list*: `lock-taken-over`, `shadow-error`, `commit-failed`. A witness that stays silent, or a candle not served, speaks once per bell rather than once per day.

## 12 · File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/reports/BUILD_2026-12-26_ENGINE2.md` | yes | yes | by publish() | by publish() | git + remote | 54,194 B · 0.34 % |
| `exchange/queue/2026-12-26_ENGINE2_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 44,253 B · 0.28 % |
| `exchange/status/LEDGER_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | about 181,700 B · 1.14 % · **FLAGGED** (over the trip-wire before this session) |
| `research_outputs/engine2/PROGRESS.json` | yes | yes | 08136d0 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine2/RULINGS_2026-12-26.md` | yes | yes | 08136d0 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine2/AUDIT_BLIND.json` | yes | yes | 08136d0 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine2/AUDIT.json` | yes | yes | 08136d0 | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine2/FIXTURES_ENGINE2.txt` | yes | yes | 08136d0 | with this publish | git + remote | n/a, not synced |
| `~/Library/LaunchAgents/com.naiad.engine.watch.plist` (the timer's file) | yes, loaded | no | no | no | nothing; rewritten by `clock/timer.py install` | n/a |
| `_reviewer_box/engine_mirror/7aa9baa/` (the reviewer's copy, 68 files) | yes | no — git-ignored | never | never | copied from `~/NaiadEngine` at `7aa9baa` | n/a |
| `_reviewer_box/engine_mirror/3df859a/` (the gate's copy, 45 files) | yes | no — git-ignored | never | never | copied from `~/NaiadEngine` at `3df859a` | n/a |
| `~/NaiadEngine/` code, `docs/OPERATOR.md`, `bin/promote` | yes | its own repository | 7aa9baa | never — no remote, by contract | local git only; **no second copy** | n/a |
| `~/NaiadEngine/` `keel.json`, `keel.seal`, `helm/KEEL.jsonl`, `logbook/SHADOW.jsonl`, `ledger/SHADOW.jsonl` | yes | its own repository | 5bd84bf | never | local git only | n/a |
| `~/NaiadEngine/` `status/BOARD.md`, `status/ATTENDANCE.md` | yes | its own repository | 381f373, then by each run | never | local git only | n/a |
| `~/NaiadEngine/` `helm/ORDERS.jsonl`, `ledger/BELLS.jsonl`, `ledger/DRIFT.jsonl`, `status/ALERTS.md` | written at the first order, bell, daily check, alert | — | by the run that writes them | never | local git only | n/a |
| `~/NaiadEngine/status/watch.log` | yes | no — ignored | no | no | nothing; kept under 1 MB | n/a |
| `~/NaiadEngine.build/` | no — removed after promotion | — | its commits are in `~/NaiadEngine` | — | — | — |
| `scripts/routine_jobs.json` | yes | yes | unchanged | — | git + remote | n/a |

By sha256:

| file | sha256 |
|---|---|
| `research_outputs/engine2/AUDIT_BLIND.json` | `4464a390306cd2164c116496566e373f946d7293e768b7806b0e1e8b233e2d36` |
| `research_outputs/engine2/AUDIT.json` | `2c73c6af4df3e31072dae8d74305f299211839fa399cd138b5174d653f85c9c0` |
| `research_outputs/engine2/RULINGS_2026-12-26.md` | `9859050a7f2fddbc1499e8ae26294c7d85414e1a74cab59e48e3ff68422270eb` |
| `research_outputs/engine2/FIXTURES_ENGINE2.txt` | `d34b9be12c398a0488230dd9c4504205628e32c8774201f23cf4ad26439eb8df` |
| `keel.json` in service | `a06d1a269401d8a53ef27b5ce0adb9f8d9617439e46bd9a2c2f37ccf7dc35250` |
| the contract as received | `4923ec0a25790f4c4afe3e3450ee38b5555890720169a31ba02a898976cff438` |

## 13 · STATUS

Appended in the same act to `exchange/status/LEDGER_APOLLO.md`:

```
=== STATUS_APOLLO — 2026-12-26 — ENGINE-2 · THE KEEL, THE CLOCK AND THE HELM ===
NOW: the paper engine runs itself on this Mac every five minutes; a sealed keel, a shadow book S-1, six helm verbs; nothing is live, no key exists.
LAST EVENT: ENGINE-2 built aside, promoted to ~/NaiadEngine at 7aa9baa, timer com.naiad.engine.watch loaded; exchange/reports/BUILD_2026-12-26_ENGINE2.md.
FACTS (max 6):
  [CONFIRMED] fixtures 14 of 14 GREEN in one pass on committed code, each with its break shown; three blind checkers' findings fixed first.
  [CONFIRMED] blind audit of the reviewer's sleep and keel tables: 53 of 53 rows within tolerance; no DIFFERS row.
  [CONFIRMED] promotion by fast-forward a2207c3 -> 7aa9baa; verify ALL INTACT; every earlier page and row kept its sha256.
  [CONFIRMED] first keel seal a06d1a26… and the shadow's OPEN page at 2026-12-26T10:48:44Z; books flat; first bell 12:00Z.
  [CONFIRMED] timer loaded 10:49Z; three runs seen, each "nothing due", no request; a run's commit works under the timer.
  [CONFIRMED] with every bell attended the shadow book equals the twin to 7e-18 a bar on 15,988 sealed bells.
PENDING: no tick on a real close seen yet; no notification raised under the timer yet; rulings on section 11's readings; close acts TC10, TC11, X.
NEXT: type ~/NaiadEngine/bin/naiad status after 09:00 Buenos Aires; stage 1 can first be judged on 2027-01-10 with stage1 --fresh; ENGINE-3 not started.
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
