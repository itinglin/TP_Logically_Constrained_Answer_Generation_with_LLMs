# E4-H - correction loop on hard problems (2026-11-08_e4h)

Challengers: qwen3.8-flash-next, gemma4-12b, ministral-3-14b, qwen3.6-36b; reference qwen3.5-122b-thinking; modes detailed; blocks [1]; consistency shacl; 30 problems.

Q1 uses group 2026-11-07_2356_e4.

## Q1 - On which problems does the correction loop help?

Earlier E4 group (all difficulties, no new runs). Successes over all challengers and blocks: round 1 -> within the reference time. Easy/Medium are mostly solved in round 1 already, so they leave little room for the loop; the gain is concentrated on Hard problems.

Reference (1 round): Easy: 12/12 | Medium: 11/12 | Hard: 11/12

| Mode | Difficulty | Runs | Round 1 | Within budget | Gain | Logical corrections |
|---|---|---|---|---|---|---|
| detailed | Easy | 48 | 37 (77%) | 38 (79%) | +1 | 2/2 |
| detailed | Medium | 48 | 36 (75%) | 37 (77%) | +1 | 0/0 |
| detailed | Hard | 48 | 23 (48%) | 30 (62%) | +7 | 6/10 |

## Q2 - Can smaller models match the reference within its time on hard problems?

BTSR = 0.5 x (solvable solved rate + unsolvable identified rate). *Within budget*: the successful round finished within the reference's time on the same problem. *Rescored*: UNSOLVABLE variants (UNSATISFIABLE, misspellings) accepted. CI: 95% stratified bootstrap of challenger - reference.

| Challenger | Mode | BTSR ref | BTSR@1 | BTSR within budget | rescored | 95% CI vs ref | Matched | Solvable solved | Unsolvable identified | Median time ratio | Budget stops |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (Weaker) | detailed | 0.867 | 0.967 | 1.000 | 1.000 | [+0.033, +0.267] | yes | 15/15 | 15/15 | 0.32 | 0/30 |
| `gemma4-12b` (Improvable) | detailed | 0.867 | 0.767 | 0.867 | 0.867 | [-0.167, +0.133] | yes | 11/15 | 15/15 | 0.26 | 0/30 |
| `ministral-3-14b` (Weaker) | detailed | 0.867 | 0.500 | 0.500 | 0.500 | [-0.567, -0.167] | no | 3/15 | 12/15 | 0.23 | 1/30 |
| `qwen3.6-36b` (Weaker) | detailed | 0.867 | 0.333 | 0.533 | 0.967 | [-0.433, -0.200] | no | 14/15 | 2/15 | 0.52 | 2/30 |

## Q3 - Where do the gains come from?

### Q3a - Gain sources

Runs that failed in round 1 and succeeded within the budget, by type. *Logical correction*: solvable, round 1 parseable with rule violations, later valid; split into *assignment* (round 1 violates a placement rule, Rules 2-7) and *graph completeness* (round 1 only omits or misstates given facts: Rule 1, topic hierarchy / Rule 9, book or shelf consistency; the placements may already be valid). Only assignment corrections bear on assignment reasoning. *Syntax recovery*: round 1 not parseable, later success. *Late UNSOLVABLE*: unsolvable, round 1 tried a solution, a later round answered UNSOLVABLE. *Lost*: round-1 success that only finished after the budget. The BTSR columns add up to the BTSR gain (within budget - round 1).

| Challenger | Mode | Logical correction | of which assignment | of which graph completeness | Syntax recovery | Late UNSOLVABLE | Other | Lost | Logical share of gains | BTSR logical | BTSR syntax | BTSR other | BTSR lost | BTSR gain |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemma4-12b` | detailed | 1/1 (100%) | 0/0 | 1/1 | 0/0 (N/A) | 1 | 1 | 0 | 33% | +0.033 | +0.000 | +0.067 | +0.000 | 0.100 |
| `ministral-3-14b` | detailed | 1/6 (17%) | 1/5 | 0/1 | 0/2 (0%) | 1 | 0 | 2 | 50% | +0.033 | +0.000 | +0.033 | -0.067 | 0.000 |
| `qwen3.6-36b` | detailed | 6/6 (100%) | 2/2 | 4/4 | 0/13 (0%) | 0 | 0 | 0 | 100% | +0.200 | +0.000 | +0.000 | +0.000 | 0.200 |
| `qwen3.8-flash-next` | detailed | 1/1 (100%) | 0/0 | 1/1 | 0/0 (N/A) | 0 | 0 | 0 | 100% | +0.033 | +0.000 | +0.000 | +0.000 | 0.033 |
| **all challengers** | detailed | 9/14 (64%) | 3/7 | 6/7 | 0/15 (0%) | 2 | 1 | 2 | 75% | +0.075 | +0.000 | +0.025 | -0.017 | 0.083 |

**Rescored** (UNSOLVABLE variants such as UNSATISFIABLE or misspellings accepted as UNSOLVABLE, run cut at that round; see e4_analysis.py). A run whose only problem was the misspelled final word then counts as a round-1 success, so it no longer appears as a syntax recovery.

| Challenger | Mode | Logical correction | of which assignment | of which graph completeness | Syntax recovery | Late UNSOLVABLE | Other | Lost | Logical share of gains | BTSR logical | BTSR syntax | BTSR other | BTSR lost | BTSR gain |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemma4-12b` | detailed | 1/1 (100%) | 0/0 | 1/1 | 0/0 (N/A) | 1 | 1 | 0 | 33% | +0.033 | +0.000 | +0.067 | +0.000 | 0.100 |
| `ministral-3-14b` | detailed | 1/6 (17%) | 1/5 | 0/1 | 0/2 (0%) | 1 | 0 | 2 | 50% | +0.033 | +0.000 | +0.033 | -0.067 | 0.000 |
| `qwen3.6-36b` | detailed | 6/6 (100%) | 2/2 | 4/4 | 0/0 (N/A) | 0 | 0 | 0 | 100% | +0.200 | +0.000 | +0.000 | +0.000 | 0.200 |
| `qwen3.8-flash-next` | detailed | 1/1 (100%) | 0/0 | 1/1 | 0/0 (N/A) | 0 | 0 | 0 | 100% | +0.033 | +0.000 | +0.000 | +0.000 | 0.033 |
| **all challengers** | detailed | 9/14 (64%) | 3/7 | 6/7 | 0/2 (0%) | 2 | 1 | 2 | 75% | +0.075 | +0.000 | +0.025 | -0.017 | 0.083 |

