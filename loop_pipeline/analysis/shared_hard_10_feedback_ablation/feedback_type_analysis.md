# Feedback Type Ablation: Correctness, Repair, and Efficiency

**Data snapshot:** `Answer_Improvements`, commit `f50b208c0a9056cd5f6f6519226484c2e62406ac`. This analysis was prepared on 8 November 2026 from saved experiment logs. 

Raw SHACL and Detailed achieved higher observed final correctness than Minimal. Detailed finished with **44/50 correct answers**, compared with **43/50 for Raw**. This one-answer net difference does not establish general superiority. The strongest trajectory-level evidence concerns repair of graph completeness and fidelity to supplied facts, alongside some assignment-constraint repairs. In three inspected Minimal trajectories, the shelf assignments were already feasible, but required ontology links were omitted. Higher strict graph-validation success should therefore not be interpreted automatically as stronger assignment reasoning. Response-format compliance and the shared UNSOLVABLE confirmation procedure also materially affected outcomes.

## Scope and definitions

The twelve source batches contain **150 complete trajectories and 273 recorded rounds**, with no reported execution errors. Five models each answered the same ten Hard problems (six solvable, four unsolvable) under Minimal, Raw SHACL, and Detailed, with one repetition per condition, temperature 0.7, at most three rounds including the first answer, SHACL checking, and precheck disabled. 

- **SSR:** valid final graphs divided by the six solvable problems per model/condition.
- **UDR:** strictly recognized final UNSOLVABLE answers divided by the four unsolvable problems per model/condition.
- **First-round correctness:** a valid graph on a solvable problem, or a correctly formatted UNSOLVABLE claim on an unsolvable problem. The latter is counted as response-level correctness even when confirmation is still required before termination.
- **Durable repair:** an initially incorrect response followed by a correct final outcome. Repair rate is the number of such trajectories divided by the number initially incorrect.
- **Cumulative terminal success:** trajectories that have stopped with a correct outcome by a given round. This does not select the best intermediate answer.
- **FRR:** strictly recognized false UNSOLVABLE predictions on solvable problems. Misspelled false claims can instead appear as syntax/extraction failures.
- **Calls:** recorded generation responses, one per saved round. Unlogged SDK retries or backend attempts cannot be counted.

Comparisons are paired by model and problem instance, **not by identical initial answer**: the conditions sampled their initial responses independently. A condition's successful first answer is therefore not evidence that its feedback repaired anything.

## 1. Final effectiveness and paired outcomes

Each cell below gives **SSR; UDR**, with denominators six and four respectively.

| Model | Minimal: SSR; UDR | Raw SHACL: SSR; UDR | Detailed: SSR; UDR |
|---|---|---|---|
| maki-chat | 5/6; 3/4 | 6/6; 4/4 | 5/6; 4/4 |
| qwen3.8-27b | 3/6; 4/4 | 6/6; 4/4 | 6/6; 4/4 |
| qwen3.6-36b | 3/6; 0/4 | 5/6; 1/4 | 6/6; 0/4 |
| qwen3.5-122b | 5/6; 4/4 | 5/6; 3/4 | 5/6; 4/4 |
| gemma4-12b | 3/6; 4/4 | 5/6; 4/4 | 6/6; 4/4 |
| **Pooled** | **19/30 (63.3%); 15/20 (75%)** | **27/30 (90%); 16/20 (80%)** | **28/30 (93.3%); 16/20 (80%)** |

Pooled overall correctness was 34/50 (68%), 43/50 (86%), and 44/50 (88%). These totals weight every model equally because each has the same problem counts.

Pairing conditions on each of the fifty model-problem combinations gives:

| Comparison | First condition correct only | Second condition correct only | Same correctness outcome |
|---|---:|---:|---:|
| Minimal vs Raw | 2 | 11 | 37 |
| Minimal vs Detailed | 1 | 11 | 38 |
| Raw vs Detailed | 3 | 4 | 43 |

Raw and Detailed disagree on seven combinations involving only four problem IDs: `hard_006`, `hard_008`, `hard_009`, and `hard_012`. Detailed's pooled advantage is a one-answer net difference across opposing outcomes, not consistent dominance. A single changed result moves a model's SSR by 16.7 percentage points or its UDR by 25 points. These small denominators should accompany any percentage comparison.

