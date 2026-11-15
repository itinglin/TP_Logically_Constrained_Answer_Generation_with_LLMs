# Experiment 2026-11-07_2137_temp_easy_07_full

- **note**: Temp sensitivity easy-only T=0.7
- **wall-clock seconds**: 211.6
- **started**: 2026-11-07T21:37:08+01:00
- **finished**: 2026-11-07T21:40:40+01:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) |
|---|---|---|---|
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r1) |
| minicpm5-2b | failed (r5) | UNSOLVABLE ok (r2) | failed (r5) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 4/4 | 5239 | 3576 | 33 | 26 | 8.5 | 6.4 |
| qwen3.6-36b | 2/2 | 0 | 2 | 1.0 | 0/1 | 0 | 2/7 | 9247 | 5740 | 80 | 73 | 24.4 | 10.4 |
| minicpm5-2b | 0/2 | 2 | 0 | - | 1/1 | 0 | 2/12 | 21835 | 5757 | 71 | 71 | 23.7 | 5.9 |
| ministral-3-14b | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 4/4 | 3575 | 3289 | 27 | 20 | 6.8 | 5.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 4/4 | 1 | 0 | 0 |
| qwen3.6-36b | 2/7 | 0 | 0 | 0 |
| minicpm5-2b | 12/12 | 1 | 0 | 0 |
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
| minicpm5-2b | easy_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 1483 | 6.9 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1615 | 8.7 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2451 | 818 | 4.2 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1323 | 5.7 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1699 | 13.3 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 1868 | 14.5 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 4250 | 957 | 7.6 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 5409 | 1114 | 9.0 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 6726 | 1114 | 8.9 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 8043 | 1114 | 8.9 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1381 | 10.9 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2110 | 4246 | 13.5 |
| minicpm5-2b | easy_001 | 2 | 0 | 1 | none | none | 3838 | 4532 | 14.6 |
| minicpm5-2b | easy_001 | 3 | 0 | 1 | none | none | 5566 | 1581 | 5.3 |
| minicpm5-2b | easy_001 | 4 | 0 | 1 | none | none | 7305 | 2327 | 7.6 |
| minicpm5-2b | easy_001 | 5 | 0 | 1 | none | none | 9044 | 1581 | 5.4 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 1421 | 4.7 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2362 | 1525 | 4.9 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 2102 | 1081 | 3.4 |
| minicpm5-2b | easy_003 | 2 | 0 | 1 | none | none | 2542 | 2719 | 8.6 |
| minicpm5-2b | easy_003 | 3 | 0 | 1 | none | none | 2982 | 274 | 1.0 |
| minicpm5-2b | easy_003 | 4 | 0 | 1 | none | none | 3422 | 274 | 1.0 |
| minicpm5-2b | easy_003 | 5 | 0 | 1 | none | none | 3862 | 274 | 1.0 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 1250 | 7.1 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 1088 | 6.1 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3255 | 435 | 2.5 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 802 | 4.7 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 6.9 | 10.6 |
| qwen3.8-flash-next | easy_002 | 2 | 12.9 | 13.0 |
| qwen3.8-flash-next | easy_003 | 1 | 5.7 | 9.1 |
| qwen3.6-36b | easy_001 | 1 | 13.3 | 16.6 |
| qwen3.6-36b | easy_002 | 5 | 48.9 | 49.0 |
| qwen3.6-36b | easy_003 | 1 | 10.9 | 14.2 |
| minicpm5-2b | easy_001 | 5 | 46.5 | 46.6 |
| minicpm5-2b | easy_002 | 2 | 9.6 | 9.6 |
| minicpm5-2b | easy_003 | 5 | 15.1 | 15.1 |
| ministral-3-14b | easy_001 | 1 | 7.1 | 10.6 |
| ministral-3-14b | easy_002 | 2 | 8.6 | 8.6 |
| ministral-3-14b | easy_003 | 1 | 4.7 | 7.9 |
