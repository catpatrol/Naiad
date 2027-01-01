# BUILD · CASCADE-1 · THE CASCADE ON PAPER, AND A REACH THAT STAYS SHUT — 2026-12-31

Contract `exchange/queue/2026-12-31_CASCADE1_APOLLO.md`, sha256 `697bcfb2b281c9e14f54c278a45f122e6084d3a630a2005b9599f94e03627d96`.
Gate G0 `228fac9` (WINDOW-1's code, `e29271a`, with the timer's own records after it); the build's last commit in the copy `ac65404`, in service as `14796ef`.
Nothing here is money, and nothing here reaches any order address. This session typed no `cascade` line and no order of any kind on the engine in service.

## 1 · The answers, and what the operator must know first

| question | answer |
|---|---|
| Fixtures | **13 of 13 GREEN**, in one pass on the committed code `ac65404` (346 green legs, 113 deliberate breaks shown failing; 1 h 48 min). It was the third full pass; the first two ended 12 of 13 and promoted nothing (section 9) |
| In service? | **IN SERVICE `14796ef`**, promoted 2027-01-01 00:10 UTC (31 December, 21:10 Buenos Aires time), after the midnight bell had ended; `verify`: ALL INTACT; the next three runs of the timer without a refusal (below) |
| The four paper books | **CASCADE ON PAPER** — C-BASE, C-ALWAYS, C-HAND, C-POCKET, on 25 coins, written by the timer's own runs since the promotion. None of them is a result |
| The switch | **BUILT** — `cascade <COIN>`, `cascade ALL`, and `off` for each; at a terminal only; none was typed |
| The reach | **REACH: PAPER** — built, and shut. No switch moves a book that sends orders |
| Arming, as found | **ARMED** — the promotion kept the order log and every other record byte for byte, and armed or disarmed nothing |
| Push | by `publish()`, after this document is written: the result is on screen |
| Restore point | `~/NaiadEngine.backups/before-CASCADE1_8f92be5.bundle` — 3,842,658 bytes, verified by `git bundle verify`, sha256 `8d6d78781a1d4a2ad3a2abf17daecdbc7458a128e23395b4edc39223e9768a28` |
| Both interpreters | unchanged: nothing installed, removed or upgraded; every file of both compared with the gate's lists (F-C1-1) |

**Stage 2's window was open at the promotion.** Of its 42 bells, the first (2026-12-31 00:00 UTC) ran on ENGINE-5's code; the six from 2026-12-31 04:00 UTC to 2027-01-01 00:00 UTC fell to WINDOW-1's (the Mac slept through the first of these, as its own alert says); from 2027-01-01 04:00 UTC on they run on CASCADE-1's. The board's two stage blocks were the same, line for line, before the promotion and after it.

**The timer's next three runs after it,** as the engine printed them:

```
00:15 UTC   engine watch · cascade ok · scanner ok · 11.9 s
00:20 UTC   engine watch · scanner ok · 11.2 s
00:25 UTC   engine watch · scanner ok · 11.2 s
```

The first of them wrote the four books' first page; the other two had none to write, and then the books' program is not started. `verify` after it: `ADD-ONS: 14 of 14 chains intact; T-3's lock holds (3 files); the cascade's lock holds (4 files)` and `ALL INTACT`. None of the three was a bell: the first bell on this code is that of 04:00 UTC, and this document was written before it.

Before the rest, the operator should know:

**(a) NONE OF THE FOUR BOOKS IS A RESULT.** TIER-C16 said that the added half units sat on better bars than the trade's average bar, in hindsight; it did not show that the whole trade is better for them. These books only watch the rule forward. Days or weeks of them prove nothing.

**(b) A SWITCH MOVES PAPER ONLY.** It changes C-HAND, and C-HAND alone. S-1, L-0 and L-T are byte for byte what they are without a `cascade` line while the reach is PAPER (shown over 300 bells with 38 lines typed: section 6).

**(c) THE BOARD ASKS FOR THE STOP PROBE ONCE MORE.** It says `STOP PROBE: NOT YET RUN` "on this code", because two files of the desk changed (`desk/desk.py`, `desk/due.py`). What the venue answered last time stands on its page; the run is asked for because the desk that places the stop is new. It blocks nothing (section 8, errand 2).

**(d) IF YOU EVER OPEN THE REACH, S-1 MUST FOLLOW T-2 FIRST.** T-1 has no share of the breakout trade: while S-1 follows T-1 an opened reach adds nothing, and a step that falls in that time keeps the size 0 until the next step. The order is `book T-2`, then `cascade reach shadow`, then the switch. Not before the test-network week is over: until then the command is refused.