## 2. Initial success, durable repair, and rounds

| Feedback | First-round correct | Final correct | Durable repairs among initial errors | Initially correct to final incorrect |
|---|---:|---:|---:|---:|
| Minimal | 32/50 (64%) | 34/50 (68%) | 2/18 (11.1%) | 0 |
| Raw SHACL | 36/50 (72%) | 43/50 (86%) | 8/14 (57.1%) | 1 |
| Detailed | 33/50 (66%) | 44/50 (88%) | 11/17 (64.7%) | 0 |

The solvable and unsolvable subsets show different behavior:

| Feedback | Solvable: first to final | Solvable repair rate | Unsolvable: first to final | Unsolvable repair rate |
|---|---|---:|---|---:|
| Minimal | 18/30 to 19/30 | 1/12 (8.3%) | 14/20 to 15/20 | 1/6 (16.7%) |
| Raw SHACL | 21/30 to 27/30 | 6/9 (66.7%) | 15/20 to 16/20 | 2/5 (40.0%) |
| Detailed | 18/30 to 28/30 | 10/12 (83.3%) | 15/20 to 16/20 | 1/5 (20.0%) |

Raw repaired two initially incorrect unsolvable responses but lost one initially correct response. Its net UDR gain is therefore one problem. Repair rates condition on different initial-error sets; they are descriptive, not controlled estimates of how each feedback would repair an identical erroneous answer.

![Initial correctness retained, durable repairs, and cumulative solvable success](feedback_type_analysis_assets/correctness_and_repair.png)

*Figure 1. Panel A separates first-round correctness retained through termination from initially incorrect trajectories that finished correctly. Panel B counts cumulative valid solutions on the thirty solvable model-problem combinations; valid graphs stop immediately.*

Cumulative successful terminal outcomes across all fifty trajectories per condition were:

| Feedback | By round 1 | By round 2 | By round 3 |
|---|---:|---:|---:|
| Minimal | 18/50 | 33/50 | 34/50 |
| Raw SHACL | 21/50 | 40/50 | 43/50 |
| Detailed | 18/50 | 42/50 | 44/50 |

These terminal counts differ from first-response correctness because correct first-round UNSOLVABLE claims normally require another response before stopping. Most successful correction occurred by round 2. Only Raw added another valid solvable solution in round 3; later additions to the other terminal totals concern unsolvable outcomes or confirmation.

Intermediate correctness must not be substituted for final correctness. Counting any correct response ever observed would give 35, 44, and 44 trajectories for Minimal, Raw, and Detailed, whereas their actual final correct totals are 34, 43, and 44. The difference reflects correct intermediate unsolvable claims that were not retained.

Per-model first/final counts and repair denominators are available in [model_round_metrics.csv](feedback_type_analysis_assets/model_round_metrics.csv). Full derived calculations, paired disagreements, and source-log references are retained in [computed_analysis.json](feedback_type_analysis_assets/computed_analysis.json).

### Methodological note: feedback conditions and shared confirmation

Minimal is an external-feedback condition: for an invalid graph it supplies a failure signal and the shared correction instructions. The pipeline also has a separate branch used by **all** conditions: after a recognized UNSOLVABLE claim, it sends the same neutral confirmation, regardless of whether that claim is correct. This branch takes precedence over mode-specific validator feedback. See [the selection logic][feedback-branch]. The repair counts above remain valid as **condition-level outcomes**, including this shared behavior.

Minimal's only solvable repair, **gemma4-12b on hard_016**, began with an incorrect UNSOLVABLE prediction. The next prompt was "Are you sure? Check again for a valid answer." Gemma then produced a valid graph. This is evidence of recovery after neutral reconsideration, not evidence that Minimal's external failure signal caused that particular repair. See [the actual logged prompt and responses][gemma16-minimal].

The same continuation can lose correctness. **qwen3.5-122b on hard_009 under Raw** correctly answered UNSOLVABLE in round 1, then received the shared confirmation. Its next two responses became repetitive and malformed, each ending with `finish_reason=length` at 16,384 completion tokens; the final outcome was failure. The initial regression occurred before Raw-specific feedback was supplied. See [the first response][qwen35-9-raw-first], [the confirmation and later failure][qwen35-9-raw-later], and [the second-round output][qwen35-9-raw-output]. These observations do not establish that confirmation is uniformly helpful or harmful.

