@echo off
REM ============================================================
REM  HISTORY=FULL SESSION C — reps 7-10
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === HIST-FULL C: NL feedback, rep 7 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r7

echo === HIST-FULL C: Control, rep 7 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r7

echo === HIST-FULL C: NL feedback, rep 8 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r8

echo === HIST-FULL C: Control, rep 8 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r8

echo === HIST-FULL C: NL feedback, rep 9 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r9

echo === HIST-FULL C: Control, rep 9 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r9

echo === HIST-FULL C: NL feedback, rep 10 ===
python shape_loop.py %CFG% --nl-feedback --history full --tag histfull_nl_r10

echo === HIST-FULL C: Control, rep 10 ===
python shape_loop.py %CFG% --history full --tag histfull_ctrl_r10

echo.
echo History=full Session C complete (reps 7-10 x NL + ctrl).
echo History=full experiment done: 10 reps x (NL + ctrl) = 20 experiments.
