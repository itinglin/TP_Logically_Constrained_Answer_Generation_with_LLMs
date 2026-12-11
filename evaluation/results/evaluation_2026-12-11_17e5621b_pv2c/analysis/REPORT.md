# Sprint 2 evaluation results

## Scope and reproducibility

The new A/C datasets add 960 problem-runs; the earlier C/C+R and stress datasets add 220. All available wordings in these roots are retained. Wordings are not independent repetitions. The older 960 gold-gate A/C cases are outside this report and remain in their original reports. No generation experiments, paid calls or source-result rewrites were performed.

| Dataset | Problem-runs |
|---|---:|
| results_ac_self | 720 |
| results_ac_self_free | 240 |
| results_self | 60 |
| results_self_free | 40 |
| results_stress_free | 120 |

Gold scores use RDFLib/SPARQL placement conversion plus original trusted problem facts. UNSOLVABLE decisions use the exact solver. H is the harmonic mean of solvable accuracy As and unsolvable accuracy Au. Missing either subgroup makes H unavailable. Pending evaluation is excluded only from explicitly labelled checked-denominator scores; H_complete is unavailable if any case is pending.

## Q1: self-test success and independent SHACL behaviour

These are the 7 initial bundles actually used by the selected experiments, not every Loop 1 attempt in the repository. 4 passed their self gate. Existing held-out reports are available for 3 bundles; detailed counts are in loop1_bundles.csv. These saved reports were reused, not rerun or replaced. Free-bundle independent coverage is unavailable here.

| Model | Naming | Self verified | Independent test accuracy | False rejection | False acceptance | Strict rules passed / tested |
|---|---|---|---:|---:|---:|---:|
| maki-chat | free | False | N/A | N/A | N/A | 0/0 |
| qwen3.8-27b | fixed | True | 70.2% | 0.0% | 41.3% | 3/8 |
| qwen3.8-27b | free | False | N/A | N/A | N/A | 0/0 |
| qwen3.8-27b-short | fixed | True | 64.2% | 0.0% | 49.6% | 3/8 |
| qwen3.8-27b-short | free | False | N/A | N/A | N/A | 0/0 |
| qwen3.8-27b-thinking | fixed | True | 65.0% | 0.0% | 48.4% | 1/8 |
| qwen3.8-27b-thinking | free | True | N/A | N/A | N/A | 0/0 |

Passing own tests therefore does not establish independent rule correctness. shacl_rule_quality.csv uses each rule's targeted tests plus valid bases. Its strict pass requires every test in that cohort to pass and both valid/invalid tests to be available. This differs from the original gate's differential-mutation verdict; neither is silently substituted for the other. The optional proposed H_SHACL is not computed.

## Q2: showing SHACL (A versus C)

The main table pools all six wordings: 120 matched problem-runs per arm. These reuse 20 underlying problems, not 120 independent instances. Per-wording results remain in CSV. Positive delta favours C. Complete H is shown only when every matched case is checked.

| Model | Naming | Pairs checked | H(A), checked | H(C), checked | Complete H change |
|---|---|---:|---:|---:|---:|
| qwen3.8-27b | fixed | 120/120 | 97.4% | 93.3% | -4.1 pp |
| qwen3.8-27b-short | fixed | 120/120 | 94.0% | 85.4% | -8.5 pp |
| qwen3.8-27b-thinking | fixed | 120/120 | 100.0% | 100.0% | +0.0 pp |
| qwen3.8-27b-thinking | free | 120/120 | 96.6% | 98.3% | +1.8 pp |

Mean Call B tokens per problem-run across all six wordings and all answer rounds:

| Model | Naming | A tokens | C tokens |
|---|---|---:|---:|
| qwen3.8-27b | fixed | 13,291 | 20,877 |
| qwen3.8-27b-short | fixed | 14,090 | 16,305 |
| qwen3.8-27b-thinking | fixed | 9,606 | 11,123 |
| qwen3.8-27b-thinking | free | 9,330 | 11,233 |

See cost_summary.csv for per-problem input/output tokens, calls, rounds, revision costs and time. Unknown usage stays unavailable. Shared synthesis and cached mapping costs are not repeated in these per-problem costs; no new Call C cost was incurred. Original shared Loop 1 token/time logs are unavailable in this selected artifact snapshot; they are not zero.

## Q3 and Q5: revision benefit, request judgements and repair

