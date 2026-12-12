@echo off
REM ============================================================
REM  PILOT — 1 rep, all 4 models, all difficulties, NL only
REM  Purpose: verify new tracking fields work before full run
REM  Time estimate: ~25 min
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === PILOT: NL feedback, 1 rep ===
python shape_loop.py %CFG% --nl-feedback --tag pilot_nl_r1 --note "pilot: verify nl_tokens nl_seconds nl_fallback stage_sequence tracking"

echo.
echo Done. Check the latest results\ folder for:
echo   stats.jsonl  - should have nl_tokens, nl_seconds, nl_fallback, nl_rephraser_model per round
echo   experiment.json - should have nl_feedback=true, rephraser_model=null
echo   stage_sequence in the return value (printed to console or in experiment.json)
