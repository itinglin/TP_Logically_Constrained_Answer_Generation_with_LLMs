# Baseline Model Comparison & Representative Model Selection

## 1. Objective and Baseline Setup

This report refines the comparison of all 14 variants in `2026-10-25_0118_baseline`. It first classifies models by final balanced task performance and LLM latency, then uses feedback behavior, reliability, size labels, and family contrasts to recommend a smaller set for future experiments. The research goal is to test whether iterative logical feedback helps initially weaker models and whether it can narrow performance gaps between smaller- and larger-labelled models.

The baseline contains 10 problems (7 solvable, 3 unsolvable), up to five sequential feedback rounds, temperature 0.7, detailed feedback, and no precheck. This analysis uses the existing logs only: **no inference was rerun and no source result or ground-truth file was changed**. With one trajectory per model–case pair and only ten cases, the classification is exploratory rather than statistically validated.

## 2. Evaluation Framework and Classification Methodology

### 2.1 Existing metrics and timing boundary

The repository's original terminology is retained: Pass@1, Pass@K (K=5), ΔAccuracy, Solvable solved, Unsolvable identified, Unsolved, Gave up on solvable, total_rounds, Syntax validity, tokens, and response time. Pass@K means success within up to five sequential feedback rounds, not conventional independent-sample pass@k.

`stats.jsonl` contains 309 round records and complete coverage of 14 × 10 model–case pairs. First-round success is reconstructed directly from `expected_solvable` with the logged `conforms` and `unsolvable` checker fields. Final success uses the existing `solved` and `unsolvable_correct` outcomes. There are no `checker_mismatch` outcomes.

Response time is LLM-only time. Average response time per problem sums every attempted round for a model and divides by ten. The historical logs do not contain `problem_seconds`, so per-problem end-to-end time cannot be recovered. The 6,888.3-second experiment duration is consistent with the monotonic timer and model batch times; the local timestamps cross the Europe/Berlin daylight-saving rollback.

### 2.2 Derived Metric: Balanced Task Success Rate

Because Pass@K weights the seven solvable and three unsolvable cases by their observed frequency, this report adds a project-specific macro average:

`BTSR = 0.5 × (S / N_s + U / N_u)`

Here `S` is correctly solved solvable cases and `U` is correctly identified unsolvable cases. BTSR@1 uses first-round outcomes, BTSR@K uses the final outcome within K=5, and `Delta BTSR = BTSR@K − BTSR@1`. An incorrect `UNSOLVABLE` on a solvable case is a failure. BTSR is inspired by macro-averaging, but this task-specific definition and its thresholds are project choices rather than universal standards.

### 2.3 Pareto rule and mutually exclusive categories

Pareto membership is computed against all 14 models using full-precision values. The objectives are to maximize BTSR@K and minimize average total LLM response time per problem. A model is dominated if another is no worse on both objectives and strictly better on at least one. Tokens and rounds remain supporting evidence; they are not silently included in the frontier.

| Category | Reproducible rule | Interpretation |
|---|---|---|
| **A** | BTSR@K ≥ 0.75 and globally Pareto-efficient | High performance with a favorable BTSR–latency trade-off |
| **B** | BTSR@K ≥ 0.75 and Pareto-dominated | High performance, but a better BTSR–latency option exists |
| **C** | 0.50 ≤ BTSR@K < 0.75 | Intermediate or trivial-baseline-level performance |
| **D** | BTSR@K < 0.50 | Below the always-`UNSOLVABLE` reference |

The 0.75 boundary is an intentionally inclusive operational target for this exploratory study, not a validated cutoff. The 0.50 boundary has a concrete task interpretation: always answering `UNSOLVABLE` yields S=0 and U=N_u, hence BTSR=0.50. Category C therefore does not by itself imply useful solution generation. Feedback responsiveness is deliberately separate from A/B/C/D because the categories describe final performance and efficiency, not the mechanism by which a model got there.

## 3. Model Performance Comparison

