# Experiment 2026-11-07_2142_temp_easy_10_full

- **note**: Temp sensitivity easy-only T=1.0
- **wall-clock seconds**: 197.3
- **started**: 2026-11-07T21:42:35+01:00
- **finished**: 2026-11-07T21:45:53+01:00
- **max_rounds**: 5
- **temperature**: 1.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) |
|---|---|---|---|
| qwen3.8-flash-next | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.6-36b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r2) | solved (r1) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | failed (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 2/2 | 0 | 1 | 1.5 | 1/1 | 0 | 5/5 | 6553 | 3597 | 42 | 35 | 11.7 | 7.0 |
| qwen3.6-36b | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 4/4 | 10002 | 6103 | 91 | 84 | 28.1 | 21.1 |
| minicpm5-2b | 1/2 | 1 | 1 | 1.0 | 1/1 | 0 | 3/8 | 9008 | 3817 | 33 | 29 | 9.8 | 3.7 |
| ministral-3-14b | 1/2 | 1 | 1 | 1.0 | 1/1 | 0 | 3/8 | 4708 | 3745 | 31 | 27 | 9.1 | 3.4 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 5/5 | 2 | 1 | 1 |
| qwen3.6-36b | 4/4 | 1 | 0 | 0 |
| minicpm5-2b | 8/8 | 1 | 0 | 0 |
| ministral-3-14b | 8/8 | 1 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_001 | UNSOLVABLE? -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | easy_003 | 0 | - |
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 0 | - |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 1 | UNSOLVABLE? | - | - | 2206 | 1110 | 6.9 |
| qwen3.8-flash-next | easy_001 | 2 | 1 | 0 | none | none | 2385 | 1178 | 5.8 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1986 | 10.8 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2433 | 1158 | 6.1 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1121 | 5.4 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1750 | 14.7 |
| qwen3.6-36b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 5668 | 47.3 |
| qwen3.6-36b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 7901 | 1086 | 9.5 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1498 | 12.8 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2110 | 1789 | 5.8 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 2550 | 1515 | 4.8 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 2990 | 266 | 1.0 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 3430 | 266 | 1.0 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 3870 | 266 | 0.9 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 2337 | 7.5 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2359 | 827 | 2.6 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 2102 | 1742 | 5.7 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 742 | 4.3 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 776 | 4.4 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2943 | 732 | 4.2 |
| ministral-3-14b | easy_003 | 1 | 0 | 1 | - | - | 2101 | 909 | 5.2 |
| ministral-3-14b | easy_003 | 2 | 0 | 1 | none | none | 3171 | 391 | 2.4 |
| ministral-3-14b | easy_003 | 3 | 0 | 1 | none | none | 3724 | 387 | 2.2 |
| ministral-3-14b | easy_003 | 4 | 0 | 1 | none | none | 4272 | 385 | 2.2 |
| ministral-3-14b | easy_003 | 5 | 0 | 1 | none | none | 4814 | 386 | 2.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 2 | 12.8 | 16.4 |
| qwen3.8-flash-next | easy_002 | 2 | 17.0 | 17.0 |
| qwen3.8-flash-next | easy_003 | 1 | 5.4 | 8.8 |
| qwen3.6-36b | easy_001 | 1 | 14.7 | 18.2 |
| qwen3.6-36b | easy_002 | 2 | 56.8 | 56.8 |
| qwen3.6-36b | easy_003 | 1 | 12.8 | 15.8 |
| minicpm5-2b | easy_001 | 5 | 13.6 | 13.7 |
| minicpm5-2b | easy_002 | 2 | 10.1 | 10.2 |
| minicpm5-2b | easy_003 | 1 | 5.7 | 8.9 |
| ministral-3-14b | easy_001 | 1 | 4.3 | 7.9 |
| ministral-3-14b | easy_002 | 2 | 8.6 | 8.6 |
| ministral-3-14b | easy_003 | 5 | 14.3 | 14.4 |
