# Shared Hard-5 problem set

Fixed problems for Xi and Qutao, prepared from Max's `Answer_Improvements` branch
at `cc3e7568d493c081e0f6c28a8be13c87948aead6`.

| Problem ID | Ground truth |
|---|---|
| hard_005 | Solvable |
| hard_006 | Solvable |
| hard_007 | Unsolvable |
| hard_008 | Unsolvable |
| hard_012 | Solvable |

All five are Hard problems. IDs `hard_001`, `hard_002`, `hard_003`, and `hard_004`
are explicitly excluded. Selection uses the lowest-numbered eligible cases for
each quota: three solvable and two unsolvable. The third eligible solvable case
is `hard_012`, which explains the gap in the ID list. No model results were used
to select cases. This set excludes IDs 1–4; it is not claimed to be unused in every
earlier experiment.

`instances.csv` copies the five source rows from
`Problem_instance_generator/generated_data/hard_instances.csv` in the existing
CSV format, with fixed LF line endings. `case_ids.json` is the shared ordered ID
list. The CSV, not an independently regenerated problem set, supplies the batch
runner's inputs. Seeds, labels, and witness solutions are metadata and are not
included in the problem text sent to models.

`manifest.json` records the source revision, file hashes, original generation seeds,
excluded IDs, quotas, and label-verification method. Labels are rechecked with the
existing exact solver; solvable assignments are independently checked and passed
through the configured SHACL checker. The saved generation seeds reproduce the
original problem facts using the existing generator. Both unsolvable cases pass
the existing cheap precheck.

## Shared configuration

Use `loop_pipeline/configs/shared_hard_5.toml`. Compared with Max's example config:

- The input is this fixed five-row CSV.
- Difficulty is explicitly Hard and case IDs match `case_ids.json`.
- `limit = 0` selects every listed case; `max_rounds = 3` permits up to three
  generations, including the initial answer.
- Checking is on and `precheck = false` sends unsolvable cases to the model too.
- The example's model list, temperature 0.7, `consistency = "shacl"`, and default
  `feedback.mode = "minimal"` are retained.

Across models, feedback modes, and repetitions, keep the same CSV, IDs, ontology,
rules, checker settings, and maximum rounds. Select assigned models with the
existing `run_batch.py --model` option. For a different feedback condition, copy
the shared TOML and change only `[feedback].mode`; verification accepts all modes
already supported by Max's pipeline. Use a different experiment tag per repetition.

`run_models.py` has its own model/round/limit overrides. In particular, omitting
`--case-ids` makes its default limit one, which would select only one of these five
problems. The shared setup uses `run_batch.py` to avoid that override.

## Commands for the team

Both computers should use the same `Answer_Improvements` commit. The shared set
and configuration live directly on that branch. From an
existing repository clone, fetch the branch and switch to it; keep local work
saved before switching. Install the repository requirements with Python 3.11+.

Run the offline verification below first. When the team is ready to run models,
replace `MODEL_ID` with an assigned MAKI model identifier and use, for example:

```bash
python loop_pipeline/run_batch.py loop_pipeline/configs/shared_hard_5.toml --model MODEL_ID --tag qutao_hard5_minimal_rep1
```

Always pass `--model`: omitting it runs all 14 models inherited from Max's example.
The shared default feedback mode is `minimal`, not an automatic feedback sweep.
For another feedback mode, copy the TOML, change only `[feedback].mode`, verify
that copied config, and pass its path to `run_batch.py`. Keep `max_rounds = 3`,
`limit = 0`, `precheck = false`, and the fixed dataset. Three rounds includes the
initial answer; the pipeline can stop earlier under Max's current stopping rules.
This setup does not change those rules or make them identical to the older
component-ablation implementation.

Give each model/feedback/repetition run a distinct tag. Results are saved in a
new `loop_pipeline/results/<timestamp>_<tag>/` folder. Keep the complete folder,
including `experiment.json`, `stats.jsonl`, `answers/`, `problems/`, and `summary.md`.
The commands in this section are examples only; preparing/publishing this set
does not execute them.

## Offline verification

With the repository dependencies installed, run from the repository root:

```bash
python loop_pipeline/datasets/shared_hard_5_v1/verify.py
```

To verify a copied feedback configuration:

```bash
python loop_pipeline/datasets/shared_hard_5_v1/verify.py --config path/to/copied_config.toml
```

Verification uses local generation/solver/checker code only. It does not construct
an LLM client, call a model API, or create experiment results. No experiments have
been run for this shared setup.
