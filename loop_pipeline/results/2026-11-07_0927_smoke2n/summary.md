# Experiment 2026-11-07_0927_smoke2n

- **started**: 2026-11-07T09:27:55+03:00
- **wall-clock seconds**: 36.8
- **finished**: 2026-11-07T09:28:32+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) |
|---|---|
| llama-3.3-70b | UNSOLVABLE wrong (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| llama-3.3-70b | 0/1 | 1 | 0 | - | 0/0 | 1 | 2/3 | 1470 | 3077 | 37 | 36 | 36.3 | 12.1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| llama-3.3-70b | easy_001 | 3 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x3, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| llama-3.3-70b | easy_001 | 1 | 1 | 3 | - | - | 1947 | 219 | 5.8 |
| llama-3.3-70b | easy_001 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2342 | 1019 | 24.6 |
| llama-3.3-70b | easy_001 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3471 | 232 | 5.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| llama-3.3-70b | easy_001 | 3 | 36.3 | 36.7 |
