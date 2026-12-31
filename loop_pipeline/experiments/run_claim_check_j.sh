#!/bin/bash
# Claim check with the model's own Loop 1 SHACL (method J, run1), Loop 2 arms A (SHACL hidden) and C (SHACL shown).
# The control runs (claim check off) are the existing ones in loop_pipeline/results_bundle/<model>_run1/<model>.
# usage: [TAG=name] run_claim_check_j.sh MODEL ARM FIRST LAST [more flags]    ARM: A or C;  e.g. maki-chat C 67 92
# Without more flags: --claim-check fallback, results in results_bundle_claimcheck. With more flags (e.g. --restarts 3)
# only those flags are passed (no claim check), TAG is required and the results go to results_bundle_<TAG>.
# Results: loop_pipeline/results_bundle_claimcheck/<model>_run1/<model>  (gold is deferred, as in the main runs;
# the loop verdict in result.json, loop_outcome, already grades UNSOLVABLE against the exact solver).
# MAKI_API_KEY must be set in the shell. The wordings run one after the other, one job at a time.
cd "$(dirname "$0")/../.." || exit 1
m="$1"; arm="$2"; first="$3"; last="$4"; shift 4
if [ $# -gt 0 ]; then
  [ -n "$TAG" ] || { echo "set TAG=name when passing more flags"; exit 1; }
  extra=("$@"); out="loop_pipeline/results_bundle_${TAG}/${m}_run1/$m"; log="logs/${TAG}_j_${arm}_${m}_${first}_${last}.log"
else
  extra=(--claim-check fallback); out="loop_pipeline/results_bundle_claimcheck/${m}_run1/$m"; log="logs/claimcheck_j_${arm}_${m}_${first}_${last}.log"
fi
bundle="Shape synthesis loop/Loop1_output_J/$m/free/Hard/run1"
[ -d "$bundle" ] || { echo "no J run1 bundle for $m: $bundle"; exit 1; }
case "$arm" in A) hide=(--hide-shacl);; C) hide=();; *) echo "ARM must be A or C"; exit 1;; esac
CASES=(); for n in $(seq "$first" "$last"); do CASES+=(--case "$(printf 'ho_%03d' "$n")"); done
mkdir -p logs
for v in pv1 pv2a pv3b; do
  echo "=== $(date '+%F %T') J claim-check arm $arm $m ho_$first-$last $v"
  python -m loop_pipeline.answer_loop.generated_shacl_loop --shape-gate self --naming free --difficulty Hard \
    "${CASES[@]}" --dataset heldout --model "$m" --shape-model "$m" --shape-run run1 --bundle "$bundle" \
    --max-rounds 5 --temperature 0.7 --loop-mapping call_b --defer-gold --variant "$v" "${hide[@]}" \
    "${extra[@]}" --output-dir "$out"
done 2>&1 | tee -a "$log"
echo "=== $(date '+%F %T') done"
