FORWARD-1 · start the clock. One page, one session, one document. Safe to re-send verbatim.
→ WHERE TO PASTE: your LOCAL Claude Code on the Mac (the terminal on your Mac; the tree /Users/luis/Naiad).
ENVIRONMENT: /Users/luis/Naiad on v12-v1-census, by absolute path. Gate before any act:
`git -C /Users/luis/Naiad rev-parse --show-toplevel` == /Users/luis/Naiad AND branch == v12-v1-census, else HALT.
Python: ~/venvs/naiad/bin/python by full path. Executor: HEPHAESTUS. Drafted: APOLLO 2026-12-24.
RATIFIED: operator 2026-12-24 on APOLLO's leans Q1-A and Q2-A (NAIAD_APPRAISAL_2026-12-24.html §7); each ruling
below is a default, VETO by name ["clock"] ["tc12"] ["vendor"] ["job"]; a veto withdraws that block only.
ROLLBACK: every write lands in NEW paths or in commits named below; `git revert <sha>` undoes any of them; the
data cache gains one new snapshot directory and loses nothing; no frozen file is edited; nothing is deleted.

WHAT THIS PASTE IS FOR. Four rule books were frozen by hash before 2026-09-25 / 2026-10-08. Since then ~540 4h bars
per asset have closed that no rule ever saw, and the forward ledger shows n_appended 0 in every book. This paste rides
the frozen books over those bars, prints every campaign they produced, and puts the refresh on the daily clock so the
sample grows without a builder. It also closes TIER-C12 on the record as abandoned at its environment stage.

