# Experiment 2026-10-29_2259_36b_t0_0_r5

- **note**: 36b T0.0 R5
- **wall-clock seconds**: 148.1
- **started**: 2026-10-29T22:59:09+01:00
- **finished**: 2026-10-29T23:01:37+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | solved (r2) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 2/7 | 5 | 1 | 1.5 | 0/3 | 0 | 37/43 | 26910 | 4542 | 148 | 143 | 14.3 | 3.3 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 10 -> 5 (-6/+1) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x24, Given facts x6 |
| qwen3.6-36b | easy_003 | 4 -> 1 (-2/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x7, Rule 4 x1 |
| qwen3.6-36b | medium_001 | 1 -> 4 (-1/+1) -> 1 (-1/+1) -> 2 (-1/+1) -> 1 (-1/+1) | Rule 3 x6, Rule 4 x2, Turtle syntax x1 |
| qwen3.6-36b | medium_002 | 7 -> 4 (-0/+0) -> 2 (-2/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x13, Rule 4 x2, Rule 7 x2 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_001 | 8 -> 7 (-1/+0) -> 5 (-1/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x15, Rule 4 x7, Rule 7 x7 |
| qwen3.6-36b | hard_002 | 11 -> 8 (-3/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x25, Rule 7 x10, Rule 4 x5 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-2/+0) | Rule 9 x2 |
| qwen3.6-36b | hard_004 | 10 -> 2 (-3/+2) -> 2 (-1/+1) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 4 x9, Rule 3 x8, Rule 9 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 2.0 |
| qwen3.6-36b | easy_002 | 1 | 1 | 10 | - | - | 2062 | 316 | 1.6 |
| qwen3.6-36b | easy_002 | 2 | 1 | 5 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | Rule 3 @ S1 | 2819 | 278 | 1.5 |
| qwen3.6-36b | easy_002 | 3 | 1 | 5 | none | none | 3373 | 278 | 1.8 |
| qwen3.6-36b | easy_002 | 4 | 1 | 5 | none | none | 3927 | 278 | 1.5 |
| qwen3.6-36b | easy_002 | 5 | 1 | 5 | none | none | 4481 | 278 | 1.5 |
| qwen3.6-36b | easy_003 | 1 | 1 | 4 | - | - | 2048 | 232 | 1.2 |
| qwen3.6-36b | easy_003 | 2 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S2 | none | 2493 | 231 | 1.6 |
| qwen3.6-36b | easy_003 | 3 | 1 | 1 | none | none | 2807 | 231 | 1.4 |
| qwen3.6-36b | easy_003 | 4 | 1 | 1 | none | none | 3121 | 231 | 1.6 |
| qwen3.6-36b | easy_003 | 5 | 1 | 1 | none | none | 3435 | 231 | 1.2 |
| qwen3.6-36b | medium_001 | 1 | 0 | 1 | - | - | 2441 | 419 | 2.1 |
| qwen3.6-36b | medium_001 | 2 | 1 | 4 | Turtle syntax @ - | Rule 3 @ S2 | 2986 | 503 | 2.6 |
| qwen3.6-36b | medium_001 | 3 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 3716 | 503 | 3.0 |
| qwen3.6-36b | medium_001 | 4 | 1 | 2 | Rule 4 @ S4 | Rule 3 @ S2 | 4287 | 503 | 2.7 |
| qwen3.6-36b | medium_001 | 5 | 1 | 1 | Rule 3 @ S2 | Rule 4 @ S4 | 4921 | 503 | 2.7 |
| qwen3.6-36b | medium_002 | 1 | 1 | 7 | - | - | 2439 | 422 | 2.6 |
| qwen3.6-36b | medium_002 | 2 | 1 | 4 | none | none | 3217 | 421 | 2.1 |
| qwen3.6-36b | medium_002 | 3 | 1 | 2 | Rule 4 @ S5, Rule 7 @ S5 | none | 3850 | 421 | 2.2 |
| qwen3.6-36b | medium_002 | 4 | 1 | 2 | none | none | 4402 | 421 | 2.2 |
| qwen3.6-36b | medium_002 | 5 | 1 | 2 | none | none | 4954 | 421 | 2.2 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 6 | 0.1 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 2559 | 275 | 1.5 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 2963 | 97 | 1.1 |
| qwen3.6-36b | medium_004 | 4 | 0 | 1 | none | none | 3189 | 97 | 0.7 |
| qwen3.6-36b | medium_004 | 5 | 0 | 1 | none | none | 3415 | 97 | 0.7 |
| qwen3.6-36b | hard_001 | 1 | 1 | 8 | - | - | 2615 | 837 | 4.4 |
| qwen3.6-36b | hard_001 | 2 | 1 | 7 | Rule 9 @ InorganicChemistry | none | 3846 | 856 | 4.3 |
| qwen3.6-36b | hard_001 | 3 | 1 | 5 | Rule 4 @ S5 | none | 5055 | 856 | 4.6 |
| qwen3.6-36b | hard_001 | 4 | 1 | 5 | none | none | 6182 | 856 | 4.4 |
| qwen3.6-36b | hard_001 | 5 | 1 | 5 | none | none | 7309 | 856 | 4.9 |
| qwen3.6-36b | hard_002 | 1 | 1 | 11 | - | - | 2592 | 661 | 3.5 |
| qwen3.6-36b | hard_002 | 2 | 1 | 8 | Rule 9 @ InorganicChemistry, Rule 9 @ Optics, Rule 9 @ OrganicChemistry | none | 3786 | 715 | 3.7 |
| qwen3.6-36b | hard_002 | 3 | 1 | 8 | none | none | 4911 | 715 | 3.7 |
| qwen3.6-36b | hard_002 | 4 | 1 | 8 | none | none | 6036 | 715 | 3.6 |
| qwen3.6-36b | hard_002 | 5 | 1 | 8 | none | none | 7161 | 715 | 3.7 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2593 | 6781 | 33.4 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 9487 | 947 | 5.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 10 | - | - | 2577 | 699 | 3.4 |
| qwen3.6-36b | hard_004 | 2 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4, Rule 9 @ Biology | Rule 4 @ S3, Rule 4 @ S5 | 3776 | 689 | 3.5 |
| qwen3.6-36b | hard_004 | 3 | 1 | 2 | Rule 4 @ S5 | Rule 4 @ S4 | 4566 | 689 | 3.6 |
| qwen3.6-36b | hard_004 | 4 | 1 | 2 | none | none | 5356 | 689 | 3.8 |
| qwen3.6-36b | hard_004 | 5 | 1 | 2 | none | none | 6146 | 689 | 3.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 2.0 | 2.2 |
| qwen3.6-36b | easy_002 | 5 | 7.9 | 8.5 |
| qwen3.6-36b | easy_003 | 5 | 7.0 | 7.5 |
| qwen3.6-36b | medium_001 | 5 | 13.1 | 13.7 |
| qwen3.6-36b | medium_002 | 5 | 11.3 | 12.1 |
| qwen3.6-36b | medium_004 | 5 | 4.0 | 4.1 |
| qwen3.6-36b | hard_001 | 5 | 22.6 | 23.5 |
| qwen3.6-36b | hard_002 | 5 | 18.2 | 19.0 |
| qwen3.6-36b | hard_003 | 2 | 38.5 | 38.9 |
| qwen3.6-36b | hard_004 | 5 | 17.8 | 18.6 |
