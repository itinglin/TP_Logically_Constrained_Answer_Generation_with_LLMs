# Experiment 2026-11-08_2140_hard_repeat_07_run2

- **note**: Hard repeat T=0.7 run 2 of 5
- **wall-clock seconds**: 1477.9
- **started**: 2026-11-08T21:40:59+01:00
- **finished**: 2026-11-08T22:05:37+01:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r2) | solved (r2) |
| minicpm5-2b | UNSOLVABLE wrong (r2) | failed (r5) | solved (r1) | UNSOLVABLE wrong (r2) |
| ministral-3-14b | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | failed (r5) | UNSOLVABLE wrong (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 20/20 | 81920 | 7994 | 552 | 386 | 96.5 | 19.3 |
| qwen3.6-36b | 2/3 | 1 | 0 | 2.0 | 0/1 | 0 | 4/14 | 62126 | 16446 | 372 | 335 | 83.8 | 23.9 |
| minicpm5-2b | 1/3 | 2 | 1 | 1.0 | 0/1 | 2 | 10/10 | 106210 | 13934 | 375 | 344 | 85.9 | 34.4 |
| ministral-3-14b | 0/3 | 3 | 0 | - | 1/1 | 2 | 14/17 | 25010 | 7437 | 179 | 143 | 35.8 | 8.4 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 0/20 | 0 | 0 | 0 |
| qwen3.6-36b | 5/14 | 0 | 0 | 0 |
| minicpm5-2b | 8/10 | 3 | 1 | 0 |
| ministral-3-14b | 16/17 | 5 | 3 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 4 -> 0 (-2/+0) | Book Consistency x2, Shelf Consistency x2 |
| qwen3.6-36b | hard_004 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_002 | 8 -> 8 (-0/+0) -> UNSOLVABLE? (-3/+0) -> 1 (-0/+1) -> 1 (-1/+1) | Topic Hierarchy Consistency x12, Shelf Consistency x3, Book Consistency x2 |
| minicpm5-2b | hard_003 | 0 | - |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_001 | 17 -> 1 (-5/+1) -> UNSOLVABLE? (-1/+0) -> 14 (-0/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x17, Topic Hierarchy Consistency x12, Rule 2 x2 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-1/+1) -> UNSOLVABLE? (-1/+0) -> 3 (-0/+2) | Rule 4 x2, Topic Hierarchy Consistency x2, Turtle syntax x1 |
| ministral-3-14b | hard_004 | 1 -> 10 (-1/+3) -> 1 (-3/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x5, Rule 3 x4, Rule 4 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 20.5 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 20.7 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 20.0 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 19.7 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 4452 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | none | none | 5027 | 4096 | 19.4 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 10177 | 53.8 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 13110 | 2949 | 16.1 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 16262 | 2938 | 16.1 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 19403 | 2938 | 16.2 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 22544 | 2938 | 16.4 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 9434 | 49.5 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 12288 | 2319 | 12.8 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 14810 | 2319 | 12.6 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 17332 | 2319 | 12.8 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 19854 | 2319 | 12.9 |
| qwen3.6-36b | hard_003 | 1 | 1 | 4 | - | - | 2707 | 6463 | 33.9 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 9487 | 3054 | 16.8 |
| qwen3.6-36b | hard_004 | 1 | 1 | 1 | - | - | 2691 | 9380 | 50.9 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 12191 | 2579 | 14.2 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 5881 | 18.8 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 2771 | 13685 | 44.3 |
| minicpm5-2b | hard_002 | 1 | 1 | 8 | - | - | 2634 | 16384 | 53.2 |
| minicpm5-2b | hard_002 | 2 | 1 | 8 | none | none | 3187 | 16384 | 53.7 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3740 | 9243 | 29.8 |
| minicpm5-2b | hard_002 | 4 | 1 | 1 | none | Rule 4 @ S2 | 3972 | 10908 | 35.4 |
| minicpm5-2b | hard_002 | 5 | 1 | 1 | Rule 4 @ S2 | Shelf Consistency @ S2 | 6117 | 2039 | 6.8 |
| minicpm5-2b | hard_003 | 1 | 1 | 0 | - | - | 2629 | 8511 | 27.3 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 9334 | 29.9 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 2813 | 13841 | 44.6 |
| ministral-3-14b | hard_001 | 1 | 1 | 17 | - | - | 2644 | 2036 | 11.4 |
| ministral-3-14b | hard_001 | 2 | 0 | 1 | Rule 2 @ B5, Rule 2 @ B9, Rule 3 @ S1, Rule 3 @ S3 (+1 more) | Turtle syntax @ - | 5560 | 822 | 4.9 |
| ministral-3-14b | hard_001 | 3 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 6523 | 660 | 3.8 |
| ministral-3-14b | hard_001 | 4 | 1 | 14 | none | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7235 | 1092 | 6.3 |
| ministral-3-14b | hard_001 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9116 | 589 | 3.6 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1706 | 9.5 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4377 | 1465 | 8.2 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 1937 | 10.8 |
| ministral-3-14b | hard_003 | 2 | 1 | 1 | none | Rule 4 @ S5 | 4609 | 2089 | 11.9 |
| ministral-3-14b | hard_003 | 3 | 0 | 1 | Rule 4 @ S5 | Turtle syntax @ - | 6798 | 1163 | 6.8 |
| ministral-3-14b | hard_003 | 4 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 8161 | 2744 | 15.8 |
| ministral-3-14b | hard_003 | 5 | 1 | 3 | none | Rule 4 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 10957 | 1815 | 10.6 |
| ministral-3-14b | hard_004 | 1 | 0 | 1 | - | - | 2604 | 2109 | 11.8 |
| ministral-3-14b | hard_004 | 2 | 1 | 10 | Turtle syntax @ - | Rule 3 @ S1, Rule 4 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4868 | 1036 | 6.0 |
| ministral-3-14b | hard_004 | 3 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S3 | 6469 | 1363 | 7.9 |
| ministral-3-14b | hard_004 | 4 | 1 | UNSOLVABLE? | Rule 4 @ S3 | none | 7932 | 348 | 2.3 |
| ministral-3-14b | hard_004 | 5 | 1 | UNSOLVABLE | none | none | 8332 | 2036 | 11.7 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 96.3 | 141.3 |
| qwen3.8-flash-next | hard_002 | 5 | 101.0 | 141.1 |
| qwen3.8-flash-next | hard_003 | 5 | 94.4 | 136.0 |
| qwen3.8-flash-next | hard_004 | 5 | 94.0 | 133.3 |
| qwen3.6-36b | hard_001 | 5 | 118.6 | 118.7 |
| qwen3.6-36b | hard_002 | 5 | 100.7 | 100.8 |
| qwen3.6-36b | hard_003 | 2 | 50.7 | 69.8 |
| qwen3.6-36b | hard_004 | 2 | 65.1 | 82.5 |
| minicpm5-2b | hard_001 | 2 | 63.1 | 63.1 |
| minicpm5-2b | hard_002 | 5 | 178.9 | 203.5 |
| minicpm5-2b | hard_003 | 1 | 27.3 | 33.5 |
| minicpm5-2b | hard_004 | 2 | 74.5 | 74.6 |
| ministral-3-14b | hard_001 | 5 | 30.0 | 42.1 |
| ministral-3-14b | hard_002 | 2 | 17.7 | 17.7 |
| ministral-3-14b | hard_003 | 5 | 56.0 | 68.0 |
| ministral-3-14b | hard_004 | 5 | 39.7 | 51.1 |
