# Shape generation 2026-12-11_1446_hard_nl_feedback_r5

- **started**: 2026-12-11T14:46:42
- **finished**: 2026-12-11T14:48:39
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
| qwen3.8-27b | Hard | 1 | behaviour | R4, R5, R6, R7, R9 | 46/66 | 3190 | 10.18 | 27.0 |
| qwen3.8-27b | Hard | 2 | behaviour | R6, R7, R9 | 59/67 | 2753 | 7.71 | 33.2 |
| qwen3.8-27b | Hard | 3 | PASS | - | 70/70 | 2971 | 8.18 | 28.6 |
