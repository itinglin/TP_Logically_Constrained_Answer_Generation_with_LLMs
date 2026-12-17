# Shape generation 2026-12-17_2246_G1_5_smoke_qwen3.8-27b

- **started**: 2026-12-17T22:46:21
- **finished**: 2026-12-17T22:51:19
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
| qwen3.8-27b run 1 | not_verified (r8) |
| qwen3.8-27b run 2 | verified (r5) |
| qwen3.8-27b run 3 | not_verified (r8) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | 1 | shacl_runtime | - | - | 3539 | 10.95 | None |
| qwen3.8-27b | Hard | 1 | 2 | shacl_runtime | - | - | 3522 | 10.25 | None |
| qwen3.8-27b | Hard | 1 | 3 | shacl_runtime | - | - | 3522 | 11.6 | None |
| qwen3.8-27b | Hard | 1 | 4 | shacl_runtime | - | - | 3164 | 9.36 | None |
| qwen3.8-27b | Hard | 1 | 5 | shacl_runtime | - | - | 3167 | 9.32 | None |
| qwen3.8-27b | Hard | 1 | 6 | shacl_runtime | - | - | 3167 | 9.0 | None |
| qwen3.8-27b | Hard | 1 | 7 | shacl_runtime | - | - | 3199 | 9.2 | None |
| qwen3.8-27b | Hard | 1 | 8 | shacl_runtime | - | - | 3201 | 8.88 | None |
| qwen3.8-27b | Hard | 2 | 1 | shacl_runtime | - | - | 3384 | 9.79 | None |
| qwen3.8-27b | Hard | 2 | 2 | shacl_runtime | - | - | 3384 | 9.49 | None |
| qwen3.8-27b | Hard | 2 | 3 | shacl_runtime | - | - | 3410 | 9.59 | None |
| qwen3.8-27b | Hard | 2 | 4 | shacl_runtime | - | - | 3552 | 10.56 | None |
| qwen3.8-27b | Hard | 2 | 5 | PASS | - | - | 4071 | 12.58 | None |
| qwen3.8-27b | Hard | 3 | 1 | shacl_syntax | - | - | 3079 | 8.9 | None |
| qwen3.8-27b | Hard | 3 | 2 | shacl_runtime | - | - | 2940 | 7.91 | None |
| qwen3.8-27b | Hard | 3 | 3 | shacl_runtime | - | - | 2940 | 8.17 | None |
| qwen3.8-27b | Hard | 3 | 4 | shacl_runtime | - | - | 2967 | 8.42 | None |
| qwen3.8-27b | Hard | 3 | 5 | shacl_runtime | - | - | 2940 | 8.33 | None |
| qwen3.8-27b | Hard | 3 | 6 | shacl_runtime | - | - | 2940 | 7.93 | None |
| qwen3.8-27b | Hard | 3 | 7 | shacl_runtime | - | - | 2940 | 8.0 | None |
| qwen3.8-27b | Hard | 3 | 8 | shacl_runtime | - | - | 2940 | 8.45 | None |
