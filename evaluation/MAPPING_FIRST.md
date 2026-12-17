# Mapping-first independent evaluation

Use `python -m evaluation.evaluation_pipeline` as the scoring entry point.
It reads saved results, including `mapping_source=call_b`, without running Loop 2.
There is one assignment score: independently mapped placements plus trusted
problem facts, checked by Gold SHACL; UNSOLVABLE uses the exact solver.
Call B's mapping affects the experimental loop, never Gold interpretation.

## Audit all saved held-out results

See the [6,516-case audit](results/heldout_audit_2026-12-17/REPORT.md). Run
`python -m evaluation.audit_heldout --output /tmp/heldout-audit` to check the saved ledgers,
replay exceptional finals and rebuild the CSVs offline. The audit keeps verbalizer,
transferred J, exploratory run3 and both Gold conditions separate. For a new batch,
score it first and add its non-overlapping ledger to `SOURCES` in `audit_heldout.py`.

## Replay the original 720 held-out results

From the repository root, with the existing requirements installed:

```bash
python -m evaluation.evaluation_pipeline \
  --source-ref 916ec5cc5965bac509782e22e810623c1676ba8e \
  --results loop_pipeline/results_bundle \
  --reuse-equivalent-ontology-mappings \
  --output /tmp/heldout-connected

python -m evaluation.analyze_saved_evaluation \
  --connected /tmp/heldout-connected --output /tmp/heldout-analysis
```

Use fresh output directories. No API key is required. Do not add
`--generate-missing` or `--run-loop2-model` for offline evaluation.
The report includes As/Au/H, Hard/Harder tiers, matched A/C/C+R comparisons,
costs, rule diagnostics, and separate whole-loop/SHACL-stage agreement.
Historical full-graph experiments and Gold upper bounds are not pooled with J.

For new committed results, use `--source-ref HEAD` and the relevant `--results`
directory. Uncommitted results can be scored with `--source-root .`; pin the
data in Git before generating an auditable aggregated report.

## Bundle and Call C provenance

[bundle_manifest.json](configs/bundle_manifest.json) explicitly connects the
saved setting J metadata/result prefixes to `Loop1_output_J/.../run1`.
Gold-prompt experiments resolve directly to the reference ontology/Gold SHACL.
For non-Gold cases, an explicit saved `shape_bundle` path takes precedence. Historical layouts keep
their existing fallback. Saved paths from another computer are relocated only
within known repository roots; directory traversal is rejected.

The manifest binds independent `mapping_qwen3.5-122b.json` artifacts to their
`*_call_c.json` logs, ontology/reference snapshots and hashes. The adapter checks
that the selected terms match the logged response and validates the URIs it
actually consumes. This is the legacy namespace/terms protocol, not Call C v2.
Those original logs omit temperature and original input hashes: the bindings
are explicitly post-hoc snapshot reviews, and missing request settings stay
unknown. Neither Call A's `mapping.json` nor Call B's JSON is an automatic Gold
mapping source. Raw mappings, prompts, benchmark expectations and logs are unchanged.

Other J bundles have location-only bindings until an independent mapping is
available. Add a reviewed artifact binding for new Call C files; never copy an
old hash or silently assume matching local names. Missing required mappings
remain pending. Exact RDF-isomorphic ontology reuse is opt-in and transfers
only ontology correspondences, never shape-to-rule claims.

Legacy namespace/terms mappings are rename-only. Full-URI Call C v2 mappings
continue to support same/inverse direction through RDFLib/SPARQL CONSTRUCT.
PV2c still uses full profile evidence and the existing anonymous-book matcher.
Missing/multiple placements and unknown entity IDs remain answer failures.

## Legacy rescore command

`rescore_loop2.py` now delegates free-naming answers to the same independent
evaluator, including external `--mapping` and answer-origin revision tracking.
It still updates its input result files and keeps `gold_before_rescore`.
Use it only on a copy when preserving an experiment. The evaluation runner above
writes separate derived outputs and is the recommended analysis interface.
Loop 1/2 prompts, generated validation, Gold checker and exact solver are unchanged.
Run experiments with `--defer-gold`, as `run_loop2_self.sh` does, and use this
independent evaluator afterwards. Low-level non-deferred runner scoring remains
legacy behaviour and is not the independent analysis entry point.

Whole-loop failures and SHACL verdicts are distinct. Mapping/parse failures
cannot become SHACL false alarms; UNSOLVABLE receives no fabricated SHACL verdict.
A zero Gold-invalid denominator gives an unavailable false-accept rate. Report
generated rounds separately from duplicate final-selection records.

See [the original 720-case results](results/heldout_mapping_first_2026-12-14/REPORT.md).
