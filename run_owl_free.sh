#!/usr/bin/env bash
# Loop 1 (owl2shacl, self gate, free naming) -> Loop 2 C and C+R, 6 wordings x 20 Hard problems, 4 models.
# Verified Loop 1 runs -> results_owl_free; runs that fail their own tests -> results_owl_stress_free.
set -u
TAG="owl_free_$(date +%m%d)"
MODELS="maki-chat qwen3.8-27b qwen3.8-27b-short qwen3.8-27b-thinking"
mkdir -p logs/owl
python "Shape synthesis loop/shape_loop.py" "Shape synthesis loop/configs/self_gate_hard_4models.toml" \
    --naming free --tag "$TAG" 2>&1 | tee "logs/owl/loop1_$TAG.log"
for MODEL in $MODELS; do
  RUN=$(ls -d "Shape synthesis loop/Loop1_output_self/$MODEL/free/Hard/"*"_${TAG}_r1" 2>/dev/null | tail -1)
  if [ -z "$RUN" ]; then echo "$MODEL: no Loop 1 result for $TAG, skipped" | tee -a logs/owl/steps.log; continue; fi
  VERIFIED=$(python -c "import json,sys; print(json.load(open(sys.argv[1]))['verified'])" "$RUN/status.json")
  if [ "$VERIFIED" = "True" ]; then OUT="loop_pipeline/results_owl_free/$MODEL"; EXTRA=()
  else OUT="loop_pipeline/results_owl_stress_free/$MODEL"; EXTRA=(--allow-unverified); fi
  echo "$(date +%H:%M) $MODEL: Loop 1 verified=$VERIFIED ($(basename "$RUN")) -> $OUT" | tee -a logs/owl/steps.log
  COMMON=(--shape-gate self --naming free --difficulty Hard --all-cases --variant all --max-rounds 5
          --model "$MODEL" --shape-model "$MODEL" --shape-run "$(basename "$RUN")"
          --loop-mapping none --defer-gold --output-dir "$OUT" "${EXTRA[@]}")
  python -m loop_pipeline.answer_loop.generated_shacl_loop "${COMMON[@]}" > "logs/owl/${MODEL}_C.log" 2>&1
  echo "$(date +%H:%M) $MODEL: C exit $?" | tee -a logs/owl/steps.log
  python -m loop_pipeline.answer_loop.revision_loop "${COMMON[@]}" > "logs/owl/${MODEL}_CR.log" 2>&1
  echo "$(date +%H:%M) $MODEL: C+R exit $?" | tee -a logs/owl/steps.log
done
for ROOT in results_owl_free results_owl_stress_free; do
  [ -d "loop_pipeline/$ROOT" ] && python summarize_loop2_self.py --root "loop_pipeline/$ROOT" --out "analysis_${ROOT#results_}"
done
echo "$(date +%H:%M) done" | tee -a logs/owl/steps.log
