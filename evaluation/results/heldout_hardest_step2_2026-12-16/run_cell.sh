#!/bin/bash
# One cell on the Hardest held-out problems (ho_067-ho_092), all three wordings in sequence.
# usage: run_cell.sh KIND MODEL [BUNDLE]
#   KIND: AV / CV = A / C with the verbalizer (thinking rewrites the raw SHACL report; step 2)
#         A / C / CR = step 1 variants without verbalizer (used for the exploratory 27b-short run)
#   BUNDLE: Loop 1 J run (default: the model's own run1)
cd "$(dirname "$0")/../../.." || exit 1
export MAKI_API_KEY="$(tr -d '\r\n' < /c/Users/User/.maki_key)" PYTHONUTF8=1
kind="$1"; m="$2"; B="${3:-Shape synthesis loop/Loop1_output_J/$m/free/Hard/run1}"
run="$(basename "$B")"
CASES=(); for n in $(seq 67 92); do CASES+=(--case "ho_0$n"); done
OUT="loop_pipeline/results_bundle/${m}_$run/$m"; EXTRA=()
case "$kind" in AV|CV) EXTRA=(--verbalizer-model qwen3.8-27b-thinking --feedback-mode raw); OUT="${OUT}_verbalizer" ;; esac
LOG="logs/hardest_step2"; mkdir -p "$LOG"
COMMON=(--shape-gate self --naming free --difficulty Hard "${CASES[@]}" --dataset heldout --model "$m"
        --shape-model "$m" --shape-run "$run" --bundle "$B" --max-rounds 5 --output-dir "$OUT"
        --loop-mapping call_b --defer-gold "${EXTRA[@]}")
for v in pv1 pv2a pv3b; do
  echo "=== $(date '+%F %T') $kind $m $run $v" >> "$LOG/${kind}_${m}_$run.txt"
  case "$kind" in
    A|AV) python -m loop_pipeline.answer_loop.generated_shacl_loop "${COMMON[@]}" --variant $v --hide-shacl ;;
    C|CV) python -m loop_pipeline.answer_loop.generated_shacl_loop "${COMMON[@]}" --variant $v ;;
    CR)   python -m loop_pipeline.answer_loop.revision_loop "${COMMON[@]}" --variant $v ;;
  esac >> "$LOG/${kind}_${m}_$run.txt" 2>&1
done
echo "=== $(date '+%F %T') done" >> "$LOG/${kind}_${m}_$run.txt"
