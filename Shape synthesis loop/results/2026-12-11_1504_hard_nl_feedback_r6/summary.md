# Shape generation 2026-12-11_1504_hard_nl_feedback_r6

- **started**: 2026-12-11T15:04:07
- **finished**: 2026-12-11T15:07:16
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
| qwen3.8-27b | Hard | 1 | shacl_runtime | - | - | 2392 | 6.89 | 5.5 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R5, R6, R7, R9 | 46/67 | 2126 | 5.09 | 19.3 |
| qwen3.8-27b | Hard | 3 | behaviour | R6, R7 | 64/70 | 2331 | 6.07 | 18.9 |
| qwen3.8-27b | Hard | 4 | behaviour | R4, R7, R9 | 60/68 | 2305 | 6.17 | 15.4 |
| qwen3.8-27b | Hard | 5 | behaviour | R4 | 74/75 | 2520 | 6.96 | 15.3 |
| qwen3.8-27b | Hard | 6 | behaviour | R4 | 72/73 | 2520 | 7.23 | 18.4 |
| qwen3.8-27b | Hard | 7 | behaviour | R4 | 72/74 | 2479 | 6.55 | 22.0 |
| qwen3.8-27b | Hard | 8 | PASS | - | 69/69 | 2512 | 5.93 | 13.5 |