The following comparisons are pv1 only because C+R has no other wordings here; do not compare these H values directly with the six-wording Q2 table. They match model, problem, naming, starting bundle, temperature, round limit and feedback mode. The A/C and C+R batches were collected at different times. These are descriptive comparisons, not randomized effects. Existing free C/C+R comparisons are separately retained in paired_comparisons.csv rather than pooled as duplicates.

| Model | Naming | Pairs checked | H(C), checked | H(C+R), checked | Complete H change |
|---|---|---:|---:|---:|---:|
| qwen3.8-27b | fixed | 20/20 | 100.0% | 94.7% | -5.3 pp |
| qwen3.8-27b-short | fixed | 20/20 | 94.7% | 100.0% | +5.3 pp |
| qwen3.8-27b-thinking | fixed | 20/20 | 100.0% | 100.0% | +0.0 pp |
| qwen3.8-27b-thinking | free | 20/20 | 100.0% | 88.9% | -11.1 pp |

For the thinking model, the free-minus-fixed difference in C-to-C+R H change is -11.1 percentage points. Starting shape quality differs, and there is only one matched batch per arm; this does not isolate a causal naming effect.

Author decisions across these separately recorded C+R conditions: keep = 67, rejected = 14, revised = 16. Per-condition counts are in revision_summary.csv.

The complete request ledger additionally retains 75 author requests without an associated candidate/choice judgement. They are uncheckable in both request summaries, rather than disappearing from the request denominator. Saved no-request opportunities are retained too; this is not an exhaustive set of hypothetical requests.

Of 16 accepted revisions, 12 fixed revisions have matching saved held-out tests; 4 revisions lack checkable matching tests. Before/after comparison tracks the active bundle, including successive accepted revisions on the same problem.

| Model | Checked revisions | Improved test decisions | Regressed test decisions |
|---|---:|---:|---:|
| qwen3.8-27b | 3 | 0 | 0 |
| qwen3.8-27b-short | 8 | 53 | 2 |
| qwen3.8-27b-thinking | 1 | 0 | 0 |

These are test-decision transitions per revision, not unique repaired rules or proof that feedback caused improvement. Operational request counts are in request_summary.csv; controlled candidate-specific request classification is available for converted fixed-vocabulary candidates in controlled_request_summary.csv; free-vocabulary candidates remain uncheckable. Answer correction and feedback-eligible correction are separate in answer_correction.csv; eligibility requires logged feedback on every subsequent reply. Neither is SHACL repair success.

## Q4: operational own-SHACL versus gold agreement

operational_agreement.csv gives both-pass, both-fail, false-alarm and false-accept counts for each model/variant/wording/condition. False alarms divide by checked Gold-valid RDF finals; false accepts divide by checked Gold-invalid RDF finals. Non-RDF and unchecked finals remain excluded with explicit counts. Own validation used the full answer while gold assignment scoring uses trusted facts, so disagreement alone is not a SHACL-defect label. controlled_agreement.csv additionally checks the identical trusted graph with the current own SHACL for fixed vocabulary. Request checks use the pre-request shapes, not a same-reply accepted revision. Free-vocabulary controlled checks require reviewed full-fact mapping and remain pending.

