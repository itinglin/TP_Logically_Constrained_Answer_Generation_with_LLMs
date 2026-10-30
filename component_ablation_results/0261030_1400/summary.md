

## Where we are

We have enough results to start putting the summary together. Of 2,250 planned trajectories, 2027 are complete, 4 have execution errors, and 219 are unfinished. All three Qwen models are done. Llama has attempted all 450 trajectories, with two context-limit errors. Gemma is still running.

| Model | Complete | Execution errors | Unfinished |
|---|---:|---:|---:|
| qwen3.8-27b-thinking | 450 | 0 | 0 |
| qwen3.8-flash-next | 450 | 0 | 0 |
| qwen3.6-36b | 450 | 0 | 0 |
| llama-3.3-70b | 448 | 2 | 0 |
| gemma4-26b-thinking | 229 | 2 | 219 |


## Results

1. **Four models with all three repetitions.** Use the three Qwen models and Llama on all 30 problems. Each model/variant has 90 planned trajectories: 45 solvable and 45 unsolvable. Keep Llama's two execution errors visible and in the planned denominators.
2. **All five models using repetition 1 only.** Everyone has attempted the same 30 problems in this repetition. Each model/variant has 15 solvable and 15 unsolvable tasks. Gemma has two timeouts, which we list separately. This is a provisional comparison, not a replacement for the planned three-repetition analysis.

We do not count unfinished Gemma jobs as wrong model answers, and we do not mix its partly completed second repetition into the main comparison because the difficulty mix would be uneven.

SSR is the share of solvable tasks with a valid final solution. FRR is the share of solvable tasks falsely answered UNSOLVABLE. UDR is the share of unsolvable tasks correctly answered UNSOLVABLE. We score the last answer, not the best answer seen along the way.

## Four models, three repetitions: SSR

| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours |
|---|---:|---:|---:|---:|---:|
| qwen3.8-27b-thinking | 97.8% | 48.9% | 100.0% | 100.0% | 100.0% |
| qwen3.8-flash-next | 64.4% | 53.3% | 80.0% | 68.9% | 66.7% |
| qwen3.6-36b | 17.8% | 28.9% | 46.7% | 44.4% | 37.8% |
| llama-3.3-70b | 20.0% | 20.0% | 35.6% | 64.4% | 66.7% |

## Four models, three repetitions: UDR

| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours |
|---|---:|---:|---:|---:|---:|
| qwen3.8-27b-thinking | 95.6% | 100.0% | 97.8% | 100.0% | 100.0% |
| qwen3.8-flash-next | 93.3% | 93.3% | 93.3% | 91.1% | 93.3% |
| qwen3.6-36b | 4.4% | 11.1% | 37.8% | 28.9% | 40.0% |
| llama-3.3-70b | 8.9% | 8.9% | 42.2% | 22.2% | 8.9% |

## Four models, three repetitions: FRR

| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours |
|---|---:|---:|---:|---:|---:|
| qwen3.8-27b-thinking | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| qwen3.8-flash-next | 0.0% | 0.0% | 2.2% | 0.0% | 0.0% |
| qwen3.6-36b | 2.2% | 13.3% | 15.6% | 11.1% | 11.1% |
| llama-3.3-70b | 0.0% | 6.7% | 13.3% | 2.2% | 0.0% |

## All five models, repetition 1: SSR

| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours |
|---|---:|---:|---:|---:|---:|
| qwen3.8-27b-thinking | 100.0% | 46.7% | 100.0% | 100.0% | 100.0% |
| qwen3.8-flash-next | 66.7% | 60.0% | 80.0% | 66.7% | 66.7% |
| qwen3.6-36b | 13.3% | 20.0% | 66.7% | 46.7% | 40.0% |
| llama-3.3-70b | 20.0% | 26.7% | 33.3% | 60.0% | 73.3% |
| gemma4-26b-thinking | 40.0% | 60.0% | 33.3% | 93.3% | 93.3% |

For Gemma, Raw and Ours each solve 14/15 solvable tasks. B1 solves 6/15 and S1 solves 9/15. Minimal and Raw each have one timeout. A timeout is an execution failure; it does not prove that the model would have given a logically wrong answer.

## What the results are telling us so far

