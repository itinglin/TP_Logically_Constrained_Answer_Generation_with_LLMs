# Experiment 2026-10-28_2034_qwen3_6-36b_temp0_5

- **note**: Testing temperature 0.5
- **wall-clock seconds**: 174.8
- **started**: 2026-10-28T20:34:00+01:00
- **finished**: 2026-10-28T20:36:55+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | solved (r1) | failed (r5) | failed (r5) | solved (r2) | failed (r5) | UNSOLVABLE ok (r1) | failed (r5) | failed (r5) | solved (r2) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 4/7 | 3 | 1 | 1.8 | 1/3 | 0 | 33/33 | 31755 | 5008 | 175 | 170 | 17.0 | 5.2 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 10 -> 5 (-6/+1) -> 5 (-0/+0) -> 5 (-0/+0) -> 5 (-0/+0) | Rule 3 x24, Given facts x6 |
| qwen3.6-36b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x5 |
| qwen3.6-36b | medium_001 | 8 -> 0 (-8/+0) | Given facts x8 |
| qwen3.6-36b | medium_002 | 7 -> 2 (-2/+0) -> 1 (-1/+1) -> 2 (-1/+1) -> 2 (-0/+0) | Rule 3 x11, Rule 4 x2, Rule 7 x1 |
| qwen3.6-36b | medium_004 | UNSOLVABLE | - |
| qwen3.6-36b | hard_001 | 5 -> 6 (-3/+2) -> 8 (-2/+2) -> 3 (-1/+0) -> 5 (-1/+2) | Rule 3 x15, Rule 7 x6, Rule 4 x5 |
| qwen3.6-36b | hard_002 | 11 -> 8 (-3/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x25, Rule 7 x10, Rule 4 x5 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-2/+0) | Rule 9 x2 |
| qwen3.6-36b | hard_004 | 22 -> 0 (-9/+0) | Rule 3 x15, Rule 2 x4, Rule 4 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.5 |
| qwen3.6-36b | easy_002 | 1 | 1 | 10 | - | - | 2062 | 316 | 1.7 |
| qwen3.6-36b | easy_002 | 2 | 1 | 5 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | Rule 3 @ S1 | 2819 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 3 | 1 | 5 | none | none | 3381 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 4 | 1 | 5 | none | none | 3943 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 5 | 1 | 5 | none | none | 4505 | 286 | 1.7 |
| qwen3.6-36b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 232 | 1.3 |
| qwen3.6-36b | easy_003 | 2 | 1 | 1 | none | none | 2362 | 231 | 1.2 |
| qwen3.6-36b | easy_003 | 3 | 1 | 1 | none | none | 2676 | 231 | 1.6 |
| qwen3.6-36b | easy_003 | 4 | 1 | 1 | none | none | 2990 | 231 | 1.4 |
| qwen3.6-36b | easy_003 | 5 | 1 | 1 | none | none | 3304 | 231 | 1.3 |
| qwen3.6-36b | medium_001 | 1 | 1 | 8 | - | - | 2441 | 4201 | 21.9 |
| qwen3.6-36b | medium_001 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 6918 | 1605 | 8.6 |
| qwen3.6-36b | medium_002 | 1 | 1 | 7 | - | - | 2439 | 422 | 2.2 |
| qwen3.6-36b | medium_002 | 2 | 1 | 2 | Rule 4 @ S5, Rule 7 @ S5 | none | 3217 | 421 | 2.3 |
| qwen3.6-36b | medium_002 | 3 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S1 | 3769 | 421 | 2.3 |
| qwen3.6-36b | medium_002 | 4 | 1 | 2 | Rule 4 @ S1 | Rule 3 @ S3 | 4258 | 421 | 2.4 |
| qwen3.6-36b | medium_002 | 5 | 1 | 2 | none | none | 4810 | 421 | 2.4 |
| qwen3.6-36b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2443 | 700 | 3.7 |
| qwen3.6-36b | hard_001 | 1 | 1 | 5 | - | - | 2615 | 837 | 4.5 |
| qwen3.6-36b | hard_001 | 2 | 1 | 6 | Rule 4 @ S2, Rule 7 @ S2, Rule 9 @ InorganicChemistry | Rule 3 @ S5, Rule 7 @ S1 | 3692 | 856 | 4.5 |
| qwen3.6-36b | hard_001 | 3 | 1 | 8 | Rule 3 @ S5, Rule 4 @ S5 | Rule 3 @ S2, Rule 4 @ S2 | 4862 | 856 | 4.7 |
| qwen3.6-36b | hard_001 | 4 | 1 | 3 | Rule 4 @ S2 | none | 6131 | 856 | 4.6 |
| qwen3.6-36b | hard_001 | 5 | 1 | 5 | Rule 7 @ S1 | Rule 3 @ S3, Rule 4 @ S3 | 7167 | 856 | 4.7 |
| qwen3.6-36b | hard_002 | 1 | 1 | 11 | - | - | 2592 | 661 | 3.5 |
| qwen3.6-36b | hard_002 | 2 | 1 | 8 | Rule 9 @ InorganicChemistry, Rule 9 @ Optics, Rule 9 @ OrganicChemistry | none | 3784 | 715 | 3.8 |
| qwen3.6-36b | hard_002 | 3 | 1 | 8 | none | none | 4907 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 4 | 1 | 8 | none | none | 6030 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 5 | 1 | 8 | none | none | 7153 | 715 | 3.9 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2593 | 5896 | 30.7 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 8602 | 936 | 5.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 22 | - | - | 2577 | 4846 | 25.2 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Rule 2 @ B1, Rule 2 @ B4, Rule 2 @ B6, Rule 2 @ B8 (+5 more) | none | 8364 | 815 | 4.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1.5 | 1.8 |
| qwen3.6-36b | easy_002 | 5 | 8.3 | 8.9 |
| qwen3.6-36b | easy_003 | 5 | 6.8 | 7.3 |
| qwen3.6-36b | medium_001 | 2 | 30.5 | 30.8 |
| qwen3.6-36b | medium_002 | 5 | 11.6 | 12.3 |
| qwen3.6-36b | medium_004 | 1 | 3.7 | 3.7 |
| qwen3.6-36b | hard_001 | 5 | 23.1 | 23.9 |
| qwen3.6-36b | hard_002 | 5 | 19.1 | 19.9 |
| qwen3.6-36b | hard_003 | 2 | 35.8 | 36.2 |
| qwen3.6-36b | hard_004 | 2 | 29.7 | 30.1 |
