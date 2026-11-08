# Experiment 2026-11-07_2114_temp_easy_03_full

- **note**: Temp sensitivity easy-only T=0.3
- **wall-clock seconds**: 152.2
- **started**: 2026-11-07T21:14:13+01:00
- **finished**: 2026-11-07T21:16:45+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_001', 'easy_002', 'easy_003']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) |
|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r1) |
| minicpm5-2b | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) |
| ministral-3-14b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 1/2 | 1 | 1 | 1.0 | 1/1 | 1 | 5/5 | 5772 | 3431 | 29 | 27 | 9.2 | 5.5 |
| qwen3.6-36b | 2/2 | 0 | 2 | 1.0 | 0/1 | 0 | 2/7 | 8363 | 5407 | 47 | 44 | 14.8 | 6.3 |
| minicpm5-2b | 2/2 | 0 | 1 | 1.5 | 1/1 | 0 | 5/5 | 15570 | 5487 | 55 | 50 | 16.8 | 10.1 |
| ministral-3-14b | 2/2 | 0 | 2 | 1.0 | 1/1 | 0 | 4/4 | 2999 | 3146 | 20 | 17 | 5.7 | 4.3 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 5/5 | 2 | 0 | 0 |
| qwen3.6-36b | 2/7 | 0 | 0 | 0 |
| minicpm5-2b | 5/5 | 1 | 0 | 0 |
| ministral-3-14b | 4/4 | 1 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_003 | 0 | - |
| qwen3.6-36b | easy_001 | 0 | - |
| qwen3.6-36b | easy_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | easy_003 | 0 | - |
| minicpm5-2b | easy_001 | 13 -> 0 (-11/+0) | Rule 2 x7, Book Consistency x2, Shelf Consistency x2 |
| minicpm5-2b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | easy_003 | 0 | - |
| ministral-3-14b | easy_001 | 0 | - |
| ministral-3-14b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_003 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 1 | 1 | UNSOLVABLE? | - | - | 2206 | 837 | 4.3 |
| qwen3.8-flash-next | easy_001 | 2 | 1 | UNSOLVABLE | none | none | 2367 | 797 | 3.7 |
| qwen3.8-flash-next | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2212 | 1545 | 7.2 |
| qwen3.8-flash-next | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2401 | 1347 | 6.7 |
| qwen3.8-flash-next | easy_003 | 1 | 1 | 0 | - | - | 2198 | 1246 | 5.5 |
| qwen3.6-36b | easy_001 | 1 | 1 | 0 | - | - | 2170 | 1695 | 8.9 |
| qwen3.6-36b | easy_002 | 1 | 0 | 1 | - | - | 2176 | 1791 | 9.3 |
| qwen3.6-36b | easy_002 | 2 | 0 | 1 | none | none | 4172 | 843 | 4.5 |
| qwen3.6-36b | easy_002 | 3 | 0 | 1 | none | none | 5218 | 846 | 4.6 |
| qwen3.6-36b | easy_002 | 4 | 0 | 1 | none | none | 6270 | 843 | 4.5 |
| qwen3.6-36b | easy_002 | 5 | 0 | 1 | none | none | 7316 | 843 | 4.6 |
| qwen3.6-36b | easy_003 | 1 | 1 | 0 | - | - | 2162 | 1502 | 7.8 |
| minicpm5-2b | easy_001 | 1 | 1 | 13 | - | - | 2110 | 1721 | 5.7 |
| minicpm5-2b | easy_001 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ Book, Rule 2 @ Book, Rule 2 @ Book1 (+7 more) | none | 3209 | 1184 | 3.9 |
| minicpm5-2b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 4986 | 16.1 |
| minicpm5-2b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2328 | 3463 | 11.1 |
| minicpm5-2b | easy_003 | 1 | 1 | 0 | - | - | 2102 | 4216 | 13.6 |
| ministral-3-14b | easy_001 | 1 | 1 | 0 | - | - | 2109 | 800 | 4.6 |
| ministral-3-14b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2115 | 1091 | 6.1 |
| ministral-3-14b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3258 | 507 | 2.9 |
| ministral-3-14b | easy_003 | 1 | 1 | 0 | - | - | 2101 | 601 | 3.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_001 | 2 | 8.0 | 8.4 |
| qwen3.8-flash-next | easy_002 | 2 | 13.9 | 14.0 |
| qwen3.8-flash-next | easy_003 | 1 | 5.5 | 6.9 |
| qwen3.6-36b | easy_001 | 1 | 8.9 | 10.4 |
| qwen3.6-36b | easy_002 | 5 | 27.6 | 27.7 |
| qwen3.6-36b | easy_003 | 1 | 7.8 | 9.3 |
| minicpm5-2b | easy_001 | 2 | 9.6 | 12.7 |
| minicpm5-2b | easy_002 | 2 | 27.3 | 27.3 |
| minicpm5-2b | easy_003 | 1 | 13.6 | 15.1 |
| ministral-3-14b | easy_001 | 1 | 4.6 | 6.2 |
| ministral-3-14b | easy_002 | 2 | 9.0 | 9.1 |
| ministral-3-14b | easy_003 | 1 | 3.4 | 4.9 |
