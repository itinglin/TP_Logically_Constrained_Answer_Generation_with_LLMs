# Shape generation 2026-12-17_2246_G1_5_smoke_maki-chat

- **started**: 2026-12-17T22:46:21
- **finished**: 2026-12-17T22:50:47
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
| maki-chat run 1 | not_verified (r8) |
| maki-chat run 2 | verified (r6) |
| maki-chat run 3 | verified (r4) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | Hard | 1 | 1 | shacl_terms | - | - | 4164 | 14.14 | None |
| maki-chat | Hard | 1 | 2 | shacl_terms | - | - | 3387 | 10.58 | None |
| maki-chat | Hard | 1 | 3 | shacl_terms | - | - | 3387 | 10.24 | None |
| maki-chat | Hard | 1 | 4 | shacl_syntax | - | - | 4550 | 15.52 | None |
| maki-chat | Hard | 1 | 5 | sparql_syntax | - | - | 3380 | 9.99 | None |
| maki-chat | Hard | 1 | 6 | sparql_syntax | - | - | 3380 | 9.56 | None |
| maki-chat | Hard | 1 | 7 | sparql_syntax | - | - | 3372 | 9.62 | None |
| maki-chat | Hard | 1 | 8 | sparql_syntax | - | - | 3377 | 9.53 | None |
| maki-chat | Hard | 2 | 1 | shacl_runtime | - | - | 3366 | 9.53 | None |
| maki-chat | Hard | 2 | 2 | shacl_runtime | - | - | 3366 | 9.51 | None |
| maki-chat | Hard | 2 | 3 | shacl_runtime | - | - | 3384 | 9.7 | None |
| maki-chat | Hard | 2 | 4 | shacl_runtime | - | - | 3384 | 9.28 | None |
| maki-chat | Hard | 2 | 5 | shacl_runtime | - | - | 3336 | 9.33 | None |
| maki-chat | Hard | 2 | 6 | PASS | - | - | 3327 | 9.31 | None |
| maki-chat | Hard | 3 | 1 | shacl_runtime | - | - | 3071 | 9.05 | None |
| maki-chat | Hard | 3 | 2 | shacl_runtime | - | - | 2993 | 8.01 | None |
| maki-chat | Hard | 3 | 3 | shacl_runtime | - | - | 2993 | 8.4 | None |
| maki-chat | Hard | 3 | 4 | PASS | - | - | 2984 | 8.15 | None |
