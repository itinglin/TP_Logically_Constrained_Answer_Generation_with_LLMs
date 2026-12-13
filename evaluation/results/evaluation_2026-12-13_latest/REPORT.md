# Sprint 2 integrated evaluation: latest saved experiments

Combines 1180 previously audited problem-runs with **551 newly replayed results**: 1731 problem-runs in 89 run folders over the same 20 underlying Hard problems. Wordings/runs are correlated, not independent problem samples.

Old snapshot: `17e5621b5ca6f5271cbd2df66a1de988bd6858e5`; new experimental snapshot: `ce2540f3216287788af7a3fc76bfc3ee5b03ad85`. Original artifacts and published scores are preserved. No new paid calls or generation experiments. The old 960 gold-gate A/C upper-bound cases stay separate in their original report. The new held-out problem files and prompt-v3 code are not completed experiments in these result roots.

## New data and scoring coverage

| Dataset / cohort | Problem-runs | Run folders | Partial run folders |
|---|---:|---:|---:|
| results_cross_validator / llm_shacl | 60 | 3 | 0 |
| results_cross_validator / owl_int | 60 | 3 | 0 |
| results_owl_int_free / results_owl_int_free | 368 | 20 | 2 |
| results_owl_int_stress_free / results_owl_int_stress_free | 63 | 4 | 1 |

All partial runs are retained in descriptive summaries. Pairwise comparisons use complete observed 20-problem panels to avoid selecting one of several repeated partial attempts. No condition is pooled across verification status, shape bundle, model, naming, variant or source snapshot.

Call C: **qwen3.5-122b, temperature 0, maximum 16,384 output tokens**. Original caches for three owl2shacl ontologies were recovered from `origin/loop1-owl2shacl`, commit `694e778d`, rather than generated again. Input hashes/configuration and scoped correspondence checks are applied. The original failed maki full mapping remains failed; its usable operational correspondences are logged as automatic scoring projections, not full OWL equivalence or human overrides. One revised ontology is RDF-isomorphic to its initial ontology; the opt-in scoped reuse transfers its ontology correspondences, with no shape-to-rule transfer or new full-bundle certification. See [the exact Call C method](../../CALL_C_METHOD.md) and [mapping registry](mapping_registry.json).

Assignment quality uses mapped placements plus trusted problem facts and the existing Gold SHACL. UNSOLVABLE uses the exact solver. Strict quality additionally checks restated facts, hierarchy and invented entities before projection. Missing mappings remain unknown, not zero scores. As/Au are solvable/unsolvable accuracy; H is their harmonic mean. H_complete is unavailable when any outcome is pending. All CSVs retain checked denominators and coverage.

| New cohort | Model | Variant | Score | Attempts | Checked (S/U) | As checked | Au checked | H complete | Pending |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| llm_shacl | maki-chat | C | assignment | 60 | 60 (30/30) | 83.3% | 96.7% | 89.5% | 0 |
| llm_shacl | maki-chat | C | strict | 60 | 60 (30/30) | 76.7% | 96.7% | 85.5% | 0 |
| owl_int | maki-chat | C | assignment | 60 | 60 (30/30) | 90.0% | 83.3% | 86.5% | 0 |
| owl_int | maki-chat | C | strict | 60 | 60 (30/30) | 90.0% | 83.3% | 86.5% | 0 |
| results_owl_int_free | maki-chat | C | assignment | 120 | 120 (60/60) | 86.7% | 93.3% | 89.9% | 0 |
| results_owl_int_free | maki-chat | C | strict | 120 | 120 (60/60) | 81.7% | 93.3% | 87.1% | 0 |
| results_owl_int_free | maki-chat | C+R | assignment | 63 | 63 (33/30) | 90.9% | 100.0% | 95.2% | 0 |
| results_owl_int_free | maki-chat | C+R | strict | 63 | 63 (33/30) | 90.9% | 100.0% | 95.2% | 0 |
| results_owl_int_free | qwen3.8-27b-thinking | C | assignment | 120 | 120 (60/60) | 91.7% | 100.0% | 95.7% | 0 |
| results_owl_int_free | qwen3.8-27b-thinking | C | strict | 120 | 120 (60/60) | 85.0% | 100.0% | 91.9% | 0 |
| results_owl_int_free | qwen3.8-27b-thinking | C+R | assignment | 65 | 65 (35/30) | 94.3% | 100.0% | 97.1% | 0 |
| results_owl_int_free | qwen3.8-27b-thinking | C+R | strict | 65 | 65 (35/30) | 94.3% | 100.0% | 97.1% | 0 |
| results_owl_int_stress_free | qwen3.8-27b | C+R | assignment | 63 | 63 (33/30) | 84.8% | 100.0% | 91.8% | 0 |
| results_owl_int_stress_free | qwen3.8-27b | C+R | strict | 63 | 63 (33/30) | 84.8% | 100.0% | 91.8% | 0 |

