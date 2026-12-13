#!/usr/bin/env bash
# Cross-validator Loop 2 C: maki-chat answers, the shapes of qwen3.8-27b-thinking check them.
# Same problems and wordings in both arms; only the validator (the Loop 1 run) differs:
#   llm_shacl -> 2026-12-07_2350_selffree_thinking_r1   (SHACL written by the LLM)
#   owl_int   -> 2026-12-09_2339_owl_free_1209_int_r1   (SHACL from owl2shacl, integer subtype fix)
# Wordings pv1, pv2c, pv3b (20 Hard problems each), one process per wording: --variant takes one wording.
# Usage: bash logs/cross/cross_one.sh ARM
set -u
ARM="$1"
case "$ARM" in
  llm_shacl) RUN=2026-12-07_2350_selffree_thinking_r1 ;;
  owl_int)   RUN=2026-12-09_2339_owl_free_1209_int_r1 ;;
  *) echo "ARM must be llm_shacl or owl_int"; exit 2 ;;
esac
ANSWER_MODEL=maki-chat
SHAPE_MODEL=qwen3.8-27b-thinking
OUT="loop_pipeline/results_cross_validator/$ARM"
for V in pv1 pv2c pv3b; do
  echo "$(date +%H:%M) cross $ARM: C started, wording $V, answers $ANSWER_MODEL, shapes $SHAPE_MODEL/$RUN -> $OUT" | tee -a logs/cross/steps.log
  python -m loop_pipeline.answer_loop.generated_shacl_loop --shape-gate self --naming free --difficulty Hard \
    --all-cases --variant "$V" --max-rounds 5 --model "$ANSWER_MODEL" --shape-model "$SHAPE_MODEL" \
    --shape-run "$RUN" --loop-mapping none --defer-gold --output-dir "$OUT" \
    >> "logs/cross/${ARM}.log" 2>&1
  RC=$?  # capture python's exit status before date overwrites $?
  echo "$(date +%H:%M) cross $ARM: wording $V exit $RC" | tee -a logs/cross/steps.log
done
