# Experiment 2026-11-08_2016_hard_repeat_03_run3

- **note**: Hard repeat T=0.3 run 3 of 5
- **wall-clock seconds**: 1312.5
- **started**: 2026-11-08T20:16:31+01:00
- **finished**: 2026-11-08T20:38:23+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | solved (r4) |
| qwen3.6-36b | solved (r1) | failed (r5) | solved (r1) | solved (r1) |
| minicpm5-2b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r3) | solved (r2) | UNSOLVABLE wrong (r5) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r4) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 1/3 | 2 | 0 | 4.0 | 0/1 | 0 | 18/19 | 77585 | 7938 | 435 | 338 | 84.5 | 17.8 |
| qwen3.6-36b | 3/3 | 0 | 3 | 1.0 | 0/1 | 0 | 4/8 | 84841 | 26014 | 495 | 470 | 117.5 | 58.7 |
| minicpm5-2b | 1/3 | 2 | 0 | 2.0 | 1/1 | 2 | 10/12 | 72164 | 10809 | 271 | 239 | 59.8 | 19.9 |
| ministral-3-14b | 0/3 | 3 | 0 | - | 1/1 | 3 | 10/10 | 17010 | 6116 | 110 | 97 | 24.2 | 9.7 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 1/19 | 0 | 0 | 0 |
| qwen3.6-36b | 4/8 | 0 | 0 | 0 |
| minicpm5-2b | 12/12 | 2 | 0 | 0 |
| ministral-3-14b | 10/10 | 4 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 1 (-3/+1) -> 8 (-1/+3) -> 0 (-3/+0) | Topic Hierarchy Consistency x12, Book Consistency x2, Shelf Consistency x2 |
| qwen3.6-36b | hard_001 | 0 | - |
| qwen3.6-36b | hard_002 | 4 -> 1 (-2/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4, Topic Hierarchy Consistency x3, Rule 4 x1 |
| qwen3.6-36b | hard_003 | 0 | - |
| qwen3.6-36b | hard_004 | 0 | - |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_002 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| minicpm5-2b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| minicpm5-2b | hard_004 | 4 -> 4 (-2/+2) -> 4 (-2/+2) -> 1 (-2/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x6, Book Consistency x2, Shelf Consistency x2 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | 3 -> 1 (-2/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x2, Rule 4 x2 |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 16.7 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 17.1 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 16.6 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_004 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3302 | 4096 | 17.0 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4034 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4609 | 3857 | 15.6 |
| qwen3.6-36b | hard_001 | 1 | 1 | 0 | - | - | 2729 | 8330 | 43.8 |
| qwen3.6-36b | hard_002 | 1 | 1 | 4 | - | - | 2706 | 6722 | 35.3 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | Rule 4 @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 9697 | 7754 | 41.6 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 17656 | 16384 | 90.1 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 34246 | 16384 | 94.0 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 50836 | 16384 | 97.9 |
| qwen3.6-36b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 5397 | 28.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7486 | 39.2 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 4208 | 13.7 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 2859 | 3078 | 9.9 |
| minicpm5-2b | hard_002 | 1 | 0 | 1 | - | - | 2634 | 5977 | 19.4 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3443 | 4324 | 14.0 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE | none | none | 3598 | 2775 | 9.0 |
| minicpm5-2b | hard_003 | 1 | 1 | 2 | - | - | 2629 | 8659 | 28.2 |
| minicpm5-2b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3488 | 719 | 2.5 |
| minicpm5-2b | hard_004 | 1 | 1 | 4 | - | - | 2618 | 16242 | 54.1 |
| minicpm5-2b | hard_004 | 2 | 1 | 4 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Rule 3 @ S4, Rule 4 @ S4 | 5003 | 5759 | 19.0 |
| minicpm5-2b | hard_004 | 3 | 1 | 4 | Rule 3 @ S4, Rule 4 @ S4 | Rule 3 @ S1, Rule 4 @ S3 | 7288 | 2034 | 6.8 |
| minicpm5-2b | hard_004 | 4 | 0 | 1 | Rule 3 @ S1, Rule 4 @ S3 | Turtle syntax @ - | 9569 | 6677 | 22.5 |
| minicpm5-2b | hard_004 | 5 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 11761 | 11712 | 39.9 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1820 | 10.3 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 4516 | 2122 | 12.1 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 2677 | 15.1 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 5348 | 1481 | 8.5 |
| ministral-3-14b | hard_003 | 1 | 1 | 3 | - | - | 2620 | 1679 | 9.4 |
| ministral-3-14b | hard_003 | 2 | 1 | 1 | Rule 3 @ S1, Rule 4 @ S1 | Rule 4 @ S5 | 4497 | 1607 | 9.2 |
| ministral-3-14b | hard_003 | 3 | 1 | UNSOLVABLE? | Rule 4 @ S5 | none | 6204 | 1524 | 8.8 |
| ministral-3-14b | hard_003 | 4 | 1 | UNSOLVABLE | none | none | 7780 | 319 | 1.9 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 2659 | 14.9 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 5315 | 1122 | 6.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 92.2 | 119.3 |
| qwen3.8-flash-next | hard_002 | 5 | 92.6 | 118.5 |
| qwen3.8-flash-next | hard_003 | 5 | 85.2 | 113.2 |
| qwen3.8-flash-next | hard_004 | 4 | 68.1 | 83.8 |
| qwen3.6-36b | hard_001 | 1 | 43.8 | 50.5 |
| qwen3.6-36b | hard_002 | 5 | 358.8 | 365.5 |
| qwen3.6-36b | hard_003 | 1 | 28.1 | 33.9 |
| qwen3.6-36b | hard_004 | 1 | 39.2 | 45.5 |
| minicpm5-2b | hard_001 | 2 | 23.6 | 23.7 |
| minicpm5-2b | hard_002 | 3 | 42.4 | 42.4 |
| minicpm5-2b | hard_003 | 2 | 30.7 | 44.0 |
| minicpm5-2b | hard_004 | 5 | 142.4 | 161.3 |
| ministral-3-14b | hard_001 | 2 | 22.4 | 22.4 |
| ministral-3-14b | hard_002 | 2 | 23.6 | 23.6 |
| ministral-3-14b | hard_003 | 4 | 29.3 | 42.9 |
| ministral-3-14b | hard_004 | 2 | 21.3 | 21.3 |