| Model | Size | Pass@1 | Pass@K | ΔAccuracy | Solvable solved | Unsolvable identified | BTSR@1* | BTSR@K* | Delta BTSR* | Avg. rounds | Avg. response/problem | Total tokens |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 12B (alias) | 10% | 30% | +20 pp | 0/7 | 3/3 | 0.167 | 0.500 | +0.333 | 2.5 | 17.3s | 98,860 |
| gemma4-26b-thinking | 26B (alias) | 60% | 100% | +40 pp | 7/7 | 3/3 | 0.714 | 1.000 | +0.286 | 1.8 | 83.5s | 194,707 |
| llama-3.3-70b | 70B (alias) | 10% | 20% | +10 pp | 1/7 | 1/3 | 0.167 | 0.238 | +0.071 | 4.3 | 45.9s | 172,252 |
| maki-chat | Not recorded | 10% | 40% | +30 pp | 1/7 | 3/3 | 0.167 | 0.571 | +0.405 | 2.1 | 168.7s | 117,301 |
| minicpm5-2b | 2B (alias) | 40% | 40% | +0 pp | 1/7 | 3/3 | 0.571 | 0.571 | +0.000 | 1.0 | 13.3s | 64,850 |
| ministral-3-14b | 14B (alias) | 0% | 20% | +20 pp | 0/7 | 2/3 | 0.000 | 0.333 | +0.333 | 3.5 | 9.9s | 140,773 |
| qwen3.5-122b | 122B (alias) | 30% | 40% | +10 pp | 1/7 | 3/3 | 0.405 | 0.571 | +0.167 | 2.2 | 68.8s | 116,918 |
| qwen3.5-122b-thinking | 122B (alias) | 80% | 90% | +10 pp | 6/7 | 3/3 | 0.857 | 0.929 | +0.071 | 1.1 | 135.6s | 125,162 |
| qwen3.6-36b | 36B (alias) | 30% | 40% | +10 pp | 3/7 | 1/3 | 0.310 | 0.381 | +0.071 | 3.5 | 14.7s | 172,236 |
| qwen3.6-36b-thinking | 36B (alias) | 90% | 100% | +10 pp | 7/7 | 3/3 | 0.929 | 1.000 | +0.071 | 1.1 | 43.9s | 109,419 |
| qwen3.8-27b | 27B (alias) | 50% | 70% | +20 pp | 4/7 | 3/3 | 0.452 | 0.786 | +0.333 | 1.7 | 12.1s | 91,341 |
| qwen3.8-27b-short | 27B (alias) | 40% | 50% | +10 pp | 3/7 | 2/3 | 0.381 | 0.548 | +0.167 | 1.9 | 10.3s | 87,701 |
| qwen3.8-27b-thinking | 27B (alias) | 80% | 100% | +20 pp | 7/7 | 3/3 | 0.857 | 1.000 | +0.143 | 1.2 | 13.1s | 70,809 |
| qwen3.8-flash-next | Not recorded | 30% | 70% | +40 pp | 5/7 | 2/3 | 0.405 | 0.690 | +0.286 | 3.0 | 47.5s | 184,298 |

*Derived Metrics.* BTSR makes the outcome composition visible. For example, `gemma4-12b` reaches Pass@K 30% but BTSR@K 0.500 because it solved 0/7 solvable cases. In contrast, the three perfect final models have BTSR@K 1.000, but their latency and feedback trajectories differ substantially.

### Performance by difficulty (final success within K; successes / cases)

| Model | Easy | Medium | Hard |
|---|---|---|---|
| gemma4-12b | 1/3 | 1/3 | 1/4 |
| gemma4-26b-thinking | 3/3 | 3/3 | 4/4 |
| llama-3.3-70b | 0/3 | 2/3 | 0/4 |
| maki-chat | 2/3 | 1/3 | 1/4 |
| minicpm5-2b | 2/3 | 1/3 | 1/4 |
| ministral-3-14b | 0/3 | 1/3 | 1/4 |
| qwen3.5-122b | 2/3 | 1/3 | 1/4 |
| qwen3.5-122b-thinking | 3/3 | 3/3 | 3/4 |
| qwen3.6-36b | 2/3 | 1/3 | 1/4 |
| qwen3.6-36b-thinking | 3/3 | 3/3 | 4/4 |
| qwen3.8-27b | 2/3 | 3/3 | 2/4 |
| qwen3.8-27b-short | 1/3 | 2/3 | 2/4 |
| qwen3.8-27b-thinking | 3/3 | 3/3 | 4/4 |
| qwen3.8-flash-next | 3/3 | 3/3 | 1/4 |

These are final outcomes after **up to five rounds**, not results from a mandatory fifth round.

## 4. Performance–Efficiency Trade-offs

![BTSR@K vs response time](btsrk_vs_response_time.png)