Only 15/50 Minimal, 13/50 Raw, and 17/50 Detailed trajectories received any mode-specific failure feedback. Others stopped on an initial valid graph or continued only through shared confirmation. These details describe the evaluated pipeline; they do not invalidate Minimal as a feedback type or justify changing its scores.

## 3. Findings

### Finding 1: Some strict failures have feasible assignments but incomplete output graphs

**In Xi's Minimal condition, three of the four final failures on solvable problems were caused only by missing required `:ParentTopic` links.** The fourth was Gemma's false UNSOLVABLE answer on `hard_012`.

| Model and problem | Missing relations in the Minimal output | Assignment-only diagnostic |
|---|---|---|
| gemma4-12b, hard_014 | MolecularBiology to Biology | Feasible in rounds 1, 2, and 3 |
| gemma4-12b, hard_017 | OrganicChemistry to Chemistry; InorganicChemistry to Chemistry | Feasible in rounds 1, 2, and 3 |
| qwen3.5-122b, hard_014 | MolecularBiology to Biology | Feasible in rounds 1, 2, and 3 |

For this targeted diagnostic, the saved `:storedOn` assignments were extracted from all nine answers and checked against the **original problem facts and topic hierarchy** using the existing independent [assignment checker][assignment-checker]. All nine passed that checker. The full outputs still failed the established graph-completeness requirement. Diagnostic records, exact missing links, original outcomes, and source-file hashes are saved in [assignment_completeness_diagnostic.json](feedback_type_analysis_assets/assignment_completeness_diagnostic.json). This is a check of three selected trajectories, not a new assignment-only accuracy estimate for the whole experiment.

The omitted topics were not directly used by any book in the respective problem. That makes selective reproduction of only task-relevant topics a plausible explanation for the omission, but the model's internal cause cannot be established from the outputs. The facts were supplied in [Rule 9][rule9], and the [output instructions][output-requirements] explicitly required every Rule 9 topic and parent link. These cases show an LLM output-completeness failure; they do not indicate a missing input relation, an incorrect ontology relation, or an unannounced checker requirement. The official strict outcomes remain unchanged.

The contrast is especially clear for **gemma4-12b on hard_017**:

- All three conditions initially omitted the same two Chemistry parent links.
- Minimal supplied the generic instruction, "Your solution is not valid yet," and the common correction footer. The omissions persisted through round 3.
- Raw's SHACL `Message` fields explicitly named the missing links; Detailed presented the same substantive messages as numbered Topic Hierarchy Consistency violations.
- Raw and Detailed succeeded in round 2 and added the missing `:ParentTopic :Chemistry` triples.

Evidence: [Gemma hard_014 Minimal][gemma14-minimal], [Qwen3.5 hard_014 Minimal][qwen35-14-minimal], [Gemma hard_017 Minimal][gemma17-minimal], [Raw repair][gemma17-raw], [Detailed repair][gemma17-detailed], and [the corrected graph][gemma17-raw-output].

Across all models, thirteen of the sixteen solvable repairs in Raw and Detailed initially involved Topic Hierarchy Consistency violations, and fourteen involved some problem-fact or ontology consistency violation. These counts describe the initial errors in repaired trajectories; they do not establish that every repair changed only ontology triples, nor that every other assignment was already feasible. **The supported finding is that a substantial part of the benefit concerns complete and faithful graph representation, rather than assignment reasoning alone.**

### Finding 2: The observed source of improvement differs by model and feedback condition

The following counts separate successful initial answers from subsequent repairs. Every cell shows **first-round to final solvable success, out of six problems**.

| Model | Minimal | Raw SHACL | Detailed |
|---|---:|---:|---:|
| maki-chat | 5 to 5 | 6 to 6 | 5 to 5 |
| qwen3.8-27b | 3 to 3 | 4 to 6 | 6 to 6 |
| qwen3.6-36b | 3 to 3 | 4 to 5 | 2 to 6 |
| qwen3.5-122b | 5 to 5 | 4 to 5 | 2 to 5 |
| gemma4-12b | 2 to 3 | 3 to 5 | 3 to 6 |

