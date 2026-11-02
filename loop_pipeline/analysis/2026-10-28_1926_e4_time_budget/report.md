# E4 - Time-matched feedback loop (2026-10-28_1926_e4)

Can a smaller (C/D) model with the logic-constrained feedback loop match the single answer of `qwen3.5-122b-thinking` within the time that model needs for the same problem?

## 1. Setup and data completeness

- Reference: `qwen3.5-122b-thinking`, 1 round, request timeout 900.0 s
- Challengers (Liu Xi category): `qwen3.8-flash-next` (C), `gemma4-12b` (C), `ministral-3-14b` (D), `qwen3.6-36b` (D)
- Feedback modes: detailed, minimal, blind; at most 10 rounds; budget = reference problem time on the same problem in the same block
- Held-out cases (12, seed 2026): easy_009, easy_010, easy_005, easy_020, medium_009, medium_010, medium_016, medium_020, hard_016, hard_018, hard_019, hard_020
- Blocks: 1 (complete), 2 (complete), 3 (complete)
- Challenger runs analysed: 432; reference runs: 36; incomplete runs left out: 0; logged errors: 0

## 2. Main result: within the reference time

BTSR = 0.5 x (solvable solved rate + unsolvable identified rate), as in Liu Xi's baseline analysis. *Within budget* counts a success only if the successful round finished within the reference time (strict). Gap = BTSR(reference) - BTSR(challenger); because the reference answers in one round, Delta_G = G_1 - G_budget equals the challenger's accuracy gain. Gap closed = Delta_G / G_1 (only when the reference leads in round 1; above 100% means the challenger ended above the reference). CI: 95% stratified problem bootstrap of BTSR(challenger within budget) - BTSR(reference); descriptive only.

| Challenger | Mode | BTSR ref | BTSR@1 | BTSR within budget | Gain (Delta_G) | Gap left | Gap closed | Matched | 95% CI vs ref | W/T/L vs ref | Solvable solved | Unsolvable identified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (C) | detailed | 0.861 | 0.778 | 0.889 | +0.111 | -0.028 | 133% | yes | [-0.083, +0.167] | 4/29/3 | 14/18 | 18/18 |
| `qwen3.8-flash-next` (C) | minimal | 0.861 | 0.861 | 1.000 | +0.139 | -0.139 | N/A | yes | [+0.056, +0.222] | 5/31/0 | 18/18 | 18/18 |
| `qwen3.8-flash-next` (C) | blind | 0.861 | 0.806 | 0.778 | -0.028 | 0.083 | -50% | no | [-0.194, +0.028] | 4/25/7 | 10/18 | 18/18 |
| `gemma4-12b` (C) | detailed | 0.861 | 0.000 | 0.528 | +0.528 | 0.333 | 61% | no | [-0.472, -0.194] | 1/22/13 | 2/18 | 17/18 |
| `gemma4-12b` (C) | minimal | 0.861 | 0.000 | 0.444 | +0.444 | 0.417 | 52% | no | [-0.528, -0.306] | 1/19/16 | 0/18 | 16/18 |
| `gemma4-12b` (C) | blind | 0.861 | 0.000 | 0.556 | +0.556 | 0.306 | 65% | no | [-0.389, -0.222] | 1/23/12 | 2/18 | 18/18 |
| `ministral-3-14b` (D) | detailed | 0.861 | 0.000 | 0.444 | +0.444 | 0.417 | 52% | no | [-0.611, -0.222] | 1/19/16 | 3/18 | 13/18 |
| `ministral-3-14b` (D) | minimal | 0.861 | 0.000 | 0.444 | +0.444 | 0.417 | 52% | no | [-0.500, -0.333] | 0/21/15 | 0/18 | 16/18 |
| `ministral-3-14b` (D) | blind | 0.861 | 0.056 | 0.444 | +0.389 | 0.417 | 48% | no | [-0.500, -0.333] | 0/21/15 | 0/18 | 16/18 |
| `qwen3.6-36b` (D) | detailed | 0.861 | 0.139 | 0.500 | +0.361 | 0.361 | 50% | no | [-0.500, -0.194] | 3/17/16 | 12/18 | 6/18 |
| `qwen3.6-36b` (D) | minimal | 0.861 | 0.111 | 0.444 | +0.333 | 0.417 | 44% | no | [-0.556, -0.250] | 2/17/17 | 12/18 | 4/18 |
| `qwen3.6-36b` (D) | blind | 0.861 | 0.139 | 0.222 | +0.083 | 0.639 | 12% | no | [-0.806, -0.472] | 2/9/25 | 7/18 | 1/18 |

