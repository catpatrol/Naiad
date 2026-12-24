# BUILD 2026-12-24 · FORWARD-1 — start the clock

as_of_last_closed_4h: 2026-12-24T20:00:00Z · snapshot `fwd_20261224` · executor HEPHAESTUS · contract: the FORWARD-1 paste, ratified 2026-12-24

**The four frozen books now run on unseen bars and refresh daily. F1–F8 pass. No book is near n = 30, so nothing here is a result.**

## §0 The four books — all UNSCORED

R is net of fees and funding. **Appended** = closed, entered after 2026-09-21T16:00Z. **Unseen** = entered after 2026-09-25T00:00Z (after 2026-10-08T22:52:13Z for gated-v6-combined).

| book | rows | n | Σ net R | mean | Σ without best | asset-cluster 90 % of mean | open | status |
|---|---|---:|---:|---:|---:|---|---:|---|
| v6 | appended | 4 | +2.655 | +0.664 | -1.686 | n < 5 | 1 | UNSCORED |
| v6 | unseen | 4 | +2.655 | +0.664 | -1.686 | n < 5 | 1 | UNSCORED |
| trg912 | appended | 6 | +4.223 | +0.704 | -0.538 | [-0.36, +1.58] (4 assets) | 0 | UNSCORED |
| trg912 | unseen | 5 | +4.306 | +0.861 | -0.455 | [-0.19, +1.56] (3 assets) | 0 | UNSCORED |
| gated-v6-oldtide | appended | 3 | +3.685 | +1.228 | -0.656 | n < 5 | 1 | UNSCORED |
| gated-v6-oldtide | unseen | 3 | +3.685 | +1.228 | -0.656 | n < 5 | 1 | UNSCORED |
| gated-v6-combined | appended | 2 | +3.719 | +1.859 | -0.623 | n < 5 | 0 | UNSCORED |
| gated-v6-combined | unseen | 2 | +3.719 | +1.859 | -0.623 | n < 5 | 0 | UNSCORED |

- Every book's sum is negative without its best row, and that row is the same market move in all four: the ETH short of 2026-11-06.
- The two gated books are v6 minus refused rows, and v6 and trg912 often trade the same move. Never add the books together.
- Refused by the fourth gate: BTC entered 2026-10-01 (stale, −0.034 R), ZEC entered 2026-11-04 (OLD, −1.030 R), NEAR entered 2026-12-21 (stale, still open).

### Every campaign row

Times are bar closes, UTC. Full precision: `research_outputs/forward1/CAMPAIGNS_<book>.csv`.

