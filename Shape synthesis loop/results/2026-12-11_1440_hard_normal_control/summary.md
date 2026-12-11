# Shape generation 2026-12-11_1440_hard_normal_control

- **started**: 2026-12-11T14:40:00
- **finished**: 2026-12-11T14:41:33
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
| qwen3.8-27b | Hard | 1 | shacl_runtime | - | - | 2676 | 7.98 | 8.2 |
| qwen3.8-27b | Hard | 2 | sparql_syntax | - | - | 2929 | 7.58 | 0.1 |
| qwen3.8-27b | Hard | 3 | behaviour | R4, R5, R6, R7, R9 | 49/70 | 2678 | 6.96 | 17.0 |
| qwen3.8-27b | Hard | 4 | behaviour | R7 | 66/68 | 3087 | 7.76 | 13.6 |
| qwen3.8-27b | Hard | 5 | PASS | - | 75/75 | 3150 | 8.02 | 14.7 |