New final fact audits: {'pass': 249, 'not_applicable': 269, 'fail': 14, 'not_checked': 19}. Strict scoring rejects 9 assignment successes; 0 new strict outcomes are pending. The previous 15 unknown strict outcomes remain unknown in the combined ledger; the historical assignment scores are unchanged.

## Q1: self-test success and independent rule quality

The earlier [Q1-Q5 report](../evaluation_2026-12-11_17e5621b_pv2c/analysis/REPORT.md) retains the fixed/free LLM-written-SHACL comparison and available held-out rule tests. The new owl2shacl runs use free naming: maki-chat and thinking bundles are self-verified; qwen3.8-27b is explicitly an unverified stress condition. Self verification does not establish Gold rule correctness. new_loop1_bundles.csv records available independent tests; missing tests do not become zero rule quality.

### Additional Loop 1 natural-language-feedback experiments

Branch `origin/loop1-nl-gate-feedback`, commit `435a3fb7ba749ed41b59ca71683a083fd2ee27f5`, publishes **721 synthesis records** (722 CSV lines including the header), with 670 verified flags and 51 non-verified/error flags. These are separate Loop 1 records, not additional Loop 2 answers. The flat export does not identify gate or naming, and some older token/time fields are zero. Its verified flags must not be relabelled as self-gate success, independent Gold rule correctness or confirmed zero cost without matching experiment metadata.

[Raw export](loop1_all_runs_flat.csv), [baseline summary](loop1_baseline_summary.csv), [full-history summary](loop1_histfull_summary.csv) and [cross-rephraser summary](loop1_crossreph_summary.csv) are preserved separately. The study is relevant to Loop 1 feedback/efficiency; it supplies no new paired Loop 2 A/C/C+R result or independent Rules-OK-versus-Gold metric in this export.

## Q2: showing SHACL (A versus C)

The prior matched six-wording A/C results are preserved in score_summary.csv and the earlier Q1-Q5 report. The new owl2shacl and cross-validator runs have no A arm, so they cannot establish an additional A-versus-C effect. They must not be substituted into the earlier A/C pairs.

| Existing A/C cohort | Model | Score | H(A) complete | H(C) complete |
|---|---|---|---:|---:|
| results_ac_self | qwen3.8-27b | strict_task_correct | 94.7% | 89.0% |
| results_ac_self | qwen3.8-27b | task_correct | 97.4% | 93.3% |
| results_ac_self | qwen3.8-27b-short | strict_task_correct | 90.2% | 82.5% |
| results_ac_self | qwen3.8-27b-short | task_correct | 94.0% | 85.4% |
| results_ac_self | qwen3.8-27b-thinking | strict_task_correct | 95.7% | 96.6% |
| results_ac_self | qwen3.8-27b-thinking | task_correct | 100.0% | 100.0% |
| results_ac_self_free | qwen3.8-27b-thinking | strict_task_correct | 90.9% | 93.8% |
| results_ac_self_free | qwen3.8-27b-thinking | task_correct | 96.6% | 98.3% |

## Q3: revision benefit and cross-validator comparison

The table uses matched complete panels; positive H change favours the right arm. C/C+R use the same starting owl bundle and intersecting wordings. Cross-validator compares maki-chat C with the thinking model's LLM-written versus owl2shacl validators; the answering model is held fixed, but ontologies/validators differ together. These are descriptive, not randomized effects.

| Comparison | Model | Score | Pairs checked | Left H complete | Right H complete | H change | Left-only correct | Right-only correct |
|---|---|---|---:|---:|---:|---:|---:|---:|
| owl_revision | maki-chat | task_correct | 60/60 | 89.5% | 94.7% | +5.2 pp | 0 | 3 |
| owl_revision | maki-chat | strict_task_correct | 60/60 | 89.5% | 94.7% | +5.2 pp | 0 | 3 |
| owl_revision | qwen3.8-27b-thinking | task_correct | 60/60 | 94.7% | 96.6% | +1.8 pp | 0 | 1 |
| owl_revision | qwen3.8-27b-thinking | strict_task_correct | 60/60 | 94.7% | 96.6% | +1.8 pp | 0 | 1 |
| cross_validator | maki-chat | task_correct | 60/60 | 89.5% | 86.5% | -3.0 pp | 6 | 4 |
| cross_validator | maki-chat | strict_task_correct | 60/60 | 85.5% | 86.5% | +1.0 pp | 6 | 6 |

