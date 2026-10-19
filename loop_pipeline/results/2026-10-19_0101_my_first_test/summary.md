# Experiment 2026-10-19_0101_my_first_test

- **started**: 2026-10-19T01:01:56
- **finished**: 2026-10-19T01:07:31
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'medium_001']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | medium_001 (solv) |
|---|---|---|---|
| qwen3.5-122b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |
| llama-3.3-70b | failed (r3) | failed (r3) | failed (r3) |
| gemma4-26b | solved (r1) | UNSOLVABLE ok (r3) | solved (r3) |
| qwen3.8-27b-short | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r1) |
| ministral-3-14b | failed (r3) | failed (r3) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | completion tokens | seconds |
|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 2/2 | 2 | 1.0 | 1/1 | 0 | 24445 | 207 |
| llama-3.3-70b | 0/2 | 0 | - | 0/1 | 0 | 3002 | 73 |
| gemma4-26b | 2/2 | 1 | 2.0 | 1/1 | 0 | 4078 | 17 |
| qwen3.8-27b-short | 1/2 | 1 | 1.0 | 1/1 | 1 | 5869 | 20 |
| ministral-3-14b | 0/2 | 0 | - | 0/1 | 1 | 2522 | 15 |

## 3. Violations per round

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | easy_001 | 0 | - |
| qwen3.5-122b-thinking | easy_002 | 1 -> UNSOLVABLE | Turtle syntax x1 |
| qwen3.5-122b-thinking | medium_001 | 0 | - |
| llama-3.3-70b | easy_001 | 2 -> 3 -> 2 | Rule 3 x4, Rule 4 x2, Given facts x1 |
| llama-3.3-70b | easy_002 | 5 -> 2 -> 5 | Rule 3 x10, Given facts x2 |
| llama-3.3-70b | medium_001 | 10 -> 2 -> 2 | Rule 3 x8, Given facts x2, Rule 4 x2 |
| gemma4-26b | easy_001 | 0 | - |
| gemma4-26b | easy_002 | 5 -> 1 -> UNSOLVABLE | Rule 3 x5, Turtle syntax x1 |
| gemma4-26b | medium_001 | 1 -> 1 -> 0 | Turtle syntax x2 |
| qwen3.8-27b-short | easy_001 | 0 | - |
| qwen3.8-27b-short | easy_002 | 1 -> UNSOLVABLE | Turtle syntax x1 |
| qwen3.8-27b-short | medium_001 | UNSOLVABLE | - |
| ministral-3-14b | easy_001 | 2 -> 2 -> 2 | Rule 3 x4, Rule 4 x2 |
| ministral-3-14b | easy_002 | 4 -> 5 -> 5 | Rule 3 x12, Rule 4 x2 |
| ministral-3-14b | medium_001 | 5 -> UNSOLVABLE | Rule 3 x4, Given facts x1 |

