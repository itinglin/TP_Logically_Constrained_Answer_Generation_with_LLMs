# Shape generation 2026-12-11_1507_hard_nl_feedback_r7

- **started**: 2026-12-11T15:07:21
- **finished**: 2026-12-11T15:09:56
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

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | behaviour | R4, R5, R6, R7, R9 | 45/66 | 2917 | 9.64 | 10.3 |
| qwen3.8-27b | Hard | 2 | sparql_syntax | - | - | 2081 | 5.21 | 0.1 |
| qwen3.8-27b | Hard | 3 | behaviour | R4, R5, R6, R7 | 55/70 | 2070 | 5.93 | 14.5 |
| qwen3.8-27b | Hard | 4 | behaviour | R7 | 66/68 | 2392 | 6.07 | 15.6 |
| qwen3.8-27b | Hard | 5 | behaviour | R7 | 72/75 | 2422 | 5.72 | 18.7 |
| qwen3.8-27b | Hard | 6 | sparql_syntax | - | - | 2535 | 7.05 | 0.3 |
| qwen3.8-27b | Hard | 7 | behaviour | R7 | 72/74 | 2393 | 6.4 | 15.0 |
| qwen3.8-27b | Hard | 8 | PASS | - | 69/69 | 2533 | 7.16 | 18.1 |