New revision requests: 84; operational judgements: {'right_request': 1, 'uncheckable': 65, 'unneeded_request': 18}. These use explicitly saved pre-revision candidate verdicts paired with independently scored answers. Missing associated candidates remain uncheckable. Missed-request frequency is unavailable when explicit no-request opportunities were not saved; it is not assumed zero. new_request_audit.csv retains every request. new_revision_summary.csv preserves author revised/keep/rejected outcomes.

new_answer_correction.csv keeps overall and feedback-eligible correction separate. Neither correction nor acceptance proves that SHACL was repaired. Independent matching before/after tests are required; their availability is in new_revision_heldout_comparison.csv.

## Q4: own-SHACL versus Gold

new_operational_agreement.csv reports per-condition false alarms and false accepts with Gold-valid/Gold-invalid checked RDF denominators. UNSOLVABLE and parse failures do not receive invented SHACL verdicts. Own validation may use full RDF while assignment Gold uses trusted facts, so disagreement alone is not proof of a SHACL defect. Free-vocabulary controlled full-fact comparisons remain uncheckable in new_controlled_verdicts.csv. upstream_gold_comparison.csv preserves the original saved verdicts and discrepancies without mixing them into the independent scoring denominator.

| New cohort | Model | Variant | False alarms / Gold-valid | False accepts / Gold-invalid |
|---|---|---|---:|---:|
| llm_shacl | maki-chat | C | 0/25 | 0/1 |
| owl_int | maki-chat | C | 0/27 | 0/3 |
| results_owl_int_free | maki-chat | C | 0/52 | 2/4 |
| results_owl_int_free | maki-chat | C+R | 0/30 | 0/0 |
| results_owl_int_free | qwen3.8-27b-thinking | C | 0/55 | 0/0 |
| results_owl_int_free | qwen3.8-27b-thinking | C+R | 0/33 | 0/0 |
| results_owl_int_stress_free | qwen3.8-27b | C+R | 0/28 | 0/0 |

Zero denominators mean unavailable rates. Counts pool wordings descriptively within each condition.

## Q5: revision with an unknown schema

The new owl2shacl runs are free naming only. They add free-schema revision evidence, but no matched fixed-naming owl2shacl C/C+R comparison. They therefore do not isolate a naming effect. The earlier fixed/free analysis remains separately available.

## Diagnostics, costs and limits

new_rule_violation_summary.csv and new_rule_ranking.csv count each Rule 2-7 once per answer, with per-rule checked denominators. Rule 8 decision errors stay in new_rule8_decisions.csv. Restated-fact findings are separate in new_strict_fact_summary.csv; no missing Rule IDs are guessed. new_cost_summary.csv records Call B rounds/tokens/time and revision costs; recovered shared Call C requests are not charged again per answer. Matched token means are also in new_paired_comparisons.csv.

| New cohort | Model | Variant | Leading round rule | Round violations / checked | Final violations / checked |
|---|---|---|---|---:|---:|
| llm_shacl | maki-chat | C | 3 | 20/51 | 0/26 |
| owl_int | maki-chat | C | 3 | 28/60 | 1/30 |
| results_owl_int_free | maki-chat | C | 3 | 21/83 | 1/56 |
| results_owl_int_free | maki-chat | C+R | 4 | 1/31 | 0/30 |
| results_owl_int_free | qwen3.8-27b-thinking | C | none observed | 0/55 | 0/55 |
| results_owl_int_free | qwen3.8-27b-thinking | C+R | 4 | 1/34 | 0/33 |
| results_owl_int_stress_free | qwen3.8-27b | C+R | 4 | 1/30 | 0/28 |

Leading-rule ties select the lowest Rule ID; all rates and correction denominators remain in CSV. No causal feedback conclusion follows from this ranking.

Incomplete runs, uncertain mappings, identity/parse failures and all round histories remain in the ledgers. The same small Hard problem panel and one starting bundle per model limit generalization. No new difficulty comparison, CQA score or causal feedback claim is made. The older summaries under analysis/owl_int_free labelled naming as fixed and treated pending Gold outcomes as zero solved; this report instead uses saved free-naming metadata and explicit pending coverage.

## Evidence and replay

- [All final results](per_final_results.csv), [per-wording scores](score_summary.csv), [descriptive all-wording scores](score_summary_all_wordings.csv), [run inventory](run_inventory.csv).
- [New comparisons](new_paired_comparisons.csv), [raw fact/Gold evidence](new_gold_details.jsonl), [new reply/final ledger](new_per_answer_results.csv), [run provenance](run.json).
- [Previous strict addendum](../strict_facts_2026-12-13/REPORT.md) and [previous Q1-Q5 analysis](../evaluation_2026-12-11_17e5621b_pv2c/analysis/REPORT.md).

See [REPRODUCE.md](REPRODUCE.md) for the exact offline commands. Full RDF artifacts are regenerated locally; raw experiments and historical reports are not rewritten.
