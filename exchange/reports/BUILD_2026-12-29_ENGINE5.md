# BUILD · ENGINE-5 · THE STOP BY HAND — 2026-12-29

Contract `exchange/queue/2026-12-29_ENGINE5_APOLLO.md`, sha256 `925b1957987c1145b930609e7b8bb68985e0050d7314240fea0aec3b34d18e54`.
Gate G0 `c2a46ac` (ENGINE-4's code in service when this session cloned it); the build's last commit in the copy `3806d13`, in service as `d1ffdda` (the same code, brought level with the timer's records by the promotion tool).
Paper, the pretend exchange and the venue's TEST NETWORK only: no money, no mainnet.

## 1 · The answers, and what the operator must know first

| question | answer |
|---|---|
| Fixtures | **19 of 19 GREEN** in one pass on committed code `3806d13`: 820 green legs, 112 red legs each seen to fail (a first pass on `04c2d69` ended 18 of 19: section 11) |
| In service? | **IN SERVICE `d1ffdda`** — promoted by `bin/promote` on 2026-12-30 at 05:39:57Z, away from a bell: 34 chained record, head and keel files byte for byte across the swap, the order log with them; `verify` ALL INTACT (ADD-ONS: 10 of 10 chains intact; T-3's lock holds). The timer's next three runs: `T-3 ok`, `nothing due`, `nothing due`. No stop was typed |
| The stop | **STOP BUILT** — `stop <COIN>` with a price, a distance in ATR or `none`: on paper (S-1), watched by the desk (L-0), resting at the venue's test network (L-T) |
| Does the stop sign? | **STOP SIGNS** — the keyless proof HOLDS. The test network answered a stop order signed with a throwaway key: `{"status":"err","response":"User or API Wallet 0x5499731CB8dE1409fbD0e463A732E2DacC2bdeaB does not exist."}` — that address is the throwaway key's own (section 4) |
| Arming, as found | **ARMED** — found armed at the gate; this session typed no arm and no disarm |
| Push | by `publish()`, after this document is written: the result is on screen |
| Restore point | `~/NaiadEngine.backups/before-ENGINE5_78c40dc.bundle` — 1,795,954 bytes, verified by `git bundle verify`, sha256 `d037a1c1fc18790a9ee494f581abc06588422fee556597ffdca43f89323c788d` |

Before the rest, the operator should know:

**(a) THE TEST-NETWORK BOOK HAS TICKED UNDER THE TIMER.** At the gate, stage 2 said its window had not begun: that book had not ticked at a bell since it was armed (it was armed after the 20:00Z bell of 2026-12-29). Its first bell under the timer, with the key, was 2026-12-30T00:00Z. The watch's line said the shadow was ON TIME and "test-network desk ok"; the book's pages for that bell were an INTENT and a CLOSE with books equal and nothing frozen. The only alert was the daily notice that ZEC has NO MARKET on the test network. The bell of 04:00Z did the same: ON TIME, "test-network desk ok", an INTENT and a CLOSE with books equal, nothing frozen. The rehearsal desk's pages read the same at both bells. No tick failed or was cut since the gate, so no alert's sentence stands here.
Which code: the bells of 2026-12-30 00:00Z and 04:00Z ran on the gate's code `c2a46ac`; bells after the promotion run on the new code (promoted 2026-12-30T05:39:57Z; the first bell on it is 08:00Z). With no stop typed the new code writes the same bytes (I37, shown over 300 bells), so stage 2's window is not broken by the promotion.

**(b) The stop moves by place-then-cancel.** The desk places the new stop, sees it on the venue's list, then cancels the old one and sees it gone. The venue's own modify action is NOT used: by its page a modify cannot make a trigger order unless a flag (`always_place`) is true, and then the venue places the new order "regardless of whether the cancel succeeded" — two stops. The pinned library never writes that flag. So the "three ways" of C6(iv) are two, the hand signs no moving action, and the keyless proof is of one kind.

**(c) STOP PROBE: NOT YET RUN.** Until the stop probe has run to its end on the code in service, every stop's read-back and the board say so. It blocks nothing. Until then the venue's own sentence for refusing a second stop is unknown. An unknown refusal during a move leaves the OLD stop standing: the move fails and says so (alert "THE OLD STOP STANDS"). Once the probe shows the sentence, a builder must write it into the hand's table; only then can the second way (cancel first, place at once) be taken on the real test network.

**(d) ROLLBACK.** Before any revert, lift every stop: `~/NaiadEngine/bin/naiad stop <COIN> none` for each coin the block YOUR STOPS shows with a level. The gate's code cancels a resting stop of ours as an unknown open order (with its alert) and does not judge the stops on paper or at the desk. Then: `git -C ~/NaiadEngine revert --no-edit 78c40dc..d1ffdda` — never `git reset`. A dial for one coin is not read by the gate's code: it is dropped, and never read as the general dial (run in scratch).

**(e) A line that does not reach a book leaves that book's earlier stop where it was.** Where the coin is FROZEN or DUST in a book, a newer line neither moves nor ends that book's stop: it stands at its OLD level, and the screen says so. After `release`, type the level again.

**(f) A `bias` ends a STOP WALL only if typed after the page that booked the firing.** A `bias` typed before any run has found the firing names no wall and ends none: type it again once the board shows the wall.

Also: L-0's stop is watched only while the Mac is awake. No answer of the real venue to a resting stop has been seen yet: until the stop probe, each one here is the pages', the library's or the stand-in's.

## 2 · What was built, part by part

| part | commit in the copy | what it is |
|---|---|---|
| 0 · Gate and copy | — | ENGINE-4 in service at `c2a46ac`, `verify` ALL INTACT, timer loaded; the board said ARMED. Cloned to `~/NaiadEngine.build`; all work and every test ran there and in scratch |
| A · Readings and repairs | `e28b6d4` | The rulings on the record (`research_outputs/engine5/RULINGS_2026-12-29.md`); the first probe's repairs (section 6) |
| B · Volatility | `907e0b8` | `stops/vol.py`: one ATR, from the frozen ruler's own true range, and the board's block VOLATILITY (section 8) |
| C · The stop · E · A dial for each coin | `c1d5fde` | The command at the helm's one door (`helm/stops.py`); its life and wall (`stops/lines.py`, `stops/life.py`); the paper judge (`stops/paper.py`); the desk's pass for L-0 and L-T (`desk/ystop.py`); the hand's new question STOP; the journal `ledger/STOPS.jsonl`; the block YOUR STOPS; alerts; `risk <COIN> x` |
| D · The stop probe | `14cd750` | `desk/probe_stop.py`: `probe testnet stop`, ten questions (section 7) |
| F · The third paper book | `5dc5650` | `t3/`: T-3's definition, sizing, unit and lock; records of its own (section 8) |
| G · The stages | `c6c81b1` | Stage 2 reads stops: listed apart, walls as causes, stop faults (section 9). Stage 1 untouched |
| Self-checks · harness | `0a8778a` · `c422125` | each builder's own check; the runner `tests/fixtures5.py` |
| J · Join, fixtures, repairs | `04c2d69` · `3806d13` | The sides joined against the real hand and the stand-in; fixtures F-E5-1…19; five blind checkers and their repairs (section 12) |
| K · Into service | `d1ffdda` (from `78c40dc`) | by `bin/promote`, only on nineteen GREEN |

Nothing under `core/`, `setups/` or `config/` was edited or added. The typed stop is YOUR STOP everywhere; the stop line S-1s is a paper measure.

## 3 · Your stop

**The command.** `~/NaiadEngine/bin/naiad stop <COIN> <level>` — typed at a terminal, read back, one line of the order log.

| form | example | meaning |
|---|---|---|
| a price | `stop BTC 48000` | the stop is that price |
| a distance | `stop BTC 2.5atr` | counted once from the price of the moment (under it for a long, over it for a short), at most `20atr`; from then on it is a price, and nothing trails |
| `none` | `stop BTC none` | the stop is lifted |

It applies to each of S-1, L-0 and L-T that holds the coin at that moment, and to no other; all must hold the same side.

**A read-back as typed in scratch** (fixture F-E5-3; three books long BTC):

```
YOUR STOP — BTC, long: a stop under the price, for the long positions that exist now. The engine keeps it as typed and never moves it.
  Level:  48000.
  Away:   4.00 % under the price of the moment (50000), which is 2.50 ATR.
  ATR:    800 — 1.60 % of the last close (the mean true range of the last 20 closed 4h bars); fortnight rank 58 % (the share of the last 517 closed bars whose own fortnight was quieter).
  Takes:  if it fires at its level, 4.00 % of the position — S-1: 1.20 % of its account; L-0: 0.80 % of its account; L-T: 0.08 % of its account — plus what a fast market takes.
  Rests:  S-1: on paper · L-0: watched by the desk, NOT PROTECTED WHILE THE MAC SLEEPS · L-T: at the venue, on the test network, at the same distance in percent from the test network's own price.
  Wall:   If it fires, that book takes no BTC for seven days — until the bell of Saturday 02 January 2027, 13:00 Buenos Aires time at the earliest — unless you type `bias BTC …` sooner.
  Record: On the record a stop 1.5, 2.5 or 4 ATR under the entry was hit on 66, 44 and 22 BREAK entries in 100, and each left that rule worse than no stop; the TIDE rule was not measured with such stops. This stop is your judgement, not the engine's.
  Probe:  STOP PROBE: NOT YET RUN
  When:   at once — no stop of yours stood for this coin, so nothing is asked; the run this command starts acts on it.
  Paper (S-1), play money (L-0) and the test network's mock dollars (L-T). It moves no real money, and the paper twin is not touched.
```

After the line the screen says `Recorded: order O… in ORDERS.jsonl.` and one line a book (section 10, errand 3). A move shows the old beside the new: `Moves:  NEARER — it takes the place of order O00003, which stands at 51500: 6.53 % and 2.99 ATR from the price, against 4.46 % and 2.04 ATR for the new one.`

**At once, or after `yes`.**

| typed | what happens |
|---|---|
| a stop where none stood; a level nearer the price | recorded at once, no question |
| a level nearer the price than half an ATR | `yes` — a stop this near is likely to be touched by noise (exactly `0.5atr` does not ask) |
| a level further from the price; `none` | `yes`, then at once |
| the level in force again | nothing to record — unless a book took the coin up since: then a new line, at once, which carries the stop there |
| a level at or beyond the price on the wrong side | refused: "that is not a stop, it is a close: `bias BTC flat` closes the coin, `flatten` closes everything" |
| no terminal; `yes` piped; a sixth coin; no book holds it; opposite sides; NO PRICE; a distance with NO ATR; any option | refused, one sentence, nothing recorded |

If the run after the line could not act, the screen says THIS RUN DID NOT ACT; where an earlier run died and left its lock, the wait is up to 15 minutes, and the screen says so.

**Its life.** One line is in force for a coin; a new one replaces the old for good. Smaller or larger, the holding keeps its stop, which covers the whole of it. It never lapses, fires in a halted book too, and survives sleep, a crash, a halt, the lapse of the arming and `disarm`.

**Its four ends**, read off each book's own pages and the order log:

| end | when |
|---|---|
| FIRED | the price reached it; a STOP WALL follows in that book |
| LIFTED | `stop <COIN> none` |
| ENDED | the holding became zero or turned by any other cause (the rule's exit, a bias, a dial, the brake, the keel, `flatten`). Never revived: the next position has none until typed |
| REPLACED | a newer line that reaches the book moves it |

**The wall.** From a firing until the first bell at or after seven times twenty-four hours later, that book's target in that coin is zero whatever the twin holds; the page names STOP WALL, its last bell and what the target would have been. Each book is walled from its own firing; the twin never knows. It ends by itself; or sooner, at the bell of a `bias <COIN or ALL> long-only`, `short-only` or `none` typed after the firing was booked — that bias asks `yes` and names each wall it ends. `bias … flat`, `risk`, `resume`, `flatten` end none. A stop lifted or ended leaves no wall. Alerts: the day before a wall ends, and when it has ended.

## 4 · Your stop at the venue

**The venue's pages as read** (2026-12-29, `hyperliquid.gitbook.io/hyperliquid-docs`, each whole): `for-developers/api/exchange-endpoint`, `…/info-endpoint`, `…/info-endpoint/perpetuals`, `…/error-responses`, `…/rate-limits-and-user-limits`, `…/nonces-and-api-wallets`, `…/notation`, `…/tick-and-lot-size`, `…/signing`, `trading/take-profit-and-stop-loss-orders-tp-sl`, `trading/order-types`, `trading/robust-price-indices`. And the official Python library, 0.24.1: its four files that matter equal the pinned library's, to the byte.

**Every difference from the reviewer's reading.** Five of the reviewer's ten statements are confirmed as written (the trigger in place of the time-in-force; its three fields; reduce-only; the cancel by name; the cancel-everything-later switch takes stops with it). The rest:

| # | the reviewer read | the pages say |
|---|---|---|
| 4 | a grouping of three kinds, one named for the position | the three words are listed (`na`, `normalTpsl`, `positionTpsl`) and never explained. No page gives a position-sized form for the API. So: grouping `na`, with the size the hand reads |
| 5 | a stop tied to a position closes the whole of it | said of the web app's position form only, not the API. So the desk re-sizes |
| 6 | an action modifies an order | it exists, and cannot make a stop as the library sends it — item (b) of section 1. Not used |
| 8 | stops are triggered by the mark price | confirmed: "The mark price is used to trigger TP/SL orders." But the desk's "through the level" and "level by distance" use the hand's MID, as the contract words them. Near the level the two can disagree; the alert "through for two runs" then speaks |
| 9 | a market stop has a slippage allowance of ten percent | confirmed: "TP/SL market orders have a slippage tolerance of 10%." What the API's price field must be for it is not on the page. The hand sends the trigger made ten percent worse, on the grid |
| + | — | a cancel with the fast flag is "rejected if they refer to trigger orders": the hand's cancel never carries it. A venue-native trailing stop action now exists: refused like every other kind. The pages hold no example of a stop's row in the open-order list and no name on fill rows |

**The request as sent.** A stop is an order action (fixture and proof figures; BTC is number 3; numbers travel as text):

```
{"action":{"type":"order","orders":[{"a":3,"b":false,"p":"42379","s":"0.00024","r":true,
"t":{"trigger":{"isMarket":true,"triggerPx":"47088","tpsl":"sl"}},"c":"0x<name>"}],"grouping":"na"},
"nonce":…,"signature":{…},"vaultAddress":null,"expiresAfter":…}
```

`b` false is a sell; `p` is the worst price, the trigger × 0.9 for a sell and × 1.1 for a buy; `r` true is reduce-only. Before signing, the hand reads the position, the status of the name and the open-order list. The cancel is ENGINE-4's, by name, with no fast flag: `{"action":{"type":"cancelByCloid","cancels":[{"asset":n,"cloid":"0x<name>"}]},…}`.

**The hand's list as it now stands** (`hand/rules.py`; a refusal signs and sends nothing). Thirteen questions on its pipe; four sign: ORDER, CANCEL, LEVERAGE and — new — STOP. ENGINE-4's eight rules stand unchanged. A STOP is signed only when, by the hand's own reading of the account:

1. the coin is one of the five and listed by the test network;
2. the account holds a position in it;
3. reduce-only, a stop-loss, at market, grouping `na`, nothing else carried, on the side that closes;
4. for the whole position exactly — never more, never a part;
5. its worst price is ten percent beyond its trigger; size and prices on the venue's grid (the hand never rounds);
6. a name of 32 hexadecimal digits the venue does not know yet (the hand asks first);
7. an expiry at most fifteen seconds ahead of the hand's clock and the venue's;
8. after it, no more than two stops rest in the coin — never a third;
9. the day's count of signed requests stands under 300 (cause `stops_reserve`): the last hundred of the 400 are kept for closing orders and cancels.

No modify, alone or in a batch; no cancel-everything-later; no trailing stop; no plain order that could rest.

**The keyless proof** (`research_outputs/engine5/KEYLESS_PROOF.json`, sent once, 2026-12-29T22:40:53Z). A key made in memory, never written, owning nothing. With it the hand's own code signed one stop: sell 0.00024 BTC, trigger 47088 (two percent under the test network's mid of 48049.5), worst price 42379, reduce-only, expiry about ten seconds ahead. HTTP 200. The venue's words:

`{"status":"err","response":"User or API Wallet 0x5499731CB8dE1409fbD0e463A732E2DacC2bdeaB does not exist."}`

The address named is the throwaway key's own. Verdict: **HOLDS**. It proves a stop's signature is well formed and recovers to its signer. It does not prove the list's readings of an account (a position held, the closing side, the whole of it, fewer than two stops): a key that owns nothing cannot pass them, and the record says so.

**What only the venue can say, and how the desk meets either answer.** Each was played on the stand-in (F-E5-7, F-E5-10); the stop probe writes down which it is.

| the question | if one way | if the other |
|---|---|---|
| does a stop follow the position's size? | yes: nothing to do | no (expected with `na`): the desk moves it whenever it no longer covers the whole position |
| does a stop go when its position closes? | it goes: read off its status | it stays: cancelled by name and seen gone before any order opens the other side |
| a stop sent through the price | refused (`Invalid TP/SL price.`): with nothing resting the desk closes the position itself | fires at once: booked as fired, the wall follows |
| a second stop beside the first | rests beside, or replaces: the way of every move (place, see, cancel the old, see gone) | refused: the old one cancelled and seen gone, the new one placed in the same run, the page saying how long the coin stood bare — only on a sentence the hand's table knows (section 1 (c)) |
| the status words | a resting stop reads `open`; `triggered` is fired, never "gone, put it back" | a word the pages do not list is a silence, never guessed; the hand still cancels a stop the list shows |
| the fill's number and name | it bears the stop's name or number: booked under it, with its fee | neither: claimed by elimination (status fired, position gone, a nameless closing fill after the placing). Not listed yet: FIRED is booked without it, the fill when listed, with an alert |
| does the list show trigger orders? | yes: a stop RESTS only when the list shows it | no: stops are known by name and status; the probe settles by name; the hand's limit of two never bites |
| cancel by name | answered and gone: seen gone by status | answered but still listed: one signed cancel a run, then the next three runs, then once a bell; an alert a day |

Also built: a stop found gone is put back, with an alert; a stop that is not ours freezes its coin until `release`; a refused stop is tried once a run for three more runs, then once a bell, with the alert POSITION WITHOUT ITS STOP AT THE VENUE once and then daily; not armed, nothing is sent and a resting stop stays, ADOPTED at the next arming; `flatten` closes the position, then cancels every stop and sees it gone. Every name comes from the record alone, its status asked before every try: across a kill at every point of a placing and of a move, one stop after the run, no name twice.

## 5 · Your stop on paper and on the pretend book

| | S-1 · on paper | L-0 · the pretend book |
|---|---|---|
| who judges | the shadow, at every run while a stop stands, on the venue's public one-minute candles, from the moment of typing | the desk, at every run, on its exchange's mid; the pretend exchange is asked for no stop |
| it is hit | the first closed minute, opening at or after that moment, whose low (a long) or high (a short) reaches the level | at the first run whose mid is at or through the level |
| the fill | the level, or the minute's open where already beyond it, made half a percent worse (the stop line's convention) | the desk's ordinary closing order, named from `stop:<order id>` |
| asleep | the same rule runs minute by minute on waking and reaches the same record | nothing watches; awake again it closes at the first run, and the page says how far past the level |
| fallbacks | minutes unreadable: the mid of the moment, the minutes asked again next run; neither: nothing judged; older than three days: the tape's 4h bars, said on the page | — |

**What each cannot do.**
- S-1 fills by rule, not by a market: half a percent worse, never a real slip. S-1a and S-1b never know a stop.
- S-1 judges a moved stop only from the new line's typing: an earlier touch of the old level, not yet judged, is never judged (C3's own sentence).
- The reading has twenty seconds for all coins and never keeps a bell's page waiting: the minute that opens on a bell is judged after that bell's page.
- **L-0 is NOT PROTECTED WHILE THE MAC SLEEPS.** The board and every read-back say so.
- A holding under the exchange's minimum cannot be closed by the desk, stop or no stop.

## 6 · What the first probe taught, and what was repaired

The first probe's record was read for the venue's words and shapes only; no figure of it is here.

| the venue did | we had assumed | the repair |
|---|---|---|
| THE SAME NAME SENT AGAIN FILLS AGAIN, under a new number | a refusal | the desk asks the status of a name before every try and never sends one that exists; proven with twenty kills on a stand-in that fills twice (F-E5-11) |
| "Order could not immediately match against any resting orders." followed by ` asset=<n>` | no tail: read as an unknown refusal, with an alert | A2(a): every whole-sentence row of the table (13, and the stop's 2) also matches with words after it: nothing to match is no refusal, no alert. A sentence the table lacks stays unknown |
| a reduce-only order larger than the position was cut to what is held | a refusal | the stand-in now cuts it |
| the answer to a fill carries the order's name | no name | the stand-in echoes it |
| question 8 fell silent, and the record did not say which kind | — | A2(b): every silence writes one wire-log line with its kind (no answer in time; own limit of questions a minute; unreadable answer, addresses struck out), public reads too. A2(c): question 8 asks each name by itself; a silent name does not end the others |

A2(d): the stand-in speaks as the venue spoke by default; its earlier speech stays behind one script word, `speech: gate`. A2(f): the committed-code check, what a run commits, `verify`, the promotion tool and the backup's manifest learn `stops/`, `t3/` and the five new records; `bin/promote` knows this session's nineteen, and refuses another session's transcript or a pass run on a tree that was not its commit.

## 7 · The stop probe

`~/NaiadEngine/bin/naiad probe testnet stop` — at a terminal, armed, read back, `yes`. About five to ten minutes.

| # | it asks | what the answer decides |
|---|---|---|
| 1 | a small buy | the base: a fill, its fee, the venue's clock |
| 2 | the stop as the desk places it, two percent from the venue's price | the venue's words for a resting stop; whether the list shows it; its status word — whether RESTS can be read off the list |
| 3 | a second stop beside it | rests beside, replaces, or is refused: which way the desk moves a stop — and the refusal's own sentence, for the hand's table |
| 4 | the stop moved nearer, the desk's own way | that the move ends with one stop at the new level; the status of the old name |
| 5 | a second buy, then a sale of part | whether a stop follows its position's size: whether the desk's re-sizing is needed |
| 6 | a stop sent through the price | refused or fired at once: whether the desk's own close is the path |
| 7 | a stop a tenth of a percent away, read every ten seconds for ninety | a real firing: the fill's row, the name and number it bears, its fee, the status word — which claim is used: name, number or elimination |
| 8 | the position closed under a resting stop | whether the stop goes with its position; the venue's words for cancelling a stop by name |
| 9 | a position under ten dollars closed whole | the venue's word for the minimum on a whole close |
| 10 | the name the first probe sent twice; every name of this probe, one by one | what the account's record says of a doubled name; a silence names its kind |

**Its limits.** No order that opens or adds is worth more than 15 mock dollars; the position never exceeds 30. One coin. Each of the two probes at most once in a UTC day, neither blocking the other; a probe killed midway counts as the day's. Never by itself. Every request passes the hand and its list. Every answer is written verbatim, addresses struck out, in `ledger/PROBE_STOP.jsonl`, and in plain words in `status/PROBE_STOP.md`. Its fills are booked on a page of kind PROBE: the books stay equal, no coin is frozen, and a stop of the operator's in another coin is left alone.

**Flat is not told.** *Flat*: it ended with no position and nothing resting. Because the list may not show trigger orders, on its way back it asks the status of every stop it placed, by name, and cancels by name each not seen gone. *Told*: all ten questions were asked and at least one stop of its own rested. Only a run that is flat AND told, on the code in service, removes STOP PROBE: NOT YET RUN.

| last line | meaning |
|---|---|
| THE STOP PROBE ENDED FLAT, NOTHING RESTING … 10 of the ten questions asked | flat and told |
| THE STOP PROBE ENDED FLAT BUT DID NOT ASK ALL TEN (n of ten) | flat, not told: alert `probe-untold`; the read-back says STOP PROBE: NOT YET RUN TO ITS END; run it again on another UTC day |
| … DID NOT END CLEAN — LEFT: … | something is left, each stop named: alert `probe-left`; type `flatten` |

In scratch (F-E5-10): 17 to 20 signed requests a run; the dearest opening order 14.1152, the largest position 28.16 mock dollars.

## 8 · Volatility, the dial for a coin, the third paper book

**Volatility.** ATR means one thing everywhere: the mean of the last 20 true ranges of the engine's own closed 4h bars by the frozen ruler's own function, imported. The board's block VOLATILITY gives, for each of the five coins: the last close; the ATR as a price and as a percent; the fortnight figure (the mean true range of 84 bars over the close); its rank (the share of the last 2,190 bars whose own fortnight was quieter; under 500 such bars: NO RANK); and how far 2.5 ATR lies from the close. Under 20 bars: NO ATR, and a stop by distance is refused. It is made from the tape alone and sets nothing.

**The dial for a coin.** `~/NaiadEngine/bin/naiad risk <COIN> <0…1> [--days N]`, beside `risk <0…1>`, which stays as it was. It multiplies the general dial for that coin: 0.5 general and 0.5 for a coin leave a quarter. Lowered: at once. Raised: `yes`, the next bell. One line a coin, a new one replacing the old for good; it lapses after seven days unless told, sixty at most, with an alert the day before and at its end. S-1, L-0 and L-T read it alike; the twin never does.

**T-3.** A third paper book of the kind of T-1 and T-2 — the home five — with the shares TIDE 0.4 and BREAK 0.6. Its files live in `t3/` under a lock of their own, which `verify` names; `config/` and its lock keep their sha256. Its pages follow the twin's page of each bell, from the twin's tapes, into `logbook/T3.jsonl` and `ledger/T3.jsonl`. It begins flat at its first bell, with no backfill. Hanging, failing or with its chain cut it leaves the twin's records byte-identical. Nothing follows it: `book T-3` answers "REFUSED: T-3 is a paper book only; nothing was recorded". It is watched for a reason, not a result.

| sizing figure | T-1 (sealed) | T-2 (sealed) | T-3 (new) |
|---|---|---|---|
| B | 0.010468478451804276 | 0.011967068373961814 | 0.011967075141533485 |
| the book's daily sd, in units | 1.0 | 0.8747738480864535 | 0.8747733533879042 |

The same functions and sealed reference first gave back T-1's and T-2's figures with `==`, then T-3's. T-3's unit for reading the board: a daily sd of 0.010745625113645473 (617 days from 2025-04-18 on the sealed tapes).

## 9 · The stages as now read

**Stage 1** is not touched: its lines read attendance. At the gate it was on day 3 of 14. Shown: the new code prints the gate's own lines from the gate's records, by digest.

**Stage 2** keeps its window and its five lines. Three things are new:

| line | what it learned |
|---|---|
| 2 NO ORPHAN, NO DOUBLE | the stop L-T's books hold for a coin, at the level the page states, is LISTED APART, not against the line; so are the stop probe's own orders and doubled names. Any other order of ours found open is against it — also a stop the books do not hold, or hold at another level |
| 3 THE BOOK FOLLOWS, OR SAYS WHY | STOP WALL and YOUR STOP FIRED are causes a page may name |
| 4 EVERY FAULT SPOKEN | a stop the venue refused, and a stop found gone, are faults needing their line and an alert |

With no stop typed its five lines and counts are the gate's code's, to the byte.

**The window.** It begins at the first bell L-T ticks armed — 2026-12-30T00:00Z, on the gate's code. The new code goes into service inside the week, as ruled; section 1 (a) says which bells ran on which code. Line 5 still wants one `flatten`, then `resume`, typed inside the window. The verdict is the reviewer's.

## 10 · The operator's errands, in order

Nothing below was done by the builder. The full text, with every screen, is in `docs/OPERATOR.md`.

**1 · Read the board's three new blocks.**

    ~/NaiadEngine/bin/naiad status

Seen: `## VOLATILITY · how far each coin moves in four hours`, a table of five rows. `## YOUR STOPS · the stops you typed — the engine keeps them and never chooses one`, with `STOP PROBE: NOT YET RUN — … This blocks nothing.` And in the paper-books block the row `T-3 (paper, watched only)`, once T-3 has written its first page.

**2 · Make one coin free on the test-network book, then the stop probe.** Free means: one of BTC, ETH, SOL, NEAR that the test network lists, in which the account holds no position and no open order, and which no stop of yours reaches. To make room: `~/NaiadEngine/bin/naiad bias <COIN> flat` closes one coin; or `flatten` — which stage 2 asks for once anyway — then `resume`. Then:

    ~/NaiadEngine/bin/naiad probe testnet stop

Seen: the read-back naming the coin and the sizes (`Coin:`, `Sizes:`, `Takes:`), then `Type yes to record it, anything else to drop it:`. Type `yes`. Expect at the end: `THE STOP PROBE ENDED FLAT, NOTHING RESTING: … 10 of the ten questions asked; booked on page … (kind PROBE); the books equal the venue's records.` Any other last line: section 7's table. Then send the builder `~/NaiadEngine/status/PROBE_STOP.md`. If no coin is free it refuses and says how to make room.

**3 · A first stop by hand on a held coin, moved once nearer, and lifted.**

    ~/NaiadEngine/bin/naiad stop <COIN> 3atr

Seen: the read-back of section 3, no question, `Recorded: order O… in ORDERS.jsonl.`, then a line a book: `S-1: STANDS (paper)`, `L-0: STANDS, WATCHED BY THE DESK`, `L-T: RESTS AT THE VENUE (seen on its own list) at … — TEST NETWORK: LEVEL BY DISTANCE`. A book that does not hold the coin reads `no stop — NO POSITION THERE`.

    ~/NaiadEngine/bin/naiad stop <COIN> 2atr

Seen: `Moves:  NEARER — it takes the place of order O…`, no question, and the same three lines at the new level. (If the price has moved so that the new level lies further away, the read-back says AWAY and asks `yes`.)

    ~/NaiadEngine/bin/naiad stop <COIN> none

Seen: `YOUR STOP — <COIN>, …: LIFTED.` and the question; type `yes`. Then `S-1: LIFTED (paper)`, `L-0: LIFTED — no longer watched by the desk`, `L-T: LIFTED — cancelled at the venue and seen gone from its own list`. If instead `THE CANCEL IS NOT CONFIRMED`: the stop may still rest; the desk tries again at its next run. `status` then shows the coin as `none`.

**On the venue's own screen** leave the stop alone: one cancelled there is put back, with an alert; one placed there is not ours and freezes its coin until `release <COIN>`.

## 11 · Fixtures

A green leg holds. A red leg is a deliberate break that must be seen to fail. One pass on committed code `3806d13`, begun 2026-12-30T03:44:38Z: **19 of 19 GREEN**, 820 green legs, 112 red legs. A first pass on `04c2d69` ended 18 of 19: F-E5-18 was RED by its own comparison — it held the operator's page to the head commit, which on committed code is the page itself; it now holds it to the gate's page (`3806d13`, a test file only), and all nineteen were run again in one pass. Transcript: `research_outputs/engine5/FIXTURES_ENGINE5.txt`.

| # | name | what it shows | red legs shown | result |
|---|---|---|---|---|
| 1 | The old record and the old suite | ruler, bridge, two-ways; the gate's 38 record files; the service against the gate's listing; both stages; seal, sizing, lock; both interpreters; ENGINE-4's seventeen | a ruler byte; the dead-band out of the mixer; a record changed or added; a stage count bent; a GREEN made RED | GREEN · 2299 s |
| 2 | Nothing typed, nothing changed | 300 bells on the gate's code and the new: the same bytes; T-3 on and off | a key added to a page where nothing was typed | GREEN · 1253 s |
| 3 | The command | every form and refusal; at once or `yes`; the read-back by hand; planted text sets nothing | side unchecked; price read twice; no `yes`; an idle run said as acted; the old near and wall rules; a naive reader | GREEN · 303 s |
| 4 | Your stop on paper | touch, gap, long, short; asleep; every fallback; the limit | a judge reading only the mid misses the wick | GREEN · 35 s |
| 5 | The wall | seven days to the bell; ended by a `bias`; two books, two bells | a book blind to the wall retakes the coin | GREEN · 126 s |
| 6 | The hand's list grows by one | signed under a long and over a short; every refusal sends nothing; the 300 and the 400 | the list removed: 17 of 17 go out | GREEN · 6 s |
| 7 | The desk keeps one stop | each end of C6(iv) under six venue answers; kills at every point | a desk trusting its own placing; a move leaving two; a turn opening first; no backstop; no wall; a refusal tried every run; an unknown refusal taken as "second stop" | GREEN · 381 s |
| 8 | Books against the venue's records, with stops | a fortnight, every line both sides, a fired stop's fill and fee; stage 2's five lines by hand | a stop off the list unread; a fee dropped; an order left open; an old stop kept; a wall off the page; an alert missing | GREEN · 73 s |
| 9 | The pretend book, watched | closed at the first run through the level; a night asleep | a desk that never finds the price through | GREEN · 18 s |
| 10 | The stop probe, dry | ten questions under eight venue answers; 15, 30, one coin; flat and told | a probe leaving its stop; one that does not settle by name | GREEN · 64 s |
| 11 | The venue's words | the tail; three kinds of silence; no name twice across twenty kills | the gate's table; no silence line; the asking removed: the stand-in fills twice | GREEN · 82 s |
| 12 | A dial for each coin | grammar; multiplies; at once or at the bell; lapses; three books alike | a book blind to it; a dial replacing the general one | GREEN · 54 s |
| 13 | T-3 apart | sealed figures given back; the lock; the twin's bytes with T-3 on, off, hanging, failing, cut | T-2 mistyped; a file doubled; T-3 inside the twin's configuration; T-3 aimed at the twin's file | GREEN · 83 s |
| 14 | Volatility | ATR, fortnight, rank by hand at five bells; too few bars | a mean over 14 bars | GREEN · 8 s |
| 15 | Nothing private, no mainnet — still | both searches over new code and records; `arm mainnet`, `arm live`, `live`: NOT BUILT | the strike taken out; a mainnet address planted three ways | GREEN · 53 s |
| 16 | Stateless and same twice | 300 bells with stops in three books: one process or a new one each event, the same bytes | a memory in the engine; the Mac's clock on a page | GREEN · 1748 s |
| 17 | The add-ons cannot hurt, and build aside | T-3, the journal, the probe faulted: the whole record the same; RED not promoted, GREEN is | a failed add-on booked in a desk's ledger; promote blind to its checks | GREEN · 188 s |
| 18 | The operator's page is true | 21 commands typed at a pretended terminal; screens match the page | a page line changed; a `disarm` screen without its Stops line | GREEN · 37 s |
| 19 | The keyless proof | the record verified; the same request to the stand-in | a field out of place; another address; a refusal about signature, format or body; a record saying FAILS | GREEN · 1 s |

### ENGINE-4's seventeen on the new code

Run inside F-E5-1. Any failing leg not matched to a clause below turns F-E5-1 RED.

| fixture | outcome | reason |
|---|---|---|
| F-E4-3…9, 13, 15 | GREEN as they were | "the order found open" needed no mending (F-E4-7, F-E4-8) |
| F-E4-1 | SUPERSEDED by F-E5-1 | its "byte-identical since the gate" names ENGINE-4's gate; the timer has written three days since. Its other legs hold, ENGINE-3's nineteen among them (16 GREEN, three superseded as before) |
| F-E4-16 | SUPERSEDED by F-E5-17 | the promotion tool's session: ENGINE-4's transcript is now refused. Its add-ons half holds |
| F-E4-2, 10, 14 | mended | the stand-in's default speech: told `speech: gate` (F-E4-14's weeks count a doubled name as refused: stage 2's reading) |
| F-E4-17 | mended | the hand's list: five screen lines of the operator's page re-typed (the `Hand:` sentence names YOUR STOP and the 300th; the answer echoes the name; three figures moved because a doubled name now fills) |
| F-E4-11 | runs whole | its three public reads of the test network are made, in a child of its own |
| F-E4-12 | mended | its package rebuild is not run: this session installs nothing. Both interpreters are held file by file in F-E5-1 |

Three older self-checks, RED at the gate, stay RED on the same legs. They are not fixtures.

## 12 · The checkers' findings, and every reading

Five readers, blind to the builders' notes and the lead's design, read and ran the working code: 39 findings (2 CRITICAL, 13 MAJOR, 24 MINOR) — 30 fixed, 2 partly, 7 not fixed. Each repair has a leg seen failing without it. Rank is the checker's own.

**1 · The stop at the venue and the hand.** No way was found to make the hand sign a resting order that is not such a stop.

| # | rank | finding | outcome |
|---|---|---|---|
| 1 | CRITICAL | on an unknown refusal during a move the desk cancelled the resting stop: position bare | FIXED: only the known "second stop" refusal takes the other way; else THE OLD STOP STANDS (F-E5-7, red leg) |
| 2 | CRITICAL | a newer line that did not reach L-T ended and cancelled L-T's resting stop | FIXED by the lead (`stops/life.py`): the earlier stop stays; door and page say so (F-E5-7) |
| 3 | MAJOR | a fired stop whose fill bore another number and no name stalled the book for good | FIXED: claimed by elimination; an unlisted fill booked late (F-E5-7) |
| 4 | MAJOR | a cancel that did not take spent the day's 400 in under six hours | FIXED: one signed cancel a run, on the refusal schedule (F-E5-7: 5 in nine runs, not 54) |
| 5 | MAJOR | the level by distance worked out twice after a run that died | FIXED: the INTENT's level is kept (F-E5-7) |
| 6 | MAJOR | a dead run's stop was forgotten and cancelled as a stray | FIXED: carried on the page (F-E5-7) |
| 7 | MAJOR | a turn through dust opened the other side while the stop rested | FIXED: the stop goes first (F-E5-7) |
| 8 | MINOR | two stops rested a further run after a kill in a move | FIXED: the surplus one cancelled first (F-E5-7) |
| 9 | MINOR | a page stated causes that were not true | FIXED: four true causes |

**2 · Paper, the walls and the accounts.** No critical finding.

| # | rank | finding | outcome |
|---|---|---|---|
| M1 | MAJOR | a `bias` ended a wall its read-back never named, in one book and not another | FIXED by the lead (`found_ms`: section 1 (f)), carried to S-1's pages (F-E5-5, F-E5-3) |
| M2 | MAJOR | on a desk book the wall moved other coins' targets | FIXED: zeroed after the keel, as in S-1 (F-E5-7) |
| m1 | MINOR | a stop already touched can be moved away before any run judges the touch | NOT FIXED: C3's own sentence — "no earlier than the moment the line in force was typed" |
| m2 | MINOR | OUTCOME's words did not match its arithmetic | FIXED in words: the target taken from flat at each walled bell (F-E5-5) |
| m3 | MINOR | a firing's journal line could stay without its fill | FIXED: a line FIRED-FILL for a later fill (F-E5-9) |
| m4 | MINOR | S-1's "price then" at a firing was the fill | FIXED: the price that met the level (F-E5-4) |
| m5 | MINOR | the minute that straddles a bell | NOT FIXED: C3 forbids the bell's page to wait; behaviour held by legs (F-E5-5) |

**3 · The door.** No critical finding.

| # | rank | finding | outcome |
|---|---|---|---|
| M1 | MAJOR | as paper M1, at the door | FIXED (F-E5-3, on a real engine) |
| M2 | MAJOR | the door said STANDS for a run that left at once | FIXED: THIS RUN DID NOT ACT, with the true wait (F-E5-3) |
| M3 | MAJOR | the door said "seen gone" for a cancel not confirmed | FIXED: THE CANCEL IS NOT CONFIRMED (F-E5-3, F-E5-7) |
| M4 | MAJOR | the stop probe ended "FLAT, NOTHING RESTING" with two of its stops resting, hidden by the list | FIXED: it settles by name (F-E5-10) |
| m1 | MINOR | "ended clean" needed no stop to have rested | FIXED: flat is not told (F-E5-10, F-E5-17) |
| m2 | MINOR | `0.5atr` asked `yes` | FIXED (F-E5-3) |
| m3 | MINOR | an untrue sentence on the operator's page | FIXED (F-E5-18) |
| m4 | MINOR | the promotion tool took a transcript with no second line | FIXED (F-E5-17) |

**4 · I37 and the add-ons.** No critical, no major: byte-identical over 130 bells, and over a promotion in mid-stream and back.

| # | rank | finding | outcome |
|---|---|---|---|
| m1 | MINOR | each bell run's commit message gains the words for T-3 | NOT FIXED: T-3's files are the contract's own addition; the message names what the run commits |
| m2 | MINOR | a failing T-3 was started again at every run | FIXED by the lead (`clock/watch.py`): not again until the next bell |
| m3 | MINOR | four refusal sentences of mistyped old commands changed | NOT FIXED: each follows from the new grammar; none records anything |
| m4 | MINOR | the watch imports the stop line's constants at start | NOT FIXED: constants only; a fault there would stop the watch |

**5 · The fixtures themselves.** No critical finding.

| # | rank | finding | outcome |
|---|---|---|---|
| 1 | MAJOR | F-E5-19 read a refusal about the body as NOT SHOWN under a status other than 200 | FIXED: RED under any status |
| 2 | MAJOR | six legs of the old suite not run, their fixtures counted GREEN | PARTLY: F-E4-11's three reads now run; F-E4-12's rebuild stays skipped; F-E4-1 is superseded for a reason beyond the contract's five |
| 3 | MINOR | keychain items left when a rig's making raised | FIXED (F-E5-3) |
| 4 | MINOR | F-E5-7's "three ways" are two | NOT FIXED: section 1 (b) |
| 5 | MINOR | F-E5-17 compared ten files | FIXED: the whole record, 36 files |
| 6 | MINOR | planted text checked only at the door | FIXED: a real watch run follows |
| 7 | MINOR | F-E5-10's "books equal" independent for 3 of 8 | FIXED: all eight |
| 8 | MINOR | "the very page" after sleep is compared less its own stamps | NOT FIXED: number, moment and time found differ by nature; said in the leg |
| 9 | MINOR | red legs that cannot fail | PARTLY: dropped or replaced in F-E5-13 and F-E5-17; not in F-E5-1 and F-E5-11 |
| 10 | MINOR | a silent name tested in no fixture | FIXED (F-E5-11) |
| 11 | MINOR | a docstring said seventeen | FIXED |

### Not fixed, said plainly

- **Checker 1's suspicions, left:** an old-level stop rests, the price is through the level in force and the venue refuses the new one — nothing closes; a stop found gone is put back at every run with no limit; a status of open the list does not show gets an alert only; under a distrusted clock a gone stop is not put back; a venue listing a trigger in other digits would see it moved every run.
- **Checker 2's:** a Mac clock over ten seconds ahead of the venue's; dust under a fired L-0 stop; T-3's torn line (T-3 then stays off, with an alert).
- **Checker 3's:** a move the door calls NEARER can land further in percent on the test network; the read-back's ATR is the tape's, however old; no time limit at `yes`.
- **Checker 4's:** a slow T-3 lengthens a run; `triggered` is read for any order; tail matching is wider than the two sentences shown; F-E5-2 cannot see what a run commits.
- **Re-arming's read-back** still prints the gate's sentence that held coins "will be FROZEN": untrue for a re-arm, kept as the gate's text for I37.
- **`flatten`'s own screen** does not name the stop it takes away; the page does. **Dust seen once** in an exploration run (a coin dial raised, then `flatten`): both desks left a holding under the minimum. Cause not looked into.
- **Every stop in the 300-bell runs was over a short**; a long is tested in the smaller fixtures. **Two date forms** in alerts for one wall bell (the desk's and the shadow's). **The hand's limit of two stops** rests on the list showing them.
- **A stop's fill found only at a tick's last reading** is booked FIRED by the next run. **A position under the venue's minimum** gets its stop refused for ever (a daily alert), and the desk cannot close dust either.
- **Not tested.** *The real venue:* any answer of the test network to a stop from a key it knows; its status words and open-order row; real one-minute answers; real sleep; the key read under the timer on the new code. *The return:* the gate's `flatten`, `disarm` and typed commands over the new records (only `verify`, `status`, the watch and `stage1` ran); a rollback while a wall stands. *The desk:* a cancel met by silence; a kill of the hand; an outage after a stop was sent (read, not run). *Paper:* a wall on a long through real runs. *The probe:* in SOL or NEAR, or over a short. *The lists:* the new chains in a real backup set. *T-3:* killed in mid-write; a gap in the twin's bells.

### Readings taken where the contract was silent

*The door.* 1 L-T is reached whenever its books hold the coin, armed or not: NOT ARMED is said, nothing is sent, the stop is placed at the first run after an arming (the contract lists NOT ARMED under "not reached"; so read, an old stop would rest under a replaced line). 2 A coin held apart (FROZEN, DUST, NO MARKET) decides neither side nor reach. 3 The stop in force is the latest line with a level still standing in a book it reaches. 4 The level in force again is a new line where a book took the coin up since. 5 A distance's level: eight significant digits. 6 Exactly half an ATR does not ask. 7 With no ATR a price is taken but asks `yes`. 8 The price is asked once, twenty seconds. 9 `stop` is not held back by the committed-code check. 10 Books changed between read-back and `yes`: nothing recorded. 11 A desk book's share: its coins at its last reading's price over its account value. 12 The true wait after a dead run (15 minutes) wins over the contract's five. 13 "Seen gone" only on a confirmed cancel. 14 L-0 is watched with the rehearsal off. 15 A stop or coin-dial line is named as typed in alerts and on the board. 16 `disarm` gains its Stops line only when the log holds a stop line. 17 A bias ends a wall only if the wall would stand past the bias's own bell. 18 The coin dial is its own verb on the log.

*Paper.* 19 A minute is judged once closed for ten seconds. 20 A stop is judged up to the last minute the venue served. 21 "Too old" is three days. 22 The wall counts from the open of the hit minute or bar; for the mid alone, the page's moment. 23 Order log unreadable: nothing judged, stops and walls carried. 24 Neither minutes nor mid: the run exits 1 and says so. 25 "The very page" is the entry, wall and events, key for key. 26 "The rule's own exit" is the bell at which the rule turns side.

*The desk.* 27 Level by distance = the venue's mid × the typed level / the engine's price at typing, twelve significant digits, then the grid; worked once. 28 "The venue's price" is the hand's mid. 29 The wall stands from the page whose reading shows the firing. 30 `Invalid TP/SL price.` with nothing resting means the price is through: the desk closes. 31 "Once a run for the next three runs" is four tries in the first bell, then one a bell. 32 Status open but not on the list: nothing is placed beside it. 33 Elimination never claims a nameless fill while the stop still rests. 34 A cancel not carried out is not signed again in that run. 35 `flatten` keeps the stop of a position it could not close. 36 "Through for two runs": a later run at least sixty seconds on; alert only. 37 L-0's firing page bears the run's own cause; the order's name comes from `stop:<id>`. 38 The probes' pages are hosted by the desk and carry stops forward.

*The hand, the stand-in, the probe.* 39 The two stop sentences are read only for a STOP's answer. 40 A STOP is refused when the venue knows its name (one more read). 41 "Stops resting in the coin" counts every trigger row, whoever placed it. 42 HTTP 429 on a read is a silence. 43 A bare-word placing answer is a silence, never resting. 44 Stand-in: the tail follows the two sentences the probe showed; a trigger at the price counts as through; its sentence for a refused second stop is our own. 45 Probe sizes: a unit of about 14 mock dollars; the second stop 2.5 % under, "nearer" 1 % under, "through" 1 % above; the list read again 16 seconds after placing. 46 A reading silent twice ends the script; it goes home.

*Volatility, journal, board, stage 2.* 47 The ATR is the exact sum of twenty values over 20. 48 Rank: strictly lower. 49 Journal: MOVED when the earlier line still stood in that book, else PLACED; for L-T the level is the venue's. 50 OUTCOME is by price, before costs. 51 A stop held at another level than the page states counts against line 2. 52 A stop fault is "told" by an alert of its family. 53 "This code" is a digest over `hand/`, `desk/`, `stops/`.

*T-3, the lists, fixtures.* 54 T-3's first bell is the twin's latest page at its first run. 55 The two rules' constants are read from the sealed sizing. 56 A unit file joins T-3's lock (three files). 57 A broken T-3 chain turns T-3 off until a builder looks. 58 A record that only grew during the swap is no fault. 59 I37's allowed differences, each shown: the arming's sentence, the silence lines, the board's new blocks, T-3's own files and its word on a run line. 60 In the service, whose timer runs, "byte-identical" means the gate's bytes are each chain's first bytes. 61 F-E5-17 leaves L-T's records out by name: the probe is a typed command on L-T's account. 62 F-E5-19: HOLDS asks no HTTP 200. 63 F-E5-16 types through the door's functions, not the terminal. 64 Five files beyond the manifest in `research_outputs/engine5` (section 13).

## 13 · File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/reports/BUILD_2026-12-29_ENGINE5.md` | yes | yes | by publish() | by publish() | git + remote | under 64,000 B · 0.38 % |
| `exchange/queue/2026-12-29_ENGINE5_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 66,634 B · 0.42 % (over the naming wire, as the contract says) |
| `exchange/status/LEDGER_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | about 188,000 B · 1.18 % · **FLAGGED** (over the trip-wire before this session) |
| `research_outputs/engine5/{PROGRESS.json, RULINGS_2026-12-29.md, FIXTURES_ENGINE5.txt}` | yes | yes | one commit before publish | with this publish | git + remote | n/a |
| `research_outputs/engine5/{KEYLESS_PROOF.json, VENV_NAIAD_AT_GATE.sha256, VENV_NAIAD_HAND_AT_GATE.sha256, SERVICE_AT_GATE.sha256, STAGES_AT_GATE.sha256}` (beyond the manifest: inputs of F-E5-19 and F-E5-1; digests and listings, no figure) | yes | yes | the same commit | with this publish | git + remote | n/a, not synced (about 840,000 B) |
| `_reviewer_box/engine_mirror/c2a46ac/` and `…/d1ffdda/` (189 files, code only) | yes | no — git-ignored | never | never | copied from `~/NaiadEngine` | n/a |
| `~/NaiadEngine/` code, by promotion: new `stops/`, `t3/`; changed `hand/`, `desk/`, `helm/`, `shadow/`, `clock/`, `standin/`, `backup/`, `twin/`, `bin/`, `tests/`, `docs/OPERATOR.md`, `.gitignore` | yes | its own repository | d1ffdda | never — no remote, by contract | local git + the daily set | n/a |
| `~/NaiadEngine/` `ledger/STOPS.jsonl`, `logbook/T3.jsonl`, `ledger/T3.jsonl`, `ledger/PROBE_STOP.jsonl`, `status/PROBE_STOP.md` | written later, only when used (T-3's from its first run) | — | by the run that writes them | never | local git + the daily set | n/a |
| `~/NaiadEngine.backups/` the restore point | yes: before-ENGINE5_78c40dc.bundle, sha256 d037a1c1…788d | no | no | no | itself | n/a |
| `~/NaiadEngine.build/` | removed after promotion, by its full path | — | its commits reach `~/NaiadEngine` by promotion | — | — | — |
| `~/venvs/naiad/` and `~/venvs/naiad-hand/` | yes, unchanged: 4,694 and 1,558 files, each sha256 equal to the gate's list; no compiled file newer than the gate | no | no | no | — | n/a |
| keychain items `naiad.fixture.*` | made and removed by the fixtures; none left (searched after the pass: 0) | — | — | — | — | — |
| scratch folders | removed, each by its full path | — | — | — | — | — |

## 14 · STATUS

Appended in the same act to `exchange/status/LEDGER_APOLLO.md`:

```
=== STATUS_APOLLO — 2026-12-29 — ENGINE-5 · THE STOP BY HAND ===
NOW: the engine can keep a stop the operator types — on paper, watched by the desk, and resting at the venue's test network; in service at d1ffdda since 2026-12-30T05:39:57Z; the test-network book is ARMED, as found; no stop has been typed.
LAST EVENT: ENGINE-5 built aside from c2a46ac, the build's commit 3806d13; promoted to ~/NaiadEngine at d1ffdda (from 78c40dc) at 05:39:57Z on 2026-12-30; exchange/reports/BUILD_2026-12-29_ENGINE5.md; published by publish().
FACTS (max 6):
  [CONFIRMED] fixtures: 19 of 19 GREEN in one pass on committed code 3806d13; 820 green legs, 112 red legs seen to fail.
  [CONFIRMED] STOP SIGNS: the test network answered a keyless stop order by naming the throwaway key's own address.
  [CONFIRMED] the stop moves by place-then-cancel; the venue's modify action is not used; the hand signs one new shape and no other.
  [CONFIRMED] five blind checkers: 39 findings, 2 CRITICAL; 30 fixed, 2 partly, 7 not fixed (section 12).
  [CONFIRMED] the test-network book ticked under the timer at 2026-12-30T00:00Z on the gate's code: desk ok, books equal, nothing frozen.
  [CONFIRMED] restore point before-ENGINE5_78c40dc.bundle (sha256 d037a1c1…788d); verify ALL INTACT; the timer's next three runs clean; both interpreters unchanged; no fixture item left in the keychain.
PENDING: the operator's errands (section 10): read the board's new blocks; free one coin and type probe testnet stop; a first stop by hand, moved nearer, lifted. Then a builder writes the venue's sentence for a refused second stop into the hand's table. Rulings on section 12's readings. Stage 2's flatten-once inside its window.
NEXT: STOP PROBE: NOT YET RUN stands on the board until the probe ends flat and told; before any revert every stop is lifted first.
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
