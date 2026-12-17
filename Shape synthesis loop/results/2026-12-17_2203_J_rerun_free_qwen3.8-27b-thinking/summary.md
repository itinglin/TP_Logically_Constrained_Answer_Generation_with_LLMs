# Shape generation 2026-12-17_2203_J_rerun_free_qwen3.8-27b-thinking

- **started**: 2026-12-17T22:03:21
- **finished**: 2026-12-17T22:17:26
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
| qwen3.8-27b-thinking run 1 | verified (r3) |
| qwen3.8-27b-thinking run 2 | verified (r6) |
| qwen3.8-27b-thinking run 3 | verified (r8) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | Hard | 1 | 1 | format | - | - | 16384 | 124.52 | - |
| qwen3.8-27b-thinking | Hard | 1 | 2 | shacl_runtime | - | - | 7659 | 23.83 | 0.5 |
| qwen3.8-27b-thinking | Hard | 1 | 3 | PASS | - | - | 9923 | 33.18 | 8.4 |
| qwen3.8-27b-thinking | Hard | 2 | 1 | format | - | - | 16384 | 52.85 | - |
| qwen3.8-27b-thinking | Hard | 2 | 2 | format | - | - | 8464 | 24.15 | - |
| qwen3.8-27b-thinking | Hard | 2 | 3 | examples_syntax | - | - | 7637 | 21.07 | 0.6 |
| qwen3.8-27b-thinking | Hard | 2 | 4 | shacl_runtime | - | - | 7895 | 21.41 | 1.3 |
| qwen3.8-27b-thinking | Hard | 2 | 5 | format | - | - | 16384 | 55.88 | - |
| qwen3.8-27b-thinking | Hard | 2 | 6 | PASS | - | - | 8149 | 21.82 | 2.5 |
| qwen3.8-27b-thinking | Hard | 3 | 1 | format | - | - | 16384 | 55.52 | - |
| qwen3.8-27b-thinking | Hard | 3 | 2 | format | - | - | 16384 | 47.41 | - |
| qwen3.8-27b-thinking | Hard | 3 | 3 | ontology | - | - | 8639 | 23.93 | 0.0 |
| qwen3.8-27b-thinking | Hard | 3 | 4 | examples_syntax | - | - | 8256 | 23.55 | 1.0 |
| qwen3.8-27b-thinking | Hard | 3 | 5 | shacl_runtime | - | - | 7529 | 19.66 | 0.7 |
| qwen3.8-27b-thinking | Hard | 3 | 6 | shacl_runtime | - | - | 10935 | 30.15 | 0.7 |
| qwen3.8-27b-thinking | Hard | 3 | 7 | format | - | - | 9995 | 28.49 | - |
| qwen3.8-27b-thinking | Hard | 3 | 8 | PASS | - | - | 7910 | 19.75 | 2.4 |

## 3. Score with the full test battery (level 3, never sent to the LLM)

| model | difficulty | verifier level | verified at that level | level 3 passed | stage | rules not OK |
|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | Hard | 2 | True | True | - | - |
| qwen3.8-27b-thinking | Hard | 2 | True | True | - | - |
| qwen3.8-27b-thinking | Hard | 2 | True | True | - | - |
