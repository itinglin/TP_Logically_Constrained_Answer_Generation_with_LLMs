@echo off
REM ============================================================
REM  HISTORY=FULL SESSION B — reps 4-6
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === HIST-FULL B: NL feedback, rep 4 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r4

echo === HIST-FULL B: Control, rep 4 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r4

echo === HIST-FULL B: NL feedback, rep 5 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r5

echo === HIST-FULL B: Control, rep 5 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r5

echo === HIST-FULL B: NL feedback, rep 6 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r6

echo === HIST-FULL B: Control, rep 6 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r6

echo.
echo History=full Session B complete (reps 4-6 x NL + ctrl).
