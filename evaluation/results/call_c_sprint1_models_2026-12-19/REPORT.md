# Selecting a Call C model from Sprint 1

19 December 2026 · 6 models × 7 ontology cases × 3 attempts · 126 new MAKI calls

**Keep `qwen3.5-122b` for Sprint 2.** It correctly converted all 21 test placements and used the fewest total tokens per fully correct mapping among the six models (4,123). The efficiency measure is a retrospective analysis. Keeping the same evaluator also preserves consistency across recorded runs.

**`qwen3.6-36b-thinking` ranked first under the original selection criteria.** It matched every expected decision in 21/21 trials versus 19/21 for the incumbent. The fastest model, `qwen3.8-27b-short`, converted placements correctly 21/21 but missed the inverse topic relation in all three repetitions. The best choice depends on what the evaluation needs.

## What we tested before and after deployment

| Date in December 2026 | Evidence | What it established |
|---|---|---|
| 7 | [Initial 122B pilot](../reliability_qwen3.5-122b_2026-12-07/REPORT.md) | 21 attempts on seven cases exposed errors on unmapped and ambiguous terms. |
| 8 | [Three-model comparison](../mapping_model_comparison_2026-12-08/REPORT.md) and [V2 pilot](../call_c_v2_eden_pilot_2026-12-08/REPORT.md) | 122B led under the initial strict parser. A [parser-only replay](../call_c_v2_offline_review_2026-12-08/REPORT.md) showed that formatting affected the comparison. The V2 pilot then checked two real Hard ontologies and two synthetic cases. |
| 9 | [First connected evaluation](../connected_evaluation_2026-12-09/REPORT.md) | The pipeline scored 220 saved problem runs. One of four mappings needed a reviewed adjustment outside the placement relation. |
| 19 | [Six-model V2 comparison](model_comparison.csv) | A new benchmark assessed whether to retain 122B. No historical trial was pooled with the 126 new calls. |

## Results

The [selection order](protocol.json) was fixed before generation. Compare placement accuracy first, then full validity, mean decision accuracy and Macro F1. The tables follow that order. Tokens cover 21 attempts per model. Time is mean elapsed seconds per call with one worker per model.

| Model | Placement /21 | Valid /21 | Exact /21 | Stable /7 | Input tokens | Output tokens | Total tokens | Mean s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen3.6-36b-thinking | 21 | 21 | 21 | 7 | 67,392 | 73,239 | 140,631 | 15.86 |
| qwen3.8-27b-short | 21 | 21 | 18 | 7 | 67,434 | 10,605 | 78,039 | 1.65 |
| qwen3.5-122b | 21 | 20 | 19 | 6 | 67,434 | 10,909 | 78,343 | 4.85 |
| qwen3.8-27b-thinking | 21 | 15 | 15 | 5 | 67,392 | 34,632 | 102,024 | 4.91 |
| gemma4-12b | 20 | 19 | 19 | 6 | 71,280 | 10,009 | 81,289 | 4.97 |
| qwen3.5-122b-thinking | 19 | 19 | 19 | 5 | 67,392 | 107,240 | 174,632 | 41.89 |

| Model | Structure | URI | Micro F1 | Macro F1 | Decision accuracy | Unmapped /6 | Uncertain /3 | Inverse /6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen3.6-36b-thinking | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 6 | 3 | 6 |
| qwen3.8-27b-short | 100.00% | 100.00% | 98.59% | 98.70% | 97.62% | 6 | 3 | 3 |
| qwen3.5-122b | 95.24% | 100.00% | 96.65% | 94.81% | 94.44% | 6 | 3 | 6 |
| qwen3.8-27b-thinking | 71.43% | 100.00% | 90.91% | 71.43% | 71.43% | 0 | 0 | 6 |
| gemma4-12b | 90.48% | 95.24% | 94.12% | 90.48% | 90.48% | 6 | 3 | 2 |
| qwen3.5-122b-thinking | 90.48% | 90.48% | 94.12% | 90.48% | 90.48% | 6 | 3 | 6 |

All 126 calls returned API responses. The service reported 408,324 input and 246,634 output tokens, **654,958 total**. There were no retries or manual repairs. No monetary cost was inferred from token counts.

## Token efficiency and sensitivity

On 20 December we added a secondary measure. Divide all input and output tokens for a model, including failures, by the number of fully correct mapping files. For 122B this gives 78,343 / 19 = **4,123 tokens per exact mapping**. This measures the token budget per successful output across the sample. It does not assume retries or convert tokens into money.

| Model | Tokens per exact mapping | Tokens per correct placement conversion |
|---|---:|---:|
| qwen3.5-122b | **4,123** | 3,731 |
| gemma4-12b | 4,278 | 4,064 |
| qwen3.8-27b-short | 4,336 | **3,716** |
| qwen3.6-36b-thinking | 6,697 | 6,697 |
| qwen3.8-27b-thinking | 6,802 | 4,858 |
| qwen3.5-122b-thinking | 9,191 | 9,191 |

We removed each ontology case in turn, including all three repetitions, and recalculated the ratios. **122B remained first for tokens per exact mapping in six of seven subsets.** When we removed the inverse case, 27B-Short ranked first. It also led on tokens per correct placement across all seven cases. These overlapping subsets show how the choice of cases affects the result. They provide no independent replication. [All ratios and exclusions](token_efficiency.csv).

## Why retain the existing evaluator?

The two models received nearly the same number of input tokens. The incumbent used 10,909 output tokens versus 73,239 for the 36B model. Across 21 calls it used 62,288 fewer total tokens and averaged 4.85 seconds per call versus 15.86. These figures apply to the V2 development comparison only. Token use was a practical consideration after the comparison and did not change the ranking.

