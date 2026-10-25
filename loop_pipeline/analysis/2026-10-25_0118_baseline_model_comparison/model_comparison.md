# Baseline Model Comparison & Stratified Model Selection

## 1. Objective and Baseline Setup

This report compares all 14 model variants in `2026-10-25_0118_baseline` and recommends a stratified shortlist for the next feedback-loop experiments. The baseline contains 10 problems—7 solvable and 3 unsolvable—with up to five rounds, temperature 0.7, detailed feedback, and precheck disabled. The analysis uses the existing logs only: **no model inference was rerun and no original result files were changed**.

The evidence is deliberately treated as preliminary. With only 10 problems and one trajectory per model–problem pair, a single case changes an accuracy rate by 10 percentage points. The categories and shortlist are therefore decision aids, not definitive rankings.

## 2. Evaluation Framework

### 2.1 Metric audit

The aggregation follows the team's implemented evaluation fields and reporting terminology. `answer_generation.py` defines the round-level and final fields, while `summarize.py` defines latest-run selection and timing aggregation.

- `stats.jsonl` contains 309 round records covering all 14 × 10 = 140 final runs. Every record has `seconds`, `prompt_tokens`, `completion_tokens`, `total_tokens`, and `syntax_valid`; there are no `checker_mismatch` outcomes.
- `Pass@1` is the share of the 10 cases solved in the first round, counting either a valid solution or a correct `UNSOLVABLE` answer.
- `Pass@K` is the share solved within K=5 sequential feedback rounds. It is not the conventional pass@k measure based on independent samples.
- `ΔAccuracy = Pass@K − Pass@1`.
- `Solvable solved`, `Unsolvable identified`, `Unsolved`, and `Gave up on solvable` are aggregated from ground truth and the final outcome fields.
- `Avg. total_rounds` is the mean final `total_rounds` across the 10 cases. `Syntax validity` is the share of all round records with `syntax_valid=1`. In the repository definition, parseable Turtle and an `UNSOLVABLE` response are syntax-valid; a Turtle parse failure is not.
- `Token consumption` sums `prompt_tokens`, `completion_tokens`, and `total_tokens` separately.
- `Response time` uses the per-round `seconds` field; newer logs expose the same value more explicitly as `llm_seconds`. Per-problem LLM time is the sum of all attempted rounds for that case.

### 2.2 Timing boundary

The baseline logs support **per-round LLM latency, per-problem LLM time, and total model LLM time**. They do not contain the newer `problem_seconds` field, so historical per-problem end-to-end runtime cannot be reconstructed. `experiment.json.model_times[*].seconds` is the wall-clock duration of each model's 10-problem batch. The reported 6,888.3 seconds is the elapsed time for the 14 sequential model batches, not a per-problem value.

The apparent mismatch between the experiment timestamps and 6,888.3 seconds comes from the Europe/Berlin daylight-saving rollback during the run. Naively subtracting the local timestamps gives about 3,288 seconds; the monotonic elapsed timer and the sum of model batch durations agree at roughly 6,888 seconds.

### 2.3 Derived Metrics

The following measures are labelled **Derived Metrics** because they are not part of the original nine statistics: False UNSOLVABLE Rate, Feedback Recovery Rate, syntax recovery cases, logical correction cases, cases with new violations, persistent failure cases, performance by difficulty, response time per successful case, and equal-time-budget success.

Syntax recovery means that the first answer was invalid Turtle and a later answer became parseable. Logical correction requires a parseable first answer with logical violations and a later valid solution to a solvable problem. These should not be conflated. In the CSV, response time per successful case is total model LLM response time divided by Pass@K successes; it describes batch-level successful throughput, not the mean over successful cases alone.

### 2.4 Behavioral categories and assignment rationale

The A–D categories are project-specific behavioral profiles for selecting a varied set of models. They are not model grades and do not represent universal size or quality bands.

