# Shape generation 2026-12-17_2203_G1_syntax_maki-chat

- **started**: 2026-12-17T22:03:21
- **finished**: 2026-12-17T22:06:53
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
| maki-chat run 1 | verified (r2) |
| maki-chat run 2 | verified (r1) |
| maki-chat run 3 | verified (r5) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | Hard | 1 | 1 | shacl_terms | - | - | 3459 | 45.92 | None |
| maki-chat | Hard | 1 | 2 | PASS | - | - | 3525 | 22.55 | None |
| maki-chat | Hard | 2 | 1 | PASS | - | - | 3507 | 24.35 | None |
| maki-chat | Hard | 3 | 1 | sparql_syntax | - | - | 3190 | 10.49 | None |
| maki-chat | Hard | 3 | 2 | sparql_syntax | - | - | 3190 | 10.19 | None |
| maki-chat | Hard | 3 | 3 | sparql_syntax | - | - | 3190 | 10.92 | None |
| maki-chat | Hard | 3 | 4 | sparql_syntax | - | - | 3190 | 10.3 | None |
| maki-chat | Hard | 3 | 5 | PASS | - | - | 3184 | 9.4 | None |