| Model | Dataset | Variant | Scope | Gold-valid checked | Gold-invalid checked | False alarm | False accept |
|---|---|---|---|---:|---:|---:|---:|
| qwen3.8-27b | results_ac_self | A | operational | 57 | 0 | 0.0% | N/A |
| qwen3.8-27b | results_ac_self | C | operational | 56 | 1 | 0.0% | 0.0% |
| qwen3.8-27b-short | results_ac_self | A | operational | 54 | 4 | 0.0% | 75.0% |
| qwen3.8-27b-short | results_ac_self | C | operational | 48 | 10 | 0.0% | 70.0% |
| qwen3.8-27b-thinking | results_ac_self | A | operational | 60 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_ac_self | C | operational | 60 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_ac_self_free | A | operational | 56 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_ac_self_free | C | operational | 58 | 0 | 0.0% | N/A |
| qwen3.8-27b | results_self | C+R | operational | 9 | 0 | 0.0% | N/A |
| qwen3.8-27b-short | results_self | C+R | operational | 10 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_self | C+R | operational | 10 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_self_free | C | operational | 10 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_self_free | C+R | operational | 8 | 0 | 0.0% | N/A |
| maki-chat | results_stress_free | C | operational | 7 | 1 | 42.9% | 100.0% |
| maki-chat | results_stress_free | C+R | operational | 4 | 2 | 25.0% | 100.0% |
| qwen3.8-27b | results_stress_free | C | operational | 8 | 1 | 0.0% | 100.0% |
| qwen3.8-27b | results_stress_free | C+R | operational | 9 | 0 | 0.0% | N/A |
| qwen3.8-27b-short | results_stress_free | C | operational | 9 | 0 | 0.0% | N/A |
| qwen3.8-27b-short | results_stress_free | C+R | operational | 10 | 0 | 0.0% | N/A |
| qwen3.8-27b | results_ac_self | A | controlled | 57 | 0 | 0.0% | N/A |
| qwen3.8-27b | results_ac_self | C | controlled | 56 | 1 | 0.0% | 0.0% |
| qwen3.8-27b-short | results_ac_self | A | controlled | 54 | 4 | 0.0% | 75.0% |
| qwen3.8-27b-short | results_ac_self | C | controlled | 48 | 10 | 0.0% | 70.0% |
| qwen3.8-27b-thinking | results_ac_self | A | controlled | 60 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_ac_self | C | controlled | 60 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_ac_self_free | A | controlled | 0 | 0 | N/A | N/A |
| qwen3.8-27b-thinking | results_ac_self_free | C | controlled | 0 | 0 | N/A | N/A |
| qwen3.8-27b | results_self | C+R | controlled | 9 | 0 | 0.0% | N/A |
| qwen3.8-27b-short | results_self | C+R | controlled | 10 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_self | C+R | controlled | 10 | 0 | 0.0% | N/A |
| qwen3.8-27b-thinking | results_self_free | C | controlled | 0 | 0 | N/A | N/A |
| qwen3.8-27b-thinking | results_self_free | C+R | controlled | 0 | 0 | N/A | N/A |
| maki-chat | results_stress_free | C | controlled | 0 | 0 | N/A | N/A |
| maki-chat | results_stress_free | C+R | controlled | 0 | 0 | N/A | N/A |
| qwen3.8-27b | results_stress_free | C | controlled | 0 | 0 | N/A | N/A |
| qwen3.8-27b | results_stress_free | C+R | controlled | 0 | 0 | N/A | N/A |
| qwen3.8-27b-short | results_stress_free | C | controlled | 0 | 0 | N/A | N/A |
| qwen3.8-27b-short | results_stress_free | C+R | controlled | 0 | 0 | N/A | N/A |

The agreement table pools available wordings within each listed condition; denominators are summed before computing rates. Wordings are correlated. Per-wording counts and all uncheckable cases remain in CSV.

## Rule violations and retained failures

rule_violation_summary.csv reports Rules 2-7 with actual checked denominators, distinct generated-round/final counts, and overall/feedback-eligible correction. Reused answers on revision-only replies and final-selection copies do not add generated-round counts. Rule 8 decisions are separate in rule8_decisions.csv. Rules 1/9 fact reproduction require a supplementary full-answer view, not these trusted-fact assignment scores. The table shows the leading round-level rule per condition across available wordings; ties retain the lowest rule ID. This is descriptive and is not an independence assumption.

| Dataset | Model | Variant | Leading rule | Round violations / checked | Final violations / checked |
|---|---|---|---:|---:|---:|
| results_ac_self | qwen3.8-27b | A | 3 | 14/75 | 0/57 |
| results_ac_self | qwen3.8-27b | C | 3 | 47/117 | 1/57 |
| results_ac_self | qwen3.8-27b-short | A | 3 | 28/90 | 0/58 |
| results_ac_self | qwen3.8-27b-short | C | 3 | 29/95 | 2/58 |
| results_ac_self | qwen3.8-27b-thinking | A | 4 | 6/66 | 0/60 |
| results_ac_self | qwen3.8-27b-thinking | C | 4 | 1/61 | 0/60 |
| results_ac_self_free | qwen3.8-27b-thinking | A | None (no observed violations) | 0/58 | 0/56 |
| results_ac_self_free | qwen3.8-27b-thinking | C | 4 | 3/61 | 0/58 |
| results_self | qwen3.8-27b | C+R | None (no observed violations) | 0/9 | 0/9 |
| results_self | qwen3.8-27b-short | C+R | None (no observed violations) | 0/10 | 0/10 |
| results_self | qwen3.8-27b-thinking | C+R | None (no observed violations) | 0/10 | 0/10 |
| results_self_free | qwen3.8-27b-thinking | C | None (no observed violations) | 0/10 | 0/10 |
| results_self_free | qwen3.8-27b-thinking | C+R | None (no observed violations) | 0/8 | 0/8 |
| results_stress_free | maki-chat | C | 3 | 7/36 | 0/8 |
| results_stress_free | maki-chat | C+R | 2 | 2/20 | 2/6 |
| results_stress_free | qwen3.8-27b | C | 3 | 9/19 | 0/9 |
| results_stress_free | qwen3.8-27b | C+R | None (no observed violations) | 0/10 | 0/9 |
| results_stress_free | qwen3.8-27b-short | C | 4 | 7/16 | 0/9 |
| results_stress_free | qwen3.8-27b-short | C+R | None (no observed violations) | 0/10 | 0/10 |