| Category | Definition in this analysis | Evidence used for assignment | Role in the next experiments |
|---|---|---|---|
| **A — Strong & Efficient** | High final task performance combined with comparatively low LLM response time or token consumption in this baseline. | Pass@K and its outcome composition, the accuracy–latency Pareto comparison, total tokens, and final reliability. | An efficient high-performing reference. |
| **B — Strong but Resource-Intensive** | High Pass@K, but with substantially more response time or tokens than similarly accurate alternatives. | Pass@K, average response time per problem, total response time, total tokens, and average rounds. | A performance-oriented reference for asking whether smaller or faster models can match it. |
| **C — Feedback-Responsive** | A meaningful improvement from Pass@1 to Pass@K with observed recovery after feedback. | ΔAccuracy, Feedback Recovery Rate, recovery case traces, and whether recovery was syntactic or logical. | A direct test case for feedback-loop effectiveness. Syntax recovery alone is reported but is not treated as evidence of better logical reasoning. |
| **D — Limited or Unreliable** | Low final performance or unreliable behavior such as repeated violations, weak recovery, syntax failures, or false `UNSOLVABLE` answers. | Pass@K, Unsolved, Gave up on solvable, Syntax validity, persistent/new violations, and case-level failure patterns. | A contrasting case for failure analysis and for testing the limits of feedback. |

Assignments are comparative within this 14-model baseline rather than based on fixed numerical cutoffs. Task performance is checked separately for solvable and unsolvable cases so that correct `UNSOLVABLE` answers do not hide weak solution generation. Efficiency is judged relative to models with similar Pass@K, and reliability is used to break ties or flag misleading aggregate accuracy. Categories may overlap when a model serves more than one experimental role—for example, a model can be both resource-intensive and feedback-responsive.

## 3. Model Performance Comparison

| Model | Size | Pass@1 | Pass@K | ΔAccuracy | Solvable solved | Unsolvable identified | Avg. total_rounds | Avg. response time/problem | Total tokens |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 12B (alias) | 10% | 30% | +20 pp | 0/7 | 3/3 | 2.5 | 17.3s | 98,860 |
| gemma4-26b-thinking | 26B (alias) | 60% | 100% | +40 pp | 7/7 | 3/3 | 1.8 | 83.5s | 194,707 |
| llama-3.3-70b | 70B (alias) | 10% | 20% | +10 pp | 1/7 | 1/3 | 4.3 | 45.9s | 172,252 |
| maki-chat | Not recorded | 10% | 40% | +30 pp | 1/7 | 3/3 | 2.1 | 168.7s | 117,301 |
| minicpm5-2b | 2B (alias) | 40% | 40% | +0 pp | 1/7 | 3/3 | 1.0 | 13.3s | 64,850 |
| ministral-3-14b | 14B (alias) | 0% | 20% | +20 pp | 0/7 | 2/3 | 3.5 | 9.9s | 140,773 |
| qwen3.5-122b | 122B (alias) | 30% | 40% | +10 pp | 1/7 | 3/3 | 2.2 | 68.8s | 116,918 |
| qwen3.5-122b-thinking | 122B (alias) | 80% | 90% | +10 pp | 6/7 | 3/3 | 1.1 | 135.6s | 125,162 |
| qwen3.6-36b | 36B (alias) | 30% | 40% | +10 pp | 3/7 | 1/3 | 3.5 | 14.7s | 172,236 |
| qwen3.6-36b-thinking | 36B (alias) | 90% | 100% | +10 pp | 7/7 | 3/3 | 1.1 | 43.9s | 109,419 |
| qwen3.8-27b | 27B (alias) | 50% | 70% | +20 pp | 4/7 | 3/3 | 1.7 | 12.1s | 91,341 |
| qwen3.8-27b-short | 27B (alias) | 40% | 50% | +10 pp | 3/7 | 2/3 | 1.9 | 10.3s | 87,701 |
| qwen3.8-27b-thinking | 27B (alias) | 80% | 100% | +20 pp | 7/7 | 3/3 | 1.2 | 13.1s | 70,809 |
| qwen3.8-flash-next | Not recorded | 30% | 70% | +40 pp | 5/7 | 2/3 | 3.0 | 47.5s | 184,298 |

