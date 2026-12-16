# Held-out step 1: qwen3.8-27b-short own J with its J run3 (exploratory)

**Exploratory, not the protocol run.** The protocol uses J run1 for every model, and a run that fails its self gate is
a failure. qwen3.8-27b-short's J run1 and run2 failed the self gate: their LLM-written SPARQL constraints (Rule 3,
Rule 4) use a nested `SELECT` without `$this`, which pySHACL refuses, so the whole validation errors on every answer.
J run3 (same J run of 2026-12-12) passed. maki-chat, qwen3.8-27b and qwen3.8-27b-thinking use J run1.

Bundle: `Shape synthesis loop/Loop1_output_J/qwen3.8-27b-short/free/Hard/run3`, copied unchanged from
`results_best_methods/Hard_free/J_owl2shacl_clauses/qwen3.8-27b-short/run3` (branch feature/loop1-action-plan), plus a
Call C mapping written on 2026-12-15 with the same procedure as the run1 bundles (qwen3.5-122b, T = 0.2; valid in one
round, no missing terms), bound in `evaluation/configs/bundle_manifest.json`.

Runs: A, C, C+R x 50 held-out problems x PV1 / PV2a / PV3b = 450 case-runs, T = 0.7, at most 5 rounds, in
`loop_pipeline/results_bundle/qwen3.8-27b-short_run3/`. They ran in three parallel streams while another job used the
same model server, so times are measured under extra load.

```bash
python -m loop_pipeline.answer_loop.revision_loop --model qwen3.8-27b-short \
  --bundle "Shape synthesis loop/Loop1_output_J/qwen3.8-27b-short/free/Hard/run3" \
  --loop-mapping call_b --defer-gold --shape-gate self --naming free --shape-model qwen3.8-27b-short \
  --shape-run run3 --max-rounds 5 --temperature 0.7 --dataset heldout --difficulty Hard \
  --case ho_001 ... --case ho_050 --variant pv1 --output-dir loop_pipeline/results_bundle/qwen3.8-27b-short_run3/qwen3.8-27b-short
```

(A: `generated_shacl_loop --hide-shacl`; C: `generated_shacl_loop`; C+R: `revision_loop`.)

Scoring (no API key, no LLM calls; Windows: set `PYTHONUTF8=1` first). All arms are rescored together; the numbers of
the other models are identical to [heldout_gold_placements_2026-12-15](../heldout_gold_placements_2026-12-15/STEP1_ANALYSIS.md).

```bash
python -m evaluation.evaluation_pipeline --source-ref c5593613 --results loop_pipeline/results_bundle \
  --reuse-equivalent-ontology-mappings --output /tmp/sh-connected
python -m evaluation.analyze_saved_evaluation --connected /tmp/sh-connected --output /tmp/sh-analysis
python -m evaluation.heldout_step1_tables --connected /tmp/sh-connected --output STEP1_ANALYSIS.md --max-case 50
```

Revision requests (C+R): 4, all on unsolvable problems (ho_008 PV1, ho_009 PV2a, ho_010 PV2a, ho_031 PV2a). Two were
"revised" by the Loop 1 model, but only the `sh:description` / `sh:message` labels changed; the constraints are
identical. Two were kept by the author. No request repaired or weakened a constraint.
