@echo off
REM ============================================================
REM  BASELINE SESSION C — reps 7-10, all 4 models, all difficulties
REM  NL feedback + control (no NL), level-1 gate + audit-level3
REM  Time estimate: ~35-40 min
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === SESSION C: NL feedback, rep 7 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r7

echo === SESSION C: Control, rep 7 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r7

echo === SESSION C: NL feedback, rep 8 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r8

echo === SESSION C: Control, rep 8 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r8

echo === SESSION C: NL feedback, rep 9 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r9

echo === SESSION C: Control, rep 9 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r9

echo === SESSION C: NL feedback, rep 10 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r10

echo === SESSION C: Control, rep 10 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r10

echo.
echo Session C complete. 8 experiments done (reps 7-10 x NL + ctrl).
echo Baseline is now complete: 10 reps x (NL + ctrl) = 20 experiments.
