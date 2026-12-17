# Shape generation 2026-12-17_2203_J_rerun_free_qwen3.8-27b

- **started**: 2026-12-17T22:03:21
- **finished**: 2026-12-17T22:16:03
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
| qwen3.8-27b run 1 | not_verified (r8) |
| qwen3.8-27b run 2 | not_verified (r8) |
| qwen3.8-27b run 3 | not_verified (r8) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | 1 | format | - | - | 6859 | 64.95 | - |
| qwen3.8-27b | Hard | 1 | 2 | ontology | - | - | 7100 | 42.56 | 0.0 |
| qwen3.8-27b | Hard | 1 | 3 | shacl_runtime | - | - | 7409 | 21.82 | 0.5 |
| qwen3.8-27b | Hard | 1 | 4 | shacl_runtime | - | - | 7069 | 20.79 | 0.4 |
| qwen3.8-27b | Hard | 1 | 5 | shacl_runtime | - | - | 7069 | 18.86 | 2.8 |
| qwen3.8-27b | Hard | 1 | 6 | shacl_runtime | - | - | 7087 | 18.77 | 0.9 |
| qwen3.8-27b | Hard | 1 | 7 | format | - | - | 6473 | 17.94 | - |
| qwen3.8-27b | Hard | 1 | 8 | shacl_runtime | - | - | 7086 | 19.32 | 0.4 |
| qwen3.8-27b | Hard | 2 | 1 | format | - | - | 6211 | 17.09 | - |
| qwen3.8-27b | Hard | 2 | 2 | ontology | - | - | 6407 | 18.62 | 0.2 |
| qwen3.8-27b | Hard | 2 | 3 | sparql_syntax | - | - | 6374 | 16.03 | 0.1 |
| qwen3.8-27b | Hard | 2 | 4 | sparql_syntax | - | - | 6363 | 17.2 | 0.1 |
| qwen3.8-27b | Hard | 2 | 5 | sparql_syntax | - | - | 6363 | 17.58 | 0.1 |
| qwen3.8-27b | Hard | 2 | 6 | shacl_runtime | - | - | 6389 | 17.59 | 0.6 |
| qwen3.8-27b | Hard | 2 | 7 | shacl_runtime | - | - | 6299 | 17.36 | 0.6 |
| qwen3.8-27b | Hard | 2 | 8 | shacl_runtime | - | - | 6299 | 16.4 | 0.9 |
| qwen3.8-27b | Hard | 3 | 1 | format | - | - | 7005 | 18.79 | - |
| qwen3.8-27b | Hard | 3 | 2 | ontology | - | - | 7317 | 19.57 | 0.0 |
| qwen3.8-27b | Hard | 3 | 3 | shacl_runtime | - | - | 7323 | 19.62 | 1.3 |
| qwen3.8-27b | Hard | 3 | 4 | shacl_runtime | - | - | 7323 | 19.39 | 0.6 |
| qwen3.8-27b | Hard | 3 | 5 | ontology_syntax | - | - | 7323 | 19.47 | 0.0 |
| qwen3.8-27b | Hard | 3 | 6 | shacl_runtime | - | - | 7323 | 18.48 | 0.7 |
| qwen3.8-27b | Hard | 3 | 7 | shacl_runtime | - | - | 7323 | 18.51 | 0.8 |
| qwen3.8-27b | Hard | 3 | 8 | shacl_runtime | - | - | 7370 | 19.18 | 0.4 |

## 3. Score with the full test battery (level 3, never sent to the LLM)

| model | difficulty | verifier level | verified at that level | level 3 passed | stage | rules not OK |
|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 2 | False | False | shacl_runtime | - |
| qwen3.8-27b | Hard | 2 | False | False | shacl_runtime | - |
| qwen3.8-27b | Hard | 2 | False | False | shacl_runtime | - |
