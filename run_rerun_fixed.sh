#!/usr/bin/env bash
# Rerun after the gate audit fixes (12 Dec 2026, commit with gate_fixes.patch + ?this fix).
#   nohup bash run_rerun_fixed.sh > logs/rerun_fixed.out 2>&1 &
# 1. Every held-out score made before the fixes (strict query prefixes) is moved aside:
#    final/evaluation -> final/evaluation_strict. Unscored runs are left out of compare_methods.py.
# 2. D, E, I, J run again under the fixed code: Hard fixed, Hard free, Medium (tags fixed_DEIJ*).
# 3. The old A, B, C, F, G, H runs are only re-scored with the fixed scorer (their loops ran with the old
#    section parser, so a "# SHACL ..." comment could still have cost them rounds). Old D, E, I, J stay unscored.
# 4. One table: logs/compare_methods_fixed.md
set -uo pipefail
cd "$(dirname "$0")"
PY="${PY:-.venv/bin/python}"
R="Shape synthesis loop/results"
echo "=== start $(date)"
moved=0
for ev in "$R"/*_{plan_20261211,plan_20261211_Bfix,final_EFGH,final_D_free,final_D_em,final_EG_free,final_EG_em,night_IJ,night_IJ_free,night_IJ_med}_*/*/*/run*/final/evaluation; do
  [ -d "$ev" ] || continue
  [ -e "${ev}_strict" ] || { mv "$ev" "${ev}_strict"; moved=$((moved+1)); }
done
echo "moved $moved old evaluations to evaluation_strict"
TAG=fixed_DEIJ CONDITIONS="D E I J" bash run_action_plan.sh
TAG=fixed_DEIJ_free NAMING=free CONDITIONS="D E I J" bash run_action_plan.sh
TAG=fixed_DEIJ_med DIFFICULTIES="Medium" CONDITIONS="D E I J" bash run_action_plan.sh
echo "=== re-score old A B C F G H $(date)"
SCORE_ONLY=1 TAG=plan_20261211 CONDITIONS="A B C" bash run_action_plan.sh
SCORE_ONLY=1 TAG=plan_20261211_Bfix CONDITIONS="B" bash run_action_plan.sh
SCORE_ONLY=1 TAG=final_EFGH CONDITIONS="F G H" bash run_action_plan.sh
"$PY" compare_methods.py --out logs/compare_methods_fixed.md
echo "=== done $(date)"