The logs support the following model-specific explanations of the observed changes. They describe recorded error/repair sequences, not intrinsic model abilities or causal effects of feedback on identical initial answers.

- **maki-chat: the best final condition mainly reflects better initial answers.** Raw's six solvable successes were all correct in round 1, and no solvable failure was repaired in any condition. Its perfect Raw result therefore does not demonstrate a Raw-feedback repair advantage. Detailed accurately identified capacity errors on `hard_006`, but the model subsequently made a false infeasibility claim instead of finding a solution; see Finding 3.
- **qwen3.8-27b: Raw shows repair, while Detailed's solvable ceiling is already present before feedback.** Raw repaired two initial failures: missing hierarchy links on [hard_012][qwen38-12-raw] and a capacity-error trajectory on [hard_006][qwen38-6-raw]. The latter passed through a false UNSOLVABLE claim and was solved after shared confirmation in round 3, so that recovery cannot be attributed solely to the Raw report. Detailed's six solvable answers were all correct initially; its final 100% SSR is not evidence of six feedback-driven improvements.
- **qwen3.6-36b: Detailed's four solvable repairs primarily restored required graph information.** All four began with missing hierarchy links; [hard_012][qwen36-12-detailed] also changed shelf S1 from the given Oversized value to Normal. The feedback named those discrepancies, and the next answers passed. Raw repaired one solvable hierarchy omission on [hard_012][qwen36-12-raw]. Separately, strict unsolvable detection remained dominated by response-marker failures (Finding 4). Thus, higher SSR and low UDR concern different failure mechanisms.
- **qwen3.5-122b: Detailed repairs more initial errors but does not improve final solvable success over Minimal or Raw.** All three finish at 5/6, but they start at 5/6, 4/6, and 2/6. Detailed repairs hierarchy omissions on [hard_012][qwen35-12-detailed] and [hard_016][qwen35-16-detailed], and a capacity violation on [hard_014][qwen35-14-detailed]: shelf S6 held four books despite capacity three. Raw repairs hierarchy omissions on [hard_017][qwen35-17-raw]. These are different sampled failures; the larger Detailed repair count does not establish better underlying reasoning. Raw's lower UDR additionally reflects the shared-confirmation regression described in the methodological note.
- **gemma4-12b: informative feedback improves both fact fidelity and, in one trajectory, assignment constraints.** Raw's two solvable repairs both fix missing hierarchy links. Detailed repairs the same omission type, corrects a wrongly reproduced shelf size on [hard_012][gemma12-detailed], and addresses both series-mixing violations and a missing hierarchy link on [hard_014][gemma14-detailed]. In that Detailed trajectory, shelf S4 mixed series books with non-series books; the named feedback was followed by a valid graph. Minimal's only solvable recovery instead followed neutral confirmation. Importantly, the Minimal assignments on hard_014 and hard_017 were already feasible (Finding 1), whereas the independently generated Detailed answer on hard_014 initially contained a series error. The latter cannot be used to claim that Minimal failed to fix that same assignment error.

A relatively strong Minimal first round and a lower final strict score are therefore compatible. Models differ in what they initially omit, and generic retries may preserve a feasible assignment without restoring required background triples. The responsible interpretation is **model-specific observed gains in graph completeness, fact fidelity, assignment repair, or response compliance**, rather than a single claim that one feedback type universally improves reasoning.

### Finding 3: Detailed feedback can be followed by failed repair and a false infeasibility claim

For **maki-chat on hard_006**, the Detailed condition initially violated three shelf-capacity constraints. The feedback accurately named shelves S1, S5, and S6 and their respective overflows. The model then claimed UNSOLVABLE in rounds 2 and 3, incorrectly.

Raw answered this problem correctly in round 1, before receiving any Raw feedback. This is a counterexample to universal Detailed superiority, but it does not establish that Raw feedback caused the better outcome: the conditions began with different answers.

Evidence: [Detailed capacity feedback and false claim][maki6-detailed], [Detailed final answer][maki6-detailed-output], and [Raw first-round success][maki6-raw].

**Observation:** correctly localized violations did not guarantee that the model would find a feasible alternative. **Hypothesis, not established:** the model may have generalized from a failed assignment to a false global infeasibility conclusion. The logs show the transition, not a causal explanation of its internal reasoning.

