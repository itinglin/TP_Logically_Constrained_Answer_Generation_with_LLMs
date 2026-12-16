# Held-out mapping-first evaluation

Source data: `c559361384dbfa2a2a29b1d35777999518e16992`. Analyzed 3000 saved problem-runs in 99 physical run folders from 4 answering models, using 50 held-out problems. There are 5083 generated answer events; final selections are not additional generations. PV1/PV2a/PV3b are correlated wordings of the same problems. No paid calls or generation reruns.

## Protocol and coverage

One assignment score: independently mapped placements plus original trusted problem facts, checked by the unchanged Gold SHACL. UNSOLVABLE uses the exact solver. As and Au are solvable/unsolvable accuracy; H is their harmonic mean. Pending mapping/tool failures stay unknown. Complete H requires every case to be checked and both solvability groups.

J mapping-first and the Gold-SHACL-in-loop upper bound are separate conditions. The raw shape_gate field says gold for both in these files; the report instead uses explicit bundle bindings, check and prompt_ontology to distinguish them. Original metadata is preserved. The J status files' published verification is recorded; it is not silently relabelled as self-gate success or proof of Gold equivalence.

The held-out CSV contains 20 Hard and 10 Harder instances, balanced within each tier. All use the Hard rule set; problem_tier comes from the CSV, independently of the saved difficulty=Hard field. Earlier method-selection-panel results and their old strict scores are not pooled with this new experiment.

## Independent Call C

Call B's MAPPING is used only inside the generation loop. Gold parsing does not trust that declaration. The J bundles use saved independent namespace/terms Call C outputs from qwen3.5-122b, matched to their final logged responses. They are adapted to full-URI correspondences and checked in the consumed placement/profile scope. Call A's mapping.json is never an automatic evaluation input. Raw files and original responses are unchanged.

These legacy calls use loop_pipeline/answer_loop/mapping_call.py, not call_c_v2. Their logs do not record actual temperature, token limit or original ontology input hashes. Temperature is unknown; the wrapper's default is not asserted as the actual setting. The manifest supplies an explicit post-hoc snapshot binding, not retroactive original request provenance. This limitation also applies to the semantic correctness of the mapping. Gold upper-bound cases use reference identity, with no Call C request. Resolved mapping records: 4; pending final outcomes: 0.

## Answer quality

| Condition | Model | Variant | Checked / attempts | As (n) | Au (n) | H complete |
|---|---|---|---:|---:|---:|---:|
| J_mapping_first | maki-chat | A | 150/150 | 94.7% (75) | 100.0% (75) | 97.3% |
| J_mapping_first | maki-chat | C | 150/150 | 93.3% (75) | 100.0% (75) | 96.6% |
| J_mapping_first | maki-chat | C+R | 150/150 | 90.7% (75) | 100.0% (75) | 95.1% |
| J_mapping_first | qwen3.8-27b | A | 150/150 | 92.0% (75) | 100.0% (75) | 95.8% |
| J_mapping_first | qwen3.8-27b | C | 150/150 | 93.3% (75) | 100.0% (75) | 96.6% |
| J_mapping_first | qwen3.8-27b | C+R | 150/150 | 94.7% (75) | 100.0% (75) | 97.3% |
| J_mapping_first | qwen3.8-27b-short | A | 150/150 | 93.3% (75) | 100.0% (75) | 96.6% |
| J_mapping_first | qwen3.8-27b-short | C | 150/150 | 94.7% (75) | 98.7% (75) | 96.6% |
| J_mapping_first | qwen3.8-27b-short | C+R | 150/150 | 94.7% (75) | 100.0% (75) | 97.3% |
| J_mapping_first | qwen3.8-27b-thinking | A | 150/150 | 98.7% (75) | 100.0% (75) | 99.3% |
| J_mapping_first | qwen3.8-27b-thinking | C | 150/150 | 100.0% (75) | 100.0% (75) | 100.0% |
| J_mapping_first | qwen3.8-27b-thinking | C+R | 150/150 | 98.7% (75) | 100.0% (75) | 99.3% |
| gold_upper_bound | maki-chat | B | 300/300 | 88.0% (150) | 98.7% (150) | 93.0% |
| gold_upper_bound | qwen3.8-27b | B | 300/300 | 92.0% (150) | 96.7% (150) | 94.3% |
| gold_upper_bound | qwen3.8-27b-short | B | 300/300 | 94.0% (150) | 98.0% (150) | 96.0% |
| gold_upper_bound | qwen3.8-27b-thinking | B | 300/300 | 99.3% (150) | 100.0% (150) | 99.7% |

