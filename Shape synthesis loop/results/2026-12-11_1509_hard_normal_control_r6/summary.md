# Shape generation 2026-12-11_1509_hard_normal_control_r6

- **started**: 2026-12-11T15:09:16
- **finished**: 2026-12-11T15:11:25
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
| qwen3.8-27b | Hard | 1 | behaviour | R4, R5, R6, R7, R9 | 46/66 | 2425 | 7.77 | 14.6 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R6, R7 | 59/67 | 2694 | 7.53 | 19.1 |
| qwen3.8-27b | Hard | 3 | behaviour | R4, R7 | 67/70 | 2857 | 8.47 | 15.3 |
| qwen3.8-27b | Hard | 4 | behaviour | R7 | 65/68 | 2848 | 7.48 | 16.8 |
| qwen3.8-27b | Hard | 5 | PASS | - | 75/75 | 3122 | 8.06 | 22.7 |
