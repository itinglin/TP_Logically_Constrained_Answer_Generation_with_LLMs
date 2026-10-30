# Experiment 2026-10-30_1440_minicpm5-2b_temp0_3

- **note**: Temperature sensitivity: minicpm5-2b temp 0.3
- **wall-clock seconds**: 160.7
- **started**: 2026-10-30T14:40:45+01:00
- **finished**: 2026-10-30T14:43:25+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | failed (r5) | UNSOLVABLE wrong (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | 0/7 | 7 | 0 | - | 3/3 | 6 | 10/15 | 48277 | 5762 | 160 | 158 | 15.8 | 10.5 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| minicpm5-2b | easy_001 | UNSOLVABLE | - |
| minicpm5-2b | easy_002 | UNSOLVABLE | - |
| minicpm5-2b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | medium_001 | UNSOLVABLE | - |
| minicpm5-2b | medium_002 | UNSOLVABLE | - |
| minicpm5-2b | medium_004 | UNSOLVABLE | - |
| minicpm5-2b | hard_001 | UNSOLVABLE | - |
| minicpm5-2b | hard_002 | UNSOLVABLE | - |
| minicpm5-2b | hard_003 | 8 -> UNSOLVABLE (-7/+0) | Given facts x8 |
| minicpm5-2b | hard_004 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| minicpm5-2b | easy_001 | 1 | 1 | UNSOLVABLE | - | - | 2001 | 1710 | 6.1 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2007 | 1830 | 6.0 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 1993 | 1152 | 3.7 |
| minicpm5-2b | easy_003 | 2 | 0 | 1 | none | none | 2339 | 918 | 3.0 |
| minicpm5-2b | easy_003 | 3 | 0 | 1 | none | none | 2685 | 212 | 0.8 |
| minicpm5-2b | easy_003 | 4 | 0 | 1 | none | none | 3031 | 212 | 0.7 |
| minicpm5-2b | easy_003 | 5 | 0 | 1 | none | none | 3377 | 212 | 0.7 |
| minicpm5-2b | medium_001 | 1 | 1 | UNSOLVABLE | - | - | 2380 | 4203 | 13.6 |
| minicpm5-2b | medium_002 | 1 | 1 | UNSOLVABLE | - | - | 2378 | 4163 | 13.5 |
| minicpm5-2b | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2382 | 887 | 2.9 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE | - | - | 2544 | 5086 | 16.6 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2525 | 2410 | 7.8 |
| minicpm5-2b | hard_003 | 1 | 1 | 8 | - | - | 2520 | 5637 | 18.2 |
| minicpm5-2b | hard_003 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B5 (+3 more) | none | 3478 | 12236 | 40.3 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE | - | - | 2509 | 7409 | 24.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| minicpm5-2b | easy_001 | 1 | 6.1 | 7.0 |
| minicpm5-2b | easy_002 | 1 | 6.0 | 6.0 |
| minicpm5-2b | easy_003 | 5 | 9.0 | 9.1 |
| minicpm5-2b | medium_001 | 1 | 13.6 | 13.6 |
| minicpm5-2b | medium_002 | 1 | 13.5 | 13.5 |
| minicpm5-2b | medium_004 | 1 | 2.9 | 2.9 |
| minicpm5-2b | hard_001 | 1 | 16.6 | 16.6 |
| minicpm5-2b | hard_002 | 1 | 7.8 | 7.8 |
| minicpm5-2b | hard_003 | 2 | 58.5 | 59.4 |
| minicpm5-2b | hard_004 | 1 | 24.1 | 24.2 |
