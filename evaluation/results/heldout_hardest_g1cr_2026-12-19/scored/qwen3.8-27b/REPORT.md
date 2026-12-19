# Connected mapping and Gold evaluation pipeline

Analyzed 78 saved problem-runs across 1 models. New Call C requests: 0. Loop 1/2 were not rerun by saved-data evaluation. Original results are unchanged; all outputs are separate derived files.

## End-to-end path

Exact answer-origin bundle -> cached or single-call mapping -> existing parser -> RDFLib/SPARQL CONSTRUCT -> trusted problem facts and Rule 9 hierarchy -> existing Gold SHACL. UNSOLVABLE uses the original exact solver through ProblemCase.load.

## Final-answer coverage

| Status | Count |
|---|---:|
| gold_pass | 25 |
| gold_violations | 2 |
| unsolvable_correct | 39 |
| unsolvable_incorrect | 12 |

## Mapping audit

| Bundle | Raw full mapping valid | Selected origin | Placement reviewed |
|---|---|---|---|
| Shape synthesis loop/Loop1_output_G1/qwen3.8-27b/free/Hard/2026-12-17_2203_G1_syntax_qwen3.8-27b_r1 | True | legacy_call_c_logged | False |
| loop_pipeline/results_g1cr_hardest/qwen3.8-27b/2026-12-19_144451_revision_shacl_fegva5i7/ho_068_pv3b/revisions/rev1 | None | ontology_equivalent_scoring_reuse | False |
| loop_pipeline/results_g1cr_hardest/qwen3.8-27b/2026-12-19_144451_revision_shacl_fegva5i7/ho_075_pv3b/revisions/rev1 | None | ontology_equivalent_scoring_reuse | False |
| loop_pipeline/results_g1cr_hardest/qwen3.8-27b/2026-12-19_144451_revision_shacl_fegva5i7/ho_075_pv3b/revisions/rev2 | None | ontology_equivalent_scoring_reuse | False |
| loop_pipeline/results_g1cr_hardest/qwen3.8-27b/2026-12-19_144451_revision_shacl_fegva5i7/ho_091_pv3b/revisions/rev2 | None | ontology_equivalent_scoring_reuse | False |
| loop_pipeline/results_g1cr_hardest/qwen3.8-27b/2026-12-19_144452_revision_shacl_50kxsbmw/ho_090_pv1/revisions/rev1 | None | ontology_equivalent_scoring_reuse | False |
| loop_pipeline/results_g1cr_hardest/qwen3.8-27b/2026-12-19_144452_revision_shacl_50kxsbmw/ho_091_pv1/revisions/rev1 | None | ontology_equivalent_scoring_reuse | False |

## Results by experimental condition

S/U use checked solvable/unsolvable finals. H = 2SU/(S+U). Pending mappings are not silently scored as wrong answers. Parse/identity/missing-answer failures are unsuccessful responses, not ordinary Gold RDF rule violations. Read coverage alongside success.

| Dataset | Model | Variant | Wording | Shape run | Attempts | Checked | S | U | H (checked) | RDF Gold checked |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| results_g1cr_hardest | qwen3.8-27b | C+R | pv1 | 2026-12-17_2203_G1_syntax_qwen3.8-27b_r1 | 26 | 26 | 61.54% | 100.00% | 76.19% | 8 |
| results_g1cr_hardest | qwen3.8-27b | C+R | pv2a | 2026-12-17_2203_G1_syntax_qwen3.8-27b_r1 | 26 | 26 | 76.92% | 100.00% | 86.96% | 10 |
| results_g1cr_hardest | qwen3.8-27b | C+R | pv3b | 2026-12-17_2203_G1_syntax_qwen3.8-27b_r1 | 26 | 26 | 53.85% | 100.00% | 70.00% | 9 |

## C+R records

Recorded choices: {'missed_request': 27, 'right_no_request': 26, 'unneeded_request': 9, 'right_request': 34, 'uncheckable': 5}. All revision requests: {'revised': 32, 'keep': 13, 'ignored': 5}. Uncheckable requests/choices remain in the output, including requests without an associated RDF answer. The comparison is operational loop verdict versus trusted-decision Gold, not proof of an isolated SHACL defect. A trigger verdict becoming aligned does not establish held-out repair quality or a causal benefit.

## Version selection and mapping limits

A reply's RDF uses the bundle available before a same-reply revision. Its generated validation can use the accepted new bundle. Final answer selection follows the existing RevisionChecker's last-answer semantics. Answer-origin and validation bundles are saved separately. A renamed revision never silently reuses an initial mapping. The cache key includes ontology, SHACL, reference, prompt and requested LLM settings.

Only the placement correspondence is used for assignment scoring. Parent-topic and generic Size alignment issues do not rewrite trusted facts. Full ontology/shape equivalence is not certified. Generated mappings without a scoped review are explicitly marked unreviewed: their Gold scores remain conditional on mapping correctness.

## Scope and outputs

Verified fixed naming, verified free naming and unverified stress results remain separate by dataset/condition. Repeated runs are retained. Difficulties: Hard; wordings: pv1, pv2a, pv3b; underlying problems: 26. Model comparisons also differ in the generated shapes and are descriptive. PV2c uses the existing anonymous-book profile/count matcher. Missing correspondences remain pending. Both own-vocabulary and call-B mapping-first answers are interpreted through independent Call C artifacts; the answer's own mapping is not used for Gold scoring.

per_answer_results.csv includes replies and final selections; use per_final_results.csv for final metrics. gold_details.jsonl preserves reports/failures. summary.csv, choice_results.csv, revision_results.csv and mapping_registry.json preserve denominators, decisions and exact cache provenance. answers/ contains placements.ttl and complete gold_data.ttl for checked RDF. Missing mappings do not produce a Gold pass/fail.

This connects assignment scoring and operational request grading. It does not implement CQA or establish full ontology equivalence.
