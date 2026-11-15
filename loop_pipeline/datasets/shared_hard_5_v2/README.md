# Shared Hard-5 additional batch (v2)

This is an **additional five-problem batch**, alongside `shared_hard_5_v1`, on
`Answer_Improvements`. It does not replace, edit, or rerun the original five cases.
Both teammates must use this exact CSV, rather than generate separate problems.

| Problem ID | Ground truth |
|---|---|
| hard_009 | Unsolvable |
| hard_010 | Unsolvable |
| hard_014 | Solvable |
| hard_016 | Solvable |
| hard_017 | Solvable |

Selection takes the lowest-numbered remaining cases in the existing generated
Hard pool within each quota (3 solvable, 2 unsolvable), excluding IDs 1-4 and all
v1 cases. Source rows and their existing IDs are preserved. No model outcomes
were used to select individual cases. This extension was planned after seeing
v1 results; describe it as an exploratory extension. It is not claimed that these
cases are unused in every historical experiment, or that adding them guarantees
statistical significance.

`manifest.json` records source revision, generation seeds, hashes, exclusions, and
verification code/input hashes. `verify.py` checks disjoint IDs and problem facts
against v1, unchanged source rows, seed replay, exact solvability of original and
batch-parsed problems, and independent assignment/SHACL checks for witnesses.
Unsolvable cases also pass the existing cheap precheck. Labels and witness solutions
are metadata, not part of the problem text sent to models.

## Shared settings

- Hard only; the five IDs above, `limit = 0`.
- Minimal baseline, Raw SHACL, Detailed; use the three separate configs below.
- One repetition per model/problem/feedback condition, maximum **3 rounds including
  the first answer**, temperature 0.7, SHACL consistency, checking on, precheck off.
- Same ontology, rules, prompts, checker, API defaults, and stopping logic as v1.
  In Max's current pipeline, valid graphs stop early; UNSOLVABLE can receive a
  confirmation request and is terminal after two consecutive claims or at the
  last allowed round. This dataset does not change that behavior.
- No added seeds, time budgets, token limits, or application retries.

Per model: **15 trajectories, at most 45 answer rounds**. For Xi's two models:
**30 trajectories, at most 90 answer rounds**. Each feedback has five trajectories
per model, not ten distinct problems. Actual rounds can be lower due to stopping.

## Prepare on both computers

Commit or otherwise save local edits before switching/pulling. On the shared
`Answer_Improvements` branch, pull the new commit using `git pull --ff-only`.
Use Python 3.11+ with the repository requirements installed, and set MAKI_API_KEY
locally; never commit credentials. Both teammates should record the same Git
commit and use these shared configs. There is no need to edit pipeline source or
modify anyone else's model configuration.

Run the offline checks from the repository root (no paid API calls):

```bash
python loop_pipeline/datasets/shared_hard_5_v2/verify.py
python loop_pipeline/datasets/shared_hard_5_v2/verify.py --config loop_pipeline/configs/shared_hard_5_v2_raw.toml
python loop_pipeline/datasets/shared_hard_5_v2/verify.py --config loop_pipeline/configs/shared_hard_5_v2_detailed.toml
```

## Run only the additional five cases

These examples use Xi's two assigned models. **Qutao must replace the IDs after
`--model` with their assigned models and change `xi` to `qutao` in every tag.**
All three configs default to Xi's two models; always pass `--model` explicitly.
Tags must be unique across people and execution attempts. Do not rerun a completed
cell or pool incomplete previous attempts as extra repetitions without documenting it.

```bash
python loop_pipeline/run_batch.py loop_pipeline/configs/shared_hard_5_v2.toml --model qwen3.5-122b gemma4-12b --tag feedback_ablation_xi_hard5v2_minimal_rep1 --parallel 8
python loop_pipeline/run_batch.py loop_pipeline/configs/shared_hard_5_v2_raw.toml --model qwen3.5-122b gemma4-12b --tag feedback_ablation_xi_hard5v2_raw_rep1 --parallel 8
python loop_pipeline/run_batch.py loop_pipeline/configs/shared_hard_5_v2_detailed.toml --model qwen3.5-122b gemma4-12b --tag feedback_ablation_xi_hard5v2_detailed_rep1 --parallel 8
```

`--parallel 8` limits simultaneous model workers, not repetitions. Use
`run_batch.py`; `run_models.py` has different selection defaults. Config paths
inside TOML are relative to `loop_pipeline/`.

Results go to separate `loop_pipeline/results/<timestamp>_<tag>/` directories.
Keep each whole folder: `experiment.json`, `stats.jsonl`, `answers/`, `problems/`,
and `summary.md`. Share complete result folders, not only the written summary.

## Analysis after both batches finish

Keep v1 and v2 results separately identifiable. Combine exactly one complete
execution per model/problem/feedback cell across the two disjoint datasets:
**10 unique problems (6 solvable, 4 unsolvable) per model/feedback**. Report
solvable success (SSR, denominator 6), correct unsolvable detection (UDR,
denominator 4), and false rejection of solvable problems (FRR, denominator 6)
separately. Show API failures and missing cells separately from incorrect answers.
Keep the original-5, additional-5, and combined-10 summaries. Do not select the
best response across attempts. UDR-R remains pending without a validated reason
taxonomy. All findings remain descriptive with one repetition per cell.

Preparing and publishing these files does not execute experiments.
