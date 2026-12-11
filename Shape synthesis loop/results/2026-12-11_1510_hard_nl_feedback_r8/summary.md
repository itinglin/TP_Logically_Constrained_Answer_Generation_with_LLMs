# Shape generation 2026-12-11_1510_hard_nl_feedback_r8

- **started**: 2026-12-11T15:10:06
- **finished**: 2026-12-11T15:13:12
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
| qwen3.8-27b | Hard | 1 | shacl_runtime | - | - | 3019 | 10.93 | 13.9 |
| qwen3.8-27b | Hard | 2 | shacl_runtime | - | - | 2101 | 5.44 | 13.0 |
| qwen3.8-27b | Hard | 3 | behaviour | R4, R5, R6, R7, R9 | 49/70 | 2091 | 5.39 | 13.8 |
| qwen3.8-27b | Hard | 4 | behaviour | R4, R5, R6, R7 | 54/68 | 2085 | 5.75 | 15.6 |
| qwen3.8-27b | Hard | 5 | behaviour | R4, R5, R7 | 70/75 | 2362 | 7.23 | 13.2 |
| qwen3.8-27b | Hard | 6 | behaviour | R4, R7 | 69/73 | 2473 | 5.85 | 19.1 |
| qwen3.8-27b | Hard | 7 | behaviour | R7 | 70/74 | 2473 | 5.84 | 21.1 |
| qwen3.8-27b | Hard | 8 | behaviour | R7 | 67/69 | 2433 | 5.83 | 15.6 |
