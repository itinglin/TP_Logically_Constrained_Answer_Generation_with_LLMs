# Experiment 2026-11-07_0118_smoke

- **started**: 2026-11-07T01:18:07+03:00
- **wall-clock seconds**: 4.9
- **finished**: 2026-11-07T01:18:12+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) |
|---|---|
| qwen3.8-27b | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 0/1 | 1 | 0 | - | 0/0 | 1 | 2/2 | 1209 | 2853 | 5 | 5 | 4.5 | 2.3 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 2 -> UNSOLVABLE (-1/+0) | Rule 3 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 2 | - | - | 2056 | 250 | 1.4 |
| qwen3.8-27b | easy_001 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2441 | 959 | 3.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 2 | 4.5 | 4.9 |
