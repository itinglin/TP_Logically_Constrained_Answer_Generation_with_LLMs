# Shape generation 2026-11-29_2234_ozlem_new_models

- **started**: 2026-11-29T22:34:49
- **finished**: 2026-11-29T22:54:02
- **naming**: fixed
- **fact_rules**: False
- **max_rounds**: 8
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| qwen3.8-27b | verified (r4) |
| qwen3.8-27b-short | verified (r3) |
| qwen3.6-36b-thinking | not_verified (r8) |
| gemma4-12b | not_verified (r8) |
| minimax-m2.7 | error (r1) |
| ministral-3-14b | not_verified (r8) |
| minicpm5-2b | not_verified (r8) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | Hard | 1 | sparql_syntax | - | - | 2846 | 8.9 | 0.4 |
| qwen3.8-27b | Hard | 2 | behaviour | R4, R5, R6, R7, R9 | 46/67 | 2626 | 6.7 | 8.5 |
| qwen3.8-27b | Hard | 3 | behaviour | R7 | 68/70 | 2471 | 6.42 | 15.2 |
| qwen3.8-27b | Hard | 4 | PASS | - | 68/68 | 2466 | 6.08 | 13.1 |
| qwen3.8-27b-short | Hard | 1 | sparql_syntax | - | - | 2025 | 5.5 | 0.1 |
| qwen3.8-27b-short | Hard | 2 | behaviour | R4, R5, R6, R7, R9 | 46/67 | 2103 | 4.98 | 12.7 |
| qwen3.8-27b-short | Hard | 3 | PASS | - | 70/70 | 2497 | 6.44 | 12.3 |
| qwen3.6-36b-thinking | Hard | 1 | sparql_syntax | - | - | 15965 | 86.32 | 0.2 |
| qwen3.6-36b-thinking | Hard | 2 | sparql_syntax | - | - | 9152 | 48.67 | 0.2 |
| qwen3.6-36b-thinking | Hard | 3 | behaviour | R3, R4, R5, R6, R7, R9 | 32/70 | 3877 | 20.5 | 8.0 |
| qwen3.6-36b-thinking | Hard | 4 | behaviour | R3, R4, R5, R6, R7, R9 | 42/68 | 12125 | 64.28 | 9.7 |
| qwen3.6-36b-thinking | Hard | 5 | shacl_runtime | - | - | 11906 | 63.31 | 7.0 |
| qwen3.6-36b-thinking | Hard | 6 | sparql_syntax | - | - | 10903 | 57.69 | 0.1 |
| qwen3.6-36b-thinking | Hard | 7 | sparql_syntax | - | - | 10734 | 56.91 | 0.1 |
| qwen3.6-36b-thinking | Hard | 8 | behaviour | R5, R6, R9 | 59/69 | 6224 | 32.83 | 20.1 |
| gemma4-12b | Hard | 1 | ontology | - | - | 1863 | 18.75 | 0.1 |
| gemma4-12b | Hard | 2 | sparql_syntax | - | - | 1798 | 18.83 | 0.1 |
| gemma4-12b | Hard | 3 | sparql_syntax | - | - | 1868 | 19.66 | 0.1 |
| gemma4-12b | Hard | 4 | sparql_syntax | - | - | 1868 | 19.44 | 0.1 |
| gemma4-12b | Hard | 5 | sparql_syntax | - | - | 1868 | 19.43 | 0.1 |
| gemma4-12b | Hard | 6 | sparql_syntax | - | - | 1868 | 19.31 | 0.1 |
| gemma4-12b | Hard | 7 | sparql_syntax | - | - | 1868 | 19.33 | 0.1 |
| gemma4-12b | Hard | 8 | sparql_syntax | - | - | 1868 | 19.32 | 0.1 |
| minimax-m2.7 | Hard | 1 | PermissionDeniedError: Error code: 403 - {'error': {'message': "key not allowed to access model. This key can only access models=['self-hosted']. Tried to access minimax-m2.7", 'type': 'key_model_access_denied', 'param': 'model', 'code': '403'}} | - | - | - | - | - |
| ministral-3-14b | Hard | 1 | shacl_syntax | - | - | 2244 | 12.56 | 0.0 |
| ministral-3-14b | Hard | 2 | ontology | - | - | 2416 | 13.63 | 0.0 |
| ministral-3-14b | Hard | 3 | ontology | - | - | 2261 | 12.81 | 0.1 |
| ministral-3-14b | Hard | 4 | shacl_syntax | - | - | 2241 | 12.67 | 0.0 |
| ministral-3-14b | Hard | 5 | meta_shacl | - | - | 2263 | 12.79 | 0.7 |
| ministral-3-14b | Hard | 6 | shacl_syntax | - | - | 2669 | 15.13 | 0.0 |
| ministral-3-14b | Hard | 7 | ontology | - | - | 2858 | 16.31 | 0.1 |
| ministral-3-14b | Hard | 8 | ontology | - | - | 2617 | 14.89 | 0.1 |
| minicpm5-2b | Hard | 1 | format | - | - | 16384 | 53.44 | - |
| minicpm5-2b | Hard | 2 | format | - | - | 16384 | 53.33 | - |
| minicpm5-2b | Hard | 3 | format | - | - | 16384 | 53.27 | - |
| minicpm5-2b | Hard | 4 | ontology_syntax | - | - | 10074 | 34.95 | 0.1 |
| minicpm5-2b | Hard | 5 | ontology_syntax | - | - | 5465 | 17.54 | 0.0 |
| minicpm5-2b | Hard | 6 | ontology_syntax | - | - | 6065 | 19.5 | 0.1 |
| minicpm5-2b | Hard | 7 | ontology_syntax | - | - | 4592 | 14.72 | 0.0 |
| minicpm5-2b | Hard | 8 | format | - | - | 16384 | 54.03 | - |