# Experiment 2026-11-08_2249_hard_repeat_07_run5

- **note**: Hard repeat T=0.7 run 5 of 5
- **wall-clock seconds**: 1211.7
- **started**: 2026-11-08T22:49:17+01:00
- **finished**: 2026-11-08T23:09:29+01:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | solved (r4) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r1) | solved (r2) |
| minicpm5-2b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r4) | solved (r2) | UNSOLVABLE wrong (r2) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 1/3 | 2 | 0 | 4.0 | 0/1 | 0 | 19/19 | 77632 | 7924 | 480 | 360 | 90.1 | 19.0 |
| qwen3.6-36b | 2/3 | 1 | 1 | 1.5 | 0/1 | 0 | 8/13 | 60179 | 17829 | 378 | 326 | 81.5 | 25.1 |
| minicpm5-2b | 1/3 | 2 | 0 | 2.0 | 1/1 | 2 | 9/10 | 87822 | 12049 | 297 | 284 | 71.0 | 28.4 |
| ministral-3-14b | 0/3 | 3 | 0 | - | 1/1 | 3 | 8/8 | 9991 | 4634 | 56 | 56 | 14.0 | 7.0 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 1/19 | 0 | 0 | 0 |
| qwen3.6-36b | 9/13 | 0 | 0 | 0 |
| minicpm5-2b | 10/10 | 4 | 1 | 0 |
| ministral-3-14b | 8/8 | 4 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 0 (-3/+0) | Topic Hierarchy Consistency x18, Book Consistency x3, Shelf Consistency x3 |
| qwen3.6-36b | hard_001 | 15 -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) -> 15 (-0/+0) | Rule 3 x45, Topic Hierarchy Consistency x30 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 0 | - |
| qwen3.6-36b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| minicpm5-2b | hard_003 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 21.1 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4452 | 3904 | 16.7 |
| qwen3.6-36b | hard_001 | 1 | 1 | 15 | - | - | 2729 | 8417 | 44.6 |
| qwen3.6-36b | hard_001 | 2 | 1 | 15 | none | none | 11995 | 4467 | 24.5 |
| qwen3.6-36b | hard_001 | 3 | 1 | 15 | none | none | 17311 | 4171 | 23.3 |
| qwen3.6-36b | hard_001 | 4 | 1 | 15 | none | none | 22331 | 4077 | 23.1 |
| qwen3.6-36b | hard_001 | 5 | 1 | 15 | none | none | 27257 | 2916 | 16.6 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 9485 | 50.3 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 12340 | 4810 | 26.0 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 17354 | 1967 | 10.9 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 19525 | 3433 | 19.0 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 23162 | 1876 | 10.6 |
| qwen3.6-36b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 6344 | 33.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 6518 | 34.3 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9496 | 1698 | 9.5 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 9606 | 31.3 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 2721 | 7010 | 22.4 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 7584 | 24.3 |
| minicpm5-2b | hard_002 | 2 | 0 | 1 | none | Turtle syntax @ - | 2702 | 13534 | 43.8 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 5089 | 14699 | 48.4 |
| minicpm5-2b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 5320 | 4712 | 15.2 |
| minicpm5-2b | hard_003 | 1 | 1 | 1 | - | - | 2629 | 11181 | 36.2 |
| minicpm5-2b | hard_003 | 2 | 1 | 0 | Rule 4 @ S5 | none | 3365 | 3199 | 10.2 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 7792 | 25.0 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 2935 | 8505 | 27.2 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1587 | 9.0 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 4283 | 1485 | 8.3 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 827 | 4.6 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3498 | 1061 | 6.0 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 1731 | 9.6 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | none | none | 4403 | 616 | 3.5 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1756 | 9.7 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 4412 | 928 | 5.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 98.4 | 133.1 |
| qwen3.8-flash-next | hard_002 | 5 | 97.0 | 122.9 |
| qwen3.8-flash-next | hard_003 | 5 | 93.1 | 120.7 |
| qwen3.8-flash-next | hard_004 | 4 | 71.9 | 103.3 |
| qwen3.6-36b | hard_001 | 5 | 132.1 | 163.7 |
| qwen3.6-36b | hard_002 | 5 | 116.8 | 116.8 |
| qwen3.6-36b | hard_003 | 1 | 33.1 | 41.3 |
| qwen3.6-36b | hard_004 | 2 | 43.9 | 55.9 |
| minicpm5-2b | hard_001 | 2 | 53.7 | 53.7 |
| minicpm5-2b | hard_002 | 4 | 131.8 | 131.8 |
| minicpm5-2b | hard_003 | 2 | 46.4 | 59.3 |
| minicpm5-2b | hard_004 | 2 | 52.2 | 52.2 |
| ministral-3-14b | hard_001 | 2 | 17.3 | 17.4 |
| ministral-3-14b | hard_002 | 2 | 10.7 | 10.7 |
| ministral-3-14b | hard_003 | 2 | 13.2 | 13.2 |
| ministral-3-14b | hard_004 | 2 | 15.0 | 15.1 |
