# Held-out step 1 with the Gold placements-only arm

New arm (2026-12-15): **Gold placements-only (upper bound)**. The answering model sees the Gold ontology and the Gold
SHACL, answers with its `:storedOn` placements only (Gold names, so no mapping), the checker adds the trusted problem
facts parsed from the problem text, and the loop check is the final-score check (Gold SHACL on placements + trusted
facts). This is the answer contract of own J A / C / C+R, so the arm is a fair upper bound for them.

The earlier Gold arm is kept as **Gold full-graph loop (reference)**: the Sprint 1 contract, where the answer restates
every fact and the loop compares them with the given facts.

Runs: 4 models (maki-chat, qwen3.8-27b, qwen3.8-27b-thinking, qwen3.8-27b-short) x 50 held-out problems x PV1 / PV2a /
PV3b = 600 case-runs, T = 0.7, at most 5 rounds, in `loop_pipeline/results_bundle/gold_placements/`:

```bash
python -m loop_pipeline.answer_loop.gold_shacl_loop --prompt-ontology gold --gold-answer placements \
  --difficulty Hard --dataset heldout --case ho_001 ... --case ho_050 --variant pv1 --model maki-chat \
  --max-rounds 5 --temperature 0.7 --output-dir loop_pipeline/results_bundle/gold_placements/maki-chat
```

Scoring (no API key, no LLM calls; data pinned to `a6ae23e8`; Windows: set `PYTHONUTF8=1` first). Every arm is rescored
together; the own J and Gold full-graph numbers are identical to
[heldout_mapping_first_2026-12-14_all50](../heldout_mapping_first_2026-12-14_all50/STEP1_ANALYSIS.md).

```bash
python -m evaluation.evaluation_pipeline --source-ref a6ae23e8 --results loop_pipeline/results_bundle \
  --reuse-equivalent-ontology-mappings --output /tmp/gp-connected
python -m evaluation.analyze_saved_evaluation --connected /tmp/gp-connected --output /tmp/gp-analysis
python -m evaluation.heldout_step1_tables --connected /tmp/gp-connected --output STEP1_ANALYSIS.md --max-case 50
```

[STEP1_ANALYSIS.md](STEP1_ANALYSIS.md) has the tables. `connected_run.json` is the evaluation run record; the replay's
`answers/` folder is not copied, so `artifact_path` refers to that replay.