| book | asset | side | entry | exit | bars | why | r_dist | MFE | MAE | net R | unseen |
|---|---|---|---|---|---:|---|---:|---:|---:|---:|---|
| v6 | BTC | long | 2026-10-01T20:00 | 2026-10-07T04:00 | 32 | stop | 1957.23 | +1.34 | -0.58 | -0.0337 | yes |
| v6 | NEAR | long | 2026-10-16T12:00 | 2026-10-18T12:00 | 12 | bell_12_89 | 0.547852 | +0.01 | -0.99 | -0.6227 | yes |
| v6 | ZEC | long | 2026-11-04T16:00 | 2026-11-05T16:00 | 6 | stop | 50.6701 | +0.57 | -1.85 | -1.0298 | yes |
| v6 | ETH | short | 2026-11-06T08:00 | 2026-11-23T04:00 | 101 | stop | 112.308 | +6.16 | -0.23 | +4.3417 | yes |
| trg912 | SOL | long | 2026-09-24T20:00 | 2026-10-08T08:00 | 81 | bell_12_89 | 11.0361 | +0.70 | -0.28 | -0.0829 | no |
| trg912 | ETH | long | 2026-09-27T04:00 | 2026-10-07T04:00 | 60 | stop | 85.3897 | +0.98 | -1.26 | -0.7368 | yes |
| trg912 | BTC | long | 2026-09-27T08:00 | 2026-09-28T08:00 | 6 | stop | 1984.6 | +0.20 | -1.07 | -1.0441 | yes |
| trg912 | NEAR | long | 2026-10-16T00:00 | 2026-10-18T12:00 | 15 | bell_12_89 | 0.503639 | +0.26 | -0.97 | -0.5761 | yes |
| trg912 | ETH | short | 2026-11-06T00:00 | 2026-11-23T04:00 | 103 | stop | 104.473 | +6.71 | -0.16 | +4.7612 | yes |
| trg912 | NEAR | short | 2026-12-09T08:00 | 2026-12-19T04:00 | 59 | stop | 0.239012 | +3.10 | -0.57 | +1.9017 | yes |
| gated-v6-oldtide | BTC | long | 2026-10-01T20:00 | 2026-10-07T04:00 | 32 | stop | 1957.23 | +1.34 | -0.58 | -0.0337 | yes |
| gated-v6-oldtide | NEAR | long | 2026-10-16T12:00 | 2026-10-18T12:00 | 12 | bell_12_89 | 0.547852 | +0.01 | -0.99 | -0.6227 | yes |
| gated-v6-oldtide | ETH | short | 2026-11-06T08:00 | 2026-11-23T04:00 | 101 | stop | 112.308 | +6.16 | -0.23 | +4.3417 | yes |
| gated-v6-combined | NEAR | long | 2026-10-16T12:00 | 2026-10-18T12:00 | 12 | bell_12_89 | 0.547852 | +0.01 | -0.99 | -0.6227 | yes |
| gated-v6-combined | ETH | short | 2026-11-06T08:00 | 2026-11-23T04:00 | 101 | stop | 112.308 | +6.16 | -0.23 | +4.3417 | yes |

Open at the pin, listed and not appended: NEAR short entered 2026-12-21T00:00Z, in v6 and gated-v6-oldtide, marked +1.582 R.

## §1 Fixtures

| fixture | result | evidence |
|---|---|---|
| F1 CONTROL | PASS | v6 at 2026-09-25T00:00Z on the new tape: n 200, Σ 40.807566; v6 and trg912 book shas equal TC11-X's |
| F2 PREFIX | PASS | 165 tapes byte-identical to tc12_20261008; 10 extended (five assets, 4h + funding) with identical prefixes; +462 bars per asset |
| F3 UNSEEN | PASS | no appended entry at or before the opening; unseen counted strictly after the boundary |
| F4 GATE | PASS | 110 kept (+56.6072 R) / 90 refused of 200 |
| F5 CHAIN | PASS | 17 lines (genesis, 15 rows, 1 refresh), head `009979468578afe7…`; genesis cites the TC11, X and TC12 heads |
| F6 IDEMPOTENT | PASS | later runs appended 0; only the timestamp line of FORWARD.md changed |
| F7 BOX | PASS | FORWARD.md 2,991 B; this document is under 64,000 B |
| F8 FROZEN | PASS | of 3,828 files hashed before the build, one changed (tierc12/PROGRESS.json) and two are new (TC12-ENV.json, CLOSED), all step 2; tier scripts and engine unchanged; the TC11 ledger unchanged |

**Independent check, four agents, before the commit.** One rebuilt the ride with its own code from the raw tapes: every row matched with zero difference. One refetched all new bars and funding prints from the venue: zero differences. One rode about 510 successive pins in a scratch copy: the same 15 rows, no HALT.

They found three defects, all fixed: a failed ride reported the wrong reason to the DAILY table; an F4 halt exited 0; line 3 of the TC12 close overstated "not run". After the fix, a tampered ledger and a forced F4 failure both exit 1 with the true reason as the last line.

## §2 Decisions taken

