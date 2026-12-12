@echo off
REM ============================================================
REM  BASELINE SESSION B — reps 4-6, all 4 models, all difficulties
REM  NL feedback + control (no NL), level-1 gate + audit-level3
REM  Time estimate: ~25-30 min
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === SESSION B: NL feedback, rep 4 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r4

echo === SESSION B: Control, rep 4 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r4

echo === SESSION B: NL feedback, rep 5 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r5

echo === SESSION B: Control, rep 5 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r5

echo === SESSION B: NL feedback, rep 6 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r6

echo === SESSION B: Control, rep 6 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r6

echo.
echo Session B complete. 6 experiments done (reps 4-6 x NL + ctrl).
