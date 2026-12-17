# Shape generation 2026-12-17_2203_J_rerun_free_maki-chat

- **started**: 2026-12-17T22:03:21
- **finished**: 2026-12-17T22:13:35
- **gate**: gold
- **naming**: free
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2
- **verifier_level**: 2
- **prompt_version**: v2
- **own_mutations**: False
- **generation**: owl2shacl
- **dual_encoding**: False

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| maki-chat run 1 | verified (r5) |
| maki-chat run 2 | verified (r5) |
| maki-chat run 3 | verified (r7) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | Hard | 1 | 1 | format | - | - | 5783 | 61.23 | - |
| maki-chat | Hard | 1 | 2 | shacl_runtime | - | - | 5952 | 31.82 | 0.4 |
| maki-chat | Hard | 1 | 3 | shacl_runtime | - | - | 5952 | 22.43 | 0.6 |
| maki-chat | Hard | 1 | 4 | shacl_runtime | - | - | 5977 | 17.43 | 0.4 |
| maki-chat | Hard | 1 | 5 | PASS | - | - | 5861 | 17.61 | 1.8 |
| maki-chat | Hard | 2 | 1 | format | - | - | 6843 | 17.88 | - |
| maki-chat | Hard | 2 | 2 | ontology | - | - | 7129 | 17.8 | 0.0 |
| maki-chat | Hard | 2 | 3 | shacl_runtime | - | - | 7094 | 19.43 | 0.4 |
| maki-chat | Hard | 2 | 4 | shacl_runtime | - | - | 7094 | 18.74 | 0.8 |
| maki-chat | Hard | 2 | 5 | PASS | - | - | 7073 | 18.83 | 3.4 |
| maki-chat | Hard | 3 | 1 | format | - | - | 7432 | 20.73 | - |
| maki-chat | Hard | 3 | 2 | ontology | - | - | 7733 | 19.94 | 0.0 |
| maki-chat | Hard | 3 | 3 | shacl_runtime | - | - | 7683 | 20.89 | 0.9 |
| maki-chat | Hard | 3 | 4 | shacl_runtime | - | - | 7683 | 21.43 | 1.1 |
| maki-chat | Hard | 3 | 5 | shacl_runtime | - | - | 7683 | 20.17 | 1.0 |
| maki-chat | Hard | 3 | 6 | sparql_focus | - | - | 8766 | 22.42 | 0.1 |
| maki-chat | Hard | 3 | 7 | PASS | - | - | 7353 | 19.8 | 1.8 |

## 3. Score with the full test battery (level 3, never sent to the LLM)

| model | difficulty | verifier level | verified at that level | level 3 passed | stage | rules not OK |
|---|---|---|---|---|---|---|
| maki-chat | Hard | 2 | True | True | - | - |
| maki-chat | Hard | 2 | True | True | - | - |
| maki-chat | Hard | 2 | True | True | - | - |