STEPS (in order; each ends with one bright line `<step> · <commit or n/a> · <PASS|FAIL|HALT>`):
 1 · CENSUS (read-only): identity gate; HEAD; `git status --porcelain` listed whole; sha of research_outputs/tierc12/
     forward/BOOK_SPEC_COMBINED.json, research_outputs/tierc11/forward/FORWARD_LEDGER.jsonl, scripts/forward_log.py;
     `git worktree list`; confirm branch tierc11x holds scripts/tc11x_forward.py, tc11x_books.py, tc11x_env.py.
 2 · TC12 CLOSE ["tc12"]: commit the two uncommitted scripts exactly as left (`tierc12(ENV, abandoned): the work as
     left on 2026-10-10 — not run, not verified`); write progress/TC12-ENV.json with status PARTIAL and the true state;
     re-run scripts/tierc12_progress.py; write research_outputs/tierc12/CLOSED_2026-12-24.md (10 lines: abandoned at
     TC12-ENV by operator ruling 2026-12-24; five registrations stand unbuilt; the fourth forward book and the
     substrate tc12_20261008 carried forward; nothing deleted). One commit `tierc12(CLOSE): abandoned at ENV …`.
 3 · VENDOR ["vendor"]: copy tc11x_forward.py, tc11x_books.py, tc11x_env.py from `git show tierc11x:scripts/<name>`
     into scripts/vendor_tc11x/ byte-exact; print each sha256 and `git rev-parse tierc11x` (expected 7b24f83). A path
     edit needed to run them from the main tree is a declared hunk (printed whole) and nothing else changes. Commit.
 4 · SUBSTRATE: new snapshot ~/.cache/naiad/snapshots/fwd_<YYYYMMDD> = APFS clone of tc12_20261008 extended by REST to
     the LATEST CLOSED 4h bar at step start (pin derived from the venue clock, printed, write-once), five home assets
     4h + funding at least (lower lenses only if the vendored ride needs them — say which). Mirror to the LaCie if
     reachable, else print NOT RUN. Reuse whichever tierc1x_data module does this with the least new code; name it.
 5 · RIDE: under the vendored code and the new snapshot, ride v6, trg912, gated-v6-oldtide from the corridor start and
     gated-v6-combined as the v6 ride post-filtered by BOOK_SPEC_COMBINED.json (OLD = trailing q75, stale = lag ≥ 16,
     both read from the spec, never typed). Append every CLOSED campaign with entry_close_ms > the book's opening
     (2026-09-21T16:00Z) to research_outputs/forward1/LEDGER_FORWARD1.jsonl via scripts/forward_log.py (new chain,
     genesis cites TC11's and X's heads). Open campaigns at the pin are LISTED, not appended. Also write per book
     research_outputs/forward1/CAMPAIGNS_<book>.csv (every row: asset, entry, exit, direction, r_dist, mfe_r, mae_r,
     bars, exit_reason, net_r, entered_after_unseen_boundary) — CSV, because the reviewer cannot read parquet.
 6 · FORWARD STATUS: write exchange/status/FORWARD.md (≤ 8,192 B): pin; per book n_appended, n_open, n_unseen
     (entry_close_ms > 2026-09-25T00:00Z for the first three, > 2026-10-08T22:52:13Z for the fourth), Σ net_r,
     mean, strip-best line, asset-cluster 90 % interval when n ≥ 5, and the word UNSCORED on every book with n < 30;
     the list of campaigns (one line each). Publish with the §3.4 invocation; state on screen whether the push went.
 7 · DAILY JOB ["job"]: add job `forward_refresh` to scripts/daily_routine.py (registry version 5 → 6): steps 4–6 with
     a fresh pin each day, idempotent, full-path python, exit code into the DAILY jobs table, never touching any path
     outside research_outputs/forward1/, the snapshot directory and exchange/status/FORWARD.md. Run it once by hand
     as the proof. Commit.
 8 · CLOSE-ACTS DRY RUN (report-only): in a detached scratch worktree at HEAD, `git merge --no-commit --no-ff
     tierc11x`; print the conflict count and file list; `git merge --abort`; remove the worktree. Nothing merged.
     (APOLLO's read 2026-12-24: 161 X files vs 326 main files since merge-base e97ad73, overlap 0.)
 9 · DOCUMENT: exchange/reports/BUILD_2026-12-24_FORWARD-1.md, ≤ 64,000 B: §0 the four books' tallies (UNSCORED),
     every campaign row; §1 fixture transcript; §2 decisions taken (≤ 10 lines, pessimistic reading each); §3 the
     TC12 close; §4 the dry-run result; §5 file-disposition table (CONVENTIONS §3.2); append the STATUS entry to
     exchange/status/LEDGER_APOLLO.md in the same session (Invariant 4). Publish. Final line on screen:
     "FORWARD.md is on the bus — click Sync now. Close acts: <conflicts n>; your keystrokes, TC10 → TC11 → X."

FIXTURES (each states its failure):
 F1 CONTROL · the v6 ride reproduces TC11's n 200, Σ net_r 40.807566 at the TC11 pin 2026-09-25T00:00Z — else HALT.
 F2 PREFIX · fwd_<date> is byte-identical to tc12_20261008 on every overlapping tape — else HALT.
 F3 UNSEEN · no appended campaign has entry_close_ms ≤ its book's opening; n_unseen counts strictly after the
    boundary — else FAIL.
 F4 GATE · the fourth book's gate reproduces TC11's cell on the scored window (110 kept / 90 refused of 200) — else
    that book HALTs and the other three continue.
 F5 CHAIN · forward_log.verify_chain passes on LEDGER_FORWARD1.jsonl — else FAIL.
 F6 IDEMPOTENT · a second run of forward_refresh appends nothing and changes FORWARD.md only in its timestamp — FAIL.
 F7 BOX · FORWARD.md ≤ 8,192 B, build document ≤ 64,000 B (point to files, never truncate rows) — else FAIL.
 F8 FROZEN · no file under research_outputs/tierc9..tierc12 (except the TC12 close writes of step 2), LEANS, registries
    or the TC11 ledger changes sha — else HALT.
VERDICT OF THE SESSION: SUCCESS if F1, F2, F5, F8 pass and FORWARD.md is on the bus with four tallies. No score word
exists in this paste: every tally is UNSCORED until n ≥ 30 for that book, by the ledger's own law.

WHAT THIS PASTE IS NOT: no new mechanism · no re-registration · no change to any frozen rule, pin or file · no
score word · no SAIL export · no exchange keys · no live order · no readings, canon or amendments apparatus — a
question this page does not answer is settled by the pessimistic reading and listed in §2 of the document.
