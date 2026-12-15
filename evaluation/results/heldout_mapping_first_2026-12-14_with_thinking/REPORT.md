# Held-out mapping-first evaluation

Source data: `bfaac75cc8bea2c1dc2fab38ecb8a68fad53797c`. Analyzed 1170 saved problem-runs in 39 physical run folders from 4 answering models, using 30 held-out problems. There are 2015 generated answer events; final selections are not additional generations. PV1/PV2a/PV3b are correlated wordings of the same problems. No paid calls or generation reruns.

## Protocol and coverage

One assignment score: independently mapped placements plus original trusted problem facts, checked by the unchanged Gold SHACL. UNSOLVABLE uses the exact solver. As and Au are solvable/unsolvable accuracy; H is their harmonic mean. Pending mapping/tool failures stay unknown. Complete H requires every case to be checked and both solvability groups.

J mapping-first and the Gold-SHACL-in-loop upper bound are separate conditions. The raw shape_gate field says gold for both in these files; the report instead uses explicit bundle bindings, check and prompt_ontology to distinguish them. Original metadata is preserved. The J status files' published verification is recorded; it is not silently relabelled as self-gate success or proof of Gold equivalence.

The held-out CSV contains 20 Hard and 10 Harder instances, balanced within each tier. All use the Hard rule set; problem_tier comes from the CSV, independently of the saved difficulty=Hard field. Earlier method-selection-panel results and their old strict scores are not pooled with this new experiment.

## Independent Call C

Call B's MAPPING is used only inside the generation loop. Gold parsing does not trust that declaration. The J bundles use saved independent namespace/terms Call C outputs from qwen3.5-122b, matched to their final logged responses. They are adapted to full-URI correspondences and checked in the consumed placement/profile scope. Call A's mapping.json is never an automatic evaluation input. Raw files and original responses are unchanged.

These legacy calls use loop_pipeline/answer_loop/mapping_call.py, not call_c_v2. Their logs do not record actual temperature, token limit or original ontology input hashes. Temperature is unknown; the wrapper's default is not asserted as the actual setting. The manifest supplies an explicit post-hoc snapshot binding, not retroactive original request provenance. This limitation also applies to the semantic correctness of the mapping. Gold upper-bound cases use reference identity, with no Call C request. Resolved mapping records: 3; pending final outcomes: 0.

## Answer quality

| Condition | Model | Variant | Checked / attempts | As (n) | Au (n) | H complete |
|---|---|---|---:|---:|---:|---:|
| J_mapping_first | maki-chat | A | 90/90 | 95.6% (45) | 100.0% (45) | 97.7% |
| J_mapping_first | maki-chat | C | 90/90 | 93.3% (45) | 100.0% (45) | 96.6% |
| J_mapping_first | maki-chat | C+R | 90/90 | 91.1% (45) | 100.0% (45) | 95.3% |
| J_mapping_first | qwen3.8-27b | A | 90/90 | 93.3% (45) | 100.0% (45) | 96.6% |
| J_mapping_first | qwen3.8-27b | C | 90/90 | 91.1% (45) | 100.0% (45) | 95.3% |
| J_mapping_first | qwen3.8-27b | C+R | 90/90 | 91.1% (45) | 100.0% (45) | 95.3% |
| J_mapping_first | qwen3.8-27b-thinking | A | 90/90 | 97.8% (45) | 100.0% (45) | 98.9% |
| J_mapping_first | qwen3.8-27b-thinking | C | 90/90 | 100.0% (45) | 100.0% (45) | 100.0% |
| J_mapping_first | qwen3.8-27b-thinking | C+R | 90/90 | 97.8% (45) | 100.0% (45) | 98.9% |
| gold_upper_bound | maki-chat | B | 90/90 | 88.9% (45) | 95.6% (45) | 92.1% |
| gold_upper_bound | qwen3.8-27b | B | 90/90 | 88.9% (45) | 95.6% (45) | 92.1% |
| gold_upper_bound | qwen3.8-27b-short | B | 90/90 | 97.8% (45) | 93.3% (45) | 95.5% |
| gold_upper_bound | qwen3.8-27b-thinking | B | 90/90 | 100.0% (45) | 100.0% (45) | 100.0% |