**(e) ROLLBACK, AT ANY TIME:** `git -C ~/NaiadEngine revert --no-edit 8f92be5..14796ef`. Never `git reset`. WINDOW-1's code gives the word `cascade` no meaning (run, not guessed: F-C1-11), so lines left on the order log move nothing there; the board then says that the log holds lines it does not read. The cascade's two records stay where they are and are no longer written. If the reach had been opened, type `cascade reach paper` before you go back: the desks then give an add back by the rule that knows it.

**(f) THE CHECKERS FOUND A SERIOUS FAULT, IN THE PART THAT IS SHUT.** With the reach open, an add could have stayed in a desk book after `off`, if the desk's run had been killed or stopped at that very moment. It is repaired and guarded, and the repair was read twice more and run against thousands of made-up stories: each time something smaller was found and mended (section 10). The reach is new code that no real bell has tried. Opening it is the moment to look at the board after every bell for a day.

## 2 · What was built, part by part

All work was done in a copy, `~/NaiadEngine.build`, cloned at the gate; every test ran there and in scratch folders. Nothing under `core/`, `setups/`, `config/` or `hand/` was edited, nor the window's listener and page, nor `clock/stage1.py` and `clock/stage2.py` (each compared with the gate's bytes in F-C1-1).

| part | commit in the copy | what it is |
|---|---|---|
| B · The rule | `133ea6a` | The audited program of TIER-C16, copied and cut to what the engine uses (section 3), and beside it the one thing that program does not have: the hand's arm — steps, but only on bars that close after your switch and before your `off` |
| C · The four books | `fe4a4ff` | A program of its own, started by the timer's run after the twin's page. It reads the twin's tapes, works out what each book holds and earned, and writes two records of its own (section 4). It is cut after 20 seconds; whatever happens in it, nothing else of the run feels it |
| D · The switch | `856cecd` | The command `cascade` (section 5) |
| E · The reach | `133ea6a`, `856cecd`, `31bbd22` | One step in the making of S-1's target: the twin's holding plus an add — only while the reach is SHADOW, only in the engine's five coins, only where your switch stands (section 6) |
| F · The pages | `0f31dda` | Seven lines on the board, one block in `status/WINDOW.json`, and a section of the operator's page, "The cascade, step by step" |
| Fixtures | `bdf4dde`, `764cfef` | Thirteen, one program each, run side by side |
| The reading of the older suite | `ac65404` | One more leg of WINDOW-1's F-W1-11 that chance alone can fail is read from a second run (section 9) |
| J · The checkers' repairs | `4066848`, `b9ac21a`, `021ec77`, `e62d639` | Section 10 |
| Three last corrections | `9dd5409`, `9faf028`, `8b11b38` | The new block of `WINDOW.json` no longer says how long it took, so that the page made twice at one moment is the same page; and the window's list of past runs asks its helpers as WINDOW-1 did wherever no add stood; and the test of when a desk is due has the gate's own line back, with what is new worked out above it. All three were found by running the older sessions' own fixtures |

The promotion set these commits on top of the timer's newest records and so gave them new names; the code is the same. In the order made, the copy's name → the name in service: `133ea6a` → `c54b7b9`, `bdf4dde` → `bb7b1ad`, `fe4a4ff` → `0211288`, `856cecd` → `b26457a`, `0f31dda` → `4eab68d`, `31bbd22` → `8a1d696`, `764cfef` → `3021b21`, `4066848` → `067a134`, `b9ac21a` → `dc2ceaf`, `021ec77` → `fc918ed`, `e62d639` → `f080afe`, `9dd5409` → `ed02185`, `9faf028` → `0d584d7`, `8b11b38` → `45dacbb`, `ac65404` → `14796ef`.

Six builders worked side by side; the lead committed. Then three blind checkers, three readers of the repairs, two fresh checkers, and one more with a random driver.

## 3 · The rule: what was copied, from where, and every line that differs

| file | sha256 |
|---|---|
| the source, `scripts/tierc16_rules.py` (TIER-C16, audited 306 of 306; read, not edited) | `1b3dff78aeedf124a14ce5a4e19d1604315b53c00686be675c7471cb9257016e` |
| the copy, `cascade/rule_tc16.py` | `3135ca26542250c6bfbfb0c296f75edaa31db8fb90b810c4193e802c554e8165` |
| the ruler both use, the engine's frozen one | `b38210637491ba47b541d58e5684e5145898f4e11dba12af85e9ae59ad83609c` |

The copy is whole lines of the source, in its order. Left out: base RUN, arm P, the panel's arithmetic, the tables, the other exits, the stops, the walls and the other wishes. The lines that differ, all of them (line numbers of the copy):

