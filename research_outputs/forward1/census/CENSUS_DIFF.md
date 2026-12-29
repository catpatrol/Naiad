# CENSUS 2 against the first census — who is eligible, then and now

Contract: `exchange/queue/2026-12-25_ENGINE1_APOLLO.md`, Part A3. Written by `scripts/census_recheck.py`; it fires once.

- first census captured **2026-12-25T23:50:30Z** — `research_outputs/tierc14/CENSUS.json`, sha256 `367c6a7aa69ab7ee6ad5401bf1f382c3580722da51104e08e08c4f8c43f5eb9a`
- this census captured **2026-12-29T10:05:09Z** — raw venue answers: fetched into `~/.cache/naiad/census2_raw/20261229T100504Z` (244 files)
- class table `scripts/tierc14_classes.py`, sha256 `244e6f7e0de2aaa1cbacc9c440da9641b324b9cb3d6c67117cdcb7826db92ab1` — the same table the first census used
- markets in the venue's lists: 596 then, 607 now; live: 388 then, 397 now

No signal was computed, no panel built, no book changed. Nothing under `research_outputs/tierc14/` was written.

## The holiday note

The first census was captured at 2026-12-25T23:50:30Z. 2026-12-25 was Christmas Day: US markets were shut, and a 24h volume read that evening is a holiday's. Eligibility has a 1,000,000 USD floor on exactly that number, so that day's eligible set may be smaller than an ordinary day's, most of all for stocks, funds and indices. This census was captured at 2026-12-29T10:05:09Z; its 24h volume is the venue's dayNtlVlm at that moment — one moment, not an average. The 24 hours before it hold the whole US session of 2026-12-28, a trading day.

## First reading — TC14's rules, unchanged

Eligible = live, not a duplicate of a larger market on the same underlying, 24h volume at least 1,000,000 USD, and either one of TC13's forty-seven on the first board (HOME) or a stock, index-or-fund, commodity, currency or rates market on a builder board (OUTSIDE).

| class | eligible then | eligible now | 24h volume of the eligible then (USD) | now (USD) |
|---|---:|---:|---:|---:|
| commodity | 5 | 7 | 36,338,823 | 136,054,303 |
| crypto (HOME) | 25 | 23 | 4,293,937,489 | 3,501,784,143 |
| currency | 1 | 2 | 1,964,652 | 6,108,689 |
| index-or-fund | 8 | 11 | 125,058,260 | 782,468,051 |
| stock | 25 | 54 | 183,638,853 | 937,810,092 |
| **all** | 64 | 97 | 4,640,938,077 | 5,364,225,278 |

### HOME: 25 then, 23 now (23 in both)

Entered: nobody.

Left (2):

- `GALA` (crypto) — below the 1,000,000 USD floor — 24h volume 1,198,616 then, 437,715 now
- `INJ` (crypto) — below the 1,000,000 USD floor — 24h volume 1,315,728 then, 729,827 now

### OUTSIDE: 39 then, 74 now (38 in both)

Entered (36):