The global BTSR–latency Pareto frontier contains ministral-3-14b, qwen3.8-27b, qwen3.8-27b-short, qwen3.8-27b-thinking. The red outline and dashed line show the frontier. Dominated models may still be selected when they provide a distinctive size, family, configuration, or feedback comparison.

![Feedback improvement](feedback_improvement.png)

The original Pass@1/Pass@K figure is retained for continuity. High final performance is not equivalent to efficiency: `qwen3.8-27b-thinking` used 130.9 LLM-seconds and 70,809 tokens, versus 834.6 seconds and 194,707 tokens for `gemma4-26b-thinking`. Time and tokens are operational metrics, not direct measures of price or energy.

## 5. Feedback Effectiveness and Failure Patterns

Feedback evidence informs representative selection but does not define a fifth category. Two models with the same primary category may have very different correction paths.

![Derived feedback outcomes](feedback_outcomes.png)

| Model | Category | BTSR@1 | BTSR@K | Delta BTSR | Recovered | Recovery rate* | Logical corrections | Successful syntax recoveries | Main failure pattern |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | C | 0.167 | 0.500 | +0.333 | 2 | 22% | — | — | 6/7 false UNSOLVABLE; 2 persistent-failure cases; new violations in 3 cases |
| gemma4-26b-thinking | B | 0.714 | 1.000 | +0.286 | 4 | 100% | — | hard_001, hard_003, hard_004, medium_002 | intermediate syntax instability |
| llama-3.3-70b | D | 0.167 | 0.238 | +0.071 | 1 | 11% | medium_002 | — | 4 persistent-failure cases; new violations in 8 cases |
| maki-chat | C | 0.167 | 0.571 | +0.405 | 3 | 33% | easy_001 | hard_002 | 6/7 false UNSOLVABLE; intermediate syntax instability; new violations in 2 cases |
| minicpm5-2b | C | 0.571 | 0.571 | +0.000 | 0 | 0% | — | — | 6/7 false UNSOLVABLE |
| ministral-3-14b | D | 0.000 | 0.333 | +0.333 | 2 | 20% | — | — | 5/7 false UNSOLVABLE; 4 persistent-failure cases; new violations in 6 cases |
| qwen3.5-122b | C | 0.405 | 0.571 | +0.167 | 1 | 14% | — | — | 4/7 false UNSOLVABLE; 2 persistent-failure cases; new violations in 3 cases |
| qwen3.5-122b-thinking | B | 0.857 | 0.929 | +0.071 | 1 | 50% | medium_002 | — | 1/7 false UNSOLVABLE |
| qwen3.6-36b | D | 0.310 | 0.381 | +0.071 | 1 | 14% | easy_003 | — | 6 persistent-failure cases; new violations in 6 cases |
| qwen3.6-36b-thinking | B | 0.929 | 1.000 | +0.071 | 1 | 100% | hard_001 | — | No final failure observed in this sample |
| qwen3.8-27b | A | 0.452 | 0.786 | +0.333 | 2 | 40% | — | medium_004 | 3/7 false UNSOLVABLE; intermediate syntax instability |
| qwen3.8-27b-short | C | 0.381 | 0.548 | +0.167 | 1 | 17% | — | medium_004 | 3/7 false UNSOLVABLE; 2 persistent-failure cases; intermediate syntax instability; new violations in 2 cases |
| qwen3.8-27b-thinking | A | 0.857 | 1.000 | +0.143 | 2 | 100% | easy_003, hard_004 | — | No final failure observed in this sample |
| qwen3.8-flash-next | C | 0.405 | 0.690 | +0.286 | 4 | 57% | hard_004, medium_002 | easy_001, medium_001 | 3 persistent-failure cases; intermediate syntax instability; new violations in 2 cases |

Feedback Recovery Rate, detailed in the CSV, divides successful post-round-one recoveries by first-round failures. Successful syntax recovery here requires an invalid first Turtle answer, a later parseable answer, and eventual task success. Logical correction requires a parseable but constraint-violating first solution followed by a valid solution. Correct `UNSOLVABLE` recovery is recorded separately in the CSV. These descriptors can overlap for the same case, so their counts should not be added. Zero recovery is descriptive only: it may reflect premature termination, persistent failure, or few recovery opportunities.

### Output reliability

