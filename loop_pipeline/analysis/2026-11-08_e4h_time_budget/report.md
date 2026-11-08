# E4 - Time-matched feedback loop (2026-11-08_e4h)

Can a smaller model with the logic-constrained feedback loop match the single answer of `qwen3.5-122b-thinking` within the time that model needs for the same problem?

## 1. Setup and data completeness

- Reference: `qwen3.5-122b-thinking` (Benchmark), 1 round, request timeout 900.0 s
- Challengers (model group): `qwen3.8-flash-next` (Weaker), `gemma4-12b` (Improvable), `ministral-3-14b` (Weaker), `qwen3.6-36b` (Weaker)
- Feedback modes: detailed; at most 10 rounds; budget = reference problem time on the same problem in the same block
- Held-out cases (30, seed 2026): hardh_001, hardh_002, hardh_003, hardh_004, hardh_005, hardh_006, hardh_007, hardh_008, hardh_009, hardh_010, hardh_011, hardh_012, hardh_013, hardh_014, hardh_015, hardh_016, hardh_017, hardh_018, hardh_019, hardh_020, hardh_021, hardh_022, hardh_023, hardh_024, hardh_025, hardh_026, hardh_027, hardh_028, hardh_029, hardh_030
- Blocks: 1 (complete)
- Challenger runs analysed: 120; reference runs: 30; incomplete runs left out: 0; logged errors: 0

**Truncated empty replies.** These rounds hit the output-token limit (`finish_reason = length`) and returned no text. The checker reads an empty reply as an empty graph and reports every book, shelf and `:ParentTopic` link as missing; this analysis counts such a round as *no parseable answer* instead (syntax-invalid, no rule violations). Outcomes are unchanged, but these runs are syntax-recovery rather than logical-correction opportunities, and in the loop the model received feedback about an answer it never gave.

| Model | Condition | Empty truncated rounds | Runs affected |
|---|---|---|---|
| `qwen3.5-122b-thinking` | reference | 1 | 1 |

## 2. Main result: within the reference time

BTSR = 0.5 x (solvable solved rate + unsolvable identified rate), as in Liu Xi's baseline analysis. *Within budget* counts a success only if the successful round finished within the reference time (strict). Gap = BTSR(reference) - BTSR(challenger); because the reference answers in one round, Delta_G = G_1 - G_budget equals the challenger's accuracy gain. Gap closed = Delta_G / G_1 (only when the reference leads in round 1; above 100% means the challenger ended above the reference). CI: 95% stratified problem bootstrap of BTSR(challenger within budget) - BTSR(reference); descriptive only.

| Challenger | Mode | BTSR ref | BTSR@1 | BTSR within budget | Gain (Delta_G) | Gap left | Gap closed | Matched | 95% CI vs ref | W/T/L vs ref | Solvable solved | Unsolvable identified |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (Weaker) | detailed | 0.867 | 0.967 | 1.000 | +0.033 | -0.133 | N/A | yes | [+0.033, +0.267] | 4/26/0 | 15/15 | 15/15 |
| `gemma4-12b` (Improvable) | detailed | 0.867 | 0.767 | 0.867 | +0.100 | 0.000 | 100% | yes | [-0.167, +0.133] | 3/24/3 | 11/15 | 15/15 |
| `ministral-3-14b` (Weaker) | detailed | 0.867 | 0.500 | 0.500 | +0.000 | 0.367 | 0% | no | [-0.567, -0.167] | 2/15/13 | 3/15 | 12/15 |
| `qwen3.6-36b` (Weaker) | detailed | 0.867 | 0.333 | 0.533 | +0.200 | 0.333 | 38% | no | [-0.433, -0.200] | 1/18/11 | 14/15 | 2/15 |

![BTSR vs reference](e4_btsr_vs_reference.png)

### 2.1 Scoring check: original vs rescored

