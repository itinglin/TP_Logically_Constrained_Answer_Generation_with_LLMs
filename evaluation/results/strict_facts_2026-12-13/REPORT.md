# Strict restated-fact scoring addendum

Policy: `restated_facts_v1`. Rechecked the same 1,180 problem-runs from four models, 59 run folders and 20 underlying Hard problems at source commit `17e5621b5ca6f5271cbd2df66a1de988bd6858e5`.

The audit covers 2075 generated reply answers, 2085 reply events and 1,180 final selections. Final selections are not extra generated answers. Wordings and runs are retained; they are not independent problems.

No paid API calls or generation reruns. Cached Call C settings remain qwen3.5-122b, temperature 0, maximum 16,384 output tokens; the prompt and all selected mappings are unchanged. Fixed naming uses identity mapping. See the [Call C method](../../CALL_C_METHOD.md) and [mapping registry](mapping_registry.json).

## What changed

The old assignment-only Gold check remains intact. A new audit reads the raw RDF before its restated facts are replaced with trusted problem facts. The strict result requires both assignment correctness and fact consistency. UNSOLVABLE still uses the exact solver. Checked-denominator strict H is conditional when any outcome is unknown.

The audit checks the seven restated attributes, Rule 9 ancestor links, invented books/shelves/topics and multiple distinct values on single-valued attributes. Missing restatements are allowed. Defaults and anonymous-book alignment reuse the existing checker. See the [exact policy and commands](../../README.md) (policy file removed on 2026-12-13; see git history).

## Final-answer results

| Fact audit status | Finals |
|---|---:|
| fail | 44 |
| not_applicable | 599 |
| not_checked | 13 |
| pass | 509 |
| uncheckable | 15 |

Strict outcomes: 1070 pass, 95 fail and 15 unknown. The 44 fact-audit failures include seven already-failed assignments; **37 prior assignment successes fail the new strict audit**. Fifteen other assignment successes become unknown, rather than fabricated failures. All original assignment outcomes (1,122 correct, 58 incorrect) and all original summary values were verified unchanged.

`not_applicable` covers 599 UNSOLVABLE replies; solver correctness still determines the strict outcome. The 13 `not_checked` RDF finals stopped at parsing/profile alignment. Some placement-identity failures occur after the fact audit and may also have fact diagnostics. Parse/identity failures remain unsuccessful answers.

All 15 uncheckable fact audits are qwen3.8-27b free-naming answers using the reviewed `uncertain` bookSize correspondence. Assignment placement scoring remains available. No raw rejected claim is substituted to force a strict score.

| Diagnostic | Finals with at least one issue |
|---|---:|
| changed_fact | 35 |
| changed_hierarchy | 5 |
| invented_book | 6 |
| invented_shelf | 2 |
| invented_topic | 8 |
| multiple_values | 0 |

Diagnostic categories overlap and count once per final answer. These are not numbered Gold-rule violation counts. No observed multiple-value failure in this snapshot means zero observed cases, not that the check is unnecessary.

## Descriptive comparison by condition

Each row below pools available wordings only within its dataset/model/variant/starting bundle. It is descriptive, not a significance test or an independent-repetition estimate. Per-wording tables and exact conditions/denominators remain in the CSVs. Strict H is unavailable for incomplete groups; conditional checked-only H remains in the CSV. S/U counts denote solvable/unsolvable checked finals, not independent samples.