Per-wording and Hard/Harder scores, denominators and coverage are in answer_summary.csv and answer_summary_all_wordings.csv. The upper bound is not pooled into J performance. The Gold arm uses a fixed reference ontology and full-graph output; J uses its own ontology and placements-only output. Their H difference does not isolate validator quality and the Gold arm is not a mathematical upper bound on the different J task contract.

## Matched A/C and C/C+R comparisons

Same answering model, original J bundle, problem, wording, temperature, round limit and feedback mode. Positive delta favours the right arm. This is descriptive evidence from one problem panel, not a randomized causal effect or 90 independent problems.

| Model | Left | Right | Both checked / pairs | Left H | Right H | H change | Left-only correct | Right-only correct |
|---|---|---|---:|---:|---:|---:|---:|---:|
| maki-chat | A | C | 90/90 | 97.7% | 96.6% | -1.2 pp | 3 | 2 |
| qwen3.8-27b | A | C | 90/90 | 96.6% | 95.3% | -1.2 pp | 2 | 1 |
| qwen3.8-27b-thinking | A | C | 90/90 | 98.9% | 100.0% | +1.1 pp | 0 | 1 |
| maki-chat | C | C+R | 90/90 | 96.6% | 95.3% | -1.2 pp | 3 | 2 |
| qwen3.8-27b | C | C+R | 90/90 | 95.3% | 95.3% | +0.0 pp | 4 | 4 |
| qwen3.8-27b-thinking | C | C+R | 90/90 | 100.0% | 98.9% | -1.1 pp | 1 | 0 |

## Whole-loop versus SHACL-only agreement

Whole-loop rejection includes mapping/parse/input failures. SHACL-only rows require that the saved validation actually reached SHACL. A mapping failure is not labelled a SHACL false alarm. UNSOLVABLE receives no invented SHACL verdict. False alarms divide by checked Gold-valid RDF answers; false accepts divide by checked Gold-invalid RDF answers.

| Condition | Model | Variant | Scope | False alarms / valid | False accepts / invalid | Uncheckable |
|---|---|---|---|---:|---:|---:|
| J_mapping_first | maki-chat | A | whole_loop | 0/43 | 0/0 | 47 |
| J_mapping_first | maki-chat | A | shacl_stage_only | 0/43 | 0/0 | 47 |
| J_mapping_first | maki-chat | C | whole_loop | 0/42 | 0/0 | 48 |
| J_mapping_first | maki-chat | C | shacl_stage_only | 0/42 | 0/0 | 48 |
| J_mapping_first | maki-chat | C+R | whole_loop | 0/41 | 0/0 | 49 |
| J_mapping_first | maki-chat | C+R | shacl_stage_only | 0/41 | 0/0 | 49 |
| J_mapping_first | qwen3.8-27b | A | whole_loop | 0/42 | 0/0 | 48 |
| J_mapping_first | qwen3.8-27b | A | shacl_stage_only | 0/42 | 0/0 | 48 |
| J_mapping_first | qwen3.8-27b | C | whole_loop | 0/41 | 0/0 | 49 |
| J_mapping_first | qwen3.8-27b | C | shacl_stage_only | 0/41 | 0/0 | 49 |
| J_mapping_first | qwen3.8-27b | C+R | whole_loop | 0/41 | 0/0 | 49 |
| J_mapping_first | qwen3.8-27b | C+R | shacl_stage_only | 0/41 | 0/0 | 49 |
| J_mapping_first | qwen3.8-27b-thinking | A | whole_loop | 0/44 | 0/0 | 46 |
| J_mapping_first | qwen3.8-27b-thinking | A | shacl_stage_only | 0/44 | 0/0 | 46 |
| J_mapping_first | qwen3.8-27b-thinking | C | whole_loop | 0/45 | 0/0 | 45 |
| J_mapping_first | qwen3.8-27b-thinking | C | shacl_stage_only | 0/45 | 0/0 | 45 |
| J_mapping_first | qwen3.8-27b-thinking | C+R | whole_loop | 0/44 | 0/0 | 46 |
| J_mapping_first | qwen3.8-27b-thinking | C+R | shacl_stage_only | 0/44 | 0/0 | 46 |
| gold_upper_bound | maki-chat | B | whole_loop | 0/40 | 0/5 | 45 |
| gold_upper_bound | maki-chat | B | shacl_stage_only | 0/40 | 0/5 | 45 |
| gold_upper_bound | qwen3.8-27b | B | whole_loop | 0/40 | 0/4 | 46 |
| gold_upper_bound | qwen3.8-27b | B | shacl_stage_only | 0/40 | 0/4 | 46 |
| gold_upper_bound | qwen3.8-27b-short | B | whole_loop | 0/44 | 0/3 | 43 |
| gold_upper_bound | qwen3.8-27b-short | B | shacl_stage_only | 0/44 | 0/3 | 43 |
| gold_upper_bound | qwen3.8-27b-thinking | B | whole_loop | 0/45 | 0/0 | 45 |
| gold_upper_bound | qwen3.8-27b-thinking | B | shacl_stage_only | 0/45 | 0/0 | 45 |

