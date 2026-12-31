# BUILD · WINDOW-1 · THE WINDOW AND ITS SCANNER — 2026-12-30

Contract `exchange/queue/2026-12-30_WINDOW1_APOLLO.md`, sha256 `122da0dec3c121380aa693e9e99791a92973d3382dad9495eb9ff65fa6a394b9`.
Gate G0 `f0dd903` (ENGINE-5's code in service when this session cloned it); the build's last commit in the copy `d1b1b80`, in service as `e29271a` (the same code, brought level with the timer's records by the promotion tool).
Not money, not the mainnet, not an order: no file made here can sign, and the window has no path to the helm's door.

## 1 · The answers, and what the operator must know first

| question | answer |
|---|---|
| Fixtures | **22 of 22 GREEN** in one pass on committed code `d1b1b80` (began 2026-12-31T00:02:09Z, about 2 h 58 min): 898 green legs, 201 red legs each seen to fail, as the transcript counts them |
| In service? | **IN SERVICE `e29271a`** — promoted by `bin/promote` on 2026-12-31 at 03:00Z, an hour before a bell: 42 chained record, head and keel files byte for byte across the swap, the order log with them; `verify` ALL INTACT (ADD-ONS: 12 of 12 chains intact; T-3's lock holds). The timer's next three runs each said `engine watch · scanner ok`, exit 0; `status/SCANNER.json` and `status/WINDOW.json` were written by those runs |
| The scanner | **SCANNER BUILT** — its first filling of the tapes began with the promotion and takes about thirty runs of the timer (two and a half hours), once |
| The window | **WINDOW BUILT** — no window was started and no agent installed by this session: both are the operator's |
| The third pause | `aside [--days N]` — NO NEW TRADES for the whole book, in S-1, L-0 and L-T; never typed into the real records by this session |
| Arming, as found | **ARMED** — found armed at the gate and armed after the promotion; this session typed no arm and no disarm, and no order of any kind (the order log held 16 lines before and after) |
| Push | by `publish()`, after this document is written: the result is on screen |
| Restore point | `~/NaiadEngine.backups/before-WINDOW1_ccd50e7.bundle` — 2,665,162 bytes, verified by `git bundle verify`, sha256 `04d5bf5b1b9800259203ee990e72cceb57b8be4bfaeb07318a11927aefa3a999` |
| Both interpreters | unchanged: every file of both, compiled files and the Finder's `.DS_Store` left out, has the sha256 it had at the gate (4,694 and 1,558 files) |

Which code ran which bell: every bell up to and including 2026-12-31 00:00Z ran on ENGINE-5's code (the gate's); the first bell on the new code is 2026-12-31 04:00Z. Between the gate and the promotion both desk books closed their page at each bell (20:00Z and 00:00Z) with nothing frozen and nothing left, and the watch said ON TIME with every add-on ok. With no `aside` typed, no remnant at a zero target and no stop on a coin a desk cannot stop, the new code writes the same bytes (I37, shown over 300 bells: section 8), so stage 2's window is not broken by the promotion.

Before the rest, the operator should know:

**(a) THE WINDOW HAS ONE WEAKNESS THE BUILD DID NOT CLOSE.** It listens on this Mac alone and refuses every other machine and every other web page. But any program run on this Mac, and any other account on it, can ask it for its pages (the books' private figures, as on the board) and change its list — pins, My read, hand-offs waiting, notes. It can reach no order: nothing moves until the operator presses Enter in Terminal on a text they have read. **Read the command before Enter.** A checker found this (section 11, J2-2); closing it needs a secret a second account cannot fetch, which this build does not have.

**(b) THE FIRST BELL AT WHICH A DESK HOLDING UNDER THE MINIMUM HAS A TARGET OF ZERO SENDS ONE REAL CLOSE.** This is the repair the contract asks for (A2d): one reduce-only order for exactly the whole of what is held, in the rehearsal book and in the test-network book. If the venue refuses it, the coin stays DUST, one alert says so that day, and the desk asks once at each later bell — never between bells.

**(c) THE BOARD DOES NOT ASK FOR THE STOP PROBE AGAIN.** The contract expected `STOP PROBE: NOT YET RUN` after this build, because the desk's code changed. The board as promoted still says the probe of 30 December ended flat "on the code now in use": its own test of "the code" covers files this build did not change. The errand stands all the same (section 9, first): the desk's closing path changed, and one more run is cheap. The operator's page says the board "will ask"; that sentence is wrong as found and is listed in section 11.

**(d) ROLLBACK.** Safe only while no `aside` line stands on the order log: ENGINE-5's code does not know the verb — it would not raise, but the pause would simply not exist there (run in scratch: section 3). First `~/NaiadEngine/bin/naiad window remove` if the agent was installed. Then, for each window table corrected by hand (`git -C ~/NaiadEngine status --short` names them), copy it beside itself and take the engine's copy back (`cp -p ~/NaiadEngine/window/SECTORS.json ~/NaiadEngine/window/SECTORS.json.corrected` then `git -C ~/NaiadEngine checkout -- window/SECTORS.json`). Then the one command: `git -C ~/NaiadEngine revert --no-edit ccd50e7..e29271a` (eleven commits). Never `git reset`. A stop resting by ENGINE-5's rules is untouched by the revert.

**(e) A `resume` FOR THE PAUSE ALONE DOES NOT LIFT A DESK BOOK'S OWN BRAKE.** Its read-back says so in a line beginning `Brake:` where a book is halted by its brake; that brake is lifted as before (type `halt`, then `resume`).

**(f) WHAT IS A DRAFT.** The sector table (`window/SECTORS.json`) is the builder's draft; the chart links' address pattern (`window/CHARTS.json`) is the builder's reading, written on no page of the venue's documentation — check one coin and one stock by eye. Nearly every stock's daily lens reads TOO YOUNG today (the rules' warm-up is longer than the stocks' history). The scanner's page can show two marks the operator's page does not yet name: TAPE GAPS and NOT WEIGHED YET (section 4).

**(g) NOT TRIED.** No window was opened on the engine in service; Safari, the Dock and the login agent were never tried (the browsers' commands were read from their own files on this Mac, without the network); the scanner's code met the real venue for the first time at the promotion.

## 2 · What was built, part by part

All work was done in a copy, `~/NaiadEngine.build`, cloned from the engine in service at `f0dd903` (ENGINE-5); every test ran there and in scratch folders. Nothing under `core/`, `setups/`, `config/` or `hand/` was edited.

| part | commit in the copy | what it is |
|---|---|---|
| A · Repairs | `74d0480` (+ `e3824f3`, `fbf0189`) | Four repairs. (a) The reader of the order log now skips a line whose verb it does not know: nothing moves, its number is never used twice, the board and one alert a day name it. (b) The engine's lists learn the new folders and pages; the promotion tool takes only this session's fixtures. (c) The door says in capitals where a stop will not rest (section 3). (d) A desk book now closes a holding worth less than the venue's minimum once its target is zero (section 3) |
| B · The third pause | `e3824f3` | A new command, `aside`: NO NEW TRADES. In S-1, L-0 and L-T a holding may only shrink or close; a coin not held stays out. It lapses by itself after seven days unless told (section 3) |
| C · The scanner | `746fcd1`, `5412fe4` | A program of its own, started by the timer's run after the books are done. It reads public candles for the census's 25 coins and the venue's liquid stock markets, and says which of the engine's own states holds on each (section 4). It writes one page, `status/SCANNER.json`. Nothing in the engine reads it |
| D · The window's page | `6fd1150`, `53a962f` | A second program of its own, at every run: `status/WINDOW.json` — the board's facts in a form a page can draw: the clock, what is in force, each book's trades as "runs", the setups, the paper books, Your hand (section 5) |
| E · The window | `8f038b5`, `53a962f` | A small listener on this Mac alone that serves one page with four tabs and three colour schemes. It shows the two pages above and keeps its own small state. A button never acts: it makes the command's text for Terminal (section 6) |
| F · The operator's page | `06c46ef` | `docs/OPERATOR.md` gains three sections — the third pause, "Where a stop will not rest", "The window, step by step" — the stop probe's ten answers, and a rollback that is whole |
| Fixtures and repairs | `42bb26d`, `d1b1b80` | Twenty-two fixtures; four blind checkers; their repairs, each with a leg seen failing without it (sections 10, 11) |

Three waves: eleven builders side by side, then eleven fixture writers and four checkers, then four fixers. The lead committed.

## 3 · The third pause, and the repairs of A2

### The third pause, as typed in scratch

Typed at a pretended terminal on a practice copy (pretended clock, the rehearsal open, the test-network book armed against the stand-in on this Mac; invented holdings):

    ~/NaiadEngine/bin/naiad aside
    NO NEW TRADES — from this moment the shadow book S-1, the rehearsal L-0 and the test-network book L-T open no position and add to none.
      S-1:   holds BTC short, ETH short, SOL short, NEAR short, ZEC short.
      L-0:   holds BTC short, ETH short, SOL short, NEAR short.
      L-T:   holds BTC short, ETH short, SOL short, NEAR short.
      Rule:  those holdings will only shrink or close, each by its own rules; a coin that is not held stays out, whatever its rule wants. HALT and FLATTEN stand above this pause, and a stop of yours still fires under it.
      When:  at once (Thursday 24 December 2026, 10:00 Buenos Aires time). It asks nothing: it can only reduce risk.
      Ends:  at the bell of Thursday 31 December 2026, 13:00 Buenos Aires time (7 day(s) from now); from that bell this pause has lapsed by itself, and the books open and add again by their rules. There is an alert the day before, and one at its end.
      Sooner: type resume — it asks for yes, and ends this pause at the next bell.
      Paper (S-1), play money (L-0) and the test network's mock dollars (L-T). It moves no real money, and the paper twin is not touched.
    Recorded: order O00001 in ORDERS.jsonl.

It is recorded at once and asks nothing. `--days N` takes 1 to 60; anything else is refused and nothing recorded. A second `aside` takes the first one's place and says so. It never names an amount; a coin held apart is marked (DUST), (FROZEN) or (NO MARKET). HALT and FLATTEN stand above it and do not end it. `resume` asks `yes` and ends it at the next bell:

    RESUME — this ends NO NEW TRADES (order O00004): the books may open and add again.

Where a halt stands too, one `resume` ends both and names both. **One thing a `resume` for the pause alone does not do:** it does not lift a desk book's own brake. Where L-0 or L-T is halted by its own brake, the read-back gains a line beginning `Brake:` that says the book "stays flat and halted after this resume, which ends the pause alone", and how to lift it: `halt`, then `resume`. The twin never knows of the pause. Each book's page names NO NEW TRADES wherever it held a coin back, and stage 2 reads that as a cause. **The two probes are outside the pause**: `probe testnet` typed under it still opens and closes its small test position — it is the operator's own act; the operator's page says so.

### A2(a) · what older code does with an `aside` line — run, not guessed

ENGINE-5's code (`f0dd903`) and ENGINE-4's (the reviewer's copy of `4e5fb76`) were run in scratch on a log holding an `aside` line. Both do the same. Nothing raises. **There is no pause there**: holdings open and grow again from the first bell, and nothing says so — no board line, no alert. Each shadow page counts the line as one order more. `resume` with only the pause standing answers "Nothing is stopped; nothing was recorded"; `aside` is refused as unknown. An unknown line numbered in the desk's series would have its number used again by that code; a line lacking its verb makes that code stop with an error. ENGINE-4 besides drops a coin's dial. So the rollback sentence stands as the contract words it: a return to ENGINE-5 is safe only while no `aside` line stands on the order log; once one stands, the way back is forward.

### A2(c) · the door's new line, as typed in scratch

On a bare practice home in which S-1 and L-0 hold BTC long and L-T holds a remnant of it (invented round figures):

    ~/NaiadEngine/bin/naiad stop BTC 48000
    YOUR STOP — BTC, long: a stop under the price, for the long positions that exist now. The engine keeps it as typed and never moves it.
      L-T HOLDS BTC AS DUST — A HOLDING WORTH LESS THAN THE VENUE'S MINIMUM: NO STOP RESTS THERE, NOT AT THE VENUE.
      Level:  48000.

The same sentence stands after `Recorded:` on L-T's line and in the board's block YOUR STOPS. The other causes read alike: `L-0 HOLDS BTC FROZEN — THE COIN IS HELD APART THERE UNTIL IT IS RELEASED: NO STOP RESTS THERE.` and `L-T HOLDS BTC BUT IS NOT ARMED — THE TEST-NETWORK BOOK SENDS NOTHING UNTIL IT IS ARMED: NO STOP RESTS THERE, NOT AT THE VENUE.` Where an earlier stop already stands in that book the line ends `THIS LINE SETS NO STOP THERE …; THE EARLIER STOP OF ORDER … STAYS AS IT IS.` Where every book that holds the coin is reached, the read-back is byte for byte ENGINE-5's. Where the only holders hold it apart, the door refuses as before.

### A2(d) · what is held can be closed, and the venue's words

Where a desk book's target for a coin is zero and what it holds is worth less than the minimum, the desk now sends **one** reduce-only order for exactly the whole of it — at a bell, between bells, under `aside`, and by `flatten`, which then ends flat. Everything else under the minimum is skipped as before: opening, adding, a partial reduction; dust whose target is not zero stays, named DUST, and takes no stop. If the venue does not carry out such a close, the coin stays DUST, one alert that day, and the desk asks again **at the next bell at the earliest**, whatever makes it run.

The venue's own pages write the minimum in three places:

- error responses: `| Order | MinTradeNtl | Order must have minimum value of $10. |`
- the exchange endpoint's sample answer: `{"status":"ok","response":{"type":"order","data":{"statuses":[{"error":"Order must have minimum value of $10."}]}}}`
- the info endpoint's table of order statuses: `| minTradeNtlRejected | Rejected due to order notional below minimum |`

On a reduce-only order that closes a **whole** position under the minimum, **the pages are silent**: none of the 151 pages read says the minimum is waived for it, and none says it is not. The ground is therefore the two probes on the test network: a reduce-only order for a part, under the minimum, was refused; a reduce-only close of the whole was filled. The pretend exchange and the stand-in now hold that rule. The mainnet's own answer is a later build's probe.

### A2(e) · the probe's answers, and the sentence to retire

The operator's page gains the ten answers in plain words, and says the board will ask for the stop probe once more. **No sentence was found to retire.** The page was searched twice, by two builders, for any sentence saying a builder must add the venue's sentence for a refused second stop: it held none. The statement lives only in two code comments, one of them in the hand's frozen files, which this build may not edit. That two stops of ours in one coin are brought back to one is already shown by ENGINE-5's F-E5-7, and run again live in F-W1-21.

## 4 · The scanner

**The markets, on the day of the build.** The venue listed 173 live stock markets on three boards. 68 of them traded at or over the floor of 1,000,000 dollars a day (median of the last 30 closed days): **Semis 27, Tech 30, Biotech 2, Other 9**. With the census's 25 coins that is 93, more than the 80 rows allowed: **the 13 unpinned stocks of least volume are left out**, and the page says so. A stock is a market whose deployer's own category says "stock" or "stocks"; pre-IPO markets, indices and commodities are not, but can be pinned. The sector table, `window/SECTORS.json`, holds all 173 (Tech 83, Semis 45, Other 40, Biotech 5). **It is a draft**: drawn from the deployers' keywords by first match, every line marked `"draft": true`; 21 lines were set by the builder's judgement against the first matching word, and several markets with no description borrowed a sector from the same ticker on another board. The operator corrects it; a market it does not hold is Other.

**The states**, each computed by the engine's own rule code on closed 4-hour bars — never written again, but for one line of the frozen ruler that had to be (the 20-bar high and mean true range, guarded by hand cases):

| state | what it means |
|---|---|
| TRIGGERED | the Break rule's event at the last closed bar |
| RIDING | its eighteen-bar hold is on, with the bars left (17 on the event's own bar, where TRIGGERED leads) |
| COILING | the ruler's month is up, no hold is on, and the close lies under the highest high of the twenty bars before, by more than nothing and at most one mean true range. A watchlist, not a forecast |
| TIDE | the Tide rule's figure, −1 to +1. TURNED UP: above zero now, at or under before; DOWN the mirror. Shown only past 1,300 bars |
| RANGE EDGE | the range shelf's box is established and the close is in its lowest fifth (LOW) or highest (HIGH) |
| SWEPT | the Sweep rule's event at the last closed bar; where look-backs disagree, the longest leads |
| NOTHING NEAR | none of the above |

One state leads a row: TRIGGERED, SWEPT, COILING, RANGE EDGE, RIDING, TIDE TURNED. The chop meter reads the last 54 bars by the score's own measure and frozen thirds — RANGE, MIXED, TREND — beside the board's own volatility rank. The daily lens is the same code on daily bars. Counted on the 47 sealed tapes, a Break event followed within six bars after 22.6 % of COILING bars against 10.3 % of comparable bars: the reviewer's two figures, reproduced.

**The marks of honesty**, on the row:

- **UNCALIBRATED** — every row that is not a census coin, and every row of the daily lens.
- **THIN** — a pinned market under the floor.
- **TOO YOUNG** — 600 bars or fewer: no state shown. Nearly every stock's daily lens is TOO YOUNG today.
- **NOT WEIGHED YET** (added in wave 3) — a pin whose daily bars are not read yet: THIN or not is not known.
- **TAPE GAPS** (added in wave 3) — a census coin whose engine tape is more than 1 % filled-in.
- **`stale`** — not a mark but a word on each lens: what it shows is of an earlier bell. The window then says "as read at the bell of …" and never puts that row first.

**The tapes.** The census's 4-hour tapes are the engine's own, read and never written (shown byte for byte). Everything else is kept in the scanner's own store with a sha256 a file. A day with no trade is a flat, filled bar on both lenses. The scanner asks only through the engine's frozen client, stops at 600 of the throttle's 900 a minute, and a refusal ends the slice; three bad ends in a bell and it waits for the next. It starts no run in the last 22 seconds before a five-minute mark.

**How long the list takes**, counted against a pretended venue holding the day's list, at about the real venue's pace:

| when | runs of the timer, five minutes apart |
|---|---|
| the census's 25 coins | the bell's own run, no request |
| an ordinary bell | 3 (a quarter of an hour) |
| the bell of 00:00 UTC | 5 to 6 |
| a Monday's first bell (the weekly reading) | 10 to 12 |
| the first filling of an empty store | 30 — about two and a half hours, once |

Between bells, prices are asked once a board only while the window was looked at in the last fifteen minutes. A pinned market entering TRIGGERED, SWEPT, COILING or RANGE EDGE at a bell raises one alert, once; at most five a bell.

## 5 · The window's page, block by block

`status/WINDOW.json` is rebuilt whole at every run from the records alone, by the board's own readers, written aside and swapped in one step. It is no record. A fault in one block is one line on the page and leaves the rest.

**D1 · The clock and the health.** Today's six bells with the attendance ledger's word; the next bell; record intact; the Mac's sleep; armed and until when; the key, yes or no; the stages' lines in words only. *Readings:* "today's six" are the six that close in the UTC day; a bell with no ledger line is TO COME for ten minutes, then OVERDUE; two words beyond the design's: BEFORE THE BOOK, NOT KNOWN.

**D2 · What is in force.** The mode; the dial and coins' dials; walls; the book followed; each stop with level, distance and where it rests in each book; for each of the five coins and each book whether a stop typed now would reach it and, if not, why — the door's own survey, called, not copied; seven-day walls; calls. *Readings:* the mode is HALT whenever nothing may move; NO NEW TRADES is the mode only with nothing above it.

**D3 · The books, as runs.** A run begins at the bell a holding leaves zero or changes side and ends when it returns to zero or changes side. *Readings taken:*

- **Entry** is the mean price of what was added, weighted by size — from the page's marks for S-1, from the fills for the desks. A fill that crosses zero is split at zero.
- **Exit, by sizes** (the lead's ruling on checker finding m8): the size-weighted mean of *everything* taken off, not the last close alone; the move is mean exit against mean entry, BY PRICE, BEFORE COSTS. The close alone is kept in the data as `exit_last`.
- **How it ended**, the first that holds of: YOUR STOP FIRED · FLATTENED BY HAND · THE BRAKE · YOUR WALL · YOUR DIAL · NO NEW TRADES · THE KEEL · THE RULE'S OWN EXIT. YOUR WALL is said only where the twin still held the run's side and the wall forbade it. NO NEW TRADES means the rule turned and the pause cut the turn to a close.
- **R14:** a holding that is DUST counts as held until it is zero; the row says DUST. **R15:** a probe's own buy-and-sell is no run; L-T's holding found at its opening has no entry ("held before the book opened"). A run with any part unpriced has no entry and no move.
- A close between bells takes the bell last closed; a run opened at a bell and flattened two hours later has lasted 0 bells.
- Two closings no word fits — a trade the desk did not send, a target too small for an order — read THE RULE'S OWN EXIT with a plain line beside it saying which. Whether a ninth word is wanted is open.

**D4 · The setups.** The six rules on two shelves, the books each feeds, what each does now by coin from the twin's last page, where a call arms the range shelf. *Reading:* the operator's page held no short words for the six rules, so they were written new (`window/SETUPS_WORDS.json`): a draft the operator may correct.

**D5 · The paper books and volatility**, row for row as the board has them.

**D6 · Your hand.** One row for each order and call since stage 1 began. *Readings (R16 and the builders'):*

- A stop: the journal's own lines and its OUTCOME. A call: the score's stored words from `status/CALLS.md`.
- Halt, flatten, aside, a dial, a wall, a change of book: the engine's own HAND figure summed over the whole UTC days the order stood, marked BY WHOLE DAYS. "Stood" is the helm's own reading of what is in force.
- JOINT: another such order stood at any moment of that day — or a fired stop's seven-day wall touched it. The figure is the two together, never split. TOO SHORT: no whole day.
- An order that changes nothing (`risk 1`, a wall of none, book T-1) bears no figure and makes no day JOINT.
- The sum is the ledger's own sum of HAND, not the sum of the rows (a JOINT day stands in more than one row). A day the ledger has no row for yet is counted nowhere, and the row says how many wait.

## 6 · The window

**What runs.** `window/serve.py`, on the engine's interpreter and the standard library alone, listening on `127.0.0.1`, port 8737. `bin/naiad window` starts it and opens the page — only once this start holds its port. `window install` and `remove` put and take a login agent, read back first, the operator's `yes`, refused without a terminal. There is one window; a second says where the first is. It holds none of the promotion tool's locks, so it never holds up a run or a promotion. It asks git every 20 seconds whether the code changed: after a promotion in scratch it ended by itself in 3 seconds, saying why.

**Its walls.** It answers only the loopback and only under its own name: every other host name is refused. A write needs the token of this start, from the page it served, as JSON, from its own origin. No answer carries a header that opens it to another origin. It writes two files of its own — its state and the mark that it was looked at — and its lock. It imports nothing of the helm's door, the desk or the hand; the one program it starts is git. A state file that holds nonsense is set aside whole and the window opens with nothing chosen. A kept hand-off is believed only if the command, made again from its own parts, is that text to the letter. A practice copy never takes the service's port and wears a PRACTICE chip.

**The hand-off.** Every control that would change the engine shows the command's exact text, one plain line, when it acts — `AT ONCE`, `YES, THEN THE NEXT BELL`, `YES, THEN AT ONCE`, or `AS THE TERMINAL DECIDES` — and a button that copies it. The page builds no command itself; the server makes each, and each of the texts offered was taken by the helm's own parser. `RECORDED AS <id>` is said only for a line of that verb and those arguments typed *after* the hand-off (R17) — never for an older equal line, never for a line the engine wrote itself. A stop past the page's price is offered with a warning of that price's age, not refused: the door decides at the price of the moment. `arm`, `probe`, `release`, `rehearsal` and the keel's seal have no button. A note is tied to the line RECORDED names; the journal's export is made on request for a Buenos Aires month and written nowhere.

**My read.** One list: a row for the whole market, one for each asset added. Trend puts first TRIGGERED, COILING, RIDING, TIDE TURNED; Range puts first RANGE EDGE and SWEPT; Neutral any of the six; the rest fold under one counting line. The side hides and counts. An asset's row overrules the market's. A census coin's row offers the paper call's command; one of the five carries the engine's wall beside it, apart; any other market's row says it steers the scanner only. **The row moves no position.**

**Three schemes, and the pictures.** Every colour comes from one table of roles, equal value for value to the reference's `PALETTE.json`; no colour is written elsewhere. Every pair of words and ground holds 4.5 to 1 or better (lowest 5.95). The switch changes the scheme without loading the page again; before a choice it is Paper and ink. Twelve pictures, 1360 wide, are in `research_outputs/window1/pictures/`, named `<scheme>_<tab>.png` — `paper-and-ink_`, `sietch-dusk_` and `neon-tokyo_`, each with `scanner`, `setups`, `open-trades` and `recently-closed`. **Every picture is drawn from a scratch home holding an invented world with round figures** (BTC at 100000, ETH at 4000, markets named STKA to STKE). Against the reference the top bar sits to the pixel; the page carries one strip more under it (the book's and the scheme's switches, about 61 px), and with that taken off no block stands more than 4 px away.

**The face.** Cabin, fetched once from the folder `ofl/cabin` of `github.com/google/fonts` and kept in `window/site/fonts/`, unmodified, renamed on disk only, under the SIL Open Font License 1.1:

    a16576e6cec01cf994c46838ed1c17ffdb62cf6da8430edfbcb011f57dd62457  Cabin.ttf
    f033cc4391bdcbb674169c997e3cafbf3417b1fd790a1d9bd31eafa0ca8afea4  Cabin-Italic.ttf
    965bf33673aec648a3b399185639e502b58e52693d004fc03f6bbdf21b1a0094  OFL.txt

No fallback was needed. The page loads nothing from outside.

**The chart table's default (R21).** `window/CHARTS.json` points a row's chart link at `https://app.hyperliquid.xyz/trade/{market}`. **This is the builder's reading and is unverified**: no page of the venue's documentation writes the address of a perp market's page. The operator checks one coin and one stock by eye and corrects the table if a link opens the wrong page.

## 7 · What the window cannot do, and what could not be tried

**It cannot:** send, record or type an order; file a call; start a run; read a key or a keychain item; arm, probe, release, switch the rehearsal or seal the keel; move a position through My read, a pin, a note or a colour; answer another machine.

**Its one weakness, not closed (checker finding J2-2):** on this Mac it cannot tell who asks. Any program running here, and any other account of this Mac, can read what the window shows and change its list — pins, My read, notes, waiting hand-offs. None of that reaches an order: nothing moves until the operator presses Enter in Terminal on a text they have read. The operator's page says: READ THE COMMAND BEFORE ENTER.

**Not tried — no browser with a window, or no operator:**

- **Safari was never tried.** Every browser leg ran in Chrome without a window. Firefox neither.
- **The Dock was never tried.** The two browsers' commands were read from their own files on this Mac (R24); which menu each stands in was not read. Nobody clicked.
- **`launchctl` was never run.** The agent's file is shown equal to the text the operator's page prints; macOS loading it, and restarting the window after it ends, were not shown. `window install` and `remove` ran in a practice copy only.
- **The real clipboard** was not exercised: a stand-in inside the page. **The real Terminal**: commands were typed at a pretended one.
- **The journal's save** was clicked in Chrome only. **Keyboard-alone use** was checked by construction, not by a person.
- **Chart links were not clicked**: they leave the Mac.
- No picture of the Daily lens, of L-0 or L-T in each scheme, or of a pause in force. Hover and focus colours, and widths other than 1360, were not measured. Pixels of pictures are not read for figures.
- A window bound to every address was not made, even to show it caught; no connection was tried from another machine.

**Not tried — the real venue:**

- **The scanner's code has never asked the real venue.** Every request went to a pretended venue on this Mac. Its answer for an unknown coin, its real pace for a 5,000-bar history, and whether it serves absent days or flat days are readings.
- The mainnet's answer to a whole close under the minimum; any answer of the test network (F-E4-11's three public reads were switched off).
- The hand's own refusal of a remnant's close; a refused `flatten` on L-T (L-0 only).

**Not covered elsewhere:** the on/off/hanging/failing variants of F-W1-2 ran 12 bells each, not 300; no fixture ran the window beside the 300 bells; the probe's own orders are not in the 300 bells; THE KEEL and THE BRAKE never end a run in F-W1-9's fortnight; the tape-store leg is four bells.

## 8 · The stages and I37

**Stage 1 and stage 2 print the lines they printed at the gate**: shown on the new code against the gate's own code, character for character (F-W1-1). Stage 1 is untouched. Stage 2 learns two things: NO NEW TRADES is a cause for its third line, and a remnant's refused close is "spoken for" by its own alert. On a scripted test-network record holding remnants, stage 2's fifth line reads HOLDS on the new code, where ENGINE-5's code reads FAILS: a `flatten` now ends flat.

**F-W1-2 — nothing typed, nothing changed.** 300 bells, 469 events, both desk books, stops, dials, T-3, the stop line, the backup, 70 orders of every verb ENGINE-5 knew and no `aside`, on the gate's code and the new: **40 record files byte-identical** — 35 chained files with their heads, the order log and the hand's wire log among them, the alerts page and the keel — nothing allowed for, nothing blanked. The same over 12 bells with the scanner, the window's page and the window itself on, off, hanging to their cuts, failing, and fed nonsense.

**The script was changed, not the count.** ENGINE-5's own schedule, counted on the gate's code, held 58 moments of dust at a zero target and 6 stops typed for a coin held as dust — cases I37 sets apart. Three changes, each printed by the fixture: (a) both desk books open with 50,000 play dollars instead of 1,000, so holdings are no longer near the minimum — counts 0 and 0; (b) two stops moved from after bell 85, where the arming had lapsed, to after bell 94, re-armed; (c) one `probe testnet` line added so every verb is on the log.

**F-W1-18 — stateless and same twice.** 300 bells, 475 events, the pause typed six times, lapsed twice, replaced, resumed twice: one process, and a new process before every event — the same 40 files; a third home reran to the same digest. It keeps the 1,000-dollar books, so it does meet remnants (7 closes) and capital-line stops (4).

**The allowed differences, each shown:** the board's new lines (none where nothing was typed: 262 of 262 lines the same); the two new pages; the watch's own line, which says `scanner ok` on runs that started it. Outside I37's case and by design: the board's dust sentence, reworded wherever dust exists; a stop line for a coin held apart; a `resume` for the pause alone, which bears one key more.

**The one exception the operator must know.** I37 holds only while no desk book holds less than the venue's minimum at a moment its target is zero. At the gate, the board already named a holding of that kind on a desk book's last page. So after promotion, **at the first bell at which that holding's target is zero, the desk sends one reduce-only order that closes the whole of it.** That is a change of that book's real record at that bell — wanted by A2(d), and stated here so that it is no surprise.

## 9 · The operator's errands, in order

1. **The stop probe once more, on the new code.** Free one coin on L-T as before, then type `~/NaiadEngine/bin/naiad probe testnet stop` and answer its question. Expect its ten answers and, at the end, ENDED FLAT WITH NOTHING RESTING. It blocks nothing (and the board does not ask for it: section 1c).
2. **The `flatten` and `resume` stage 2 asks for, inside its week.** `~/NaiadEngine/bin/naiad flatten`, read the read-back, answer `yes`; after the books are flat, `~/NaiadEngine/bin/naiad resume` and `yes`. A `flatten` now closes a remnant under the venue's minimum too: expect the books to END FLAT, or a coin named DUST with the venue's cause if it refuses.
3. **Open the window.** `~/NaiadEngine/bin/naiad window`. Expect a line naming `http://127.0.0.1:8737/` and the browser opening on it; four tabs: Scanner, Setups, Open trades, Recently closed. Stop it with Ctrl-C in that Terminal. In the first hours the Scanner says how many rows still wait to be read.
4. **Try the three schemes** — the buttons Paper and ink, Sietch Dusk, Neon Tokyo at the top right. The choice survives a restart.
5. **Correct the sector table.** Edit `~/NaiadEngine/window/SECTORS.json` in a text editor; the scanner reads it at its next run. Check one coin's and one stock's chart link; if a link opens the wrong page, correct `~/NaiadEngine/window/CHARTS.json`.
6. **Pin a market** — the pin button at the left of a Scanner row (twenty at most). It shows as pinned at once, marked as waiting for the scanner's next run.
7. **One hand-off, from button to RECORDED.** For example press No new trades, read the plain line, press Show the command, paste it into Terminal, read it, press Enter (`~/NaiadEngine/bin/naiad aside` is recorded at once and prints its read-back). The page then says RECORDED with the order's number. To end that pause: `~/NaiadEngine/bin/naiad resume` and `yes`.
8. **If the window should always be there:** `~/NaiadEngine/bin/naiad window install`, answer `yes`; then keep it in the Dock by the browser's own command (Safari: Add to Dock…; Chrome: Install page as app… — read from the browsers' files, never tried). `~/NaiadEngine/bin/naiad window remove` takes the agent out.

The operator's page tells each step in full: `~/NaiadEngine/docs/OPERATOR.md`, "The window, step by step" and "`aside` — no new trades: the third pause".

## 10 · Fixtures

A green leg holds; a red leg is a deliberate break that must be seen to fail. **The one pass on committed code `d1b1b80`: 22 of 22 GREEN** — every fixture below GREEN in it (F-W1-1 4,752 s, F-W1-2 1,916 s, F-W1-18 2,203 s, the rest under six minutes each; F-W1-7, run alone in the pass, GREEN).

| # | what it holds | red legs shown | by name before the pass | result |
|---|---|---|---|---|
| 1 | The ruler; the gate's 49 record files; the service against the gate's listing; both stages' lines; seal, sizing, lock; both interpreters; the engine's tape store with the scanner on and off; the old suites | a ruler byte; 28 single files bent; a stage count; a GREEN turned RED; the scanner's store laid over the engine's | GREEN | |
| 2 | 300 bells, the gate's code and the new: 40 files the same; add-ons on, off, hanging, failing, nonsense | one key added to a book's page | GREEN | |
| 3 | The pause at the door, in S-1, L-0, L-T by hand, under the real watch; lapse, alerts, resume, the brake | a pause that only blocks entries from flat (three books); one that never lapses; a pause-only resume that lifts a brake | GREEN | |
| 4 | Unknown lines move nothing; no number twice; older code run on the same log | the old reader; the old count | GREEN | |
| 5 | States equal the rules: ten coins, 200 bells, both lenses; COILING by hand | a rule's copy with one sign turned (Sweep, Break, COILING) | GREEN | |
| 6 | Floor, weekly reading, pins, 80 rows, slices, throttle, stores | floor by the mean; the 21st pin followed; the cap raised; deaf to a refusal; the old median; a stale lens unsaid; a swallowed cut | GREEN | |
| 7 | Each add-on hanging, failing, killed, cut short; hostile pins: the record the same, one alert | the shadow waiting on the scanner; a failed page booked; an alert every run; a page written in place | GREEN — and RED once of four runs, not reproduced (section 11) | |
| 8 | Mids only while looked at; a pin's alert once; six: five and a line | asking though nobody looked; an unpinned alert; no cap | GREEN | |
| 9 | Every figure of D1–D5 by hand from a scripted fortnight; kills at five points | a plain mean for the entry; the close alone for the exit; a wall blamed for the rule's exit | GREEN | |
| 10 | Each kind of row; JOINT; TOO SHORT; the sum | never JOINT; touched days counted; a figure split; the sum from the rows | GREEN | |
| 11 | 2,666 requests, 238 controls clicked: no record moves; keychain tool gone; network cut | a route to the helm is found by the search, and refused at the door | GREEN | |
| 12 | Loopback only; other hosts, origins, tokens refused; one window | each wall taken down in a copy (seven) | GREEN | |
| 13 | 30 commands typed as offered; the plain line against the door; RECORDED | a page that always says AT ONCE; a matcher blind to time; a planted command served | GREEN | |
| 14 | The lens against a table written by hand; own row; survives nonsense | Trend forgets COILING; Shorts keeps a low edge; a stale row put first | GREEN | |
| 15 | The table; 4.5 to 1; the switch; twelve pictures; places | one colour planted four ways; a value a step off | GREEN | |
| 16 | A month's export, 55 lines by hand; written nowhere | months by UTC; a server that keeps a copy | GREEN | |
| 17 | No hold-up of a run or promotion; ends within a minute; the agent's text is the page's | a piped `yes` installs; the window counted as a run: HALT | GREEN | |
| 18 | 300 bells with the pause: one process or a new one each event | a memory of the pause; the Mac's clock on a page | GREEN | |
| 19 | ENGINE-4's two searches over new code, pages, state, pictures | an address planted in a page and in code; pages under a tree like `~/Naiad` | GREEN | |
| 20 | Eleven commands typed; screens match the operator's page; the rollback | two words of a read-back changed; RECORDED on no ground; a revert alone | GREEN | |
| 21 | A remnant closed by one order of its size, four ways, both books; stage 2's fifth line; once a bell | the old skip; twice the size; not reduce-only; a desk that forgets it asked | GREEN | |
| 22 | The capital line for dust, frozen, not armed; all reached: ENGINE-5's bytes | the line dropped for one book; written though all are reached | GREEN | |

### The older suites on the new code

Run inside F-W1-1 at every depth, each suite read from its own printout. A failing leg not matched to a reason below turns F-W1-1 RED. No request went to any test network.

| fixture | outcome | reason |
|---|---|---|
| F-E5-3…14, 16, 19 | GREEN as they were | — |
| F-E5-1 | superseded by F-W1-1 | its gate is ENGINE-5's; F-E4-11's live reads are off; the Finder's `.DS_Store` (below) |
| F-E5-2 | superseded by F-W1-2, F-W1-21 | A2(d): on its 1,000-dollar books a remnant at a zero target is now closed — the two logs part at exactly that order |
| F-E5-15 | superseded by F-W1-19 | the window's own addresses (loopback, chart link, licence) are not in ENGINE-4's table |
| F-E5-17 | superseded by F-W1-17, F-W1-7 | the promotion tool refuses any transcript "not of WINDOW-1's" |
| F-E5-18 | superseded by F-W1-20 | the operator's page changed in sections it held to the gate |
| F-E4-1, 16 | superseded | as ENGINE-5 named them |
| F-E4-12 | superseded | the `.DS_Store`; its package rebuild stays skipped |
| F-E4-13 | superseded by F-W1-19, F-W1-12 | 127.0.0.1 now also stands in `window/` |
| F-E4-2, 10, 11, 14, 17 | mended, GREEN | as ENGINE-5 mended them; F-E4-11 now offline |
| F-E3-1, 14, 19 | superseded | as ENGINE-4 named them |
| F-E3-3 | superseded by F-W1-21 | its dust legs ask that a remnant stay beside a twin that wants nothing |
| F-E3-17 | superseded | one red leg's own stand-in does not take the window's state |
| F-E3-18 | superseded | ENGINE-3's blind audit (section 11) |

## 11 · The checkers' findings, and every reading

Four readers, blind to the builders' notes, read and ran the code. Rank is the checker's own.

| id | rank | finding | outcome |
|---|---|---|---|
| J1-F1 | MAJOR | a `resume` for the pause alone lifted a desk book's own brake, unsaid | FIXED: the brake stays; a `Brake:` line (F-W1-3) |
| J1-F2 | MAJOR | after a fired stop a refused remnant was asked for at every run | FIXED: once a bell, whatever the cause (F-W1-21) |
| J1-F3–F5 | MINOR | the same after a rate limit, a `flatten`, a kill | FIXED (F-W1-21) |
| J1-F6 | MINOR | a probe typed under the pause still opens | NOT FIXED: the probe is the operator's own act, and the hand's files are frozen; said on the operator's page |
| J1-F7 | MINOR | a line with no id could stop a bell | FIXED (F-W1-7) |
| J2-1 | CRITICAL | a doctored state file could put a false command on the page | FIXED: a hand-off is made again before it is believed (F-W1-13) |
| J2-2 | MAJOR | any program or other account on this Mac can read the window and change its list | NOT FIXED: the loopback carries no identity. It reaches no order. Said in section 7 and on the operator's page |
| J2-3 | MINOR | a practice window could sit at the service's address, unmarked | FIXED: its own port, a chip (F-W1-12). The command's text stays the service's, with a warning over it — E5 fixes the text |
| J2-4 | MINOR | the browser opened whatever held the port | FIXED IN PART (F-W1-17). Under the agent a taken port is said only in `status/window.log`: the window may raise no alert |
| J2-5, J4-3 | MINOR | `window remove` could take the timer's agent | FIXED (F-W1-20) |
| J2-6 | MINOR | the window's log never trimmed | FIXED (F-W1-17) |
| J2-7 | MINOR | git silent at the start; mixed code; a stale page | FIXED (F-W1-12). An uncommitted change is not seen, by design |
| J2-8, J2-9 | MINOR | one NaN blinded the page; git asked by PATH | FIXED (F-W1-12) |
| J3-M1 | MAJOR | RECORDED said for a disarm the engine wrote | FIXED (F-W1-13) |
| J3-M2 | MAJOR | an earlier bell's state shown as this bell's, first | FIXED: `stale` (F-W1-6, F-W1-14) |
| J3-M3 | MAJOR | a true stop refused on an old price | FIXED: offered with a warning (F-W1-13) |
| J3-M4 | MAJOR | the median was of the last 30 rows served | FIXED: calendar days (F-W1-6). Left: a stock never weighed before, quiet for 15 days, is read as born at its first trade |
| J3-M5 | MAJOR | a rule's exit blamed on YOUR WALL | FIXED (F-W1-9) |
| J3-m1–m7, m9–m11 | MINOR | words of the hand-off, Your hand, the journal; the daily lens's missing day | FIXED (F-W1-10, 13, 16, 6) |
| J3-m8 | MINOR | a run's move misread | RULED: exit by sizes (section 5; F-W1-9) |
| J4-1 | MAJOR | the rollback stopped half-way on a hand-corrected table | FIXED: copy aside, checkout, revert; `window remove` first (F-W1-20) |
| J4-2 | MINOR | the add-ons could hold a run across a mark | FIXED: neither starts too near one (F-W1-7) |
| J4-4, 5, 7 | MINOR | a backup failed on an unreadable state; a swallowed cut; the twin's status page rewritten | FIXED (F-W1-7, F-W1-6) |
| J4-6 | MINOR | a pin's alert lies uncommitted until the next run | NOT FIXED: a scanner that made the watch commit would be a path from an add-on to the record |

### Not fixed, said plainly

- **S-1, a race of seconds, paper only:** a pause-only `resume` typed between a bell and the watch's page for it could lift an S-1 brake-halt that page then writes. Two fixture legs pin the present reading.
- **The board's sentence** "`resume` ends its BRAKE-HALT as it ends S-1's" is left as it is; it is untrue only of a resume for the pause alone.
- **A known `aside` line lacking its id** would still raise; no helm ever wrote one.
- **F-W1-7 was RED once in four runs** before the pass, on identical code, with other fixtures running beside it. Cause not established. **F-W1-9 cannot run twice at once**: two runs share keychain items and break each other, and the fixture does not say so.
- A pin just *removed* still shows until the scanner's next run. With hidden rows shown, the scanner's table scrolls sideways. `resume`'s help line still names three things it ends, not four.
- A venue table answered as valid JSON but not a list would empty the stock list for a week. Tapes of markets that left the list stay in the store.
- The fault switch that shortens every add-on's cut also shortens the desks': not safe in service (it is refused there).
- A malformed `probe` line would raise inside the probe. A verb-less line bearing an early time disarms L-T: ENGINE-4's guard failing safe.
- **Slips, owned:** one builder ran a read-only `git status` on the engine in service, and two checkers ran it in the copy, where the laws said never — it changes no tracked file. Two builders ran `security` once with no argument (a third typed it and was refused): nothing was read, made or printed.

### Readings taken where the contract was silent

*The lead's, R1–R24.* **R1** an unknown line is skipped everywhere; the next number is above every number held. **R2** the pause is never a fourth mode; `resume` ends what was typed before it. **R3** S-1: the engine's own shrink-only function, after the keel and stop walls. **R4** the desks: the same function; a held-back coin gets no order. **R5** the close under the minimum: reduce-only, target zero, the whole; one try. **R6** the capital line. **R7** TOO YOUNG at 600 bars; no Tide to 1,300. **R8** TIDE TURNED: from zero counts, to zero does not. **R9** SWEPT with both signs: the longest look-back. **R10** the chop meter needs 55 bars. **R11** COILING exactly. **R12** the window's page is quiet on the watch's line. **R13** the window is no run of the engine. **R14** dust counts as held. **R15** how a run ended; probes; L-T's opening. **R16** score words from the stored page. **R17** RECORDED: the first equal line typed after. **R18** a scratch scanner asks nobody unless pointed at a pretended venue. **R19** what a stock is. **R20** under 30 days: weighed over what it has. **R21** the chart default, unverified. **R22** "the keychain is not touched" means no item more or less afterwards; fixtures make and remove `naiad.fixture.*` items by the old helpers. **R23** the first weekly reading at once; pin alerts on the 4-hour lens. **R24** the Dock: read from the browsers' files, not tried.

*The pause and the desk.* A resume "after" a pause is after it in the log. Unknown verbs: one board line and one alert a distinct verb; the board's line stands while the line does, the alert speaks once a day. "Target zero" is exactly zero. Under HALT a remnant is due but nothing is sent. Once a bell is per coin, whatever the cause. A run killed before its close went out waits for the next bell.

*The door.* A book "holds the coin and gets no stop" where it holds it apart, or is L-T whole and not armed. A lift gets no capital line. The board reads the cause from the page now, so older lines get it too.

*The scanner (TAPES a–m).* Stocks and listing as R19; the young as R20; a pin must be on the table as last read; UNCALIBRATED on every non-census row; an alert is a change from the last judged lead, a first judgement raises none; census daily bars are read from the venue, not resampled; a lens is never judged on a bar not served; whole history is 5,000 bars; a non-stock's sector is Crypto or Other; prices older than 20 minutes are dropped; in scratch the venue needs two switches. FXSCAN: how a market's birth is told inside 45 days; one fill rule for both lenses.

*The lists (D1–D10).* The committed-code check watches the window's programs and site, not its three tables; both add-ons run after the run's commit and backup; the heartbeat leaves out their seconds; two off switches, scratch only; a module that fails to load is said and its fixtures RED; F-E4-11 offline; **the `.DS_Store` the Finder left in each interpreter's folder on the morning of the build is counted and said, not compared** — no package file is gone, new or changed; the watch counts an unvouched silence as a request.

*The window.* A pin is taken by shape and judged by the scanner. The agent's file carries a 30-second throttle. A first RECORDED is written to the window's state on a read. Of two equal hand-offs the earlier takes the first line. A `call ALL` is the lines of one typing. The journal's month is Buenos Aires's. A TOO YOUNG row is hidden by Longs and Shorts. States are drawn in capitals. No motion at all.

*F-W1-1.* **One stray commit:** Part A's commit added three docstring lines to `desk/sizing.py`, a file held to the gate's bytes. They were taken out; the history leg names that one commit by file and bytes and admits no other. **ENGINE-3's audit:** on the new code its two blind audits no longer rerun to their digests — only the four rows of the small account and that account's own block move, no row's word changes; the files on record in `~/Naiad` were not touched.


**Found at and after the promotion, not fixed:** the operator's page says the board will ask for the stop probe again; the board as promoted does not (section 1c). The operator's page names three scanner marks; the scanner can show five (TAPE GAPS and NOT WEIGHED YET were added in the last wave). Both were seen after the pass began; mending the page then would have promoted code the pass did not run on. The lead's own slips: twice a script of this session printed private figures of the real records into its own tool output (desk targets at the gate; the stop probe's levels after the promotion); neither reached a file, a commit or this document.

## 12 · File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/queue/2026-12-30_WINDOW1_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | about 63,000 B |
| `exchange/reports/BUILD_<run date>_WINDOW1.md` | yes | yes | by publish() | by publish() | git + remote | under 64,000 B |
| `exchange/status/LEDGER_APOLLO.md` (STATUS appended) | yes | yes | by publish() | by publish() | git + remote | about 188,000 B before · **FLAGGED** (over the trip-wire before this session) |
| `research_outputs/window1/{PROGRESS.json, RULINGS_2026-12-30.md, FIXTURES_WINDOW1.txt}` | yes | yes | one commit before publish | with this publish | git + remote | n/a |
| `research_outputs/window1/look/**` (the reference: twelve pages, `PALETTE.json`, README, `SHA256SUMS`; sample data only) | yes | yes | the same commit | with this publish | git + remote | n/a |
| `research_outputs/window1/pictures/**` (twelve png, scratch homes, invented figures) | yes | yes | the same commit | with this publish | git + remote | n/a |
| `research_outputs/window1/{SERVICE_AT_GATE.sha256, STAGES_AT_GATE.sha256, VENV_NAIAD_AT_GATE.sha256, VENV_NAIAD_HAND_AT_GATE.sha256}` — **beyond the manifest**: listings taken at the gate so that "unchanged" can be shown (inputs of F-W1-1); digests and file names, no figure | yes | yes | the same commit | with this publish | git + remote | n/a, about 840,000 B |
| `_reviewer_box/engine_mirror/f0dd903/` and the promoted commit's | yes · `e29271a/` made after promotion (254 files, code only) | no — git-ignored | never | never | copied from `~/NaiadEngine` | n/a |
| `~/NaiadEngine/` code, by promotion: new `scanner/`, `window/`; changed `helm/`, `shadow/`, `desk/`, `clock/`, `stops/`, `pretend/`, `standin/`, `backup/`, `twin/`, `bin/`, `tests/`, `docs/OPERATOR.md`, `.gitignore` | yes: in service at `e29271a` | its own repository | yes: in service at `e29271a` | never — no remote, by contract | local git + the daily set | n/a |
| `~/NaiadEngine/` `status/SCANNER.json`, `status/WINDOW.json`; `window/STATE.json` and its mark | written later, by the engine's runs; by the window once started | no — git-ignored; no record | never | never | rebuilt by any run; the state in the second copy's set | n/a |
| `~/NaiadEngine.build/` | no — removed after promotion by its full path; kept and named if Part K does not run | — | its commits reach `~/NaiadEngine` by promotion | — | — | — |
| `~/NaiadEngine.backups/` the restore point of K0 | yes: before-WINDOW1_ccd50e7.bundle, sha256 04d5bf5b…a999 | no | no | no | itself | n/a |
| `~/.cache/naiad/scanner_tape/` | not yet — made by the engine's own runs after promotion; in scratch during the build | no | no | no | read again from the venue | n/a |
| `~/venvs/naiad/` and `~/venvs/naiad-hand/` | yes, unchanged against the gate's lists (one `.DS_Store` each, the Finder's, set aside) | no | no | no | — | n/a |
| keychain items `naiad.fixture.*` | made and removed by the fixtures, each removal a leg | — | — | — | — | — |
| scratch folders | removed, each by its full path | — | — | — | — | — |

## 13 · STATUS

```
=== STATUS_APOLLO — 2026-12-30 — WINDOW-1 · THE WINDOW AND ITS SCANNER ===
NOW: the engine has a window (a page on this Mac alone, four tabs, three schemes), a scanner of 25 coins plus liquid stocks plus pins, and a third pause `aside` (NO NEW TRADES); in service at e29271a since 2026-12-31T03:00Z; the test-network book is ARMED, as found; no window started, no agent installed, no order typed.
LAST EVENT: WINDOW-1 built aside from f0dd903, the build's commit d1b1b80; promoted to ~/NaiadEngine at e29271a (from ccd50e7) at 03:00Z on 2026-12-31; exchange/reports/BUILD_2026-12-30_WINDOW1.md; published by publish().
FACTS (max 6):
  [CONFIRMED] fixtures: 22 of 22 GREEN in one pass on committed code d1b1b80; 898 green legs, 201 red legs seen to fail.
  [CONFIRMED] I37: 300 bells on the gate's code and the new code give 40 record files byte for byte the same; the add-ons on, off, hanging, failing change no record.
  [CONFIRMED] what is held can be closed: a remnant under the minimum at a zero target is closed by one reduce-only order of its whole size; a refusal is asked once a bell, in every path.
  [CONFIRMED] four blind checkers: 1 CRITICAL (a hostile state file could put any text on the clipboard) and 9 MAJOR, fixed with guarding legs but for one MAJOR left open; the open list is in section 11.
  [CONFIRMED] NOT FIXED: any program or other account on this Mac can read the window and change its list; it reaches no order.
  [CONFIRMED] restore point before-WINDOW1_ccd50e7.bundle (sha256 04d5bf5b…a999); verify ALL INTACT; the timer's next three runs `scanner ok`; both interpreters unchanged; the build copy removed.
PENDING: the operator's errands (section 9): the stop probe once more; the flatten and resume of stage 2; open the window, the four tabs, the three schemes; correct the sector table and check the chart links; pin a market; one hand-off to RECORDED; then window install and the Dock. Rulings wanted: a secret for the window against other accounts; the board's test of "the code" for the stop probe; the operator's page on the two new marks.
NEXT: a rollback is safe only while no aside line stands on the order log; window remove first, corrected tables set aside, then git revert ccd50e7..e29271a.
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