1. A fourth module, `tc11x_data.py`, and 13 of X's record files are vendored too: the three named files import them.
2. The vendored code is locked to TC11's snapshot and pin. The driver lets it prove itself there, then re-points it; the vendored files carry only path hunks.
3. F1 sums rows at 6 decimals, as TC11 filed them. At full precision the same book sums to 40.807565.
4. gated-v6-combined uses the paste's boundary. Its own spec is stricter (after its freeze commit, 2026-10-09T21:45:41Z); n is 2 either way.
5. The job is registered in `scripts/routine_jobs.json`, where the registry lives, not in `daily_routine.py`. The proof run used the routine's own `run_job`; the 07:00 launchd run itself has not happened yet.
6. forward_log's law withholds totals until G-10. The paste orders them, so they are printed as UNSCORED.
7. The pin is fixed once per UTC date. A second run that day re-uses it.
8. The job never commits. Its ledger, CSVs and pin records stay as local changes until a session commits them; only FORWARD.md is published daily.
9. If Binance revises a past bar or funding print, an appended row would re-derive differently and the job HALTs; it never rewrites a row.
10. The LaCie is not mounted: mirror **NOT RUN**. The snapshot exists only on this Mac and is excluded from Time Machine.

## §3 The TC12 close

TIER-C12 is abandoned at TC12-ENV by operator ruling. `c97b311` commits the two modified scripts as left; `7753597` and `d1890bc` hold the PARTIAL record, PROGRESS.json and `CLOSED_2026-12-24.md`. Five registrations stand unbuilt: P-ADM-1, P-BRD-1, P-DIR-1, P-SFP-VA-1, P-SCALP-3. Another 15 files of the unfinished stage stay on disk uncommitted, each listed with its sha in `progress/TC12-ENV.json`. Nothing was deleted.

The subject of `c97b311` says "not run". The scripts were in fact run on 2026-10-09 (8 GREEN); they were not run or verified at the close.

## §4 Close-acts dry run

In a scratch worktree at `80dd641`, merging tierc11x (`7b24f83`, merge-base `e97ad73`): **0 conflicts**. 161 X files against 347 main files, overlap 0. Aborted, worktree removed, nothing merged. TC10's and TC11's append fixtures stay green with this session's ledger entry in place.

### The vendoring hunks, whole

```diff
--- a/tc11x_forward.py
+++ b/tc11x_forward.py
@@ -95,7 +95,7 @@
 import sys
 from pathlib import Path
 
-ROOT = Path(__file__).resolve().parents[1]
+ROOT = Path(__file__).resolve().parents[2]
 sys.path.insert(0, str(ROOT))
 sys.path.insert(0, str(ROOT / "scripts"))
 import tc11x_env as E                        # noqa: E402  (substrate guard + shim + hook, FIRST)
--- a/tc11x_books.py
+++ b/tc11x_books.py
@@ -104,7 +104,7 @@
 import sys
 from pathlib import Path
 
-ROOT = Path(__file__).resolve().parents[1]
+ROOT = Path(__file__).resolve().parents[2]
 sys.path.insert(0, str(ROOT))
 sys.path.insert(0, str(ROOT / "scripts"))
 import tc11x_env as E                        # noqa: E402  (substrate guard + shim + hook, FIRST)
--- a/tc11x_env.py
+++ b/tc11x_env.py
@@ -130,12 +130,12 @@
 from pathlib import Path
 
 # ══════════════════════════════════════════════════════ 0 · CONSTANTS OF RECORD
-ROOT = Path(__file__).resolve().parents[1]
+ROOT = Path(__file__).resolve().parents[2]
 HOME = Path.home()
 SNAPSHOT = HOME / ".cache" / "naiad" / "snapshots" / "tc11_20260925"
 TC10_SNAPSHOT = HOME / ".cache" / "naiad" / "snapshots" / "tc10_20260921"
 LIVE_CACHE = HOME / ".cache" / "naiad" / "data_cache"
-OUT = ROOT / "research_outputs" / "tierc11x"
+OUT = Path(__file__).resolve().parent / "records" / "tierc11x"
 TC11_REC = OUT / "data" / "tc11_rec"    # X's extraction of TC11's records certified AT X-D [LX-0.3]
 
 PIN_MS = 1_790_294_400_000          # 2026-09-25T00:00:00Z [L-0.1]
--- a/tc11x_data.py
+++ b/tc11x_data.py
@@ -77,8 +77,8 @@
 from pathlib import Path
 
 # ══════════════════════════════════════════════════════ 0 · CONSTANTS OF RECORD
-ROOT = Path(__file__).resolve().parents[1]
-OUT = ROOT / "research_outputs" / "tierc11x"
+ROOT = Path(__file__).resolve().parents[2]
+OUT = Path(__file__).resolve().parent / "records" / "tierc11x"
 DATA = OUT / "data"
 TC11_REC = DATA / "tc11_rec"
 X_PREFIX = "research_outputs/tierc11x/"
```

