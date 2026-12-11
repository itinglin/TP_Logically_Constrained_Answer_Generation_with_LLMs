# Shape generation 2026-12-11_1441_hard_nl_feedback_r3b

- **started**: 2026-12-11T14:41:38
- **finished**: 2026-12-11T14:45:49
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
| qwen3.8-27b | Hard | 1 | sparql_syntax | - | - | 5894 | 14.73 | 0.9 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R5, R6, R7, R9 | 44/67 | 2283 | 5.75 | 11.3 |
| qwen3.8-27b | Hard | 3 | behaviour | R4, R6, R7 | 62/70 | 5467 | 13.06 | 41.8 |
| qwen3.8-27b | Hard | 4 | behaviour | R4, R7 | 56/68 | 3973 | 10.03 | 40.4 |
| qwen3.8-27b | Hard | 5 | behaviour | R4, R7 | 53/75 | 3973 | 9.78 | 54.9 |
| qwen3.8-27b | Hard | 6 | behaviour | R5, R6, R7 | 65/73 | 2604 | 7.08 | 10.8 |
| qwen3.8-27b | Hard | 7 | PASS | - | 74/74 | 2678 | 6.66 | 17.6 |