- `io:GPRO` (stock) — then: below the 1,000,000 USD floor — 24h volume 219,817 then, 12,307,037 now
- `xyz:AAOI` (stock) — then: below the 1,000,000 USD floor — 24h volume 173,282 then, 2,515,640 now
- `xyz:AMD` (stock) — then: below the 1,000,000 USD floor — 24h volume 939,263 then, 6,376,807 now
- `xyz:ARM` (stock) — then: below the 1,000,000 USD floor — 24h volume 139,041 then, 1,205,821 now
- `xyz:ASML` (stock) — then: below the 1,000,000 USD floor — 24h volume 61,393 then, 1,831,130 now
- `xyz:AVGO` (stock) — then: below the 1,000,000 USD floor — 24h volume 347,336 then, 1,522,934 now
- `xyz:BB` (stock) — then: below the 1,000,000 USD floor — 24h volume 124,432 then, 1,528,780 now
- `xyz:BE` (stock) — then: below the 1,000,000 USD floor — 24h volume 198,876 then, 2,143,800 now
- `xyz:CBRS` (stock) — then: below the 1,000,000 USD floor — 24h volume 356,675 then, 5,757,768 now
- `xyz:COPPER` (commodity) — then: below the 1,000,000 USD floor — 24h volume 543,527 then, 2,359,159 now
- `xyz:CRWV` (stock) — then: below the 1,000,000 USD floor — 24h volume 772,291 then, 8,107,654 now
- `xyz:DELL` (stock) — then: below the 1,000,000 USD floor — 24h volume 464,194 then, 2,058,501 now
- `xyz:HIMS` (stock) — then: below the 1,000,000 USD floor — 24h volume 115,502 then, 3,090,303 now
- `xyz:HYUNDAI` (stock) — then: below the 1,000,000 USD floor — 24h volume 35,866 then, 1,237,449 now
- `xyz:JP225` (index-or-fund) — then: below the 1,000,000 USD floor — 24h volume 174,857 then, 1,170,845 now
- `xyz:JPY` (currency) — then: below the 1,000,000 USD floor — 24h volume 725,932 then, 3,298,738 now
- `xyz:LITE` (stock) — then: below the 1,000,000 USD floor — 24h volume 388,523 then, 1,945,816 now
- `xyz:MRNA` (stock) — then: below the 1,000,000 USD floor — 24h volume 403,505 then, 5,160,042 now
- `xyz:MRVL` (stock) — then: below the 1,000,000 USD floor — 24h volume 419,312 then, 2,961,359 now
- `xyz:MSFT` (stock) — then: below the 1,000,000 USD floor — 24h volume 663,214 then, 2,428,955 now
- `xyz:MUU` (index-or-fund) — then: below the 1,000,000 USD floor — 24h volume 107,752 then, 2,090,712 now
- `xyz:NATGAS` (commodity) — then: below the 1,000,000 USD floor — 24h volume 504,497 then, 11,944,276 now
- `xyz:NET` (stock) — then: below the 1,000,000 USD floor — 24h volume 531,369 then, 1,186,194 now
- `xyz:NFLX` (stock) — then: below the 1,000,000 USD floor — 24h volume 341,642 then, 1,367,644 now
- `xyz:ORCL` (stock) — then: below the 1,000,000 USD floor — 24h volume 790,145 then, 1,780,472 now
- `xyz:PLTR` (stock) — then: below the 1,000,000 USD floor — 24h volume 320,834 then, 2,661,782 now
- `xyz:PURRDAT` (stock) — then: below the 1,000,000 USD floor — 24h volume 659,478 then, 4,340,456 now
- `xyz:RKLB` (stock) — then: below the 1,000,000 USD floor — 24h volume 320,123 then, 3,125,219 now
- `xyz:SHAZ` (stock) — then: below the 1,000,000 USD floor — 24h volume 232,691 then, 1,990,109 now
- `xyz:SNXX` (index-or-fund) — then: below the 1,000,000 USD floor — 24h volume 801,582 then, 4,981,664 now
- `xyz:STRC` (stock) — then: below the 1,000,000 USD floor — 24h volume 304,777 then, 1,201,165 now
- `xyz:TLT` (index-or-fund) — then: below the 1,000,000 USD floor — 24h volume 202,466 then, 1,043,785 now
- `xyz:TSM` (stock) — then: below the 1,000,000 USD floor — 24h volume 445,987 then, 2,700,443 now
- `xyz:TWST` (stock) — then: below the 1,000,000 USD floor — 24h volume 17,454 then, 1,063,334 now
- `xyz:WDC` (stock) — then: below the 1,000,000 USD floor — 24h volume 191,516 then, 2,866,061 now
- `xyz:ZHIPU` (stock) — then: below the 1,000,000 USD floor — 24h volume 833,917 then, 5,334,905 now

Left (1):

- `xyz:SMH` (index-or-fund) — below the 1,000,000 USD floor — 24h volume 1,119,416 then, 486,965 now

### The venue's lists

