#!/bin/bash
# One job of the G1 + C run (no revision) on the Hardest held-out tier (ho_067-ho_092): one model, one wording, one case range.
# usage: run_job.sh MODEL WORDING FIRST LAST     e.g. run_job.sh qwen3.8-27b-thinking pv1 67 79
# Loop 1 = G1 (syntax gate) run1 of the same model; no SHACL revision (variant C).
cd "/c/Users/User/OneDrive/Desktop/S3/team project/tp_remaining20" || exit 1
export MAKI_API_KEY="$(tr -d '\r\n' < /c/Users/User/.maki_key)" PYTHONUTF8=1
m="$1"; v="$2"; first="$3"; last="$4"
CASES=(); for n in $(seq "$first" "$last"); do CASES+=(--case "ho_0$n"); done
B="Shape synthesis loop/Loop1_output_G1/$m/free/Hard/2026-12-17_2203_G1_syntax_${m}_r1"
LOG="logs/g1c_hardest"; mkdir -p "$LOG"
L="$LOG/${m}_${v}_${first}-${last}.txt"
echo "=== $(date '+%F %T') start $m $v ho_0$first-ho_0$last" >> "$L"
python -m loop_pipeline.answer_loop.generated_shacl_loop --shape-gate self --naming free --difficulty Hard "${CASES[@]}" \
  --dataset heldout --model "$m" --bundle "$B" --max-rounds 5 \
  --output-dir "loop_pipeline/results_g1c_hardest/$m" --loop-mapping call_b --defer-gold --variant "$v" >> "$L" 2>&1
echo "=== $(date '+%F %T') done (exit $?)" >> "$L"
