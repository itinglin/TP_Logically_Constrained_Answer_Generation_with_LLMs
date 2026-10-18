# Results

One folder per experiment, created by `python loop_pipeline/run_models.py --tag <name>`.
Folder name: `{YYYY-MM-DD_HHMM}_{tag}`. A new experiment never overwrites an old one.

| File | Content |
|---|---|
| `experiment.json` | Settings: models, case_ids, max_rounds, temperature, feedback mode, note, errors |
| `stats.jsonl` | One JSON line per round (all models); every line has `experiment_id` |
| `answers/` | Model answers, `{case_id}_{model}_round{n}.txt` |
| `problems/` | Problem text sent to the models, `{case_id}.txt` |
| `summary.md` | Result tables (outcome per case, per model, violations per round) |

Rebuild a summary: `python loop_pipeline/summarize.py loop_pipeline/results/<folder>`

To compare experiments, load several `stats.jsonl` files and group by `experiment_id` and `model`.

## Experiments

| Folder | What | Remark |
|---|---|---|
| `2026-10-18_1257_first_run` | 5 models, easy_001 / medium_001 / hard_001 (all solvable), max 3 rounds | Old fence parsing: qwen3.5-122b-thinking medium_001 round 1 was wrongly marked as a syntax error |
| `2026-10-18_1330_solv_unsolv` | 5 models, 1 solvable + 1 unsolvable instance per level, max 3 rounds | Fixed fence parsing |
