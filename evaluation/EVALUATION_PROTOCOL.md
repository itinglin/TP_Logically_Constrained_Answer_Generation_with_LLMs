# Sprint 2 evaluation: questions, metrics and pipeline


## 1. Questions, metrics and what the scores mean

| Question | Comparison and metrics | Why these metrics answer the question |
|---|---|---|
| Q1. Can Loop 1 generate ontology and SHACL that pass its own tests without gold? | Compare free/fixed naming within the same gate. Report self-test verified runs / attempted runs, rounds, independent per-rule test accuracy, rule coverage and false acceptance/rejection. | Self-test success measures convergence. Independent tests reveal whether passing its own tests also means enforcing the intended rules. These are separate findings. |
| Q2. Does showing SHACL help the answering model? | Pair A and C on the same problems and starting shapes. Compare As, Au, H_answer, rounds, tokens and time. | The quality difference measures the benefit of showing SHACL; the cost difference measures the extra effort. Keep other settings matched. |
| Q3. Are revision requests appropriate, and do revisions fix SHACL? | Compare C+R with C for answer quality and cost. Count right, unneeded, missed and uncheckable requests; revised/kept/rejected outcomes. Compare the same independent SHACL tests before/after revision, including regressions. | Request judgements assess whether revision was warranted. Before/after tests assess repair. A revision being accepted, or an answer improving, does not by itself prove SHACL was repaired. |
| Q4. Does own SHACL agree with gold on final answers? | Report a 2x2 verdict table, false-alarm rate and false-accept rate on paired, checkable RDF finals. Also use equivalent trusted facts when attributing errors to SHACL. | The table reveals mistaken acceptance and rejection. Controlled checks separate SHACL defects from differences in the facts restated by the answer model. |
| Q5. Is revision more useful when the schema is unknown? | Report Q3 metrics separately for free/fixed naming. Compare the C-to-C+R change in H_answer and cost within each setting, then compare those changes. | This compares the added value of revision, rather than groups with different starting quality. Missing comparison arms make this conclusion unavailable. |

### Quantitative answer score: harmonic mean 

Use the framework's answer-quality score as the headline result:

- **As** = correct answers to solvable problems / all attempted solvable problems.
- **Au** = correct UNSOLVABLE decisions / all attempted unsolvable problems.
- **H_answer** = 2 × As × Au / (As + Au).

The harmonic mean gives a low score when either ability is weak. A model cannot
score well by always returning RDF or always returning UNSOLVABLE. For example,
As = 0.90 and Au = 0.50 give H_answer = 0.643; this is an illustration, not an
experiment result. Report As and Au alongside H_answer so the weakness is visible.
Also report overall accuracy: correct finals / all attempted problems.

Set H_answer to zero if both rates are zero. If either solvability group is
absent, its rate and H_answer are unavailable. This is not precision/recall F1.
Scores range from 0 to 1 and may be displayed as percentages. The connected
runner's CSV columns S, U and H correspond to As, Au and H_answer, subject to
the checked-denominator distinction below.

### Quantifying SHACL quality separately

Use independent cases with known valid/invalid assignments, including negatives
for each applicable RDF rule. Reuse the same suite before and after revision.

| Metric | Definition |
|---|---|
| False rejection / false alarm | Gold-valid cases rejected by own SHACL / checked Gold-valid cases |
| False acceptance | Gold-invalid cases accepted by own SHACL / checked Gold-invalid cases |
| Per-rule test accuracy | Correct validity decisions on tests labelled for rule i / checked tests for rule i |
| Strict rule coverage | Rules passing every required independent test / rules with a complete evaluable suite |
| Test availability | Rules with a complete evaluable suite / applicable RDF rules |
| Syntax validity | Syntactically valid generated SHACL artifacts / generated SHACL artifacts |

A possible secondary summary is **H_SHACL = HM(valid acceptance, invalid
rejection)**, where valid acceptance = 1 − false-rejection rate and invalid
rejection = 1 − false-acceptance rate. It penalizes both always-pass and
always-fail checkers. This is a proposed project summary, not an implemented
metric or a claim of logical equivalence. Apply the same zero/missing-group
rules as H_answer, and retain individual rates and sample counts.

For Q4, first report the actual saved loop verdict versus independent gold
answer scoring. That is operational agreement. Only a comparison on semantically
equivalent trusted facts supports attributing disagreement to SHACL itself.
UNSOLVABLE and parse failures do not receive invented SHACL verdicts.

### Revision and rule-level diagnostics

For a candidate-specific, controlled revision judgement:

- **Right request:** revision requested when own SHACL and gold disagree.
- **Unneeded request:** revision requested when they agree on that candidate.
- **Missed request:** no revision requested when they disagree.
- **Uncheckable:** no associated candidate or reliable paired verdict.

