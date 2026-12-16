#!/usr/bin/env bash
# Overnight job (11/12 Dec 2026): clause examples (conditions I, J) on Hard fixed, Hard free and Medium,
# Loop 2 on one passing E (owl2shacl) bundle per model, then one comparison table over all runs.
#   nohup bash run_overnight.sh > logs/overnight.out 2>&1 &
set -uo pipefail
cd "$(dirname "$0")"
PY="${PY:-.venv/bin/python}"
echo "=== start $(date)"
TAG=night_IJ CONDITIONS="I J" bash run_action_plan.sh
TAG=night_IJ_free NAMING=free CONDITIONS="I J" bash run_action_plan.sh
TAG=night_IJ_med DIFFICULTIES="Medium" CONDITIONS="I J" bash run_action_plan.sh
echo "=== Loop 2 on E bundles $(date)"
B=()
for m in maki-chat qwen3.8-27b qwen3.8-27b-short qwen3.8-27b-thinking; do
  for f in "Shape synthesis loop"/results/*final_EFGH_E_$m/$m/Hard/run*/final; do
    if grep -q '"verified": true' "$f/status.json" 2>/dev/null; then B+=("$f"); break; fi
  done
done
[ ${#B[@]} -gt 0 ] && TAG=loop2_E bash run_loop2_action_plan.sh "${B[@]}"
echo "=== comparison $(date)"
"$PY" compare_methods.py --out logs/compare_methods.md
echo "=== done $(date)"