| line | what differs | why |
|---|---|---|
| 1–6 | the head says what this file is, and names the source and its sha256 | it is a copy |
| 9, 11 | the ruler comes from `core.frozen` | the engine's own frozen copy, the same bytes |
| 16 | the arms are S and PG | arm P is not used |
| 56 | the twelve-row average alone, on a line of its own | the other three averages are not used |
| 92 | the function takes no `base` | only the breakout trade |
| 96 | the thirty-day figure is not handed on | only base RUN reads it |
| 99–100 | an arm that is not S or PG is refused | said aloud rather than guessed |
| 101 | the pocket is the arm PG | arm P is not used |
| 113 | the trade begins at a strong bar | base BREAK's own words, the other base cut away |
| 123–124 | the two lines of base BREAK stand outside `if base` | indentation only |
| 152 | `if not gate` | the same test, the other base cut away |

No comparison, constant or order of steps was typed again. F-C1-3 holds every line of the copy against the source, and the answers of both on the made-up tape (222 strong bars, 326 pivot lows, 58 closed trades, 80 adds by steps, 5 in the pocket) and on 100 made-up tapes of 3,000 rows: 300,000 rows, no difference. The hand's arm (`cascade/rule.py`) was written twice by two builders from the contract's text and compared on random switch logs; a checker wrote it a third time and found no difference on 900 tapes and 3,700 logs.

`cascade/LOCK.json` holds the sha256 of the definition of the books and of the three files of the rule. If one of them is changed the books turn themselves off, and `verify` says so.

## 4 · The four books and their records

| the book | holds | says |
|---|---|---|
| C-BASE | the breakout trade alone | what the other three are read beside |
| C-ALWAYS | plus half a unit at the first close 2 ATR above the entry, and half more at 4 ATR, on every trade | what adding is worth when nobody chooses |
| C-HAND | the same steps, only where you switched them on | what your own choosing is worth |
| C-POCKET | plus your gated golden pocket, on every trade | your pocket, watched — with no claim |

They stand on the census's 25 coins; a coin counts from its row 1,300 on. Each is in bps of its own paper account, in a unit of its own: read them beside each other, never beside S-1 or T-1.

`logbook/CASCADE.jsonl` has one page a bell: for each coin whether a breakout trade is open, its entry, the rows held, the two levels, the adds each book has made and the switch that governs it; and the four books' figures for the bar that closed. `ledger/CASCADE.jsonl` has one row a book for every whole UTC day. Both are chains like the engine's others, with heads, and `verify` counts them. The money is the frozen ruler's, bar by bar, its cost taken on the change of the holding; F-C1-5 holds 1,200 bars in each of four homes against the ruler on the tape cut at each bell, to the fourteenth decimal.

The books' program runs only when the twin holds a page they have not followed. Slept bells are caught up in order: 540 bells in 1.2 seconds. If it fails or is cut, the run's line says `cascade failed (…)` or `cascade cut (…)` with the reason, one alert a day says so, and the next bell makes the missing pages. In F-C1-9 it hung, raised, was killed, and was fed nonsense, over eight bells: every other record stayed byte for byte what it is without it.

On the board, block 5 has one line for each book, block 6 the line `REACH:` and one line for each switch that stands. `status/WINDOW.json` has the block `cascade`: the reach, each coin's trade, the four lines, and one row for each switch whose trade has ended — the adds it made, what C-HAND earned on that coin over that trade less C-BASE, and what adding always would have earned over the same bars. The window's page in the browser does not show it yet: it was not changed, and shows what it showed.

## 5 · The switch, as typed in scratch

On a practice copy, its pretended clock in August 2026:

```
~/NaiadEngine/bin/naiad cascade SOL
CASCADE — SOL: the breakout trade open on SOL may be added to, by the steps rule.
  Trade:  entered at the bell of Monday 17 August 2026, 13:00 Buenos Aires time; 15 rows are left on its clock (a row is one 4-hour bar, and a new strong bar starts the clock again).
  Levels: 77.2223, then 78.3796. Half a unit is added at a 4-hour close at or above each — the first, then the second, one a row.
  Stays:  what is added stays until the trade ends by its clock.
  Ends:   the switch ends with this trade; `cascade SOL off` ends it sooner.
  Reach:  PAPER ONLY — the paper book C-HAND; no book that sends orders changes.
  When:   it counts from the first 4-hour close after your yes, at the next bell: Wednesday 19 August 2026, 05:00 Buenos Aires time. This can add to a position, so it waits for your yes.
  This is paper. It moves no money, and the paper twin is not touched.
Type yes to record it, anything else to drop it: yes
Recorded: order O00001 in ORDERS.jsonl.
```

