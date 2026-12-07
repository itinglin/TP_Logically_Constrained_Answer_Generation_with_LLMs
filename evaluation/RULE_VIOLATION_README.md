# Loop 2 Rule Violation Analysis

This analysis reads saved answers only. It makes no LLM/API calls and does not
run a generation experiment. Loop 1, Loop 2, the Mapping Generator and the Gold
Checker files are unchanged. Standard-library CSV output uses existing RDFLib
and pySHACL dependencies from `requirements.txt`.

## Repository inspection

The requested `loop_pipeline/results_ac/` is absent from the current `main`
worktree. It exists in the locally available `origin/loop2-a-c-revision` snapshot,
commit `6e973a4e63aa7a2f62dd40f64e1cbff1f286aa60`. The analysis reads that commit
through `git archive` into a temporary directory, without switching branches,
fetching remote changes, or modifying source data. The report is limited to this
snapshot; it is not a claim about the latest remote results.

| Input | Actual contents |
| --- | --- |
| `results_ac/<model>/<run>/<problem>/result.json` | Explicit model, case_id, difficulty, loop2_variant, wording variant, rounds, shape_gate, naming, expected_solvable, final answer, final generated-validator result and final Gold result |
| `stats.jsonl` in each problem folder | One record per answer round, answer filename, final flag, generated-validator violations, and feedback received before that answer |
| `<model>_roundN.txt` | Original response for each round; all 1,801 logged round files are available |
| `<model>_raw.txt` | Copy of the latest response; not counted as another answer |
| `problem.txt` | Original prompt; verified against the source revision's original problem loader |
| `result.answer` | Final response, agreeing with the corresponding final round file |
| `result.gold_result` | Existing final Gold check for RDF replies; null for UNSOLVABLE |

There are four models, each with 12 runs and 20 problems per run: 960 problem-runs.
Only Hard is available. Pipeline A hides generated SHACL in the prompt; C shows
it. Both use generated SHACL for feedback. Both use gold-gate, fixed-naming Loop 1
artifacts: these are **upper-bound conditions**, not self-gate main-pipeline data.
The six wordings (`pv1`, `pv2a`, `pv2b`, `pv2c`, `pv3a`, `pv3b`) reuse the same 20
underlying problem instances. They are distinct from the A/C pipeline variants.
There is no Revision result in this snapshot. Twelve `_old_tests` problem-only
folders lack results/answers; they are retained as explicit exclusions.

## Reused Gold checks

The source revision supplies:

- `loop_pipeline/shacl.ttl`: Sprint 1 Gold SHACL.
- `loop_pipeline/pipeline_input/Ontology.ttl`: the reference vocabulary.
- `loop_pipeline/loop_checker.py`: parser, rule/path/shape mapping, Gold rule SHACL
  validation and original-problem fact comparison.
- `loop_pipeline/answer_loop/checking.py`: answer parsing, trusted-decision graph
  construction, and anonymous-book handling for PV2c.
- `loop_pipeline/answer_loop/problems.py::ProblemCase.load`: original facts,
  validated prompt variants and exact-solver verification of solvability labels.

The source commit is used consistently for checker code, original instances and
saved results. The Gold SHACL, reference ontology and Hard CSV also match the
current worktree byte-for-byte. Generated SHACL messages are saved for context,
never counted as independent Gold truth. No new mapping or RDF normalization
component is introduced; existing fixed-vocabulary and PV2c helpers are reused.

Gold shape/path correspondence:

| Rule | Existing Gold evidence |
| --- | --- |
| 1 | BookTopicShape; bookTopic result path |
| 2 | BookShelfShape; storedOn result path |
| 3 | TopicCompatibilityShape |
| 4 | ShelfCapacityShape; capacity result path |
| 5 | BookSizeShape; bookSize/shelfSize paths |
| 6 | RareBookShape; isRare/collection paths |
| 7 | SeriesShape and SeriesShelfShape; series path |
| 8 | No RDF shape: Exact Solver label versus final-line UNSOLVABLE claim |
| 9 | TopicShape/ParentTopic path and compare_topics; Gold TopicHierarchyShape explicitly documents Rule 9 |