| Model | Unsolved | Gave up on solvable | False UNSOLVABLE Rate* | Syntax validity |
|---|---|---|---|---|
| gemma4-12b | 7 | 6 | 86% | 24/25 (96%) |
| gemma4-26b-thinking | 0 | 0 | 0% | 10/18 (56%) |
| llama-3.3-70b | 6 | 0 | 0% | 43/43 (100%) |
| maki-chat | 6 | 6 | 86% | 20/21 (95%) |
| minicpm5-2b | 6 | 6 | 86% | 10/10 (100%) |
| ministral-3-14b | 7 | 5 | 71% | 30/35 (86%) |
| qwen3.5-122b | 6 | 4 | 57% | 22/22 (100%) |
| qwen3.5-122b-thinking | 1 | 1 | 14% | 11/11 (100%) |
| qwen3.6-36b | 4 | 0 | 0% | 34/35 (97%) |
| qwen3.6-36b-thinking | 0 | 0 | 0% | 11/11 (100%) |
| qwen3.8-27b | 3 | 3 | 43% | 15/17 (88%) |
| qwen3.8-27b-short | 4 | 3 | 43% | 18/19 (95%) |
| qwen3.8-27b-thinking | 0 | 0 | 0% | 12/12 (100%) |
| qwen3.8-flash-next | 2 | 0 | 0% | 27/30 (90%) |

### Violation patterns

| Model | Σ n_violations | Σ fixed | Σ new | Cases with new violations* | Persistent failure cases* | Top rules |
|---|---|---|---|---|---|---|
| gemma4-12b | 54 | 27 | 5 | 3 | 2 | Rule 3×33, Rule 4×8, Rule 7×8 |
| gemma4-26b-thinking | 8 | 4 | 0 | 0 | 0 | Turtle syntax×8 |
| llama-3.3-70b | 178 | 89 | 57 | 8 | 4 | Rule 3×89, Rule 4×36, Given facts×22 |
| maki-chat | 61 | 19 | 2 | 2 | 0 | Rule 3×42, Given facts×8, Rule 4×6 |
| minicpm5-2b | 0 | 0 | 0 | 0 | 0 | — |
| ministral-3-14b | 133 | 69 | 36 | 6 | 4 | Rule 3×57, Given facts×32, Rule 4×18 |
| qwen3.5-122b | 66 | 36 | 9 | 3 | 2 | Rule 3×26, Given facts×18, Rule 4×11 |
| qwen3.5-122b-thinking | 2 | 1 | 0 | 0 | 0 | Rule 7×2 |
| qwen3.6-36b | 240 | 59 | 26 | 6 | 6 | Rule 3×136, Rule 4×45, Given facts×26 |
| qwen3.6-36b-thinking | 1 | 1 | 0 | 0 | 0 | Given facts×1 |
| qwen3.8-27b | 15 | 6 | 0 | 0 | 0 | Rule 3×13, Turtle syntax×2 |
| qwen3.8-27b-short | 45 | 13 | 4 | 2 | 2 | Rule 3×34, Given facts×8, Rule 4×2 |
| qwen3.8-27b-thinking | 7 | 4 | 0 | 0 | 0 | Rule 3×5, Rule 4×2 |
| qwen3.8-flash-next | 27 | 8 | 4 | 2 | 3 | Given facts×19, Rule 3×4, Turtle syntax×3 |

Violation totals grow with the number of rounds and must be read with success and round counts. The clearest distinct patterns are premature `UNSOLVABLE` responses (`gemma4-12b`, `maki-chat`, `minicpm5-2b`), persistent logical violations despite valid syntax (`llama-3.3-70b`), and successful but syntax-unstable recovery (`gemma4-26b-thinking`). Fixed violations alone are not proof of successful feedback because new violations can be introduced in the same trajectory.

## 6. Quantitative Model Classification

![Category distribution](category_distribution.png)

