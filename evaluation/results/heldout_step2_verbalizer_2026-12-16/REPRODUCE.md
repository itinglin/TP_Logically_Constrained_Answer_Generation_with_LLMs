# Held-out step 2: verbalizer on own J, variants A and C

Step 2 of the held-out plan. A / C / C+R could not be told apart in step 1, so step 2 adds the verbalizer to
**A and C only** (C+R left out: it costs the most tokens and time). No Gold arm.

- Answering models: maki-chat, qwen3.8-27b, qwen3.8-27b-thinking, each with its own Loop 1 J SHACL (run1).
- Verbalizer: after every failed round qwen3.8-27b-thinking rewrites the raw SHACL report as plain repair
  instructions (`--verbalizer-model qwen3.8-27b-thinking --feedback-mode raw`).
- 50 held-out problems × PV1 / PV2a / PV3b × 2 variants × 3 models = 900 case-runs; free naming, mapping-first,
  at most 5 rounds, T = 0.7, `--defer-gold`. Run on 2026-12-15, 22:27-00:30 (CET).
- Output: `loop_pipeline/results_bundle/<model>_run1/<model>_verbalizer/`; launcher output in
  `logs/step2_verbalizer_<model>.txt`.

```bash
J="Shape synthesis loop/Loop1_output_J"
export NAMING=free DATASET=heldout WORDINGS="pv1 pv2a pv3b" MAPPING_MODEL=qwen3.5-122b \
       VARIANTS="A C" VERBALIZER_MODEL=qwen3.8-27b-thinking
for m in maki-chat qwen3.8-27b qwen3.8-27b-thinking; do     # one terminal per model
  LOOP1_BUNDLE="$J/$m/free/Hard/run1" bash run_loop2_self.sh $m
done
```

Scoring (no API key, no LLM calls, no new Call C: the saved J mappings are reused). The scoring code is unchanged
since `a6ae23e8`, so the step 1 A / C scores are taken from
[heldout_gold_placements_2026-12-15](../heldout_gold_placements_2026-12-15/STEP1_ANALYSIS.md) and only the 900 new
runs are scored (one folder per model here). Windows: set `PYTHONUTF8=1` first.

```bash
for m in maki-chat qwen3.8-27b qwen3.8-27b-thinking; do
  python -m evaluation.evaluation_pipeline --source-root . \
    --results loop_pipeline/results_bundle/${m}_run1/${m}_verbalizer \
    --reuse-equivalent-ontology-mappings --output /tmp/v-$m
done
python -m evaluation.heldout_step2_tables --connected evaluation/results/heldout_gold_placements_2026-12-15 \
  /tmp/v-maki-chat /tmp/v-qwen3.8-27b /tmp/v-qwen3.8-27b-thinking --output STEP2_ANALYSIS.md
```

[STEP2_ANALYSIS.md](STEP2_ANALYSIS.md) has the tables.