`shacl_check` exposes violations and a text validation report containing source
shapes. These reports are preserved in `gold_validation_details.jsonl`. Its
`consistency="python"` mode uses the existing Gold rule shapes, with original
fact/hierarchy comparison in Python. This avoids re-running redundant problem
consistency SPARQL on a trusted graph. Comparable final Rule 2-7 sets are checked
against the already saved Gold result; any disagreement is explicitly reported.

## Two separate views

`trusted_decisions` checks model placements with original problem facts. This
matches the intent of the stored final score. Rules 1 and 9 are not measured
because topic facts and hierarchy are supplied by the checker.

`full_answer` also checks the facts actually written in the RDF answer, using
the existing Sprint 1 fact comparator. It can reveal Rule 1 and 9 errors but can
also be affected by incorrect restated topics/capacities. Fact-consistency errors
remain separate from numbered rules. The two views are never pooled.

Rule applicability comes from the explicit rules file for the recorded
difficulty. Conditional rules with no triggering instance are included when
their checks run; this is validation-suite coverage, not a count of triggering
books. Missing/changed facts can lead to vacuous SHACL targets, so non-rule
consistency failures must also be considered.

Rule 8 is a separate response decision in both views: an incorrect UNSOLVABLE
claim on a solvable problem, or no UNSOLVABLE claim on an unsolvable problem. It
does not check explanation quality. A malformed response can still have an
assessable Rule 8 decision; its RDF rules remain unchecked.

## Run

From the current repository root, using Python 3.11+ with existing requirements:

```bash
python -m evaluation.rule_violation_analysis \
  --git-ref 6e973a4e63aa7a2f62dd40f64e1cbff1f286aa60 \
  --output /tmp/loop2-rule-analysis
```

The output directory must be new or empty. Checking is local and can take several
minutes. Identical Gold input graphs share cached validation results; every
saved answer still has its own output row and counts toward its own episode.

In a checkout that already contains these data and the matching checker code:

```bash
python -m evaluation.rule_violation_analysis --source-root /path/to/checkout \
  --output /tmp/loop2-rule-analysis
```

Rebuild summaries from saved checks without performing Gold validation again:

```bash
python -m evaluation.rule_violation_analysis --summarize-only \
  --output evaluation/results/loop2_rule_violations_6e973a4
```

Offline unit tests:

```bash
python -m pytest -q tests/test_rule_violation_analysis.py
```

## Outputs and metric definitions

- `per_answer_results.csv`: one row per answer **per evaluation view**; 3,602 rows
  represent 1,801 answers. Includes source path, checked and violated rule sets,
  failures, recorded generated feedback, finality and history completeness.
- `rule_violation_summary.csv`: per-rule summary separated by evaluation view and
  experimental condition. No pooling of different gate/naming/validator settings.
- `rule_violation_by_group.csv`: the same metrics by model, A/C variant,
  difficulty or wording. These are separate breakdowns, not additional answers.
- `run_inventory.csv`, `problem_inventory.csv`, `excluded_inputs.csv`: scope audit.
- `REPORT.md`, `gold_validation_details.jsonl`, `analysis_manifest.json`: concise
  interpretation, returned Gold check details, source commit and hashes.

Round counts deduplicate rule IDs within each answer. A final rate's denominator
is `final_checked_count`, not all finals. Parse/missing/vocabulary/identity/checker
failures stay in the output but are not successful or checked RDF answers.

Correction rate uses initially violated episodes with a checked final and complete
history. A single-round violation remains violated; it is not silently discarded.
`feedback_correction_rate` separately requires a later checked final and recorded
feedback for intervening rounds. Initial failures with uncheckable finals remain
visible in `initially_violated_without_checked_final`. Repeated runs stay separate.
Neither correction rate establishes causality or proves that the generated
validator reported the same Gold rule. No missing rule ID is inferred from names
such as `Rule3Shape`. No overall claim is made beyond the observed conditions.
