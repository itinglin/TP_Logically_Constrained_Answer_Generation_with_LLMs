@echo off
REM ============================================================
REM  CROSS-MODEL REPHRASER — Session 1 of 3
REM  Main: maki-chat  → Rephraser: qwen3.8-27b-short, qwen3.8-27b-thinking, qwen3.8-27b
REM  Main: qwen3.8-27b-short → Rephraser: maki-chat
REM
REM  5 reps per combo (adjust if you want more/fewer)
REM  Time estimate: ~30-40 min
REM  Run from: "Shape synthesis loop" directory
REM
REM  Design: NL feedback only (baseline already covers same-model rephrasing)
REM          history=last, level-1 gate + audit-level3
REM ============================================================

set CFG=configs\full_experiment.toml

echo === CROSS: main=maki-chat, rephraser=qwen3.8-27b-short ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models maki-chat --rephraser-model qwen3.8-27b-short --tag xreph_maki_short_r%%i
)

echo === CROSS: main=maki-chat, rephraser=qwen3.8-27b-thinking ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models maki-chat --rephraser-model qwen3.8-27b-thinking --tag xreph_maki_thinking_r%%i
)

echo === CROSS: main=maki-chat, rephraser=qwen3.8-27b ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models maki-chat --rephraser-model qwen3.8-27b --tag xreph_maki_base_r%%i
)

echo === CROSS: main=qwen3.8-27b-short, rephraser=maki-chat ===
for /L %%i in (1,1,5) do (
    echo   -- rep %%i
    python shape_loop.py %CFG% --nl-feedback --models qwen3.8-27b-short --rephraser-model maki-chat --tag xreph_short_maki_r%%i
)

echo.
echo Cross-model session 1 complete (4 combos x 5 reps each = 20 experiments).
