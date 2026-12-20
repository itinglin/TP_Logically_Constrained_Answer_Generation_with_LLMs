#!/bin/bash
# One job of the G1 + C+R run on the Hardest held-out tier, with the STRICT revision gate (REVISION_STRICT_GATE=2).
# Mac version of run_job.sh. usage: run_job_strict_mac.sh MODEL WORDING FIRST LAST
#   e.g. bash run_job_strict_mac.sh maki-chat pv1 67 67      (one case: use this as the smoke test first)
cd "$HOME/TP_hardest_strict" || exit 1
export MAKI_API_KEY="${MAKI_API_KEY:-$(tr -d "\r\n" < "$HOME/.maki_key")}" PYTHONUTF8=1
export REVISION_STRICT_GATE="${REVISION_STRICT_GATE:-2}"
m="$1"; v="$2"; first="$3"; last="$4"
CASES=(); for n in $(seq "$first" "$last"); do CASES+=(--case "ho_0$n"); done
B="Shape synthesis loop/Loop1_output_G1/$m/free/Hard/2026-12-17_2203_G1_syntax_${m}_r1"
LOG="logs/g1cr_hardest_strict"; mkdir -p "$LOG"
L="$LOG/${m}_${v}_${first}-${last}.txt"
echo "=== $(date '+%F %T') start $m $v ho_0$first-ho_0$last strict=$REVISION_STRICT_GATE" >> "$L"
python -m loop_pipeline.answer_loop.revision_loop --shape-gate self --naming free --difficulty Hard "${CASES[@]}" \
  --dataset heldout --model "$m" --bundle "$B" --max-rounds 5 \
  --output-dir "loop_pipeline/results_g1cr_hardest_strict/$m" --loop-mapping call_b --defer-gold --variant "$v" >> "$L" 2>&1
echo "=== $(date '+%F %T') done (exit $?)" >> "$L"
