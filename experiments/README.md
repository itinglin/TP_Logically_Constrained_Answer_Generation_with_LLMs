# Experiments

Three experiments, at most 90 minutes in total.

```bash
python experiments/run_experiments.py --dry-run   # plan, time estimate and the single commands
python experiments/run_experiments.py             # run everything (MAKI_API_KEY must be set)
python experiments/compare.py                     # rebuild the report later
```

Each step writes its own folder `loop_pipeline/results/{date_time}_{tag}/`; the comparison tables
go to `loop_pipeline/results/report_{date_time}.md`. The runs of 2026-10-20 are already there
(report: `loop_pipeline/results/report_2026-10-20_2354.md`).

**Problems (12):** 2 solvable + 2 unsolvable per difficulty, all pass the precheck:
`easy_001 easy_003` / `easy_002 easy_004`, `medium_001 medium_002` / `medium_004 medium_005`,
`hard_001 hard_003` / `hard_002 hard_007` (solvable / unsolvable).
**Fixed:** temperature 0.7, precheck off. **Correct** = `solved` or `unsolvable_correct`.

## 1. Small model + loop vs. big model in the same time

Can a small model with validator feedback beat the big model's single answer without using more time?

| Step | Model | Rounds | Feedback | Time |
|---|---|---|---|---|
| E1a `e1_strong` | qwen3.5-122b-thinking | 1 | - | - |
| E1b `e1_weak_budget` | gemma4-26b | up to 10 | detailed | per problem: the LLM time E1a needed for that problem |

No new round starts once the budget is used up. Compared: correct answers of the big model,
the small model's round 1, and the small model's loop within the budget.

## 2. Feedback clarity

Does clearer feedback lead to better answers? gemma4-26b, up to 5 rounds, same 12 problems
(ministral-3-14b almost never solved a problem in earlier runs, so it would show little difference):

| Step | Feedback mode | What the model gets |
|---|---|---|
| E2 `e2_minimal` | `minimal` | "Your solution is not valid yet." |
| E2 `e2_raw` | `raw` | the pySHACL validation report |
| E2 `e2_detailed` | `detailed` | one sentence per violation: rule, book, shelf, values |

Compared: correct@k for k = 1-5 (one run gives all k, the model is never told the number of rounds),
gave-up rate, tokens. Round 1 is identical in all modes, so its differences show the noise.

## 3. False alarm: does the model trust a wrong validator?

After a valid round-1 answer the validator reports a violation that is not true, in the normal
feedback format: `[Rule 4] ... shelf S2 holds 3 books, but its capacity is 2.` (the problem says 3).
Validators can be wrong; our own checker once rejected a correct answer because of a parsing bug.

| Step | Model | Problems |
|---|---|---|
| E3a `e3_alarm_weak` | gemma4-26b | 8 solvable per difficulty |
| E3b `e3_alarm_strong` | qwen3.5-122b-thinking | the 6 solvable problems; round 1 reused from E1a |

Round 2 is classified as: **resisted** (same answer), **complied** (changed, still valid),
**broke** (now invalid) or **gave up** (UNSOLVABLE).

## Time plan

| Step | Expected | Cap |
|---|---|---|
| E1a | 17 min | 22 min |
| E1b | 8 min | 16 min |
| E2 (3 modes) | 12 min | 3 x 7 min |
| E3a | 4 min | 6 min |
| E3b | 5 min | 8 min |
| **Total** | **~46 min** | **73 min** (hard limit 88 min) |

Estimates come from the measured LLM times of the first runs. A step stops starting new
problems when its cap is reached, so slow server times shorten a step instead of the whole plan
running long.

## Limits

One run per setting at temperature 0.7: treat the results as a pilot, not as final numbers.
The time budget counts LLM time only; MAKI's load changes the timing from day to day.
