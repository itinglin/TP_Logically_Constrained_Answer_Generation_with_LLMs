# Optional bonus integration: validation

Date: 10 December 2026. Upstream base:
`af0c6acd95b41ef3e820ea0be13b31fdcef7899a`.

## Preservation

The upstream main branch was merged with its history intact. No existing source,
configuration, experiment or test file was replaced. The only change to a file
already present in upstream main is an additive Bonus section and contents link
in README.md. All other differences are new evaluation files and tests.

`run_pipeline.py`, `configs/pipeline.toml`, Loop 1, Loop 2 and the Gold Checker
match upstream byte-for-byte. The bonus is opt-in. No paid API request or model
experiment was run for this merge.

## Checks

- Bonus tests plus the new upstream `test_run_pipeline.py`: **137 passed**.
- Current-checkout offline integration smoke: **20 saved problems processed**,
  10 RDF Gold passes and 10 solver-confirmed UNSOLVABLE answers, zero API calls.
- Full suite: **408 passed, 8 failed**, plus 41 passed subtests. The eight
  failures are pre-existing, as established below; the full suite is not green.

## Pre-existing full-suite failures

The same eight failures were reproduced in a pristine export of the upstream
base, without any evaluation/bonus code: **6 passed, 8 failed** when running
`test_run_batch_model.py` and `test_run_batch_parallel.py`.

Those tests select `difficulty="Easy"` using
`loop_pipeline/configs/example_batch_loop.toml`, which currently specifies only
Hard instances and Hard case IDs. The runner correctly selects no instances and
returns None; the tests then treat that return value as an experiment directory.
The failing tests are the model-override experiment test and seven parallel-run
tests. Their failure is `No instances selected` followed by a NoneType path error.

The original configuration, runner and tests are deliberately unchanged. This
baseline issue should be fixed separately rather than hidden by the bonus merge.

See [the bonus guide](CONNECTED_EVALUATION.md) and
[the published evaluation report](results/connected_evaluation_2026-12-09/REPORT.md).
