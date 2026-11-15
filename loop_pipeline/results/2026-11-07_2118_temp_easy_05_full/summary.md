# Experiment 2026-11-07_2118_temp_easy_05_full

- **note**: Temp sensitivity easy-only T=0.5
- **wall-clock seconds**: 202.0
- **started**: 2026-11-07T21:18:35+01:00
- **finished**: 2026-11-07T21:21:57+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) |
|---|---|---|---|
| qwen3.8-flash-next | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.6-36b | solved (r2) | failed (r5) | solved (r1) |
| minicpm5-2b | solved (r2) | UNSOLVABLE ok (r2) | failed (r5) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 4/4 | 5844 | 3712 | 31 | 28 | 9.3 | 7.0 |
| qwen3.6-36b | 2/2 | 0 | 1 | 1.5 | 0/1 | 0 | 3/8 | 12909 | 7187 | 75 | 70 | 23.3 | 8.7 |
| minicpm5-2b | 1/2 | 1 | 0 | 2.0 | 1/1 | 0 | 7/9 | 21645 | 5761 | 77 | 70 | 23.2 | 7.7 |
| ministral-3-14b | 2/2 | 0 | 1 | 1.5 | 1/1 | 0 | 5/5 | 2462 | 2786 | 19 | 14 | 4.7 | 2.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 4/4 | 1 | 0 | 0 |
| qwen3.6-36b | 3/8 | 0 | 0 | 0 |
| minicpm5-2b | 9/9 | 1 | 0 | 0 |
| ministral-3-14b | 5/5 | 1 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 0 | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.6-36b | easy_001 | 8 -> 0 (-8/+0) | Rule 4 x4, Shelf Consistency x4 |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 0 | - |
| minicpm5-2b | easy_001 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 1 -> 2 (-1/+2) -> 3 (-2/+2) -> 2 (-2/+2) -> 4 (-2/+2) | Rule 3 x7, Rule 4 x3, Turtle syntax x1 |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 3 -> 0 (-3/+0) | Rule 3 x2, Rule 4 x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 1 | 0 | - | - | 2206 | 1205 | 5.6 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1528 | 7.6 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2390 | 1682 | 8.2 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1429 | 6.5 |
| qwen3.6-36b | easy_001 | 1 | 1 | 8 | - | - | 2170 | 1575 | 9.6 |
| qwen3.6-36b | easy_001 | 2 | 1 | 0 | Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3, Rule 4 @ S4 (+4 more) | none | 4119 | 1792 | 9.6 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 4516 | 23.5 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 6897 | 1723 | 9.2 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 8823 | 5 | 0.2 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 9022 | 5 | 0.2 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 9221 | 1965 | 10.5 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1328 | 6.9 |
| minicpm5-2b | easy_001 | 1 | 0 | 1 | - | - | 2110 | 3673 | 11.8 |
| minicpm5-2b | easy_001 | 2 | 1 | 0 | Turtle syntax @ - | none | 4052 | 4826 | 15.6 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 3958 | 12.6 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2354 | 2801 | 8.9 |
| minicpm5-2b | easy_003 | 1 | 0 | 1 | - | - | 2102 | 3475 | 11.0 |
| minicpm5-2b | easy_003 | 2 | 1 | 2 | Turtle syntax @ - | Rule 3 @ S1, Rule 4 @ S1 | 3688 | 2060 | 6.6 |
| minicpm5-2b | easy_003 | 3 | 1 | 3 | Rule 3 @ S1, Rule 4 @ S1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S3 | 4132 | 268 | 0.9 |
| minicpm5-2b | easy_003 | 4 | 1 | 2 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S3 | Rule 3 @ S1, Rule 4 @ S1 | 4604 | 292 | 1.0 |
| minicpm5-2b | easy_003 | 5 | 1 | 4 | Rule 3 @ S1, Rule 4 @ S1 | Rule 3 @ S3, Rule 4 @ S3 | 5048 | 292 | 1.0 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 853 | 4.9 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 499 | 2.8 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2666 | 664 | 3.7 |
| ministral-3-14b | easy_003 | 1 | 1 | 3 | - | - | 2101 | 179 | 1.0 |
| ministral-3-14b | easy_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S1 | none | 2475 | 267 | 1.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 5.6 | 7.5 |
| qwen3.8-flash-next | easy_002 | 2 | 15.8 | 15.8 |
| qwen3.8-flash-next | easy_003 | 1 | 6.5 | 7.8 |
| qwen3.6-36b | easy_001 | 2 | 19.2 | 22.5 |
| qwen3.6-36b | easy_002 | 5 | 43.7 | 43.7 |
| qwen3.6-36b | easy_003 | 1 | 6.9 | 8.5 |
| minicpm5-2b | easy_001 | 2 | 27.4 | 29.1 |
| minicpm5-2b | easy_002 | 2 | 21.5 | 21.5 |
| minicpm5-2b | easy_003 | 5 | 20.6 | 26.5 |
| ministral-3-14b | easy_001 | 1 | 4.9 | 6.4 |
| ministral-3-14b | easy_002 | 2 | 6.5 | 6.5 |
| ministral-3-14b | easy_003 | 2 | 2.6 | 5.7 |
