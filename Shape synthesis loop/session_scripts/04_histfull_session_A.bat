@echo off
REM ============================================================
REM  HISTORY=FULL SESSION A — reps 1-3, all 4 models, all difficulties
REM  NL + control, history=full (all rounds in context), audit-level3
REM  Time estimate: ~30-35 min (each round is longer due to larger context)
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === HIST-FULL A: NL feedback, rep 1 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r1

echo === HIST-FULL A: Control, rep 1 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r1

echo === HIST-FULL A: NL feedback, rep 2 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r2

echo === HIST-FULL A: Control, rep 2 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r2

echo === HIST-FULL A: NL feedback, rep 3 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r3

echo === HIST-FULL A: Control, rep 3 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r3

echo.
echo History=full Session A complete (reps 1-3 x NL + ctrl).