```
~/NaiadEngine/bin/naiad cascade SOL off
CASCADE OFF — SOL: nothing more is added to this trade, and what was added is given back.
  Ends:   the switch of order O00001 for SOL. The breakout trade itself goes on by its own clock.
  When:   at once (Wednesday 19 August 2026, 09:30 Buenos Aires time). It asks nothing: it can only reduce.
  Paper:  C-HAND holds no add there from the next row on, the one that closes at the bell of Wednesday 19 August 2026, 13:00 Buenos Aires time.
  Reach:  PAPER ONLY — the paper book C-HAND; no book that sends orders changes.
  Again:  `cascade SOL` switches it on anew while the trade is open; it begins again from no add.
  This is paper. It moves no money, and the paper twin is not touched.
Recorded: order O00002 in ORDERS.jsonl.
```

It is refused, with nothing recorded: a coin that is not one of the 25; a coin with no open breakout trade (`REFUSED: no breakout trade is open on NEAR; there is nothing to cascade; nothing was recorded`); a trade that has its switch already; anything that is not a terminal. In the first minutes after a bell the engine may not hold the newest bar yet, and it fetches none for this command: the refusal and the read-back then say so (`Tape:`, `Flat:`, `Last:`), and the command is typed again a few minutes later.

## 6 · The reach: shut, and what it does when it is open

**It is shut.** As typed in scratch while the test-network week is not over:

```
~/NaiadEngine/bin/naiad cascade reach shadow
REFUSED: the test-network week is not over; the reach opens only after it; nothing was recorded
```

F-C1-7 typed it at 17 moments of day numbers 0 to 7 and with stage 2's records broken in five ways: refused each time, nothing asked, nothing recorded. On day 8 it is refused to a caller that is no terminal, and taken at a terminal after `yes`. The window's hand-off refuses 16 spellings of it. And with the reach PAPER, 300 bells with 38 `cascade` lines (87 switches, 116 adds on paper) leave S-1, S-1a, S-1b, S-1s, L-0 and L-T, their pages and ledgers and what the pretended venues were sent, byte for byte what they are without a line.

**Opened, in a pretended world past day 7** (F-C1-8, against the pretend exchange and the stand-in venue):

| asked | shown |
|---|---|
| the target | S-1 holds the twin's holding plus the add, to the last digit, at a wish of half a unit and of one, with T-2 followed |
| T-1 followed | the add is 0 and the page says `CASCADE: NOTHING TO ADD TO` |
| the size stands | over eleven bells at the same wish the size on S-1's page is one number while the coin's own unit drifts; it is worked out anew when the second step is passed |
| a coin outside the five | no book changes but C-HAND |
| walls, dials, the brake, the keel, NO NEW TRADES, HALT, FLATTEN | each acts on the holding with its add as on the holding without; in 400 made-up cases against a second writing, none apart. Where one keeps the add out, the page names it |
| your stop | it rests for the whole of what is held, twin and add together, and closes both |
| `off`, `reach paper`, the trade's end | the add leaves: the first two at once where that makes the holding smaller, at the next bell otherwise |
| the desks | after every bell L-0 and L-T stood at S-1's holding within one lot |
| the rule made to raise, or a short tape | `CASCADE: NO ADD` and why; no halt; the book holds the twin's own |
| S-1a, S-1b | never carry an add |

Opening it, when the week is over: `book T-2` and its bell; then `cascade reach shadow` and `yes`; then the switch. `cascade reach paper` shuts it at once and asks nothing.


## 7 · The stages, and I37

With no `cascade` line typed the new code writes what the gate's code writes. F-C1-2 ran one script of 300 bells — both desk books, stops, dials, T-3, the stop line, the second copy, the scanner, the window's page, an order of every verb WINDOW-1 knew, sleeps, late bells — on both codes: 35 chained files, the order log with every read-back and the hand's wire log among them, each the same bytes; the same requests to the pretended venues and to the pretended public sources. And again, over twelve bells each, with the cascade's program on, off, hanging to its cut, failing, and with its records overwritten by nonsense before every run. What is allowed to differ, and does: seven new lines on the board, one new block in `status/WINDOW.json`, the cascade's own two records, and ` · cascade ok` on a bell's printed line.

`clock/stage1.py` and `clock/stage2.py` are the gate's bytes and give the same words on the gate's own records. On the board in service stage 1 stood at day 6 of 14 and stage 2 at day 2 of 7, before the promotion and after it.