### Q3b - Do the edits follow the logical-correction information?

Round transitions k -> k+1 on solvable problems that start from a parseable answer with SHACL violations (Rules 1-9 and consistency checks) and end in a parseable answer. *Flagged* books are named in a violation or stand on a shelf named in one. *Precision*: changed books that were flagged. *Chance*: expected precision if the same number of books had been moved at random. *Lift* = precision / chance; *p*: one-sided permutation test (10000 resamples); *p exact*: the same test computed exactly. *Assignment violations*: transitions whose round-k answer violates a placement rule (Rules 2-7). *Resolved*: share of the round-k rule violations that are gone in round k+1; *new*: rule violations per transition that were not there before. *Unchanged*: the next answer keeps every placement (e.g. it only adds missing :ParentTopic links or facts).

| Challenger | Mode | Subset | Transitions | Unchanged | Changed books flagged | Chance | Lift | p | p exact | Books changed (mean share) | Violations resolved | New violations |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gemma4-12b` | detailed | all transitions | 1 | 1 | 0/0 (N/A) | N/A | N/A | N/A | N/A | 0% | 100% | 0.00 |
| `gemma4-12b` | detailed | runs with a logical correction | 1 | 1 | 0/0 (N/A) | N/A | N/A | N/A | N/A | 0% | 100% | 0.00 |
| `ministral-3-14b` | detailed | all transitions | 4 | 0 | 10/11 (91%) | 66% | 1.39 | 0.0288 | 0.0321 | 20% | 60% | 1.25 |
| `ministral-3-14b` | detailed | runs with a logical correction | 1 | 0 | 1/1 (100%) | 31% | 3.25 | 0.3088 | 0.3077 | 8% | 100% | 0.00 |
| `ministral-3-14b` | detailed | assignment violations | 4 | 0 | 10/11 (91%) | 66% | 1.39 | 0.0288 | 0.0321 | 20% | 60% | 1.25 |
| `ministral-3-14b` | detailed | assignment violations, runs with a logical correction | 1 | 0 | 1/1 (100%) | 31% | 3.25 | 0.3088 | 0.3077 | 8% | 100% | 0.00 |
| `qwen3.6-36b` | detailed | all transitions | 7 | 4 | 12/19 (63%) | 45% | 1.39 | 0.0242 | 0.0256 | 21% | 100% | 0.14 |
| `qwen3.6-36b` | detailed | runs with a logical correction | 7 | 4 | 12/19 (63%) | 45% | 1.39 | 0.0242 | 0.0256 | 21% | 100% | 0.14 |
| `qwen3.6-36b` | detailed | assignment violations | 3 | 0 | 12/19 (63%) | 45% | 1.39 | 0.0242 | 0.0256 | 49% | 100% | 0.33 |
| `qwen3.6-36b` | detailed | assignment violations, runs with a logical correction | 3 | 0 | 12/19 (63%) | 45% | 1.39 | 0.0242 | 0.0256 | 49% | 100% | 0.33 |
| `qwen3.8-flash-next` | detailed | all transitions | 1 | 0 | 2/8 (25%) | 14% | 1.75 | 0.3080 | 0.3077 | 57% | 100% | 0.00 |
| `qwen3.8-flash-next` | detailed | runs with a logical correction | 1 | 0 | 2/8 (25%) | 14% | 1.75 | 0.3080 | 0.3077 | 57% | 100% | 0.00 |
| **all challengers** | detailed | all transitions | 13 | 5 | 24/38 (63%) | 45% | 1.42 | 0.0003 | 0.0006 | 22% | 80% | 0.46 |
| **all challengers** | detailed | runs with a logical correction | 10 | 5 | 15/28 (54%) | 36% | 1.49 | 0.0045 | 0.0040 | 21% | 100% | 0.10 |
| **all challengers** | detailed | assignment violations | 7 | 0 | 22/30 (73%) | 53% | 1.39 | 0.0024 | 0.0016 | 33% | 76% | 0.86 |
| **all challengers** | detailed | assignment violations, runs with a logical correction | 4 | 0 | 13/20 (65%) | 45% | 1.46 | 0.0113 | 0.0106 | 39% | 100% | 0.25 |

Reading: a lift clearly above 1 (small p) means the model moved the books the violations point to, not random ones, i.e. it used the logical-correction information. A small mean share of changed books means local repairs rather than rewrites.

Reproduce: `python loop_pipeline/experiments/e4_gain_sources.py --group 2026-11-08_e4h --q1-group 2026-11-07_2356_e4`
