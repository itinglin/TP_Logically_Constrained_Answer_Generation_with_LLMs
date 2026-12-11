# Shape generation 2026-12-11_1505_hard_normal_control_r4

- **started**: 2026-12-11T15:05:33
- **finished**: 2026-12-11T15:07:43
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | not_verified (r8) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | sparql_syntax | - | - | 2870 | 10.53 | 0.6 |
| qwen3.8-27b | Hard | 2 | behaviour | R3, R4, R5, R6, R7, R9 | 49/67 | 2458 | 6.29 | 37.0 |
| qwen3.8-27b | Hard | 3 | behaviour | R3, R4, R5, R6, R7 | 49/70 | 2481 | 6.76 | 29.6 |
| qwen3.8-27b | Hard | 4 | sparql_syntax | - | - | 3719 | 11.81 | 0.4 |
| qwen3.8-27b | Hard | 5 | sparql_syntax | - | - | 2570 | 6.77 | 0.1 |
| qwen3.8-27b | Hard | 6 | sparql_syntax | - | - | 2570 | 6.32 | 0.1 |
| qwen3.8-27b | Hard | 7 | sparql_syntax | - | - | 2582 | 6.29 | 0.1 |
| qwen3.8-27b | Hard | 8 | sparql_syntax | - | - | 2582 | 6.3 | 0.1 |
