# Experiment 2026-10-29_2303_36b_t0_5_r3

- **note**: 36b T0.5 R3
- **wall-clock seconds**: 121.9
- **started**: 2026-10-29T23:03:09+01:00
- **finished**: 2026-10-29T23:05:11+01:00
- **max_rounds**: 3
- **temperature**: 0.5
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
| qwen3.6-36b | 2/7 | 5 | 1 | 1.5 | 0/3 | 0 | 21/27 | 21881 | 4259 | 122 | 119 | 11.9 | 4.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 11 -> 1 (-6/+1) -> 1 (-0/+0) | Given facts x6, Rule 3 x6, Rule 4 x1 |
| qwen3.6-36b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x3 |
| qwen3.6-36b | medium_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | medium_002 | 7 -> 4 (-0/+0) -> 2 (-2/+0) | Rule 3 x9, Rule 4 x2, Rule 7 x2 |
| qwen3.6-36b | medium_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_001 | 7 -> 3 (-4/+2) -> 8 (-1/+2) | Rule 3 x9, Rule 4 x4, Rule 7 x4 |
| qwen3.6-36b | hard_002 | 11 -> 6 (-4/+3) -> 4 (-2/+0) | Rule 3 x10, Rule 4 x5, Rule 9 x3 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-2/+0) | Rule 9 x2 |
| qwen3.6-36b | hard_004 | 22 -> 9 (-15/+2) -> 9 (-2/+2) | Rule 3 x24, Rule 4 x8, Rule 9 x4 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2056 | 252 | 1.5 |
| qwen3.6-36b | easy_002 | 1 | 1 | 11 | - | - | 2062 | 316 | 1.8 |
| qwen3.6-36b | easy_002 | 2 | 1 | 1 | Given facts @ -, Given facts @ S1, Given facts @ S2, Given facts @ S3 (+2 more) | Rule 3 @ S2 | 2853 | 286 | 1.6 |
| qwen3.6-36b | easy_002 | 3 | 1 | 1 | none | none | 3223 | 286 | 1.6 |
| qwen3.6-36b | easy_003 | 1 | 1 | 1 | - | - | 2048 | 181 | 1.1 |
| qwen3.6-36b | easy_003 | 2 | 1 | 1 | none | none | 2311 | 180 | 1.1 |
| qwen3.6-36b | easy_003 | 3 | 1 | 1 | none | none | 2574 | 180 | 1.4 |
| qwen3.6-36b | medium_001 | 1 | 0 | 1 | - | - | 2441 | 522 | 2.8 |
| qwen3.6-36b | medium_001 | 2 | 0 | 1 | none | none | 3090 | 1430 | 7.9 |
| qwen3.6-36b | medium_001 | 3 | 0 | 1 | none | none | 4643 | 1430 | 8.1 |
| qwen3.6-36b | medium_002 | 1 | 1 | 7 | - | - | 2439 | 421 | 2.2 |
| qwen3.6-36b | medium_002 | 2 | 1 | 4 | none | none | 3217 | 421 | 2.3 |
| qwen3.6-36b | medium_002 | 3 | 1 | 2 | Rule 4 @ S5, Rule 7 @ S5 | none | 3850 | 421 | 2.3 |
| qwen3.6-36b | medium_004 | 1 | 0 | 1 | - | - | 2443 | 1201 | 6.3 |
| qwen3.6-36b | medium_004 | 2 | 0 | 1 | none | none | 3769 | 113 | 0.8 |
| qwen3.6-36b | medium_004 | 3 | 0 | 1 | none | none | 4012 | 92 | 0.6 |
| qwen3.6-36b | hard_001 | 1 | 1 | 7 | - | - | 2615 | 837 | 4.4 |
| qwen3.6-36b | hard_001 | 2 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S2, Rule 7 @ S2, Rule 9 @ InorganicChemistry | Rule 4 @ S5, Rule 7 @ S5 | 3810 | 856 | 4.5 |
| qwen3.6-36b | hard_001 | 3 | 1 | 8 | Rule 7 @ S5 | Rule 3 @ S2, Rule 4 @ S2 | 4830 | 856 | 4.7 |
| qwen3.6-36b | hard_002 | 1 | 1 | 11 | - | - | 2592 | 661 | 3.5 |
| qwen3.6-36b | hard_002 | 2 | 1 | 6 | Rule 7 @ S5, Rule 9 @ InorganicChemistry, Rule 9 @ Optics, Rule 9 @ OrganicChemistry | Rule 3 @ S3, Rule 4 @ S3, Rule 7 @ S3 | 3786 | 715 | 3.9 |
| qwen3.6-36b | hard_002 | 3 | 1 | 4 | Rule 3 @ S3, Rule 7 @ S3 | none | 4802 | 715 | 3.9 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2593 | 6461 | 33.7 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 9 @ Genetics, Rule 9 @ MolecularBiology | none | 9167 | 950 | 5.2 |
| qwen3.6-36b | hard_004 | 1 | 1 | 22 | - | - | 2577 | 692 | 3.6 |
| qwen3.6-36b | hard_004 | 2 | 1 | 9 | Rule 1 @ BookSize:Large, Rule 1 @ BookSize:Normal, Rule 2 @ BookSize:Large, Rule 2 @ BookSize:Normal (+11 more) | Rule 3 @ S5, Rule 4 @ S5 | 4071 | 703 | 3.8 |
| qwen3.6-36b | hard_004 | 3 | 1 | 9 | Rule 3 @ S5, Rule 4 @ S5 | Rule 3 @ S4, Rule 4 @ S4 | 5240 | 703 | 4.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.6-36b | easy_001 | 1 | 1.5 | 1.7 |
| qwen3.6-36b | easy_002 | 3 | 5.0 | 5.3 |
| qwen3.6-36b | easy_003 | 3 | 3.6 | 3.9 |
| qwen3.6-36b | medium_001 | 3 | 18.8 | 18.8 |
| qwen3.6-36b | medium_002 | 3 | 6.9 | 7.3 |
| qwen3.6-36b | medium_004 | 3 | 7.7 | 7.7 |
| qwen3.6-36b | hard_001 | 3 | 13.6 | 14.2 |
| qwen3.6-36b | hard_002 | 3 | 11.3 | 11.7 |
| qwen3.6-36b | hard_003 | 2 | 38.9 | 39.3 |
| qwen3.6-36b | hard_004 | 3 | 11.3 | 11.9 |