### Finding 4: Qwen3.6's low UDR includes a substantial response-protocol problem

Qwen3.6 failed strict unsolvable detection in eleven of twelve trajectories across the three conditions. Inspection of those final outputs found alternative or misspelled markers such as `UNSATISFIABLE`, `UNSOLEVABLE`, and `UN SOLVABLE`.

For example, its Detailed answer to **hard_009** describes the conflict between series co-location and incompatible topics, but ends with `UNSATISFIABLE`. The checker requires the prescribed final marker `UNSOLVABLE`; the unrecognized response falls back to graph parsing and is recorded as a syntax failure. All modes explicitly asked for the required marker; feedback did not consistently restore compliance.

Evidence: [the final explanation and alternative marker][qwen36-9-output], [recorded formatting feedback and failure][qwen36-9-detailed], and [the strict marker predicate][marker-predicate].

This outcome measures formal answer compliance as well as infeasibility recognition. It should not be summarized simply as "Qwen3.6 cannot recognize unsolvable problems." Strict scores should remain unchanged; semantic explanations should be discussed separately. This analysis does not create a replacement semantic UDR or validate every infeasibility explanation.

## 4. Failure categories

Using mutually exclusive primary logged categories for final failures:

| Final failure category | Minimal | Raw SHACL | Detailed |
|---|---:|---:|---:|
| Syntax/extraction or response-marker failure | 5 | 5 | 4 |
| Parseable graph with SHACL violations | 8 | 0 | 0 |
| Recognized but incorrect UNSOLVABLE | 3 | 2 | 2 |
| **Total final failures** | **16** | **7** | **6** |

These categories require careful interpretation:

- Syntax-class failures often mean unrecognized prose or answer markers, rather than malformed Turtle graphs. A misspelled false infeasibility claim on a solvable problem may be classified here rather than as strict FRR.
- SHACL violations include fidelity to supplied facts and ontology links, as well as assignment constraints. They are not all errors in shelf allocation.
- Failed repair overlaps these primary categories: sixteen Minimal, six Raw, and six Detailed trajectories were initially incorrect and remained incorrect. Raw additionally had an initially correct trajectory that regressed.
- Feedback-related issues are trajectory-level observations, not a separately counted causal failure class. Shared confirmation, format instructions, and independent initial sampling prevent attribution of every failure to the assigned feedback type.
- Six of the 273 recorded responses ended with `finish_reason=length`, all at 16,384 completion tokens. These are response truncations, not reported API execution errors. The logs do not establish the backend's exact limit configuration.

## 5. Efficiency

All 273 rounds record token usage and client-side LLM latency, with no missing values and consistent prompt-plus-completion token arithmetic. All final trajectories also record problem-level end-to-end time. The table uses recorded generations and accumulated LLM response time; it does not infer unlogged retry attempts or a common wall-clock duration across computers.

| Feedback | Recorded calls | Calls per trajectory | Solvable-task calls per valid solution | Total tokens | Mean accumulated LLM seconds per trajectory |
|---|---:|---:|---:|---:|---:|
| Minimal | 97 | 1.94 | 2.68 | 854,809 | 43.4 |
| Raw SHACL | 87 | 1.74 | 1.52 | 730,121 | 42.2 |
| Detailed | 89 | 1.78 | 1.54 | 699,312 | 38.1 |

Solvable-task calls per valid solution includes the cost of unsuccessful solvable trajectories: 51/19 for Minimal, 41/27 for Raw, and 43/28 for Detailed. Total tokens include prompt and completion tokens, including accumulated conversation history.

![Recorded call efficiency, including failed solvable trajectories](feedback_type_analysis_assets/call_efficiency.png)

*Figure 2. Left: recorded generation calls divided by all fifty trajectories per condition. Right: calls spent on all solvable trajectories divided by the number ending in a valid solution. The right panel includes failed attempts, rather than selecting only successful trajectories.*

Minimal's shorter feedback did not yield lower observed total usage: unsuccessful retries offset that advantage. Across all problem types, calls per final correct answer were 2.85 for Minimal, 2.02 for Raw, and 2.02 for Detailed.

