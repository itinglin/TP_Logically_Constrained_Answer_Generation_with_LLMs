# Experiment 2026-10-28_2055_qwen3_8-27b_temp0_0

- **note**: Testing temperature 0.0
- **wall-clock seconds**: 120.1
- **started**: 2026-10-28T20:55:45+01:00
- **finished**: 2026-10-28T20:57:45+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | failed (r5) | UNSOLVABLE ok (r5) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 4/7 | 3 | 4 | 1.0 | 3/3 | 2 | 18/20 | 40428 | 4889 | 120 | 118 | 11.8 | 5.9 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x10 |
| qwen3.8-27b | easy_002 | 13 -> 4 (-9/+1) -> 4 (-0/+0) -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x12, Given facts x8, Rule 4 x1 |
| qwen3.8-27b | easy_003 | 3 -> UNSOLVABLE (-2/+0) | Rule 3 x3 |
| qwen3.8-27b | medium_001 | 0 | - |
| qwen3.8-27b | medium_002 | UNSOLVABLE | - |
| qwen3.8-27b | medium_004 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| qwen3.8-27b | hard_001 | 0 | - |
| qwen3.8-27b | hard_002 | UNSOLVABLE | - |
| qwen3.8-27b | hard_003 | 0 | - |
| qwen3.8-27b | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 272 | 1.0 |
| qwen3.8-27b | easy_001 | 2 | 1 | 2 | none | none | 2463 | 272 | 0.7 |
| qwen3.8-27b | easy_001 | 3 | 1 | 2 | none | none | 2870 | 272 | 0.7 |
| qwen3.8-27b | easy_001 | 4 | 1 | 2 | none | none | 3277 | 272 | 0.7 |
| qwen3.8-27b | easy_001 | 5 | 1 | 2 | none | none | 3684 | 272 | 0.7 |
| qwen3.8-27b | easy_002 | 1 | 1 | 13 | - | - | 2062 | 311 | 0.9 |
| qwen3.8-27b | easy_002 | 2 | 1 | 4 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | Rule 3 @ S3 | 2897 | 290 | 0.8 |
| qwen3.8-27b | easy_002 | 3 | 1 | 4 | none | none | 3418 | 290 | 0.7 |
| qwen3.8-27b | easy_002 | 4 | 0 | 1 | Rule 3 @ S1, Rule 3 @ S3 | Turtle syntax @ - | 3939 | 981 | 4.1 |
| qwen3.8-27b | easy_002 | 5 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 5045 | 210 | 0.6 |
| qwen3.8-27b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 235 | 0.7 |
| qwen3.8-27b | easy_003 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3 | none | 2467 | 935 | 3.0 |
| qwen3.8-27b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 4152 | 11.3 |
| qwen3.8-27b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2439 | 5442 | 16.6 |
| qwen3.8-27b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 867 | 2.5 |
| qwen3.8-27b | medium_004 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3434 | 79 | 0.4 |
| qwen3.8-27b | hard_001 | 1 | 1 | 0 | - | - | 2615 | 10057 | 28.1 |
| qwen3.8-27b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2592 | 5024 | 16.1 |
| qwen3.8-27b | hard_003 | 1 | 1 | 0 | - | - | 2593 | 6559 | 18.3 |
| qwen3.8-27b | hard_004 | 1 | 1 | 0 | - | - | 2577 | 3636 | 10.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 5 | 3.7 | 4.4 |
| qwen3.8-27b | easy_002 | 5 | 7.1 | 7.5 |
| qwen3.8-27b | easy_003 | 2 | 3.7 | 3.8 |
| qwen3.8-27b | medium_001 | 1 | 11.3 | 11.4 |
| qwen3.8-27b | medium_002 | 1 | 16.6 | 16.6 |
| qwen3.8-27b | medium_004 | 2 | 2.9 | 2.9 |
| qwen3.8-27b | hard_001 | 1 | 28.1 | 28.2 |
| qwen3.8-27b | hard_002 | 1 | 16.1 | 16.1 |
| qwen3.8-27b | hard_003 | 1 | 18.3 | 18.4 |
| qwen3.8-27b | hard_004 | 1 | 10.5 | 10.7 |