![BTSR vs reference](e4_btsr_vs_reference.png)

### 2.1 Scoring check: original vs rescored

The checker counts an answer as UNSOLVABLE only if it starts with the word `UNSOLVABLE`. Some models write `UNSATISFIABLE`, misspell the word (`UNSOVABLE`, `UNSOVLABLE`, ...) or put it inside an opening `` ```turtle `` code fence; those answers were counted as invalid Turtle and the loop continued. *Rescored* treats them as UNSOLVABLE answers and cuts the run at that round, which is exactly where the loop would have stopped (Rule 8), so no rerun is needed. The main tables of this report use the original scoring; `*_rescored.csv` hold the rescored tables, `e4_rescored_rounds.csv` lists every rescored run.

Rescored runs: 30 (reference: 0). Words: `UNSATISFIABLE` x22, `UNSOLVABLE` x3, `UNSOVLABLE` x2, `UNSOVABLE` x2, `UNSAOLVABLE` x1.

| Challenger | Mode | Rescored runs | BTSR ref | BTSR within budget | Gap left | Solvable solved | Unsolvable identified | Logical correction | Syntax recovery |
|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 0 | 0.861 | 0.889 | -0.028 | 14/18 | 18/18 | 2/6 | 2/2 |
| `qwen3.8-flash-next` | minimal | 0 | 0.861 | 1.000 | -0.139 | 18/18 | 18/18 | 4/4 | 1/1 |
| `qwen3.8-flash-next` | blind | 0 | 0.861 | 0.778 | 0.083 | 10/18 | 18/18 | 1/5 | 0/2 |
| `gemma4-12b` | detailed | 0 | 0.861 | 0.528 | 0.333 | 2/18 | 17/18 | 2/17 | 2/3 |
| `gemma4-12b` | minimal | 0 | 0.861 | 0.444 | 0.417 | 0/18 | 16/18 | 0/17 | 3/4 |
| `gemma4-12b` | blind | 0 | 0.861 | 0.556 | 0.306 | 2/18 | 18/18 | 2/16 | 2/4 |
| `ministral-3-14b` | detailed | 3 | 0.861 | 0.444 -> 0.472 | 0.417 -> 0.389 | 3/18 | 13/18 -> 14/18 | 3/16 | 0/4 -> 1/4 |
| `ministral-3-14b` | minimal | 0 | 0.861 | 0.444 | 0.417 | 0/18 | 16/18 | 0/17 | 1/3 |
| `ministral-3-14b` | blind | 0 | 0.861 | 0.444 | 0.417 | 0/18 | 16/18 | 0/15 | 2/4 |
| `qwen3.6-36b` | detailed | 8 | 0.861 | 0.500 -> 0.667 | 0.361 -> 0.194 | 12/18 -> 11/18 | 6/18 -> 13/18 | 8/14 -> 7/14 | 4/9 -> 5/5 |
| `qwen3.6-36b` | minimal | 10 | 0.861 | 0.444 -> 0.611 | 0.417 -> 0.250 | 12/18 -> 11/18 | 4/18 -> 11/18 | 7/13 | 5/11 -> 4/5 |
| `qwen3.6-36b` | blind | 9 | 0.861 | 0.222 -> 0.417 | 0.639 -> 0.444 | 7/18 | 1/18 -> 8/18 | 3/14 | 0/7 -> 1/3 |

![BTSR vs reference, rescored](e4_btsr_vs_reference_rescored.png)

### 2.2 Checker value: blind retry without a checker

`blind` sends the same neutral self-review instruction every round and never calls the checker in the loop, so nothing tells the model whether an answer is valid and nothing selects an answer. The run is scored on the answer in hand at the deadline (last round finished within the reference time). *Majority* votes over the book placements of those rounds (Turtle parser only, no SHACL). *Oracle* counts a success if any of those rounds was valid: what a checker could have selected. **minimal - blind** isolates the checker signal (stop + keep the valid answer) from the extra rounds; **oracle - last** is the selection value; *lost correct* = runs with a valid answer that the model later overwrote.

| Challenger | BTSR ref | Blind (last) | Blind (majority) | Blind (oracle) | Minimal | Detailed | Minimal - blind (95% CI) | Oracle - last | Lost correct | Solvable solved: last / oracle | Mean rounds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (C) | 0.861 | 0.778 | 0.917 | 0.917 | 1.000 | 0.889 | +0.222 [+0.111, +0.361] | +0.139 | 5/36 | 10 / 15 of 18 | 3.44 |
| `gemma4-12b` (C) | 0.861 | 0.556 | 0.528 | 0.611 | 0.444 | 0.528 | -0.111 [-0.194, -0.028] | +0.056 | 2/36 | 2 / 4 of 18 | 2.61 |
| `ministral-3-14b` (D) | 0.861 | 0.444 | 0.444 | 0.472 | 0.444 | 0.444 | +0.000 [-0.083, +0.083] | +0.028 | 1/36 | 0 / 1 of 18 | 2.81 |
| `qwen3.6-36b` (D) | 0.861 | 0.222 | 0.222 | 0.222 | 0.444 | 0.500 | +0.222 [+0.028, +0.444] | +0.000 | 0/36 | 7 / 7 of 18 | 8.81 |

Reading: if minimal clearly beats blind, the checker signal matters even without any explanation, so a checker is needed wherever no ground truth exists (the case for generating SHACL shapes automatically). If blind (majority) is as good as minimal, plain resampling would suffice.

## 3. Logical correction and syntax recovery (focus of E4)

Definitions follow Liu Xi's baseline analysis. **Logical correction**: solvable problem, round 1 is parseable Turtle with at least one rule violation, and a later round is a valid solution; only these corrections show the value of the KG/SHACL constraint feedback itself. **Syntax recovery**: round 1 is not parseable Turtle, a later answer is parseable and the task ends successfully; this is parser feedback, not constraint feedback. Counts are pooled over blocks; *within budget* also requires the successful round to finish within the reference time. `minimal` tells the model only that the answer is invalid, so a logical correction under `minimal` is found without constraint information.

### 3.1 Rates

| Challenger | Mode | Logical correction (any) | within budget | median round | partial progress | gave up (false UNSOLVABLE) | Syntax recovery (any) | within budget | parseable later | median round |
|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (C) | detailed | 3/6 (50%) | 2/6 (33%) | 7 | 0 | 0 | 2/2 (100%) | 2/2 (100%) | 2 | 2.5 |
| `qwen3.8-flash-next` (C) | minimal | 4/4 (100%) | 4/4 (100%) | 4.0 | 0 | 0 | 1/1 (100%) | 1/1 (100%) | 1 | 6 |
| `qwen3.8-flash-next` (C) | blind | 1/5 (20%) | 1/5 (20%) | 8 | 0 | 0 | 0/2 (0%) | 0/2 (0%) | 2 | N/A |
| `gemma4-12b` (C) | detailed | 2/17 (12%) | 2/17 (12%) | 3.5 | 3 | 9 | 2/3 (67%) | 2/3 (67%) | 3 | 2.0 |
| `gemma4-12b` (C) | minimal | 0/17 (0%) | 0/17 (0%) | N/A | 0 | 15 | 3/4 (75%) | 3/4 (75%) | 4 | 2 |
| `gemma4-12b` (C) | blind | 2/16 (12%) | 2/16 (12%) | 7.5 | 0 | 13 | 2/4 (50%) | 2/4 (50%) | 4 | 2.0 |
| `ministral-3-14b` (D) | detailed | 3/16 (19%) | 3/16 (19%) | 2 | 2 | 11 | 0/4 (0%) | 0/4 (0%) | 4 | N/A |
| `ministral-3-14b` (D) | minimal | 0/17 (0%) | 0/17 (0%) | N/A | 1 | 16 | 1/3 (33%) | 1/3 (33%) | 2 | 2 |
| `ministral-3-14b` (D) | blind | 0/15 (0%) | 0/15 (0%) | N/A | 0 | 14 | 2/4 (50%) | 2/4 (50%) | 4 | 2.0 |
| `qwen3.6-36b` (D) | detailed | 8/14 (57%) | 8/14 (57%) | 5.0 | 6 | 0 | 4/9 (44%) | 4/9 (44%) | 4 | 2.5 |
| `qwen3.6-36b` (D) | minimal | 7/13 (54%) | 7/13 (54%) | 2 | 4 | 2 | 5/11 (45%) | 5/11 (45%) | 5 | 2 |
| `qwen3.6-36b` (D) | blind | 3/14 (21%) | 3/14 (21%) | 10 | 3 | 0 | 0/7 (0%) | 0/7 (0%) | 0 | N/A |

Partial progress = a logical-correction opportunity that was not corrected but ended with fewer violations than in round 1.

![Corrections](e4_correction_rates.png)

### 3.2 Constraint information vs retrying (mode pairs)

Differences of the within-budget rates. A positive logical-correction difference means the named violations helped beyond simply being told to try again.

| Challenger | Comparison | Logical correction difference | counts | Syntax recovery difference | counts |
|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed - minimal | -0.67 | 2/6 vs 4/4 | +0.00 | 2/2 vs 1/1 |
| `qwen3.8-flash-next` | minimal - blind | +0.80 | 4/4 vs 1/5 | +1.00 | 1/1 vs 0/2 |
| `qwen3.8-flash-next` | detailed - blind | +0.13 | 2/6 vs 1/5 | +1.00 | 2/2 vs 0/2 |
| `gemma4-12b` | detailed - minimal | +0.12 | 2/17 vs 0/17 | -0.08 | 2/3 vs 3/4 |
| `gemma4-12b` | minimal - blind | -0.12 | 0/17 vs 2/16 | +0.25 | 3/4 vs 2/4 |
| `gemma4-12b` | detailed - blind | -0.01 | 2/17 vs 2/16 | +0.17 | 2/3 vs 2/4 |
| `ministral-3-14b` | detailed - minimal | +0.19 | 3/16 vs 0/17 | -0.33 | 0/4 vs 1/3 |
| `ministral-3-14b` | minimal - blind | +0.00 | 0/17 vs 0/15 | -0.17 | 1/3 vs 2/4 |
| `ministral-3-14b` | detailed - blind | +0.19 | 3/16 vs 0/15 | -0.50 | 0/4 vs 2/4 |
| `qwen3.6-36b` | detailed - minimal | +0.03 | 8/14 vs 7/13 | -0.01 | 4/9 vs 5/11 |
| `qwen3.6-36b` | minimal - blind | +0.32 | 7/13 vs 3/14 | +0.45 | 5/11 vs 0/7 |
| `qwen3.6-36b` | detailed - blind | +0.36 | 8/14 vs 3/14 | +0.44 | 4/9 vs 0/7 |

Pooled over all challengers (within budget):

| Mode | Logical correction | Syntax recovery |
|---|---|---|
| detailed | 15/53 (28%) | 8/18 (44%) |
| minimal | 11/51 (22%) | 10/19 (53%) |
| blind | 6/50 (12%) | 4/17 (24%) |

### 3.3 Which rules were corrected

All challengers pooled: logical-correction opportunities whose round 1 violated the rule, and how many of them ended with a valid solution within the budget (one run can violate several rules). Per challenger: `e4_rules.csv`.

| Mode | Rule | Opportunities with this rule | Corrected within budget |
|---|---|---|---|
| detailed | Rule 3 | 37 | 10 (27%) |
| detailed | Rule 4 | 24 | 4 (17%) |
| detailed | Rule 6 | 7 | 2 (29%) |
| detailed | Rule 7 | 7 | 1 (14%) |
| detailed | Rule 9 | 2 | 1 (50%) |
| detailed | Given facts | 25 | 4 (16%) |
| minimal | Rule 1 | 1 | 0 (0%) |
| minimal | Rule 2 | 2 | 0 (0%) |
| minimal | Rule 3 | 40 | 7 (18%) |
| minimal | Rule 4 | 28 | 3 (11%) |
| minimal | Rule 5 | 1 | 0 (0%) |
| minimal | Rule 6 | 1 | 1 (100%) |
| minimal | Rule 7 | 7 | 0 (0%) |
| minimal | Rule 9 | 4 | 1 (25%) |
| minimal | Given facts | 27 | 6 (22%) |
| blind | Rule 1 | 2 | 0 (0%) |
| blind | Rule 2 | 2 | 0 (0%) |
| blind | Rule 3 | 33 | 2 (6%) |
| blind | Rule 4 | 26 | 2 (8%) |
| blind | Rule 6 | 2 | 0 (0%) |
| blind | Rule 7 | 7 | 0 (0%) |
| blind | Rule 9 | 3 | 1 (33%) |
| blind | Given facts | 28 | 1 (4%) |

### 3.4 BTSR difference between the modes

BTSR within budget of the left mode minus the right mode on the same blocks and problems; the round-1 difference (same prompt in both modes) shows the sampling noise.

| Challenger | Comparison | Pairs | Difference | 95% CI | Round-1 difference (noise) |
|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed - minimal | 36 | -0.111 | [-0.222, +0.000] | -0.083 |
| `qwen3.8-flash-next` | minimal - blind | 36 | +0.222 | [+0.111, +0.361] | +0.056 |
| `qwen3.8-flash-next` | detailed - blind | 36 | +0.111 | [+0.056, +0.167] | -0.028 |
| `gemma4-12b` | detailed - minimal | 36 | +0.083 | [-0.028, +0.194] | +0.000 |
| `gemma4-12b` | minimal - blind | 36 | -0.111 | [-0.194, -0.028] | +0.000 |
| `gemma4-12b` | detailed - blind | 36 | -0.028 | [-0.111, +0.056] | +0.000 |
| `ministral-3-14b` | detailed - minimal | 36 | +0.000 | [-0.194, +0.194] | +0.000 |
| `ministral-3-14b` | minimal - blind | 36 | +0.000 | [-0.083, +0.083] | -0.056 |
| `ministral-3-14b` | detailed - blind | 36 | +0.000 | [-0.222, +0.194] | -0.056 |
| `qwen3.6-36b` | detailed - minimal | 36 | +0.056 | [-0.167, +0.278] | +0.028 |
| `qwen3.6-36b` | minimal - blind | 36 | +0.222 | [+0.028, +0.444] | -0.028 |
| `qwen3.6-36b` | detailed - blind | 36 | +0.278 | [+0.111, +0.472] | +0.000 |

## 4. Other feedback behaviour (Liu Xi's definitions, pooled over blocks)

Recovery rate uses first-round failures as denominator; logical correction uses parseable but rule-violating first answers to solvable problems; syntax recovery uses invalid first Turtle answers. Only logical corrections show the value of the KG/SHACL constraint feedback itself.

| Challenger | Mode | Recovery | Logical correction | Syntax recovery | False UNSOLVABLE | Persistent failure | New-violation rounds | Syntax validity | MRTC | Non-convergence |
|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 62% (5/8) | 50% (3/6) | 100% (2/2) | 0% | 25% | 19% (7/37) | 93% | 1.67 | 8% |
| `qwen3.8-flash-next` | minimal | 100% (5/5) | 100% (4/4) | 100% (1/1) | 0% | 0% | 26% (5/19) | 93% | 1.53 | 0% |
| `qwen3.8-flash-next` | blind | 129% (9/7) | 20% (1/5) | 0% (0/2) | 0% | 71% | 34% (30/88) | 90% | 2.96 | 22% |
| `gemma4-12b` | detailed | 56% (20/36) | 12% (2/17) | 67% (2/3) | 56% | 25% | 32% (19/60) | 94% | 2.55 | 17% |
| `gemma4-12b` | minimal | 47% (17/36) | 0% (0/17) | 75% (3/4) | 89% | 11% | 13% (6/47) | 88% | 2.35 | 8% |
| `gemma4-12b` | blind | 56% (20/36) | 12% (2/16) | 50% (2/4) | 83% | 6% | 16% (9/58) | 86% | 2.80 | 3% |
| `ministral-3-14b` | detailed | 44% (16/36) | 19% (3/16) | 0% (0/4) | 72% | 36% | 66% (105/159) | 81% | 4.19 | 19% |
| `ministral-3-14b` | minimal | 44% (16/36) | 0% (0/17) | 33% (1/3) | 89% | 44% | 46% (49/106) | 88% | 3.12 | 11% |
| `ministral-3-14b` | blind | 44% (15/34) | 0% (0/15) | 50% (2/4) | 94% | 21% | 43% (28/65) | 93% | 2.12 | 8% |
| `qwen3.6-36b` | detailed | 42% (13/31) | 57% (8/14) | 44% (4/9) | 0% | 55% | 30% (57/192) | 71% | 2.89 | 50% |
| `qwen3.6-36b` | minimal | 38% (12/32) | 54% (7/13) | 45% (5/11) | 11% | 62% | 8% (14/170) | 59% | 1.75 | 50% |
| `qwen3.6-36b` | blind | 23% (7/31) | 21% (3/14) | 0% (0/7) | 0% | 90% | 6% (16/281) | 68% | 8.25 | 78% |

![Outcome types](e4_outcome_types.png)

## 5. Time and tokens

Time ratio = challenger end-to-end problem time / reference end-to-end problem time (median over runs). Budget stops = runs that ended because the budget was used up before round 10. Late successes = successes after the budget (counted only within K).

| Challenger | Mode | Mean rounds | Median time ratio | Mean problem s | Budget stops | Late successes | Completion-token ratio |
|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 2.03 | 0.156 | 28.7 | 3/36 | 1 | 0.80 |
| `qwen3.8-flash-next` | minimal | 1.53 | 0.169 | 20.0 | 0/36 | 0 | 0.57 |
| `qwen3.8-flash-next` | blind | 3.44 | 0.595 | 42.8 | 16/36 | 0 | 1.26 |
| `gemma4-12b` | detailed | 2.67 | 0.576 | 43.6 | 6/36 | 1 | 0.23 |
| `gemma4-12b` | minimal | 2.31 | 0.431 | 34.7 | 3/36 | 1 | 0.19 |
| `gemma4-12b` | blind | 2.61 | 0.209 | 19.0 | 3/36 | 0 | 0.23 |
| `ministral-3-14b` | detailed | 5.42 | 0.199 | 17.7 | 0/36 | 0 | 0.37 |
| `ministral-3-14b` | minimal | 3.94 | 0.114 | 11.1 | 2/36 | 0 | 0.23 |
| `ministral-3-14b` | blind | 2.81 | 0.055 | 6.6 | 1/36 | 0 | 0.14 |
| `qwen3.6-36b` | detailed | 6.33 | 0.266 | 20.9 | 1/36 | 0 | 0.46 |
| `qwen3.6-36b` | minimal | 5.72 | 0.283 | 28.7 | 4/36 | 0 | 0.67 |
| `qwen3.6-36b` | blind | 8.81 | 0.596 | 41.0 | 9/36 | 0 | 0.85 |

![Anytime curve](e4_anytime_curve.png)

## 6. By difficulty (successes within budget / runs)

| Model | Mode | Easy | Medium | Hard |
|---|---|---|---|---|
| `reference` | - | 10/12 | 11/12 | 10/12 |
| `gemma4-12b` | detailed | 6/12 | 6/12 | 7/12 |
| `gemma4-12b` | minimal | 6/12 | 6/12 | 4/12 |
| `gemma4-12b` | blind | 8/12 | 6/12 | 6/12 |
| `ministral-3-14b` | detailed | 8/12 | 6/12 | 2/12 |
| `ministral-3-14b` | minimal | 5/12 | 6/12 | 5/12 |
| `ministral-3-14b` | blind | 4/12 | 6/12 | 6/12 |
| `qwen3.6-36b` | detailed | 6/12 | 5/12 | 7/12 |
| `qwen3.6-36b` | minimal | 4/12 | 6/12 | 6/12 |
| `qwen3.6-36b` | blind | 4/12 | 2/12 | 2/12 |
| `qwen3.8-flash-next` | detailed | 12/12 | 12/12 | 8/12 |
| `qwen3.8-flash-next` | minimal | 12/12 | 12/12 | 12/12 |
| `qwen3.8-flash-next` | blind | 10/12 | 11/12 | 7/12 |

## 7. Reading notes

- Pilot-scale data: 12 problems per block. One problem changes a per-block success rate by 1/6 within the solvable or unsolvable half; intervals are descriptive, not significance tests.
- An UNSOLVABLE answer ends the loop (Rule 8), so a model that gives up in round 1 gets no feedback and its feedback modes can only differ by sampling noise.
- If the challengers' rounds are much faster than the reference, the budget rarely binds; the comparison is then 'full loop vs single answer' and the anytime curve shows how much of the reference time was actually needed.
- Size labels are service aliases and family/version differ between models, so these results do not isolate a parameter-count effect.

Reproduce: `python loop_pipeline/experiments/e4_analysis.py --group 2026-10-28_1926_e4`
