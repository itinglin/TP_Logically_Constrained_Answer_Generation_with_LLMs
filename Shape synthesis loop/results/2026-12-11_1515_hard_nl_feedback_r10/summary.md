# Shape generation 2026-12-11_1515_hard_nl_feedback_r10

- **started**: 2026-12-11T15:15:00
- **finished**: 2026-12-11T15:16:35
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | verified (r6) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | shacl_syntax | - | - | 3562 | 11.13 | 0.0 |
| qwen3.8-27b | Hard | 2 | shacl_syntax | - | - | 2254 | 5.52 | 0.0 |
| qwen3.8-27b | Hard | 3 | behaviour | R4, R5, R6, R7, R9 | 49/70 | 2512 | 5.93 | 11.9 |
| qwen3.8-27b | Hard | 4 | behaviour | R4, R5, R6, R7 | 54/68 | 2339 | 5.52 | 9.6 |
| qwen3.8-27b | Hard | 5 | behaviour | R5, R7 | 71/75 | 2789 | 6.65 | 13.3 |
| qwen3.8-27b | Hard | 6 | PASS | - | 73/73 | 3089 | 7.67 | 12.6 |