Per-wording and Hard/Harder scores, denominators and coverage are in answer_summary.csv and answer_summary_all_wordings.csv. The upper bound is not pooled into J performance. The Gold arm uses a fixed reference ontology and full-graph output; J uses its own ontology and placements-only output. Their H difference does not isolate validator quality and the Gold arm is not a mathematical upper bound on the different J task contract.

## Matched A/C and C/C+R comparisons

Same answering model, original J bundle, problem, wording, temperature, round limit and feedback mode. Positive delta favours the right arm. This is descriptive evidence from one problem panel, not a randomized causal effect or 90 independent problems.

| Model | Left | Right | Both checked / pairs | Left H | Right H | H change | Left-only correct | Right-only correct |
|---|---|---|---:|---:|---:|---:|---:|---:|
| maki-chat | A | C | 150/150 | 97.3% | 96.6% | -0.7 pp | 5 | 4 |
| qwen3.8-27b | A | C | 150/150 | 95.8% | 96.6% | +0.7 pp | 2 | 3 |
| qwen3.8-27b-short | A | C | 150/150 | 96.6% | 96.6% | +0.1 pp | 4 | 4 |
| qwen3.8-27b-thinking | A | C | 150/150 | 99.3% | 100.0% | +0.7 pp | 0 | 1 |
| maki-chat | C | C+R | 150/150 | 96.6% | 95.1% | -1.4 pp | 6 | 4 |
| qwen3.8-27b | C | C+R | 150/150 | 96.6% | 97.3% | +0.7 pp | 4 | 5 |
| qwen3.8-27b-short | C | C+R | 150/150 | 96.6% | 97.3% | +0.6 pp | 3 | 4 |
| qwen3.8-27b-thinking | C | C+R | 150/150 | 100.0% | 99.3% | -0.7 pp | 1 | 0 |

## Whole-loop versus SHACL-only agreement

Whole-loop rejection includes mapping/parse/input failures. SHACL-only rows require that the saved validation actually reached SHACL. A mapping failure is not labelled a SHACL false alarm. UNSOLVABLE receives no invented SHACL verdict. False alarms divide by checked Gold-valid RDF answers; false accepts divide by checked Gold-invalid RDF answers.

| Condition | Model | Variant | Scope | False alarms / valid | False accepts / invalid | Uncheckable |
|---|---|---|---|---:|---:|---:|
| J_mapping_first | maki-chat | A | whole_loop | 0/71 | 0/0 | 79 |
| J_mapping_first | maki-chat | A | shacl_stage_only | 0/71 | 0/0 | 79 |
| J_mapping_first | maki-chat | C | whole_loop | 1/70 | 0/0 | 80 |
| J_mapping_first | maki-chat | C | shacl_stage_only | 0/69 | 0/0 | 81 |
| J_mapping_first | maki-chat | C+R | whole_loop | 0/68 | 0/0 | 82 |
| J_mapping_first | maki-chat | C+R | shacl_stage_only | 0/68 | 0/0 | 82 |
| J_mapping_first | qwen3.8-27b | A | whole_loop | 0/69 | 0/1 | 80 |
| J_mapping_first | qwen3.8-27b | A | shacl_stage_only | 0/69 | 0/1 | 80 |
| J_mapping_first | qwen3.8-27b | C | whole_loop | 0/70 | 0/0 | 80 |
| J_mapping_first | qwen3.8-27b | C | shacl_stage_only | 0/70 | 0/0 | 80 |
| J_mapping_first | qwen3.8-27b | C+R | whole_loop | 0/71 | 0/0 | 79 |
| J_mapping_first | qwen3.8-27b | C+R | shacl_stage_only | 0/71 | 0/0 | 79 |
| J_mapping_first | qwen3.8-27b-short | A | whole_loop | 0/70 | 0/0 | 80 |
| J_mapping_first | qwen3.8-27b-short | A | shacl_stage_only | 0/70 | 0/0 | 80 |
| J_mapping_first | qwen3.8-27b-short | C | whole_loop | 0/71 | 0/1 | 78 |
| J_mapping_first | qwen3.8-27b-short | C | shacl_stage_only | 0/71 | 0/1 | 78 |
| J_mapping_first | qwen3.8-27b-short | C+R | whole_loop | 0/71 | 0/0 | 79 |
| J_mapping_first | qwen3.8-27b-short | C+R | shacl_stage_only | 0/71 | 0/0 | 79 |
| J_mapping_first | qwen3.8-27b-thinking | A | whole_loop | 0/74 | 0/0 | 76 |
| J_mapping_first | qwen3.8-27b-thinking | A | shacl_stage_only | 0/74 | 0/0 | 76 |
| J_mapping_first | qwen3.8-27b-thinking | C | whole_loop | 0/75 | 0/0 | 75 |
| J_mapping_first | qwen3.8-27b-thinking | C | shacl_stage_only | 0/75 | 0/0 | 75 |
| J_mapping_first | qwen3.8-27b-thinking | C+R | whole_loop | 0/74 | 0/0 | 76 |
| J_mapping_first | qwen3.8-27b-thinking | C+R | shacl_stage_only | 0/74 | 0/0 | 76 |
| gold_upper_bound | maki-chat | B | whole_loop | 0/132 | 0/7 | 161 |
| gold_upper_bound | maki-chat | B | shacl_stage_only | 0/132 | 0/7 | 161 |
| gold_upper_bound | qwen3.8-27b | B | whole_loop | 0/138 | 0/10 | 152 |
| gold_upper_bound | qwen3.8-27b | B | shacl_stage_only | 0/138 | 0/10 | 152 |
| gold_upper_bound | qwen3.8-27b-short | B | whole_loop | 0/141 | 0/7 | 152 |
| gold_upper_bound | qwen3.8-27b-short | B | shacl_stage_only | 0/141 | 0/7 | 152 |
| gold_upper_bound | qwen3.8-27b-thinking | B | whole_loop | 0/149 | 0/0 | 151 |
| gold_upper_bound | qwen3.8-27b-thinking | B | shacl_stage_only | 0/149 | 0/0 | 151 |