Four findings stand out:

- `qwen3.8-27b-thinking`, `qwen3.6-36b-thinking`, and `gemma4-26b-thinking` all reached Pass@K 100%, but their average LLM times were 13.1, 43.9, and 83.5 seconds per problem respectively.
- `qwen3.5-122b-thinking` had a strong Pass@1 of 80%, but still gave one false `UNSOLVABLE` answer and averaged 135.6 seconds per problem.
- `qwen3.8-27b` and `qwen3.8-flash-next` both reached Pass@K 70%. The former was much faster; the latter gained much more from feedback.
- Pass@K alone can be misleading when most successes come from the three unsolvable cases. `gemma4-12b` solved none of the seven solvable problems, while `minicpm5-2b` solved only one; both gave six false `UNSOLVABLE` answers.

### Performance by difficulty (successes / cases)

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

## 4. Performance–Efficiency Trade-offs

![Pass@K vs response time](passk_vs_response_time.png)

The red outline and dashed line mark the two-dimensional Pareto frontier when the only objectives are higher Pass@K and lower average LLM response time per problem: ministral-3-14b, qwen3.8-27b, qwen3.8-27b-short, qwen3.8-27b-thinking. Being outside this frontier does not make a model irrelevant. For example, `qwen3.6-36b-thinking` is dominated by the faster `qwen3.8-27b-thinking` in these two dimensions, but it still provides a useful version/size comparison and a higher Pass@1.

![Feedback improvement](feedback_improvement.png)

High accuracy did not imply similar efficiency. `qwen3.8-27b-thinking` used 70,809 tokens and 130.9 seconds to reach 10/10. `gemma4-26b-thinking` reached the same result with 194,707 tokens and 834.6 seconds. Response time and token consumption are reported as operational metrics only; they should not be treated as direct measures of financial cost or energy use.

## 5. Feedback Effectiveness and Failure Patterns

![Derived feedback outcomes](feedback_outcomes.png)

| Model | Recovered after r1 | Feedback Recovery Rate* | Syntax recovery cases* | Logical correction cases* | Unsuccessful within K* |
|---|---|---|---|---|---|
| gemma4-12b | 2 | 22% | — | — | 7 |
| gemma4-26b-thinking | 4 | 100% | hard_001, hard_003, hard_004, medium_002 | — | 0 |
| llama-3.3-70b | 1 | 11% | — | medium_002 | 8 |
| maki-chat | 3 | 33% | hard_002 | easy_001 | 6 |
| minicpm5-2b | 0 | 0% | — | — | 6 |
| ministral-3-14b | 2 | 20% | hard_001 | — | 8 |
| qwen3.5-122b | 1 | 14% | — | — | 6 |
| qwen3.5-122b-thinking | 1 | 50% | — | medium_002 | 1 |
| qwen3.6-36b | 1 | 14% | — | easy_003 | 6 |
| qwen3.6-36b-thinking | 1 | 100% | — | hard_001 | 0 |
| qwen3.8-27b | 2 | 40% | hard_001, medium_004 | — | 3 |
| qwen3.8-27b-short | 1 | 17% | medium_004 | — | 5 |
| qwen3.8-27b-thinking | 2 | 100% | — | easy_003, hard_004 | 0 |
| qwen3.8-flash-next | 4 | 57% | easy_001, medium_001 | hard_004, medium_002 | 3 |

*Derived Metrics.* Feedback Recovery Rate uses first-round failures as its denominator. Both `qwen3.8-flash-next` and `gemma4-26b-thinking` recovered four cases. The former showed both syntax recovery and logical correction; all four recoveries for the latter began with invalid Turtle. Syntax recovery by itself is not evidence of improved logical reasoning.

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

