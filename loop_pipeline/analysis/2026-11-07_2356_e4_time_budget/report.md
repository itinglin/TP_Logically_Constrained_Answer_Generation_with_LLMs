# E4 - Time-matched feedback loop (2026-11-07_2356_e4)

Can a smaller model with the logic-constrained feedback loop match the single answer of `qwen3.5-122b-thinking` within the time that model needs for the same problem?

## 1. Setup and data completeness

- Reference: `qwen3.5-122b-thinking` (Benchmark), 1 round, request timeout 900.0 s
- Challengers (model group): `qwen3.8-flash-next` (Weaker), `gemma4-12b` (Improvable), `ministral-3-14b` (Weaker), `qwen3.6-36b` (Weaker)
- Feedback modes: detailed, minimal, blind; at most 10 rounds; budget = reference problem time on the same problem in the same block
- Held-out cases (12, seed 2026): easy_009, easy_010, easy_005, easy_020, medium_009, medium_010, medium_016, medium_020, hard_016, hard_018, hard_019, hard_020
- Blocks: 1 (complete), 2 (complete), 3 (complete)
- Challenger runs analysed: 432; reference runs: 36; incomplete runs left out: 0; logged errors: 0

**Truncated empty replies.** These rounds hit the output-token limit (`finish_reason = length`) and returned no text. The checker reads an empty reply as an empty graph and reports every book, shelf and `:ParentTopic` link as missing; this analysis counts such a round as *no parseable answer* instead (syntax-invalid, no rule violations). Outcomes are unchanged, but these runs are syntax-recovery rather than logical-correction opportunities, and in the loop the model received feedback about an answer it never gave.

| Model | Condition | Empty truncated rounds | Runs affected |
|---|---|---|---|
| `qwen3.8-flash-next` | blind | 40 | 13 |
| `qwen3.8-flash-next` | detailed | 25 | 6 |
| `qwen3.8-flash-next` | minimal | 22 | 6 |

## 2. Main result: within the reference time

BTSR = 0.5 x (solvable solved rate + unsolvable identified rate), as in Liu Xi's baseline analysis. *Within budget* counts a success only if the successful round finished within the reference time (strict). Gap = BTSR(reference) - BTSR(challenger); because the reference answers in one round, Delta_G = G_1 - G_budget equals the challenger's accuracy gain. Gap closed = Delta_G / G_1 (only when the reference leads in round 1; above 100% means the challenger ended above the reference). CI: 95% stratified problem bootstrap of BTSR(challenger within budget) - BTSR(reference); descriptive only.