- **Feedback helps Llama solve more problems.** Its SSR rises from 20.0% with B1 to 64.4% with Raw and 66.7% with Ours. But Ours is only one successful task ahead of Raw: 30/45 versus 29/45. That is not enough to claim a stable verbalizer advantage. We also need to show UDR: Ours gets 8.9%, compared with 22.2% for Raw.
- **The strong Qwen model is already near the ceiling.** B1 solves 44/45 solvable tasks. Raw and Ours both reach 100% SSR and UDR. That supports a ceiling-effect interpretation, but it does not separate the two feedback formats.
- **Detailed feedback is not the winner for every model.** Qwen Flash gets 80.0% SSR with Minimal, above Raw at 68.9% and Ours at 66.7%. Qwen3.6 also does not show a general advantage for Ours. We should describe the effects as model-dependent.
- **S1 has a serious output-format issue.** Qwen thinking has 21 solvable trajectories that start with a correct answer and end with an invalid one. All 21 final answers fail Turtle parsing; some give a written review or a table instead of a graph. Within S1, SSR falls from 95.6% on its own first answers to 48.9% on the final answers. That is evidence of format regression, not proof that self-review makes logical reasoning worse.
- First answers are independently sampled across variants, not shared outputs. Some cross-variant differences therefore include sampling noise. round1_to_final.csv also shows how each variant changes relative to its own first answers. These are descriptive findings, not significance tests.

## How we should handle errors and unfinished tasks

- Keep the two Llama S1 context-limit failures and explain the 32K resource limit. Silently truncating history or shortening the prompt would create a different setup. Any revised S1 should be a separately labeled follow-up experiment.
- Keep the two Gemma timeouts. If we retry them, agree on one retry policy, retain the original failures, and record the new attempts separately. Do not overwrite a failure or choose whichever answer looks better. No automatic retries were added to this snapshot.
- The primary rates follow the existing planned-denominator policy: attempted execution failures stay in the denominators and are listed separately. The CSV files also include returned-answer-only rates as an error-sensitivity check, so API problems are not mistaken for logical model errors.
- UDR-R stays pending/null. We do not yet have validated ground-truth reason categories and a reason scorer.
- Original experiment code and outputs are unchanged. The snapshot selects attempted comparison sets instead of using --allow-incomplete to count the unfinished Gemma jobs as failures.

## Files in this snapshot

- four_models_three_repetitions.csv: four models with three repetitions, primary and returned-answer-only rates, tokens, latency, and stopping counts.
- five_models_repetition_1.csv: all five models using the same first repetition, with metrics and error counts.
- round1_to_final.csv: each variant's first-to-final changes and regression counts.
- self_refinement_regressions.csv: S1 regression examples, source paths, and answer excerpts.
- execution_errors.csv: the four execution errors and their source files.
- progress.csv, metrics.json, and snapshot_index.json: saved progress, machine-readable metrics, and task-level snapshot statuses.
- format_and_length_diagnostics.csv: output truncation and nonstandard infeasibility keywords.
- keyword_normalization_sensitivity.csv: explicitly secondary keyword sensitivity results.
- build_summary.py and check_output_format.py: offline analysis scripts, reusing the frozen metric implementation without model requests.


## Extra checks: output format and length limits

These are diagnostics and post-hoc sensitivity checks. The original answers, stopping history, and strict primary scores have not been changed.

- **Qwen Flash has many truncated final answers.** finish_reason=length occurs in 19/90 B1 trajectories, 23/90 S1, 11/90 Minimal, 18/90 Raw, and 18/90 Ours. All of these responses report 4,096 completion tokens. For solvable tasks alone, the counts are 16, 20, 8, 14, and 15. We should not call every failure a logical-reasoning failure.
- **Keyword compliance affects Qwen3.6.** It often starts with UNSATISFIABLE or a misspelling instead of the required UNSOLVABLE. The frozen strict checker does not count those as UNSOLVABLE. S1 has 26 unsolvable tasks with such unrecognized final prefixes. Low strict UDR therefore includes a response-protocol problem, not just failure to recognize infeasibility.
- keyword_normalization_sensitivity.csv reuses Eden's E4 prefix rule. For complete trajectories only, it cuts the trajectory at the first recognized nonstandard infeasibility prefix and recomputes the outcome. This is a post-hoc counterfactual, not another model run or a validated reason classifier. Execution errors stay unchanged. It does not replace the strict primary scores or provide UDR-R.
- The S1 self-review prompt does not repeat the explicit full-Turtle reminder used by the external-feedback templates. We keep the frozen prompt for this batch. A future control could standardize that format reminder without adding checker information, but it should be a separately labeled prompt version.

| Qwen3.6 variant | Strict UDR | Keyword-normalized sensitivity UDR |
|---|---:|---:|
| B1 | 4.4% | 15.6% |
| B1.5 | 37.8% | 64.4% |
| B2 | 28.9% | 48.9% |
| Ours | 40.0% | 60.0% |
| S1 | 11.1% | 71.1% |

