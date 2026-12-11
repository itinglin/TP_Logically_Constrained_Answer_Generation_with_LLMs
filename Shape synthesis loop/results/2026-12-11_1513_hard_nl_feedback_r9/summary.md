# Shape generation 2026-12-11_1513_hard_nl_feedback_r9

- **started**: 2026-12-11T15:13:18
- **finished**: 2026-12-11T15:14:54
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | verified (r5) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | sparql_syntax | - | - | 3358 | 9.86 | 0.6 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R5, R6, R7, R9 | 46/67 | 2882 | 7.0 | 11.5 |
| qwen3.8-27b | Hard | 3 | behaviour | R4, R6, R7, R9 | 56/70 | 2874 | 7.09 | 12.0 |
| qwen3.8-27b | Hard | 4 | behaviour | R7, R9 | 62/68 | 3236 | 8.58 | 12.2 |
| qwen3.8-27b | Hard | 5 | PASS | - | 75/75 | 3361 | 8.09 | 13.9 |
