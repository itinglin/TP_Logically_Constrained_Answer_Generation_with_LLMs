# Experiment 2026-11-08_1953_hard_repeat_03_run2

- **note**: Hard repeat T=0.3 run 2 of 5
- **wall-clock seconds**: 1395.8
- **started**: 2026-11-08T19:53:05+01:00
- **finished**: 2026-11-08T20:16:21+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r2) | solved (r1) |
| minicpm5-2b | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r3) | failed (r5) | solved (r5) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 18/20 | 81920 | 8007 | 448 | 352 | 88.1 | 17.6 |
| qwen3.6-36b | 2/3 | 1 | 1 | 1.5 | 0/1 | 0 | 3/13 | 54126 | 15532 | 315 | 292 | 73.0 | 22.5 |
| minicpm5-2b | 1/3 | 2 | 0 | 5.0 | 1/1 | 1 | 13/17 | 143306 | 13016 | 519 | 473 | 118.3 | 27.8 |
| ministral-3-14b | 0/3 | 3 | 0 | - | 1/1 | 3 | 10/10 | 18851 | 6626 | 114 | 108 | 26.9 | 10.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 0/20 | 0 | 0 | 0 |
| qwen3.6-36b | 3/13 | 0 | 0 | 0 |
| minicpm5-2b | 14/17 | 3 | 1 | 1 |
| ministral-3-14b | 10/10 | 5 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 1 (-3/+1) -> 8 (-1/+3) -> 1 (-3/+1) | Topic Hierarchy Consistency x18, Book Consistency x3, Shelf Consistency x3 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_004 | 0 | - |
| minicpm5-2b | hard_001 | 1 -> 12 (-1/+5) -> UNSOLVABLE? (-5/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x5, Rule 7 x3, Book Consistency x2 |
| minicpm5-2b | hard_002 | 8 -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| minicpm5-2b | hard_003 | 8 -> 8 (-0/+0) -> 1 (-3/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x12, Turtle syntax x3, Book Consistency x2 |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> 8 (-0/+4) -> 12 (-4/+12) -> 1 (-12/+1) -> 0 (-1/+0) | Rule 3 x7, Rule 1 x5, Rule 4 x5 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> 22 (-0/+6) -> UNSOLVABLE? (-6/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x13, Rule 7 x4, Topic Hierarchy Consistency x3 |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 16.7 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 17.5 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 16.7 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 16.5 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 17.5 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_004 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3877 | 4096 | 16.4 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4582 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_004 | 5 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 5157 | 4096 | 17.8 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 9500 | 52.3 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 12434 | 2556 | 14.5 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 15193 | 2556 | 13.9 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 17952 | 2548 | 14.0 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 20703 | 2548 | 14.2 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 7703 | 40.3 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 10617 | 3061 | 16.4 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 13882 | 3059 | 16.5 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 17145 | 3027 | 16.5 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 20376 | 3027 | 17.0 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 5768 | 30.1 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8655 | 1760 | 9.7 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7013 | 36.7 |
| minicpm5-2b | hard_001 | 1 | 0 | 1 | - | - | 2653 | 10069 | 33.0 |
| minicpm5-2b | hard_001 | 2 | 1 | 12 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1 (+1 more) | 3691 | 7636 | 25.0 |
| minicpm5-2b | hard_001 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1 (+1 more) | none | 5074 | 4736 | 15.7 |
| minicpm5-2b | hard_001 | 4 | 1 | UNSOLVABLE | none | none | 5386 | 7792 | 25.8 |
| minicpm5-2b | hard_002 | 1 | 1 | 8 | - | - | 2634 | 16384 | 54.2 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3187 | 9514 | 31.4 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE | none | none | 3389 | 12369 | 40.7 |
| minicpm5-2b | hard_003 | 1 | 1 | 8 | - | - | 2629 | 16384 | 54.2 |
| minicpm5-2b | hard_003 | 2 | 1 | 8 | none | none | 3185 | 16384 | 54.3 |
| minicpm5-2b | hard_003 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3741 | 6686 | 21.9 |
| minicpm5-2b | hard_003 | 4 | 0 | 1 | none | none | 5963 | 2050 | 6.8 |
| minicpm5-2b | hard_003 | 5 | 0 | 1 | none | none | 8185 | 2050 | 6.8 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 4767 | 15.4 |
| minicpm5-2b | hard_004 | 2 | 1 | 8 | none | Rule 3 @ S1, Rule 3 @ S3, Rule 3 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 2827 | 7219 | 23.4 |
| minicpm5-2b | hard_004 | 3 | 1 | 12 | Rule 3 @ S1, Rule 3 @ S3, Rule 3 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+8 more) | 5280 | 10516 | 34.9 |
| minicpm5-2b | hard_004 | 4 | 1 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+8 more) | Book Consistency @ B5 | 7714 | 6757 | 22.9 |
| minicpm5-2b | hard_004 | 5 | 1 | 0 | Book Consistency @ B5 | none | 9808 | 1993 | 6.8 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 2384 | 13.5 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 5080 | 1017 | 5.8 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1624 | 9.1 |
| ministral-3-14b | hard_002 | 2 | 1 | 22 | none | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S4, Rule 4 @ S5 (+2 more) | 4295 | 2857 | 16.3 |
| ministral-3-14b | hard_002 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S4, Rule 4 @ S5 (+2 more) | none | 8190 | 2404 | 14.1 |
| ministral-3-14b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 10646 | 2588 | 15.3 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 1580 | 8.9 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | none | none | 4252 | 744 | 4.2 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1799 | 10.1 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 4455 | 1854 | 10.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 88.5 | 115.9 |
| qwen3.8-flash-next | hard_002 | 5 | 92.0 | 118.0 |
| qwen3.8-flash-next | hard_003 | 5 | 84.7 | 112.4 |
| qwen3.8-flash-next | hard_004 | 5 | 87.1 | 101.9 |
| qwen3.6-36b | hard_001 | 5 | 108.8 | 108.8 |
| qwen3.6-36b | hard_002 | 5 | 106.8 | 106.8 |
| qwen3.6-36b | hard_003 | 2 | 39.8 | 59.0 |
| qwen3.6-36b | hard_004 | 1 | 36.7 | 40.0 |
| minicpm5-2b | hard_001 | 4 | 99.5 | 105.4 |
| minicpm5-2b | hard_002 | 3 | 126.3 | 130.9 |
| minicpm5-2b | hard_003 | 5 | 144.0 | 154.9 |
| minicpm5-2b | hard_004 | 5 | 103.4 | 127.5 |
| ministral-3-14b | hard_001 | 2 | 19.3 | 19.3 |
| ministral-3-14b | hard_002 | 4 | 54.8 | 60.5 |
| ministral-3-14b | hard_003 | 2 | 13.1 | 13.1 |
| ministral-3-14b | hard_004 | 2 | 20.6 | 20.6 |