| Model | Size | Pass@1 | Pass@K | Solvable rate | Unsolvable rate | BTSR@1 | BTSR@K | Delta | LLM s/problem | Pareto | Category | Rule trace |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 12B (alias) | 10% | 30% | 0/7 (0%) | 3/3 (100%) | 0.167 | 0.500 | +0.333 | 17.28s | No | C | 0.50 ≤ BTSR@K 0.500 < 0.75. |
| gemma4-26b-thinking | 26B (alias) | 60% | 100% | 7/7 (100%) | 3/3 (100%) | 0.714 | 1.000 | +0.286 | 83.46s | No | B | BTSR@K 1.000 ≥ 0.75, but Pareto-dominated on BTSR–latency. |
| llama-3.3-70b | 70B (alias) | 10% | 20% | 1/7 (14%) | 1/3 (33%) | 0.167 | 0.238 | +0.071 | 45.86s | No | D | BTSR@K 0.238 < the 0.50 always-UNSOLVABLE reference. |
| maki-chat | Not recorded | 10% | 40% | 1/7 (14%) | 3/3 (100%) | 0.167 | 0.571 | +0.405 | 168.69s | No | C | 0.50 ≤ BTSR@K 0.571 < 0.75. |
| minicpm5-2b | 2B (alias) | 40% | 40% | 1/7 (14%) | 3/3 (100%) | 0.571 | 0.571 | +0.000 | 13.26s | No | C | 0.50 ≤ BTSR@K 0.571 < 0.75. |
| ministral-3-14b | 14B (alias) | 0% | 20% | 0/7 (0%) | 2/3 (67%) | 0.000 | 0.333 | +0.333 | 9.87s | Yes | D | BTSR@K 0.333 < the 0.50 always-UNSOLVABLE reference. |
| qwen3.5-122b | 122B (alias) | 30% | 40% | 1/7 (14%) | 3/3 (100%) | 0.405 | 0.571 | +0.167 | 68.77s | No | C | 0.50 ≤ BTSR@K 0.571 < 0.75. |
| qwen3.5-122b-thinking | 122B (alias) | 80% | 90% | 6/7 (86%) | 3/3 (100%) | 0.857 | 0.929 | +0.071 | 135.62s | No | B | BTSR@K 0.929 ≥ 0.75, but Pareto-dominated on BTSR–latency. |
| qwen3.6-36b | 36B (alias) | 30% | 40% | 3/7 (43%) | 1/3 (33%) | 0.310 | 0.381 | +0.071 | 14.67s | No | D | BTSR@K 0.381 < the 0.50 always-UNSOLVABLE reference. |
| qwen3.6-36b-thinking | 36B (alias) | 90% | 100% | 7/7 (100%) | 3/3 (100%) | 0.929 | 1.000 | +0.071 | 43.93s | No | B | BTSR@K 1.000 ≥ 0.75, but Pareto-dominated on BTSR–latency. |
| qwen3.8-27b | 27B (alias) | 50% | 70% | 4/7 (57%) | 3/3 (100%) | 0.452 | 0.786 | +0.333 | 12.06s | Yes | A | BTSR@K 0.786 ≥ 0.75 and on the global Pareto frontier. |
| qwen3.8-27b-short | 27B (alias) | 40% | 50% | 3/7 (43%) | 2/3 (67%) | 0.381 | 0.548 | +0.167 | 10.31s | Yes | C | 0.50 ≤ BTSR@K 0.548 < 0.75. |
| qwen3.8-27b-thinking | 27B (alias) | 80% | 100% | 7/7 (100%) | 3/3 (100%) | 0.857 | 1.000 | +0.143 | 13.09s | Yes | A | BTSR@K 1.000 ≥ 0.75 and on the global Pareto frontier. |
| qwen3.8-flash-next | Not recorded | 30% | 70% | 5/7 (71%) | 2/3 (67%) | 0.405 | 0.690 | +0.286 | 47.50s | No | C | 0.50 ≤ BTSR@K 0.690 < 0.75. |

The result is 2 A, 3 B, 6 C, and 3 D, matching the expected 2/3/6/3 sanity check without hardcoding those counts.

This replaces the old overlapping behavioral profiles. The main visible changes are: `qwen3.8-27b` is now unambiguously A; `qwen3.6-36b-thinking` moves from A to B because it is globally Pareto-dominated; `gemma4-26b-thinking` becomes B rather than B/C; several former C/D or D behavioral labels become C because their BTSR meets the explicit 0.50 reference. Feedback labels such as "responsive" are now reported only in Section 5.

## 7. Representative Model Selection

The A/B/C/D assignments remain unchanged. Selection now uses a reproducible two-stage procedure.

1. Select the two models with the largest behavioral distance within each category.
2. Require the resulting set to contain at least one smaller–larger comparison from the same family and the same alias-configuration class. Then document the capability and size pairs that the set supports. If the provisional set failed this condition, a swap would need to be reported explicitly. No swap was needed for this baseline.

### 7.1 Behavioral feature matrix

All distance inputs are rates on a 0–1 scale. Feedback recovery uses first-round failures as its denominator. Logical correction uses initially parseable, logically invalid solvable answers as opportunities. Successful syntax recovery uses initially invalid Turtle answers as opportunities. Persistent failure also uses first-round failures. Newly introduced violations use feedback rounds after round 1. A zero denominator is shown as **N/A**, not zero.

