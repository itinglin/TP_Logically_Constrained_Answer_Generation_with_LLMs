# Shape generation 2026-12-07_1602_selfgate_short

- **started**: 2026-12-07T16:02:08
- **finished**: 2026-12-07T16:03:20
- **gate**: self
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b-short | verified (r3) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-short | Hard | 1 | 1 | format | - | - | 16384 | 41.36 | - |
| qwen3.8-27b-short | Hard | 1 | 2 | self_tests | R1, R2, R3, R4, R5, R6, R7 | - | 4735 | 13.33 | None |
| qwen3.8-27b-short | Hard | 1 | 3 | PASS | - | - | 4755 | 13.41 | None |