A zero denominator means an unavailable rate. Even correct fact construction and a correct mapping do not guarantee SHACL completeness; omitted or incorrect rule constraints can still allow false accepts. The J final RDF answers here are all Gold-valid, so their final false-accept rate is unavailable, not 0%. Any zero observed count is sample-specific.

Generated-round SHACL comparisons below exclude duplicate final selections, revision-only replies, UNSOLVABLE and rounds that did not reach SHACL or could not be independently checked.

| Condition | Model | Variant | False alarms / valid | False accepts / invalid | Uncheckable generated rounds |
|---|---|---|---:|---:|---:|
| J_mapping_first | maki-chat | A | 0/71 | 0/14 | 170 |
| J_mapping_first | maki-chat | C | 0/69 | 0/28 | 187 |
| J_mapping_first | maki-chat | C+R | 0/68 | 0/6 | 185 |
| J_mapping_first | qwen3.8-27b | A | 0/69 | 0/23 | 176 |
| J_mapping_first | qwen3.8-27b | C | 0/70 | 0/29 | 173 |
| J_mapping_first | qwen3.8-27b | C+R | 0/71 | 0/8 | 168 |
| J_mapping_first | qwen3.8-27b-short | A | 0/70 | 0/3 | 167 |
| J_mapping_first | qwen3.8-27b-short | C | 0/71 | 0/14 | 167 |
| J_mapping_first | qwen3.8-27b-short | C+R | 0/71 | 0/5 | 170 |
| J_mapping_first | qwen3.8-27b-thinking | A | 0/74 | 0/0 | 155 |
| J_mapping_first | qwen3.8-27b-thinking | C | 0/75 | 0/2 | 151 |
| J_mapping_first | qwen3.8-27b-thinking | C+R | 0/74 | 0/1 | 153 |
| gold_upper_bound | maki-chat | B | 8/140 | 0/58 | 341 |
| gold_upper_bound | qwen3.8-27b | B | 8/146 | 0/82 | 322 |
| gold_upper_bound | qwen3.8-27b-short | B | 8/149 | 0/66 | 316 |
| gold_upper_bound | qwen3.8-27b-thinking | B | 0/149 | 0/3 | 303 |

## Failures, revisions and limits

Final statuses: {'gold_pass': 1414, 'gold_violations': 26, 'unsolvable_correct': 1489, 'unsolvable_incorrect': 71}. Parse and identity failures remain unsuccessful answers, not numbered RDF rule violations. Mapping/tool failures remain explicit unknowns. Rule 8 is a solver-backed decision analysis, separate from Rule 2-7 RDF violation rankings. No missing rule IDs are guessed.

choice_results.csv, complete_request_ledger.csv and revision_results.csv retain operational request judgements and author outcomes. Those are not automatically diagnoses of SHACL defects: graph construction can depend on Call B mapping. Missing candidate/shape evidence remains uncheckable. Accepted revision does not prove a repair; independent matching before/after tests are required. answer_correction.csv keeps overall and feedback-eligible answer correction separate. Future protocol variants must remain distinct.

## Evidence

See heldout_scorecard.csv, heldout_paired_comparisons.csv, heldout_agreement.csv, validation_stage_summary.csv, cost_summary.csv, rule_violation_summary.csv and case_metrics.csv. The connected output preserves every reply/final selection, raw RDF, placements, trusted Gold graphs, parse/identity failures and mapping provenance. The source experiments are unchanged. No strict restated-fact score or CQA score is added.