Successful-solvable trajectories alone averaged 1.05, 1.26, and 1.36 rounds respectively. This conditional average favors Minimal because almost all its successful graphs were already correct in round 1; it excludes the cost of its more numerous failures. It should not replace the amortized metric above.

Several controls matter when interpreting efficiency:

- Twenty Minimal, twenty Raw, and eighteen Detailed calls followed the shared confirmation prompt. The remaining mode-specific follow-up calls numbered 27, 17, and 21.
- Valid graphs stop immediately; correct unsolvable responses usually require two rounds. Round counts therefore reflect problem type and confirmation, not just repair effort.
- Detailed's lower pooled token total mainly reflects fewer completion tokens. Raw and Detailed's aggregate prompt-token totals were nearly identical: 425,224 and 425,993.
- Efficiency was not uniformly better for Detailed. Gemma used 79,914 tokens with Raw versus 90,511 with Detailed, and accumulated 250.27 versus 326.16 LLM seconds respectively.
- The models ran on separate computers at different times with different concurrency and potentially different server queues. Latencies are recorded observations, not a controlled model-speed or feedback-speed comparison.

## 6. Limitations and Sprint 1 implications

The evidence supports describing named validator feedback as useful for interactive correction of complete RDF answers, especially graph completeness and fidelity to supplied facts, with some observed assignment-constraint repairs. A feasible shelf assignment and an incomplete RDF graph can coexist: the strict task requires both a valid assignment and a complete representation. This explains the apparently conflicting observations about strong Minimal first answers and weaker final strict scores. It does not support a universal Raw-versus-Detailed ranking or a broad claim that verbalized feedback improves logical reasoning.

The principal limitations are:

1. One repetition and ten unique Hard problems, with only six solvable and four unsolvable cases per model/condition. Model-problem combinations are not fifty independently sampled problem instances.
2. Independently sampled initial answers. Some final differences already existed before any feedback, and repair rates condition on different initial-error sets.
3. Shared headers, correction footers, format hints, and neutral UNSOLVABLE confirmation. Raw already contains human-readable SHACL messages, so the contrast with Detailed includes report presentation and metadata, not simply absence versus presence of natural language.
4. Protocol-sensitive evaluation. Strict UDR and FRR do not directly measure the correctness of every natural-language infeasibility explanation.
5. The additional batch was selected after observing the first batch, although the case-selection rule did not use individual model outcomes. Treat the combined results as exploratory.
6. Separate run times, computers, and concurrency. Token usage and response latency are logged, but causal efficiency claims are unsupported.
7. Guotao's raw logs do not record an execution Git commit or controlled seed; those details are not verifiable from those logs. Publication commits and logged model/settings information are preserved separately in the source index.

For Sprint 1, retain strict SSR and UDR and the original logs. Report the three-case assignment diagnostic as explanatory evidence, not as a replacement score. Distinguish initial success from repair, graph-completeness restoration from assignment repair, and condition-level outcomes from the prompts actually received; disclose protocol failures and confirmation behavior. No additional inference is necessary to report these observations accurately. UDR-R remains pending because no validated ground-truth reason taxonomy is available.

## Conclusion suitable for the Sprint 1 report

> On this exploratory ten-problem benchmark, Raw SHACL and Detailed feedback achieved higher final strict correctness and more successful repairs than Minimal feedback, while differing by only one correct final answer overall. The source of improvement varied by model: some conditions began with correct answers, whereas others repaired missing ontology links, incorrectly reproduced facts, or assignment-constraint violations. In three inspected Minimal trajectories, feasible shelf assignments failed strict validation because required background triples were omitted. These gains therefore partly reflect improved graph completeness rather than stronger assignment reasoning. Together with response-protocol failures and the effects of shared confirmation, the findings support informative validator feedback for producing complete, valid RDF answers, but do not establish the general superiority of Raw or Detailed.

## Supporting materials

- [Existing combined results and source index](summary.md)
- [Source experiment folders](sources.md)
- [Per-model round metrics](feedback_type_analysis_assets/model_round_metrics.csv)
- [Full derived calculations and evidence references](feedback_type_analysis_assets/computed_analysis.json)
- [Targeted assignment-versus-completeness diagnostic](feedback_type_analysis_assets/assignment_completeness_diagnostic.json)
- [Correctness/repair figure PDF](feedback_type_analysis_assets/correctness_and_repair.pdf)
- [Call-efficiency figure PDF](feedback_type_analysis_assets/call_efficiency.pdf)

