@echo off
REM ============================================================
REM  CROSS-MODEL REPHRASER — Session 3 of 3
REM  Main: qwen3.8-27b-thinking → Rephraser: qwen3.8-27b
REM  Main: qwen3.8-27b → Rephraser: maki-chat, qwen3.8-27b-short, qwen3.8-27b-thinking
REM
REM  5 reps per combo
REM  Time estimate: ~30-40 min
REM  Run from: "Shape synthesis loop" directory
REM ============================================================

set CFG=configs\full_experiment.toml

echo === CROSS: main=qwen3.8-27b-thinking, rephraser=qwen3.8-27b ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models qwen3.8-27b-thinking --rephraser-model qwen3.8-27b --tag xreph_thinking_base_r%%i
)

echo === CROSS: main=qwen3.8-27b, rephraser=maki-chat ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models qwen3.8-27b --rephraser-model maki-chat --tag xreph_base_maki_r%%i
)

echo === CROSS: main=qwen3.8-27b, rephraser=qwen3.8-27b-short ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models qwen3.8-27b --rephraser-model qwen3.8-27b-short --tag xreph_base_short_r%%i
)

echo === CROSS: main=qwen3.8-27b, rephraser=qwen3.8-27b-thinking ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models qwen3.8-27b --rephraser-model qwen3.8-27b-thinking --tag xreph_base_thinking_r%%i
)

echo.
echo Cross-model session 3 complete (4 combos x 5 reps each = 20 experiments).
echo All 12 cross-model rephraser combos done: 60 experiments total.
