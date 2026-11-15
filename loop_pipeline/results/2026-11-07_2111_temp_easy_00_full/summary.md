# Experiment 2026-11-07_2111_temp_easy_00_full

- **note**: Temp sensitivity easy-only T=0.0
- **wall-clock seconds**: 138.7
- **started**: 2026-11-07T21:11:35+01:00
- **finished**: 2026-11-07T21:13:54+01:00
- **max_rounds**: 5
- **temperature**: 0.0
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) |
|---|---|---|---|
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r1) |
| minicpm5-2b | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 4/4 | 4905 | 3487 | 25 | 22 | 7.3 | 5.5 |
| qwen3.6-36b | 2/2 | 0 | 2 | 1.0 | 0/1 | 0 | 2/7 | 9922 | 6193 | 52 | 49 | 16.3 | 7.0 |
| minicpm5-2b | 2/2 | 0 | 1 | 1.5 | 1/1 | 0 | 5/5 | 11028 | 4700 | 39 | 35 | 11.5 | 6.9 |
| ministral-3-14b | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 4/4 | 3310 | 3129 | 22 | 18 | 6.1 | 4.6 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 4/4 | 1 | 0 | 0 |
| qwen3.6-36b | 2/7 | 0 | 0 | 0 |
| minicpm5-2b | 5/5 | 1 | 0 | 0 |
| ministral-3-14b | 4/4 | 1 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 0 | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 0 | - |
| minicpm5-2b | easy_001 | 3 -> 0 (-2/+0) | Rule 3 x2, Rule 4 x1 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 0 | - |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 921 | 4.1 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1764 | 7.7 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2426 | 954 | 4.3 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1266 | 5.7 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1680 | 8.2 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 2338 | 11.3 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 4719 | 1140 | 5.7 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 6063 | 1134 | 5.7 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 7401 | 1134 | 5.8 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 8739 | 1134 | 5.7 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1362 | 6.6 |
| minicpm5-2b | easy_001 | 1 | 1 | 3 | - | - | 2110 | 3007 | 9.5 |
| minicpm5-2b | easy_001 | 2 | 1 | 0 | Rule 3 @ S3, Rule 4 @ S1 | none | 3878 | 3368 | 10.6 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 835 | 2.6 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2265 | 1203 | 3.8 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 2102 | 2615 | 8.2 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 713 | 4.0 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 715 | 4.0 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2882 | 1288 | 7.1 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 594 | 3.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 4.1 | 6.1 |
| qwen3.8-flash-next | easy_002 | 2 | 12.1 | 12.1 |
| qwen3.8-flash-next | easy_003 | 1 | 5.7 | 7.1 |
| qwen3.6-36b | easy_001 | 1 | 8.2 | 9.8 |
| qwen3.6-36b | easy_002 | 5 | 34.1 | 34.2 |
| qwen3.6-36b | easy_003 | 1 | 6.6 | 8.1 |
| minicpm5-2b | easy_001 | 2 | 20.1 | 23.3 |
| minicpm5-2b | easy_002 | 2 | 6.4 | 6.4 |
| minicpm5-2b | easy_003 | 1 | 8.2 | 9.6 |
| ministral-3-14b | easy_001 | 1 | 4.0 | 5.6 |
| ministral-3-14b | easy_002 | 2 | 11.1 | 11.1 |
| ministral-3-14b | easy_003 | 1 | 3.3 | 4.9 |