The `n_violations`, `fixed_violations`, and `new_violations` columns below are totals across all observed rounds for each model. Because they grow with the number of rounds, they should be read alongside Pass@K, total rounds, and the case-level patterns rather than in isolation.

| Model | Σ n_violations | Σ fixed_violations | Σ new_violations | Cases with new violations* | Persistent failure cases* | Top violation rules |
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

The logs reveal several distinct failure modes:

- **Premature UNSOLVABLE:** `gemma4-12b`, `maki-chat`, and `minicpm5-2b` each gave false `UNSOLVABLE` answers on six of the seven solvable cases. Their correct identification of unsolvable cases should not be mistaken for general task-solving ability.
- **Persistent logical violations:** `llama-3.3-70b` used 43 rounds and maintained 100% Syntax validity, yet reached only Pass@K 20%. It is a clear example of syntactically stable output without effective logical correction.
- **New violations introduced during feedback:** several models fixed some violations while creating others. `fixed_violations` therefore cannot be interpreted as evidence of successful feedback on its own.
- **Syntax instability followed by success:** `gemma4-26b-thinking` finished at 10/10, but its round-level Syntax validity was only 56%. Final accuracy alone hides that intermediate instability.

## 6. Behavioral Model Categorization

Applying the definitions in Section 2.4 gives the following profiles. Overlaps are retained where the observed behavior supports more than one experimental role.

| Model | Category / behavioral profile | Supporting evidence | Main weakness / trade-off |
|---|---|---|---|
| gemma4-12b | C / D — Feedback-Responsive; Limited or Unreliable | Pass@K 30%; ΔAccuracy +20 pp; 17.3s/problem | 6/7 false UNSOLVABLE; 7/10 unsuccessful; syntax 96%; new violations in 3 cases |
| gemma4-26b-thinking | B / C — Strong but Resource-Intensive; Feedback-Responsive | Pass@K 100%; ΔAccuracy +40 pp; 83.5s/problem | syntax 56% |
| llama-3.3-70b | D — Limited or Unreliable; persistent violations | Pass@K 20%; ΔAccuracy +10 pp; 45.9s/problem | 8/10 unsuccessful; new violations in 8 cases |
| maki-chat | C / D — Feedback-Responsive; slow and unreliable | Pass@K 40%; ΔAccuracy +30 pp; 168.7s/problem | 6/7 false UNSOLVABLE; 6/10 unsuccessful; syntax 95%; new violations in 2 cases |
| minicpm5-2b | D — Limited or Unreliable; frequent premature UNSOLVABLE | Pass@K 40%; ΔAccuracy +0 pp; 13.3s/problem | 6/7 false UNSOLVABLE; 6/10 unsuccessful |
| ministral-3-14b | C / D — Feedback-Responsive; low-latency but unreliable | Pass@K 20%; ΔAccuracy +20 pp; 9.9s/problem | 5/7 false UNSOLVABLE; 8/10 unsuccessful; syntax 86%; new violations in 6 cases |
| qwen3.5-122b | D — Limited or Unreliable; resource-intensive | Pass@K 40%; ΔAccuracy +10 pp; 68.8s/problem | 4/7 false UNSOLVABLE; 6/10 unsuccessful; new violations in 3 cases |
| qwen3.5-122b-thinking | B — Strong but Resource-Intensive | Pass@K 90%; ΔAccuracy +10 pp; 135.6s/problem | 1/7 false UNSOLVABLE; 1/10 unsuccessful |
| qwen3.6-36b | D — Limited or Unreliable; mixed solvable performance | Pass@K 40%; ΔAccuracy +10 pp; 14.7s/problem | 6/10 unsuccessful; syntax 97%; new violations in 6 cases |
| qwen3.6-36b-thinking | A — Strong & Efficient | Pass@K 100%; ΔAccuracy +10 pp; 43.9s/problem | No final failures in this sample |
| qwen3.8-27b | A / C — Strong & Efficient; some feedback recovery | Pass@K 70%; ΔAccuracy +20 pp; 12.1s/problem | 3/7 false UNSOLVABLE; 3/10 unsuccessful; syntax 88% |
| qwen3.8-27b-short | D — Limited or Unreliable; efficient but accuracy-limited | Pass@K 50%; ΔAccuracy +10 pp; 10.3s/problem | 3/7 false UNSOLVABLE; 5/10 unsuccessful; syntax 95%; new violations in 2 cases |
| qwen3.8-27b-thinking | A — Strong & Efficient; best accuracy–latency combination | Pass@K 100%; ΔAccuracy +20 pp; 13.1s/problem | No final failures in this sample |
| qwen3.8-flash-next | C — Feedback-Responsive at a higher round count | Pass@K 70%; ΔAccuracy +40 pp; 47.5s/problem | 3/10 unsuccessful; syntax 90%; new violations in 2 cases |

