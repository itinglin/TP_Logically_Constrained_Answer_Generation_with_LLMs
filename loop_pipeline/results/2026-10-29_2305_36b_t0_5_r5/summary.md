# Experiment 2026-10-29_2305_36b_t0_5_r5

- **note**: 36b T0.5 R5
- **wall-clock seconds**: 282.8
- **started**: 2026-10-29T23:05:12+01:00
- **finished**: 2026-10-29T23:09:54+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r5) | failed (r5) | solved (r1) | solved (r2) | failed (r5) | failed (r5) | failed (r5) | UNSOLVABLE wrong (r2) | solved (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 4/7 | 3 | 2 | 1.8 | 0/3 | 1 | 29/34 | 52027 | 5761 | 283 | 279 | 27.9 | 8.2 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 10 -> 5 (-6/+1) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) | Rule 3 x18, Given facts x6 |
| qwen3.6-36b | easy_003 | 3 -> 1 (-1/+0) -> 1 (-0/+0) -> 4 (-1/+2) -> 1 (-2/+1) | Rule 3 x9, Rule 4 x1 |
| qwen3.6-36b | medium_001 | 0 | - |
| qwen3.6-36b | medium_002 | 5 -> 0 (-5/+0) | Given facts x5 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 3 -> 6 (-2/+3) -> 6 (-1/+2) -> 8 (-1/+0) -> 7 (-1/+2) | Rule 3 x15, Rule 7 x8, Rule 4 x7 |
| qwen3.6-36b | hard_002 | 12 -> 8 (-4/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x25, Rule 7 x10, Rule 4 x5 |
| qwen3.6-36b | hard_003 | 18 -> UNSOLVABLE (-15/+0) | Given facts x8, Rule 3 x6, Rule 9 x4 |
| qwen3.6-36b | hard_004 | 4 -> 16 (-1/+4) -> 0 (-5/+0) | Rule 3 x15, Rule 2 x3, Rule 4 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.6 |
| qwen3.6-36b | easy_002 | 1 | 1 | 10 | - | - | 2062 | 316 | 1.8 |
| qwen3.6-36b | easy_002 | 2 | 1 | 5 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | Rule 3 @ S1 | 2819 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 3 | 1 | 3 | none | none | 3381 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 4 | 1 | 3 | none | none | 3849 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 5 | 1 | 3 | none | none | 4317 | 286 | 1.7 |
| qwen3.6-36b | easy_003 | 1 | 1 | 3 | - | - | 2048 | 232 | 1.3 |
| qwen3.6-36b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3 | none | 2459 | 231 | 1.3 |
| qwen3.6-36b | easy_003 | 3 | 1 | 1 | none | none | 2773 | 231 | 1.3 |
| qwen3.6-36b | easy_003 | 4 | 1 | 4 | Rule 3 @ S2 | Rule 3 @ S3, Rule 4 @ S3 | 3087 | 231 | 1.4 |
| qwen3.6-36b | easy_003 | 5 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S3 | Rule 3 @ S2 | 3530 | 231 | 1.3 |
| qwen3.6-36b | medium_001 | 1 | 1 | 0 | - | - | 2441 | 4855 | 25.2 |
| qwen3.6-36b | medium_002 | 1 | 1 | 5 | - | - | 2439 | 4914 | 25.6 |
| qwen3.6-36b | medium_002 | 2 | 1 | 0 | Given facts @ B2, Given facts @ B3, Given facts @ B5, Given facts @ B6 (+1 more) | none | 7533 | 2538 | 13.6 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 6 | 0.1 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2559 | 197 | 1.2 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 2879 | 6 | 0.1 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 2995 | 6 | 0.1 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 3111 | 6 | 0.1 |
| qwen3.6-36b | hard_001 | 1 | 1 | 3 | - | - | 2615 | 894 | 4.8 |
| qwen3.6-36b | hard_001 | 2 | 1 | 6 | Rule 4 @ S5, Rule 7 @ S5 | Rule 3 @ S2, Rule 4 @ S2, Rule 7 @ S1 | 3675 | 881 | 4.7 |
| qwen3.6-36b | hard_001 | 3 | 1 | 6 | Rule 7 @ S1 | Rule 4 @ S5, Rule 7 @ S5 | 4870 | 881 | 4.8 |
| qwen3.6-36b | hard_001 | 4 | 1 | 8 | Rule 7 @ S5 | none | 6049 | 881 | 4.8 |
| qwen3.6-36b | hard_001 | 5 | 1 | 7 | Rule 4 @ S5 | Rule 7 @ S1, Rule 7 @ Series1 | 7327 | 881 | 4.8 |
| qwen3.6-36b | hard_002 | 1 | 1 | 12 | - | - | 2592 | 654 | 3.5 |
| qwen3.6-36b | hard_002 | 2 | 1 | 8 | Given facts @ B4, Rule 9 @ InorganicChemistry, Rule 9 @ Optics, Rule 9 @ OrganicChemistry | none | 3809 | 722 | 3.9 |
| qwen3.6-36b | hard_002 | 3 | 1 | 8 | none | none | 4941 | 722 | 4.0 |
| qwen3.6-36b | hard_002 | 4 | 1 | 8 | none | none | 6073 | 722 | 4.0 |
| qwen3.6-36b | hard_002 | 5 | 1 | 8 | none | none | 7205 | 722 | 4.0 |
| qwen3.6-36b | hard_003 | 1 | 1 | 18 | - | - | 2593 | 6650 | 34.8 |
| qwen3.6-36b | hard_003 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B5 (+11 more) | none | 9987 | 7447 | 40.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 4 | - | - | 2577 | 1961 | 10.3 |
| qwen3.6-36b | hard_004 | 2 | 1 | 16 | Rule 4 @ S5 | Rule 2 @ B1, Rule 2 @ B4, Rule 2 @ B6, Rule 4 @ S1 | 4750 | 10520 | 55.7 |
| qwen3.6-36b | hard_004 | 3 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B4, Rule 2 @ B6, Rule 3 @ S1 (+1 more) | none | 16015 | 2093 | 11.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1.6 | 1.8 |
| qwen3.6-36b | easy_002 | 5 | 8.4 | 9.0 |
| qwen3.6-36b | easy_003 | 5 | 6.6 | 7.1 |
| qwen3.6-36b | medium_001 | 1 | 25.2 | 25.4 |
| qwen3.6-36b | medium_002 | 2 | 39.2 | 39.5 |
| qwen3.6-36b | medium_004 | 5 | 1.7 | 1.7 |
| qwen3.6-36b | hard_001 | 5 | 23.8 | 24.7 |
| qwen3.6-36b | hard_002 | 5 | 19.4 | 20.2 |
| qwen3.6-36b | hard_003 | 2 | 74.8 | 75.0 |
| qwen3.6-36b | hard_004 | 3 | 77.9 | 78.4 |