The [held-out J evaluation](../../MAPPING_FIRST.md) used a separate legacy mapping format. An offline check of the four [logged mapping bindings](../../configs/bundle_manifest.json) confirmed that each saved 122B mapping matched its log, supported the required anonymous-book profile terms and converted a known book-to-shelf triple correctly. This checks the artifacts used for scoring. We did not rescore the held-out answers with the 36B model. A mapping can serve many answers, so the token difference applies per mapping call, not per Loop 2 answer.

## What failed

**115/126** outputs passed full validation. **123/126** converted the test placement correctly. Eight rejected files retained a usable placement. Three failures prevented conversion. No accepted placement projection produced a wrong triple in this sample.

- **qwen3.5-122b** marked `Rack` as uncertain twice. In [one response](qwen3.5-122b/different_names/run_002/llm_response.txt) it also kept a target for uncertain `maxBooks`, breaking the schema.
- **qwen3.8-27b-thinking** picked the expected [unmapped](qwen3.8-27b-thinking/unmapped_property/run_001/llm_response.txt) and [uncertain](qwen3.8-27b-thinking/ambiguous_mapping/run_001/llm_response.txt) labels but omitted the required `direction: null` in all six trials. Their strict scores are zero.
- **qwen3.8-27b-short** correctly reversed `contains` to `storedOn`, but [missed](qwen3.8-27b-short/inverse_property/run_001/mapping.json) the inverse from `isSubjectOf` to `bookTopic` every time.
- **gemma4-12b** added direction to class entries once. A [duplicate JSON key](gemma4-12b/inverse_property/run_003/llm_response.txt) blocked another placement.
- **qwen3.5-122b-thinking** exhausted the output budget on [real Easy](qwen3.5-122b-thinking/real_free_easy/run_002/stats.json) and [different namespaces](qwen3.5-122b-thinking/different_namespaces/run_003/stats.json). Both responses had empty content. All 19 complete responses matched expectations. These two failures are specific to the tested budget.

## How we chose the models

The [Sprint 1 report](../../../sprint1/report/sprint1_report_v3.tex) classified nine models as strong by overall BTSR. Call C gets a single attempt without feedback. We therefore took all four that solved over 85% of solvable problems on the first attempt, kept the [configured baseline](../../configs/mapping.toml), and added the strongest non-Qwen on that first-attempt measure. [MAKI listed all six](availability.json). Sprint 1 measured problem solving. We used it to select candidates and tested mapping separately.

| Candidate | Sprint 1 first attempt | Selection reason |
|---|---:|---|
| qwen3.5-122b-thinking | 95% | Above 85% |
| qwen3.6-36b-thinking | 88% | Above 85% |
| qwen3.8-27b-short | 88% | Above 85% |
| qwen3.8-27b-thinking | 86% | Above 85% |
| gemma4-12b | 81% | Best non-Qwen on this measure |
| qwen3.5-122b | 76% | Current Call C baseline |

## How to read the results

- **Placement** checks the [production projection](../../scoring_mapping.py) and [SPARQL CONSTRUCT](../../rdf_placements.py) on one known source triple per attempt. It must return exactly the expected book, `storedOn` and shelf. This tests placement conversion only. It does not evaluate answer correctness or run Gold SHACL.
- **Valid** requires the full V2 schema, all URIs, coverage and compatible property types. **Exact** also requires every class and property decision to match the expected mapping, including abstentions and direction. Reasons are ignored. **Stable** counts cases with three identical valid decision sets. A repeated mistake is stable.
- **Micro F1** pools mapped assertions. **Macro F1** averages F1 over all 21 trials. **Decision accuracy** averages the fraction of correct decisions per trial. A rejected file counts as an empty prediction and scores zero for that trial. Its placement can still pass independently. URI validity counts files with verifiable, in-vocabulary URIs over all received responses.
- All six models received the same [V2 prompt](../../prompts/call_c_v2.txt) and ontology inventories per case, without SHACL context. Temperature was 0, timeout 180 seconds and output cap 8,192 tokens for all models to fit the shortest listed context. This includes a fresh baseline. The [older comparison](../mapping_model_comparison_2026-12-08/REPORT.md) used a different prompt and cap. We kept it separate.

## Limits

The [seven cases](../../test_cases/cases.json) include six synthetic ontologies and one curated real Easy ontology. Three repeats measure consistency on the same inputs. Five cases already use the local name `storedOn`. Only two require a renamed or reversed placement relation. The V2 prompt gives examples closely matching the barcode, weight and size ambiguity cases. These are development checks. A stronger test would use unseen real ontologies with renamed properties, inverse directions, individuals and SHACL context, with mappings reviewed before testing.

## Reproduce

See [model totals](model_comparison.csv), [case results](by_case.csv), [all trials and errors](per_trial.csv), and [settings and input hashes](protocol.json). Each model directory contains the original messages, responses and token records. The assessment files use a repository-relative prompt path for portability.

From the repository root, install `requirements.txt` and replay the saved responses without API calls.

```bash
python -m evaluation.compare_call_c_v2 evaluation/results/call_c_sprint1_models_2026-12-19 score
python -m pytest -q tests/test_compare_call_c_v2.py
```

For a **new live experiment**, set `MAKI_API_KEY` in the environment and use a new output directory. The optional pilot is included in the 126 calls. The runner skips completed attempts, including failed validations.

```bash
python -m evaluation.compare_call_c_v2 new_call_c_run pilot
python -m evaluation.compare_call_c_v2 new_call_c_run run
python -m evaluation.compare_call_c_v2 new_call_c_run score
```
