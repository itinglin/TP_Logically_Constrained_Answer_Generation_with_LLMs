# Results

One folder per experiment, created by `python loop_pipeline/run_models.py --tag <name>`.
Folder name: `{YYYY-MM-DD_HHMM}_{tag}`. A new experiment never overwrites an old one.

| File | Content |
|---|---|
| `experiment.json` | Settings: models, case_ids, max_rounds, temperature, feedback mode, note, errors |
| `stats.jsonl` | One JSON line per round (all models); every line has `experiment_id` |
| `answers/` | Model answers, `{case_id}_{model}_round{n}.txt` |
| `problems/` | Problem text sent to the models, `{case_id}.txt` |
| `summary.md` | Result tables (outcome per case, per model, violations per round, every round) |

Rebuild a summary: `python loop_pipeline/summarize.py loop_pipeline/results/<folder>`

The three experiments of 2026-10-20 are in `experiments/results/` (see `experiments/README.md`).

### Statistics in `stats.jsonl`

Every round: `round`, `syntax_valid` (1 = valid Turtle or UNSOLVABLE), `conforms`, `n_violations`, `by_rule`,
`by_source`, `fixed` / `persisting` / `new` (counts) and `fixed_violations` / `new_violations` (which ones,
e.g. `"Rule 4 @ S1"`, compared with the previous round; all violations: parse, compare and SHACL),
`prompt_tokens`, `completion_tokens`, `total_tokens`, `seconds` (LLM response time), `finish_reason`.

Final round only (`final: true`): `outcome`, `total_rounds`, `unsolvable_identified` (unsolvable instances:
1 = answered UNSOLVABLE) and `unsolved` (solvable instances: 1 = no valid solution). Not applicable = `null`.
Solvability (`expected_solvable`) comes from the instance CSV.

To compare experiments, load several `stats.jsonl` files and group by `experiment_id` and `model`.

## Experiments

| Folder | What | Remark |
|---|---|---|
| `2026-10-18_1257_first_run` | 5 models, easy_001 / medium_001 / hard_001 (all solvable), max 3 rounds | Old fence parsing: qwen3.5-122b-thinking medium_001 round 1 was wrongly marked as a syntax error |
| `2026-10-18_1330_solv_unsolv` | 5 models, 1 solvable + 1 unsolvable instance per level, max 3 rounds | Fixed fence parsing |
