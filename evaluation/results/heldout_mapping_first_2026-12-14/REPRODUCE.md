# Reproduce the independent held-out score

Run the commands in [MAPPING_FIRST.md](../../MAPPING_FIRST.md) from the repository
root, with Python 3.11+ and the existing requirements. Use fresh output directories.
The data are pinned to `916ec5cc5965bac509782e22e810623c1676ba8e`.
No `MAKI_API_KEY` is needed; do not enable generation options.

The run covers 720 case-runs: 540 J mapping-first cases and 180 Gold-in-loop
controls, two answering models, three wordings, and 30 held-out problems
(20 Hard, 10 Harder). Raw saved metadata is preserved. Derived experiment_family
corrects the ambiguity that shape_gate=gold appears in both J and control records.

The two namespace/terms Call C outputs and their successful response logs are
copied under `call_c_artifacts/`. Their original inputs remain in the pinned J
bundles. `evaluation/configs/bundle_manifest.json` binds those snapshots by hash.
Actual legacy temperature and original request input hashes were not logged;
the post-hoc binding does not certify those missing original parameters.

Gold interpretation ignores Call B's JSON mapping. Placements are translated
through the external Call C property mapping, combined with original trusted
facts, and checked by the existing Gold SHACL. UNSOLVABLE labels are independently
verified by the exact solver. No source result was rescored in place.
`saved_result_comparison.csv` records zero final-outcome differences from the
original saved results; this repair changes wiring/provenance, not their scores.

The published run reused identical previously checked trusted Gold graphs for
runtime only. Omitting that optional cache optimization recomputes the same checks.
Raw RDF, placements, profile alignment and full Gold graphs are generated under
the full local replay's `answers/`. This compact publication retains every
reply/final CSV and Gold diagnostic JSONL without duplicating all RDF graphs.
`artifact_path` refers to that full replay, not an included directory here.

Relevant tests:

```bash
python -m pytest -q \
  tests/test_saved_mapping_inputs.py tests/test_evaluation_pipeline.py \
  tests/test_scoring_mapping_compatibility.py tests/test_saved_evaluation_analysis.py \
  tests/test_anonymous_books.py tests/test_call_c.py tests/test_integrate_experiments.py \
  tests/test_revision_loop.py \
  -k 'not test_loop1_publishes_the_best_round_not_the_last'
```

97 tests passed. The excluded unrelated Loop 1 test currently fails because its
fixture omits `gate.level`, which upstream `shape_loop.py` requires. That fixture
and Loop 1 code are unchanged. Existing RDFLib deprecation and test-return warnings
remain; the complete repository suite is not claimed to pass.

Coverage includes conflicting Call B/Call C claims, actual independent Call C
selection by rescore, missing/invalid URI decisions, legacy response/log mismatch,
portable paths, J versus reference bundle resolution, inverse placement conversion,
anonymous profiles, revision-origin tracking and duplicate held-out pairing.