The checker counts an answer as UNSOLVABLE only if it starts with the word `UNSOLVABLE`. Some models write `UNSATISFIABLE`, misspell the word (`UNSOVABLE`, `UNSOVLABLE`, ...) or put it inside an opening `` ```turtle `` code fence; those answers were counted as invalid Turtle and the loop continued. *Rescored* treats them as UNSOLVABLE answers and cuts the run at that round, which is exactly where the loop would have stopped (Rule 8), so no rerun is needed. The main tables of this report use the original scoring; `*_rescored.csv` hold the rescored tables, `e4_rescored_rounds.csv` lists every rescored run.

Rescored runs: 15 (reference: 1). Words: `UNSATISFIABLE` x7, `UNSOVABLE` x4, `UNSOVLABLE` x2, `UNSATVAILABLE` x1, `UN SOLVABLE` x1.

| Challenger | Mode | Rescored runs | BTSR ref | BTSR within budget | Gap left | Solvable solved | Unsolvable identified | Logical correction | Syntax recovery |
|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 0 | 0.867 -> 0.900 | 1.000 | -0.133 -> -0.100 | 15/15 | 15/15 | 1/1 | 0/0 |
| `gemma4-12b` | detailed | 0 | 0.867 -> 0.900 | 0.867 | 0.000 -> 0.033 | 11/15 | 15/15 | 1/1 | 0/0 |
| `ministral-3-14b` | detailed | 0 | 0.867 -> 0.900 | 0.500 | 0.367 -> 0.400 | 3/15 | 12/15 | 1/6 | 0/2 |
| `qwen3.6-36b` | detailed | 14 | 0.867 -> 0.900 | 0.533 -> 0.967 | 0.333 -> -0.067 | 14/15 | 2/15 -> 15/15 | 6/6 | 0/13 -> 0/0 |

![BTSR vs reference, rescored](e4_btsr_vs_reference_rescored.png)

## 3. Logical correction and syntax recovery (focus of E4)

Definitions follow Liu Xi's baseline analysis. **Logical correction**: solvable problem, round 1 is parseable Turtle with at least one rule violation, and a later round is a valid solution; only these corrections show the value of the KG/SHACL constraint feedback itself. **Syntax recovery**: round 1 is not parseable Turtle, a later answer is parseable and the task ends successfully; this is parser feedback, not constraint feedback. Counts are pooled over blocks; *within budget* also requires the successful round to finish within the reference time. `minimal` tells the model only that the answer is invalid, so a logical correction under `minimal` is found without constraint information.

### 3.1 Rates

| Challenger | Mode | Logical correction (any) | within budget | median round | partial progress | gave up (false UNSOLVABLE) | Syntax recovery (any) | within budget | parseable later | median round |
|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` (Weaker) | detailed | 1/1 (100%) | 1/1 (100%) | 2 | 0 | 0 | 0/0 (N/A) | 0/0 (N/A) | 0 | N/A |
| `gemma4-12b` (Improvable) | detailed | 1/1 (100%) | 1/1 (100%) | 2 | 0 | 0 | 0/0 (N/A) | 0/0 (N/A) | 0 | N/A |
| `ministral-3-14b` (Weaker) | detailed | 1/6 (17%) | 1/6 (17%) | 2 | 1 | 4 | 0/2 (0%) | 0/2 (0%) | 2 | N/A |
| `qwen3.6-36b` (Weaker) | detailed | 6/6 (100%) | 6/6 (100%) | 2.0 | 0 | 0 | 0/13 (0%) | 0/13 (0%) | 0 | N/A |

Partial progress = a logical-correction opportunity that was not corrected but ended with fewer violations than in round 1.

![Corrections](e4_correction_rates.png)

### 3.2 Constraint information vs retrying (mode pairs)

Differences of the within-budget rates. A positive logical-correction difference means the named violations helped beyond simply being told to try again.

| Challenger | Comparison | Logical correction difference | counts | Syntax recovery difference | counts |
|---|---|---|---|---|---|

Pooled over all challengers (within budget):

| Mode | Logical correction | Syntax recovery |
|---|---|---|
| detailed | 9/14 (64%) | 0/15 (0%) |

### 3.3 Which rules were corrected

All challengers pooled: logical-correction opportunities whose round 1 violated the rule, and how many of them ended with a valid solution within the budget (one run can violate several rules). Per challenger: `e4_rules.csv`.

