# Mapping Model Comparison

Status: **awaiting_approval**. New completion calls executed: 0.

## Frozen protocol and baseline reuse

Seven existing ontology cases, three independent repetitions per model. The same mapping prompt, expected mappings, extraction, validator, sampling settings and scorer are reused unchanged. No schema-constrained API response format, prompt repair, retries or model-specific prompt is added.

Shared settings: temperature 0.0, max_tokens 16384, timeout 180 seconds.

Qwen reuse was verified against its requested settings, all 21 exact saved messages, manifest/reference/source/expected hashes, and the original scoring code hash and assessments. The original run is read-only. Requested configuration is comparable; the service does not pin backend revisions, and the historical baseline is not interleaved with new models.

## Candidates and availability

`llama-3.3-70b` and `gemma4-26b` were both listed by authenticated MAKI GET /v1/models and reported up by the public status service. They are alternative model families already present in project configurations. This is a candidate rationale, not evidence that either is best at ontology mapping. Listing does not prove a generation will succeed or that every requested parameter is supported. Temperature 0 is sent unchanged; unsupported settings are recorded as failed attempts, without automatic parameter changes or extra retry calls.

## Cost and calls

Planned new requests: **42** (2 models x 7 cases x 3 repetitions). Qwen is not rerun.

Using the measured Qwen usage only as a proxy: 111,768 input + 20,378 output = **132,146 tokens** for both candidates. Tokenizers and completion lengths differ; this is not a forecast guarantee. The configured combined output-token cap is 688,128, excluding input. Candidate runtime is unknown before measurement.

No per-token MAKI tariff was found in the model catalog or checked official documentation, so monetary cost cannot be estimated. Local hosting and the absence of per-key cost budgets do not establish free usage.

## Results

Pending cells are not zero scores. Structure validity is the existing JSON contract metric; URI membership is checked independently. Micro/macro F1, mean per-trial decision accuracy and whole-response rejection follow the original scorer.

| Model | Status | Structure | URI | Micro F1 | Macro F1 | Decision accuracy | Tokens | Total LLM seconds |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| qwen3.5-122b | reused_verified | 85.71% | 100.00% | 95.65% | 85.71% | 82.14% | 66,073 | 88.28 |
| llama-3.3-70b | pending_approval | pending | pending | pending | pending | pending | pending | pending |
| gemma4-26b | pending_approval | pending | pending | pending | pending | pending | pending | pending |

| Model | Unmapped correct / expected | Uncertain correct / expected | Inverse correct / expected | Inverse F1 |
|---|---:|---:|---:|---:|
| qwen3.5-122b | 0/6 | 0/3 | 6/6 | 100.00% |
| llama-3.3-70b | pending | pending | pending | pending |
| gemma4-26b | pending | pending | pending | pending |

## Interpretation and selection

- qwen3.5-122b: usable mapping validity 85.71%; unmapped accuracy 0.00%, uncertain accuracy 0.00%, inverse recall 100.00%. These are observations, not a superiority claim.
- llama-3.3-70b: not run; mapping strengths and weaknesses remain unknown.
- gemma4-26b: not run; mapping strengths and weaknesses remain unknown.

High Micro F1 does not guarantee a valid mapping.json for every case. Before looking at new results, prioritize full mapping validity, then decision accuracy (including unmapped/uncertain), then Macro F1; inspect inverse errors, token use and runtime as additional tradeoffs. There is no model-selection conclusion while candidates remain pending. This is a small development comparison, not held-out evidence of a universal best model.

Token and LLM-time totals cover recorded responses only; unknown usage for transport failures is not assumed to be zero. New-run wall time is recorded separately in comparison_plan.json. Invalid outputs receive the original strict scoring; unmapped/uncertain status accuracy therefore gives no partial credit to a structurally invalid response. Inverse scores require exact source, target and inverse direction. All failures and raw responses are retained.

Sources: [MAKI models](https://maki.uni-mannheim.de/docs/en/guides/models/), [MAKI key budgets](https://maki.uni-mannheim.de/docs/en/guides/api-keys/#budget). Availability evidence is in evaluation/comparison/availability.json.
