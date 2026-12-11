# Connected mapping and Gold evaluation pipeline

Analyzed 300 saved problem-runs across 3 models. New Call C requests: 3. Loop 1/2 were not rerun by saved-data evaluation. Original results are unchanged; all outputs are separate derived files.

## End-to-end path

Exact answer-origin bundle -> cached or single-call mapping -> existing parser -> RDFLib/SPARQL CONSTRUCT -> trusted problem facts and Rule 9 hierarchy -> existing Gold SHACL. UNSOLVABLE uses the original exact solver through ProblemCase.load.

## Final-answer coverage

| Status | Count |
|---|---:|
| anonymous_identity_mapping_pending | 49 |
| gold_pass | 56 |
| identity_failure | 1 |
| mapping_generation_failed | 39 |
| unsolvable_correct | 149 |
| unsolvable_incorrect | 6 |

## Mapping audit

| Bundle | Raw full mapping valid | Selected origin | Placement reviewed |
|---|---|---|---|
| Shape synthesis loop/Loop1_output_self/maki-chat/free/Hard/2026-12-09_2339_owl_free_1209_int_r1 | False | mapping_generation_failed | False |
| Shape synthesis loop/Loop1_output_self/qwen3.8-27b-thinking/free/Hard/2026-12-09_2339_owl_free_1209_int_r1 | True | llm_validated | False |
| Shape synthesis loop/Loop1_output_self/qwen3.8-27b/free/Hard/2026-12-09_2339_owl_free_1209_int_r1 | True | llm_validated | False |

## Results by experimental condition

S/U use checked solvable/unsolvable finals. H = 2SU/(S+U). Pending mappings are not silently scored as wrong answers. Parse/identity/missing-answer failures are unsuccessful responses, not ordinary Gold RDF rule violations. Read coverage alongside success.

| Dataset | Model | Variant | Attempts | Checked | S | U | H | RDF Gold checked |
|---|---|---|---:|---:|---:|---:|---:|---:|
| results_owl_int_free | maki-chat | C | 20 | 10 | not checked | 100.00% | not checked | 0 |
| results_owl_int_free | maki-chat | C | 20 | 10 | 0.00% | 100.00% | 0.00% | 0 |
| results_owl_int_free | maki-chat | C | 20 | 11 | 0.00% | 100.00% | 0.00% | 0 |
| results_owl_int_free | maki-chat | C+R | 20 | 10 | not checked | 100.00% | not checked | 0 |
| results_owl_int_free | maki-chat | C+R | 20 | 11 | 0.00% | 100.00% | 0.00% | 0 |
| results_owl_int_free | maki-chat | C+R | 20 | 10 | not checked | 100.00% | not checked | 0 |
| results_owl_int_free | qwen3.8-27b-thinking | C | 20 | 20 | 100.00% | 100.00% | 100.00% | 10 |
| results_owl_int_free | qwen3.8-27b-thinking | C | 20 | 10 | not checked | 100.00% | not checked | 0 |
| results_owl_int_free | qwen3.8-27b-thinking | C | 20 | 20 | 90.00% | 100.00% | 94.74% | 9 |
| results_owl_int_free | qwen3.8-27b-thinking | C+R | 20 | 20 | 100.00% | 100.00% | 100.00% | 10 |
| results_owl_int_free | qwen3.8-27b-thinking | C+R | 20 | 10 | not checked | 100.00% | not checked | 0 |
| results_owl_int_free | qwen3.8-27b-thinking | C+R | 20 | 20 | 100.00% | 100.00% | 100.00% | 10 |
| results_owl_int_stress_free | qwen3.8-27b | C+R | 20 | 20 | 90.00% | 100.00% | 94.74% | 9 |
| results_owl_int_stress_free | qwen3.8-27b | C+R | 20 | 10 | not checked | 100.00% | not checked | 0 |
| results_owl_int_stress_free | qwen3.8-27b | C+R | 20 | 20 | 80.00% | 100.00% | 88.89% | 8 |

## C+R records

Recorded choices: {'uncheckable': 52, 'right_no_request': 33, 'unneeded_request': 5}. All revision requests: {'rejected': 20, 'revised': 18, 'keep': 44}. Uncheckable requests/choices remain in the output, including requests without an associated RDF answer. The comparison is operational loop verdict versus trusted-decision Gold, not proof of an isolated SHACL defect. A trigger verdict becoming aligned does not establish held-out repair quality or a causal benefit.

## Version selection and mapping limits

A reply's RDF uses the bundle available before a same-reply revision. Its generated validation can use the accepted new bundle. Final answer selection follows the existing RevisionChecker's last-answer semantics. Answer-origin and validation bundles are saved separately. A renamed revision never silently reuses an initial mapping. The cache key includes ontology, SHACL, reference, prompt and requested LLM settings.

Only the placement correspondence is used for assignment scoring. Parent-topic and generic Size alignment issues do not rewrite trusted facts. Full ontology/shape equivalence is not certified. Generated mappings without a scoped review are explicitly marked unreviewed: their Gold scores remain conditional on mapping correctness.

## Scope and outputs

Verified fixed naming, verified free naming and unverified stress results remain separate by dataset/condition. Repeated runs are retained; the current snapshot is Hard/pv1 with 20 underlying problems. Model comparisons also differ in the generated shapes and are descriptive. Anonymous-book identity mapping and the older call-B mapping condition are explicitly pending/unsupported rather than guessed.

per_answer_results.csv includes replies and final selections; use per_final_results.csv for final metrics. gold_details.jsonl preserves reports/failures. summary.csv, choice_results.csv, revision_results.csv and mapping_registry.json preserve denominators, decisions and exact cache provenance. answers/ contains placements.ttl and complete gold_data.ttl for checked RDF. Missing mappings do not produce a Gold pass/fail.

This connects assignment scoring and operational request grading. It does not implement full-answer consistency diagnostics, held-out SHACL repair tests, CQA, or a full Q1-Q5 study.
