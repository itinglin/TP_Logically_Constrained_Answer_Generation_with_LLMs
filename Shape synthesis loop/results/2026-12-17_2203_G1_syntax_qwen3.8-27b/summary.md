# Shape generation 2026-12-17_2203_G1_syntax_qwen3.8-27b

- **started**: 2026-12-17T22:03:21
- **finished**: 2026-12-17T22:05:26
- **gate**: syntax
- **naming**: free
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2
- **verifier_level**: 3
- **prompt_version**: v2
- **own_mutations**: False
- **generation**: owl2shacl
- **dual_encoding**: False

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b run 1 | verified (r2) |
| qwen3.8-27b run 2 | verified (r1) |
| qwen3.8-27b run 3 | verified (r1) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | 1 | shacl_syntax | - | - | 3185 | 39.12 | None |
| qwen3.8-27b | Hard | 1 | 2 | PASS | - | - | 3131 | 22.01 | None |
| qwen3.8-27b | Hard | 2 | 1 | PASS | - | - | 3300 | 21.89 | None |
| qwen3.8-27b | Hard | 3 | 1 | PASS | - | - | 3077 | 16.59 | None |
