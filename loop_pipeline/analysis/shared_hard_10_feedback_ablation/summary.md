# Shared Hard-10 feedback ablation: 

 Five models, ten identical Hard problems per model/feedback (6 solvable, 4 unsolvable), three feedback types, one repetition, at most three rounds including the first answer. Temperature 0.7, SHACL consistency, precheck off, prompt `final_answer_v1`.

The three linked summaries use the same five-section renderer as Guotao's source reports: case outcomes, per-model metrics and answer format, violation trends, per-round records, and problem timing. Original raw results and source summaries are unchanged.


## All five models pooled

| Feedback | Solvable solved | Unsolvable identified | Correct overall |
|---|---:|---:|---:|
| minimal | 19/30 (63.3%) | 15/20 (75.0%) | 34/50 (68.0%) |
| raw | 27/30 (90.0%) | 16/20 (80.0%) | 43/50 (86.0%) |
| detailed | 28/30 (93.3%) | 16/20 (80.0%) | 44/50 (88.0%) |

The two richer-feedback conditions differ by one correct answer out of 50 (Detailed 44, Raw 43). This small descriptive difference does not establish a statistically significant or universal ranking.

## Per model

| Model | Feedback | Solvable solved (SSR) | Unsolvable identified (UDR) | False rejection (FRR) | Correct overall | Recorded rounds |
|---|---|---:|---:|---:|---:|---:|
| maki-chat | minimal | 5/6 (83.3%) | 3/4 (75.0%) | 1/6 (16.7%) | 8/10 | 16 |
| maki-chat | raw | 6/6 (100.0%) | 4/4 (100.0%) | 0/6 (0.0%) | 10/10 | 14 |
| maki-chat | detailed | 5/6 (83.3%) | 4/4 (100.0%) | 1/6 (16.7%) | 9/10 | 16 |
| qwen3.8-27b | minimal | 3/6 (50.0%) | 4/4 (100.0%) | 1/6 (16.7%) | 7/10 | 20 |
| qwen3.8-27b | raw | 6/6 (100.0%) | 4/4 (100.0%) | 0/6 (0.0%) | 10/10 | 17 |
| qwen3.8-27b | detailed | 6/6 (100.0%) | 4/4 (100.0%) | 0/6 (0.0%) | 10/10 | 15 |
| qwen3.6-36b | minimal | 3/6 (50.0%) | 0/4 (0.0%) | 0/6 (0.0%) | 3/10 | 24 |
| qwen3.6-36b | raw | 5/6 (83.3%) | 1/4 (25.0%) | 0/6 (0.0%) | 6/10 | 21 |
| qwen3.6-36b | detailed | 6/6 (100.0%) | 0/4 (0.0%) | 0/6 (0.0%) | 6/10 | 22 |
| qwen3.5-122b | minimal | 5/6 (83.3%) | 4/4 (100.0%) | 0/6 (0.0%) | 9/10 | 17 |
| qwen3.5-122b | raw | 5/6 (83.3%) | 3/4 (75.0%) | 1/6 (16.7%) | 8/10 | 18 |
| qwen3.5-122b | detailed | 5/6 (83.3%) | 4/4 (100.0%) | 1/6 (16.7%) | 9/10 | 19 |
| gemma4-12b | minimal | 3/6 (50.0%) | 4/4 (100.0%) | 1/6 (16.7%) | 7/10 | 20 |
| gemma4-12b | raw | 5/6 (83.3%) | 4/4 (100.0%) | 1/6 (16.7%) | 9/10 | 17 |
| gemma4-12b | detailed | 6/6 (100.0%) | 4/4 (100.0%) | 0/6 (0.0%) | 10/10 | 17 |

## Reports in the existing format

- [Minimal baseline](minimal_summary.md)
- [Raw SHACL](raw_summary.md)
- [Detailed](detailed_summary.md)

The identical columns, rounding, and tab-delimited decimal-comma CSV format from `loop_pipeline/results_table.py` are also available in [results_table.csv](results_table.csv). Machine-readable rates use standard decimal points in [metrics.csv](metrics.csv); [trajectories.csv](trajectories.csv) links every outcome to its original source folder and final answer.

## Interpretation and timing

Complete means a terminal answer was saved, not necessarily a correct answer. `failed` is a normal model failure after the allowed rounds, not an API failure. SSR counts solved solvable problems; UDR counts correct UNSOLVABLE detection on unsolvable problems; FRR counts false UNSOLVABLE on solvable problems. Failed solvable answers do not automatically count as false rejection. UDR-R remains pending because there is no validated reason taxonomy.

In each detailed report, `model batch e2e s` is the sum of that model's two recorded source-batch durations. It is not the elapsed duration of one combined experiment. `model LLM s` sums recorded response latency, including network/server queue time. These runs occurred on separate computers at different times with different concurrency; latency differences should not be interpreted as controlled model-speed effects.

This is one repetition per condition on ten cases. The additional batch was selected after observing the original five; cases were selected by fixed ID/quota rules, without using individual model outcomes. The data support descriptive findings, not a universal-best-feedback claim. The interrupted first Xi attempt is excluded entirely. Different conditions have independently sampled initial answers, so final-score differences do not isolate feedback effects for paired identical first answers.

## Reproduce without inference

From the repository root:

```bash
python loop_pipeline/analysis/shared_hard_10_feedback_ablation/build_report.py
```

The script uses only the twelve source folders listed in `inputs.json`, checks full coverage, unique attempts, matching ground truth and problem text, settings, answer files, and round sequences, then invokes the existing formatter. It does not select the newest run or call any API. Source files are read-only; only the generated files in this report directory are rewritten.

Exact execution commits are recorded in Xi's archived plans. Guotao's raw logs do not record the execution Git commit or controlled seed, so those details are **not verifiable** from his logs; publication commits are listed separately in `inputs.json`. The logged model IDs, settings, prompts' version and identical problem texts are verifiable.

[Source experiments and original reports](sources.md).
