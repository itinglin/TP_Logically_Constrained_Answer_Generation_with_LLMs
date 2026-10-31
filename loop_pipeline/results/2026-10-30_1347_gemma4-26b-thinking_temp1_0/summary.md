# Experiment 2026-10-30_1347_gemma4-26b-thinking_temp1_0

- **note**: Temperature sensitivity: gemma4-26b-thinking temp 1.0
- **wall-clock seconds**: 2461.8
- **started**: 2026-10-30T13:47:44+01:00
- **finished**: 2026-10-30T14:28:47+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | failed (r5) | UNSOLVABLE ok (r1) | failed (r5) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | 5/7 | 2 | 4 | 1.2 | 3/3 | 0 | 8/19 | 147578 | 10965 | 2461 | 2456 | 245.6 | 129.3 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| gemma4-26b-thinking | hard_004 | 1 -> 0 (-1/+0) | Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 3296 | 111.2 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 7547 | 294.8 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 2917 | 118.7 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2433 | 6846 | 281.0 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2431 | 7137 | 317.1 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE | - | - | 2435 | 3287 | 157.2 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2600 | 9962 | 368.5 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3287 | 6749 | 51.2 |
| gemma4-26b-thinking | hard_001 | 3 | 0 | 1 | none | none | 3974 | 8546 | 67.8 |
| gemma4-26b-thinking | hard_001 | 4 | 0 | 1 | none | none | 4687 | 6674 | 49.2 |
| gemma4-26b-thinking | hard_001 | 5 | 0 | 1 | none | none | 5400 | 7842 | 50.7 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE | - | - | 2578 | 25681 | 236.7 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2573 | 8783 | 81.9 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3161 | 7721 | 45.1 |
| gemma4-26b-thinking | hard_003 | 3 | 0 | 1 | none | none | 3787 | 7391 | 59.6 |
| gemma4-26b-thinking | hard_003 | 4 | 0 | 1 | none | none | 4413 | 6047 | 34.8 |
| gemma4-26b-thinking | hard_003 | 5 | 0 | 1 | none | none | 5039 | 8095 | 53.4 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2563 | 7318 | 47.6 |
| gemma4-26b-thinking | hard_004 | 2 | 1 | 0 | Turtle syntax @ - | none | 3195 | 5739 | 29.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 111.2 | 113.2 |
| gemma4-26b-thinking | easy_002 | 1 | 294.8 | 294.8 |
| gemma4-26b-thinking | easy_003 | 1 | 118.7 | 119.1 |
| gemma4-26b-thinking | medium_001 | 1 | 281.0 | 281.7 |
| gemma4-26b-thinking | medium_002 | 1 | 317.1 | 317.7 |
| gemma4-26b-thinking | medium_004 | 1 | 157.2 | 157.2 |
| gemma4-26b-thinking | hard_001 | 5 | 587.3 | 587.4 |
| gemma4-26b-thinking | hard_002 | 1 | 236.7 | 236.7 |
| gemma4-26b-thinking | hard_003 | 5 | 274.8 | 274.9 |
| gemma4-26b-thinking | hard_004 | 2 | 77.1 | 78.0 |
