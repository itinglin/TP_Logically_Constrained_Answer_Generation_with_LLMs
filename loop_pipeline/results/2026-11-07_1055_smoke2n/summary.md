# Experiment 2026-11-07_1055_smoke2n

- **started**: 2026-11-07T10:55:15+03:00
- **wall-clock seconds**: 57.8
- **finished**: 2026-11-07T10:56:13+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) |
|---|---|
| llama-3.3-70b | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| llama-3.3-70b | 0/1 | 1 | 0 | - | 0/0 | 0 | 4/5 | 2279 | 3953 | 58 | 57 | 56.8 | 11.4 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| llama-3.3-70b | 4/5 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| llama-3.3-70b | easy_001 | 3 -> 2 (-0/+0) -> 1 (-1/+1) -> 2 (-1/+2) -> 1 (-2/+1) | Rule 3 x6, Rule 4 x2, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| llama-3.3-70b | easy_001 | 1 | 1 | 3 | - | - | 2054 | 471 | 12.3 |
| llama-3.3-70b | easy_001 | 2 | 1 | 2 | none | none | 2740 | 828 | 20.1 |
| llama-3.3-70b | easy_001 | 3 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S1 | 3735 | 398 | 9.9 |
| llama-3.3-70b | easy_001 | 4 | 1 | 2 | Rule 4 @ S1 | Rule 3 @ S2, Rule 4 @ S2 | 4238 | 328 | 8.2 |
| llama-3.3-70b | easy_001 | 5 | 0 | 1 | Rule 3 @ S2, Rule 4 @ S2 | Turtle syntax @ - | 4718 | 254 | 6.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| llama-3.3-70b | easy_001 | 5 | 56.8 | 57.8 |
