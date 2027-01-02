# FORWARD — the four frozen books on bars no rule saw

pin: 2027-01-02T08:00:00Z · snapshot `fwd_20270102`
generated: 2027-01-02T10:00:17Z

Not a result. No book is scored before its own n reaches 30. R = net of fees and funding.

| book | rows | n | Σ net R | mean | Σ without best | asset-cluster 90 % of mean | open | status |
|---|---|---:|---:|---:|---:|---|---:|---|
| v6 | appended | 5 | +3.074 | +0.615 | -1.268 | [-0.53, +2.56] (4 assets) | 1 | **UNSCORED** |
| v6 | unseen | 5 | +3.074 | +0.615 | -1.268 | [-0.53, +2.56] (4 assets) | 1 | **UNSCORED** |
| trg912 | appended | 7 | +3.466 | +0.495 | -1.295 | [-0.51, +1.40] (4 assets) | 0 | **UNSCORED** |
| trg912 | unseen | 6 | +3.549 | +0.591 | -1.212 | [-0.83, +1.58] (4 assets) | 0 | **UNSCORED** |
| gated-v6-oldtide | appended | 4 | +4.103 | +1.026 | -0.238 | n < 5 | 0 | **UNSCORED** |
| gated-v6-oldtide | unseen | 4 | +4.103 | +1.026 | -0.238 | n < 5 | 0 | **UNSCORED** |
| gated-v6-combined | appended | 2 | +3.719 | +1.859 | -0.623 | n < 5 | 0 | **UNSCORED** |
| gated-v6-combined | unseen | 2 | +3.719 | +1.859 | -0.623 | n < 5 | 0 | **UNSCORED** |

- **appended** = closed, entry bar closed after 2026-09-21T16:00:00Z (the opening).
- **unseen** = the same, after 2026-09-25T00:00:00Z; after 2026-10-08T22:52:13Z for gated-v6-combined.
- The two gated books are v6 minus refused rows, so the books share campaigns: never add them up.
- gated-v6-combined's own spec counts only entries after its freeze commit: n 2.

## Campaigns

Books: v6 · 912 = trg912 · old = gated-v6-oldtide · comb = gated-v6-combined; `*` = unseen for that book. Times are bar closes, UTC.

| asset | side | entry | exit | why | net R | MFE | MAE | books |
|---|---|---|---|---|---:|---:|---:|---|
| SOL | long | 2026-09-24T20 | 2026-10-08T08 | bell_12_89 | -0.083 | +0.70 | -0.28 | 912 |
| ETH | long | 2026-09-27T04 | 2026-10-07T04 | stop | -0.737 | +0.98 | -1.26 | 912* |
| BTC | long | 2026-09-27T08 | 2026-09-28T08 | stop | -1.044 | +0.20 | -1.07 | 912* |
| BTC | long | 2026-10-01T20 | 2026-10-07T04 | stop | -0.034 | +1.34 | -0.58 | v6* old* |
| NEAR | long | 2026-10-16T00 | 2026-10-18T12 | bell_12_89 | -0.576 | +0.26 | -0.97 | 912* |
| NEAR | long | 2026-10-16T12 | 2026-10-18T12 | bell_12_89 | -0.623 | +0.01 | -0.99 | v6* old* comb* |
| ZEC | long | 2026-11-04T16 | 2026-11-05T16 | stop | -1.030 | +0.57 | -1.85 | v6* |
| ETH | short | 2026-11-06T00 | 2026-11-23T04 | stop | +4.761 | +6.71 | -0.16 | 912* |
| ETH | short | 2026-11-06T08 | 2026-11-23T04 | stop | +4.342 | +6.16 | -0.23 | v6* old* comb* |
| NEAR | short | 2026-12-09T08 | 2026-12-19T04 | stop | +1.902 | +3.10 | -0.57 | 912* |
| NEAR | short | 2026-12-21T00 | 2026-12-29T20 | stop | +0.418 | +3.39 | -0.20 | v6* old* |
| SOL | short | 2026-12-30T20 | 2026-12-31T00 | bell_12_89 | -0.757 | +0.06 | -0.80 | 912* |
| SOL | short | 2027-01-02T04 | OPEN | marked to pin | +0.591 | +0.72 | +0.00 | v6* |

## Proof

- ledger `research_outputs/forward1/LEDGER_FORWARD1.jsonl` · head `8548bf98849237b9…`
- F1 CONTROL PASS · v6 at 2026-09-25T00:00:00Z: n 200, sum net_r 40.807566 · book shas (v6, trg912) equal TC11-X's: True
- F4 GATE PASS · kept 110 (+56.6072 R) / refused 90 of 200
