# Shape generation 2026-12-09_2339_owl_free_1209

- **started**: 2026-12-09T23:39:36
- **finished**: 2026-12-10T00:27:37
- **gate**: self
- **naming**: free
- **fact_rules**: False
- **max_rounds**: 15
- **temperature**: 0.2
- **gate_seeds**: 2

## 1. Outcome (rounds used)

| model | Hard |
|---|---|
| maki-chat | verified (r7) |
| qwen3.8-27b | not_verified (r15) |
| qwen3.8-27b-short | not_verified (r15) |
| qwen3.8-27b-thinking | verified (r11) |

## 2. Per round: where the gate stopped and which rules were not OK

| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | Hard | 1 | 1 | owl2shacl | - | - | 5067 | 69.66 | None |
| maki-chat | Hard | 1 | 2 | rule_coverage | - | - | 5163 | 67.88 | None |
| maki-chat | Hard | 1 | 3 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 6355 | 75.58 | None |
| maki-chat | Hard | 1 | 4 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5474 | 77.52 | None |
| maki-chat | Hard | 1 | 5 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5928 | 65.78 | None |
| maki-chat | Hard | 1 | 6 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5928 | 40.82 | None |
| maki-chat | Hard | 1 | 7 | PASS | - | - | 6815 | 62.71 | None |
| qwen3.8-27b | Hard | 1 | 1 | owl2shacl | - | - | 5919 | 45.68 | None |
| qwen3.8-27b | Hard | 1 | 2 | rule_coverage | - | - | 5812 | 45.42 | None |
| qwen3.8-27b | Hard | 1 | 3 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 6051 | 50.6 | None |
| qwen3.8-27b | Hard | 1 | 4 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5820 | 50.7 | None |
| qwen3.8-27b | Hard | 1 | 5 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5927 | 52.02 | None |
| qwen3.8-27b | Hard | 1 | 6 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5927 | 39.21 | None |
| qwen3.8-27b | Hard | 1 | 7 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5605 | 45.43 | None |
| qwen3.8-27b | Hard | 1 | 8 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5605 | 50.11 | None |
| qwen3.8-27b | Hard | 1 | 9 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5605 | 42.67 | None |
| qwen3.8-27b | Hard | 1 | 10 | self_tests | R9 | - | 5927 | 49.98 | None |
| qwen3.8-27b | Hard | 1 | 11 | self_tests | R9 | - | 5818 | 51.12 | None |
| qwen3.8-27b | Hard | 1 | 12 | self_tests | R9 | - | 5770 | 43.45 | None |
| qwen3.8-27b | Hard | 1 | 13 | self_tests | R9 | - | 5770 | 38.95 | None |
| qwen3.8-27b | Hard | 1 | 14 | self_tests | R9 | - | 5770 | 47.28 | None |
| qwen3.8-27b | Hard | 1 | 15 | self_tests | R9 | - | 5770 | 41.93 | None |
| qwen3.8-27b-short | Hard | 1 | 1 | shacl_syntax | - | - | 5914 | 53.93 | None |
| qwen3.8-27b-short | Hard | 1 | 2 | shacl_syntax | - | - | 5866 | 44.58 | None |
| qwen3.8-27b-short | Hard | 1 | 3 | shacl_syntax | - | - | 5866 | 50.66 | None |
| qwen3.8-27b-short | Hard | 1 | 4 | shacl_syntax | - | - | 5866 | 53.43 | None |
| qwen3.8-27b-short | Hard | 1 | 5 | shacl_syntax | - | - | 5742 | 36.1 | None |
| qwen3.8-27b-short | Hard | 1 | 6 | shacl_syntax | - | - | 5742 | 39.01 | None |
| qwen3.8-27b-short | Hard | 1 | 7 | shacl_syntax | - | - | 5742 | 53.81 | None |
| qwen3.8-27b-short | Hard | 1 | 8 | shacl_syntax | - | - | 5742 | 42.81 | None |
| qwen3.8-27b-short | Hard | 1 | 9 | shacl_syntax | - | - | 5742 | 47.01 | None |
| qwen3.8-27b-short | Hard | 1 | 10 | shacl_syntax | - | - | 5519 | 51.36 | None |
| qwen3.8-27b-short | Hard | 1 | 11 | shacl_syntax | - | - | 5519 | 41.58 | None |
| qwen3.8-27b-short | Hard | 1 | 12 | shacl_syntax | - | - | 5519 | 50.99 | None |
| qwen3.8-27b-short | Hard | 1 | 13 | shacl_syntax | - | - | 5519 | 42.32 | None |
| qwen3.8-27b-short | Hard | 1 | 14 | shacl_syntax | - | - | 5519 | 46.98 | None |
| qwen3.8-27b-short | Hard | 1 | 15 | shacl_syntax | - | - | 5519 | 48.7 | None |
| qwen3.8-27b-thinking | Hard | 1 | 1 | format | - | - | 16384 | 177.18 | - |
| qwen3.8-27b-thinking | Hard | 1 | 2 | format | - | - | 16384 | 170.4 | - |
| qwen3.8-27b-thinking | Hard | 1 | 3 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 9886 | 86.99 | None |
| qwen3.8-27b-thinking | Hard | 1 | 4 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 11486 | 111.36 | None |
| qwen3.8-27b-thinking | Hard | 1 | 5 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 6405 | 49.08 | None |
| qwen3.8-27b-thinking | Hard | 1 | 6 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 9534 | 104.37 | None |
| qwen3.8-27b-thinking | Hard | 1 | 7 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 4827 | 41.03 | None |
| qwen3.8-27b-thinking | Hard | 1 | 8 | rule_coverage | - | - | 12344 | 127.65 | None |
| qwen3.8-27b-thinking | Hard | 1 | 9 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 5456 | 37.5 | None |
| qwen3.8-27b-thinking | Hard | 1 | 10 | self_tests | R1, R2, R3, R4, R5, R6, R7, R9 | - | 6030 | 31.01 | None |
| qwen3.8-27b-thinking | Hard | 1 | 11 | PASS | - | - | 6185 | 63.31 | None |