The supporting metrics were calculated from saved round records. Repository source reports and raw experiment files were read-only throughout this analysis. The figures and metric files were copied from the temporary analysis directory for stable repository-relative references. Do not run `build_report.py` merely to view this document: that script regenerates the separate combined-results reports, including the previously reviewed `summary.md`.

[gemma17-minimal]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_minimal_rep01_20261107T222948Z_6cc25362/stats.jsonl#L12
[gemma17-raw]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_raw_rep01_20261107T222948Z_6cc25362/stats.jsonl#L10
[gemma17-detailed]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_detailed_rep01_20261107T222948Z_6cc25362/stats.jsonl#L13
[gemma17-raw-output]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_raw_rep01_20261107T222948Z_6cc25362/answers/hard_017_gemma4-12b_round2.txt#L118
[gemma16-minimal]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_minimal_rep01_20261107T222948Z_6cc25362/stats.jsonl#L10
[maki6-detailed]: ../../results/2026-11-07_2301_baseline_shacl_feedback_detailed/stats.jsonl#L7
[maki6-detailed-output]: ../../results/2026-11-07_2301_baseline_shacl_feedback_detailed/answers/hard_006_maki-chat_round3.txt
[maki6-raw]: ../../results/2026-11-07_2256_baseline_shacl_feedback_raw/stats.jsonl#L5
[qwen36-9-output]: ../../results/2026-11-07_2345_feedback_ablation_guotao_hard5v2_detailed_rep1/answers/hard_009_qwen3.6-36b_round3.txt#L32
[qwen36-9-detailed]: ../../results/2026-11-07_2345_feedback_ablation_guotao_hard5v2_detailed_rep1/stats.jsonl#L8
[marker-predicate]: ../../loop_checker.py#L134
[qwen35-9-raw-first]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_raw_rep01_20261107T222948Z_6cc25362/stats.jsonl#L3
[qwen35-9-raw-later]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_raw_rep01_20261107T222948Z_6cc25362/stats.jsonl#L11
[qwen35-9-raw-output]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_raw_rep01_20261107T222948Z_6cc25362/answers/hard_009_qwen3.5-122b_round2.txt

[feedback-branch]: ../../answer_generation.py#L487
[assignment-checker]: ../../../Problem_instance_generator/solver.py#L57
[rule9]: ../../pipeline_input/rules_hard.txt#L59
[output-requirements]: ../../answer_generation.py#L48
[gemma14-minimal]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_minimal_rep01_20261107T222948Z_6cc25362/stats.jsonl#L7
[qwen35-14-minimal]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_minimal_rep01_20261107T222948Z_6cc25362/stats.jsonl#L18
[qwen38-12-raw]: ../../results/2026-11-07_2256_baseline_shacl_feedback_raw/stats.jsonl#L20
[qwen38-6-raw]: ../../results/2026-11-07_2256_baseline_shacl_feedback_raw/stats.jsonl#L3
[qwen36-12-detailed]: ../../results/2026-11-07_2301_baseline_shacl_feedback_detailed/stats.jsonl#L27
[qwen36-12-raw]: ../../results/2026-11-07_2256_baseline_shacl_feedback_raw/stats.jsonl#L28
[qwen35-12-detailed]: ../../results/2026-11-07_2229_feedback_ablation_xi_detailed_rep01_20261107T212912Z_0c618d28_restart/stats.jsonl#L17
[qwen35-16-detailed]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_detailed_rep01_20261107T222948Z_6cc25362/stats.jsonl#L16
[qwen35-14-detailed]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_detailed_rep01_20261107T222948Z_6cc25362/stats.jsonl#L14
[qwen35-17-raw]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_raw_rep01_20261107T222948Z_6cc25362/stats.jsonl#L17
[gemma12-detailed]: ../../results/2026-11-07_2229_feedback_ablation_xi_detailed_rep01_20261107T212912Z_0c618d28_restart/stats.jsonl#L8
[gemma14-detailed]: ../../results/2026-11-07_2330_feedback_ablation_xi_hard5v2_detailed_rep01_20261107T222948Z_6cc25362/stats.jsonl#L9
