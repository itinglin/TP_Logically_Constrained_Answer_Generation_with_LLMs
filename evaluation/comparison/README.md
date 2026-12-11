# Mapping model comparison

This adds a comparison around the existing generator and reliability runner.
It does not edit either module, their prompt/validator, or the seven cases and
expected mappings. No Loop 1, Loop 2 or Gold Checker behavior changes.

## Proposed candidates and access

The authenticated MAKI `GET /v1/models` listed `llama-3.3-70b` and `gemma4-26b`.
The public status service also reported both chat endpoints up. Evidence and
observation time are in `availability.json`; no key is saved. The listed input
limits were 32,768 and 131,072 tokens, respectively. Neither model was called
for a completion during preparation.

Both appear in the project's existing model configuration and offer different
model families from Qwen. They are reasonable candidates for a controlled
comparison, not models already proven better at ontology mapping. Listing and
public health checks do not replace testing this specific generation request.

## Fixed protocol and Qwen reuse

`evaluation/configs/model_comparison.toml` references the original mapping TOML
and case manifest. All models use seven cases, three repetitions, temperature 0,
max_tokens 16,384, timeout 180 seconds, identical messages and the existing scoring.
No response_format/schema enforcement parameter, prompt improvement or repair is
introduced. Unsupported parameters remain errors; there is no silent fallback.

Qwen reuse requires matching configuration, every exact saved message, input and
expected hashes, the scoring-code hash, all 21 saved assessments and API statistics.
If the audit fails, the comparison stops before any generation: the old baseline
cannot simply be combined with a changed experiment. The current Qwen run passed.
The historical and new blocks are not interleaved, and backend revisions are not
pinned, which limits causal model comparisons even with identical requested settings.

## Call and cost estimate

New calls: **2 x 7 x 3 = 42**. The 21 Qwen calls are reused; the final comparison
would contain 63 trials, of which 42 would be new.

Qwen measured 55,884 input + 10,189 output = 66,073 tokens. Twice that usage gives
a proxy of **111,768 input + 20,378 output = 132,146 tokens** for two candidates.
Tokenizers, chat templates and output lengths differ, so this is not a guaranteed
budget. The configured output cap is **688,128 tokens** across 42 requests,
excluding input; it is not an expected consumption estimate. Runtime is unknown.

The checked catalog/docs provide no per-token MAKI tariff, so no reliable monetary
estimate is available. Local hosting and no per-key budget do not mean a verified
zero monetary cost. Token usage and runtime will be measured from actual results.

## Prepare without calls

From the repository root, with the existing requirements installed:

```bash
python -m evaluation.model_comparison \
  --output /tmp/mapping-comparison-plan
```

This needs no key or network. It audits Qwen locally and produces
`model_comparison.csv`, `REPORT.md`, `comparison_plan.json` and `protocol_lock.json`.
Candidate cells are explicitly pending, with no invented scores or winner.
The prepared artifact is under `evaluation/results/mapping_model_comparison_plan/`.

## Run only after approval

The following command is provided for later approval; it was not run during setup:

```bash
export MAKI_API_KEY='your-key'
python -m evaluation.model_comparison --run \
  --approved-plan evaluation/results/mapping_model_comparison_plan \
  --output /tmp/mapping-comparison-live
```

The frozen hashes are checked before requests. The existing runner creates
separate candidate directories and preserves every trial, including failures.
The original Qwen directory is never an output destination. Use a new directory
for each experiment. There are no automatic retry or repair generations.

## Metrics and interpretation

Original metrics are reused: JSON structure validity, URI validity, full mapping
validity, request success, micro/macro precision/recall/F1 and mean per-trial
decision accuracy. Missing usage/runtime is not treated as measured zero.
New-model wall time is recorded separately from summed API latency.

Unmapped and uncertain accuracy use the original strict whole-response scoring.
Structurally invalid replies receive no partial semantic credit. Inverse metrics
count exact source/target/direction correspondences, including false inverse
predictions from other cases; the suite has six expected inverse matches across
three repetitions. Their precision, recall and F1 are separate from abstention accuracy.

Predeclared selection priorities: full mapping validity, then decision accuracy
(including abstention states), then Macro F1. Review inverse errors, token use and
runtime as additional tradeoffs. Pending candidates prevent a selection conclusion.
This small development suite does not establish a universally best model; reviewed
expectations and held-out cases would strengthen a later choice.

Offline tests, with no API calls:

```bash
python -m pytest -q tests/test_mapping_model_comparison.py
```

Sources: [MAKI model listing](https://maki.uni-mannheim.de/docs/en/guides/models/),
[MAKI budget documentation](https://maki.uni-mannheim.de/docs/en/guides/api-keys/#budget).
