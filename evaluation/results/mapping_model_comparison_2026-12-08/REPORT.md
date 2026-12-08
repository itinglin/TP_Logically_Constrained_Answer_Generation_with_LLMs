# Mapping Model Comparison

Status: **completed**. New completion calls executed: 42.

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
| llama-3.3-70b | completed | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 61,509 | 188.45 |
| gemma4-26b | completed | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 69,469 | 34.79 |

| Model | Unmapped correct / expected | Uncertain correct / expected | Inverse correct / expected | Inverse F1 |
|---|---:|---:|---:|---:|
| qwen3.5-122b | 0/6 | 0/3 | 6/6 | 100.00% |
| llama-3.3-70b | 0/6 | 0/3 | 0/6 | 0.00% |
| gemma4-26b | 0/6 | 0/3 | 0/6 | 0.00% |

## Interpretation and selection

- qwen3.5-122b: usable mapping validity 85.71%; unmapped accuracy 0.00%, uncertain accuracy 0.00%, inverse recall 100.00%. These are observations, not a superiority claim.
- llama-3.3-70b: usable mapping validity 0.00%; unmapped accuracy 0.00%, uncertain accuracy 0.00%, inverse recall 0.00%. These are observations, not a superiority claim.
- gemma4-26b: usable mapping validity 0.00%; unmapped accuracy 0.00%, uncertain accuracy 0.00%, inverse recall 0.00%. These are observations, not a superiority claim.

High Micro F1 does not guarantee a valid mapping.json for every case. Before looking at new results, prioritize full mapping validity, then decision accuracy (including unmapped/uncertain), then Macro F1; inspect inverse errors, token use and runtime as additional tradeoffs. There is no model-selection conclusion while candidates remain pending. This is a small development comparison, not held-out evidence of a universal best model.

Token and LLM-time totals cover recorded responses only; unknown usage for transport failures is not assumed to be zero. New-run wall time is recorded separately in comparison_plan.json. Invalid outputs receive the original strict scoring; unmapped/uncertain status accuracy therefore gives no partial credit to a structurally invalid response. Inverse scores require exact source, target and inverse direction. All failures and raw responses are retained.

## Observed failure patterns and provisional choice

All 42 new requests returned responses with `finish_reason="stop"`. Llama used
61,509 tokens and 188.45 seconds of recorded LLM time; Gemma used 69,469 tokens
and 34.79 seconds. The new requests used **130,978 tokens** in total. These are
measured usage/latency values, not monetary charges or general speed benchmarks.

Every Llama reply (21/21) and every Gemma reply (21/21) begins with a Markdown
` ```json ` fence and ends with a closing fence. The frozen parser expects a bare
JSON object and rejects these replies at the first character. No fences were
stripped and no scores were repaired. Thus their zero URI validity means the URI
fields could not be inspected under this protocol; it does not demonstrate that
the URI strings inside the fenced text are nonexistent. Their zero semantic
scores reflect whole-response rejection, not a separately measured inability to
recognize ontology correspondences.

Qwen's known weaknesses remain: all three unmapped-case replies violate the
output contract, and all three ambiguous-case replies use `unmapped` instead of
`uncertain`. Its six expected inverse correspondences are correct. New candidates
provide no accepted mappings in this strict comparison, so inverse and abstention
scores cannot isolate their semantic strengths from the format failures.

Under the predeclared priorities and this unchanged strict integration, Qwen is
the provisional choice: 18/21 valid mappings versus 0/21 for each new candidate.
It is still insufficiently reliable for unattended use. This result is limited
to the frozen prompt/parser; changing format handling would be a separate
protocol comparison applied consistently to all models, not a correction of
these reported scores. No model is established as universally best.

Sources: [MAKI models](https://maki.uni-mannheim.de/docs/en/guides/models/), [MAKI key budgets](https://maki.uni-mannheim.de/docs/en/guides/api-keys/#budget). Availability evidence is in evaluation/comparison/availability.json.
