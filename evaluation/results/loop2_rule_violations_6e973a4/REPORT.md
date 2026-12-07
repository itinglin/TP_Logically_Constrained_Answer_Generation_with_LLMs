# Loop 2 Rule Violation Analysis

Source commit: `6e973a4e63aa7a2f62dd40f64e1cbff1f286aa60`. No LLM calls or experiment reruns.

Analyzed 48 runs from 4 models, 960 problem-runs and 1801 saved answer rounds. Each answer has two clearly separated evaluation views.

## Scope and input inspection

| Model | Runs | Problems per run | Problem-runs | Answer rounds |
|---|---:|---|---:|---:|
| maki-chat | 12 | 20 | 240 | 475 |
| qwen3.8-27b | 12 | 20 | 240 | 486 |
| qwen3.8-27b-short | 12 | 20 | 240 | 470 |
| qwen3.8-27b-thinking | 12 | 20 | 240 | 370 |

All available results are Hard, A/C, gold-gate fixed-naming upper-bound experiments. No Revision or self-gate results were found. Six wordings (pv1, pv2a, pv2b, pv2c, pv3a, pv3b) reuse the same 20 underlying Hard problems: 960 problem-runs are not 960 independent problems.

`result.json` identifies the model, problem, difficulty, wording, pipeline variant, shape gate/model and final round. `stats.jsonl` records each round, generated-validator violations and feedback received before the next answer. Round files preserve the raw replies; `result.answer` preserves the final reply. Final `gold_result` is saved for RDF replies; UNSOLVABLE is scored against the solver instead. Generated feedback is never used as Gold truth.

12 old problem-only folders have no model/result/round metadata; they are retained in `excluded_inputs.csv`, outside the scored sample.

## Gold checks and denominators

Existing source-revision code is reused: AnswerChecker parsing/anonymous-book handling, ProblemCase.load (including exact-solver label verification), Sprint 1 compare_with_problem, and shacl_check with the reference Ontology.ttl and Gold rule shapes from shacl.ttl. Fixed naming is checked for undeclared/foreign schema terms. No mapping is invented; unsupported free naming is recorded as an input error.

- trusted_decisions: existing decision extraction plus trusted problem facts, then Gold rule SHACL. Rules 1 and 9 are not scored because their facts are supplied by the checker. This matches the placement focus of saved final Gold scores.
- full_answer: the complete parsed RDF graph, checked by Sprint 1 rule SHACL and compare_with_problem. This additionally checks Rule 1 and the answer's Rule 9 links; fact consistency errors remain separate categories.
- Rule 8 is a separate solver-backed UNSOLVABLE decision: false claims on solvable problems and missing claims on unsolvable problems. It is not a SHACL violation; it can be checked even when RDF parsing fails. Explanation quality is not scored.
- Rules are applicable when explicitly listed in the problem difficulty's rules file. Conditional rules with no triggering instance are included when their validation suite runs (vacuous satisfaction is possible). Parse, identity, vocabulary and input failures do not count as checked RDF rules. They remain in the answer table; final rates are conditional on assessable finals, not all attempts.
- Each rule counts once per answer regardless of message count. Full-answer non-rule consistency labels are not guessed into Rules 1-9. The explicit Topic Hierarchy Consistency label is assigned to Rule 9, as documented by problem:TopicHierarchyShape in Gold SHACL.
- Correction rate follows the requested first-checked to final-checked definition, with complete history required. A single-round violation has the same first/final answer and counts as still violated. Unchecked finals are not assumed corrected. Additional feedback_correction_rate columns restrict to a later final and recorded feedback for every intervening answer. Neither rate proves that feedback caused a correction.

## Rule ranking: trusted_decisions

All rows below are explicitly limited to the gold-gate fixed-naming upper-bound condition.

| Rank | Rule | Round violations / checked | Final violations / checked | Final rate | Initially violated | Corrected / eligible | Still violated / eligible | Correction rate |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 212/1801 | 30/960 | 3.1% | 101 | 72/101 | 29/101 | 71.3% |
| 2 | 3 | 188/698 | 4/457 | 0.9% | 126 | 63/65 | 2/65 | 96.9% |
| 3 | 4 | 143/698 | 5/457 | 1.1% | 100 | 51/55 | 4/55 | 92.7% |
| 4 | 7 | 76/698 | 0/457 | 0.0% | 58 | 21/21 | 0/21 | 100.0% |
| 5 | 6 | 47/698 | 1/457 | 0.2% | 27 | 9/9 | 0/9 | 100.0% |
| 6 | 5 | 31/698 | 0/457 | 0.0% | 22 | 10/10 | 0/10 | 100.0% |
| 7 | 2 | 8/698 | 0/457 | 0.0% | 5 | 0/0 | 0/0 | N/A |
| 8 | 1 | 0/0 | 0/0 | N/A | 0 | 0/0 | 0/0 | N/A |
| 9 | 9 | 0/0 | 0/0 | N/A | 0 | 0/0 | 0/0 | N/A |

Validation status counts: given_facts_failure=65, gold_pass=450, gold_violations=248, parse_failure=53, unsolvable_correct=938, unsolvable_incorrect=47.

Most frequent RDF rule: Rule 3 (188 answer rounds). Most frequent in checked finals: Rule 4 (5).
Lowest observed RDF-rule resolution rate among feedback-eligible histories: Rule 4 (51/55); small denominators limit ranking strength. The ranking table uses the requested overall correction definition; feedback-only counts are in the CSV.

