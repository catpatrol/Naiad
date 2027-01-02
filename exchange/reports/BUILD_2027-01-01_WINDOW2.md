# BUILD · WINDOW-2 · BUTTONS THAT ACT, BEHIND A FINGERPRINT — 2027-01-01

Contract `exchange/queue/2026-12-31_WINDOW2_APOLLO.md`, sha256 `c694125e3c90f884f1d4b345734638016dda49f5e2e012120076f5f479b3f235`.
Gate G0 `8cc0e48` (CASCADE-1's code, `14796ef`, with the timer's own records after it); the build's last commit in the copy `b5610b9`, in service as `6ae1aa7`.
Nothing here is money. This session enrolled no key on the engine in service, let no browser in, opened no window on it and typed no order.

## 1 · The answers, and what the operator must know first

| question | answer |
|---|---|
| Fixtures | **13 of 13 GREEN**, in one pass on `b5610b9`. It was the fourth full pass; the three before it were 12 of 13 (section 10) |
| In service? | **IN SERVICE `6ae1aa7`** since 2027-01-02 01:36 UTC (1 January, 22:36 Buenos Aires time); `verify`: ALL INTACT |
| The buttons | **BUTTONS ASLEEP** — no fingerprint is enrolled. Every button hands its command to Terminal, as before |
| Letting in | **ON from the promotion** — a browser shows nothing until it was let in with a word from Terminal. This is the one thing the operator meets at once (errand 1) |
| The cascade's control | **BUILT** — on the Setups tab and on a Scanner row; it hands over `cascade <COIN>` and `off`. None for the reach |
| Arming, as found | **ARMED**, as at the gate |
| Push | by `publish()`, after this document is written: the result is on screen |
| Restore point | `~/NaiadEngine.backups/before-WINDOW2_f406e8c.bundle`, verified, sha256 `e33a2661be8d58148bf9468b54e60d8f14dba53e289ff4a18a8dccd66f96479e` |
| Both interpreters | unchanged: nothing installed, removed or upgraded |
| Outside the contract | **three things this session did that the contract forbids**: items made in the login keychain by test programs, requests from test browsers to Google's update server, and twelve pictures overwritten and put back (below, h) |

**Stage 2's window was open at the promotion.** Of its bells, 2026-12-31 00:00 UTC ran on ENGINE-5's code; those from 04:00 UTC that day (slept through) to 2027-01-01 00:00 UTC fell to WINDOW-1's; from 2027-01-01 04:00 UTC to 2027-01-02 00:00 UTC to CASCADE-1's; from 2027-01-02 04:00 UTC on they run on WINDOW-2's. After the promotion `stage1` and `stage2` give, line for line, the verdicts they gave at the gate; only the day and the counts have moved on.

The next three runs of the timer on the new code, none refused and none failed:

```
01:40 UTC   engine watch · nothing due · no request to the outside · 0.5 s
01:45 UTC   engine watch · nothing due · no request to the outside · 0.5 s
01:50 UTC   engine watch · nothing due · no request to the outside · 0.5 s
```

All three were idle runs: no bell had rung on the new code when this was written. What stands for a bell on it are the 300-bell runs of F-W2-2 and F-W2-11. The first true one is 2027-01-02 04:00 UTC (01:00 Buenos Aires time).

Before the rest, the operator should know:

**(a) THE WINDOW WILL ASK FOR A WORD.** The first time the page is opened after this build it shows one field and nothing else. `~/NaiadEngine/bin/naiad window` prints the word; it is good for two minutes and once. After that the browser stays let in for 400 days.

**(b) THE ADDRESS CHANGED.** It is `http://localhost:8737/`. The old one, with the number 127.0.0.1, sends the browser on. A page kept in the Dock must be made again.

**(c) A REAL FINGER WAS NEVER TRIED.** Nor Safari, nor the Dock. Chrome was run without a window, with Chrome's own stand-in for the fingerprint (section 7). The first real finger is the operator's, and the first order to try it with is No new trades, which can only reduce risk. In one test pass the fingerprint button once failed to show in the panel; some 4,600 tries after it did not repeat this, and the cause was not found (section 10). If it happens: close the panel and open it again.

**(d) THE SYSTEM'S SHEET DOES NOT NAME THE ORDER.** macOS asks for the finger for `localhost` and says nothing else. Read the panel first, then give the finger.

**(e) A STOP IS NOT BOUND TO THE LAST CENT OF THE PRICE. This departs from the contract's letter.** The contract binds the fingerprint to the whole order line. A stop's line also holds the coin's price of the moment and the stop's distance from it, and these change every second while the operator reads: bound to the letter, almost no stop could ever be confirmed. What is bound is the command (coin and level) and the distance to the nearest half ATR (half a percent where there is no ATR). If the price moves so far that this half-ATR step changes, the door refuses: `it changed since you looked; look again`. The line that is recorded shows the figures of the moment of the finger. The reviewer may rule otherwise.

**(f) TO PUT THE BUTTONS BACK TO SLEEP:** `~/NaiadEngine/bin/naiad window revoke`. It acts at once, asks nothing and changes nothing else.

