#!/bin/bash
# Loop 2, variants C (SHACL visible) and A (--hide-shacl), Hard, gold-gate fixed-naming Loop 1 bundles.
# Usage (from repo root, MAKI_API_KEY exported):
#   caffeinate -i bash run_loop2_ac.sh MODEL [variant ...]
# Examples:
#   bash run_loop2_ac.sh qwen3.8-27b-short pv1          # small timing batch
#   bash run_loop2_ac.sh qwen3.8-27b-short              # all six wordings
MODEL="$1"; shift
[ -z "$MODEL" ] && { echo "usage: bash run_loop2_ac.sh MODEL [variant ...]"; exit 1; }
[ -z "$MAKI_API_KEY" ] && { echo "MAKI_API_KEY is not set"; exit 1; }
VARIANTS="${*:-pv1 pv2a pv2b pv2c pv3a pv3b}"
OUT="loop_pipeline/results_ac/$MODEL"
mkdir -p "$OUT" logs
for v in $VARIANTS; do
  for mode in C A; do
    extra=""; [ "$mode" = "A" ] && extra="--hide-shacl"
    echo "=== $(date '+%F %T')  $MODEL  $v  $mode ==="
    python -m loop_pipeline.answer_loop.generated_shacl_loop \
      --shape-gate gold --naming fixed --difficulty Hard --all-cases \
      --variant "$v" --model "$MODEL" --shape-model "$MODEL" \
      --max-rounds 5 --output-dir "$OUT" $extra \
      2>&1 | tee -a "logs/${MODEL}_${v}_${mode}.log"
  done
done
echo "=== done $(date '+%F %T') ==="
