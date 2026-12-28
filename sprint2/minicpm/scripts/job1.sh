#!/bin/bash
# Copied from ~/tp_analysis/job1.sh on 2026-12-28 for the sprint2_minicpm package (the local log path was replaced by $HOME/...).
exec >> "$HOME/tp_analysis/job1.log" 2>&1
cd ~/tp_minicpm || exit 1
. ~/.maki_env
export PYTHONUTF8=1 PYTHONPATH=.
echo "$(date '+%F %T') job 1 start"
.venv/Scripts/python.exe ~/tp_analysis/run_flawed.py
rc=$?
echo "$(date '+%F %T') run exit $rc"
.venv/Scripts/python.exe rescore_loop2.py --results loop_pipeline/results_test_plan/x5_flawed_makichat_run2/minicpm5-2b/shared --mapping "Shape synthesis loop/results/2026-12-26_2103_tp1_JS_maki-chat/maki-chat/Hard/run2/final/mapping_qwen3.8-27b-thinking.json"
echo "$(date '+%F %T') score exit $?"
