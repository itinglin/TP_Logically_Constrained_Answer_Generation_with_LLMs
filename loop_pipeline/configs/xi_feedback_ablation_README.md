# Xi feedback ablation

Prepared on Max's `Answer_Improvements` code at `cc3e756`. The shared Hard-5 problem
data comes from commit `ce294b8` and is now included directly on
`Answer_Improvements`. Both teammates should use that shared branch and the same
commit; the frozen CSV and problem IDs are unchanged.

| Setting | Value |
|---|---|
| Models | `qwen3.5-122b`, `gemma4-12b` only |
| Problems | `hard_005`, `hard_006`, `hard_007`, `hard_008`, `hard_012` |
| Ground truth | 3 solvable, 2 unsolvable |
| CSV | `datasets/shared_hard_5_v1/instances.csv` |
| Maximum rounds | 3, including the initial answer |
| Temperature | 0.7 |
| Consistency | `shacl` |
| Precheck | off |
| Limit | 0: all five listed problems |
| Sampling | Max's existing API settings; no extra seed or token override |

The three configs differ only in `[feedback].mode`. Use a separate invocation
of Max's unchanged runner for each condition and repetition:

```bash
python loop_pipeline/run_batch.py loop_pipeline/configs/xi_feedback_ablation.toml --tag feedback_ablation_xi_minimal_rep01 --parallel 8
python loop_pipeline/run_batch.py loop_pipeline/configs/xi_feedback_ablation_raw.toml --tag feedback_ablation_xi_raw_rep01 --parallel 8
python loop_pipeline/run_batch.py loop_pipeline/configs/xi_feedback_ablation_detailed.toml --tag feedback_ablation_xi_detailed_rep01 --parallel 8
```

These are command examples, not an automatic three-condition sweep. Repetition
count must be agreed with Qutao and is recorded in the execution plan. Each
repetition has 2 models x 5 problems x 3 conditions = 30 trajectories and at most
90 generated answers, excluding the API client's existing retry behavior.

`--parallel 8` limits concurrent **models** within each invocation. Since each
config has only two models, an invocation has at most two active model workers;
it does not run eight problems simultaneously. Separate condition/repetition
invocations may run together, with the coordinator limiting total active model
workers to eight. Xi confirmed one repetition on 7 November 2026: three batch
invocations, 30 trajectories total, with at most six model workers across the
three simultaneously launched feedback conditions. Distinct tags, including the execution identifier when launched,
keep result folders separate and prevent overwriting.

All conditions use Max's current `final_answer_v1` prompt, checker, feedback
templates, and early stopping. In particular, this is not the older component
ablation's immediate-stop protocol: Max's current UNSOLVABLE confirmation logic
is preserved.

Offline verification of the dataset and a Xi config:

```bash
python loop_pipeline/datasets/shared_hard_5_v1/verify.py --config loop_pipeline/configs/xi_feedback_ablation.toml
```

Logs and result files remain separate for each condition and repetition. Count
normal completed trajectories separately from execution failures and unstarted
problems: Max's runner may stop a model's remaining problems after an API error.
