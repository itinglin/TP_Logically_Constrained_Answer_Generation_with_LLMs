# Experiment 2026-11-07_1057_smoke2

- **started**: 2026-11-07T10:57:02+03:00
- **wall-clock seconds**: 4.5
- **finished**: 2026-11-07T10:57:07+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) |
|---|---|
| qwen3.8-27b | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 1/1 | 0 | 1 | 1.0 | 0/0 | 0 | 1/1 | 1238 | 3408 | 4 | 4 | 4.1 | 4.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-27b | 1/1 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | easy_001 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1238 | 4.1 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | easy_001 | 1 | 4.1 | 4.5 |
