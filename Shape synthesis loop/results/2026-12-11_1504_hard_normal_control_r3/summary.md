# Shape generation 2026-12-11_1504_hard_normal_control_r3

- **started**: 2026-12-11T15:04:15
- **finished**: 2026-12-11T15:05:22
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
| qwen3.8-27b | Hard | 1 | behaviour | R4, R5, R6, R7, R9 | 46/66 | 2297 | 6.84 | 16.5 |
| qwen3.8-27b | Hard | 2 | behaviour | R6, R7 | 61/67 | 2537 | 7.38 | 13.1 |
| qwen3.8-27b | Hard | 3 | PASS | - | 70/70 | 2714 | 7.42 | 15.1 |