| Final status | Count |
|---|---:|
| gold_pass | 543 |
| gold_violations | 19 |
| identity_failure | 11 |
| parse_failure | 8 |
| unsolvable_correct | 579 |
| unsolvable_incorrect | 20 |

Task evaluation has 0 pending final answers. PV2c identity matching now reuses anonymous_book_facts after explicit profile translation; unmatched, missing, extra or changed profiles are failures, not repaired assignments. Free profile mappings have their own scoped evidence review, separate from the earlier placement review. case_metrics.csv and connected/gold_details.jsonl preserve failures. All difficulties are Hard; difficulty effects and independent-repeat variability cannot be estimated. No CQA score or new mapping reliability experiment is included.

## PV2c completion and previous results

The earlier snapshot skipped all PV2c RDF candidates before parsing. This snapshot independently checks those saved answers, including their round history, without generation calls. Original experimental verdicts are comparison evidence and do not replace the new checks. The non-PV2c scores/evidence remain unchanged. [pending_resolution.csv](../pending_resolution.csv) records every formerly pending final and its new status, plus the original scorer's verdict where available. The prior evaluation directory remains intact. Full-fact controlled checks for free naming are still a separate limitation; that does not make its answer-quality scores pending.


| Formerly pending scope | Gold pass | Identity/count failure | Still pending |
|---|---:|---:|---:|
| fixed | 55 | 3 | 0 |
| free | 18 | 2 | 0 |

All 58 fixed outcomes match their original saved task verdicts. The 20 free cases had no saved Gold verdict. The five failures omit a required normal book: Optics in hard_014 (three cases), or InorganicChemistry in hard_016 (two cases). They remain failures rather than becoming invented books or assignments.

## Mapping provenance

The connected run resolved 4 mapping cache keys, with 1 separately reviewed override(s). Call C uses qwen3.5-122b at temperature 0; this run reuses cached mappings and makes no live requests. Placement-scoped reviews do not certify every ontology correspondence. An override preserves the original failed response and is not counted as unaided LLM success. See connected/mapping_registry.json and the separate mapping cache. PV2c profile evidence additionally reviews Book, bookTopic, bookSize, isRare, series, storedOn and size values against the saved source ontology; it does not approve full ontology equivalence. Fixed vocabulary uses identity mapping. normalization_summary.csv counts final RDF candidates entering conversion, including parse/mapping/identity failures and pending cases. UNSOLVABLE and missing answers are separate. A converted wrong placement is a conversion success and an answer failure.

## Files and commands

- [Connected evidence](../connected/REPORT.md), including per-answer/per-final CSVs and Gold graphs.
- [Answer scores](answer_summary.csv) and [all-wording descriptive scores](answer_summary_all_wordings.csv).
- [Matched comparisons](paired_comparisons.csv), [costs](cost_summary.csv) and [agreement](operational_agreement.csv).
- [Controlled agreement](controlled_agreement.csv) and [controlled requests](controlled_request_summary.csv).
- [Independent SHACL tests](shacl_test_results.csv), [per-rule SHACL quality](shacl_rule_quality.csv) and [repairs](revision_heldout_comparison.csv).
- [Rule diagnostics](rule_violation_summary.csv), [decision errors](rule8_decisions.csv), [case ledger](case_metrics.csv).

From the repository root, use new/empty output directories:

```bash
python -m evaluation.evaluation_pipeline --source-ref 17e5621b5ca6f5271cbd2df66a1de988bd6858e5 \
  --results loop_pipeline/results_ac_self loop_pipeline/results_ac_self_free loop_pipeline/results_self loop_pipeline/results_self_free loop_pipeline/results_stress_free \
  --mapping-cache evaluation/results/connected_evaluation_2026-12-09/mapping_cache \
  --output /tmp/latest-connected

python -m evaluation.analyze_saved_evaluation \
  --connected /tmp/latest-connected --output /tmp/latest-analysis
```

Do not add --generate-missing or --run-loop2-model for this offline replay.
