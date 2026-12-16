#!/bin/bash
# One step-1 cell on the Hardest held-out problems (ho_067-ho_092), all three wordings in sequence.
# usage: run_cell.sh KIND MODEL   (KIND: A, C, CR, GP)
cd "/c/Users/User/OneDrive/Desktop/S3/team project/tp_remaining20" || exit 1
export MAKI_API_KEY="$(tr -d '\r\n' < /c/Users/User/.maki_key)" PYTHONUTF8=1
kind="$1"; m="$2"
CASES=(); for n in $(seq 67 92); do CASES+=(--case "ho_0$n"); done
LOG="logs/hardest_step1"; mkdir -p "$LOG"
for v in pv1 pv2a pv3b; do
  echo "=== $(date '+%F %T') $kind $m $v" >> "$LOG/${kind}_$m.txt"
  if [ "$kind" = GP ]; then
    python -m loop_pipeline.answer_loop.gold_shacl_loop --prompt-ontology gold --gold-answer placements \
      --difficulty Hard --dataset heldout "${CASES[@]}" --variant $v --model $m --max-rounds 5 --temperature 0.7 \
      --output-dir loop_pipeline/results_bundle/gold_placements/$m >> "$LOG/${kind}_$m.txt" 2>&1
  else
    B="Shape synthesis loop/Loop1_output_J/$m/free/Hard/run1"
    COMMON=(--shape-gate self --naming free --difficulty Hard "${CASES[@]}" --dataset heldout --model $m
            --shape-model $m --shape-run run1 --bundle "$B" --max-rounds 5
            --output-dir loop_pipeline/results_bundle/${m}_run1/$m --loop-mapping call_b --defer-gold --variant $v)
    case "$kind" in
      A)  python -m loop_pipeline.answer_loop.generated_shacl_loop "${COMMON[@]}" --hide-shacl ;;
      C)  python -m loop_pipeline.answer_loop.generated_shacl_loop "${COMMON[@]}" ;;
      CR) python -m loop_pipeline.answer_loop.revision_loop "${COMMON[@]}" ;;
    esac >> "$LOG/${kind}_$m.txt" 2>&1
  fi
done
echo "=== $(date '+%F %T') done" >> "$LOG/${kind}_$m.txt"
