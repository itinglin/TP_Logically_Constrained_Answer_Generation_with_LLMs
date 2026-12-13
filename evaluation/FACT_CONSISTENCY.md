# Strict restated-fact scoring

Policy: `restated_facts_v1`. Implemented in [fact_consistency.py](fact_consistency.py)
and called by the optional [connected evaluator](evaluation_pipeline.py).
Loop 1, Loop 2, the original Gold checker, Call C prompts and mappings are unchanged.

## Two scores

- `task_correct` and `assignment_correct`: the existing assignment-only result.
  Gold checks the mapped placements with trusted problem facts; the exact solver
  checks UNSOLVABLE decisions.
- `strict_task_correct`: assignment correctness **AND** consistency of the facts
  actually restated in the raw RDF. Correct UNSOLVABLE decisions need no RDF audit.

A confirmed answer failure makes the strict result false. If assignment scoring
or a required mapping is unresolved and no failure is established, the strict
result is unknown. Unknown is neither a pass nor an answer error. Strict S/U/H
use their own checked denominators and coverage. Full-denominator H is unavailable
when strict outcomes are pending. The historical assignment tables are retained.

## Checks before trusted-fact projection

1. Compare asserted `capacity`, `shelfSize`, `collection`, `bookTopic`, `bookSize`,
   `isRare` and `series` against the original problem and existing checker defaults.
2. Reject asserted `ParentTopic` links outside the Rule 9 ancestor closure.
   Transitive ancestor links are allowed.
3. Reject extra books, shelves or topics, including typed entities with no
   placement and entities appearing only in attributes. Reject multiple distinct
   values on single-valued attributes. RDF duplicate triples count once.

Missing restatements and omitted hierarchy edges are allowed. A placement-only
answer is still eligible. Defaults are the existing `BOOK_FACTS`/`SHELF_FACTS`
defaults: Normal size, non-rare books, General collection and no series.
PV2c uses the existing profile/count matcher to establish anonymous book identities
before auditing restated facts; malformed profiles already fail assignment scoring.

Free naming reuses the selected full cached Call C mapping, not just its placement
projection. It handles inverse predicates and mapped categorical individuals.
Problem book/shelf/topic/series identifiers retain the existing namespace-translation
contract; no fuzzy name matching or new LLM call is used. Values are compared as
RDF terms, with numeric literal value equality. This does not certify the semantic
correctness of the mapper itself.

An unused uncertain mapping does not block the audit. An asserted predicate, type
or categorical value without a unique usable correspondence is `uncheckable`.
Reviewed `uncertain` decisions are respected, not replaced with the rejected raw
claim. A known contradiction still fails even when another field is unresolved.
Schema metadata and size/collection type declarations are not extra task entities.

## Outputs and replay

The runner adds `fact_consistency_status`, `fact_error_types`,
`fact_consistency_policy`, `assignment_correct` and `strict_task_correct` to answer
CSVs, plus `strict_summary.csv`. Gold reports and numbered rule diagnostics keep
their original meaning. Fact errors use separate diagnostic categories.

Full local runs save `raw_answer.ttl`, `restated_facts.ttl` and
`fact_consistency.json` beside the placement and trusted Gold graphs.
The analysis script adds `strict_fact_summary.csv` and an all-wording descriptive
summary when strict fields are present.

Replay the published 1,180-case snapshot without paid calls:

```bash
python -m evaluation.evaluation_pipeline \
  --source-ref 17e5621b5ca6f5271cbd2df66a1de988bd6858e5 \
  --results loop_pipeline/results_ac_self loop_pipeline/results_ac_self_free \
    loop_pipeline/results_self loop_pipeline/results_self_free \
    loop_pipeline/results_stress_free \
  --mapping-cache evaluation/results/evaluation_2026-12-11_17e5621b_pv2c/mapping_cache \
  --reuse-gold-from evaluation/results/evaluation_2026-12-11_17e5621b_pv2c/connected \
  --output /tmp/strict-fact-replay

python -m evaluation.analyze_saved_evaluation \
  --connected /tmp/strict-fact-replay --output /tmp/strict-fact-analysis
```

`--reuse-gold-from` is optional. It requires the same pinned source commit and
reuses only exactly identical trusted RDF graphs. New graphs run the existing
Gold checker normally; raw-answer fact audits always run again. The saved source
commit, reused report hash and fact policy are recorded in `run.json`.
Omitting both generation options ensures no LLM or Loop experiment is run.
Use a fresh output directory. Compact published results are in
[strict_facts_2026-12-13](results/strict_facts_2026-12-13/REPORT.md); original raw
experiments, mapping caches and historical reports are preserved.

The newer upstream `answer_loop/consistency.py` is an in-loop, unmapped text
check with different requirements. It is not substituted for this independent,
mapped Gold-scoring audit, and it is not changed here.