Report these counts and their checked denominators. They describe the triggering
candidate, not every possible defect in the shapes. Existing operational request
records are a starting point, not yet this controlled assessment. Successful
repair requires a corrected verdict on the triggering case and independent
before/after evidence; report newly introduced failures separately.

Rule violation rate(i) = answers violating rule i / answers actually checked for
rule i. Count a rule once per answer, regardless of validation-message count.
Rule 8 concerns UNSOLVABLE decisions and is judged by the exact solver, separately
from RDF rule rankings. Primary assignment scoring uses trusted facts; full-answer
consistency, especially restated facts relevant to Rules 1/9, is supplementary.

One score only (decided 2026-12-13): the mapped placements plus the trusted problem facts, checked
by the Gold SHACL. Facts an answer restates are not scored. Loop 2 with free naming is mapping-first:
answers give a mapping and their placements only, and the loop adds the problem facts itself.
The earlier strict restated-fact score was removed; its last results stay in the
[2026-12-13 integrated report](results/evaluation_2026-12-13_latest/REPORT.md).

Keep overall first-to-final answer correction separate from feedback-eligible
correction. Both use initially incorrect problem-runs with evaluable first and
final answers; the feedback-eligible denominator additionally requires usable
feedback after the first answer. A per-rule correction rate is a separate view.
Do not replace a failed first answer with the first parseable answer.

### Final result: a scorecard with evidence

The main result is **H_answer with As/Au**, accompanied by SHACL error rates,
revision behaviour, rule violations, mapping reliability and cost. H_SHACL is an
optional proposed secondary score. Do not combine tokens, runtime and correctness
in one harmonic mean: they have different units and meanings.

Report each score with sample counts and evaluation coverage. Malformed RDF,
missing required answers and invalid explicit instance IDs are unsuccessful
responses. Mapping/tooling failures remain uncheckable, not automatically wrong
answers. When cases are pending, full-denominator accuracy is unknown; label
available-case scores conditional. The current connected runner reports checked
denominators with coverage, so aggregation must preserve this distinction.

Final deliverables are case-level CSVs, grouped metric tables and an English
REPORT.md answering Q1-Q5. Keep all failed cases. Cost includes calls, input/output
tokens and runtime; separate shared Loop 1/Call C costs from per-problem Call B
and revision costs. Do not charge a cached mapping again for every problem.
Report normalization success as converted answers / attempted RDF conversions,
including failed mapping/parse/identity cases in the attempt ledger. An incorrect
but successfully converted placement is an answer failure, not a conversion failure.

## 2. Evaluation pipeline and how the variants connect

### Experimental pipelines being compared

| Condition | How answers are generated and checked inside the experiment |
|---|---|
| A | The answer prompt hides SHACL; generated SHACL still checks answers and supplies feedback. |
| C | The answer prompt shows SHACL; the same starting shapes check answers. |
| C+R | C with revision requests enabled; accepted revisions can change the checking shapes. |
| Gold-check upper bound / Python baseline | Reference SHACL or the independent Python judge checks answers. Keep these separate from generated-SHACL conditions. |

**Variant C is not Call C.** Variant C changes what the answering model sees;
Call C is the independent ontology-mapping call used for evaluation.

Loop 1 gates are syntax, self and gold; naming is fixed or free. These settings,
plus model, difficulty, wording, repetition and starting shape bundle, identify
the experimental condition. Do not pool upper bounds, stress tests and self-gate
results into an unlabeled overall result. For Q5, a missing fixed/self-gate C
arm cannot be replaced with a gold-gate C run. Compare the C-to-C+R improvement
within each naming setting; different starting shape quality remains a confound.

### Models and settings

- **Call A / revision A':** use the synthesis model recorded in each run.
- **Call B:** use the answering model recorded in each run. These experiments
  compare models; the evaluator must not relabel them all as one model.
- **Evaluation Call C:** currently `qwen3.5-122b` through the existing MAKI wrapper,
  temperature 0.0, maximum 16,384 output tokens, timeout 180 seconds; see
  [mapping.toml](configs/mapping.toml). This is a provisional mapper, not a proven
  universally best model. Reuse an exact-input cached mapping where available.
- **RDF conversion, gold validation and aggregation:** deterministic Python,
  RDFLib, SPARQL and existing validators/solver; no additional LLM judge.

Read actual Loop 1/2 temperatures, round limits and model IDs from saved configs
and logs. The slide's example settings do not override recorded settings.

The setting J held-out experiment uses the legacy independent namespace/terms
Call C artifacts described in [MAPPING_FIRST.md](MAPPING_FIRST.md). Their actual
temperature is not recorded. The v2 configuration and prompt below describe
the earlier evaluation and new v2 calls, not retroactive settings for that run.

