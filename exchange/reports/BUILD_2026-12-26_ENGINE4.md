# BUILD · ENGINE-4 · THE VENUE'S HAND, ON THE TEST NETWORK

Run date 2026-12-26 (the session ran into 2026-12-27 UTC) · builder HEPHAESTUS (Claude Code, local) · contract `exchange/queue/2026-12-26_ENGINE4_APOLLO.md` (sha256 as received `64fda4a4…49190acc`) · test network and mock dollars only: the builder held no key of the operator's, armed nothing and probed nothing.

**Bells since the gate, in service (ENGINE-3's code):** 20:00 UTC and 00:00 UTC. Both were ticked on time; the watch's lines read `stop line ok · desk ok` and `stop line ok · desk ok · desk ok`; the rehearsal desk wrote an INTENT and a CLOSE page at each, with nothing left, nothing frozen and its books equal to its statement. No tick failed or was cut, and no alert page exists.

## 1 · The answers

| question | answer |
|---|---|
| Fixtures | **17 of 17 GREEN** in one pass on committed code `2ec2622`, tree clean, 00:30–01:23 UTC; 503 green legs, 125 red legs seen to fail (`research_outputs/engine4/FIXTURES_ENGINE4.txt`) |
| In service? | **IN SERVICE `4e5fb76`** — promoted by `bin/promote` at 01:25:37 UTC, between bells; the build's commits rebased onto three record commits of the timer (same code as `2ec2622`); `verify` ALL INTACT, `ADD-ONS: 4 of 4 chains intact`; 47 files of records, status, keel, configuration and setups kept their sha256 |
| Restore point | `~/NaiadEngine.backups/before-ENGINE4_938afd2.bundle`, verified, sha256 `b938a52c02ca33c993609f2d495972114440efcd76021499a1e6e5e9b7936e46` |
| The hand | **HAND BUILT** — `~/venvs/naiad-hand`, Python 3.12.14, 30 packages installed with hashes required; the lock's sha256 equals the interpreter's marker |
| Does it sign? | **HAND SIGNS** — the keyless proof holds: the test network answered an order and a cancel, signed with a key made in memory, by naming that key's own address both times (section 4) |
| Armed? | **NOT ARMED** — never armed; `stage2` prints five NOT YET lines |
| The five coins on the test network | BTC, ETH, SOL, NEAR listed; **ZEC not** (marked delisted there): NO MARKET |
| The timer's next three runs | 01:30, 01:35, 01:40 UTC: `nothing due · no request to the outside` each; last exit code 0; the timer was not touched |
| Fixture keychain items | none left: no item named `naiad.fixture.…` is in the keychain |
| `~/venvs/naiad` | unchanged: 4,694 files, 0 gone, 0 new, 0 changed against the gate's list (F-E4-12) |
| Checkers | 34 findings from three blind readers: 25 fixed, 7 partly, 2 accepted (section 12) |
| Reviewer's copy | `_reviewer_box/engine_mirror/4e5fb76/`, 154 files, `hand/` and its lock with it (git-ignored) |
| Build copy | `~/NaiadEngine.build` removed after promotion |

Before the rest, the operator should know:

- **Nothing changes until the operator arms.** Not armed, the test-network desk and the hand are never started and no key is read. The twin, the shadow, the stop line and the rehearsal go on as they were.
- **The account must be in the standard collateral mode.** The unified mode is not built: `arm testnet` says COLLATERAL MODE NOT BUILT and arms nothing. The mock dollars must sit on the perpetual side.
- **What no test here could reach,** because it needs the operator's key: the reading of the two keychain items under the timer, and every answer of the venue to a key it knows. The probe exists to ask those; run it straight after arming.
- **The arming rests on the order log, and that log's seal holds no secret.** A program that can write in `~/NaiadEngine` under the operator's login could plant an arm line (checker's finding door 8, partly fixed) or read the keychain items (section 5). Accepted for mock dollars by the contract; to be decided again before money.
- **A late line in the venue's records** can leave additions going for up to a day before the books say "not equal" (desk 2, partly fixed).
- **The board's new block** appears when the board is next written, at the 04:00 UTC bell.
- **Not run anywhere:** the revert of this promotion on the real engine (`git -C ~/NaiadEngine revert --no-edit 938afd2..4e5fb76`); the probe and `rows` under a real clock.
- **The gate:** ENGINE-3 in service at `b534118`, `verify` ALL INTACT, timer loaded with last exit code 0, no REFUSED, TROUBLE or GAVE UP in the watch log. LEAVE ASKED ran with no prompt.

## 2 · What was built, part by part

**Part 0 · The gate and the copy.** The engine in service (commit `b534118`) was copied to `~/NaiadEngine.build`, and an interpreter of its own was made for the hand at `~/venvs/naiad-hand`. All work and every test happened there and in scratch folders.

**Part A · Rulings and repairs.** The rulings are in `research_outputs/engine4/RULINGS_2026-12-26.md`; they authorize no money, no mainnet, and no arming or probe by the builder. Five repairs. (a) When a desk's books and its exchange's records differ, that book takes nothing new until they agree; reductions and `flatten` go on. (b) One door, `desk/door.py`, is the only place that makes an exchange for a book: the pretend one for L-0, the hand for L-T. (c) An open order bearing one of our names, found at any reading, is cancelled, and the cancel is believed only when STATUS confirms it (three tries). (d) The alert for a flatten's leftover now comes once, then once a day. (e) The committed-code check, the promotion tool and the second copy learn the new folders and records; `bin/promote` refuses another session's transcript.

**Part B · The hand.** The one program that may sign. It lives in `hand/` and is run only by `~/venvs/naiad-hand/bin/python`; the rest of the engine never imports it or the venue's library. The desk's side, `desk/handclient.py`, starts it for one piece of work, puts the ten questions to it over a pipe, and ends it. Before signing it checks its own short list (`hand/rules.py`): only an order, a cancel by name or a leverage of 1×; only the five coins, and only where listed; only fill-or-vanish; a name; an expiry at most fifteen seconds ahead; reduce-only or within the guard; at most 400 signed requests in a UTC day. What fails is never sent, and the answer says REFUSED BY THE HAND and why. It writes the chained wire log `logbook/HAND.jsonl`, with addresses struck out. It never retries a signed request and never writes or prints the key, the address or a signature. Its 30 packages are pinned by version and sha256 in `hand/requirements.lock` (section 3).

**Part C · The stand-in.** A venue of our own, in `standin/`, for the fixtures only. It listens on `127.0.0.1` only. It answers in the venue's shapes, recovers the signer of every signed request, and refuses an unknown one in the venue's own words. It misbehaves only on a script. It refuses to start when its home is the engine's own folder. The hand reaches it through the switch `NAIAD_ENGINE_HAND_URL`, which is refused in service. Where the venue's pages are silent, its words are our own.

**Part D · Custody, arming, the book L-T.** The key and the account's address are two items in the operator's login keychain, `naiad.testnet.key` and `naiad.testnet.account`. The hand reads them with `/usr/bin/security` at each start, inside ten seconds; otherwise it answers KEY ABSENT. In this session it was only ever given fixture items, named `naiad.fixture.…`; in a scratch home it refuses any other name. `bin/naiad arm testnet [--days N]` is typed at a terminal: it reads, says what it found, reads back, and signs nothing before `yes`. With nothing to size on it says NO COLLATERAL and arms nothing. Whether L-T is armed is read from the order log alone (`helm/arming.py`): an arming lapses by itself after fourteen days unless told, thirty at most; `disarm` ends it at once. L-T is the same desk with a second book: it takes what L-0 takes and sizes it on the test-network account, through the hand. Its records are `logbook/DESK_T.jsonl` and `ledger/DESK_T.jsonl`. At a bell it runs as a process of its own, cut after 90 seconds; a fault in one book does not stop the other. Not armed, neither L-T's desk nor the hand is started. Its accounts hold the venue's own records as the statement, line for line; funding is booked as the venue paid it. Its gap ledger names EXECUTION alone, and no result of L-T is set beside the shadow's.

**Part E · The probe.** `bin/naiad probe testnet` (`desk/probe.py`): typed at a terminal, armed, read back, `yes`. A fixed script of small orders in one coin, none worth more than 15 mock dollars, each through the hand and its short list. It asks eight questions and writes each answer verbatim in the chained `ledger/PROBE.jsonl` and in plain words in `status/PROBE.md`. Its fills are booked on L-T's books. It never runs by itself and never twice in a UTC day. It has run only against the stand-in: its answers from the venue itself wait for the operator's key.

**Part F · The venue's own answers.** Public reads of the test network found four of the five coins listed (BTC, ETH, SOL, NEAR; ZEC is delisted there), and the keyless proof holds: the venue's refusal named the throwaway key's own address (section 4).

**Part G · Stage 2, the board, the operator's page.** `bin/naiad stage2` (`clock/stage2.py`) prints the five conditions of the test-network week as HOLDS, FAILS or NOT YET. It only reads records: it starts nothing and asks no venue. The board gains the block `L-T · TEST NETWORK — MOCK DOLLARS`, which says NOT ARMED in a home never armed. The new alerts follow the law of alerts. `docs/OPERATOR.md` gains "The test network, step by step".

**Part J · The checkers.** Three readers, blind to the builders' notes, read the hand and the key, the desk's two books, and the door; what they found was fixed with a passing and a failing test, or is listed as not fixed in section 12.

## 3 · The hand

The hand is the one program that may sign, and the only one that reads the key. Pages are under `hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/`. Every read goes to `/info`, every signed request to `/exchange`, on the test network only. `A` stands for `"user":"0x…"`, the account's address.

**(a) The ten questions**

| question | page | the request as sent |
|---|---|---|
| STATE | `info-endpoint`, `…/perpetuals` | `{"type":"frontendOpenOrders",A}`; `{"type":"activeAssetData",A,"coin":…}` per listed coin, once a process; `{"type":"allMids"}`; `{"type":"clearinghouseState",A}` last |
| MIDS | `info-endpoint` | `{"type":"allMids"}`, then `{"type":"l2Book","coin":…}` of the first listed coin for the venue's clock |
| MARKET TABLE | `…/perpetuals`; `tick-and-lot-size` | `{"type":"meta"}`, and `{"type":"userAbstraction",A}` for the collateral mode; both once, at the start |
| FILLS | `info-endpoint` | `{"type":"userFillsByTime",A,"startTime":ms}` |
| FUNDING | `…/perpetuals` | `{"type":"userFunding",A,"startTime":ms}` |
| TRANSFERS | `…/perpetuals` | `{"type":"userNonFundingLedgerUpdates",A,"startTime":ms}` |
| ORDER | `exchange-endpoint` (Place an order; Expires After) | reads `clearinghouseState` (and `allMids` unless reduce-only), then the body below |
| STATUS | `info-endpoint` | `{"type":"orderStatus",A,"oid":"0x<name>"}`; if known, `userFillsByTime` for what it filled |
| CANCEL | `exchange-endpoint` (Cancel by cloid) | reads `orderStatus` and `l2Book`, then `{"action":{"type":"cancelByCloid","cancels":[{"asset":n,"cloid":"0x<name>"}]},"nonce":…,"signature":…,"vaultAddress":null,"expiresAfter":…}` |
| SET LEVERAGE | `exchange-endpoint` (Update leverage) | reads `l2Book`, then action `{"type":"updateLeverage","asset":n,"isCross":true,"leverage":1}` in the same envelope |

ORDER, worked by hand in `tests/fx4_hand.py` (fixture figures; clock stopped at t1): buy 0.00024 BTC, limit 88440.0, expiry ten seconds ahead. BTC is number 3 in the venue's table. Trailing zeros are not written; numbers travel as text.

```
{"action":{"type":"order","orders":[{"a":3,"b":true,"p":"88440","s":"0.00024","r":false,
"t":{"limit":{"tif":"Ioc"}},"c":"0x<name>"}],"grouping":"na"},
"nonce":t1,"signature":{"r":…,"s":…,"v":…},"vaultAddress":null,"expiresAfter":t1+10000}
```

The stand-in's answer in that fixture: `{"filled":{"totalSz":"0.00024","avgPx":"88018.0","oid":…}}`. Rows come 500 a page, 40 pages at most. Doubtful, because the pages are silent: whether fills and open orders carry our name (if not, the hand asks `orderStatus` by the venue's number); whether a withdrawal's fee is taken on top of its amount (the hand books amount plus fee); the wording of several refusals (marked INFERRED in `hand/shapes.py`).

**(b) Its short list (I30), as `hand/rules.py` enforces it before anything is signed**

1. Three kinds of action only: an order, a cancel by name, a leverage setting. Nothing else has a code path.
2. One of the five coins, and only where the test network lists it (not delisted); otherwise NO MARKET.
3. An order that fills at once or vanishes (`Ioc`), one order an action, grouping `na`, nothing beside it.
4. A name of 32 lower-case hexadecimal digits.
5. An expiry at most fifteen seconds ahead of the hand's clock and of the venue's last known clock.
6. Reduce-only, or worth no more than 1.1 × the keel's largest addition × the account's value. Worth is size × the larger of the hand's own mid and the limit. If the keel is off its seal or unreadable, only reduce-only is signed.
7. Leverage exactly 1, cross.
8. The cap: 400 signed requests in a UTC day, counted from the wire log.

A size or price off the venue's grid is refused, never rounded. What fails is not sent; the answer says REFUSED BY THE HAND and which rule.

**The way out's reserve of weight.** The hand stops at 900 a minute. The 250 between 900 and 1150 are kept for its own first two readings and for the questions the desk marks as the operator's flatten. Nothing passes 1150; the venue's page allows 1200.

**(c) Its limits**

- The key: ten seconds for both keychain items together; past it, KEY ABSENT.
- A request: five seconds for the whole of it. A signed request is never sent twice. A read may be asked once more only when a kept connection had closed before any answer.
- Weight: 900 a minute, kept in `logbook/.hand.weight`. At the limit the hand waits up to three seconds, then gives silence and sends nothing.
- Silence is: no answer in five seconds; an answer that is not HTTP 200; an answer the hand cannot read; the hand's own weight limit. It is never guessed. After a signed request, silence means the request may or may not have arrived.
- HTTP 429 is "asked too often", passed on as that; the desk ends its tick on it.

**(d) Its interpreter**

`~/venvs/naiad-hand`, Python 3.12.14 (CPython, macOS arm64). Built with `pip install --require-hashes --no-deps --only-binary :all: -r hand/requirements.lock`. The lock pins 30 packages, one version and one sha256 each (no package has a second hash). Lock sha256 `0631cf51…ca65b2a0` (whole in section 13).. The library is `hyperliquid-python-sdk` 0.24.1, compared file by file with tag `0.24.1` (commit `4e436273ab1bec32ca9cd78918f203daaf4fc0a5`): ten files SAME, none missing, none extra (builder's report). The hand uses the library's signing module alone.

| package | version | sha256 of its file |
|---|---|---|
| annotated-types | 0.8.0 | f072f4d804ea359e4eaf198b1af7a8b0943881a87f31bb764f8bf219bb9419e0 |
| bitarray | 3.13.0 | bd30af69a67d73803ca2685ade8807796413edd5050e27003c466518834fdac3 |
| certifi | 2026.11.20 | 7422df25243767b9877031a2248cb14d09ddac9beee846f4cef3d5c9191d488f |
| charset-normalizer | 3.5.3 | 92bf85ecec3ad6374ae50d870bd1deb34de12bc1158b5fd09036d4c435c6f58c |
| ckzg | 2.1.8 | 98abe138d79886e3e1fbbaf05cdf0702a4351f242ad1a8b4802343c7ba149faa |
| cytoolz | 1.2.0 | 8750d01346b2daee5084766b5b0e306c105e877b8bbe74a8e68682c4c29bbebc |
| eth-abi | 6.0.0 | 05ad63b50bd5448cfac0079b3cc5464de7464b4336a2496bf368d5808c7f9e9f |
| eth-account | 0.13.7 | 39727de8c94d004ff61d10da7587509c04d2dc7eac71e04830135300bdfc6d24 |
| eth-hash | 0.8.0 | 523718a51b369ab89866b929a5c93c52978cd866ea309192ad980dd8271f9fac |
| eth-keyfile | 0.8.1 | 65387378b82fe7e86d7cb9f8d98e6d639142661b2f6f490629da09fddbef6d64 |
| eth-keys | 0.8.0 | a7b94222638cccbdf2b5dae5c365d883a96826d82bb0faeb56baa65375f514ae |
| eth-rlp | 3.0.0 | 32f355261c36ad2c369db098170f873123795667e50d496b034f369e2c9d2346 |
| eth-typing | 6.0.0 | ee74fb641eb36dd885e1c42c2a3055314efa532b3e71480816df70a94d35cfb9 |
| eth-utils | 5.3.1 | 1f5476d8f29588d25b8ae4987e1ffdfae6d4c09026e476c4aad13b32dda3ead0 |
| hexbytes | 2.0.0 | 5425bd7ac83cdd9791c13a5bf97cfe9b9609a304b1ef3ab146adfd50de06cf0e |
| hyperliquid-python-sdk | 0.24.1 | 72c23a7bec967f31d4091e120693199549bbadbe4197dd2716906bb407b99552 |
| idna | 3.22 | 31a31af1332d71003834bba75d6ace36b5c68932a27e803d745d3fb0e78988e4 |
| msgpack | 1.2.4 | 112933726919f4239646cca9572e2c2fa5626358c670da8440aac09403100a48 |
| parsimonious | 0.10.0 | 982ab435fabe86519b57f6b35610aa4e4e977e9f02a14353edf4bbc75369fc0f |
| pycryptodome | 3.24.1 | 558b9233ff2afb42f92115ae9b4414d08c0e567790619e878cf72947d7c38a11 |
| pydantic | 2.14.4 | 653a2ad9f6d8858529c77c72717d0ea991d6c6837fe683246b2f4b2bbfc3fadc |
| pydantic-core | 2.50.5 | a9bcf23628860d5a90cacdc188ee3b7d0547a38eb985214f03e7002a6ca0e558 |
| regex | 2026.12.25 | dfcd4e3406dd120d3a76afbce3feee413e3d285076e3592ec249fd47f1f645a1 |
| requests | 2.34.2 | 2a0d60c172f83ac6ab31e4554906c0f3b3588d37b5cb939b1c061f4907e278e0 |
| rlp | 5.0.0 | 9525fb895d3a6540b7401eadd11c1b64740a5eccb82e543ac7e9735d319b0977 |
| toolz | 1.2.0 | 890f820b1cb8152785aaf9386d8707770110809035800985ca65cb24ce1120ef |
| typing-extensions | 4.16.0 | 481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8 |
| typing-inspection | 0.4.5 | bc210535442b39e1bf2805e0c7a17dfd6a4ace760c84c7f7d16245d23a6b1c39 |
| urllib3 | 2.8.1 | 12e17a1ecf5a4b92c85b50e43c624b039033bf0ffadb98f77cd8e53fa57b0435 |
| websocket-client | 1.9.2 | e1a673830a9c7bfa47b1cd3d5e4178f4c9651d80a4eab02c9c23a1c3ec6250ce |

## 4 · The venue's own answers

**The public reads** (test network, `/info`, 2026-12-26 17:35 UTC; no address of anyone's asked about; all HTTP 200).

- `meta`, the market table: 213 markets. A coin's number is its place in the list.
- `allMids`: one flat list of 3,543 names, each with a mid as text. Only 213 are perpetuals. It gives a number for delisted ZEC too, so a mid there is no proof of a market.
- `l2Book` of BTC: 20 levels a side, stamped with the venue's clock. Best bid 49370.0, best offer 49381.0, 0.60759 BTC at each.

| coin | listed on the test network | number | lot (szDecimals) | largest leverage |
|---|---|---|---|---|
| BTC | yes | 3 | 5 | 40 |
| ETH | yes | 4 | 4 | 25 |
| SOL | yes | 0 | 2 | 10 |
| NEAR | yes | 54 | 1 | 20 |
| ZEC | named, but marked `"isDelisted":true` → **NO MARKET** | 193 | 0 | 3 |

Only BTC's book was read, at one moment. The test network's prices are its own.

The first 300 characters of each raw answer, read again live by F-E4-11, are in the transcript.

**The keyless proof** (`research_outputs/engine4/KEYLESS_PROOF.json`), sent 2026-12-26T18:45:43Z.

A key was made in memory and never written; it owns nothing. With it the hand's own signing code signed one order and one cancel by that order's name. Each was sent once to the test network's order address.

- The order: buy 0.00021 BTC, limit 49753, fill-or-vanish, expiry about ten seconds ahead. The mid read was 49629.5, so the order was worth about 10.42 mock dollars.
- Order: HTTP 200. Cancel: HTTP 200. The venue's words, the same both times:
  `{"status":"err","response":"User or API Wallet 0xFEf0618013Cea6fD27313430b5B2dabe26E98dA9 does not exist."}`
- The address the venue names is the throwaway key's own, both times. Verdict: **HOLDS**.

What it proves: the signature is well formed and recovers to its signer, for an order and for a cancel, in the shape the hand sends. What it does not prove: any answer of the venue to a key it knows. No fill, refusal by rule, status, cancel of a live order or leverage setting has been seen from the venue itself; those shapes rest on its pages and on the stand-in until the probe.

## 5 · The key's custody

**Where it lives.** Two items in the operator's login keychain, made by the operator at a hidden prompt: `naiad.testnet.key` (the trade-only key) and `naiad.testnet.account` (the account's address). No file of the engine holds either. The hand reads both at each start with `/usr/bin/security`, by absolute path, with no shell, inside one limit of ten seconds. Past it: `KEY ABSENT`, and nothing is sent.

**Who can read such an item on this Mac.** Any program run under the operator's login that calls the system's tool, and macOS asks no one. A later builder session is among them: it is held back by its contract and by no wall. This custody is accepted for mock dollars. It is decided again before money.

**What the hand does so the key stays home.**

- The key is in no argument and no environment of any process. The keychain's tool is given the item's name, and `PATH` and `HOME` only.
- The desk starts the hand with an environment made for it (a fixed `PATH`, `HOME`, the engine's own switches) and with `-B -E -s`: no Python variable is honoured, no user site folder.
- No compiled file is written or read; one found beside the hand's code stops the start.
- No core file. The TLS key log is turned off.
- The key and the address live in one object, the Holder. It signs and asks the venue; it offers no way to read either back.
- Every text that leaves the hand is struck first: the key, either half, both addresses become `[struck out]`. The hand's error output is dropped by the desk, never written.
- In a scratch home the hand reads only items named `naiad.fixture.…`; given the operator's names there, it refuses to start.
- One other child runs at each start: `file -b` on the interpreter, started by the signing library before any item is read. It is found in `/usr/bin:/bin` only.

**The search that found nothing (F-E4-5).** A fixture key, a scripted day in scratch against the stand-in: fills, two refusals (one naming an address), the desk killed twice, an error inside the hand whose text carried the key, a hand cut at its limit. Then a search for the key, each half, the account's address and the key's own address, as text in any case and as raw bytes. Figures are from the builder's run; the final pass was GREEN:

| searched | found |
|---|---|
| files of the scratch home, the wire log, alerts, the transcript, everything printed: 218 files, 975,270 bytes | nothing |
| arguments and environments of 53 processes and 116 children | nothing |
| what the desk's processes read from the hand (52,812 bytes) and the strings alive at their exit (25 scans) | nothing |
| **red leg:** a scratch copy of the hand with the strike taken out | the key, both halves, the address |

With the item absent, unreadable or holding a word that is no key: `KEY ABSENT`, nothing signed, one alert, and `flatten` names the venue's own screen.

**This session's keys.** Only fixture keys made here, under `naiad.fixture.*` names, each made and removed by its fixture. The operator's two names were never given to the keychain's tool.

**Not tested, because it needs the operator's key.**

- The reading of the operator's items under the timer (`launchd`). Practice items were read from a terminal and from programs started without one, never from the timer's own background session.
- Every answer of the venue to a key it knows.
- The unified collateral mode is not built: `arm testnet` refuses it.

**Doubtful.** A write straight to a descriptor is caught only where the harness holds the pipe. A desk killed from outside leaves no exit scan.

## 6 · Arming and the probe

**`arm testnet`.** Typed at a terminal. Before it asks, it only reads, and says: both items are there (never shown); the venue answers for the account; the collateral mode and the value the desk will size on; which coins are listed; whether the account already holds a position or an open order (those coins are frozen until `release`). Then the read-back: TEST NETWORK, MOCK DOLLARS, the book, the keel's and the hand's limits, when it lapses in Buenos Aires time. Nothing is signed before `yes`. After `yes` the order is recorded and the first act is SET LEVERAGE 1× for the listed coins, read back; then L-T's OPEN page.

- It refuses before any question: `NO COLLATERAL ON THE PERPETUAL SIDE`, `COLLATERAL MODE NOT BUILT`, `KEY ABSENT`.
- A key the venue does not know, or an expired one, shows only at the first signed request. The command then records a `disarm` itself and says why.
- It lapses at a bell: 14 days unless `--days N`, 30 at most. One alert the day before, one when it has lapsed.
- `disarm` acts at once and asks nothing. A run of the test-network desk at work is ended by it. It closes nothing; `flatten` does.
- `arm` alone, `arm` with any other word, and `live` print `NOT BUILT`, exit 2.

**The read-backs as typed in scratch.** Copied from `docs/OPERATOR.md`; fixture F-E4-17 compares those examples with a scratch run. The figures are a stand-in account of 1,000 mock dollars, on a pretended clock. `…` marks lines left out.

```
~/NaiadEngine/bin/naiad arm testnet
BEFORE YOU ARE ASKED — read only; nothing was signed, and nothing shows the key or the account's address:
  Items:   both keychain items are there, and the hand could read them.
  Venue:   a stand-in for the venue on this Mac (scratch only) answers for that account.
…
  Holds:   the account holds no position and no open order in the five coins.
…
  This lets orders go to the venue's test network, so it waits for your yes.
…
Type yes to record it, anything else to drop it: yes
Recorded: order D00001 in ORDERS.jsonl.
First act: SET LEVERAGE 1× asked for BTC, ETH, SOL, NEAR; read back from the venue: 1× on BTC, ETH, SOL, NEAR.
  The test-network book L-T is open (page 1 of logbook/DESK_T.jsonl) with the account as found.
```

```
~/NaiadEngine/bin/naiad probe testnet
…
  Coin:   BTC — the first of BTC, ETH, SOL that the test network lists and in which the account holds nothing.
…
Type yes to record it, anything else to drop it: yes
Recorded: order D00002 in ORDERS.jsonl.
…
  (1) a small buy as the desk would send it: the venue's words for a fill, its fee, its clock
      sent: buy 0.00024 BTC at 48,419 (worth 11.59 at the mid of 48,299)
…
THE PROBE ENDED FLAT: the account holds no BTC. 7 order(s) sent; booked on page 3 of logbook/DESK_T.jsonl (kind PROBE); the books equal the venue's records.
```

**The probe's eight questions.** Answers are the stand-in's, in F-E4-10.

| # | question | what it sends | the stand-in answered |
|---|---|---|---|
| 1 | a small buy as the desk sends it | a buy of about 12 dollars | FILLED; fee 4.50 bps; the venue's stamp |
| 2 | the same name again | the same order, a new expiry | "Client order id already used." |
| 3 | a closing order under 10 dollars | a reduce-only sell of about 6 dollars | "Order must have minimum value of $10." |
| 4 | reduce-only, larger than the position | a reduce-only sell, one lot more than held | "Reduce only order would increase position." |
| 5 | an expiry that has passed | a buy with its expiry one second behind | "Action already expired" |
| 6 | a price where nothing can fill | a buy 5 % under the mid | "Order could not immediately match against any resting orders." |
| 7 | the status of a name never sent | no order: a status question | unknownOid |
| 8 | what the records say of each | no order: status and fills by name | a status and fill rows per name |

With the stand-in switched to its other answers, the repeated name filled twice, the small close filled, and question 4 was trimmed to what was held; the books stayed equal.

**Its limits.** No order worth more than 15 mock dollars. One coin: the first of BTC, ETH, SOL in which the account holds nothing; it refuses if all three are held. Only while armed, at a terminal, after `yes`. Never by itself, never twice in a UTC day. It ends flat and says so, or says what is left and raises an alert; `flatten` remains. Its fills and fees are booked on a page of kind PROBE, so no coin is frozen. The venue's words stand in `ledger/PROBE.jsonl` and `status/PROBE.md`.

**Not tested.** The probe never ran under a real clock, and never against the venue. Every real answer waits for the operator's key.

## 7 · The desk through the hand: what differed from the pretend exchange

All seen in scratch, against the stand-in; nothing with a key the venue knows.

| The difference | What the desk or the hand does about it |
|---|---|
| A coin can be unlisted: the test network lists BTC, ETH, SOL, NEAR and not ZEC | NO MARKET: never traded, never frozen, target not taken; said on the page, also on a FLATTEN page; alert `deskT-nomarket:<coin>` |
| The venue refuses in its own sentences | The hand's table turns each into a cause; some rows are INFERRED, not from a page. A sentence with no cause of ours is `venue_other`, its words kept, addresses struck out |
| New causes from the hand | `key_absent`, `unknown_signer`, `cap`, `not_ready`, like `rate_limit` and `key_expired`, end the run with a daily alert. `hand` (the hand's own refusal): one alert, that coin left, no second try, other coins go on |
| The hand is a second lock | With the desk's checks switched off in a fixture the hand still refused: an expiry more than 15 seconds ahead of its clock or the venue's, and an addition worth more than the guard (1.1 x the keel's largest addition x the account). 400 signed requests a UTC day, cancels and leverage included |
| The action carries the venue's own expiry | An order lives ten seconds; the hand gives a cancel and a leverage setting ten seconds of its own. An expiry already passed is sent (the probe's question 5) |
| Names travel as client order ids | 32 hex characters, the book inside the name: in F-E4-9 the two books shared no name. A sent order is found again by name, never resent |
| Funding is paid on the oracle price (the pretend exchange: on the mark) | Booked as the venue paid it; the desk recomputes nothing |
| An order's answer bears no fee and no time | The fee comes from the fill's row; a filled size is the sum of that order's rows. Rows not yet adding up: silence |
| The venue counts weight (1200 a minute) | The hand stops at 900, waits up to three seconds, then gives silence. 900 to 1150 is kept for its hello and a typed flatten's questions |
| Collateral modes | Standard (and "never set") built: the perpetual side alone counts. Unified, portfolio margin and any unknown word: COLLATERAL MODE NOT BUILT, `arm` arms nothing |
| Leverage may be isolated or not 1x | The opening asks 1x for listed coins. An isolated coin reads as 0, so additions stop |
| Record lines can show late, or be of a type we do not know | See section 8 |
| The pages are silent; the stand-in has a switch for each; the probe settles them | The same name sent twice; a close under the 10-dollar minimum; a reduce-only order larger than the position; the words for an expired action; whether fill rows carry the name |

**ENGINE-3's fixtures 4 to 13 on a venue (F-E4-7).** Ported, with red legs: all ten. Not ported, and why:

| Old fixture | Left out | Why |
|---|---|---|
| 4 | "stale from the second reading", "MIDS alone old" | the stand-in's stale rule covers every reading of its window |
| 5 | the twenty-first kill; two legs under the watch's commit | the first is held by the fixture's part on old fixture 7 |
| 7 | a name used twice | the probe's ground |
| 8 | `risk 0.5` between bells | bare homes plant the shadow's page (join4 shows it once) |
| 9 | twin, shadow, replay | paper books never reach a hand |
| 10 | the twin disagrees; code differs from its commit | need a living twin; need a home that is the engine's own folder |
| 12 | "POSITION is the drift alone" | L-T's row holds EXECUTION alone. Six bells here; the fortnight is F-E4-8 |
| 4, 5, 7, 8, 11 | ENGINE-3's fix-round legs | stay in the old suite, against L-0 |

## 8 · The accounts against the venue's records

**What is compared.** At every close of L-T the desk asks the hand for the venue's fills (each with its fee), funding payments and transfers, and holds them against its own books line for line, both ways, to the venue's last digit. Apart from that, the desk's own sum at a reading is held against the venue's account value with that reading's marks, to half a cent.

**Where the verdict lives.** In the closing page's `books`: equal or not, how many differences, the first one.

**What a difference does.** The next start reads the last page. Not equal: nothing new is added in that book; reductions and `flatten` go on; alert `deskT-books` once, then once a day. Equal again: additions return. A line the venue shows late is booked on the page that finds it, and that page says not equal. A line of a type the hand does not know is booked and moves nothing.

**The look-back.** Each close reads from a day behind the last equal page. The first page of each UTC day reads seven days. `rows` reads from the opening.

**The gap ledger.** L-T's daily row names EXECUTION alone: what each fill cost against the test network's mid of its reading, and its fee. The probe's cost stands apart as PROBE. Fills under a name on none of the desk's pages, and fills with no name, are counted apart and are not the desk's. No result of L-T is set beside the shadow's.

**Scratch figures (stand-in, mock dollars).**

| Fixture | What it showed |
|---|---|
| F-E4-8 | 84 bells, 84 closing pages; 52 fills, 1212 funding rows, 2 transfers equal line for line. A line hidden on either side stopped additions, let the reduction through, alerted once per loss. Red legs: a fee left off one fill, funding's sign turned, the comparison off |
| F-E4-15 | 300 bells: 163 fills and 4316 funding payments, line for line, 0 differences |

These counts are from the builders' runs; the final pass was GREEN on both.

**What stays open.**

- A line more than a day late is found on the next UTC day's first page, not at the next bell: additions can go on for up to a day.
- A line more than seven days late is booked by no page. `rows` alone says so.
- A withdrawal's fee: the venue's pages do not say whether it is on top of the amount. The hand books amount plus fee, as the stand-in does. If the venue differs, the first close says so and additions stop.
- `fee_token` is never read: a fee is taken to be in USDC.
- `rows` grows with the book's age. On an old book it can meet the hand's weight limit; it did once in a 300-bell scratch run.
- The hand's reading past 500 rows was not tested.

## 9 · Stage 2's five conditions, and the day it can first be judged

`bin/naiad stage2` prints five lines from the records. It writes nothing, starts nothing, reads no key, asks no venue. Each line says HOLDS, FAILS or NOT YET, with its counts. FAILS as soon as one count is against a line. HOLDS only once the window has closed (line 5 can hold earlier). A record that cannot be read FAILS its lines. The verdict is the reviewer's; it authorizes nothing.

**The window.** It begins at the first bell L-T ticks at or after the first `arm testnet`. Day 1 is the first UTC midnight strictly after that bell. The window is days 1 to 7: 42 bells. Nothing before day 1 is counted.

| Line | How it is counted |
|---|---|
| 1 BOOKS EQUAL THE VENUE | Each of the seven days: every closing page of the day says equal. A day with no page is read by the first later page; with none, it is "not read" and the line stays NOT YET |
| 2 NO ORPHAN, NO DOUBLE | A fill in the five coins with no name, or a name on no INTENT page of L-T; a name sent twice (wire log or pages); an order of ours found open. The probe's own repeated name is listed apart, not against the line |
| 3 THE BOOK FOLLOWS, OR SAYS WHY | At each attended bell, each coin within one lot of its target, or the page names the cause. A bell with no page is not against the line |
| 4 EVERY FAULT SPOKEN | Every refusal, silence and ended run has its line and an alert of its kind that UTC day; no test-network alert said again within the hour. A refusal the probe asked for needs no alert; a silence, or a cause that ends every run, on a probe's page does |
| 5 THE WAY OUT, ONCE | The first `flatten` typed in the window; L-T flat on its page, or on the first later run in which the venue answered; then `resume`. FAILS if that first answered run still holds. Dust is a holding |

**The first day.** Not before the operator arms. Armed on day D (UTC) with a bell of D ticked: the window is D+1 to D+7 and closes at 00:00Z of D+8. Example: armed on 2026-12-27, first bell that day, judged from 2027-01-04T00:00Z. If L-T's first bell is a bell of D+1 (the 00:00 bell too), all moves a day.

**Doubtful.** Line 3 can hold with few bells attended. Line 1 never leaves NOT YET if the last days have no page. For a fault in the wire log alone, any test-network alert of that day counts. Line 4's probe rules were tested on hand-made records only.

## 10 · The operator's errands, in order

Nothing below was done by the builder. The full text is in `docs/OPERATOR.md`, "The test network, step by step". Steps 1 and 2 come before 3; step 4 straight after 3.

**0 · On the venue's own screen** (this session could not see it). A test-network account with mock dollars on the perpetual side; the account in the standard collateral mode, not the unified one; a trade-only key (the venue's API or agent wallet) approved for it. Keep the key and the account's own address at hand.

**1 · The two keychain items, at a hidden prompt.** In Terminal:

    /usr/bin/security add-generic-password -a "$USER" -s naiad.testnet.key -w
    /usr/bin/security add-generic-password -a "$USER" -s naiad.testnet.account -w

Each asks `password data for new item:` and `retype password for new item:`. Paste the key (then the address) at both. Nothing appears while pasting. Never write the key after `-w`.

**2 · Check they exist, without showing them.**

    /usr/bin/security find-generic-password -s naiad.testnet.key
    /usr/bin/security find-generic-password -s naiad.testnet.account

Seen: about twenty lines, among them `"svce"<blob>="naiad.testnet.key"`. None is the key. Never add `-w` or `-g`.

**3 · Arm.**

    ~/NaiadEngine/bin/naiad arm testnet

Seen: `BEFORE YOU ARE ASKED — read only; …`, then `ARM — TEST NETWORK, MOCK DOLLARS: …`, then `Type yes to record it, anything else to drop it:`. Type `yes`. Seen: `Recorded: order D… in ORDERS.jsonl.` and `First act: SET LEVERAGE 1× asked for BTC, ETH, SOL, NEAR; …`. A line beginning `REFUSED:` or `THE ARMING WAS UNDONE BY THIS COMMAND` means not armed; it says why.

**4 · Probe, straight after, before the first bell.**

    ~/NaiadEngine/bin/naiad probe testnet

Type `yes`. Up to about two minutes. Seen: eight blocks, then `THE PROBE ENDED FLAT: …`, or `THE PROBE DID NOT END FLAT — LEFT: …` (then type `flatten`). Send the builder `~/NaiadEngine/status/PROBE.md`.

**5 · Read the board's new block, and stage 2.**

    ~/NaiadEngine/bin/naiad status
    ~/NaiadEngine/bin/naiad stage2

Seen in `status`: the block `## L-T · TEST NETWORK — MOCK DOLLARS`, with `ARMED — order D…`, `the key in the keychain: YES` and `books against the venue's records: EQUAL`. Seen in `stage2`: five numbered lines, each `NOT YET` at first.

**6 · Within stage 2's seven days: flatten once, then resume.**

    ~/NaiadEngine/bin/naiad flatten
    ~/NaiadEngine/bin/naiad resume

Seen first: `THE TEST-NETWORK BOOK (test network, mock dollars) was flattened by this command: …`.

**7 · Disarm, when done.**

    ~/NaiadEngine/bin/naiad disarm

Seen: `DISARM — TEST NETWORK: from this moment no order goes to the venue's test network. …`. It closes nothing: type `flatten` to close what L-T holds.

**8 · Take the key away, and revoke it.** After `disarm` and `flatten`:

    /usr/bin/security delete-generic-password -s naiad.testnet.key
    /usr/bin/security delete-generic-password -s naiad.testnet.account

Seen, each: `password has been deleted.` Then remove the API wallet on the venue's own screen: deleting the item does not end the key at the venue.

**If a bell after arming raises a `KEY ABSENT` alert:** type `disarm` and tell the builder. The keychain's answer under the timer is the one thing here never tried.

## 11 · Fixtures

A green leg holds. A red leg is a deliberate break that must be seen to fail. Results are from the one pass on committed code `2ec2622`: 17 of 17 GREEN, 503 green legs, 125 red legs.

| # | name | what it shows | red leg(s) | result |
|---|---|---|---|---|
| 1 | The old record and the old suite | ruler, bridge, two-ways, gate's records, `stage1`, seal and sizing unchanged; ENGINE-3's nineteen rerun | a byte added to the ruler; a planted RED verdict; an unexplained failing leg | GREEN · 1231 s |
| 2 | The hand's wire, by hand | ten questions beside the venue's shapes; five kinds of answer | a price with one figure too many | GREEN · 2 s |
| 3 | The hand signs | the stand-in recovers the fixture key's address; test-network mark; numbers never repeat | mainnet's mark; one changed character; a number from the clock alone | GREEN · 3 s |
| 4 | Two locks | the hand refuses everything off its list and sends nothing | list removed: each goes out; addresses widened; the hand's start as first built; no reserve | GREEN · 14 s |
| 5 | The key stays home | key and address in no file, print, argument or environment | a hand that prints its error leaks the key | GREEN · 82 s |
| 6 | Not armed, nothing sent | no signed request before `arm`, after `disarm`, after the lapse | a desk that does not ask if armed; `disarm`, the reader and the probe as the gate had them | GREEN · 35 s |
| 7 | The desk through the hand | ENGINE-3's fixtures 4 to 13 on L-T, the hand, the stand-in | as there: no wait, five tries, no guard, no funding booked, others | GREEN · 173 s |
| 8 | Books against the venue's records | a fortnight, every line to the last digit; Part J's repairs | a fee left off a fill; comparison off; cancel taken out; each repair out | GREEN · 90 s |
| 9 | Two books, one desk | each book's records its own; one failing leaves the other's bytes | names made without the book; L-0 started first | GREEN · 69 s |
| 10 | The probe, dry | eight questions; at most 15 dollars; ends flat or says what is left | a probe that books nothing leaves the coin frozen | GREEN · 24 s |
| 11 | The keyless proof and the public reads | three live reads; the proof's record verified again | a table cut short; one character changed; another address; one field out of place | GREEN · 2 s |
| 12 | The interpreter apart | `~/venvs/naiad` as at the gate; the hand's built from the lock; engine never imports the library | gate list bent; a hash changed in the lock; an engine process that imports it | GREEN · 22 s |
| 13 | No mainnet | every address listed; no mainnet order address; one word, `testnet` | a planted mainnet address is named | GREEN · 12 s |
| 14 | Stage 2's five lines | 42 bells, counts worked by hand | doubled name, orphan fill, a cent, a coin off target, no `flatten`, an alert repeated | GREEN · 179 s |
| 15 | Stateless and same twice | 300 bells, one process and a new one each run: same bytes | an engine given a memory; the wall clock on a page | GREEN · 1182 s |
| 16 | The add-ons cannot hurt, and build aside | nine faults leave the twin, shadow and L-0 alone; RED build not promoted | promote reading every transcript GREEN, or the last summary only | GREEN · 72 s |
| 17 | The operator's page is true | the page's commands typed at a pretended terminal; screens match | a page line changed; a secret on the command line | GREEN · 16 s |

### ENGINE-3's nineteen on the new code

Run inside F-E4-1. Sixteen GREEN: F-E3-2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18. Three superseded, each named in the code with its reason; any other failing leg turns F-E4-1 RED.

- **F-E3-1**, one leg: "byte-identical since the gate" names ENGINE-3's gate (`52c4b8f`). The service's timer has committed its own records since. F-E4-1 runs the same check against this session's gate, `b534118`.
- **F-E3-14**: it asserted the engine holds no hand on a venue. Parts B, C and D build one. Replaced by F-E4-13, F-E4-6 and F-E4-12.
- **F-E3-19**: its build-aside half hands the promotion tool ENGINE-3's transcript, which the tool now refuses. Its add-on legs hold; then it raises. Replaced by F-E4-16.

### Two honest notes

- F-E4-11 does not send the proof again. It reads the record of the one sending (2026-12-26, 18:45Z) and verifies it offline. Only its three public reads are live.
- F-E4-12's rebuild leg asks the package index, so it needs the network.

## 12 · The checkers' findings, and every reading

Three blind checkers read and ran the code at `448c01e`. Three fixers repaired at `2ec2622`. Severity is the checker's own letter. The hand's checker found no severity-A finding: asked in any way it tried, the hand signed nothing off its list.

**The hand and the key**

| # | sev | finding | outcome | if not fully fixed |
|---|---|---|---|---|
| 1 | B | a planted compiled file replaces the hand's list | FIXED | |
| 2 | B | the hand ran with the desk's whole environment | FIXED | |
| 3 | B/C | the day's count and request number rest only on the hand's own two files | PARTLY | refused only while a torn stump remains; whole lines cut and the head rewritten still forget the count |
| 4 | C | a linked logbook lets one home write another's wire log | FIXED | |
| 5 | C | the hand's lock had no time limit | FIXED | |
| 6 | C | `$HOME`, not the user table, decided three things | FIXED | |
| 7 | C | a number too long is answered "failed inside" | FIXED | the strike still eats long numbers: kept blunt |
| 8 | C | the hand held a function that puts the key in an error's text | PARTLY | function removed; the scratch fault switch stays, holding no key |
| 9 | C | the keyless-proof tool had no "once" | FIXED | not exercised against the test network |
| 10 | C | fixture clauses with a thin leg or none | FIXED | the hand's fixer could not run F-E4-12; the door's fixer ran it GREEN |

**The door**

| # | sev | finding | outcome | if not fully fixed |
|---|---|---|---|---|
| 1 | A | `disarm` did not stop a tick in flight | FIXED | |
| 2 | A | a clock set back behind a `disarm` re-armed | FIXED | |
| 3 | A | the probe ran twice in one UTC day | FIXED | |
| 4 | B | the desk's `flatten` ran with no terminal | FIXED | |
| 5 | B | compiled files unseen by the committed-code check | FIXED | |
| 6 | B | a daily alert speaks twice at midnight; stage 2 line 4 then failed | PARTLY | stage 2 no longer counts it; the alert still speaks twice |
| 7 | B | a changed ruler held back `disarm` | FIXED | |
| 8 | A | an arm line planted in the order log arms | PARTLY | the seal holds no secret; see below |
| 9 | C | "in service" told by `$HOME` | PARTLY | three runners unchanged |
| 10 | C | two wrong-word forms said REFUSED | FIXED | |
| 11 | C | promote read the last of two summaries | FIXED | |
| 12 | C | stage 2 line 5 took any later flat page | FIXED | |
| 13 | C | a docstring did not match the code | FIXED | |
| 14 | C | `arm` asks `yes`, then undoes itself on an unknown key | ACCEPTED | the fixture's sentence says so |
| 15 | C | the account is read before the question only | ACCEPTED | its effect closed by 3 |
| 16 | – | fixture gaps (F-E4-14 line 4, F-E4-16) | FIXED | |

**The desk's two books**

| # | sev | finding | outcome | if not fully fixed |
|---|---|---|---|---|
| 1 | A | a ledger line of another type killed every later tick | FIXED | |
| 2 | A | a line shown over a day late was never booked | PARTLY | two windows, below |
| 3 | B | an unarmed flatten that met silence is not taken up | PARTLY | the alert now tells the truth; behaviour kept |
| 4 | B | the fee of a fill with no mid was dropped | FIXED | |
| 5 | B | a fill under an unknown name counted as the desk's | FIXED | |
| 6 | C | a withdrawal's fee left the books a dollar off | FIXED | for the stand-in's shape only |
| 7 | C | the page's cash was a running float sum | FIXED | L-T only; L-0 keeps its bytes |
| 8 | C | the probe's orders mixed into the row's counts | FIXED | |

**Totals.** 34 findings: 6 A, 9 B, 1 B/C, 17 C, 1 without a letter. 25 fixed, 7 partly, 2 accepted as built. Desk 3 is counted partly here; its fixer called it fixed by the sentence. The lead's twelve open items (hand 3, door 4, desk 5): eleven fixed, one confirmed sound as built.

### Not fixed, said plainly

- **Hand 3.** Someone who can write in the engine's folder can cut the wire log, rewrite its head, and so forget the day's count of 400.
- **Door 8.** The order log's seal holds no secret. A planted arm line is ignored only until the next run adopts it (five minutes at most in service). A rewritten head is not told apart.
- **Door 9.** The stop line, the backup and the timer still tell "in service" by `$HOME`.
- **Door 6.** A daily alert said at 23:57Z speaks again at 00:00Z.
- **Desk 2.** A line over a day late is found on the next UTC day's first page; additions can go on until then. A line over seven days late is booked by no page; `rows` alone says so.
- **Desk 3.** While not armed no run sends. A flatten that met silence must be typed again.
- **`rows` grows with age.** It reads every record since the opening. In one failed F-E4-15 run it met the hand's weight limit.
- **The way out's reserve.** A flatten starting with about 700 of weight used can lose a page, not its first orders. No end-to-end leg.
- **Desk 6.** The venue's pages do not say if a withdrawal's fee is on top.
- **By reading, left:** `fee_token` is never read; the desk-left alert speaks once a bell per coin; the hand's paging is untested against the venue; a flatten under a broken chain was not run.
- **Not tested:** L-T in the real service (it needs the operator's key); a lock held after a request is sent reads as silence; a tick killed by `disarm` leaves an INTENT without its CLOSE; one case of the next armed tick taking it up was seen, no more.

### Readings taken where the contract was silent

*The hand.* 1 Unified collateral mode is not built: the hand says NOT BUILT and `arm` arms nothing. 2 The hand refuses a key item holding the account's own key. 3 A pretended service cannot run the hand. 4 The cap of 400 counts cancels and leverage settings. 5 The expiry rule has an upper bound only. 6 A broken wire-log chain stops every signature. 7 The strike is wider than designed. 8 New scratch switch `NAIAD_ENGINE_HAND_SITE`, refused in service.

*The stand-in.* 9 Its refusal words are the pages' where given, ours elsewhere. 10 Funding prints come only from the script. 11 A reduce-only order over the position is refused unless switched.

*The desk.* 12 Books are compared exactly; the sum test keeps half a cent. 13 A late line is booked on the page that finds it; that start adds nothing. 14 L-T not armed does nothing, even for a flatten's leftover. 15 Other ledger types are booked as moving nothing. 16 ENGINE-3's exact line is kept in `desk/desk.py` for its old red leg.

*The door.* 17 The lapse is the last bell at or before typed + N days, 30 at most. 18 Re-arming replaces. 19 `disarm` is not held back by the committed-code check nor by the ruler. 20 `release` is read by both books. 21 Any word but `testnet`, a second word included, is NOT BUILT.

*The probe.* 22 A killed probe counts for its day. 23 Orders are about 12 dollars. 24 Its leftover alerts once, then daily.

*Stage 2 and the board.* 25 Day 1 is the first UTC midnight after the first bell ticked armed. 26 Bells with no page are "not attended", not against line 3. 27 A wire-only fault takes any test-network alert that day: loose. 28 The never-armed board carries three fixed lines.

*Fixtures.* 29 F-E4-11 reads the record of the one sending. 30 A cut desk is held against a home whose clock moved the same 90 seconds. 31 Helm commands in F-E4-15 call the helm's functions, not the pty. 32 Extra files in `research_outputs/engine4`: `KEYLESS_PROOF.json`, `VENV_NAIAD_AT_GATE.sha256`. 33 `PROGRESS.json` lacks its ten-minute lines from 18:38Z to 21:53Z on 2026-12-26: the lead malformed the file; repaired.

## 13 · File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/reports/BUILD_2026-12-26_ENGINE4.md` | yes | yes | by publish() | by publish() | git + remote | under 64,000 B · 0.40 % |
| `exchange/queue/2026-12-26_ENGINE4_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 46,4xx B · 0.29 % |
| `exchange/status/LEDGER_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | about 185,000 B · 1.15 % · **FLAGGED** (over the trip-wire before this session) |
| `research_outputs/engine4/{PROGRESS.json, RULINGS_2026-12-26.md, FIXTURES_ENGINE4.txt}` | yes | yes | one commit before publish | with this publish | git + remote | n/a, not synced |
| `research_outputs/engine4/{KEYLESS_PROOF.json, VENV_NAIAD_AT_GATE.sha256}` (not in the manifest: the inputs F-E4-11 and F-E4-12 read) | yes | yes | the same commit | with this publish | git + remote | n/a |
| `_reviewer_box/engine_mirror/4e5fb76/` (154 files) and `…/b534118/` (the gate's, 110 files) | yes | no — git-ignored | never | never | copied from `~/NaiadEngine` | n/a |
| `~/NaiadEngine/` code: `hand/`, `standin/`, `desk/`, `helm/`, `clock/`, `bin/`, `docs/OPERATOR.md`, `hand/requirements.lock` | yes | its own repository | 4e5fb76 | never — no remote, by contract | local git + the daily set | n/a |
| `~/NaiadEngine/` records that existed at promotion (47 files) | yes, same sha256 | its own repository | by each run | never | local git + the daily set | n/a |
| `~/NaiadEngine/` `logbook/HAND.jsonl`, `logbook/DESK_T.jsonl`, `ledger/DESK_T.jsonl`, `ledger/PROBE.jsonl`, `status/PROBE.md` | not yet — written only once the operator arms | — | by the run that writes them | never | local git + the daily set | n/a |
| `~/venvs/naiad-hand/` (the hand's interpreter) | yes | no | no | no | rebuilt from `hand/requirements.lock`, hashes required | n/a |
| `~/venvs/naiad/` | yes, unchanged | no | no | no | — | n/a |
| `~/NaiadEngine.backups/before-ENGINE4_938afd2.bundle` (the restore point) | yes | no | no | no | itself; one file, 925,280 B | n/a |
| `~/NaiadEngine.build/` | no — removed after promotion | — | its commits are in `~/NaiadEngine` | — | — | — |
| `~/Library/LaunchAgents/com.naiad.engine.watch.plist` (the timer) | yes, loaded, untouched | no | no | no | a copy in each daily set | n/a |
| keychain items `naiad.fixture.*` | no — each removed by its fixture | — | — | — | — | — |
| the LaCie volume | not read or written by this session | — | — | — | — | — |

By sha256:

| file | sha256 |
|---|---|
| `research_outputs/engine4/FIXTURES_ENGINE4.txt` | `2ae714f5d8421fbb01e5c125f607744f24703dbc882cdf9c59d3cb4dcb7d6bff` |
| `research_outputs/engine4/RULINGS_2026-12-26.md` | `1245af3c19c817a02cbc5dafb8786f8e3fe2948921613a7be4747b5f87337706` |
| `research_outputs/engine4/KEYLESS_PROOF.json` | `be11b3504e403ebcb93cd9e1f24305ba28a4265b67ea958c101c2054c4ae50b1` |
| `research_outputs/engine4/VENV_NAIAD_AT_GATE.sha256` | `28e3d7fae81ef706e907b888258f1c531dcdd4ee9313fafc3c06090838507a82` |
| `hand/requirements.lock` in service | `0631cf51809d4bcf0967c2585b1a5404f4abc37962333c2a94f75b21ca65b2a0` |
| `keel.json` in service, unchanged | `a06d1a269401d8a53ef27b5ce0adb9f8d9617439e46bd9a2c2f37ccf7dc35250` |
| the contract as received | `64fda4a4eb33e2aea738d330d5d649971959b10f6c4b14c8f2cf0ff149190acc` |

## 14 · STATUS

Appended in the same act to `exchange/status/LEDGER_APOLLO.md`:

```
=== STATUS_APOLLO — 2026-12-26 — ENGINE-4 · THE VENUE'S HAND, ON THE TEST NETWORK ===
NOW: the engine in service holds a hand that can sign for the venue's test network and a second desk book for mock dollars; nothing is armed, no key of the operator's exists on this Mac yet.
LAST EVENT: ENGINE-4 built aside, promoted to ~/NaiadEngine at 4e5fb76 (from 938afd2) at 01:25:37Z on 2026-12-27; exchange/reports/BUILD_2026-12-26_ENGINE4.md.
FACTS (max 6):
  [CONFIRMED] fixtures 17 of 17 GREEN in one pass on committed code 2ec2622; 503 green legs, 125 red legs seen to fail.
  [CONFIRMED] HAND SIGNS: the test network answered a keyless order and cancel by naming the throwaway key's own address, both times.
  [CONFIRMED] the test network lists BTC, ETH, SOL, NEAR and not ZEC (NO MARKET).
  [CONFIRMED] three blind checkers: 34 findings, 6 of rank A; 25 fixed, 7 partly, 2 accepted, each named in section 12.
  [CONFIRMED] promotion: verify ALL INTACT; 47 earlier files kept their sha256; the timer's next three runs: nothing due; restore point b938a52c….
  [CONFIRMED] NOT ARMED; ~/venvs/naiad unchanged (4,694 files); no fixture item left in the keychain.
PENDING: the operator's errands (section 10): the account and trade-only key on the venue's screen, the two keychain items, arm testnet, probe testnet; rulings on section 12's readings; the unified collateral mode; custody before money.
NEXT: the 04:00Z bell writes the board's new block; stage 2 can first be judged eight UTC days after arming; stage 1 day 1 is 2026-12-27.
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
