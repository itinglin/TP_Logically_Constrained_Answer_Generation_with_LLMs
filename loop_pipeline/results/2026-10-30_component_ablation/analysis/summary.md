# Component Ablation: Full Results

Updated: 2026-10-31T09:35:45.241190+01:00.

## Run status

All 2,250 planned trajectories have been attempted: 2,233 completed normally, 17 ended with execution errors, and none are pending. The final session finished on 30 October 2026 at 22:37 Europe/Berlin. No failed tasks have been rerun.

| Model | Complete | Execution errors | Pending |
|---|---:|---:|---:|
| qwen3.8-27b-thinking | 450 | 0 | 0 |
| gemma4-26b-thinking | 435 | 15 | 0 |
| qwen3.8-flash-next | 450 | 0 | 0 |
| qwen3.6-36b | 450 | 0 | 0 |
| llama-3.3-70b | 448 | 2 | 0 |

## Comparison setup

The main tables now include all five models and all three independent repetitions on the same 30 held-out problems. Each model/variant has 90 planned trajectories: 45 solvable and 45 unsolvable. Repetition labels 17/29/43 are not verified controlled API seeds; submitted seeds were null.

B1 generates once without feedback. S1 uses self-review for up to five generations, with no checker signals or checker-based early stopping. B1.5, B2, and Ours use minimal, raw, and detailed external feedback, respectively, for up to five generations. All variants stop immediately on the strict UNSOLVABLE keyword; external-feedback variants also stop on checker success. The last answer is scored.

SSR measures valid final solutions on solvable tasks; FRR measures false UNSOLVABLE answers on solvable tasks; UDR measures strict UNSOLVABLE recognition on unsolvable tasks. Attempted execution failures stay in planned denominators, receive no success credit, and are reported separately. They are not evidence of logical mistakes. UDR-R remains pending/null because no validated ground-truth reason taxonomy and scorer are available.

## All five models, three repetitions: SSR

| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours Detailed |
|---|---:|---:|---:|---:|---:|
| qwen3.8-27b-thinking | 97.8% | 48.9% | 100.0% | 100.0% | 100.0% |
| gemma4-26b-thinking | 42.2% | 55.6% | 44.4% | 93.3% | 84.4% |
| qwen3.8-flash-next | 64.4% | 53.3% | 80.0% | 68.9% | 66.7% |
| qwen3.6-36b | 17.8% | 28.9% | 46.7% | 44.4% | 37.8% |
| llama-3.3-70b | 20.0% | 20.0% | 35.6% | 64.4% | 66.7% |

## All five models, three repetitions: UDR

| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours Detailed |
|---|---:|---:|---:|---:|---:|
| qwen3.8-27b-thinking | 95.6% | 100.0% | 97.8% | 100.0% | 100.0% |
| gemma4-26b-thinking | 100.0% | 97.8% | 97.8% | 97.8% | 100.0% |
| qwen3.8-flash-next | 93.3% | 93.3% | 93.3% | 91.1% | 93.3% |
| qwen3.6-36b | 4.4% | 11.1% | 37.8% | 28.9% | 40.0% |
| llama-3.3-70b | 8.9% | 8.9% | 42.2% | 22.2% | 8.9% |

## All five models, three repetitions: FRR

| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours Detailed |
|---|---:|---:|---:|---:|---:|
| qwen3.8-27b-thinking | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| gemma4-26b-thinking | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| qwen3.8-flash-next | 0.0% | 0.0% | 2.2% | 0.0% | 0.0% |
| qwen3.6-36b | 2.2% | 13.3% | 15.6% | 11.1% | 11.1% |
| llama-3.3-70b | 0.0% | 6.7% | 13.3% | 2.2% | 0.0% |

## Is one feedback type best overall?

For a descriptive overall score, we report balanced task success (BTSR) = (SSR + UDR) / 2, then give each model equal weight. This is a supplementary summary; it does not replace the planned separate SSR, FRR, and UDR measures. FRR is shown separately rather than counted twice in the overall score.

