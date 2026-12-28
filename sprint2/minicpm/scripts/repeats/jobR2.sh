#!/bin/bash
exec >> /c/Users/<user>/tp_repeats/jobR2.log 2>&1
cd ~/tp_minicpm || exit 1
. ~/.maki_env
export PYTHONUTF8=1 PYTHONPATH=.
WORKERS=${WORKERS:-3}
ATTEMPTS=${ATTEMPTS:-8}
echo "$(date '+%F %T') jobR2 start (workers $WORKERS, attempts $ATTEMPTS)"
.venv/Scripts/python.exe ~/tp_repeats/run_repeat.py flawed --workers $WORKERS --attempts $ATTEMPTS
rc=$?
echo "$(date '+%F %T') run exit $rc"
.venv/Scripts/python.exe rescore_loop2.py --results loop_pipeline/results_test_plan/x8_repeat_flawed/minicpm5-2b/shared --mapping "Shape synthesis loop/results/2026-12-26_2103_tp1_JS_maki-chat/maki-chat/Hard/run2/final/mapping_qwen3.8-27b-thinking.json"
echo "$(date '+%F %T') score exit $?"
