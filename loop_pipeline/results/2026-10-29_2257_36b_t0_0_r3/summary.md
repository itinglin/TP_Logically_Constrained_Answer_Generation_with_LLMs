# Experiment 2026-10-29_2257_36b_t0_0_r3

- **note**: 36b T0.0 R3
- **wall-clock seconds**: 115.2
- **started**: 2026-10-29T22:57:14+01:00
- **finished**: 2026-10-29T22:59:09+01:00
- **max_rounds**: 3
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | solved (r2) | failed (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 2/7 | 5 | 1 | 1.5 | 0/3 | 0 | 23/27 | 19346 | 4047 | 115 | 112 | 11.2 | 4.1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 10 -> 5 (-6/+1) -> 5 (-0/+0) | Rule 3 x14, Given facts x6 |
| qwen3.6-36b | easy_003 | 4 -> 4 (-2/+1) -> 4 (-0/+0) | Rule 3 x9, Rule 4 x3 |
| qwen3.6-36b | medium_001 | 1 -> 4 (-1/+1) -> 1 (-1/+1) | Rule 3 x4, Turtle syntax x1, Rule 4 x1 |
| qwen3.6-36b | medium_002 | 7 -> 4 (-2/+0) -> 2 (-0/+0) | Rule 3 x11, Rule 4 x1, Rule 7 x1 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_001 | 8 -> 3 (-5/+0) -> 3 (-0/+0) | Rule 3 x9, Rule 4 x2, Rule 7 x2 |
| qwen3.6-36b | hard_002 | 11 -> 6 (-4/+3) -> 8 (-3/+1) | Rule 3 x13, Rule 7 x5, Rule 4 x4 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-2/+0) | Rule 9 x2 |
| qwen3.6-36b | hard_004 | 10 -> 1 (-2/+0) -> 1 (-0/+0) | Rule 3 x8, Rule 4 x3, Rule 9 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 2.0 |
| qwen3.6-36b | easy_002 | 1 | 1 | 10 | - | - | 2062 | 316 | 1.6 |
| qwen3.6-36b | easy_002 | 2 | 1 | 5 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | Rule 3 @ S1 | 2819 | 286 | 1.8 |
| qwen3.6-36b | easy_002 | 3 | 1 | 5 | none | none | 3381 | 286 | 3.4 |
| qwen3.6-36b | easy_003 | 1 | 1 | 4 | - | - | 2048 | 232 | 2.3 |
| qwen3.6-36b | easy_003 | 2 | 1 | 4 | Rule 3 @ S2, Rule 4 @ S2 | Rule 4 @ S3 | 2493 | 231 | 1.6 |
| qwen3.6-36b | easy_003 | 3 | 1 | 4 | none | none | 2936 | 231 | 1.3 |
| qwen3.6-36b | medium_001 | 1 | 0 | 1 | - | - | 2441 | 419 | 2.2 |
| qwen3.6-36b | medium_001 | 2 | 1 | 4 | Turtle syntax @ - | Rule 3 @ S2 | 2986 | 503 | 3.2 |
| qwen3.6-36b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 3716 | 503 | 3.9 |
| qwen3.6-36b | medium_002 | 1 | 1 | 7 | - | - | 2439 | 422 | 2.3 |
| qwen3.6-36b | medium_002 | 2 | 1 | 4 | Rule 4 @ S5, Rule 7 @ S5 | none | 3217 | 421 | 3.0 |
| qwen3.6-36b | medium_002 | 3 | 1 | 2 | none | none | 3865 | 421 | 4.0 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 6 | 0.5 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2559 | 275 | 1.5 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 2963 | 97 | 1.1 |
| qwen3.6-36b | hard_001 | 1 | 1 | 8 | - | - | 2615 | 837 | 4.3 |
| qwen3.6-36b | hard_001 | 2 | 1 | 3 | Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S2 (+1 more) | none | 3846 | 856 | 4.5 |
| qwen3.6-36b | hard_001 | 3 | 1 | 3 | none | none | 4891 | 856 | 5.0 |
| qwen3.6-36b | hard_002 | 1 | 1 | 11 | - | - | 2592 | 661 | 3.5 |
| qwen3.6-36b | hard_002 | 2 | 1 | 6 | Rule 7 @ S5, Rule 9 @ InorganicChemistry, Rule 9 @ Optics, Rule 9 @ OrganicChemistry | Rule 3 @ S3, Rule 4 @ S3, Rule 7 @ S3 | 3786 | 715 | 3.7 |
| qwen3.6-36b | hard_002 | 3 | 1 | 8 | Rule 3 @ S3, Rule 4 @ S3, Rule 7 @ S3 | Rule 7 @ S5 | 4801 | 715 | 5.0 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2593 | 6781 | 33.5 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 9487 | 947 | 5.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 10 | - | - | 2577 | 699 | 4.1 |
| qwen3.6-36b | hard_004 | 2 | 1 | 1 | Rule 3 @ S4, Rule 9 @ Biology | none | 3776 | 689 | 3.9 |
| qwen3.6-36b | hard_004 | 3 | 1 | 1 | none | none | 4533 | 689 | 3.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 2.0 | 2.3 |
| qwen3.6-36b | easy_002 | 3 | 6.8 | 7.2 |
| qwen3.6-36b | easy_003 | 3 | 5.1 | 5.5 |
| qwen3.6-36b | medium_001 | 3 | 9.3 | 9.6 |
| qwen3.6-36b | medium_002 | 3 | 9.3 | 9.7 |
| qwen3.6-36b | medium_004 | 3 | 3.1 | 3.1 |
| qwen3.6-36b | hard_001 | 3 | 13.7 | 14.2 |
| qwen3.6-36b | hard_002 | 3 | 12.2 | 12.7 |
| qwen3.6-36b | hard_003 | 2 | 38.6 | 38.9 |
| qwen3.6-36b | hard_004 | 3 | 11.5 | 11.9 |