- new listings since the first census: 11
  - `io:DEEPSEEK` — class no-outside-price, DeepSeek (private); 24h volume 0; not eligible: delisted; 24h volume under 1,000,000 USD; class no-outside-price
  - `io:KLSH` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 343,977; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `io:KRAK` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 116,696; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `io:POLY` — class no-outside-price, Polymarket (private; no description published); 24h volume 16,907; not eligible: 24h volume under 1,000,000 USD; class no-outside-price
  - `io:UVXY` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 1,066; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `xyz:COGNITION` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 18,077; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `xyz:CRUSOE` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 2,397; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `xyz:PERP` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 44,509; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `xyz:REVOLUT` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 23,945; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `xyz:SSI` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 1,012; not eligible: 24h volume under 1,000,000 USD; class unsure
  - `xyz:THINK` — class unsure (ABSENT from the class table, so `unsure`); 24h volume 0; not eligible: 24h volume under 1,000,000 USD; class unsure
- gone from the venue's lists: none
- delisted since: `mkts:BVIV`
- live again after being delisted: none
- class changed: none
- new builder boards: none
- builder boards gone: none

### Class unsure

11 market(s) are classed `unsure` and are eligible for nothing: `io:KLSH`, `io:KRAK`, `io:SBE`, `io:UVXY`, `xyz:COGNITION`, `xyz:CRUSOE`, `xyz:PERP`, `xyz:REVOLUT`, `xyz:SSI`, `xyz:THINK`, `xyz:YMTC`.
- absent from the class table (classed `unsure` by rule): `io:KLSH`, `io:KRAK`, `io:UVXY`, `xyz:COGNITION`, `xyz:CRUSOE`, `xyz:PERP`, `xyz:REVOLUT`, `xyz:SSI`, `xyz:THINK`
- in the table as `unsure`: `io:SBE`, `xyz:YMTC`
- live with 24h volume over the floor — these would be candidates if someone classed them: none

## Second reading — the first, plus rules (8) and (12)

Eligible under the second reading: HOME 23, OUTSIDE 71 (first reading: HOME 23, OUTSIDE 74).

**Rule (8) — a leveraged or inverse fund is a duplicate of its plain fund where the venue lists one.** The table is in the script: SOXL and SOXS of SMH; KORU of EWY. It applies only when the plain fund is itself listed and live.

- KORU of EWY: `xyz:KORU` → duplicate of `xyz:EWY`
- SOXL of SMH: `xyz:SOXL`, `io:SOXL` → duplicate of `xyz:SMH` — NOTE: `xyz:SMH` is itself not eligible (24h volume under 1,000,000 USD; 24h volume 486,965), so under this reading nothing on that underlying is eligible
- SOXS of SMH: `xyz:SOXS`, `io:SOXS` → duplicate of `xyz:SMH` — NOTE: `xyz:SMH` is itself not eligible (24h volume under 1,000,000 USD; 24h volume 486,965), so under this reading nothing on that underlying is eligible

Left the eligible set under rule (8): `xyz:KORU`, `xyz:SOXL`, `xyz:SOXS`.

**Rule (12) — listing day.** Where the underlying listed after the market's first trade, bars before the listing day are pre-listing and are not part of the tape. A census reads no tape — no candle was fetched or cut here — so the day is only recorded beside each market as `tape_starts_at`, for whoever next builds a tape. The days are the reviewer's, from news reports, and are UNVERIFIED by this script.

- `xyz:ANT` (Anthropic (listed)): tape starts at **2026-11-19**; bars before it are pre-listing
- `para:ANTH` (Anthropic (listed)): tape starts at **2026-11-19**; bars before it are pre-listing — same underlying as ANT — not eligible
- `io:ANTH` (Anthropic (listed)): tape starts at **2026-11-19**; bars before it are pre-listing — same underlying as ANT — not eligible
- `xyz:CXMT` (CXMT): tape starts at **2026-07-27**; bars before it are pre-listing
- `xyz:SPCX` (SpaceX (listed)): tape starts at **2026-06-12**; bars before it are pre-listing
- `xyz:UNITREE` (Unitree (Yushu Technology)): tape starts at **2026-08-19**; bars before it are pre-listing
- `para:UNITREE` (Unitree (Yushu Technology)): tape starts at **2026-08-19**; bars before it are pre-listing — not eligible

Rule (12) moves nobody in or out of the eligible set.