| Cat. | Model | Size | BTSR@1 | Delta BTSR | Recovery* | Logical correction* | Syntax recovery* | False UNSOLVABLE | Syntax validity | Persistent failure* | New-violation rounds* |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | qwen3.8-27b | 27B (alias) | 0.452 | +0.333 | 40% (2/5) | 0% (0/1) | 50% (1/2) | 43% | 88% | 0% (0/5) | 0% (0/7) |
| A | qwen3.8-27b-thinking | 27B (alias) | 0.857 | +0.143 | 100% (2/2) | 100% (2/2) | N/A | 0% | 100% | 0% (0/2) | 0% (0/2) |
| B | gemma4-26b-thinking | 26B (alias) | 0.714 | +0.286 | 100% (4/4) | N/A | 100% (4/4) | 0% | 56% | 0% (0/4) | 0% (0/8) |
| B | qwen3.5-122b-thinking | 122B (alias) | 0.857 | +0.071 | 50% (1/2) | 100% (1/1) | N/A | 14% | 100% | 0% (0/2) | 0% (0/1) |
| B | qwen3.6-36b-thinking | 36B (alias) | 0.929 | +0.071 | 100% (1/1) | 100% (1/1) | N/A | 0% | 100% | 0% (0/1) | 0% (0/1) |
| C | gemma4-12b | 12B (alias) | 0.167 | +0.333 | 22% (2/9) | 0% (0/7) | N/A | 86% | 96% | 22% (2/9) | 33% (5/15) |
| C | maki-chat | Not recorded | 0.167 | +0.405 | 33% (3/9) | 25% (1/4) | 100% (1/1) | 86% | 95% | 0% (0/9) | 18% (2/11) |
| C | minicpm5-2b | 2B (alias) | 0.571 | +0.000 | 0% (0/6) | N/A | N/A | 86% | 100% | 0% (0/6) | N/A |
| C | qwen3.5-122b | 122B (alias) | 0.405 | +0.167 | 14% (1/7) | 0% (0/2) | N/A | 57% | 100% | 29% (2/7) | 58% (7/12) |
| C | qwen3.8-27b-short | 27B (alias) | 0.381 | +0.167 | 17% (1/6) | 0% (0/1) | 100% (1/1) | 43% | 95% | 33% (2/6) | 44% (4/9) |
| C | qwen3.8-flash-next | Not recorded | 0.405 | +0.286 | 57% (4/7) | 50% (2/4) | 100% (2/2) | 0% | 90% | 43% (3/7) | 15% (3/20) |
| D | llama-3.3-70b | 70B (alias) | 0.167 | +0.071 | 11% (1/9) | 14% (1/7) | N/A | 0% | 100% | 44% (4/9) | 85% (28/33) |
| D | ministral-3-14b | 14B (alias) | 0.000 | +0.333 | 20% (2/10) | 0% (0/5) | 0% (0/1) | 71% | 86% | 40% (4/10) | 60% (15/25) |
| D | qwen3.6-36b | 36B (alias) | 0.310 | +0.071 | 14% (1/7) | 20% (1/5) | N/A | 0% | 97% | 86% (6/7) | 64% (16/25) |

The comparison uses normalized weighted Manhattan distance. The feature weights are grouped to limit double-counting:

- Initial capability: BTSR@1, weight 1.0.
- Feedback outcome: Delta BTSR and Feedback Recovery Rate, weight 0.5 each.
- Correction mode: logical and successful syntax correction rates, weight 0.5 each.
- Reliability: false `UNSOLVABLE`, syntax validity, persistent failure, and new-violation-round rates, weight 0.25 each.

The weights sum to 1.0 within each of the four concepts. For a pair with an N/A feature, that feature is omitted and the available weights are renormalized. The reported coverage is the share of the total feature weight available for that comparison. Distance ranges from 0 (identical on available features) to 1 (maximally different).

### 7.2 Within-class selection evidence

