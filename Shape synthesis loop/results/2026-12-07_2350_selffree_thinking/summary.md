# Shape generation 2026-12-07_2350_selffree_thinking

- **started**: 2026-12-07T23:50:07
- **finished**: 2026-12-07T23:55:03
- **gate**: self
- **naming**: free
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b-thinking | verified (r7) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | Hard | 1 | 1 | format | - | - | 16384 | 62.48 | - |
| qwen3.8-27b-thinking | Hard | 1 | 2 | format | - | - | 16384 | 61.98 | - |
| qwen3.8-27b-thinking | Hard | 1 | 3 | format | - | - | 16384 | 54.5 | - |
| qwen3.8-27b-thinking | Hard | 1 | 4 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 16218 | 48.16 | None |
| qwen3.8-27b-thinking | Hard | 1 | 5 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 6714 | 17.87 | None |
| qwen3.8-27b-thinking | Hard | 1 | 6 | self_tests | R3, R4 | - | 9292 | 26.65 | None |
| qwen3.8-27b-thinking | Hard | 1 | 7 | PASS | - | - | 6985 | 17.17 | None |
