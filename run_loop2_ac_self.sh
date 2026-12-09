#!/bin/bash
# Loop 2 variants C (SHACL visible) and A (--hide-shacl) on self-gate Loop 1 shapes, Hard, one model.
# Counterpart of run_loop2_ac.sh (gold-gate shapes). Needs the main branch (self gate, --defer-gold).
#
# Usage (repo root, MAKI_API_KEY exported; macOS: prefix caffeinate -i):
#   bash run_loop2_ac_self.sh MODEL [wording ...]                 # fixed naming, latest verified Loop 1 run
#   NAMING=free bash run_loop2_ac_self.sh MODEL                   # free naming (own vocabulary, no mapping in the loop)
#   NAMING=free STRESS=1 SHAPE_RUN=<run folder> bash run_loop2_ac_self.sh MODEL
#                                                                  # shapes that did NOT pass the gate (report apart)
#   MAPPING=<mapping.json> NAMING=free ...                         # free naming: gold score right after the run
# Results: loop_pipeline/results_ac_self[_free]/MODEL        (verified shapes)
#          loop_pipeline/results_ac_stress[_free]/MODEL      (STRESS=1)
# Summary: python summarize_loop2_self.py --root <results folder> --out <analysis folder>
set -o pipefail
MODEL="$1"; shift
[ -z "$MODEL" ] && { echo "usage: bash run_loop2_ac_self.sh MODEL [wording ...]"; exit 1; }
[ -z "$MAKI_API_KEY" ] && { echo "MAKI_API_KEY is not set"; exit 1; }
NAMING="${NAMING:-fixed}"
case "$NAMING" in fixed|free) ;; *) echo "NAMING must be fixed or free"; exit 1 ;; esac
WORDINGS="${*:-pv1 pv2a pv2b pv2c pv3a pv3b}"
PY="${PYTHON:-python}"
SHAPES="Shape synthesis loop/Loop1_output_self/$MODEL/$NAMING/Hard"

RUN="$SHAPE_RUN"
if [ -z "$RUN" ]; then
  for d in "$SHAPES"/*/; do
    grep -q '"verified": true' "${d}status.json" 2>/dev/null && RUN="$(basename "$d")"
  done
fi
[ -z "$RUN" ] && { echo "no verified Loop 1 run in $SHAPES (use STRESS=1 SHAPE_RUN=<run folder> for a failed one)"; exit 2; }
[ -f "$SHAPES/$RUN/status.json" ] || { echo "not found: $SHAPES/$RUN"; exit 2; }
if ! grep -q '"verified": true' "$SHAPES/$RUN/status.json" && [ -z "$STRESS" ]; then
  echo "$RUN did not pass its gate: set STRESS=1 to run it as a stress test"; exit 2
fi

BASE="results_ac_self"; [ -n "$STRESS" ] && BASE="results_ac_stress"
[ "$NAMING" = "free" ] && BASE="${BASE}_free"
OUT="loop_pipeline/$BASE/$MODEL"
EXTRA=(--defer-gold)
[ "$NAMING" = "free" ] && EXTRA+=(--loop-mapping none)
[ -n "$STRESS" ] && EXTRA+=(--allow-unverified)
mkdir -p "$OUT" logs
echo "Loop 1 run: $MODEL / $NAMING / $RUN   stress=${STRESS:-no}   output: $OUT"

for v in $WORDINGS; do
  for mode in C A; do
    hide=(); [ "$mode" = "A" ] && hide=(--hide-shacl)
    echo "=== $(date '+%F %T')  $MODEL  $NAMING  $v  $mode ==="
    "$PY" -m loop_pipeline.answer_loop.generated_shacl_loop \
      --shape-gate self --naming "$NAMING" --difficulty Hard --all-cases \
      --variant "$v" --model "$MODEL" --shape-model "$MODEL" --shape-run "$RUN" \
      --max-rounds 5 --output-dir "$OUT" "${EXTRA[@]}" "${hide[@]}" \
      2>&1 | tee -a "logs/ac_${BASE}_${MODEL}_${v}_${mode}.log"
  done
done

# all answers are written: gold score (free naming needs a mapping.json for this Loop 1 run)
if [ "$NAMING" = "free" ] && [ -z "$MAPPING" ]; then
  echo "gold score pending: python rescore_loop2.py --results $OUT --mapping <mapping.json>"
else
  RESCORE=(--results "$OUT"); [ -n "$MAPPING" ] && RESCORE+=(--mapping "$MAPPING")
  "$PY" rescore_loop2.py "${RESCORE[@]}" 2>&1 | tee -a "logs/ac_${BASE}_${MODEL}_rescore.log"
fi
echo "=== done $(date '+%F %T') ==="