A zero denominator means an unavailable rate. Even correct fact construction and a correct mapping do not guarantee SHACL completeness; omitted or incorrect rule constraints can still allow false accepts. The J final RDF answers here are all Gold-valid, so their final false-accept rate is unavailable, not 0%. Any zero observed count is sample-specific.

Generated-round SHACL comparisons below exclude duplicate final selections, revision-only replies, UNSOLVABLE and rounds that did not reach SHACL or could not be independently checked.

| Condition | Model | Variant | False alarms / valid | False accepts / invalid | Uncheckable generated rounds |
|---|---|---|---:|---:|---:|
| J_mapping_first | maki-chat | A | 0/43 | 0/7 | 100 |
| J_mapping_first | maki-chat | C | 0/42 | 0/19 | 107 |
| J_mapping_first | maki-chat | C+R | 0/41 | 0/5 | 110 |
| J_mapping_first | qwen3.8-27b | A | 0/42 | 0/15 | 106 |
| J_mapping_first | qwen3.8-27b | C | 0/41 | 0/19 | 107 |
| J_mapping_first | qwen3.8-27b | C+R | 0/41 | 0/8 | 106 |
| J_mapping_first | qwen3.8-27b-thinking | A | 0/44 | 0/0 | 94 |
| J_mapping_first | qwen3.8-27b-thinking | C | 0/45 | 0/0 | 91 |
| J_mapping_first | qwen3.8-27b-thinking | C+R | 0/44 | 0/1 | 92 |
| gold_upper_bound | maki-chat | B | 5/45 | 0/34 | 92 |
| gold_upper_bound | qwen3.8-27b | B | 5/45 | 0/36 | 96 |
| gold_upper_bound | qwen3.8-27b-short | B | 4/48 | 0/24 | 89 |
| gold_upper_bound | qwen3.8-27b-thinking | B | 0/45 | 0/1 | 90 |

## Failures, revisions and limits

Final statuses: {'gold_pass': 552, 'gold_violations': 12, 'unsolvable_correct': 578, 'unsolvable_incorrect': 28}. Parse and identity failures remain unsuccessful answers, not numbered RDF rule violations. Mapping/tool failures remain explicit unknowns. Rule 8 is a solver-backed decision analysis, separate from Rule 2-7 RDF violation rankings. No missing rule IDs are guessed.

choice_results.csv, complete_request_ledger.csv and revision_results.csv retain operational request judgements and author outcomes. Those are not automatically diagnoses of SHACL defects: graph construction can depend on Call B mapping. Missing candidate/shape evidence remains uncheckable. Accepted revision does not prove a repair; independent matching before/after tests are required. answer_correction.csv keeps overall and feedback-eligible answer correction separate. Future protocol variants must remain distinct.

## Evidence

See heldout_scorecard.csv, heldout_paired_comparisons.csv, heldout_agreement.csv, validation_stage_summary.csv, cost_summary.csv, rule_violation_summary.csv and case_metrics.csv. The connected output preserves every reply/final selection, raw RDF, placements, trusted Gold graphs, parse/identity failures and mapping provenance. The source experiments are unchanged. No strict restated-fact score or CQA score is added.