| Category | Candidates | Selected pair | Distance | Next pair | Not selected | Evidence |
|---|---|---|---|---|---|---|
| A | qwen3.8-27b, qwen3.8-27b-thinking | qwen3.8-27b + qwen3.8-27b-thinking | 0.410 (88% feature weight) | N/A | None | Maximum within-class distance. Largest contributions: logical correction (0.143), BTSR@1 (0.116), feedback recovery (0.086). |
| B | gemma4-26b-thinking, qwen3.5-122b-thinking, qwen3.6-36b-thinking | gemma4-26b-thinking + qwen3.5-122b-thinking | 0.216 (75% feature weight) | gemma4-26b-thinking + qwen3.6-36b-thinking: 0.144 | qwen3.6-36b-thinking | Maximum within-class distance. Largest contributions: feedback recovery (0.083), BTSR@1 (0.048), syntax validity (0.037). |
| C | gemma4-12b, maki-chat, minicpm5-2b, qwen3.5-122b, qwen3.8-27b-short, qwen3.8-flash-next | minicpm5-2b + qwen3.8-flash-next | 0.342 (69% feature weight) | gemma4-12b + qwen3.8-flash-next: 0.289 | gemma4-12b, maki-chat, qwen3.5-122b, qwen3.8-27b-short | Maximum within-class distance. Largest contributions: feedback recovery (0.104), false UNSOLVABLE (0.078), BTSR@1 (0.061). |
| D | llama-3.3-70b, ministral-3-14b, qwen3.6-36b | ministral-3-14b + qwen3.6-36b | 0.257 (88% feature weight) | llama-3.3-70b + ministral-3-14b: 0.200 | llama-3.3-70b | Maximum within-class distance. Largest contributions: BTSR@1 (0.088), false UNSOLVABLE (0.051), Delta BTSR (0.037). |

**Recommended shortlist (8):** `gemma4-26b-thinking`, `minicpm5-2b`, `ministral-3-14b`, `qwen3.5-122b-thinking`, `qwen3.6-36b`, `qwen3.8-27b`, `qwen3.8-27b-thinking`, `qwen3.8-flash-next`.

This changes two models from the previous recommendation. `qwen3.8-27b` replaces `qwen3.6-36b-thinking` because both A models are required by the two-per-category rule, while the B maximum-distance pair is `gemma4-26b-thinking` plus `qwen3.5-122b-thinking`. `ministral-3-14b` replaces `llama-3.3-70b` because its pairing with `qwen3.6-36b` has greater within-D behavioral distance (0.257 versus 0.100 for the Llama–Qwen pair).

The choices are not mathematically unique research designs. Two useful alternatives remain:

- Select `qwen3.6-36b-thinking` instead of one B model when the same-size `qwen3.6-36b` configuration comparison is more important than maximum B diversity. The best B pair containing it has distance 0.144, compared with 0.216 for the selected B pair.
- Select `llama-3.3-70b` instead of one D model when Llama-family coverage and its persistent-logical-failure pattern are priorities. The strongest D pair containing Llama has distance 0.200, compared with 0.257 for the selected D pair.

### 7.3 Comparison Pair Matrix

| Pair | Size labels | BTSR@1 | Delta BTSR | Configuration differences | Research objective |
|---|---|---|---|---|---|
| qwen3.8-27b vs qwen3.8-27b-thinking | 27B (alias) vs 27B (alias) | 0.452 vs 0.857 | +0.333 vs +0.143 | Same 27B size label; `-thinking` suffix differs. | Capability / configuration |
| minicpm5-2b vs qwen3.8-flash-next | 2B (alias) vs Not recorded | 0.571 vs 0.405 | +0.000 vs +0.286 | Different families; flash size is not recorded. | Capability / feedback response |
| qwen3.8-27b vs qwen3.6-36b | 27B (alias) vs 36B (alias) | 0.452 vs 0.310 | +0.333 vs +0.071 | Same family and no configuration suffix; version and size labels differ. | Size comparison |
| qwen3.8-27b-thinking vs qwen3.5-122b-thinking | 27B (alias) vs 122B (alias) | 0.857 vs 0.857 | +0.143 vs +0.071 | Same family and `-thinking` suffix; version and size labels differ. | Size comparison |
| minicpm5-2b vs gemma4-26b-thinking | 2B (alias) vs 26B (alias) | 0.571 vs 0.714 | +0.000 vs +0.286 | Different families and configuration labels; larger-labelled model leads initially. | Size + capability (exploratory) |

The first two pairs target whether initially weaker models improve more under feedback. The next two are the closest available size comparisons: both stay within Qwen and match the alias suffix, but the model-version aliases differ. In addition, the larger-labelled Qwen model does not lead at round 1 in either pair, so these pairs cannot directly test whether feedback closes an initial larger-model advantage. The final 2B–26B pair has such an initial gap, but family and configuration differ. The baseline therefore contains no sufficiently controlled size comparison for a causal parameter-count claim.

