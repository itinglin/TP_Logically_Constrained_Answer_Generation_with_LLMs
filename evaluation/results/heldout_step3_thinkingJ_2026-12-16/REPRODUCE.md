# Held-out step 3: thinking's J as SHACL source, A+V and C+V

Step 3 of the held-out plan: qwen3.8-27b-thinking's Loop 1 J SHACL (run1) checks the answers of the other models.
Pipeline = step 2's better setting: variants A and C, both with the verbalizer (thinking rewrites the raw SHACL report).
No C+R, no Gold arm.

- Answering models: maki-chat, qwen3.8-27b, qwen3.8-27b-short (27b-short has no own J: its Loop 1 failed its own gate).
- 50 held-out problems × PV1 / PV2a / PV3b × 2 variants × 3 models = 900 case-runs; free naming, mapping-first,
  at most 5 rounds, T = 0.7, `--defer-gold`. Run on 2026-12-16, 01:03-02:56 (CET).
- Output: `loop_pipeline/results_bundle/qwen3.8-27b-thinking_run1/<model>_verbalizer/`; launcher output in
  `logs/step3_thinkingJ_<model>.txt`.

```bash
export NAMING=free DATASET=heldout WORDINGS="pv1 pv2a pv3b" MAPPING_MODEL=qwen3.5-122b \
       VARIANTS="A C" VERBALIZER_MODEL=qwen3.8-27b-thinking
for m in maki-chat qwen3.8-27b qwen3.8-27b-short; do     # one terminal per model
  LOOP1_BUNDLE="Shape synthesis loop/Loop1_output_J/qwen3.8-27b-thinking/free/Hard/run1" bash run_loop2_self.sh $m
done
```

Scoring (no API key, no LLM calls, no new Call C; scoring code unchanged since `a6ae23e8`). Windows: `PYTHONUTF8=1`.

```bash
for m in maki-chat qwen3.8-27b qwen3.8-27b-short; do
  python -m evaluation.evaluation_pipeline --source-root . \
    --results loop_pipeline/results_bundle/qwen3.8-27b-thinking_run1/${m}_verbalizer \
    --reuse-equivalent-ontology-mappings --output /tmp/t-$m
done
V=evaluation/results/heldout_step2_verbalizer_2026-12-16
python -m evaluation.heldout_step2_tables --connected evaluation/results/heldout_gold_placements_2026-12-15 \
  $V/maki-chat $V/qwen3.8-27b $V/qwen3.8-27b-thinking /tmp/t-maki-chat /tmp/t-qwen3.8-27b /tmp/t-qwen3.8-27b-short \
  --output STEP3_ANALYSIS.md
```

[STEP3_ANALYSIS.md](STEP3_ANALYSIS.md) has the tables for steps 1-3 side by side.