Run twice, and once more with the whole engine stopped midway and a new process before every run, 300 bells with switches and — in the pretended world — the reach opened and shut give every record byte for byte the same (F-C1-10).

## 8 · The operator's errands, in order

| # | type | what you should see |
|---|---|---|
| 1 | `~/NaiadEngine/bin/naiad status` | in block 5 four new lines, `C-BASE`, `C-ALWAYS`, `C-HAND`, `C-POCKET`, each `(paper, watched only)`; until a whole UTC day has closed they say `no day closed yet`. In block 6 `REACH: PAPER` |
| 2 | `~/NaiadEngine/bin/naiad probe testnet stop`, then `yes` — with one of BTC, ETH, SOL, NEAR free on the test-network book, and once in a UTC day | about five to ten minutes of small mock-dollar orders; its ten answers, and at the end `ENDED FLAT WITH NOTHING RESTING`. The board's line `STOP PROBE: NOT YET RUN` is then gone |
| 3 | when a coin you trust is in a breakout trade: `~/NaiadEngine/bin/naiad cascade <COIN>`, then `yes` | the read-back of section 5, `PAPER ONLY` on its line `Reach:`, and `Recorded: order O… in ORDERS.jsonl.` Where no trade is open: `REFUSED: no breakout trade is open on …`, and nothing is recorded |
| 4 | nothing, for the reach | it stays shut. After the test-network week, and only if you want the mock-dollar books to add too: `~/NaiadEngine/bin/naiad book T-2`, `yes`, its bell; then `~/NaiadEngine/bin/naiad cascade reach shadow`, `yes`; then the switch. `~/NaiadEngine/bin/naiad cascade reach paper` shuts it at once |

Stage 2's own errands (one `flatten` and its `resume` inside the week) stand as they stood.

## 9 · Fixtures

**13 of 13 GREEN**, in one pass, on the committed code `ac65404`, begun 2026-12-31 22:10 UTC and ended 23:58 UTC; the tree was the commit at its start and at its end. 346 green legs; 113 red legs, each a deliberate break shown failing. No leg was skipped.

**It was the third full pass.** The first two ended 12 of 13, each time by one old leg inside F-C1-1, and nothing was promoted on them.

- *The first*, on `9faf028`: one leg of ENGINE-3's F-E3-7 could not be judged. It breaks one line of `desk/due.py` on purpose, looking it up letter for letter, and a repair of this build had reworded the line. The line was put back as it was at the gate, the new part was moved above it (16,003 made-up pages answered alike by both wordings), and the red leg of F-C1-8 that breaks the new part was pointed at its new place.
- *The second*, on `8b11b38`: one leg of WINDOW-1's F-W1-11. It looks twice a second at what the window has started and asks that the name end in `git`; this Mac's process list writes `(git)` (12,350 sightings in a trial, never the full name), so the leg holds only where no look happens to meet one of the window's few short questions to git. It was GREEN before by luck. The window's listener, which asks git, is the gate's to the byte. That fixture already had one leg the Mac's clock can fail; this one is now treated in the same way: where it fails in these words and no other, the fixture is run once more in a scratch copy that takes `(git)` for git, both verdicts are printed, and the second, which must hold in every leg, counts. A red leg shows that six neighbouring cases are not taken.

No older fixture was edited. After each repair every fixture ran again from the beginning.

The transcript is `research_outputs/cascade1/FIXTURES_CASCADE1.txt`. Each fixture shows a deliberate break failing before its pass is trusted.

| fixture | what it holds | red legs shown |
|---|---|---|
| F-C1-1 | the frozen ruler; every file and record of the gate; the older sessions' tests unchanged; WINDOW-1's 22 fixtures on the new code; both interpreters | one byte of an old record changed, and 27 other changes, each named alone |
| F-C1-2 | nothing typed, nothing changed (section 7) | one key added to S-1's page |
| F-C1-3 | the rule is the audited rule (section 3) | the gate read after the event; ATR without row t; a pivot of four rows a side |
| F-C1-4 | the hand's arm, case by case, and on 200 random logs | `≥` for `>` at `on`; step 2 without `addsH = 0`; and without reading R2 |
| F-C1-5 | the four books' money (section 4), and a run killed in the middle of the day's rows | the cost taken on the wish; a page read at the tape's last row; two older rules of when the books are due |
| F-C1-6 | the switch at the door: every line, every refusal, `ALL`, the lapse, a restarted clock, a tape that is late | a switch recorded for a coin with no open trade; a door that says nothing of a late tape |
| F-C1-7 | the reach stays shut (section 6) | day 7 let through; settings that carry the cascade while the reach is PAPER |
| F-C1-8 | the reach, opened, in a pretended world (section 6), and 20 stories of kills, stops and silences against the desk | the add placed after the keel; an add left in after `off`; each of the checkers' faults put back in memory |
| F-C1-9 | the add-on cannot hurt: hanging, failing, killed, fed nonsense, its lock broken | the reason left off the run's line; an older rule of when it is due; two wrong sentences on the lock |
| F-C1-10 | the same twice (section 7) | an engine given a memory of the switches; one byte of a rerun changed |
| F-C1-11 | the gate's code reading a log with `cascade` lines: no book moves, no number is used twice, the board names them | the newer engine moving where the older does not |
| F-C1-12 | nothing private, no mainnet: ENGINE-4's two searches over the new code, pages and records | a planted address; a planted mainnet name |
| F-C1-13 | the window still reads: four tabs in a browser without a window, nothing on its console; every command of the operator's new section typed on a practice copy; the board's words; Your hand's rows worked again by another road | a lapsed switch still named; a block that takes the whole page with it; and others |

