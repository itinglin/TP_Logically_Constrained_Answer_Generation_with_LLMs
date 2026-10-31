# Experiment 2026-10-30_1053_gemma4-26b-thinking_temp0_3

- **note**: Temperature sensitivity: gemma4-26b-thinking temp 0.3
- **wall-clock seconds**: 2411.6
- **started**: 2026-10-30T10:53:50+01:00
- **finished**: 2026-10-30T11:34:02+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'medium_001', 'medium_002', 'medium_004', 'hard_001', 'hard_002', 'hard_003', 'hard_004']
- **error** gemma4-26b-thinking: APITimeoutError: Request timed out.

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) |
|---|---|---|---|
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 3/3 | 14251 | 6819 | 2410 | 608 | 202.6 | 202.6 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE | - |
| gemma4-26b-thinking | easy_003 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2069 | 5050 | 198.1 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE | - | - | 2075 | 5421 | 241.9 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2061 | 3780 | 167.7 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 198.1 | 199.1 |
| gemma4-26b-thinking | easy_002 | 1 | 241.9 | 241.9 |
| gemma4-26b-thinking | easy_003 | 1 | 167.7 | 167.9 |