For Call C, the versioned system prompt is [call_c_v2.txt](prompts/call_c_v2.txt).
Its recorded SHA256 is `7d6fbb13a868c57a82aaf865709a3b92ae3df2b7e085bf4185d6d8ded1fa575f`.
The user prompt is JSON with the source/reference term inventories and source
SHACL; it contains no expected mappings or Gold answer labels. Each request asks
for full-URI class/property/individual mappings, same/inverse direction and
explicit uncertain/unmapped decisions rather than guessed targets.
See [the complete Call C method](CALL_C_METHOD.md) for all settings, full system
prompt and exact message construction. Published reports link to each archived
messages.json. This analysis reused cached requests and made no new Call C calls.

### From saved artifacts to comparable scores

| Step | Input and operation | Output |
|---|---|---|
| 1. Inventory | Pin a repository/data snapshot. Read run metadata, every answer round, feedback, revisions, final selections and costs. Preserve repeats and failures. | A ledger of problem-runs and valid comparison groups. |
| 2. Resolve mapping | For free naming, Call C reads the exact source ontology and SHACL plus reference concepts. It returns full-URI class/property/individual correspondences, direction and abstentions. Validate structure, URI membership, coverage and term kinds. Fixed reference vocabulary uses identity mapping. | Validated mapping.json or an explicit mapping failure. Cache by exact inputs, prompt and model settings. |
| 3. Parse and transform RDF | Reuse the source experiment's parser and identity checks. RDFLib reads the answer; SPARQL CONSTRUCT extracts the mapped placement predicate, reversing subject/object for inverse properties. Align book/shelf IDs with the original problem. | Reference-vocabulary placement triples. Preserve missing/multiple placements; reject unknown identities. |
| 4. Check answer quality | Add trusted facts from the original problem to mapped placements. Run the existing gold SHACL. Check UNSOLVABLE independently with the exact solver/problem label. | Independent correctness, violated rules or explicit failure status for every answer/final. |
| 5. Check SHACL/revisions | Compare saved loop verdicts with gold for Q4. Use independent valid/invalid tests on equivalent facts for controlled SHACL quality and before/after repair tests. | Agreement counts, per-rule behaviour, request judgements and repair/regression evidence. |
| 6. Aggregate | Group by condition; pair compatible A/C/C+R cases. Compute Part 1 metrics and join logged costs. | Metric tables, comparison deltas, coverage/failures and Q1-Q5 conclusions. |

The transformed RDF is an **evaluation graph**, not a newly generated gold answer.
Only placements come from the model; books, shelves, capacities and other facts
come from the problem. Any valid allocation may pass. Conversion does not fill
missing placements or repair incorrect answers, and it does not feed gold facts
back into Loop 1/2.

Restated facts are not scored under the current one-score protocol. Raw RDF is
preserved for audit; Gold receives only independently mapped placements plus
trusted facts. The earlier strict audit remains historical evidence only.

An answer must use its generation-time ontology mapping; its loop verdict may
use a later accepted SHACL version. Track both. Do not apply a revised vocabulary
retroactively to older answers. Shape-to-rule indexing uses explicit annotations
where available; it neither guesses missing rule IDs nor proves rule correctness.

### Existing connection and remaining analysis

The optional connected evaluator (`evaluation_pipeline.py`, see [README.md](README.md)) already joins
[Call C](call_c.py), [RDFLib/SPARQL conversion](rdf_placements.py) and the existing
gold/solver checks through [evaluation_pipeline.py](evaluation_pipeline.py).
It operates after saved experiments and has an optional run-then-evaluate hook;
the normal generation pipeline remains unchanged.

| Output | Status and purpose |
|---|---|
| per_answer_results.csv / per_final_results.csv, gold_details.jsonl | Existing answer/final evidence, versions and failures. |
| summary.csv, mapping_registry.json and mapping cache | Existing answer summaries and mapping provenance, including separate reviewed overrides. |
| choice_results.csv / revision_results.csv | Existing operational request/trigger records; controlled repair tests remain to be consolidated. |
| SHACL, rule and cost summary tables | Reuse existing SHACL/rule tools; consolidate independent tests, correct denominators and logged costs. H_SHACL is proposed only. |
| REPORT.md | Explain Q1-Q5 using tables, comparison scope, failed cases and limitations. |

Mapping precision/recall/F1 requires independently specified expected mappings.
Structural validity alone is not semantic correctness; reviewed overrides remain
separate from unaided LLM successes. Query-based CQA evaluation is a later study,
not part of this first Q1-Q5 analysis.

After agreement, first inventory updated results and identify missing comparison
arms. Then evaluate available cases and produce the report under this protocol.
New analysis must not silently launch paid mapping calls or overwrite original
artifacts. Independent SHACL tests and controlled repair assessment may need
additional offline work; the existing connection alone does not establish that
every Q1-Q5 metric is already available.
