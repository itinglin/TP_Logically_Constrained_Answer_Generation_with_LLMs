# Experiment 2026-10-23_2336_batch

- **started**: 2026-10-23T23:36:44+02:00
- **finished**: 2026-10-23T23:37:33+02:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_004 (unsolv) |
|---|---|---|
| qwen3.5-122b | solved (r1) | failed (r3) |
| llama-3.3-70b | solved (r3) | failed (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b | 1/1 | 0 | 1 | 1.0 | 0/1 | 0 | 4/4 | 1288 | 3072 | 12 | 3.0 |
| llama-3.3-70b | 1/1 | 0 | 0 | 3.0 | 0/1 | 0 | 6/6 | 1428 | 2668 | 35 | 5.8 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b | easy_001 | 0 | - |
| qwen3.5-122b | easy_004 | 18 -> 4 (-11/+1) -> 4 (-0/+0) | Rule 3 x16, Given facts x9, Rule 4 x1 |
| llama-3.3-70b | easy_001 | 2 -> 1 (-1/+1) -> 0 (-1/+0) | Rule 3 x2, Rule 4 x1 |
| llama-3.3-70b | easy_004 | 7 -> 8 (-1/+2) -> 7 (-3/+2) | Rule 3 x19, Rule 4 x3 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 231 | 2.2 |
| qwen3.5-122b | easy_004 | 1 | 1 | 18 | - | - | 2069 | 347 | 3.1 |
| qwen3.5-122b | easy_004 | 2 | 1 | 4 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+7 more) | Rule 3 @ S1 | 3147 | 355 | 3.2 |
| qwen3.5-122b | easy_004 | 3 | 1 | 4 | none | none | 3729 | 355 | 3.3 |
| llama-3.3-70b | easy_001 | 1 | 1 | 2 | - | - | 1947 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 2 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S3 | 2296 | 219 | 5.4 |
| llama-3.3-70b | easy_001 | 3 | 1 | 0 | Rule 4 @ S3 | none | 2581 | 219 | 5.3 |
| llama-3.3-70b | easy_004 | 1 | 1 | 7 | - | - | 1960 | 257 | 6.2 |
| llama-3.3-70b | easy_004 | 2 | 1 | 8 | Rule 3 @ S1 | Rule 4 @ S2, Rule 4 @ S3 | 2580 | 257 | 6.3 |
| llama-3.3-70b | easy_004 | 3 | 1 | 7 | Rule 3 @ S3, Rule 4 @ S2, Rule 4 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 3217 | 257 | 6.4 |

