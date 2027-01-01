# Atlas Live CLV Tracking

*Generated 2027-01-01 17:48 UTC by `python -m atlas.live report`. Updated on every run
of the tracker. Source tables are the CSVs in `tracking/`, which are committed
alongside this file so the record can be audited row by row.*

> **Atlas generates opinions. Atlas does not generate bets.** Nothing in this
> system computes a stake, an expected profit, a return on investment or a
> Kelly fraction. The only question asked is whether the market moved toward
> Atlas's number after Atlas stated it.

---

## Status: COLLECTING

| | |
|---|---|
| Signals recorded | 1,194 |
| Primary signals | 11 |
| Graded (decided) | 8 |
| Awaiting kickoff | 12 |
| Seasons of tracking | 1 of 2 required |
| Verdict possible at | 124 graded primary signals |

**The record is too short to decide anything.** 8 graded signals against the 124 needed to separate the beat rate from a coin flip. Numbers below are reported because they are the record, not because they mean anything yet.

---

## Kill criteria

Frozen in [`reports/atlas_gamma_assessment.md`](atlas_gamma_assessment.md) before any live
signal existed. They are checked, never tuned.

| Criterion | Observed | Threshold | Graded | Status | Requirement |
|---|---|---|---|---|---|
| CLV beat rate | 1.0000 | 0.55 | 8 | collecting | must stay at or above 55% |
| Mean CLV | 1.4545 | 0.49 | 8 | collecting | must stay at or above 0.49 points |
| Execution window | 0.1818 | 0.5 | 8 | collecting | share of signals where the line had already moved 0.5+ points toward Atlas before it spoke |

---

## Scorecard

### By season

| Season | Signals | Graded | Pushes | Beat rate | 95% low | 95% high | p vs 50% | Mean CLV | Median CLV | Mean CLV (prob) | Flagged |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026 | 11 | 8 | 3 | 1.0000 | 0.6756 | 1.0000 | 0.0039 | 1.4545 | 1 | 0.0381 | 2 |

### By week

| Season | Week | Signals | Graded | Pushes | Beat rate | Mean CLV | Median CLV | Mean CLV (prob) | Flagged |
|---|---|---|---|---|---|---|---|---|---|
| 2026 | 1.0000 | 2 | 2 | 0 | 1.0000 | 4.0000 | 4 | 0.0920 | 0 |
| 2026 | 4.0000 | 1 | 1 | 0 | 1.0000 | 1.0000 | 1 | 0.0460 | 1 |
| 2026 | 6.0000 | 4 | 4 | 0 | 1.0000 | 1.2500 | 1 | 0.0393 | 0 |
| 2026 | 10.0000 | 1 | 0 | 1 | n/a | 0.0000 | 0 | 0.0040 | 0 |
| 2026 | 11.0000 | 1 | 0 | 1 | n/a | 0.0000 | 0 | -0.0110 | 0 |
| 2026 | 13.0000 | 1 | 1 | 0 | 1.0000 | 2.0000 | 2 | 0.0500 | 0 |
| 2026 | 15.0000 | 1 | 0 | 1 | n/a | 0.0000 | 0 | -0.0110 | 1 |

### By day

| Date | Signals | Graded | Pushes | Beat rate | Mean CLV | Median CLV | Mean CLV (prob) | Flagged |
|---|---|---|---|---|---|---|---|---|
| 2026-09-26 | 1 | 1 | 0 | 1.0000 | 1.0000 | 1 | 0.0460 | 1 |
| 2026-10-22 | 4 | 4 | 0 | 1.0000 | 1.2500 | 1 | 0.0393 | 0 |
| 2026-11-07 | 1 | 0 | 1 | n/a | 0.0000 | 0 | 0.0040 | 0 |
| 2026-11-15 | 1 | 0 | 1 | n/a | 0.0000 | 0 | -0.0110 | 0 |
| 2026-11-28 | 1 | 1 | 0 | 1.0000 | 2.0000 | 2 | 0.0500 | 0 |
| 2026-12-12 | 1 | 0 | 1 | n/a | 0.0000 | 0 | -0.0110 | 1 |
| 2026-12-20 | 1 | 1 | 0 | 1.0000 | 3.0000 | 3 | 0.0700 | 0 |
| 2027-01-01 | 1 | 1 | 0 | 1.0000 | 5.0000 | 5 | 0.1140 | 0 |

### By book

| Book | Signals | Graded | Pushes | Beat rate | Mean CLV | Median CLV | Mean CLV (prob) | Flagged |
|---|---|---|---|---|---|---|---|---|
| DraftKings | 11 | 8 | 3 | 1.0000 | 1.4545 | 1 | 0.0381 | 2 |

### Every population, including the ones the criteria ignore

| Population | Signals | Graded | Pushes | Beat rate | 95% low | 95% high | p vs 50% | Mean CLV | Median CLV | Mean CLV (prob) | Flagged |
|---|---|---|---|---|---|---|---|---|---|---|---|
| observed | 1,149 | 938 | 211 | 0.5608 | 0.5288 | 0.5922 | 0.0001 | 0.2763 | 0 | 0.0066 | 146 |
| primary | 11 | 8 | 3 | 1.0000 | 0.6756 | 1.0000 | 0.0039 | 1.4545 | 1 | 0.0381 | 2 |
| secondary | 22 | 18 | 4 | 0.6667 | 0.4375 | 0.8372 | 0.1189 | 0.6364 | 0.5 | 0.0156 | 5 |
| all | 1,182 | 964 | 218 | 0.5664 | 0.5349 | 0.5973 | 0.0000 | 0.2940 | 0 | 0.0071 | 153 |

`primary` is the population the criteria are evaluated on: totals at or above
the historical 90th percentile of disagreement. `secondary` is the same cut on
margins from week 5 onward. `observed` is everything else - recorded because a
tracker that keeps only the signals it likes cannot be audited.

---

## How a signal is graded

Each signal stores two numbers. `open_line` is what the book opened on, which
makes the live record comparable with the historical study. `entry_line` is
what the book was quoting when Atlas formed the opinion, which is the number
that was actually available.

**CLV is graded against `entry_line`.** Grading against the opener would
credit Atlas with movement that happened before it spoke. The difference
between the two is recorded as `pre_signal_move`, and a signal where that
exceeds 0.5 points is flagged - that is Gamma's
third kill criterion, made operational.

A line that never moved is a **push**, not a loss. It is excluded from the
beat rate and reported separately.

---

## Data captured

| Table | Rows | What it holds |
|---|---|---|
| `tracking/games.csv` | 2,010 | every game seen, with kickoff and status |
| `tracking/snapshots.csv` | 34,811 | append-on-change line observations, timestamped |
| `tracking/signals.csv` | 1,194 | immutable opinions |
| `tracking/grades.csv` | 1,182 | one row per graded signal |

---

## What happens at the end

Two complete seasons, then one of two recommendations and no middle ground:
promote Atlas into a real betting system, or terminate it. The criteria above
decide which. They will not be revised in between.
