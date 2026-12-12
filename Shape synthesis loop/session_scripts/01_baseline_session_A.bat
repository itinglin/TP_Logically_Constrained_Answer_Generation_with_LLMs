@echo off
REM ============================================================
REM  BASELINE SESSION A — reps 1-3, all 4 models, all difficulties
REM  NL feedback + control (no NL), level-1 gate + audit-level3
REM  Time estimate: ~25-30 min
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === SESSION A: NL feedback, rep 1 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r1

echo === SESSION A: Control, rep 1 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r1

echo === SESSION A: NL feedback, rep 2 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r2

echo === SESSION A: Control, rep 2 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r2

echo === SESSION A: NL feedback, rep 3 ===
python shape_loop.py %CFG% --nl-feedback --tag baseline_nl_r3

echo === SESSION A: Control, rep 3 ===
python shape_loop.py %CFG% --tag baseline_ctrl_r3

echo.
echo Session A complete. 6 experiments done (reps 1-3 x NL + ctrl).