| Variant | Mean SSR | Mean UDR | Mean FRR | Mean BTSR | BTSR, returned answers only | Execution errors |
|---|---:|---:|---:|---:|---:|---:|
| B1 | 48.4% | 60.4% | 0.4% | 54.4% | 54.5% | 1 |
| S1 | 41.3% | 62.2% | 4.0% | 51.8% | 52.6% | 7 |
| B1.5 | 61.3% | 73.8% | 6.2% | 67.6% | 68.0% | 3 |
| B2 | 74.2% | 68.0% | 2.7% | 71.1% | 72.0% | 4 |
| Ours | 71.1% | 68.4% | 2.2% | 69.8% | 70.2% | 2 |

**B2 has the highest average BTSR in the full five-model results (71.1%).** The returned-answer-only check ranks B2 highest (72.0%). These are descriptive rankings, not evidence of a statistically significant or universal advantage. The earlier four-model snapshot should not be presented as the final five-model ranking.

## Accuracy gain by feedback type

This supplementary indicator describes improvement over an explicit baseline. For solvable tasks, accuracy means SSR; for the combined solvable/unsolvable evaluation, use BTSR = (SSR + UDR) / 2. These measures include answer-format compliance and execution reliability, as well as reasoning.

**Gain (percentage points) = 100 × (variant rate − baseline rate).** Rates in the formula are fractions from 0 to 1. This is an absolute percentage-point difference, not a relative percent increase. For example, 20% to 30% is +10 pp. Negative values are retained.

The table gives each of the five models equal weight and uses all three repetitions with the primary planned denominators. S1 is a self-review control, not an external-feedback type.

| Variant | SSR gain vs B1 (pp) | BTSR gain vs B1 (pp) | SSR gain vs S1 (pp) | BTSR gain vs S1 (pp) |
|---|---:|---:|---:|---:|
| S1 Self-review | -7.1 | -2.7 | — | — |
| B1.5 Minimal | +12.9 | +13.1 | +20.0 | +15.8 |
| B2 Raw | +25.8 | +16.7 | +32.9 | +19.3 |
| Ours Detailed | +22.7 | +15.3 | +29.8 | +18.0 |

SSR gain vs B1 for each model:

| Model | S1 (pp) | Minimal (pp) | Raw (pp) | Detailed (pp) |
|---|---:|---:|---:|---:|
| qwen3.8-27b-thinking | -48.9 | +2.2 | +2.2 | +2.2 |
| gemma4-26b-thinking | +13.3 | +2.2 | +51.1 | +42.2 |
| qwen3.8-flash-next | -11.1 | +15.6 | +4.4 | +2.2 |
| qwen3.6-36b | +11.1 | +28.9 | +26.7 | +20.0 |
| llama-3.3-70b | +0.0 | +15.6 | +44.4 | +46.7 |

Compared with Minimal, Raw adds +12.9 pp SSR and +3.6 pp BTSR; Detailed adds +9.8 pp SSR and +2.2 pp BTSR. These comparisons share the external-feedback stopping rules and maximum rounds, so they are useful for discussing the extra diagnostic information.

**Interpretation limits:** Compared with B1, the gain includes both the feedback strategy and extra opportunities to generate an answer. Compared with S1, the contrast also includes checker-based early stopping and differences in the format reminder. Initial answers were sampled independently across variants. These are descriptive differences between complete protocols, not an isolated causal effect of feedback, proof of statistical significance, or an improvement per token. Models near 100% also have little room to gain.

accuracy_gain.csv / accuracy_gain.json include the model-level and equal-model contrasts against B1, S1, and Minimal, together with returned-answer-only sensitivity gains. Original scores, denominators, and the strict checker are unchanged.


## Model-level findings

