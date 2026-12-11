# Shape generation 2026-12-11_1446_hard_nl_feedback_r4

- **started**: 2026-12-11T14:46:35
- **finished**: 2026-12-11T14:49:10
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
| qwen3.8-27b | Hard | 1 | behaviour | R4, R5, R6, R7, R9 | 46/66 | 2300 | 6.53 | 11.9 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R6, R7 | 57/67 | 2318 | 5.68 | 22.0 |
| qwen3.8-27b | Hard | 3 | behaviour | R7 | 69/70 | 2618 | 6.56 | 31.7 |
| qwen3.8-27b | Hard | 4 | behaviour | R7 | 66/68 | 2448 | 6.36 | 27.9 |
| qwen3.8-27b | Hard | 5 | PASS | - | 75/75 | 2603 | 6.55 | 25.3 |
