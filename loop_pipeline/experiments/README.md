# Experiments

[Component Ablation Study](COMPONENT_ABLATION.md) documents the five-variant, 30-problem study, selectable model assignments, shared configuration, and offline merge/report commands.

The completed [30 October 2026 results](../results/2026-10-30_component_ablation/README.md) contain the original Xi/Zheng archives, English analysis, accuracy gains, and reproduction scripts.

| File | Purpose |
|---|---|
| `e4_time_budget.py` | runs E4 |
| `e4_analysis.py` | analyses one E4 group |
| `../../tests/test_e4_time_budget.py` | offline tests with a fake LLM (no API key needed) |

## E4 - time-matched feedback loop

**Question.** Can smaller models with validator feedback match a large model's single answer within the
time the large model needs for the same problem? Do their gains come from logical correction or only from
syntax recovery, and does the constraint information help beyond simply retrying?

### Design

| Element | Choice |
|---|---|
| Reference | `qwen3.5-122b-thinking`, 1 round (category B) |
| Challengers | `qwen3.8-flash-next`, `gemma4-12b` (C); `ministral-3-14b`, `qwen3.6-36b` (D). A/B models are excluded because they already match the reference without feedback |
| Feedback modes | `detailed` (verbalized violations) and `minimal` ("not valid yet" only, retry control); the model sees its previous answers in both. Optional `blind` (no-checker control, see below) |
| Rounds | at most 10; no new round once the time budget is used up |
| Time budget | the reference's end-to-end time on the same problem in the same block; strict scoring (a success must finish within the budget) |
| Reference timeout | 900 s per request, counted as a reference failure |
| Problems | 12 held-out cases (2 solvable + 2 unsolvable per difficulty, all pass the precheck, none of the 10 baseline cases, seed 2026) |
| Blocks | 3 independent replicates; inside a block the problems are interleaved (reference, then all challenger runs on the same problem) |
| Temperature / precheck | 0.7 / off |

### Run

Python 3.11+, `pip install -r requirements.txt`, `MAKI_API_KEY` set (not needed for `--dry-run`).
Run from the repository root:

```bash
python loop_pipeline/experiments/e4_time_budget.py --dry-run          # plan, held-out cases, time estimate
python loop_pipeline/experiments/e4_time_budget.py                     # 3 blocks in one command
python loop_pipeline/experiments/e4_time_budget.py --blocks 2 3 --group <group_id>                  # continue later
python loop_pipeline/experiments/e4_time_budget.py --group <group_id> --reuse-reference --models <model>   # add a challenger
python loop_pipeline/experiments/e4_time_budget.py --group <group_id> --reuse-reference --modes blind   # add the no-checker control
python loop_pipeline/experiments/e4_analysis.py --group <group_id>     # add --no-plots without matplotlib
```

### Blind control (no checker)

**Question.** Is the checker itself needed, or would retrying alone be enough? `minimal` still uses the
checker: it decides when to stop and which answer is kept. `blind` removes both.

| Element | Choice |
|---|---|
| Feedback | the same neutral instruction every round ("Please review your previous answer and correct any mistakes you identify."), independent of the answer |
| Checker | not called inside the loop; every answer is checked after the run, for scoring only |
| Stop | UNSOLVABLE (Rule 8, as in the other modes; since 2026-11-07 a last-line UNSOLVABLE that is confirmed by a second one, before: a leading UNSOLVABLE), max rounds, or the time budget; a valid answer does not stop the loop |
| Scored answer | the answer in hand at the deadline: the last round that finished within the reference time |
| Offline selections | *majority*: most frequent book placement (`ex:storedOn`) among those rounds, Turtle parser only; *oracle*: success if any of those rounds was valid (what a checker could have selected) |

Report section 2.2 and `e4_checker_value.csv` compare blind (last / majority / oracle) with minimal and
detailed. **minimal - blind** is the value of the checker signal without any explanation; **oracle - last**
is the value of selecting the valid answer; *lost correct* counts runs where a valid answer existed but the
model overwrote it. With `--reuse-reference` the budgets come from the stored reference runs of the group
(another day, so server load may differ); for a strictly same-day comparison run a new group with
`--modes detailed minimal blind`.

### Output

```
loop_pipeline/results/{date_time}_e4_b{n}_{reference|detailed|minimal}/   experiment.json  stats.jsonl  answers/  problems/  summary.md
loop_pipeline/results/{date_time}_e4_b{n}_{detailed|minimal}_add/         challengers added with --reuse-reference
loop_pipeline/analysis/{group_id}_time_budget/                            report.md, CSVs, figures
```

`experiment.json` has an `e4` section (group_id, block, condition, role, reference_experiment). Challenger
rows in `stats.jsonl` also log `time_budget_s`, `elapsed_seconds` and `stopped_by_budget`.

### Metrics

Task metrics reuse the functions of `analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py`.

- BTSR = 0.5 x (solvable solved rate + unsolvable identified rate), at round 1 and within budget; gap to the reference; win/tie/loss.
- Logical correction: solvable problem, round 1 is parseable Turtle with >= 1 rule violation, a later round is a valid solution.
- Syntax recovery: round 1 is invalid Turtle, a later answer is parseable, and the task ends successfully.
- detailed - minimal differences, with the round-1 difference as the noise level; rule-level corrections; false UNSOLVABLE; time ratio.
- Every table exists in two scorings: *original* (checker verdict) and *rescored* (answers starting with an UNSOLVABLE variant such as `UNSATISFIABLE` or a misspelling count as UNSOLVABLE; the run is cut at that round). Rescored files end in `_rescored.csv`.

### Shared-code changes

- `verbalizer.py`: feedback modes `minimal` and `blind` (same neutral text as `self`).
- `answer_generation.run_loop`: `blind` evaluates answers after the run like `self`, but accepts a time budget (`self` still refuses one).
- `answer_generation.run_loop`: optional `run["time_budget_s"]` / `run["time_budget_basis"]`; per-round `elapsed_seconds`, `llm_seconds_total`, `stopped_by_budget`.
- `summarize.py`: outcome `llm_timeout`.
