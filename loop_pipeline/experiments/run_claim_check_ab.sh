#!/bin/bash
# Claim check A/B on the Gold placements-only arm (no Loop 1 needed).
# usage: [TAG=name] run_claim_check_ab.sh MODEL FIRST LAST [on|plain|off] [more flags of the loop ...]   (default: on)
#   more flags: e.g. --claim-check facts --unsolvable-retry assumptions --prompt-table (a later --claim-check wins)
#               --second-opinion qwen3.8-27b-thinking
#   TAG=name writes to gold_placements_<name>/<model> instead of gold_placements_claimcheck/<model>
#   e.g. maki-chat 67 92 (Hardest) or maki-chat 1 50 (held-out 50)
#   on  = --claim-check fallback, results in loop_pipeline/results_bundle/gold_placements_claimcheck/<model>
#   plain = no claim check, only the flags you pass (results in gold_placements_<TAG>/<model>, set TAG)
#   off = the normal loop,        results in loop_pipeline/results_bundle/gold_placements/<model>
#         (needed only for a model that has no off runs yet: the four models of 2026-12-15 have them)
# MAKI_API_KEY must be set in the shell. The wordings run one after the other, one job at a time.
cd "$(dirname "$0")/../.." || exit 1
m="$1"; first="$2"; last="$3"; mode="${4:-on}"; shift $(( $# < 4 ? $# : 4 )); more=("$@")
tag="${TAG:-claimcheck}"
if [ "$mode" = on ]; then
  extra=(--claim-check fallback); out="loop_pipeline/results_bundle/gold_placements_${tag}/$m"
elif [ "$mode" = plain ]; then
  extra=(); out="loop_pipeline/results_bundle/gold_placements_${tag}/$m"
elif [ "$mode" = off ]; then
  extra=(); out="loop_pipeline/results_bundle/gold_placements/$m"
else
  echo "mode must be on, plain or off"; exit 1
fi
CASES=(); for n in $(seq "$first" "$last"); do CASES+=(--case "$(printf 'ho_%03d' "$n")"); done
mkdir -p logs
for v in pv1 pv2a pv3b; do
  echo "=== $(date '+%F %T') claim-check $mode $m ho_$first-$last $v"
  python -m loop_pipeline.answer_loop.gold_shacl_loop --prompt-ontology gold --gold-answer placements \
    "${extra[@]}" "${more[@]}" --difficulty Hard --dataset heldout "${CASES[@]}" --variant "$v" --model "$m" \
    --max-rounds 5 --temperature 0.7 --output-dir "$out"
done 2>&1 | tee -a "logs/claimcheck_${tag}_${mode}_${m}_${first}_${last}.log"
echo "=== $(date '+%F %T') done"
