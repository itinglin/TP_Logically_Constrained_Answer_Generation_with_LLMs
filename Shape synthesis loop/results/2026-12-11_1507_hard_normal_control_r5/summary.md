# Shape generation 2026-12-11_1507_hard_normal_control_r5

- **started**: 2026-12-11T15:07:48
- **finished**: 2026-12-11T15:09:10
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | verified (r3) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | behaviour | R4, R5, R6, R7, R9 | 44/66 | 2959 | 9.42 | 19.9 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R6, R7 | 59/67 | 3196 | 7.8 | 18.5 |
| qwen3.8-27b | Hard | 3 | PASS | - | 70/70 | 3132 | 8.47 | 17.6 |
