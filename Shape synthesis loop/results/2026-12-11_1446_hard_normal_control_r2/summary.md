# Shape generation 2026-12-11_1446_hard_normal_control_r2

- **started**: 2026-12-11T14:46:56
- **finished**: 2026-12-11T14:49:58
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | verified (r7) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | sparql_syntax | - | - | 2263 | 6.61 | 5.4 |
| qwen3.8-27b | Hard | 2 | sparql_syntax | - | - | 2263 | 5.54 | 0.4 |
| qwen3.8-27b | Hard | 3 | behaviour | R1, R2, R3, R4, R5, R6, R7, R9 | 49/70 | 2279 | 5.89 | 40.5 |
| qwen3.8-27b | Hard | 4 | shacl_runtime | - | - | 2499 | 7.08 | 27.4 |
| qwen3.8-27b | Hard | 5 | behaviour | R4, R9 | 70/75 | 2499 | 6.26 | 29.8 |
| qwen3.8-27b | Hard | 6 | behaviour | R4 | 72/73 | 2561 | 6.29 | 15.2 |
| qwen3.8-27b | Hard | 7 | PASS | - | 74/74 | 2561 | 6.06 | 15.2 |
