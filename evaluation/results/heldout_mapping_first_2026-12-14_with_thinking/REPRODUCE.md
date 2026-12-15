# Reproduce: held-out step 1 with all four answering models

Same protocol as [heldout_mapping_first_2026-12-14](../heldout_mapping_first_2026-12-14/REPRODUCE.md)
(Liu Xi), extended with Fuzhen's runs (`4e92d773`, merged into main):

- own J, A / C / C+R: maki-chat, qwen3.8-27b, qwen3.8-27b-thinking (each with its own Loop 1 J bundle, run1);
- Gold SHACL in the loop (upper bound): maki-chat, qwen3.8-27b, qwen3.8-27b-thinking, qwen3.8-27b-short;
- 30 held-out problems (ho_001-ho_030: 20 Hard + 10 Harder) x PV1 / PV2a / PV3b = 90 cases per cell;
  1,170 case-runs in total. qwen3.8-27b-short has no own-J cells: its Loop 1 J run1 failed its own gate.

The data are pinned to `bfaac75c`. That commit also binds the independent Call C mapping of the thinking J bundle
(`mapping_qwen3.5-122b.json` and its log, written by Fuzhen) in
[bundle_manifest.json](../../configs/bundle_manifest.json), with the same hash checks as the other two bundles.
No API key and no LLM calls are needed.

From the repository root (Windows: set `PYTHONUTF8=1` first):

```bash
python -m evaluation.evaluation_pipeline --source-ref bfaac75c --results loop_pipeline/results_bundle \
  --reuse-equivalent-ontology-mappings --output /tmp/heldout-connected
python -m evaluation.analyze_saved_evaluation --connected /tmp/heldout-connected --output /tmp/heldout-analysis
python -m evaluation.heldout_step1_tables --connected /tmp/heldout-connected --output STEP1_ANALYSIS.md
```

The maki-chat and qwen3.8-27b rows are identical to Xi's published results. [STEP1_ANALYSIS.md](STEP1_ANALYSIS.md)
adds per-wording and per-tier tables, the first-reply (no-loop) baseline, rounds and tokens, exact McNemar tests and
the problems that fail most often. `connected_run.json` is the evaluation run record; the full replay's `answers/`
folder (raw RDF, trusted graphs) is not copied, so `artifact_path` refers to that replay.
