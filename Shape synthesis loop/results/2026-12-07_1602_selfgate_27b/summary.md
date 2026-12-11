# Shape generation 2026-12-07_1602_selfgate_27b

- **started**: 2026-12-07T16:02:24
- **finished**: 2026-12-07T16:04:31
- **gate**: self
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | verified (r8) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | 1 | sparql_syntax | - | - | 5237 | 13.9 | None |
| qwen3.8-27b | Hard | 1 | 2 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 4836 | 12.64 | None |
| qwen3.8-27b | Hard | 1 | 3 | self_tests | R9 | - | 4870 | 13.9 | None |
| qwen3.8-27b | Hard | 1 | 4 | self_tests | R9 | - | 4870 | 12.96 | None |
| qwen3.8-27b | Hard | 1 | 5 | self_tests | R9 | - | 4920 | 14.33 | None |
| qwen3.8-27b | Hard | 1 | 6 | self_tests | R9 | - | 4920 | 13.48 | None |
| qwen3.8-27b | Hard | 1 | 7 | shacl_terms | - | - | 5007 | 13.65 | None |
| qwen3.8-27b | Hard | 1 | 8 | PASS | - | - | 5013 | 17.2 | None |