### WINDOW-1's fixtures on the new code

17 of 22 GREEN as they stand. Five are superseded, each failing only in the legs this contract's text changes, each named in the transcript leg by leg:

| fixture | why it no longer holds | what holds in its place |
|---|---|---|
| F-W1-1 | its gate is ENGINE-5's code; the engine has moved on since | F-C1-1, with this gate |
| F-W1-2 | it asks for WINDOW-1's own files, words and verbs and no other: the cascade adds two records, a word on the run's line, seven lines of the board and its verbs | F-C1-2, with this gate |
| F-W1-4 | it used `cascade` as its example of a word from the future; the code now knows it | the same fixture with another word (GREEN), and F-C1-11 |
| F-W1-9 | one leg asks that its script type every verb the code knows; there are two more | F-C1-2 and F-C1-6 |
| F-W1-17 | the promotion tool now takes only this session's transcript | the same fixture told so (GREEN), and Part K |

F-W1-11 can turn RED by chance in two of its 21 legs (above); in the final pass its first run was GREEN as it stands, and so was the second. Inside F-W1-1 the older suites run too; what is superseded there is named in the transcript, and was so in WINDOW-1's own table but for F-E3-16, which copies a list of folders that does not name `cascade/`.

## 10 · The checkers' findings, and every reading

Three readers, blind to the builders' notes, read the code at `764cfef`: 18 findings, one serious enough to stop the build. Every one was repaired; then three others proved each repair by running the old code beside the new, and found three of the lead's repairs wrong in a neighbouring case; two fresh readers found ten more small things, one of them a rarer road to the first fault; a last one played 1,395 random stories against the desk and found that the latest repair traded a coin at the keel's line at every bell. All that is fixed has a leg that fails without it.

| id | rank | the finding | outcome |
|---|---|---|---|
| reach-1 | BLOCKER | with the reach open, an add could stay in a desk after `off`: where the desk's run was killed after its order, or where the word was typed while the desk was stopped | FIXED. A bell that could not follow an add now writes down that it owes the coin, and the next that can does it; 20 stories |
| reach-2 | MAJOR | the Mac's clock set back made an ended switch, or a shut reach, stand again | FIXED. A line that ends something counts whatever the clock says |
| reach-3 | MINOR | an add sized under T-2 was put on top of T-1's holding between two bells | FIXED |
| reach-4 | MINOR | the page did not always name what kept an add out | FIXED. It names the cause: NO NEW TRADES, HALT, your wall, your dial, the keel, no price |
| books-1 | MAJOR | the page said that a broken lock turns off the four books alone; a file changed by hand stops the whole machine | FIXED. The page, the alert and `verify` tell the two apart |
| books-2 | MAJOR | the board named an ended switch as standing for up to four hours, where it was typed in the minutes after its trade's last bell | FIXED |
| books-3 | MAJOR | on a very slow run the new block could have cost the whole of `WINDOW.json` | FIXED |
| books-4 | MINOR | a run killed between two of the day's four rows left the day of some books alone | FIXED: the next run writes the rest |
| books-5 | MINOR | one unreadable record brought back every old switch as standing | FIXED |
| books-6 | MINOR | a trade with two switches had no row with C-HAND's own figure | FIXED: the row has both, and says which is which |
| books-7, 8, 9, 10, 11 | MINOR | a row for a trade still open when time ran out; "with the next bell" where the first page comes within five minutes; a reach that adds nothing under T-1 not said on the board; the reason missing from the run's line; the run's new words explained nowhere | FIXED, each |
| rule-1, 2, 3 | MINOR | the door did not say that its tape was late, that its count of rows was too, or that the last row adds nothing | FIXED: `Tape:`, `Flat:`, `Last:` |
| second reading | 1 BLOCKER by the letter, 9 MINOR | the exchange's list not naming a coin on the very day its add ends left the add in; a stopped machine started the desk every five minutes for it; an add the keel held back was not asked for again; six words of pages and door; a first line whose head was never written | FIXED but the last, which is named below |
| random stories | 2 MAJOR, 4 MINOR | the repair before it traded a coin at the keel's line at every bell; a coin off the list started an idle run every five minutes; four small things | FIXED but one, named below |

