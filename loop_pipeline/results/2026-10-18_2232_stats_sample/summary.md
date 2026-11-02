# Experiment 2026-10-18_2232_stats_sample

- **started**: 2026-10-18T22:32:39+02:00
- **finished**: 2026-10-18T22:36:03+02:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'medium_001', 'medium_004', 'hard_001', 'hard_002']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | medium_001 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) |
|---|---|---|---|---|---|---|
| qwen3.5-122b | failed (r3) | failed (r3) | solved (r1) | UNSOLVABLE ok (r2) | failed (r3) | failed (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | seconds | avg response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b | 1/3 | 2 | 1 | 1.0 | 1/3 | 0 | 6/15 | 23650 | 6044 | 204 | 13.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b | easy_001 | 1 -> 2 (-1/+1) -> 2 (-0/+0) | Rule 3 x4, Turtle syntax x1 |
| qwen3.5-122b | easy_002 | 1 -> 4 (-1/+2) -> 7 (-2/+2) | Rule 3 x10, Turtle syntax x1, Rule 4 x1 |
| qwen3.5-122b | medium_001 | 0 | - |
| qwen3.5-122b | medium_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.5-122b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.5-122b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b | easy_001 | 1 | 0 | 1 | - | - | 2018 | 305 | 2.9 |
| qwen3.5-122b | easy_001 | 2 | 1 | 2 | Turtle syntax @ - | Rule 3 @ S3 | 2447 | 392 | 3.6 |
| qwen3.5-122b | easy_001 | 3 | 1 | 2 | none | none | 2972 | 392 | 3.5 |
| qwen3.5-122b | easy_002 | 1 | 0 | 1 | - | - | 2024 | 546 | 4.8 |
| qwen3.5-122b | easy_002 | 2 | 1 | 4 | Turtle syntax @ - | Rule 3 @ S1, Rule 3 @ S3 | 2694 | 382 | 3.5 |
| qwen3.5-122b | easy_002 | 3 | 1 | 7 | Rule 3 @ S1, Rule 3 @ S3 | Rule 3 @ S2, Rule 4 @ S2 | 3303 | 382 | 3.4 |
| qwen3.5-122b | medium_001 | 1 | 1 | 0 | - | - | 2403 | 6601 | 55.7 |
| qwen3.5-122b | medium_004 | 1 | 0 | 1 | - | - | 2405 | 69 | 0.8 |
| qwen3.5-122b | medium_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2604 | 81 | 0.9 |
| qwen3.5-122b | hard_001 | 1 | 0 | 1 | - | - | 2577 | 8364 | 70.6 |
| qwen3.5-122b | hard_001 | 2 | 0 | 1 | none | none | 11065 | 120 | 1.8 |
| qwen3.5-122b | hard_001 | 3 | 0 | 1 | none | none | 11314 | 120 | 1.3 |
| qwen3.5-122b | hard_002 | 1 | 0 | 1 | - | - | 2554 | 5464 | 46.0 |
| qwen3.5-122b | hard_002 | 2 | 0 | 1 | none | none | 8142 | 216 | 2.4 |
| qwen3.5-122b | hard_002 | 3 | 0 | 1 | none | none | 8481 | 216 | 2.2 |

