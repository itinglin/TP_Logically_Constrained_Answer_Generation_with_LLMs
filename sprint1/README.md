# Sprint 1: answer loop with gold SHACL

**Question:** does SHACL feedback make LLMs solve constrained assignment problems more reliably, and can
it help smaller models approach larger ones?

## Flow

```
generator + exact solver ──► problem (Easy / Medium / Hard) ──► LLM answer (Turtle | UNSOLVABLE)
                                                                     │
        feedback (minimal | raw SHACL | detailed) ◄── fail ── gold ontology + SHACL + fact compare
                                                                     │ pass / last round
                                                                     ▼
                                                     score vs solver: BTSR = (solve rate + detection rate) / 2
```

Code: `Problem_instance_generator/` (generator, solver), `loop_pipeline/` (`run_batch.py`,
`answer_generation.py`, `loop_checker.py`, `verbalizer.py`, gold `shacl.ttl`).

## Conclusions

1. **Feedback with content helps.** Hard-10 ablation, 5 models: Detailed 44/50, Raw 43/50, Minimal 34/50
   correct. Raw and Detailed are about equal; Detailed needs fewer tokens.
2. **Most of the gain comes in the first 1–2 feedback rounds.** After round 3 outcomes rarely change.
3. **Feedback mostly completes the graph** (missing facts, ontology relations), not the placements.
   When placements are fixed, models mostly move the books the feedback names (lift 1.39, p = 0.002).
4. **Smaller models can match a larger one on Hard problems** within its time budget
   (qwen3.8-flash-next, qwen3.6-36b beat qwen3.5-122b-thinking at about 1/3 of the time), but only models
   that start with a reasonable answer.
5. **Temperature does not matter:** within one or two problems per model across 0.0–1.0.
6. **Rule 3 (topic) and Rule 4 (capacity)** are fixed most often; Rules 5–6 and changed given facts persist.

## Evidence

| Experiment | Results |
|---|---|
| Sprint 1 report (all experiments) | [report/sprint1_report_v3.pdf](report/sprint1_report_v3.pdf), [flowchart](report/pipeline_loop.pdf) |
| Baseline, 14 models × 3 feedback modes | [model comparison](../loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/model_comparison.md) |
| Feedback type ablation (Hard-10) | [summary](../loop_pipeline/analysis/shared_hard_10_feedback_ablation/summary.md), [trajectory analysis](../loop_pipeline/analysis/shared_hard_10_feedback_ablation/feedback_type_analysis.md) |
| Time-matched loop (E4-H) | [time budget](../loop_pipeline/analysis/2026-11-08_e4h_time_budget/report.md), [gain sources](../loop_pipeline/analysis/2026-11-08_e4h_gain_sources/report.md) |
| Component ablation (2,250 runs) | [results](../loop_pipeline/results/2026-10-30_component_ablation/README.md) |
| Temperature sweep | `loop_pipeline/results/2026-11-07_21*_temp_*/summary.md`, `2026-10-28_*_temp*/summary.md` |
| All single runs | `loop_pipeline/results/<date>_<tag>/summary.md` |

## Run

```bash
cp loop_pipeline/configs/batch_loop.toml loop_pipeline/configs/my_test.toml   # edit models, case_ids
python loop_pipeline/run_batch.py loop_pipeline/configs/my_test.toml --tag my_test
python Problem_instance_generator/generate_instances.py --cases 20 --seed 42
python -m pytest -q tests/test_tiered_pipeline.py
```
