# Experiment 2026-10-30_1445_minicpm5-2b_temp1_0

- **note**: Temperature sensitivity: minicpm5-2b temp 1.0
- **wall-clock seconds**: 218.7
- **started**: 2026-10-30T14:45:35+01:00
- **finished**: 2026-10-30T14:49:13+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | solved (r2) | UNSOLVABLE ok (r1) | failed (r5) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | 1/7 | 6 | 0 | 2.0 | 3/3 | 5 | 9/15 | 67270 | 6984 | 218 | 216 | 21.6 | 14.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| minicpm5-2b | easy_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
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
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2001 | 1432 | 5.0 |
| minicpm5-2b | easy_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 2343 | 837 | 2.7 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 2579 | 8.1 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 1993 | 1332 | 4.2 |
| minicpm5-2b | easy_003 | 2 | 0 | 1 | none | none | 2387 | 1131 | 3.7 |
| minicpm5-2b | easy_003 | 3 | 0 | 1 | none | none | 2781 | 260 | 0.9 |
| minicpm5-2b | easy_003 | 4 | 0 | 1 | none | none | 3175 | 260 | 0.9 |
| minicpm5-2b | easy_003 | 5 | 0 | 1 | none | none | 3569 | 260 | 0.9 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 6849 | 21.7 |
| minicpm5-2b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2378 | 3070 | 9.6 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 1084 | 3.5 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 7910 | 25.2 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 14251 | 46.0 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE | - | - | 2520 | 16463 | 53.3 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2509 | 9552 | 30.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| minicpm5-2b | easy_001 | 2 | 7.7 | 9.2 |
| minicpm5-2b | easy_002 | 1 | 8.1 | 8.1 |
| minicpm5-2b | easy_003 | 5 | 10.6 | 10.7 |
| minicpm5-2b | medium_001 | 1 | 21.7 | 21.7 |
| minicpm5-2b | medium_002 | 1 | 9.6 | 9.7 |
| minicpm5-2b | medium_004 | 1 | 3.5 | 3.5 |
| minicpm5-2b | hard_001 | 1 | 25.2 | 25.2 |
| minicpm5-2b | hard_002 | 1 | 46.0 | 46.0 |
| minicpm5-2b | hard_003 | 1 | 53.3 | 53.3 |
| minicpm5-2b | hard_004 | 1 | 30.8 | 30.8 |