## 7. Stratified Model Selection Recommendation

The following eight variants form a balanced shortlist. Together they cover strong and weak performance, fast and slow inference, different service aliases and size labels, and distinct failure mechanisms. The shortlist should be treated as a recommendation for team agreement.

| Selected model | Category | Key metric evidence | Why / future experiment |
|---|---|---|---|
| qwen3.8-27b-thinking | A | Pass@1 80%; Pass@K 100%; Δ +20 pp; 13.1s/problem; 70,809 tokens | The clearest high-accuracy, low-latency reference; useful for testing whether this compact variant keeps its lead. |
| qwen3.6-36b-thinking | A | Pass@1 90%; Pass@K 100%; Δ +10 pp; 43.9s/problem; 109,419 tokens | Also reached 10/10, with a stronger first round but higher latency; provides a nearby size/version comparison. |
| gemma4-26b-thinking | B / C | Pass@1 60%; Pass@K 100%; Δ +40 pp; 83.5s/problem; 194,707 tokens | Reached 10/10 and benefited substantially from feedback, but used far more time and tokens and was syntactically unstable between rounds. |
| qwen3.5-122b-thinking | B | Pass@1 80%; Pass@K 90%; Δ +10 pp; 135.6s/problem; 125,162 tokens | A large-model reference with strong Pass@1 but one of the highest total response times. |
| qwen3.8-flash-next | C | Pass@1 30%; Pass@K 70%; Δ +40 pp; 47.5s/problem; 184,298 tokens | One of the largest ΔAccuracy gains; well suited to studying multi-round logical correction and newly introduced violations. |
| gemma4-12b | C / D | Pass@1 10%; Pass@K 30%; Δ +20 pp; 17.3s/problem; 98,860 tokens | Feedback improved correct UNSOLVABLE recognition but also produced many false UNSOLVABLE answers, making it useful for studying harmful feedback outcomes. |
| minicpm5-2b | D | Pass@1 40%; Pass@K 40%; Δ +0 pp; 13.3s/problem; 64,850 tokens | The smallest size label, no observed feedback gain, and frequent false UNSOLVABLE answers; a useful small-model lower-bound case. |
| llama-3.3-70b | D | Pass@1 10%; Pass@K 20%; Δ +10 pp; 45.9s/problem; 172,252 tokens | Rarely gave up with UNSOLVABLE, but remained stuck on logical violations; represents a different and informative failure mode. |

The remaining models should not be treated as permanently eliminated on the basis of one small baseline. In particular, `qwen3.8-27b` is a useful efficient same-family alternative and would be the strongest ninth model if the next experiment can afford that ablation.

## 8. Smaller vs Larger Model Comparison

### 8.1 Equal-round comparison

With the same K=5 limit, the 27B-labelled `qwen3.8-27b-thinking` reached 10/10. It matched the 36B-labelled `qwen3.6-36b-thinking` and 26B-labelled `gemma4-26b-thinking`, exceeded the 122B-labelled `qwen3.5-122b-thinking` at 9/10, and used less LLM time and fewer tokens than all three. This is preliminary evidence that a smaller model can match larger alternatives when iterative logical feedback is available.