**(g) THE WAY BACK** to CASCADE-1's code, safe at any time, buttons awake or asleep:

    git -C ~/NaiadEngine revert --no-edit f406e8c..6ae1aa7

It was tried in a scratch clone of the engine in service: afterwards the tree is, to the byte, the one before the promotion. An order that was confirmed in the window stays a true order for the older code. Two small things to know: the older window lays its own list (pins, notes, My read) aside if a hand-off of the new cascade button stands in it — the operator's page says how to put it back — and the older code does not hide the window's secret from git.

**(h) WHAT THIS SESSION DID OUTSIDE THE CONTRACT.** No item, key or account of the operator's was named, read or changed in any of it, as far as this session can see.

- *The login keychain.* The contract says it is not touched. Older fixtures of this engine test the hand with throw-away items named `naiad.fixture.*`; this session ran them again, wrote four new fixtures the same way, and looked up one name that does not exist (`naiad.fixture`). Every item was made and removed by the test itself. When it was noticed, a stand-in for the keychain's program took its place; the final pass never starts `/usr/bin/security`.
- *Test browsers.* Some older fixtures started Chrome without the switch that keeps it away from the keychain, and with the operator's home folder: such a Chrome may have read its own entry there. Two early starts also touched one small file of Chrome's in the operator's Library (`RlzStore.plist`), which was neither opened nor put back.
- *The network.* The contract allows one publish. A test Chrome that lives about nineteen seconds starts Google's own updater, which asked `update.googleapis.com` for updates and asked macOS to reload the updater's timed job (both of those calls failed; the operator's own updater looks unchanged). What it sent is Google's own update question; nothing of the engine's is in it that this session knows of. It was seen in at least one run and is likely in others. Every test Chrome now runs behind a macOS rule that lets it reach this Mac alone.
- *Twelve pictures* of WINDOW-1 in `research_outputs/window1/pictures` were overwritten by a rerun of an old fixture and restored from git; they are the committed bytes again.

**(i) THE TEST PASSES SLOWED THE ENGINE IN SERVICE.** Four full passes and the trials between them kept this Mac overloaded for most of 1 January, and some of the engine's side work was cut by its own time limits. **Every bell was ON TIME, and the test-network desk wrote its page at each one.** What was cut, and made up since: the paper stop line at the bells of 16:00 and 00:00 UTC (done at the next run); the cascade's paper books once, at 16:00 UTC (their page for that bell stands); the daily backup three times after 00:10 UTC (the set of 2 January is whole, here and in the second place); and the window's page in many runs, so that it was at times older than usual. The alerts of 1 and 2 January that say "was cut" fit these hours and are, as far as can be seen, this. The cut backup left one empty folder of its own, `naiad-bundle-cq_bn85t`, in macOS's folder for temporary files; it holds no data and was left alone. No pass runs any more.

## 2 · What was built, part by part

- **The second door** (`helm/touch.py`, the command `naiad touch`). A small program that takes a command's text and a proof, checks the proof itself, and only then records the order with the same code the typed command uses. It trusts nobody, the window included.
- **Enrolment** (`naiad window enroll`, `window keys`, `window revoke`). At a terminal only. It makes one browser of this Mac able to ask for the fingerprint, and ends that again.
- **The window acts.** Beside "Copy the command" stands **Confirm with fingerprint**, but only while a key is in force. It covers the three pauses, Resume, the dial, a coin's own dial, the walls, the book, a stop set, moved or lifted, a call, Disarm and the cascade's switch.
- **Letting in** (`naiad window word`, `window forget`). A browser without the word sees one page with one field.
- **The cascade's control.** The Setups tab lists the four paper books, each marked WATCHED ON PAPER, the reach as one word, and the coins in an open breakout trade, each with its button. Your hand gained the cascade's rows.
- **The record.** An order confirmed in the window carries two things more than a typed one: that it came from the window, and its proof. `verify` checks each proof again and prints one line on them.
- **The operator's page** was brought up to date: nine steps became fourteen, and "What the window can never do" was rewritten to be true.
- **The promotion tool** reads this session's record, where the browser fixture alone may be NOT RUN, and prints the count it was told.

What stays the terminal's alone, and has no button: `arm`, `probe`, `release`, `rehearsal`, the keel's seal, `window enroll` and `window revoke`, and `cascade reach`.

## 3 · The second door

### Its eight checks, in plain words

1. What it was given is one small, well-formed packet with exactly seven things in it.
2. The command is one the engine knows, and not one of the terminal's alone.
3. The minute has not passed.
4. The key is one that was enrolled and not ended.
5. The fingerprint was given for exactly this command and this order line, on the window's own page. If anything changed since the operator looked, this is the check that fails.
6. The Mac says that a person was there and was recognised.
7. The signature is true. The Mac's own `openssl` says so; anything but a clear yes is a no.
8. This confirmation was not used before.

The first that fails is named, nothing is recorded, and the door ends with the code 2.

### One confirmation, from preview to record, as run in scratch

A practice copy with a pretended clock and a key made by `openssl`. The page asks for a preview of `aside --days 3`; the door answers with the text, the order line as it would be recorded, the read-back, a fresh random number, the end of the minute and the riddle the browser must sign. After the signature, `touch confirm` printed:

```
PRACTICE COPY: this command writes to …/h, not to the engine in service.
NO NEW TRADES — from this moment the shadow book S-1, the rehearsal L-0 and the test-network book L-T open no position and add to none.
  …
  When:  at once (Saturday 26 December 2026, 14:00 Buenos Aires time). It asks nothing: it can only reduce risk.
  Ends:  at the bell of Tuesday 29 December 2026, 17:00 Buenos Aires time (3 day(s) from now); …
  Sooner: type resume — it asks for yes, and ends this pause at the next bell.
  Paper (S-1), play money (L-0) and the test network's mock dollars (L-T). It moves no real money, and the paper twin is not touched.
Recorded: order O00001 in ORDERS.jsonl.
```

The line on the log, the long texts cut short here:

```
{"args": {"days": 3}, "at_once": true, "bell_ms": 1798315200000, "by": "window", …, "id": "O00001", "kind": "order",
 "proof": {"authenticator_data": "SZYN5YgOjGh0…", "client_data": "eyJ0eXBlIjoi…", "credential_id": "G4alU94XKTsk…",
           "expires_ms": 1798304460000, "nonce": "3282bf98776a…", "signature": "MEYCIQCxzuYH…", "text": "~/NaiadEngine/bin/naiad …"},
 "verb": "aside", …}
```

Then, in the same scratch home:

```
the same proof once more     REFUSED: it changed since you looked; look again (check 5); nothing was recorded
the text changed to resume   REFUSED: it changed since you looked; look again (check 5); nothing was recorded
a preview of arm testnet     'arm' is the terminal's alone: it is typed in Terminal and nowhere else
a preview of stop SOL 2.5atr through the window a stop is given as a price
verify                       OK      the window's orders: 1 confirmed in the window, each with a true proof by a key that was in force
```

(The same proof fails at check 5 here because the first confirmation changed what a second would say. Where nothing else changed, as with a call, check 8 stops it; F-W2-3 shows both.)

## 4 · Enrolment and its end, as typed in scratch

```
~/NaiadEngine/bin/naiad window enroll
ENROL A FINGERPRINT FOR THE WINDOW — read this before you answer.
  What it does: from then on the window's buttons, in ONE browser of this Mac, file orders and calls — each only after this
  Mac's fingerprint, or its password, has been given for that one order. What waited for your yes waits for the fingerprint
  instead; what waited for the next bell still waits for the next bell.
  What stays: every command can still be typed here, and every button still offers its text to copy. These stay this
  terminal's alone and get no button: arm, probe, release, rehearsal, keel seal, cascade reach, window enroll and window revoke.
  What is kept: a PUBLIC key, in one line of the order log. No fingerprint and no password reaches the engine.
  How to end it: ~/NaiadEngine/bin/naiad window revoke — at once; every button sleeps again.
Type yes to go on, anything else to leave things as they are: yes

  PAIRING WORD:  XXXXXXXX

It is good for five minutes. In Chrome, on the window's page (…), press "Enrol this browser's fingerprint" and type the word there. Ctrl-C ends this; nothing is then recorded.
waiting …
WINDOW KEY 6719dd536d9e1e22 — one browser of this Mac, for the window's buttons.
  Browser: it names itself: a fixture's stand-in
           (what a browser says of itself is a description, not a proof)
  Now:     after this Mac's fingerprint or password, given for each one, this key can file what the window's buttons hand to
           Terminal: aside, halt, flatten, resume, risk, bias, book, stop, call, disarm and cascade.
  Never:   arm, probe, release, rehearsal, keel seal, cascade reach, window enroll and window revoke: these stay this terminal's alone.
  Ends:    it does not lapse by itself. ~/NaiadEngine/bin/naiad window revoke ends it, at once.
  This moves no book.
Type yes to enrol this key, anything else to drop it: yes
Recorded: order W00001 in ORDERS.jsonl. The window's buttons are awake in that browser; its page shows them within a minute.

~/NaiadEngine/bin/naiad window keys
1 key(s) in force:
  6719dd536d9e1e22 · enrolled Saturday 26 December 2026, 14:00 Buenos Aires time (order W00001) · last used Saturday 26 December 2026, 14:00 Buenos Aires time (order O00001)

~/NaiadEngine/bin/naiad window revoke
WINDOW KEY ENDED — 6719dd536d9e1e22: it confirms nothing any more.
  Left:    no key: the window's buttons are asleep, and hand their commands to Terminal.
  Stands:  what was confirmed before this moment; each line keeps its proof.
  This moves no book.
Recorded: order W00002 in ORDERS.jsonl.
```

The practice copy's first line (`PRACTICE COPY: …`) is left out above. What is typed before a question is asked is thrown away, so a `yes` can only answer a question that was read. The whole of it, the last `yes` included, must end within five minutes of the word.

## 5 · The window awake and asleep

| | asleep (now) | awake (after an enrolment) |
|---|---|---|
| a button | makes the command and hands it over, as WINDOW-1's did | the same, and beside it **Confirm with fingerprint** |
| what the window may start | git, and nothing else | git and the second door |
| the addresses for a confirmation | `REFUSED: no fingerprint is enrolled` | answer the browser that was let in, one confirmation at a time |
| what the window writes | its own files only | its own files only; the door writes the order |
| the state shown | as before | `RECORDED AS <number>` only once the line stands on the log |
| after an answer that may or may not have recorded | — | `NOT KNOWN: WHAT YOU CONFIRMED MAY BE RECORDED, OR MAY NOT` — look at Your hand before asking again |

A browser that cannot give a fingerprint, or was not the one enrolled, says so in one sentence and offers the command for Terminal. If the order log cannot be read whole, no button acts and the page says why.

## 6 · Let in: what it closes, and what it does not

In the contract's words, as they stand on the operator's page: another account of this Mac, and any program not run under this login, now gets nothing from the window. A program run under this login can read the secret as it can read the engine's own files; it still cannot make a fingerprint. If such a program showed the operator a false page and he gave it his fingerprint, it could win one order he did not read: the system's sheet names only `localhost`. The page of the engine in service is always `http://localhost:8737/`.

Three narrower things the checkers found, now on the operator's page too: the browser sends its let-in cookie to any page at `http://localhost`, whatever the port; five wrong words by anyone on this Mac quiet the page of entry for a minute, a true word included (a browser already in goes on); and while no window runs, its port is free for another program, which a page left open would then ask. None of them can make a fingerprint.

## 7 · What could not be tried

| not tried | what stood in for it |
|---|---|
| a real finger, and this Mac's password in its place | Chrome's own test authenticator, which says "a person was recognised" by itself; and for the door, keys made by `/usr/bin/openssl` with the packet built by hand |
| macOS's sheet: its words, its look, how it is cancelled | Chrome's stand-in told to refuse, and the browser's own "not allowed" |
| Safari | nothing. The page checks for what it needs and says so in one sentence where it is missing |
| the page kept in the Dock | nothing. The operator's page says how to make it again |
| a Chrome window on the screen | Chrome without a window, at 1440 wide |
| the login agent that keeps the window running | its file was checked; it was not loaded |
| another account of this Mac | requests without the cookie, from this account |

## 8 · The stages, I37 and I50

**With no key in force nothing changes in any book.** F-W2-2 runs the gate's code and the new code through the same 300 bells with an order of every verb typed: every chained record is the same, byte for byte. The window, let in, answers every address as WINDOW-1's did but for the host's name and what Parts D to F add.

**With a key in force, a confirmed order is the typed order.** F-W2-4 types a script in one home and confirms it in another: after fifty bells the books' pages are the same bytes. F-W2-11 runs 300 bells with orders typed and confirmed, keys enrolled and ended, three times, once stopped midway: the same bytes each time.

**The stages.** Neither stage's program was changed. An order from the window counts for them as a typed one. The flatten and the resume that stage 2 still asks for can be typed; they need no fingerprint.

## 9 · The operator's errands, in order

1. **Open the window.** Type `~/NaiadEngine/bin/naiad window`. It prints three lines; the last is `ONE-TIME WORD:` and ten characters. The browser opens a page with one field: type the word there and press **Let this browser in**. The window opens as it was. If it says the word is not good, type `~/NaiadEngine/bin/naiad window word` for a new one.
2. **If the window was running before:** it ended by itself within a minute of the promotion. Start it again as above. If the page is in the Dock, make it again from `http://localhost:8737/`.
3. **Look at the Setups tab.** Under the cascade: four lines, each WATCHED ON PAPER, the word PAPER for the reach, and the coins in an open breakout trade, or a sentence that there is none.
4. **Nothing else is needed.** The buttons are asleep and every command works as it did.
5. **When you want the buttons** — the reviewer suggests after the test-network week: have the page open in Chrome, then type `~/NaiadEngine/bin/naiad window enroll`, read it, answer `yes`, type the PAIRING WORD into the page under "The engine's health", give your finger twice, read what Terminal says, answer `yes`. You should see `Recorded: order W… in ORDERS.jsonl`.
6. **Then try one button:** No new trades. "Show the command", **Confirm with fingerprint**, read the panel, give the finger. Within a minute the page says `RECORDED AS O…`. End it with Resume, the same way or typed. Do this after stage 2's own flatten and resume are done, so that the two are not mixed.
7. **Once:** `~/NaiadEngine/bin/naiad window keys` must show one key, the one you enrolled.

## 10 · Fixtures

**13 of 13 GREEN**, in one pass, on the committed code `b5610b9`, begun 2027-01-01 23:17:43 UTC and ended 2027-01-02 01:36:14 UTC; the tree was the commit at its start and at its end. 647 green legs; 247 red legs, each a deliberate break shown failing. No leg was skipped.

**It was the fourth full pass.** The first three ended 12 of 13, and nothing was promoted on any of them. The first two failed in F-W2-1, for reasons that were found and lay in test files; looking into the second did find one fault of the page (section 11). **The third failed in one leg of F-W2-10, and its cause was not found.**

- **The first, on `b4c0c3a`.** One leg watches every process of the pass, so that no test browser can come near the operator's keychain or Library. It took the browsers of the fixtures running beside it, and one question for Chrome's version number, for strangers. None was. The leg knows the scratch folders of its own pass now, a red leg shows that a browser in any other folder is still named, and the version is read from a file.
- **The second, on `1622984`.** Two older fixtures failed on a busy Mac. F-C1-2's comparison of 300 bells was ended by that fixture's own limit of 90 minutes, among its last bells; F-W1-18's ended 83 seconds before the same limit. (In the fourth pass these two fixtures took 90 and 99 minutes in all.) And F-W1-11 failed in one leg, which looks twice a second at what a window has started and asks that it be git and nothing else.
- **The third, on `ebe3d96`.** In F-W2-10 a walk by keyboard alone presses Enter on Halt and waits for the panel's fingerprint button. Once, right after the key was enrolled, the button did not show within 20 seconds; the page was loaded again, and the next two walks held. What is known: nothing was recorded; the browser's console held no error, so no request was refused or broken; the Mac did not sleep (its own log of that minute was read for this; nothing of it is kept). It was looked for in 57 whole runs of the fixture, 549 more up to that walk and 4,000 repeats of that one step, on an idle and on an overloaded Mac, and did not come back. The fixture asks what it asked before, with the same 20 seconds. New is only that a walk that breaks off prints what the page showed, so that a second time would say why. **If the button is ever missing from a panel: close the panel and open it again; the command beside it can always be copied.**

The transcript is `research_outputs/window2/FIXTURES_WINDOW2.txt`. Each fixture shows a deliberate break failing before its pass is trusted; a leg marked *the line of before* puts back, in memory, the line a checker had found wrong.

| fixture | what it holds | red legs shown, among others |
|---|---|---|
| F-W2-1 | the frozen ruler; every file and record of the gate; CASCADE-1's 13 fixtures and WINDOW-1's 22 on the new code, with all they start themselves | one byte of an old record changed is named |
| F-W2-2 | asleep is as before: 300 bells, an order of every verb typed, on both codes; every address of WINDOW-1, old listener beside new | a planted key wakes a button, and the test sees it |
| F-W2-3 | no proof, no order: one true confirmation, and every refusal the contract lists, each alone and with its check named; the same for what the checkers found | check 8 taken out lets the second sending through; each other check taken out; each repaired line put back |
| F-W2-4 | what was shown is what is recorded: every control and case, typed in one home and confirmed in another, and 50 bells after it | a second copy of the wording differs by one word |
| F-W2-5 | enrolment and its end, and every refusal of it | the offer taken without the second call's proof; a `yes` typed ahead |
| F-W2-6 | let in by a word: every address asked from outside, every answer searched; the word, the cookie, the secret, the hosts | one address of data answers without the cookie; a word that does not grow old |
| F-W2-7 | the browser, without a window: let in, enrol, every control to `RECORDED AS`, a refused sheet, a minute that passes, the end of the key | the wall the browser stands behind taken away; the page's lines of before; a tab left empty by a slow load |
| F-W2-8 | the window records nothing, starts git and the second door alone, loads nothing from outside | a listener that appends to a log itself; one that starts another command |
| F-W2-9 | the cascade's control against the helm's own grammar and the engine's page | a phrase of the wrong kind; a control for the reach |
| F-W2-10 | colours from the table only; 4.5 to 1 in the three schemes; by keyboard alone | a colour of nobody's; a button the keyboard cannot reach |
| F-W2-11 | a window holds up no promotion and no run; 300 bells with keys and confirmed orders, three times, the same bytes | one byte of a rerun changed |
| F-W2-12 | nothing private, no mainnet; no key, pairing word or one-time word in the clear | each of them planted |
| F-W2-13 | every command and step of the operator's page, run on a practice copy, gives the lines the page prints | the older lines put back; a record of the fixtures that contradicts itself |

### Older fixtures on the new code

No older fixture was edited. They run in a scratch clone in which some of their text is mapped first, each place printed with its reason:

- the keychain's program: a stand-in answers;
- the window's name, its second address and its cookie (Part E), and what Parts B, D, F and G add beside them;
- **their limit of time, doubled, in four files** (90 minutes to 180 for the 300 bells). It was set for a Mac with one session's suites on it. It ends a run that hangs and measures nothing of the engine; a run that hangs is still ended, and RED;
- **one name more that F-W1-11 may meet among a window's children.** For an instant macOS lists a program that is just starting by the name of the one that started it: git, started by the window, as `(python3.12)`. The same look in the same fixture met it in two of twenty-four runs on an overloaded Mac, while the window's own list held git alone; any other program is still caught, and a red leg shows it. CASCADE-1's own reading of this leg did not count that name as chance, so this is this session's judgement, and the reviewer may want to look at it.

**CASCADE-1's: 9 of 13 GREEN. WINDOW-1's: 15 of 22 GREEN.** The others are superseded: each fails only in the legs this contract's text, or CASCADE-1's before it, changes, and the transcript names them leg by leg.

| fixture | why it no longer holds | what holds in its place |
|---|---|---|
| F-C1-1, F-W1-1 | they ask that every record be what it was at THEIR gate, and the engine has written since; most of their legs rest on that (23 of 67 and 25 of 80 hold). They also judge the older suites by older tables | F-W2-1 makes the same checks against this gate, each red leg included, and reads the same printouts by this session's tables |
| F-C1-2 | one leg of 17: it asks, among five things, that an older test file be its gate's bytes, and in the scratch clone that file is mapped (above). Every bell of its comparison holds | the file itself is untouched in the copy, and F-W2-1 says so; F-W2-2 |
| F-W1-2 | it asks for WINDOW-1's own files, words and verbs and no other (5 of 15 legs hold), as in CASCADE-1 | F-C1-2 and F-W2-2 |
| F-C1-7 | one leg: of 96 spellings the hand-off must refuse, three are now the cascade's own button | F-W2-9; the reach is refused in every spelling still |
| F-C1-13 | two legs: the window's files must be the older ones byte for byte | F-W2-2 and F-W2-9 |
| F-W1-4 | it used `cascade` as its example of a word from the future (CASCADE-1) | the same fixture with another word (GREEN) |
| F-W1-9 | one leg asks that its script type every verb the code knows | F-W2-5 types the two new ones |
| F-W1-12 | two legs: one listening address, and no answer at `::1`; the contract asks for both loopback addresses | F-W2-6; its other walls stand |
| F-W1-17 | the promotion tool takes this session's record alone | the same fixture told so (GREEN), and Part K |
| F-W1-20 | one leg: sentences of the operator's page that are no longer true | F-W2-13 |

Inside F-W1-1 the engine's first suites run too: of ENGINE-5's 19, ENGINE-4's 17 and ENGINE-3's 19, 14, 12 and 12 are GREEN, and the others are superseded, each leg named in the transcript with its reason; 16 of those 17 were so in CASCADE-1's tables. The new one is F-E4-17: four commands it types at macOS's keychain program are typed at the stand-in here, which does not answer in macOS's own words. F-E3-17 has legs that a busy Mac alone can fail (a backup cut at two seconds): run once more by itself, those legs hold.

An older fixture that drives a browser can break off when the Mac is busy (`TimeoutError`). Where that happens and no leg failed, it is run once more by itself, and that run counts; a leg shows that nothing else gets a second run. In this pass none was.

## 11 · The checkers' findings, and every reading

Three checkers, each blind to the others, attacked the door, the walls and the sleeping window. They reported **39 findings**: 8 that break a rule of the contract, 19 weaknesses, 12 of wording; some are the same thing seen twice. **No one found a way to record an order without a true proof.** Two more fresh checkers then read only the repairs (at the end of this section).

### Fixed — each has a leg that was shown failing first

| what was found | what it does now |
|---|---|
| **A true flatten was called BROKEN for ever** if a bell rang, or the key was ended, while it was closing books | the line carries the moment it is written, and `verify` reads the proof's own minute; the line may follow it by up to a week (a Mac may be asleep meanwhile), and `verify` says so after an hour |
| **`verify` believed too much**: lines of a call for ALL with no proof or a false one, a planted call beside a true one, an `arm` line with a signed text, a confirmation signed and never sent and planted later | every line is held against the command in its own proof, its time and its group; the false line is named. One case is left (below) |
| **A stop's price and distance were bound by nothing** | bound to the nearest half ATR (section 1, e); a line whose price and distances do not agree is BROKEN |
| A door that could not make its checks (no folder, a broken head file) ended in a programmer's message | `REFUSED: the checks could not be made (…)`, exit 2, nothing recorded |
| A call typed while the window filed one could break the call log's chain | both take the log's lock; each gets its own number |
| A flatten that acted but was cut before its line could act again with the same proof | the proof is marked as used before it acts |
| Half a call for ALL, after a kill, was BROKEN for ever | counts as the typed command's own half does |
| A clock set back a few seconds, and a proof near the size limit, made true lines BROKEN | both are true now |
| A practice copy on port 8737 and the engine in service would both take one proof | a practice copy whose window holds 8737 confirms nothing |
| **A `yes` typed ahead enrolled a key nobody had read** | what is typed before a question is thrown away |
| The second `yes` was taken an hour late; a closed Terminal left the enrolment open; a second key under the same name ended the first in silence | five minutes for the whole; a closed Terminal ends it; a name in force is refused |
| `openssl` replaced by a program that prints without end was not cut | cut after 4,096 bytes or five seconds, nothing on the disk |
| The page: told a browser already in that it was not; did not say PRACTICE COPY at the door; called an answer that recorded nothing CONFIRMED; said "none is enrolled" of a log it could not read; kept the sentence "Terminal asks for your yes" when awake; told a cancelled sheet wrongly; `Recorded at once` of a key that needed two `yes` | each sentence is true now |
| The quiet minute followed the clock back; a confirmation's place was given back twice; a planted key line woke the buttons in the page | mended |
| **The promotion tool printed `13 of 13` for a record of 12**, and took one that contradicted itself | prints the count it was told; refuses the other |
| Unsaid on the operator's page: the port that is free while no window runs, two windows sharing one cookie, and two effects of the way back | said |
| `verify` counted one torn log twice | once; what could not be checked is marked `—` |

### Faults of the repairs, found by the legs and the second look

- One of these repairs made `verify` call **every true `cascade` confirmation BROKEN**. A new leg found it the same hour; `verify` now runs after every kind of order the door takes.
- The door read the order log without waiting for a writer, and so once called a sound log broken. Nothing was recorded by it; it waits now.
- The first cut of an endless `openssl` wrote to the disk. It writes nothing now.

**The second look** (two fresh checkers, the repairs alone) found 19 things; the first three would have been a true order called BROKEN for ever, each in a rare case:

- a flatten whose books took more than an hour to close, as when the Mac's lid is shut just after the finger — true now;
- a flatten written across a bell that its own words name — true now;
- a call confirmed, or a key enrolled or ended, while the Mac's clock was wrong by more than a minute — a key's line, and the line that ends it, now say how many calls stood on the call log as they were written, so `verify` knows which keys a call had and asks no clock.
- Smaller, mended: what remembers a cut flatten failed open when damaged, and now refuses; `window keys` read the log without waiting; a signal between the key's line and its word said "nothing was recorded"; a log that is gone with its head file left was read as "no order yet"; the page went on saying NOT YET RUN when the window died during a confirmation, and forgot what it did not know when it was loaded again, and showed one stop twice; a key's place was not given back after a refusal; a second tab of a browser that is in was asked for a word; a practice copy's page of entry named the service's command; a sentence on the way back that could not be followed; the promotion tool took a record with one fixture's own line cut out.
- Left: when `openssl` cannot be asked at all, `verify` says BROKEN and why, as the contract has it; an empty lock file (`helm/.orders.lock`) is now made by the first typed call where no order was ever typed — no record, and the engine in service has it already.

**Found after both looks, by an older fixture run on an overloaded Mac: a tab could stay empty for up to 15 seconds.** The page's first script asks for the data at once, and on a slow load the answer could come before the script that draws the tab. The bells were drawn and the tab was not, until the next reading. Nothing wrong was shown and no record was touched. WINDOW-1's page, in service before this build, had it too. The page now draws again once every script is there; F-W2-7 holds back each of the seven later scripts on each of the four tabs. This one line came after the checkers, so none of them has read it.

### Not fixed, with the reason

- **Once, in the third full pass, the panel's fingerprint button did not show within 20 seconds, and the cause was not found** (section 10). It may be the page's fault, the browser's or the test's. It fails on the safe side: nothing is recorded, and the command can still be copied.
- **An old signed order, never sent, can be planted on the log with its time set back, and `verify` calls it true.** It takes write access to the log, and whoever has that can as well plant a plain typed line, which needs no proof. A rule against it would call true orders BROKEN after the Mac's clock was set back by more than a minute.
- When one line of a call for ALL is damaged, `verify` names it and the true lines behind it. The verdict is right, the list too long.
- The words of a stop's read-back are not checked again by `verify`; its figures are.
- The secret's file is judged by its mode, 0600, as the contract says; an access list of macOS that opens it further is not seen.
- All windows of this Mac use one cookie name (the contract fixes it): letting a browser into a practice copy puts it out of the real window. Said on the operator's page.
- After an enrolment and a revoke the board and the alerts name the key, so two pages differ from CASCADE-1's on the same log. Part B6 asks for it; the chained records are the same.
- The proof on the line holds seven things, the contract says five: the key's name and the command's text are needed to check it again.
- A call confirmed in the same second as its hand-off is not matched to it by itself; the line stands on the log.
- A flatten during whose closing the Mac's clock is set back by more than about a minute, or that is written more than a week after the finger, would still be called BROKEN.
- The quiet minute ends early if the clock is set back. It is never longer.

### Readings, where the contract was silent

| | the question | the reading |
|---|---|---|
| R1 | the order line holds a time that is not known at the preview | the fingerprint does not bind the number and the time of recording; the panel says "the moment it is recorded" |
| R2 | a stop's price moves | section 1, e |
| R3 | "the five things it was given" | seven are kept (above) |
| R4 | a call for ALL is twenty-five lines | each carries the one proof; they count as one confirmation |
| R5 | a flatten that has begun to close books | is recorded whatever the clock says by then |
| R6 | the command would record nothing | the preview refuses in Terminal's words; the hand-off stays |
| R7 | the frozen ruler is changed | the door refuses everything, Disarm too. `disarm` typed and `window revoke` are held back by nothing |
| R8 | a wrong, used or late word | one sentence for the three, so that a guesser learns nothing |
| R9 | "answers nothing for a minute" | an empty answer, code 429 |
| R10 | how a word is typed | small letters and spaces are forgiven |
| R11 | `window word` and `forget` | need no terminal: they enrol nothing and record nothing |
| R12 | several offers for one pairing word | the first good one is heard |
| R13 | the window's port was changed in its table | the door still takes 8737 alone; the operator's page says so |
| R14 | which keys a browser holds | no browser tells; the page keeps their names, which are no secret, in the browser |
| R15 | `cascade ALL` | no button, since the contract names one coin; typed, it works, and the door would take it |
| R16 | TRIGGERED or RIDING on a Scanner row | the 4-hour lens at the last bell; the daily lens gets no cascade button |
| R17 | the same command handed over twice | the earlier hand-off gets the line, as in WINDOW-1 |
| R18 | the page of entry | is always in Paper and ink |
| R19 | the last millisecond of the minute, and of the five | still counts |

## 12 · File disposition

PUSHED is as designed at writing; the publish result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/queue/2026-12-31_WINDOW2_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 42,185 B |
| `exchange/reports/BUILD_2027-01-01_WINDOW2.md` | yes | yes | by publish() | by publish() | git + remote | under 60,000 B |
| `exchange/status/LEDGER_APOLLO.md` (STATUS appended) | yes | yes | by publish() | by publish() | git + remote | 197,328 B (over its trip-wire, as before this session: flagged) |
| `research_outputs/window2/{PROGRESS.json, RULINGS_2026-12-31.md, FIXTURES_WINDOW2.txt}` | yes | yes | one commit before publish | with this publish | git + remote | n/a |
| `_reviewer_box/engine_mirror/8cc0e48/` and `6ae1aa7/` | yes, code only | no — git-ignored | never | never | copied from `~/NaiadEngine` | n/a |
| `~/NaiadEngine/` code, by promotion: new `helm/{touch,enroll,winkeys}.py`, `window/{finger,letin}.py`, `window/site/{enter.html,enter.css,icon.png}`, `window/site/js/{finger,cascade}.js`; changed `helm/{orders,calls}.py`, `window/{agent,facts,handoff,journal,serve,yourhand}.py`, the page's other files, `window/SCHEMA.md`, `bin/{naiad,promote}`, `docs/OPERATOR.md`, `.gitignore`; new `tests/fixtures_w2.py`, `tests/fxv_*.py`, `tests/cdp.py`, `tests/standin_security.py` | yes | its own repository | yes: 32 commits, `f406e8c..6ae1aa7` | never — no remote, by contract | local git + the daily set | n/a |
| `~/NaiadEngine/` `window/.secret` | made by the window's first start, by the operator | no — git-ignored | never | never | itself; `window forget` makes a new one | n/a |
| `~/NaiadEngine.build/` | no: removed after the three runs | — | its commits reach `~/NaiadEngine` by promotion | — | — | — |
| `~/NaiadEngine.backups/` the restore point of K0 | yes: `before-WINDOW2_f406e8c.bundle` | no | no | no | itself | n/a |
| both interpreters, the timer, `~/Library/LaunchAgents`, the LaCie volume | not touched | — | — | — | — | — |
| the login keychain | throw-away items `naiad.fixture.*` made and removed (section 1, h) | — | — | — | — | — |
| scratch folders of this session and its helpers | removed, each by its full path; the folder of drafts and notes goes last, after the publish | — | — | — | — | — |
| `naiad-bundle-cq_bn85t` in macOS's folder for temporary files | yes: left by the engine's own backup when it was cut (section 1, i); not this session's to remove | no | no | no | — | empty |

## 13 · STATUS

```
=== STATUS_APOLLO — 2027-01-01 — WINDOW-2 · BUTTONS THAT ACT, BEHIND A FINGERPRINT ===
NOW: the window's buttons can file their orders behind this Mac's fingerprint, and are ASLEEP: no key is enrolled, every button hands its command to Terminal as before. A browser must be let in with a word from Terminal. In service at 6ae1aa7; ARMED as found.
LAST EVENT: WINDOW-2 built aside from 8cc0e48, the build's commit b5610b9; promoted to ~/NaiadEngine at 6ae1aa7; exchange/reports/BUILD_2027-01-01_WINDOW2.md; published by publish().
FACTS (max 6):
  [CONFIRMED] fixtures: 13 of 13 GREEN in one pass on committed code b5610b9, the fourth full pass; the pass before it was 12 of 13 by one leg of F-W2-10 whose cause was NOT FOUND (section 10).
  [CONFIRMED] I48: no order is recorded without a true, fresh, single-use proof by an enrolled key; eight checks, each shown refusing alone; five blind checkers found no way round.
  [CONFIRMED] I50: no key enrolled, 300 bells, an order of every verb: every chained record byte for byte the gate's.
  [CONFIRMED] I49: typed or confirmed, the same line but for `by` and `proof`, and after 50 bells the same books. DEPARTURE for a ruling: a stop's price is bound to the nearest half ATR, not to the cent.
  [CONFIRMED] outside the contract, disclosed (section 1, h): throw-away keychain items by test programs, test browsers asking Google's update server, twelve pictures overwritten and restored; and the passes overloaded the Mac, so side runs of the engine in service were cut and made up (section 1, i) — every bell ON TIME.
  [CONFIRMED] restore point before-WINDOW2_f406e8c.bundle (sha256 e33a2661…479e); verify ALL INTACT; the timer's next three runs without a refusal; both interpreters unchanged; the build copy removed.
PENDING: the operator's errands (section 9): one word to let the browser in; the Dock's page made again; later, the enrolment and one button. NOT TRIED: a real finger, Safari, the Dock.
NEXT: a rollback is safe at any time by `git revert` of the promotion's range (section 1, g); `window revoke` puts the buttons to sleep. Rulings wanted: the stop's half-ATR step (R2); the one name more that F-W1-11 may meet (section 10).
METRICS: operator actions 1 (Sync) · files re-ingested 2 (the build document, this ledger).
=== END STATUS ===
```
