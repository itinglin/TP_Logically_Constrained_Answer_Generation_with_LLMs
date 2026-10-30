# Experiment 2026-10-30_1443_minicpm5-2b_temp0_5

- **note**: Temperature sensitivity: minicpm5-2b temp 0.5
- **wall-clock seconds**: 120.6
- **started**: 2026-10-30T14:43:30+01:00
- **finished**: 2026-10-30T14:45:30+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | solved (r2) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | 1/7 | 6 | 0 | 2.0 | 3/3 | 6 | 11/11 | 36348 | 5634 | 120 | 118 | 11.8 | 10.7 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| minicpm5-2b | easy_001 | UNSOLVABLE | - |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | 2 -> 0 (-2/+0) | Rule 3 x1, Rule 4 x1 |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | UNSOLVABLE | - |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | UNSOLVABLE | - |
| minicpm5-2b | hard_004 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | easy_001 | 1 | 1 | UNSOLVABLE | - | - | 2001 | 1939 | 6.6 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 878 | 2.8 |
| minicpm5-2b | easy_003 | 1 | 1 | 2 | - | - | 1993 | 1641 | 5.3 |
| minicpm5-2b | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 2392 | 1261 | 4.1 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 2859 | 9.8 |
| minicpm5-2b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2378 | 1447 | 4.6 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 738 | 2.4 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 5951 | 19.5 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 7190 | 23.1 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 5791 | 18.6 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2509 | 6653 | 21.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| minicpm5-2b | easy_001 | 1 | 6.6 | 7.5 |
| minicpm5-2b | easy_002 | 1 | 2.8 | 2.8 |
| minicpm5-2b | easy_003 | 2 | 9.4 | 10.3 |
| minicpm5-2b | medium_001 | 1 | 9.8 | 9.8 |
| minicpm5-2b | medium_002 | 1 | 4.6 | 4.6 |
| minicpm5-2b | medium_004 | 1 | 2.4 | 2.5 |
| minicpm5-2b | hard_001 | 1 | 19.5 | 19.5 |
| minicpm5-2b | hard_002 | 1 | 23.1 | 23.1 |
| minicpm5-2b | hard_003 | 1 | 18.6 | 18.6 |
| minicpm5-2b | hard_004 | 1 | 21.3 | 21.3 |