The pattern is not universal. `minicpm5-2b` reached 4/10, `ministral-3-14b` reached 2/10, and `gemma4-12b` reached 3/10. Model version, architecture, training, and serving implementation all vary at the same time, so parameter count alone cannot be treated as the cause of the observed differences.

### 8.2 Equal-time-budget comparison (Derived Metric)

The table below uses only observed cumulative `seconds` for each case. A case counts as successful if its successful final round was reached within the budget; no performance is extrapolated beyond observed rounds. The 15/45/85/136-second budgets are interpretable reference points spanning the representative models' observed average per-problem times, not proposed universal thresholds.

| Model | Size | ≤15s | ≤45s | ≤85s | ≤136s | Observed avg s/problem |
|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 27B (alias) | 7/10 | 10/10 | 10/10 | 10/10 | 13.1 |
| qwen3.6-36b-thinking | 36B (alias) | 2/10 | 7/10 | 8/10 | 10/10 | 43.9 |
| gemma4-26b-thinking | 26B (alias) | 3/10 | 5/10 | 5/10 | 8/10 | 83.5 |
| qwen3.5-122b-thinking | 122B (alias) | 1/10 | 2/10 | 3/10 | 5/10 | 135.6 |

Under this view, `qwen3.8-27b-thinking` had already completed most or all of its successful cases at lower time budgets. The larger comparison variants did not show a consistent final-accuracy benefit in exchange for their additional time. Since each model has only one observed trajectory per problem, this remains descriptive evidence rather than a claim of statistical significance or causal effect from model size.

## 9. Limitations and Next Steps

- The experiment has only 10 problems and one sample per model–problem pair. A single case shifts an accuracy rate by 10 percentage points, and no variance or confidence interval can be estimated.
- The service aliases do not record the exact checkpoint, quantisation, hardware, concurrency, or server load. Size comes from the alias; parameter counts for `maki-chat` and `qwen3.8-flash-next` are not recorded. These latency figures are not a controlled architecture benchmark.
- Reasoning mode was not logged consistently and is therefore not used as a model-characteristic column or plot encoding. Suffixes such as `-thinking` and `-short` are retained only as part of the original service alias. Token counts across model families may also reflect tokenizer differences.
- The historical baseline lacks per-problem end-to-end `problem_seconds`. Future experiments should use the corrected pipeline and retain both LLM-only time and end-to-end time.
- The next experiment should repeat the shortlist over multiple seeds with the same problem set, K, temperature, and feedback mode, then report both central tendency and spread. Useful follow-ups are no-feedback versus feedback, fixed-round, and fixed per-problem time-budget comparisons.
- Reproduce the outputs with `python loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py`. The CSV provides machine-readable aggregates, and the script recalculates them from the raw round records with data-integrity assertions.

### Model-characteristic source note

Parameter count is not used as a performance score. Because the experiment does not include a checkpoint manifest, most sizes in the tables are labels taken from the service aliases. Public family context can be checked against [Meta Llama](https://ai.meta.com/resources/models-and-libraries/llama-downloads/), [Mistral Ministral 3 14B](https://docs.mistral.ai/models/ministral-3-14b-25-12), [OpenBMB MiniCPM](https://github.com/OpenBMB/MiniCPM/), and [Google Gemma](https://ai.google.dev/gemma/docs/get_started). The [maKI OpenCode guide](https://maki.uni-mannheim.de/docs/en/guides/opencode/#choose-a-model) confirms reasoning behavior for selected aliases, but it does not document a consistent mode for all 14 variants in this experiment; the Reasoning Mode column was therefore omitted. These sources do not prove which exact checkpoints were deployed by the maKI service. The repository also does not map the Qwen `3.5/3.6/3.8` aliases to independently verifiable public checkpoints, so no further claim is made about total versus active parameters.
