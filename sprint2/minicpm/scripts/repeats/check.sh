#!/bin/bash
export PYTHONUTF8=1
for s in x8_repeat_main x8_repeat_flawed; do
  d=~/tp_minicpm/loop_pipeline/results_test_plan/$s/minicpm5-2b/shared
  echo "== $s: results $(find $d -name result.json 2>/dev/null | wc -l)/84, folders $(ls -d $d/*/*_pv* 2>/dev/null | wc -l)"
  echo "   errors in run.log: $(grep -cE '^[a-zA-Z_.0-9]*(Error|Exception)' $d/run.log 2>/dev/null)"
done
tail -2 ~/tp_repeats/jobR1.log; tail -2 ~/tp_repeats/jobR2.log
powershell -NoProfile -File C:/Users/<user>/tp_repeats/procs.ps1
