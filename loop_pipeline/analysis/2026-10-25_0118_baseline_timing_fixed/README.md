# Derived baseline timing summary

This note documents the derived timing report for the source experiment:

`loop_pipeline/results/2026-10-25_0118_baseline/`

The generated report is stored alongside that experiment as
`summary_timing_fixed.md`; the original `summary.md`, `stats.jsonl`, and `experiment.json` remain
unchanged.

No model was rerun and no source result file was modified. The updated summary recovers each
model/problem LLM time by summing the existing per-round `seconds` values. Because the source run
predates the per-problem timer, its `problem e2e s` values are shown as `-`.

Regenerate the report from the repository root with:

```bash
python3.13 loop_pipeline/summarize.py \
  loop_pipeline/results/2026-10-25_0118_baseline \
  --output loop_pipeline/results/2026-10-25_0118_baseline/summary_timing_fixed.md
```