| Dataset | Model | Variant | Attempts | Old assignment H | Strict checked (S/U) | Strict As (checked) | Strict Au (checked) | Strict H (complete) | Strict pending |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| results_ac_self | qwen3.8-27b | A | 120 | 97.4% | 120 (60/60) | 90.0% | 100.0% | 94.7% | 0 |
| results_ac_self | qwen3.8-27b | C | 120 | 93.3% | 120 (60/60) | 85.0% | 93.3% | 89.0% | 0 |
| results_ac_self | qwen3.8-27b-short | A | 120 | 94.0% | 120 (60/60) | 83.3% | 98.3% | 90.2% | 0 |
| results_ac_self | qwen3.8-27b-short | C | 120 | 85.4% | 120 (60/60) | 75.0% | 91.7% | 82.5% | 0 |
| results_ac_self | qwen3.8-27b-thinking | A | 120 | 100.0% | 120 (60/60) | 91.7% | 100.0% | 95.7% | 0 |
| results_ac_self | qwen3.8-27b-thinking | C | 120 | 100.0% | 120 (60/60) | 93.3% | 100.0% | 96.6% | 0 |
| results_ac_self_free | qwen3.8-27b-thinking | A | 120 | 96.6% | 120 (60/60) | 83.3% | 100.0% | 90.9% | 0 |
| results_ac_self_free | qwen3.8-27b-thinking | C | 120 | 98.3% | 120 (60/60) | 88.3% | 100.0% | 93.8% | 0 |
| results_self | qwen3.8-27b | C+R | 20 | 94.7% | 20 (10/10) | 90.0% | 100.0% | 94.7% | 0 |
| results_self | qwen3.8-27b-short | C+R | 20 | 100.0% | 20 (10/10) | 100.0% | 100.0% | 100.0% | 0 |
| results_self | qwen3.8-27b-thinking | C+R | 20 | 100.0% | 20 (10/10) | 100.0% | 100.0% | 100.0% | 0 |
| results_self_free | qwen3.8-27b-thinking | C | 20 | 100.0% | 20 (10/10) | 100.0% | 100.0% | 100.0% | 0 |
| results_self_free | qwen3.8-27b-thinking | C+R | 20 | 88.9% | 20 (10/10) | 80.0% | 100.0% | 88.9% | 0 |
| results_stress_free | maki-chat | C | 20 | 82.4% | 20 (10/10) | 70.0% | 100.0% | 82.4% | 0 |
| results_stress_free | maki-chat | C+R | 20 | 55.4% | 20 (10/10) | 40.0% | 90.0% | 55.4% | 0 |
| results_stress_free | qwen3.8-27b | C | 20 | 88.9% | 13 (3/10) | 0.0% | 100.0% | N/A | 7 |
| results_stress_free | qwen3.8-27b | C+R | 20 | 94.7% | 12 (2/10) | 0.0% | 100.0% | N/A | 8 |
| results_stress_free | qwen3.8-27b-short | C | 20 | 94.7% | 20 (10/10) | 90.0% | 100.0% | 94.7% | 0 |
| results_stress_free | qwen3.8-27b-short | C+R | 20 | 100.0% | 20 (10/10) | 100.0% | 100.0% | 100.0% | 0 |

## Example and interpretation

In `loop_pipeline/results_ac_self/qwen3.8-27b/2026-12-09_191330_generated_shacl_ncimgdl8/hard_005_pv2b`, the answer asserts `B2 isRare true`, while the problem says false. Its placement-only assignment passes, because Gold uses the correct trusted fact. The new strict result fails for the contradictory restatement. The exact subject, values and all other failures are in fact_details.jsonl.

This shows an assignment-only success need not be a faithful complete answer. It does not show that the Gold rule shapes are wrong, that feedback caused the errors, or that any model is universally better. Topic IDs must follow the existing problem-identifier contract; prefixed aliases such as Topic_Biology are flagged rather than guessed equivalent. Mapping semantics remain a limitation.

## Files and reproducibility

- [Per-final results](per_final_results.csv) and [reply/final event ledger](per_answer_results.csv).
- [Preserved assignment summary](summary.csv), [strict summary](strict_summary.csv), [strict fact summary](strict_fact_summary.csv) and [all-wording descriptive summary](strict_fact_summary_all_wordings.csv).
- [All fact audits and failure details](fact_details.jsonl), [run manifest and hashes](run.json).
- [Original Q1-Q5 analysis](../evaluation_2026-12-11_17e5621b_pv2c/analysis/REPORT.md). Its tables retain their original assignment-only definition.

This compact publication keeps every event and diagnostic without duplicating raw experimental logs or complete Gold input graphs. artifact_path is the relative path in a full local replay, not an included directory here. The original source result/answer files are recoverable from the pinned Git commit; full raw_answer.ttl, restated_facts.ttl, fact_consistency.json and Gold graphs are regenerated by the policy document commands. Do not pass this compact directory to analyze_saved_evaluation; use a full replay output.

Saved trusted-graph Gold checks were reused only for the same pinned checker source and exactly equal RDF graphs. Raw fact audits ran again. Solver-backed labels and original problem text were checked through the existing ProblemCase loader. No old experiment/report/cache was overwritten. New owl2shacl and prompt-v3 experiments on main are outside this pinned addendum.

Validation: 91 focused offline tests passed (two upstream RDFLib deprecation warnings). No CQA or composite SHACL-quality score was added.