| Challenger | Mode | BTSR ref | BTSR@1 | BTSR within budget | Gain (Delta_G) | Gap left | Gap closed | Matched | 95% CI vs ref | W/T/L vs ref | Solvable solved | Unsolvable identified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (Weaker) | detailed | 0.944 | 0.778 | 0.806 | +0.028 | 0.139 | 17% | no | [-0.333, +0.056] | 2/27/7 | 11/18 | 18/18 |
| `qwen3.8-flash-next` (Weaker) | minimal | 0.944 | 0.750 | 0.833 | +0.083 | 0.111 | 43% | no | [-0.278, +0.028] | 2/28/6 | 13/18 | 17/18 |
| `qwen3.8-flash-next` (Weaker) | blind | 0.944 | 0.806 | 0.806 | +0.000 | 0.139 | 0% | no | [-0.306, +0.000] | 2/27/7 | 11/18 | 18/18 |
| `gemma4-12b` (Improvable) | detailed | 0.944 | 0.944 | 0.972 | +0.028 | -0.028 | N/A | yes | [-0.056, +0.111] | 2/33/1 | 17/18 | 18/18 |
| `gemma4-12b` (Improvable) | minimal | 0.944 | 0.917 | 1.000 | +0.083 | -0.056 | 300% | yes | [+0.000, +0.111] | 2/34/0 | 18/18 | 18/18 |
| `gemma4-12b` (Improvable) | blind | 0.944 | 0.944 | 0.972 | +0.028 | -0.028 | N/A | yes | [-0.056, +0.111] | 2/33/1 | 17/18 | 18/18 |
| `ministral-3-14b` (Weaker) | detailed | 0.944 | 0.528 | 0.583 | +0.056 | 0.361 | 13% | no | [-0.444, -0.278] | 2/19/15 | 3/18 | 18/18 |
| `ministral-3-14b` (Weaker) | minimal | 0.944 | 0.528 | 0.611 | +0.083 | 0.333 | 20% | no | [-0.500, -0.167] | 1/22/13 | 7/18 | 15/18 |
| `ministral-3-14b` (Weaker) | blind | 0.944 | 0.528 | 0.472 | -0.056 | 0.472 | -13% | no | [-0.500, -0.417] | 2/15/19 | 0/18 | 17/18 |
| `qwen3.6-36b` (Weaker) | detailed | 0.944 | 0.417 | 0.556 | +0.139 | 0.389 | 26% | no | [-0.472, -0.278] | 0/22/14 | 18/18 | 2/18 |
| `qwen3.6-36b` (Weaker) | minimal | 0.944 | 0.333 | 0.333 | +0.000 | 0.611 | 0% | no | [-0.722, -0.500] | 0/14/22 | 12/18 | 0/18 |
| `qwen3.6-36b` (Weaker) | blind | 0.944 | 0.417 | 0.389 | -0.028 | 0.556 | -5% | no | [-0.722, -0.417] | 0/16/20 | 14/18 | 0/18 |

![BTSR vs reference](e4_btsr_vs_reference.png)

### 2.1 Scoring check: original vs rescored