- **Llama benefits from external feedback.** SSR rises from 20.0% with B1 to 64.4% with Raw and 66.7% with Ours. Ours is only one successful task ahead of Raw (30/45 versus 29/45), while its UDR is lower (8.9% versus 22.2%).
- **Qwen thinking is near the ceiling with external feedback.** Raw and Ours both reach 100% SSR and UDR, so these results do not distinguish their feedback formats.
- **Gemma strongly favors informative external feedback.** Raw solves 42/45 planned solvable tasks (93.3% SSR), compared with 38/45 for Ours (84.4%), 25/45 for S1 (55.6%), 20/45 for Minimal (44.4%), and 19/45 for B1 (42.2%). Raw has three execution errors on solvable tasks; all 42 returned solvable answers pass. The overall ranking changes when these full Gemma results are included.
- **The best feedback depends on the model and the metric.** Qwen Flash has its highest SSR with Minimal (80.0%); Qwen3.6 also has its highest SSR with Minimal (46.7%). Use the full tables when discussing Gemma, rather than its provisional first repetition.
- **Self-review can lose the required answer format.** Qwen thinking has 21 solvable trajectories that begin with a correct graph and end in a Turtle parse failure. Its S1 SSR drops from 95.6% on its own first answers to 48.9% on its final answers. This does not establish that self-review worsens logical reasoning.

## Execution errors and sensitivity checks

- gemma4-26b-thinking: 9 queue_timeout, 6 request_timeout.
- llama-3.3-70b: 2 context_limit.

The CSV tables include returned-answer-only rates alongside the primary planned-denominator rates. Excluding errors changes denominators and can introduce selection bias, so that view is a sensitivity check, not a replacement primary analysis. Context limits, queue failures, and timeouts stay distinct from model-answer failures. Request usage without a server response is unknown; recorded tokens and latency include available partial rounds.

## Output-format and interpretation limits

- Qwen Flash often reaches the 4,096-token output limit: final length stops occur in 19/90 B1, 23/90 S1, 11/90 Minimal, 18/90 Raw, and 18/90 Ours trajectories. Truncation is part of what the end-to-end scores measure.
- Qwen3.6 S1 has 26 unsolvable trajectories whose final answers start with an unrecognized prefix such as UNSATISFIABLE or a misspelling. These are repeated trajectories, not 26 distinct problems. Strict UDR includes keyword compliance as well as recognizing infeasibility.
- keyword_normalization_sensitivity.csv applies Eden's broad E4 prefix rule only as a post-hoc counterfactual: it cuts each complete trajectory at its first recognized nonstandard prefix. Original answers, stopping history, and primary metrics are unchanged. It does not validate reasons or provide UDR-R.
- S1's self-review prompt does not repeat the explicit full-Turtle reminder used in external-feedback templates. A standardized format reminder would be a separate follow-up experiment.
- Initial answers are independently sampled across variants. Round-one differences include sampling noise; round1_to_final.csv tracks changes within each trajectory. No significance tests have been performed. Three repetitions of the same 30 problems are not 90 independent problems.

## Files and provenance

- five_models_three_repetitions.csv and metrics.json: full primary metrics plus error-sensitivity rates, recorded tokens, latency, and stopping counts.
- macro_averages.csv: equal-model averages and balanced task success.
- accuracy_gain.csv and accuracy_gain.json: descriptive percentage-point gains against B1, S1, and Minimal; computed by feedback_gain.py.
- standard_report/: output from the existing frozen report function, including per-repetition metrics.
- progress.csv, execution_errors.csv, trajectories.csv, and snapshot_index.json: completion status, errors, and source references.
- round_outcomes.csv and violations.csv: recorded round outcomes, token/latency fields, and violation counts by source/rule. Full violation messages remain in the original stats.jsonl files. Unevaluated partial S1 generations retain null evaluation fields.
- round1_to_final.csv, self_refinement_regressions.csv, format_and_length_diagnostics.csv, and keyword_normalization_sensitivity.csv: diagnostic evidence.
- build_report.py, reproduce.md, analysis_provenance.json, and artifact_checksums.json: offline reproduction instructions and integrity checks.

Frozen experiment commit: `db151fd343db4e5315e5f6e93a20306d3ad0d37d`. Dataset: `component_ablation_v1`. Dataset SHA-256: `f93dd3e4eb950608083eaf15fe31327a3e43fc25df878486e4320ab1c0acfce1`. Both source sessions passed the existing provenance, identity, prompt-consistency, and round-log checksum checks.

The earlier deadline snapshot remains unchanged on experiment/component-ablation at component_ablation_results/0261030_1400/. This folder is the full-study publication. No inference calls, prompt changes, retries, or raw-output edits were made to produce it.
