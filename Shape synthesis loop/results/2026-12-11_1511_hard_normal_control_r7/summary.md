# Shape generation 2026-12-11_1511_hard_normal_control_r7

- **started**: 2026-12-11T15:11:34
- **finished**: 2026-12-11T15:12:56
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | verified (r4) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | shacl_syntax | - | - | 2784 | 10.33 | 0.1 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R5, R6, R7, R9 | 46/67 | 2837 | 7.79 | 17.4 |
| qwen3.8-27b | Hard | 3 | behaviour | R7 | 68/70 | 2810 | 7.7 | 15.2 |
| qwen3.8-27b | Hard | 4 | PASS | - | 68/68 | 2892 | 7.62 | 15.1 |
