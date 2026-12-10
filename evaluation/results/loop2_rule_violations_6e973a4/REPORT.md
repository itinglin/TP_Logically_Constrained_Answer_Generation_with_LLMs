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

- **Primary — Assignment Quality Analysis (`trusted_decisions`):** existing decision extraction plus trusted problem facts, then Gold rule SHACL. Rules 1 and 9 are not scored because their facts are supplied by the checker. This matches the placement focus of saved final Gold scores.
- **Supplementary — Full RDF Consistency Analysis (`full_answer`):** the complete parsed RDF graph, checked by Sprint 1 rule SHACL and compare_with_problem. This additionally checks Rule 1 and the answer's Rule 9 links; fact consistency errors remain separate categories.
- Rule 8 is a separate solver-backed UNSOLVABLE decision: false claims on solvable problems and missing claims on unsolvable problems. It is not a SHACL violation; it can be checked even when RDF parsing fails. Explanation quality is not scored.
- Rules are applicable when explicitly listed in the problem difficulty's rules file. Conditional rules with no triggering instance are included when their validation suite runs (vacuous satisfaction is possible). Parse, identity, vocabulary and input failures do not count as checked RDF rules. They remain in the answer table; final rates are conditional on assessable finals, not all attempts.
- Each rule counts once per answer regardless of message count. Full-answer non-rule consistency labels are not guessed into Rules 1-9. The explicit Topic Hierarchy Consistency label is assigned to Rule 9, as documented by problem:TopicHierarchyShape in Gold SHACL.
- **Overall Correction Rate:** corrected episodes / initially violated episodes with complete history and a checked final. Single-round violations remain violated; unchecked finals are excluded, not assumed corrected. **Feedback-eligible Correction Rate:** the same comparison restricted to a later checked final with recorded feedback before every intervening answer. Neither rate establishes causality or proves that feedback reported the same Gold rule.

## Primary: Assignment Quality Analysis (`trusted_decisions`)

Scope: gold-gate fixed-naming upper-bound condition. Rule 8 is reported separately below.

Ranks use the round-level violation rate. Measured RDF rules share a denominator of 698 checked answers in this view; unmeasured rules are not ranked.

| Rank | Rule | Round violations / checked | Final violations / checked | Final rate | Initially violated | Overall corrected / eligible | Overall still violated / eligible | Overall correction rate | Feedback-eligible corrected / eligible (rate) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 188/698 | 4/457 | 0.9% | 126 | 63/65 | 2/65 | 96.9% | 63/65 (96.9%) |
| 2 | 4 | 143/698 | 5/457 | 1.1% | 100 | 51/55 | 4/55 | 92.7% | 51/55 (92.7%) |
| 3 | 7 | 76/698 | 0/457 | 0.0% | 58 | 21/21 | 0/21 | 100.0% | 21/21 (100.0%) |
| 4 | 6 | 47/698 | 1/457 | 0.2% | 27 | 9/9 | 0/9 | 100.0% | 9/9 (100.0%) |
| 5 | 5 | 31/698 | 0/457 | 0.0% | 22 | 10/10 | 0/10 | 100.0% | 10/10 (100.0%) |
| 6 | 2 | 8/698 | 0/457 | 0.0% | 5 | 0/0 | 0/0 | N/A | 0/0 (N/A) |
| — | 1 | 0/0 | 0/0 | N/A | 0 | 0/0 | 0/0 | N/A | 0/0 (N/A) |
| — | 9 | 0/0 | 0/0 | N/A | 0 | 0/0 | 0/0 | N/A | 0/0 (N/A) |

Validation status counts: given_facts_failure=65, gold_pass=450, gold_violations=248, parse_failure=53, unsolvable_correct=938, unsolvable_incorrect=47.

Most frequent assignment-rule violation: Rule 3 (188 rounds). Most frequent in checked assignment finals: Rule 4 (5/457). Among feedback-eligible histories, Rule 4 has the lowest observed assignment-rule correction rate (51/55 = 92.7%); small denominators limit comparisons.

Rules 1 and 9 are not measured in this view; N/A is not a zero violation rate. Rule 2 correction is N/A because no initially violated episode has an assessable Rule 2 final.

## Supplementary: Full RDF Consistency Analysis (`full_answer`)

Scope: gold-gate fixed-naming upper-bound condition. Rule 8 is reported separately below.

Ranks use the round-level violation rate. Measured RDF rules share a denominator of 703 checked answers in this view; unmeasured rules are not ranked.

| Rank | Rule | Round violations / checked | Final violations / checked | Final rate | Initially violated | Overall corrected / eligible | Overall still violated / eligible | Overall correction rate | Feedback-eligible corrected / eligible (rate) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 191/703 | 4/457 | 0.9% | 129 | 64/66 | 2/66 | 97.0% | 64/66 (97.0%) |
| 2 | 4 | 146/703 | 5/457 | 1.1% | 103 | 53/57 | 4/57 | 93.0% | 53/57 (93.0%) |
| 3 | 7 | 77/703 | 0/457 | 0.0% | 59 | 21/21 | 0/21 | 100.0% | 21/21 (100.0%) |
| 4 | 6 | 48/703 | 1/457 | 0.2% | 29 | 9/9 | 0/9 | 100.0% | 9/9 (100.0%) |
| 5 | 9 | 45/703 | 20/457 | 4.4% | 30 | 2/22 | 20/22 | 9.1% | 2/8 (25.0%) |
| 6 | 5 | 26/703 | 0/457 | 0.0% | 18 | 8/8 | 0/8 | 100.0% | 8/8 (100.0%) |
| 7 | 2 | 10/703 | 0/457 | 0.0% | 7 | 3/3 | 0/3 | 100.0% | 3/3 (100.0%) |
| 8 | 1 | 2/703 | 0/457 | 0.0% | 2 | 2/2 | 0/2 | 100.0% | 2/2 (100.0%) |