| Mode | Rule | Opportunities with this rule | Corrected within budget |
|---|---|---|---|
| detailed | Rule 2 | 1 | 1 (100%) |
| detailed | Rule 3 | 6 | 2 (33%) |
| detailed | Rule 4 | 5 | 2 (40%) |
| detailed | Book Consistency | 3 | 2 (67%) |
| detailed | Shelf Consistency | 1 | 0 (0%) |
| detailed | Topic Hierarchy Consistency | 11 | 6 (55%) |

### 3.4 BTSR difference between the modes

BTSR within budget of the left mode minus the right mode on the same blocks and problems; the round-1 difference (same prompt in both modes) shows the sampling noise.

| Challenger | Comparison | Pairs | Difference | 95% CI | Round-1 difference (noise) |
|---|---|---|---|---|---|

## 4. Other feedback behaviour (Liu Xi's definitions, pooled over blocks)

Recovery rate uses first-round failures as denominator; logical correction uses parseable but rule-violating first answers to solvable problems; syntax recovery uses invalid first Turtle answers. Only logical corrections show the value of the KG/SHACL constraint feedback itself.

| Challenger | Mode | Recovery | Logical correction | Syntax recovery | False UNSOLVABLE | Persistent failure | New-violation rounds | Syntax validity | MRTC | Non-convergence |
|---|---|---|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 1600% (16/1) | 100% (1/1) | N/A (0/0) | 0% | 0% | 0% (0/16) | 100% | 1.53 | 0% |
| `gemma4-12b` | detailed | 243% (17/7) | 100% (1/1) | N/A (0/0) | 27% | 0% | 0% (0/22) | 100% | 1.69 | 0% |
| `ministral-3-14b` | detailed | 93% (14/15) | 17% (1/6) | 0% (0/2) | 67% | 20% | 38% (31/81) | 98% | 2.38 | 13% |
| `qwen3.6-36b` | detailed | 40% (8/20) | 100% (6/6) | 0% (0/13) | 0% | 70% | 3% (4/127) | 17% | 1.56 | 47% |

![Outcome types](e4_outcome_types.png)

## 5. Time and tokens

Time ratio = challenger end-to-end problem time / reference end-to-end problem time (median over runs). Budget stops = runs that ended because the budget was used up before round 10. Late successes = successes after the budget (counted only within K).

| Challenger | Mode | Mean rounds | Median time ratio | Mean problem s | Budget stops | Late successes | Completion-token ratio |
|---|---|---|---|---|---|---|---|
| `qwen3.8-flash-next` | detailed | 1.53 | 0.324 | 32.4 | 0/30 | 0 | 0.58 |
| `gemma4-12b` | detailed | 1.73 | 0.260 | 30.2 | 0/30 | 0 | 0.23 |
| `ministral-3-14b` | detailed | 3.70 | 0.233 | 38.1 | 1/30 | 1 | 0.49 |
| `qwen3.6-36b` | detailed | 5.23 | 0.524 | 55.2 | 2/30 | 0 | 0.83 |

![Anytime curve](e4_anytime_curve.png)

## 6. By difficulty (successes within budget / runs)

| Model | Mode | Easy | Medium | Hard |
|---|---|---|---|---|
| `reference` | - | - | - | 26/30 |
| `gemma4-12b` | detailed | - | - | 26/30 |
| `ministral-3-14b` | detailed | - | - | 15/30 |
| `qwen3.6-36b` | detailed | - | - | 16/30 |
| `qwen3.8-flash-next` | detailed | - | - | 30/30 |

## 7. Reading notes

- Pilot-scale data: 12 problems per block. One problem changes a per-block success rate by 1/6 within the solvable or unsolvable half; intervals are descriptive, not significance tests.
- An UNSOLVABLE answer ends the loop (Rule 8), so a model that gives up in round 1 gets no feedback and its feedback modes can only differ by sampling noise.
- If the challengers' rounds are much faster than the reference, the budget rarely binds; the comparison is then 'full loop vs single answer' and the anytime curve shows how much of the reference time was actually needed.
- Size labels are service aliases and family/version differ between models, so these results do not isolate a parameter-count effect.

Reproduce: `python loop_pipeline/experiments/e4_analysis.py --group 2026-11-08_e4h`