## 8. Sensitivity, Limitations, and Research Implications

### 8.1 High-threshold sensitivity

| High threshold | A | B | C | D | Changed vs 0.75 |
|---|---|---|---|---|---|
| 0.70 | 2 | 3 | 6 | 3 | None |
| 0.75 (primary) | 2 | 3 | 6 | 3 | None |
| 0.80 | 1 | 3 | 7 | 3 | qwen3.8-27b |
| 0.85 | 1 | 3 | 7 | 3 | qwen3.8-27b |

The high-performance candidate set is stable at 0.70 and 0.75. At 0.80 and 0.85, `qwen3.8-27b` moves from A to C because its BTSR@K is 0.786; the perfect and 0.929-BTSR models remain high-performing. Shortlist members affected by these threshold scenarios: qwen3.8-27b. Thus the recommendation is not mechanically dependent on whether the high cutoff is 0.70–0.85, although category A's membership is.

### 8.2 Leave-one-case-out sensitivity

| Model | Primary category | Changed in /10 omissions | Case omitted → category |
|---|---|---|---|
| gemma4-12b | C | 0 | None |
| gemma4-26b-thinking | B | 0 | None |
| llama-3.3-70b | D | 0 | None |
| maki-chat | C | 0 | None |
| minicpm5-2b | C | 0 | None |
| ministral-3-14b | D | 1 | easy_002→C |
| qwen3.5-122b | C | 0 | None |
| qwen3.5-122b-thinking | B | 0 | None |
| qwen3.6-36b | D | 0 | None |
| qwen3.6-36b-thinking | B | 0 | None |
| qwen3.8-27b | A | 1 | hard_002→B |
| qwen3.8-27b-short | C | 2 | hard_002→D, medium_004→D |
| qwen3.8-27b-thinking | A | 0 | None |
| qwen3.8-flash-next | C | 3 | hard_001→B, hard_002→B, hard_003→B |

This analysis removes each problem in turn, recalculates the solvable/unsolvable denominators, remaining-case mean LLM time, global Pareto frontier, and category assignment. It is a sensitivity check, not a confidence interval or independent test. Selected models with at least one category change: ministral-3-14b, qwen3.8-27b, qwen3.8-flash-next. Instability is expected with ten cases and should be considered when finalizing the experimental budget.

### 8.3 Connection to the next experiments

For **whether feedback helps initially weaker models**, compare BTSR@1, BTSR@K, Delta BTSR, ΔAccuracy, logical correction, and failure mechanisms across the selected capability levels. Models were not selected only because they already showed large gains; the set also includes limited-improvement and persistent-failure cases, reducing selection bias toward feedback success.

For **whether feedback narrows a smaller–larger performance gap**, define `G_1 = Performance_large@1 − Performance_small@1`, `G_K = Performance_large@K − Performance_small@K`, and `Delta_G = G_1 − G_K`. When the larger model initially leads, positive Delta_G means the smaller model improved more relative to it. Report absolute gaps and each model's improvement as well; gap reduction alone does not prove useful small-model improvement. The selected set includes 2B, 14B, 26B, 27B, 36B, and 122B service-alias labels. The Qwen pairs in Section 7.3 are the closest available size comparisons, but their larger-labelled member does not start ahead and their version aliases differ. The 2B–26B pair starts with a larger-model lead but crosses families and configurations. These are exploratory contrasts, not controlled size-effect estimates.

Round 1 already includes logical constraints in the prompt. Therefore BTSR@1-to-BTSR@K change measures **iterative feedback**, not the isolated effect of constraint injection. That causal question needs a no-constraint or alternative-feedback control.

### 8.4 Limitations

- Ten cases and one trajectory per model–case pair cannot validate the thresholds or establish stable rankings. The leave-one-out results quantify sensitivity but do not replace replication or held-out evaluation.
- The same baseline informed selection, so future feedback claims should be retested on additional or held-out cases rather than treated as confirmatory evidence.
- Size values are service-alias labels. Exact checkpoints, active parameters, quantisation, hardware, and server load are not logged; family, training, size, and configuration are confounded. Reasoning mode is not used as an analysis column because it was not consistently verified.
- The historical baseline lacks per-problem end-to-end timing. Future runs should retain both `llm_seconds` and `problem_seconds` from the corrected pipeline.
- Reproduce all outputs with `python loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py`. Add `--no-plots` only when Matplotlib is unavailable.
