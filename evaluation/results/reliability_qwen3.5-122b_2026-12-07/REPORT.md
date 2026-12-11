# Mapping reliability: Qwen pilot

Run date: 7 December 2026. Model: `qwen3.5-122b` through the existing MAKI wrapper.
Configuration: `evaluation/configs/mapping.toml`, temperature 0. Six synthetic
cases and one verified real Loop 1 ontology, three independent trials each.
Every trial made one completion request; no retry, repair call or output editing.
Expected mappings were fixed before the experiment and never entered the prompt.
All 21 requests returned a response with finish reason `stop` (66,073 total tokens).

| Case | Trials | JSON contract valid | URI valid | Mapping F1 per trial | Decision accuracy per trial | Valid decisions identical across repeats |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Identity | 3 | 3/3 | 3/3 | 1.00 | 1.00 | Yes |
| Different names | 3 | 3/3 | 3/3 | 1.00 | 1.00 | Yes |
| Different namespaces | 3 | 3/3 | 3/3 | 1.00 | 1.00 | Yes |
| Inverse properties | 3 | 3/3 | 3/3 | 1.00 | 1.00 | Yes |
| Unmapped properties | 3 | 0/3 | 3/3 | 0.00 | 0.00 | No valid mapping |
| Ambiguous property | 3 | 3/3 | 3/3 | 1.00 | 0.75 | Yes, including a consistently incorrect status |
| Real free-naming Easy | 3 | 3/3 | 3/3 | 1.00 | 1.00 | Yes |

All raw responses are syntactically valid JSON. The JSON **contract** validity
rate is 18/21 = **85.71%**; URI validity is 21/21 = **100%**. Full generator
validation also passes 18/21. These are separate properties of the output.

Micro mapping precision = 99/99 = **100%**, recall = 99/108 = **91.67%**,
F1 = **95.65%**. Macro precision/recall/F1 are each **85.71%**. For this first
implementation, structurally invalid responses are empty predictions, with zero
per-trial semantic scores. Well-formed wrong/unknown-URI assertions would count
as false positives. High micro precision therefore does not imply overall
reliability. Mean per-trial decision accuracy, including abstentions, is **82.14%**.
High Micro F1 does not guarantee a valid `mapping.json` for every case.

## Observed failures

The unmapped-property case failed the output contract in all three trials:
the weight-based `capacity` was marked `unmapped` but retained a non-null target
URI. Trials 1 and 2 also omitted `direction` on the mapped `storedOn` property.
The validator rejected these outputs; no `mapping.json` was saved for them.
Their raw text and assessments remain available. Although the reasons recognized
the semantic mismatch, usable-output scoring gives these trials zero credit.

In all ambiguous-case trials, the model marked `sizeCategory` as `unmapped`
instead of the expected `uncertain`. Both abstain from a correspondence, so
positive mapping F1 alone cannot expose this error. The uncertainty accuracy
is **0/3**, and decision accuracy is **3/4**. Stable outputs can still be wrong.

The real-case output correctly maps three classes and three properties, including
`hasTopic -> bookTopic`. An example is
[`real_free_easy/run_001/mapping.json`](real_free_easy/run_001/mapping.json).

## Next steps

Improve the handling of `unmapped` / `uncertain` decisions and their required null
target/direction fields. Ensure every mapped property includes `direction`; keep
the current failures as the baseline for any future comparison.

## Interpretation and reproducibility

The generator, validation and reporting paths work; this Qwen configuration is
not established as sufficiently reliable for unattended use. This small, curated
development suite is not a held-out benchmark or a comparison of model families.
No CQA or RDF answer evaluation is included. The report retains the failures
rather than selecting a favorable run or changing expectations after seeing outputs.

`reliability.csv` contains all attempts; `summary.csv` contains per-case and pooled
metrics. `run.json` records configuration, input/expectation hashes and token use.
Each trial preserves exact messages, raw response, statistics and assessment.
Assessments were reanalyzed offline to make URI membership independent of JSON
contract constraints and add macro averages; `run.json` records this explicitly.
No API call or raw/expected-output change was made during that reanalysis.

To reproduce with current scoring, set `MAKI_API_KEY` and run from the repo root:

```bash
python -m evaluation.reliability --config evaluation/configs/mapping.toml \
  --repeats 3 --output /tmp/mapping-reliability-new
```

Backend results can vary even at temperature 0. Use a fresh directory, retain all
trials, and compare the reported decisions rather than expecting identical prose.