No measured answer-rule checks for Rule(s) 1, 9; N/A is not a zero violation rate.

Correction rate is unavailable for initially violated Rule(s) 2: no initially violated episode has an assessable final for that rule.

## Rule ranking: full_answer

All rows below are explicitly limited to the gold-gate fixed-naming upper-bound condition.

| Rank | Rule | Round violations / checked | Final violations / checked | Final rate | Initially violated | Corrected / eligible | Still violated / eligible | Correction rate |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 212/1801 | 30/960 | 3.1% | 101 | 72/101 | 29/101 | 71.3% |
| 2 | 3 | 191/703 | 4/457 | 0.9% | 129 | 64/66 | 2/66 | 97.0% |
| 3 | 4 | 146/703 | 5/457 | 1.1% | 103 | 53/57 | 4/57 | 93.0% |
| 4 | 7 | 77/703 | 0/457 | 0.0% | 59 | 21/21 | 0/21 | 100.0% |
| 5 | 6 | 48/703 | 1/457 | 0.2% | 29 | 9/9 | 0/9 | 100.0% |
| 6 | 9 | 45/703 | 20/457 | 4.4% | 30 | 2/22 | 20/22 | 9.1% |
| 7 | 5 | 26/703 | 0/457 | 0.0% | 18 | 8/8 | 0/8 | 100.0% |
| 8 | 2 | 10/703 | 0/457 | 0.0% | 7 | 3/3 | 0/3 | 100.0% |
| 9 | 1 | 2/703 | 0/457 | 0.0% | 2 | 2/2 | 0/2 | 100.0% |

Validation status counts: given_facts_failure=60, gold_non_rule_violations=68, gold_pass=366, gold_violations=269, parse_failure=53, unsolvable_correct=938, unsolvable_incorrect=47.

Most frequent RDF rule: Rule 3 (191 answer rounds). Most frequent in checked finals: Rule 9 (20).
Lowest observed RDF-rule resolution rate among feedback-eligible histories: Rule 9 (2/8); small denominators limit ranking strength. The ranking table uses the requested overall correction definition; feedback-only counts are in the CSV.

## Differences by model and pipeline variant

The table uses trusted_decisions and sums rule-answer incidences; an answer can contribute to several rules. Rule 8 is shown separately. Conditions are held to gold-gate fixed naming; shapes differ by model.

| Model | Variant | Answer rounds | RDF rule incidences | Final RDF incidences | Rule 8 errors | Final Rule 8 errors |
|---|---|---:|---:|---:|---:|---:|
| maki-chat | A | 239 | 79 | 3 | 36 | 4 |
| maki-chat | C | 236 | 99 | 2 | 32 | 3 |
| qwen3.8-27b | A | 239 | 76 | 0 | 48 | 7 |
| qwen3.8-27b | C | 247 | 94 | 2 | 43 | 7 |
| qwen3.8-27b-short | A | 236 | 65 | 0 | 35 | 8 |
| qwen3.8-27b-short | C | 234 | 71 | 3 | 17 | 1 |
| qwen3.8-27b-thinking | A | 186 | 7 | 0 | 1 | 0 |
| qwen3.8-27b-thinking | C | 184 | 2 | 0 | 0 | 0 |

Full rule-level breakdowns by model, pipeline variant, wording and difficulty are in `rule_violation_by_group.csv`. Only Hard exists, so no difficulty comparison is possible. No Revision comparison is possible. Round frequencies have different exposure when models stop at different rounds; counts are not comparative probabilities.

qwen3.8-27b-thinking has the fewest observed placement-rule incidences and no final placement/Rule 8 errors in either A or C. This is limited to the trusted-decision view; it does not imply perfect full-RDF fact reproduction. A/C differences vary by model, so these counts do not establish a general advantage from showing SHACL.

Trusted-decision final recheck vs saved final Gold: 457/457 comparable finals have identical Rule 2-7 sets. Parse/identity failures and UNSOLVABLE have no comparable SHACL rule set.

## Limitations and outputs

- This is a local Git snapshot, not a claim about the latest remote data. Source commit and hashes are in analysis_manifest.json.
- Gold checks use existing parser behavior (best-coverage fenced graph, latest on ties, default-prefix recovery), not a newly invented parser.
- trusted_decisions cannot measure Rule 1 or 9 errors in supplied facts. full_answer can, but inaccurate restated facts can also affect its other rule results; separate fact errors must be read alongside these counts.
- Valid RDF with no matching SHACL targets can satisfy rule shapes vacuously; missing/changed facts are reported separately by the Gold consistency checks.
- Ambiguous anonymous-book identity, invalid vocabulary, missing files and parse failures remain explicit; they are not successful validations.
- Repeated prompts/runs are retained as separate episodes, not deduplicated to the latest successful answer. Six wordings share underlying instances.
- Generated SHACL errors and labels such as Rule3Shape are preserved only as generated_feedback_labels, not interpreted as Gold Rule IDs.
- Statistical or causal claims are not made from correction rates, especially when eligibility is sparse.

Files: per_answer_results.csv; rule_violation_summary.csv; rule_violation_by_group.csv; run_inventory.csv; problem_inventory.csv; excluded_inputs.csv; gold_validation_details.jsonl; analysis_manifest.json.
