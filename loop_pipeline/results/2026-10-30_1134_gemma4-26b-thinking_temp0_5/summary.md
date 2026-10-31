# Experiment 2026-10-30_1134_gemma4-26b-thinking_temp0_5

- **note**: Temperature sensitivity: gemma4-26b-thinking temp 0.5
- **wall-clock seconds**: 8011.9
- **started**: 2026-10-30T11:34:05+01:00
- **finished**: 2026-10-30T13:47:37+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r3) | solved (r4) | UNSOLVABLE ok (r1) | solved (r3) | UNSOLVABLE ok (r1) | solved (r3) | solved (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | 7/7 | 0 | 2 | 2.6 | 3/3 | 0 | 10/21 | 189681 | 11966 | 8012 | 8008 | 800.8 | 381.3 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | medium_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x3 |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | hard_004 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 4310 | 198.5 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 4193 | 208.3 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 3551 | 167.9 |
| gemma4-26b-thinking | medium_001 | 1 | 0 | 1 | - | - | 2433 | 6502 | 266.3 |
| gemma4-26b-thinking | medium_001 | 2 | 0 | 1 | none | none | 2896 | 8965 | 392.3 |
| gemma4-26b-thinking | medium_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 3359 | 10273 | 484.5 |
| gemma4-26b-thinking | medium_002 | 1 | 0 | 1 | - | - | 2431 | 11833 | 467.6 |
| gemma4-26b-thinking | medium_002 | 2 | 0 | 1 | none | none | 2891 | 4005 | 169.5 |
| gemma4-26b-thinking | medium_002 | 3 | 0 | 1 | none | none | 3351 | 11328 | 518.6 |
| gemma4-26b-thinking | medium_002 | 4 | 1 | 0 | Turtle syntax @ - | none | 3846 | 10155 | 471.2 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 2996 | 143.4 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 9793 | 935.4 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3341 | 7401 | 45.0 |
| gemma4-26b-thinking | hard_001 | 3 | 1 | 0 | Turtle syntax @ - | none | 4047 | 12758 | 87.5 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 23851 | 198.1 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2573 | 9080 | 51.7 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3217 | 6424 | 35.4 |
| gemma4-26b-thinking | hard_003 | 3 | 1 | 0 | Turtle syntax @ - | none | 3867 | 7201 | 41.8 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2563 | 15826 | 1728.8 |
| gemma4-26b-thinking | hard_004 | 2 | 0 | 1 | none | none | 3178 | 8562 | 972.2 |
| gemma4-26b-thinking | hard_004 | 3 | 1 | 0 | Turtle syntax @ - | none | 3793 | 10674 | 423.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 198.5 | 199.5 |
| gemma4-26b-thinking | easy_002 | 1 | 208.3 | 208.3 |
| gemma4-26b-thinking | easy_003 | 1 | 167.9 | 168.1 |
| gemma4-26b-thinking | medium_001 | 3 | 1143.1 | 1143.9 |
| gemma4-26b-thinking | medium_002 | 4 | 1626.9 | 1627.2 |
| gemma4-26b-thinking | medium_004 | 1 | 143.4 | 143.4 |
| gemma4-26b-thinking | hard_001 | 3 | 1067.9 | 1068.3 |
| gemma4-26b-thinking | hard_002 | 1 | 198.1 | 198.1 |
| gemma4-26b-thinking | hard_003 | 3 | 129.0 | 129.3 |
| gemma4-26b-thinking | hard_004 | 3 | 3124.7 | 3125.4 |