The checker counts an answer as UNSOLVABLE only if it starts with the word `UNSOLVABLE`. Some models write `UNSATISFIABLE`, misspell the word (`UNSOVABLE`, `UNSOVLABLE`, ...) or put it inside an opening `` ```turtle `` code fence; those answers were counted as invalid Turtle and the loop continued. *Rescored* treats them as UNSOLVABLE answers and cuts the run at that round, which is exactly where the loop would have stopped (Rule 8), so no rerun is needed. The main tables of this report use the original scoring; `*_rescored.csv` hold the rescored tables, `e4_rescored_rounds.csv` lists every rescored run.

Rescored runs: 52 (reference: 1). Words: `UNSATISFIABLE` x25, `UNSATISVABLE` x6, `UNSOLEVABLE` x5, `UNSATVABLE` x4, `UNSOVLABLE` x3, `UNSOVABLE` x3, `UNSVOLVABLE` x2, `UN SOLVABLE` x2, `UNSYOLVABLE` x1, `UNSCOLVABLE` x1.

| Challenger | Mode | Rescored runs | BTSR ref | BTSR within budget | Gap left | Solvable solved | Unsolvable identified | Logical correction | Syntax recovery |
|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 0 | 0.944 -> 0.972 | 0.806 | 0.139 -> 0.167 | 11/18 | 18/18 | 0/0 | 1/8 |
| `qwen3.8-flash-next` | minimal | 0 | 0.944 -> 0.972 | 0.833 | 0.111 -> 0.139 | 13/18 | 17/18 | 0/0 | 3/8 |
| `qwen3.8-flash-next` | blind | 0 | 0.944 -> 0.972 | 0.806 | 0.139 -> 0.167 | 11/18 | 18/18 | 1/1 | 2/6 |
| `gemma4-12b` | detailed | 0 | 0.944 -> 0.972 | 0.972 | -0.028 -> 0.000 | 17/18 | 18/18 | 2/2 | 0/0 |
| `gemma4-12b` | minimal | 0 | 0.944 -> 0.972 | 1.000 | -0.056 -> -0.028 | 18/18 | 18/18 | 1/1 | 0/0 |
| `gemma4-12b` | blind | 0 | 0.944 -> 0.972 | 0.972 | -0.028 -> 0.000 | 17/18 | 18/18 | 0/0 | 0/0 |
| `ministral-3-14b` | detailed | 0 | 0.944 -> 0.972 | 0.583 | 0.361 -> 0.389 | 3/18 | 18/18 | 0/4 | 0/0 |
| `ministral-3-14b` | minimal | 0 | 0.944 -> 0.972 | 0.611 | 0.333 -> 0.361 | 7/18 | 15/18 | 2/5 | 3/5 |
| `ministral-3-14b` | blind | 0 | 0.944 -> 0.972 | 0.472 | 0.472 -> 0.500 | 0/18 | 17/18 | 0/3 | 1/3 |
| `qwen3.6-36b` | detailed | 16 | 0.944 -> 0.972 | 0.556 -> 1.000 | 0.389 -> -0.028 | 18/18 | 2/18 -> 18/18 | 6/6 | 0/15 -> 0/0 |
| `qwen3.6-36b` | minimal | 18 | 0.944 -> 0.972 | 0.333 -> 0.833 | 0.611 -> 0.139 | 12/18 | 0/18 -> 18/18 | 1/6 | 0/18 -> 0/0 |
| `qwen3.6-36b` | blind | 17 | 0.944 -> 0.972 | 0.389 -> 0.833 | 0.556 -> 0.139 | 14/18 | 0/18 -> 16/18 | 1/4 | 0/17 -> 0/0 |

![BTSR vs reference, rescored](e4_btsr_vs_reference_rescored.png)

### 2.2 Checker value: blind retry without a checker

`blind` sends the same neutral self-review instruction every round and never calls the checker in the loop, so nothing tells the model whether an answer is valid and nothing selects an answer. The run is scored on the answer in hand at the deadline (last round finished within the reference time). *Majority* votes over the book placements of those rounds (Turtle parser only, no SHACL). *Oracle* counts a success if any of those rounds was valid: what a checker could have selected. **minimal - blind** isolates the checker signal (stop + keep the valid answer) from the extra rounds; **oracle - last** is the selection value; *lost correct* = runs with a valid answer that the model later overwrote.

| Challenger | BTSR ref | Blind (last) | Blind (majority) | Blind (oracle) | Minimal | Detailed | Minimal - blind (95% CI) | Oracle - last | Lost correct | Solvable solved: last / oracle | Mean rounds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (Weaker) | 0.944 | 0.806 | 0.944 | 0.944 | 0.833 | 0.806 | +0.028 [-0.139, +0.250] | +0.139 | 5/36 | 11 / 16 of 18 | 3.42 |
| `gemma4-12b` (Improvable) | 0.944 | 0.972 | 0.972 | 0.972 | 1.000 | 0.972 | +0.028 [+0.000, +0.083] | +0.000 | 0/36 | 17 / 17 of 18 | 3.86 |
| `ministral-3-14b` (Weaker) | 0.944 | 0.472 | 0.556 | 0.667 | 0.611 | 0.583 | +0.139 [-0.028, +0.306] | +0.194 | 7/36 | 0 / 6 of 18 | 4.06 |
| `qwen3.6-36b` (Weaker) | 0.944 | 0.389 | 0.389 | 0.389 | 0.333 | 0.556 | -0.056 [-0.194, +0.056] | +0.000 | 0/36 | 14 / 14 of 18 | 5.67 |

Reading: if minimal clearly beats blind, the checker signal matters even without any explanation, so a checker is needed wherever no ground truth exists (the case for generating SHACL shapes automatically). If blind (majority) is as good as minimal, plain resampling would suffice.

## 3. Logical correction and syntax recovery (focus of E4)

Definitions follow Liu Xi's baseline analysis. **Logical correction**: solvable problem, round 1 is parseable Turtle with at least one rule violation, and a later round is a valid solution; only these corrections show the value of the KG/SHACL constraint feedback itself. **Syntax recovery**: round 1 is not parseable Turtle, a later answer is parseable and the task ends successfully; this is parser feedback, not constraint feedback. Counts are pooled over blocks; *within budget* also requires the successful round to finish within the reference time. `minimal` tells the model only that the answer is invalid, so a logical correction under `minimal` is found without constraint information.

### 3.1 Rates

| Challenger | Mode | Logical correction (any) | within budget | median round | partial progress | gave up (false UNSOLVABLE) | Syntax recovery (any) | within budget | parseable later | median round |
|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (Weaker) | detailed | 0/0 (N/A) | 0/0 (N/A) | N/A | 0 | 0 | 2/8 (25%) | 1/8 (12%) | 3 | 2.0 |
| `qwen3.8-flash-next` (Weaker) | minimal | 0/0 (N/A) | 0/0 (N/A) | N/A | 0 | 0 | 3/8 (38%) | 3/8 (38%) | 3 | 2 |
| `qwen3.8-flash-next` (Weaker) | blind | 1/1 (100%) | 1/1 (100%) | 7 | 0 | 0 | 2/6 (33%) | 2/6 (33%) | 4 | 4.5 |
| `gemma4-12b` (Improvable) | detailed | 2/2 (100%) | 2/2 (100%) | 2.0 | 0 | 0 | 0/0 (N/A) | 0/0 (N/A) | 0 | N/A |
| `gemma4-12b` (Improvable) | minimal | 1/1 (100%) | 1/1 (100%) | 2 | 0 | 0 | 0/0 (N/A) | 0/0 (N/A) | 0 | N/A |
| `gemma4-12b` (Improvable) | blind | 0/0 (N/A) | 0/0 (N/A) | N/A | 0 | 0 | 0/0 (N/A) | 0/0 (N/A) | 0 | N/A |
| `ministral-3-14b` (Weaker) | detailed | 0/4 (0%) | 0/4 (0%) | N/A | 1 | 3 | 0/0 (N/A) | 0/0 (N/A) | 0 | N/A |
| `ministral-3-14b` (Weaker) | minimal | 2/5 (40%) | 2/5 (40%) | 3.0 | 0 | 2 | 4/5 (80%) | 3/5 (60%) | 5 | 3.0 |
| `ministral-3-14b` (Weaker) | blind | 0/3 (0%) | 0/3 (0%) | N/A | 0 | 3 | 1/3 (33%) | 1/3 (33%) | 3 | 3 |
| `qwen3.6-36b` (Weaker) | detailed | 6/6 (100%) | 6/6 (100%) | 2.0 | 0 | 0 | 0/15 (0%) | 0/15 (0%) | 0 | N/A |
| `qwen3.6-36b` (Weaker) | minimal | 1/6 (17%) | 1/6 (17%) | 2 | 1 | 0 | 0/18 (0%) | 0/18 (0%) | 0 | N/A |
| `qwen3.6-36b` (Weaker) | blind | 1/4 (25%) | 1/4 (25%) | 10 | 0 | 0 | 0/17 (0%) | 0/17 (0%) | 0 | N/A |

Partial progress = a logical-correction opportunity that was not corrected but ended with fewer violations than in round 1.

![Corrections](e4_correction_rates.png)

### 3.2 Constraint information vs retrying (mode pairs)

Differences of the within-budget rates. A positive logical-correction difference means the named violations helped beyond simply being told to try again.

| Challenger | Comparison | Logical correction difference | counts | Syntax recovery difference | counts |
|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed - minimal | N/A | 0/0 vs 0/0 | -0.25 | 1/8 vs 3/8 |
| `qwen3.8-flash-next` | minimal - blind | N/A | 0/0 vs 1/1 | +0.04 | 3/8 vs 2/6 |
| `qwen3.8-flash-next` | detailed - blind | N/A | 0/0 vs 1/1 | -0.21 | 1/8 vs 2/6 |
| `gemma4-12b` | detailed - minimal | +0.00 | 2/2 vs 1/1 | N/A | 0/0 vs 0/0 |
| `gemma4-12b` | minimal - blind | N/A | 1/1 vs 0/0 | N/A | 0/0 vs 0/0 |
| `gemma4-12b` | detailed - blind | N/A | 2/2 vs 0/0 | N/A | 0/0 vs 0/0 |
| `ministral-3-14b` | detailed - minimal | -0.40 | 0/4 vs 2/5 | N/A | 0/0 vs 3/5 |
| `ministral-3-14b` | minimal - blind | +0.40 | 2/5 vs 0/3 | +0.27 | 3/5 vs 1/3 |
| `ministral-3-14b` | detailed - blind | +0.00 | 0/4 vs 0/3 | N/A | 0/0 vs 1/3 |
| `qwen3.6-36b` | detailed - minimal | +0.83 | 6/6 vs 1/6 | +0.00 | 0/15 vs 0/18 |
| `qwen3.6-36b` | minimal - blind | -0.08 | 1/6 vs 1/4 | +0.00 | 0/18 vs 0/17 |
| `qwen3.6-36b` | detailed - blind | +0.75 | 6/6 vs 1/4 | +0.00 | 0/15 vs 0/17 |

Pooled over all challengers (within budget):

| Mode | Logical correction | Syntax recovery |
|---|---|---|
| detailed | 8/12 (67%) | 1/23 (4%) |
| minimal | 4/12 (33%) | 6/31 (19%) |
| blind | 2/8 (25%) | 3/26 (12%) |

### 3.3 Which rules were corrected

All challengers pooled: logical-correction opportunities whose round 1 violated the rule, and how many of them ended with a valid solution within the budget (one run can violate several rules). Per challenger: `e4_rules.csv`.

| Mode | Rule | Opportunities with this rule | Corrected within budget |
|---|---|---|---|
| detailed | Rule 3 | 8 | 4 (50%) |
| detailed | Rule 4 | 5 | 3 (60%) |
| detailed | Rule 7 | 2 | 1 (50%) |
| detailed | Book Consistency | 2 | 1 (50%) |
| detailed | Shelf Consistency | 1 | 1 (100%) |
| detailed | Topic Hierarchy Consistency | 5 | 3 (60%) |
| minimal | Rule 1 | 1 | 0 (0%) |
| minimal | Rule 2 | 1 | 0 (0%) |
| minimal | Rule 3 | 5 | 3 (60%) |
| minimal | Rule 4 | 3 | 1 (33%) |
| minimal | Rule 7 | 1 | 0 (0%) |
| minimal | Book Consistency | 4 | 0 (0%) |
| minimal | Shelf Consistency | 2 | 0 (0%) |
| minimal | Topic Hierarchy Consistency | 4 | 1 (25%) |
| blind | Rule 3 | 3 | 0 (0%) |
| blind | Rule 4 | 1 | 0 (0%) |
| blind | Rule 7 | 2 | 0 (0%) |
| blind | Book Consistency | 2 | 2 (100%) |
| blind | Shelf Consistency | 2 | 2 (100%) |
| blind | Topic Hierarchy Consistency | 5 | 1 (20%) |

### 3.4 BTSR difference between the modes

BTSR within budget of the left mode minus the right mode on the same blocks and problems; the round-1 difference (same prompt in both modes) shows the sampling noise.

| Challenger | Comparison | Pairs | Difference | 95% CI | Round-1 difference (noise) |
|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed - minimal | 36 | -0.028 | [-0.111, +0.056] | +0.028 |
| `qwen3.8-flash-next` | minimal - blind | 36 | +0.028 | [-0.139, +0.250] | -0.056 |
| `qwen3.8-flash-next` | detailed - blind | 36 | +0.000 | [-0.167, +0.222] | -0.028 |
| `gemma4-12b` | detailed - minimal | 36 | -0.028 | [-0.083, +0.000] | +0.028 |
| `gemma4-12b` | minimal - blind | 36 | +0.028 | [+0.000, +0.083] | -0.028 |
| `gemma4-12b` | detailed - blind | 36 | +0.000 | [-0.083, +0.083] | +0.000 |
| `ministral-3-14b` | detailed - minimal | 36 | -0.028 | [-0.194, +0.139] | +0.000 |
| `ministral-3-14b` | minimal - blind | 36 | +0.139 | [-0.028, +0.306] | +0.000 |
| `ministral-3-14b` | detailed - blind | 36 | +0.111 | [+0.028, +0.194] | +0.000 |
| `qwen3.6-36b` | detailed - minimal | 36 | +0.222 | [+0.083, +0.361] | +0.083 |
| `qwen3.6-36b` | minimal - blind | 36 | -0.056 | [-0.194, +0.056] | -0.083 |
| `qwen3.6-36b` | detailed - blind | 36 | +0.167 | [+0.028, +0.361] | -0.000 |

## 4. Other feedback behaviour (Liu Xi's definitions, pooled over blocks)

Recovery rate uses first-round failures as denominator; logical correction uses parseable but rule-violating first answers to solvable problems; syntax recovery uses invalid first Turtle answers. Only logical corrections show the value of the KG/SHACL constraint feedback itself.

| Challenger | Mode | Recovery | Logical correction | Syntax recovery | False UNSOLVABLE | Persistent failure | New-violation rounds | Syntax validity | MRTC | Non-convergence |
|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 250% (20/8) | N/A (0/0) | 25% (2/8) | 0% | 75% | 12% (5/43) | 62% | 1.67 | 17% |
| `qwen3.8-flash-next` | minimal | 244% (22/9) | N/A (0/0) | 38% (3/8) | 0% | 56% | 7% (3/41) | 65% | 1.74 | 14% |
| `qwen3.8-flash-next` | blind | 386% (27/7) | 100% (1/1) | 33% (2/6) | 0% | 86% | 15% (13/87) | 68% | 3.21 | 19% |
| `gemma4-12b` | detailed | 1000% (20/2) | 100% (2/2) | N/A (0/0) | 0% | 0% | 0% (0/20) | 100% | 1.56 | 0% |
| `gemma4-12b` | minimal | 700% (21/3) | 100% (1/1) | N/A (0/0) | 0% | 0% | 0% (0/21) | 100% | 1.58 | 0% |
| `gemma4-12b` | blind | 1650% (33/2) | N/A (0/0) | N/A (0/0) | 6% | 0% | 0% (0/103) | 100% | 3.91 | 0% |
| `ministral-3-14b` | detailed | 106% (18/17) | 0% (0/4) | N/A (0/0) | 78% | 12% | 28% (19/68) | 98% | 2.52 | 3% |
| `ministral-3-14b` | minimal | 118% (20/17) | 40% (2/5) | 80% (4/5) | 56% | 24% | 26% (19/73) | 94% | 2.38 | 6% |
| `ministral-3-14b` | blind | 94% (16/17) | 0% (0/3) | 33% (1/3) | 67% | 35% | 35% (39/110) | 94% | 2.06 | 19% |
| `qwen3.6-36b` | detailed | 38% (8/21) | 100% (6/6) | 0% (0/15) | 0% | 76% | 1% (1/140) | 16% | 1.40 | 44% |
| `qwen3.6-36b` | minimal | 4% (1/24) | 17% (1/6) | 0% (0/18) | 0% | 96% | 0% (0/153) | 22% | 1.08 | 64% |
| `qwen3.6-36b` | blind | 67% (14/21) | 25% (1/4) | 0% (0/17) | 0% | 90% | 0% (0/168) | 45% | 4.88 | 56% |

![Outcome types](e4_outcome_types.png)

## 5. Time and tokens

Time ratio = challenger end-to-end problem time / reference end-to-end problem time (median over runs). Budget stops = runs that ended because the budget was used up before round 10. Late successes = successes after the budget (counted only within K).

| Challenger | Mode | Mean rounds | Median time ratio | Mean problem s | Budget stops | Late successes | Completion-token ratio |
|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 2.19 | 0.295 | 31.3 | 6/36 | 1 | 0.77 |
| `qwen3.8-flash-next` | minimal | 2.14 | 0.317 | 29.6 | 5/36 | 1 | 0.74 |
| `qwen3.8-flash-next` | blind | 3.42 | 0.655 | 41.2 | 20/36 | 0 | 1.14 |
| `gemma4-12b` | detailed | 1.56 | 0.277 | 21.0 | 0/36 | 1 | 0.24 |
| `gemma4-12b` | minimal | 1.58 | 0.306 | 22.0 | 0/36 | 0 | 0.25 |
| `gemma4-12b` | blind | 3.86 | 0.817 | 43.7 | 17/36 | 0 | 0.49 |
| `ministral-3-14b` | detailed | 2.89 | 0.169 | 21.0 | 0/36 | 0 | 0.40 |
| `ministral-3-14b` | minimal | 3.03 | 0.266 | 24.3 | 2/36 | 2 | 0.46 |
| `ministral-3-14b` | blind | 4.06 | 0.278 | 30.6 | 4/36 | 0 | 0.57 |
| `qwen3.6-36b` | detailed | 4.89 | 0.492 | 37.2 | 2/36 | 0 | 0.83 |
| `qwen3.6-36b` | minimal | 5.25 | 1.004 | 53.2 | 15/36 | 1 | 1.18 |
| `qwen3.6-36b` | blind | 5.67 | 0.909 | 62.4 | 27/36 | 2 | 1.43 |

![Anytime curve](e4_anytime_curve.png)

## 6. By difficulty (successes within budget / runs)

| Model | Mode | Easy | Medium | Hard |
|---|---|---|---|---|
| `reference` | - | 12/12 | 11/12 | 11/12 |
| `gemma4-12b` | detailed | 11/12 | 12/12 | 12/12 |
| `gemma4-12b` | minimal | 12/12 | 12/12 | 12/12 |
| `gemma4-12b` | blind | 11/12 | 12/12 | 12/12 |
| `ministral-3-14b` | detailed | 7/12 | 8/12 | 6/12 |
| `ministral-3-14b` | minimal | 10/12 | 8/12 | 4/12 |
| `ministral-3-14b` | blind | 6/12 | 6/12 | 5/12 |
| `qwen3.6-36b` | detailed | 8/12 | 6/12 | 6/12 |
| `qwen3.6-36b` | minimal | 4/12 | 4/12 | 4/12 |
| `qwen3.6-36b` | blind | 6/12 | 5/12 | 3/12 |
| `qwen3.8-flash-next` | detailed | 12/12 | 11/12 | 6/12 |
| `qwen3.8-flash-next` | minimal | 12/12 | 11/12 | 7/12 |
| `qwen3.8-flash-next` | blind | 12/12 | 8/12 | 9/12 |

## 7. Reading notes

- Pilot-scale data: 12 problems per block. One problem changes a per-block success rate by 1/6 within the solvable or unsolvable half; intervals are descriptive, not significance tests.
- An UNSOLVABLE answer ends the loop (Rule 8), so a model that gives up in round 1 gets no feedback and its feedback modes can only differ by sampling noise.
- If the challengers' rounds are much faster than the reference, the budget rarely binds; the comparison is then 'full loop vs single answer' and the anytime curve shows how much of the reference time was actually needed.
- Size labels are service aliases and family/version differ between models, so these results do not isolate a parameter-count effect.

Reproduce: `python loop_pipeline/experiments/e4_analysis.py --group 2026-11-07_2356_e4`