The rule's reader found nothing wrong in the copy or in the hand's arm. Nobody found a way for an add to reach S-1, a desk or a stop while the reach is PAPER, nor a way to open it without a terminal or before day 8.

### Not fixed, said plainly

- **A kill between the very first line of a chain and its head file** (some microseconds, once in a record's life) leaves that chain "without a head", and the four books off until the builder has looked. It is `core/logbook.py`'s rule for every chain of the engine; `core/` is in the twin's fingerprint and is not touched.
- **An add that enters on a day the exchange's list does not name its coin**, where the desk holds none of it, is not asked for again until the add's next step or the desk's own ten-percent rule. It leaves a desk smaller than S-1, never larger; the twin's own small entries have the same gap.
- **The window's word for how a desk's run ended** can still name the cascade where the true cause was the rule's exit, or the other way, after several stopped bells in a row. It is a word only.
- **The oldest first**: if Your hand's rows ever took longer than three seconds, the newest switches would have no row that run (757 switches take under two).
- **T-3's line in `verify`** has the fault of books-1 since ENGINE-5: it says the twin is not touched also where a changed file has stopped the machine. Left as found.
- **Older than this build, seen on the way**: a change of the twin's own at a bell the desk passes stopped is found later only by the ten-percent rule; `flatten` and `resume` inside one bell's window leave a desk flat until then; `tests/desk_selfcheck.py` fails at one leg on the gate's code too.

### Readings taken where the contract was silent

Each is the reading that adds nothing to a holding.

1. "Rows held" are the rows closed since the entry row; it is 0 on that row.
2. A second switch in the same trade begins from no add, also where no row lies between the `off` and the new `on` (R2). So a trade can show more than two add rows if you switch off and on; never more than two halves stand at once.
3. Where two switches could govern a row, the later one does.
4. The money of a trade's row in Your hand is of the bars after its entry up to one bar past its end, which pays the cost of leaving.
5. `cascade reach paper` is always recorded, also where the reach is PAPER: the way to shut it is never refused.
6. `off` with a tape that cannot be read is recorded from the order log alone; `on` is refused. `cascade ALL` is refused whole if one coin's tape cannot be read; each other coin can be typed by name.
7. The switch, once recorded, counts from the first close after it; what the door says of the reach is said of the next bell.
8. An add keeps its size also where that size is 0 (it was worked out under T-1), until the next step or a new switch. After the reach is shut and opened again the add enters anew, at that bell's unit.
9. `off` takes the add out of S-1 at once also where it was typed after a bell whose page is not written yet.
10. A size stands only under the same switch, the same opening of the reach and the same book followed.
11. No new add enters at a bell at which the coin has no independent witness or its bars are not whole; one that stands is kept.
12. The cascade's lines are not counted among S-1's orders on its page while the reach is PAPER, so that the page keeps its bytes.
13. A switch makes only its own coin due at the desks.
14. "Within one lot" is asked where a coin was due; where nothing was due the desk stands where it stood, as before.
15. The four books' first page is of the bell the twin stands at when they first run; their ledger begins with the first whole UTC day after it.
16. A page of the books keeps fourteen decimals; the funding is what gross less cost less result leaves, so that a page adds up exactly.
17. In C-HAND a line counts from the moment written in it. Typed while the Mac's clock was wrong, a switch or an `off` counts from that wrong moment on paper, and may touch a row whose page is already written. S-1 and the desks are guarded against it; the paper book is not.
18. `core/verify.py` was not touched, for the fingerprint: the cascade's lock is spoken of in `verify`'s line `ADD-ONS`, as T-3's is.
19. The scenes run in August 2026 on the sealed tapes: the last months hold no breakout trade in the engine's five coins. Where a scene needed the reach open, the week past day 7 was pretended.

## 11 · File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/queue/2026-12-31_CASCADE1_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 39,368 B |
| `exchange/reports/BUILD_2026-12-31_CASCADE1.md` | yes | yes | by publish() | by publish() | git + remote | under 60,000 B |
| `exchange/status/LEDGER_APOLLO.md` (STATUS appended) | yes | yes | by publish() | by publish() | git + remote | 195,015 B (over its trip-wire, as before this session: flagged) |
| `research_outputs/cascade1/{PROGRESS.json, RULINGS_2026-12-31.md, FIXTURES_CASCADE1.txt}` | yes | yes | one commit before publish | with this publish | git + remote | n/a |
| `research_outputs/cascade1/look/**` (the made-up tape and its answers) | yes | yes | the same commit | with this publish | git + remote | n/a |
| `_reviewer_box/engine_mirror/228fac9/` and `14796ef/` | yes, code only | no — git-ignored | never | never | copied from `~/NaiadEngine` | n/a |
| `~/NaiadEngine/` code, by promotion: new `cascade/`; changed `helm/orders.py`, `shadow/{target,book}.py`, `desk/{desk,due}.py`, `clock/{addons,watch,board,alerts}.py`, `twin/twin.py`, `backup/backup.py`, `window/{page,facts,runs,yourhand}.py`, `window/SCHEMA.md`, `bin/{naiad,promote}`, `docs/OPERATOR.md`, `.gitignore`; new `tests/fixtures_c1.py`, `tests/fxc_*.py` | yes | its own repository | yes: 15 commits, `8f92be5..14796ef` | never — no remote, by contract | local git + the daily set | n/a |
| `~/NaiadEngine/` `logbook/CASCADE.jsonl`, `ledger/CASCADE.jsonl` and their heads | written by the engine's own runs since the promotion | its own repository | by those runs | never | local git + the daily set | n/a |
| `~/NaiadEngine.build/` | no: removed after the three runs | — | its commits reach `~/NaiadEngine` by promotion | — | — | — |
| `~/NaiadEngine.backups/` the restore point of K0 | yes: before-CASCADE1_8f92be5.bundle, sha256 8d6d7878…8a28 | no | no | no | itself | n/a |
| both interpreters, the login keychain, the timer, `~/Library/LaunchAgents`, the LaCie volume | not touched; the fixtures' own keychain items `naiad.fixture.c1.*` made and removed, each removal a leg | — | — | — | — | — |
| scratch folders of this session and its helpers | removed, each by its full path | — | — | — | — | — |

## 12 · STATUS

```
=== STATUS_APOLLO — 2026-12-31 — CASCADE-1 · THE CASCADE ON PAPER, AND A REACH THAT STAYS SHUT ===
NOW: four paper books (C-BASE, C-ALWAYS, C-HAND, C-POCKET) watch the breakout trade on 25 coins; the operator's switch `cascade <COIN>` moves C-HAND alone; the reach to S-1 and the desks is built and SHUT (REACH: PAPER); in service at 14796ef since 2027-01-01 00:10 UTC; the test-network book is ARMED, as found; no cascade line and no order typed by the builder.
LAST EVENT: CASCADE-1 built aside from 228fac9, the build's commit ac65404; promoted to ~/NaiadEngine at 14796ef; exchange/reports/BUILD_2026-12-31_CASCADE1.md; published by publish().
FACTS (max 6):
  [CONFIRMED] fixtures: 13 of 13 GREEN in one pass on committed code ac65404; WINDOW-1's 22: 17 GREEN, 5 superseded, each named.
  [CONFIRMED] the rule is TIER-C16's, copied: 300,000 made-up rows, no difference; the hand's arm is written twice and agrees.
  [CONFIRMED] I37: no cascade line typed, 300 bells, 35 chained files byte for byte the gate's; with 38 lines typed and the reach PAPER, S-1, S-1a, S-1b, S-1s, L-0, L-T the same bytes.
  [CONFIRMED] `cascade reach shadow` is refused until the test-network week is over (day numbers 0 to 7, and unreadable records).
  [CONFIRMED] blind checkers: 18 findings, 1 BLOCKER (an add could outlive `off` in a desk, reach open) — fixed, and read again three times; the open list is in section 10.
  [CONFIRMED] restore point before-CASCADE1_8f92be5.bundle (sha256 8d6d7878…8a28); verify ALL INTACT; the timer's next three runs without a refusal; both interpreters unchanged; the build copy removed.
PENDING: the operator's errands (section 8): read the four lines; the stop probe once more; `cascade <COIN>` when a trusted coin is in a breakout trade; stage 2's one flatten and resume. None of the four books is a result.
NEXT: a rollback is safe at any time by `git revert` of the promotion's range (section 1, e), after `cascade reach paper` if the reach was ever opened. Rulings wanted: whether the window's page should show the block `cascade`.
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
