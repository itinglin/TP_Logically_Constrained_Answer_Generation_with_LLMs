#!/usr/bin/env bash
# Resume run_owl_free.sh after it stopped: Loop 2 C and C+R (6 wordings x 20 Hard problems) on the Loop 1 runs
# of tag owl_free_1209, which already exist. Loop 1 is NOT rerun. Same Loop 2 flags as run_owl_free.sh.
# A step is skipped when logs/owl/steps.log already has "<model>: <step> exit 0", so this script can be
# started again after another interruption.
set -u
TAG="owl_free_1209"
MODELS="maki-chat qwen3.8-27b qwen3.8-27b-short qwen3.8-27b-thinking"
mkdir -p logs/owl
echo "$(date +%H:%M) resume started (tag $TAG, Loop 1 not rerun)" | tee -a logs/owl/steps.log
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
  for STEP in C CR; do
    NAME=$([ "$STEP" = CR ] && echo "C+R" || echo "C")
    if grep -q "^[0-9:]* $MODEL: $NAME exit 0" logs/owl/steps.log; then
      echo "$(date +%H:%M) $MODEL: $NAME already done, skipped" | tee -a logs/owl/steps.log; continue
    fi
    MODULE=$([ "$STEP" = CR ] && echo revision_loop || echo generated_shacl_loop)
    python -m "loop_pipeline.answer_loop.$MODULE" "${COMMON[@]}" > "logs/owl/${MODEL}_${STEP}.log" 2>&1
    echo "$(date +%H:%M) $MODEL: $NAME exit $?" | tee -a logs/owl/steps.log
  done
done
for ROOT in results_owl_free results_owl_stress_free; do
  [ -d "loop_pipeline/$ROOT" ] && python summarize_loop2_self.py --root "loop_pipeline/$ROOT" --out "analysis_${ROOT#results_}"
done
echo "$(date +%H:%M) done" | tee -a logs/owl/steps.log
