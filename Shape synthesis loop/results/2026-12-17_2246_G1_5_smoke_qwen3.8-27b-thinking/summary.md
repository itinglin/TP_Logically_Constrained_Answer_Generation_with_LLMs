# Shape generation 2026-12-17_2246_G1_5_smoke_qwen3.8-27b-thinking

- **started**: 2026-12-17T22:46:21
- **finished**: 2026-12-17T22:51:41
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
| qwen3.8-27b-thinking run 1 | verified (r4) |
| qwen3.8-27b-thinking run 2 | verified (r3) |
| qwen3.8-27b-thinking run 3 | verified (r3) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | Hard | 1 | 1 | shacl_runtime | - | - | 10972 | 36.31 | None |
| qwen3.8-27b-thinking | Hard | 1 | 2 | sparql_syntax | - | - | 6696 | 21.16 | None |
| qwen3.8-27b-thinking | Hard | 1 | 3 | shacl_runtime | - | - | 5176 | 15.73 | None |
| qwen3.8-27b-thinking | Hard | 1 | 4 | PASS | - | - | 5293 | 17.12 | None |
| qwen3.8-27b-thinking | Hard | 2 | 1 | shacl_terms | - | - | 14366 | 46.35 | None |
| qwen3.8-27b-thinking | Hard | 2 | 2 | shacl_runtime | - | - | 3330 | 9.42 | None |
| qwen3.8-27b-thinking | Hard | 2 | 3 | PASS | - | - | 6973 | 22.84 | None |
| qwen3.8-27b-thinking | Hard | 3 | 1 | shacl_runtime | - | - | 14995 | 52.58 | None |
| qwen3.8-27b-thinking | Hard | 3 | 2 | shacl_runtime | - | - | 6463 | 18.82 | None |
| qwen3.8-27b-thinking | Hard | 3 | 3 | PASS | - | - | 9258 | 29.11 | None |
