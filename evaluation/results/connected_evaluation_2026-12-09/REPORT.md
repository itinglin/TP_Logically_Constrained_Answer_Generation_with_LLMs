# Connected mapping and Gold evaluation pipeline

Analyzed 220 saved problem-runs across 4 models. New Call C requests: 0. Loop 1/2 were not rerun by saved-data evaluation. Original results are unchanged; all outputs are separate derived files.

## End-to-end path

Exact answer-origin bundle -> cached or single-call mapping -> existing parser -> RDFLib/SPARQL CONSTRUCT -> trusted problem facts and Rule 9 hierarchy -> existing Gold SHACL. UNSOLVABLE uses the original exact solver through ProblemCase.load.

## Final-answer coverage

| Status | Count |
|---|---:|
| gold_pass | 94 |
| gold_violations | 4 |
| identity_failure | 2 |
| parse_failure | 1 |
| unsolvable_correct | 109 |
| unsolvable_incorrect | 10 |

## Mapping audit

| Bundle | Raw full mapping valid | Selected origin | Placement reviewed |
|---|---|---|---|
| Shape synthesis loop/Loop1_output_self/qwen3.8-27b-thinking/free/Hard/2026-12-07_2350_selffree_thinking_r1 | True | llm_validated | True |
| Shape synthesis loop/Loop1_output_self/maki-chat/free/Hard/2026-12-07_2350_selffree_maki_r1 | True | llm_validated | True |
| Shape synthesis loop/Loop1_output_self/qwen3.8-27b/free/Hard/2026-12-07_2349_selffree_27b_r1 | False | reviewed_override | True |
| Shape synthesis loop/Loop1_output_self/qwen3.8-27b-short/free/Hard/2026-12-07_2349_selffree_short_r1 | True | llm_validated | True |

One selected mapping is a separate reviewed override of a rejected full LLM response. It removes an unsupported bookSize object/datatype equivalence; the LLM-proposed storedOn correspondence is unchanged. The original response and failed assessment are retained alongside review_adjustments.json. Affected assignment scores use this reviewed artifact and are not an unaided automatic-mapping success.

The separate mapping-generation run made 2 requests; 1 raw full response passed. The final validation run reused the cache. See mapping_generation_run.json for measured tokens/runtime and preserved failures.

## Results by experimental condition

S/U use checked solvable/unsolvable finals. H = 2SU/(S+U). Pending mappings are not silently scored as wrong answers. Parse/identity/missing-answer failures are unsuccessful responses, not ordinary Gold RDF rule violations. Read coverage alongside success.

| Dataset | Model | Variant | Attempts | Checked | S | U | H | RDF Gold checked |
|---|---|---|---:|---:|---:|---:|---:|---:|
| results_self | qwen3.8-27b | C+R | 20 | 20 | 90.00% | 100.00% | 94.74% | 9 |
| results_self | qwen3.8-27b-short | C+R | 20 | 20 | 100.00% | 100.00% | 100.00% | 10 |
| results_self | qwen3.8-27b-thinking | C+R | 20 | 20 | 100.00% | 100.00% | 100.00% | 10 |
| results_self_free | qwen3.8-27b-thinking | C | 20 | 20 | 100.00% | 100.00% | 100.00% | 10 |
| results_self_free | qwen3.8-27b-thinking | C+R | 20 | 20 | 80.00% | 100.00% | 88.89% | 8 |
| results_stress_free | maki-chat | C | 20 | 20 | 70.00% | 100.00% | 82.35% | 8 |
| results_stress_free | maki-chat | C+R | 20 | 20 | 40.00% | 90.00% | 55.38% | 6 |
| results_stress_free | qwen3.8-27b | C | 20 | 20 | 80.00% | 100.00% | 88.89% | 9 |
| results_stress_free | qwen3.8-27b | C+R | 20 | 20 | 90.00% | 100.00% | 94.74% | 9 |
| results_stress_free | qwen3.8-27b-short | C | 20 | 20 | 90.00% | 100.00% | 94.74% | 9 |
| results_stress_free | qwen3.8-27b-short | C+R | 20 | 20 | 100.00% | 100.00% | 100.00% | 10 |

## C+R records

Recorded choices: {'right_no_request': 47, 'unneeded_request': 12, 'uncheckable': 6, 'missed_request': 10, 'right_request': 9}. All revision requests: {'revised': 16, 'keep': 67, 'rejected': 14}. Uncheckable requests/choices remain in the output, including requests without an associated RDF answer. The comparison is operational loop verdict versus trusted-decision Gold, not proof of an isolated SHACL defect. A trigger verdict becoming aligned does not establish held-out repair quality or a causal benefit.

## Version selection and mapping limits

A reply's RDF uses the bundle available before a same-reply revision. Its generated validation can use the accepted new bundle. Final answer selection follows the existing RevisionChecker's last-answer semantics. Answer-origin and validation bundles are saved separately. A renamed revision never silently reuses an initial mapping. The cache key includes ontology, SHACL, reference, prompt and requested LLM settings.

Only the placement correspondence is used for assignment scoring. Parent-topic and generic Size alignment issues do not rewrite trusted facts. Full ontology/shape equivalence is not certified. Generated mappings without a scoped review are explicitly marked unreviewed: their Gold scores remain conditional on mapping correctness.

## Scope and outputs

Verified fixed naming, verified free naming and unverified stress results remain separate by dataset/condition. Repeated runs are retained; the current snapshot is Hard/pv1 with 20 underlying problems. Model comparisons also differ in the generated shapes and are descriptive. Anonymous-book identity mapping and the older call-B mapping condition are explicitly pending/unsupported rather than guessed.

per_answer_results.csv includes replies and final selections; use per_final_results.csv for final metrics. gold_details.jsonl preserves reports/failures. summary.csv, choice_results.csv, revision_results.csv and mapping_registry.json preserve denominators, decisions and exact cache provenance. answers/ contains placements.ttl and complete gold_data.ttl for checked RDF. Missing mappings do not produce a Gold pass/fail.

This connects assignment scoring and operational request grading. It does not implement full-answer consistency diagnostics, held-out SHACL repair tests, CQA, or a full Q1-Q5 study.
