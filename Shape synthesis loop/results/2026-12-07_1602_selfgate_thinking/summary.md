# Shape generation 2026-12-07_1602_selfgate_thinking

- **started**: 2026-12-07T16:02:31
- **finished**: 2026-12-07T16:06:07
- **gate**: self
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b-thinking | verified (r5) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | Hard | 1 | 1 | format | - | - | 16384 | 59.0 | - |
| qwen3.8-27b-thinking | Hard | 1 | 2 | shacl_syntax | - | - | 10871 | 38.98 | None |
| qwen3.8-27b-thinking | Hard | 1 | 3 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 12644 | 46.11 | None |
| qwen3.8-27b-thinking | Hard | 1 | 4 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 9093 | 25.89 | None |
| qwen3.8-27b-thinking | Hard | 1 | 5 | PASS | - | - | 11707 | 41.29 | None |