Validation status counts: given_facts_failure=60, gold_non_rule_violations=68, gold_pass=366, gold_violations=269, parse_failure=53, unsolvable_correct=938, unsolvable_incorrect=47.

Most frequent full-RDF rule violation: Rule 3 (191 rounds). Rule 9 has the most violations in checked full-RDF finals (20/457).

**Full-answer diagnostic finding — Rule 9:** Overall Correction Rate is 2/22 = 9.1%; Feedback-eligible Correction Rate is 2/8 = 25.0%. These describe hierarchy inconsistencies in the written RDF. The trusted-facts pipeline supplies the hierarchy, so these results do not show that feedback caused the errors or cannot resolve Rule 9.

## Separate analysis: Rule 8 — UNSOLVABLE Decision Errors

These are Exact Solver-backed decision errors, not RDF shape violations. Both views share the same decisions, shown once here. Their denominators differ from RDF checks, so Rule 8 is not included in the RDF rankings.

| Round errors / checked (rate) | Final errors / checked (rate) | Initially violated | Overall corrected / eligible (rate) | Overall still violated / eligible | Feedback-eligible corrected / eligible (rate) |
|---:|---:|---:|---:|---:|---:|
| 212/1801 (11.77%) | 30/960 (3.1%) | 101 | 72/101 (71.3%) | 29/101 | 72/101 (71.3%) |

| Model | Variant | Round decision errors / checked (rate) | Final decision errors / checked (rate) |
|---|---|---:|---:|
| maki-chat | A | 36/239 (15.06%) | 4/120 (3.33%) |
| maki-chat | C | 32/236 (13.56%) | 3/120 (2.50%) |
| qwen3.8-27b | A | 48/239 (20.08%) | 7/120 (5.83%) |
| qwen3.8-27b | C | 43/247 (17.41%) | 7/120 (5.83%) |
| qwen3.8-27b-short | A | 35/236 (14.83%) | 8/120 (6.67%) |
| qwen3.8-27b-short | C | 17/234 (7.26%) | 1/120 (0.83%) |
| qwen3.8-27b-thinking | A | 1/186 (0.54%) | 0/120 (0.00%) |
| qwen3.8-27b-thinking | C | 0/184 (0.00%) | 0/120 (0.00%) |

## Assignment quality by model and pipeline variant

Primary `trusted_decisions` view, gold-gate fixed naming. Shapes differ by model. The first table preserves rule-answer incidence counts; an answer can contribute to several RDF rules. Rule 8 is shown only in its separate decision-error section.

| Model | Variant | Answer rounds | RDF rule incidences | Final RDF incidences |
|---|---|---:|---:|---:|
| maki-chat | A | 239 | 79 | 3 |
| maki-chat | C | 236 | 99 | 2 |
| qwen3.8-27b | A | 239 | 76 | 0 |
| qwen3.8-27b | C | 247 | 94 | 2 |
| qwen3.8-27b-short | A | 236 | 65 | 0 |
| qwen3.8-27b-short | C | 234 | 71 | 3 |
| qwen3.8-27b-thinking | A | 186 | 7 | 0 |
| qwen3.8-27b-thinking | C | 184 | 2 | 0 |

Normalized round-level rates below use each rule's checked-answer denominator, not all generated rounds. Rules 2–7 share the displayed denominator N within each group. Each rate is answers violating that rule / answers checked for that rule. Rules 1 and 9 remain unmeasured in this view.

| Model | Variant | Checked RDF rounds (N) | Rule 2 rate | Rule 3 rate | Rule 4 rate | Rule 5 rate | Rule 6 rate | Rule 7 rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| maki-chat | A | 100 | 3.00% | 31.00% | 28.00% | 2.00% | 6.00% | 9.00% |
| maki-chat | C | 97 | 1.03% | 35.05% | 29.90% | 5.15% | 13.40% | 17.53% |
| qwen3.8-27b | A | 91 | 3.30% | 32.97% | 20.88% | 6.59% | 5.49% | 14.29% |
| qwen3.8-27b | C | 98 | 0.00% | 31.63% | 26.53% | 10.20% | 10.20% | 17.35% |
| qwen3.8-27b-short | A | 91 | 0.00% | 30.77% | 19.78% | 4.40% | 5.49% | 10.99% |
| qwen3.8-27b-short | C | 94 | 1.06% | 34.04% | 18.09% | 4.26% | 7.45% | 10.64% |
| qwen3.8-27b-thinking | A | 65 | 0.00% | 3.08% | 6.15% | 0.00% | 1.54% | 0.00% |
| qwen3.8-27b-thinking | C | 62 | 0.00% | 0.00% | 3.23% | 0.00% | 0.00% | 0.00% |

Full rule-level breakdowns by model, pipeline variant, wording and difficulty are in `rule_violation_by_group.csv`. Only Hard exists, so no difficulty comparison is possible. No Revision comparison is possible. Normalized rates are conditional on assessable answers and do not adjust for different problem/round exposure. Repeated wordings are not independent samples.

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