| vendored file | sha256 of X's original |
|---|---|
| tc11x_books.py | `26870ff97317801fdf9c4874e1f41cdac69bacbf9263198e623e19ab19913b2b` |
| tc11x_data.py | `c73ca805509e504f1f7c5284de8375d389a59c88e71c766384ba44b8fd68b4d6` |
| tc11x_env.py | `db74225e6fa26bf7e9c2e19f31b6e0c76b379a8de72ef4c0cc9e6b1a2e653928` |
| tc11x_forward.py | `33f65b5eca8e50dfce6690bb827270f7de1cf7207ef14245416210ce88bbe80b` |

## §5 File disposition

PUSHED is as designed at writing: this document's own publish pushes the branch, and the result is stated on screen.

| PATH | EXISTS | TRACKED | COMMITTED | PUSHED | PROTECTED BY | BOX COST |
|---|---|---|---|---|---|---|
| `exchange/reports/BUILD_2026-12-24_FORWARD-1.md` | yes | yes | by publish() | by publish() | git + remote | 12,409 B · 0.08 % |
| `exchange/status/FORWARD.md` | yes | yes | by publish() | by publish() | git + remote | 2,991 B · 0.02 % |
| `exchange/status/LEDGER_APOLLO.md` | yes | yes | by publish() | by publish() | git + remote | 175,423 B · 1.10 % · **FLAGGED** (over the trip-wire before this session) |
| `scripts/forward_refresh.py` | yes | yes | 53e1ddc | with this publish | git + remote | n/a, not synced |
| `scripts/routine_jobs.json` | yes | yes | 53e1ddc | with this publish | git + remote | n/a, not synced |
| `scripts/vendor_tc11x/` | yes | yes | 80dd641 | with this publish | git + remote | n/a, not synced |
| `research_outputs/forward1/` | yes | yes | 53e1ddc | with this publish | git + remote | n/a, not synced |
| `research_outputs/tierc12/CLOSED_2026-12-24.md` | yes | yes | d1890bc | with this publish | git + remote | n/a, not synced |
| `research_outputs/tierc12/PROGRESS.json` | yes | yes | 7753597 | with this publish | git + remote | n/a, not synced |
| `research_outputs/tierc12/progress/TC12-ENV.json` | yes | yes | 7753597 | with this publish | git + remote | n/a, not synced |
| `scripts/tierc12_vendor.py` | yes | yes | c97b311 | with this publish | git + remote | n/a, not synced |
| `scripts/tierc12_env_fixtures.py` | yes | yes | c97b311 | with this publish | git + remote | n/a, not synced |
| `~/.cache/naiad/snapshots/fwd_20261224` | yes | no | no | no | nothing: one local copy; mirror NOT RUN | n/a, outside the repo |
| the 15 unfinished TC12 files | yes | no | no | no | nothing: local only, shas in TC12-ENV.json | n/a, not synced |
