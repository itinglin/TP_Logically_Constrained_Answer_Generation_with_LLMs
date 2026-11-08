# Experiment 2026-11-07_2212_temp_hard_03_full

- **note**: Temp sensitivity hard-only T=0.3
- **wall-clock seconds**: 1548.4
- **started**: 2026-11-07T22:12:40+01:00
- **finished**: 2026-11-07T22:38:28+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b | failed (r5) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) |
| minicpm5-2b | solved (r4) | UNSOLVABLE ok (r2) | failed (r5) | solved (r3) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r5) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 18/20 | 81526 | 7937 | 554 | 350 | 87.4 | 17.5 |
| qwen3.6-36b | 2/3 | 1 | 1 | 1.5 | 1/1 | 0 | 5/10 | 65506 | 19206 | 388 | 353 | 88.3 | 35.3 |
| minicpm5-2b | 2/3 | 1 | 0 | 3.5 | 1/1 | 0 | 9/14 | 111457 | 12696 | 458 | 370 | 92.4 | 26.4 |
| ministral-3-14b | 1/3 | 2 | 0 | 5.0 | 1/1 | 2 | 11/11 | 18780 | 7396 | 147 | 108 | 27.0 | 9.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 1/20 | 0 | 0 | 0 |
| qwen3.6-36b | 5/10 | 1 | 0 | 0 |
| minicpm5-2b | 13/14 | 1 | 0 | 0 |
| ministral-3-14b | 11/11 | 5 | 2 | 2 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 1 -> 8 (-1/+3) -> 8 (-0/+0) -> 1 (-3/+1) -> 13 (-1/+2) | Topic Hierarchy Consistency x12, Rule 3 x12, Turtle syntax x2 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_004 | 0 | - |
| minicpm5-2b | hard_001 | 8 -> 8 (-2/+0) -> 6 (-1/+3) -> 0 (-5/+0) | Topic Hierarchy Consistency x8, Shelf Consistency x5, Book Consistency x3 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | hard_004 | 4 -> 7 (-1/+2) -> 0 (-2/+0) | Rule 3 x6, Topic Hierarchy Consistency x4, Rule 4 x1 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> 5 (-0/+3) -> UNSOLVABLE? (-3/+0) -> 1 (-0/+1) -> 0 (-1/+0) | Rule 3 x2, Topic Hierarchy Consistency x2, Rule 2 x1 |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 15.1 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 17.2 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_004 | 1 | 0 | 1 | - | - | 2727 | 4096 | 16.8 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3190 | 4096 | 16.9 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3765 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_004 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 4340 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 13 | Turtle syntax @ - | Rule 3 @ S1, Rule 4 @ S1 | 4613 | 3702 | 15.0 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 10119 | 53.2 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 13053 | 6614 | 35.8 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 19872 | 6662 | 36.6 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 26739 | 6662 | 37.3 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 33606 | 6662 | 37.9 |
| qwen3.6-36b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2706 | 10908 | 57.2 |
| qwen3.6-36b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 13670 | 2914 | 15.9 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 5893 | 30.8 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8780 | 2842 | 15.4 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 6230 | 32.7 |
| minicpm5-2b | hard_001 | 1 | 1 | 8 | - | - | 2653 | 6550 | 21.4 |
| minicpm5-2b | hard_001 | 2 | 1 | 8 | Rule 3 @ Shelf3, Rule 7 @ Shelf1 | none | 3917 | 16384 | 54.7 |
| minicpm5-2b | hard_001 | 3 | 1 | 6 | Book Consistency @ http://example.org/problem#BookPresenceCheck | Rule 6 @ B2, Rule 6 @ B3, Rule 6 @ B4 | 4473 | 11303 | 37.6 |
| minicpm5-2b | hard_001 | 4 | 1 | 0 | Rule 6 @ B2, Rule 6 @ B3, Rule 6 @ B4, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck (+1 more) | none | 5750 | 3822 | 12.8 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 8205 | 27.0 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2845 | 7068 | 23.1 |
| minicpm5-2b | hard_003 | 1 | 0 | 1 | - | - | 2629 | 7544 | 24.6 |
| minicpm5-2b | hard_003 | 2 | 0 | 1 | none | none | 4236 | 9417 | 31.1 |
| minicpm5-2b | hard_003 | 3 | 0 | 1 | none | none | 6563 | 12176 | 40.8 |
| minicpm5-2b | hard_003 | 4 | 0 | 1 | none | none | 7534 | 811 | 2.8 |
| minicpm5-2b | hard_003 | 5 | 0 | 1 | none | none | 8505 | 2014 | 7.0 |
| minicpm5-2b | hard_004 | 1 | 1 | 4 | - | - | 2618 | 14471 | 47.7 |
| minicpm5-2b | hard_004 | 2 | 1 | 7 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S4, Rule 4 @ S4 | 4788 | 5975 | 19.8 |
| minicpm5-2b | hard_004 | 3 | 1 | 0 | Rule 3 @ S4, Rule 4 @ S4 | none | 7135 | 5717 | 19.2 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1783 | 10.1 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 4479 | 1093 | 6.2 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1454 | 8.2 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4125 | 1009 | 5.8 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 4183 | 23.6 |
| ministral-3-14b | hard_003 | 2 | 1 | 5 | none | Rule 2 @ B1, Rule 3 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 6855 | 1950 | 11.2 |
| ministral-3-14b | hard_003 | 3 | 1 | UNSOLVABLE? | Rule 2 @ B1, Rule 3 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9100 | 1877 | 11.2 |
| ministral-3-14b | hard_003 | 4 | 1 | 1 | none | Shelf Consistency @ S4 | 11029 | 1275 | 7.6 |
| ministral-3-14b | hard_003 | 5 | 1 | 0 | Shelf Consistency @ S4 | none | 12405 | 1172 | 7.2 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1445 | 8.2 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 4101 | 1539 | 8.7 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 88.7 | 146.9 |
| qwen3.8-flash-next | hard_002 | 5 | 91.8 | 146.3 |
| qwen3.8-flash-next | hard_003 | 5 | 84.6 | 141.6 |
| qwen3.8-flash-next | hard_004 | 5 | 84.5 | 119.3 |
| qwen3.6-36b | hard_001 | 5 | 201.0 | 201.1 |
| qwen3.6-36b | hard_002 | 2 | 73.2 | 73.2 |
| qwen3.6-36b | hard_003 | 2 | 46.2 | 68.7 |
| qwen3.6-36b | hard_004 | 1 | 32.7 | 45.4 |
| minicpm5-2b | hard_001 | 4 | 126.6 | 177.4 |
| minicpm5-2b | hard_002 | 2 | 50.0 | 50.0 |
| minicpm5-2b | hard_003 | 5 | 106.2 | 106.3 |
| minicpm5-2b | hard_004 | 3 | 86.7 | 124.2 |
| ministral-3-14b | hard_001 | 2 | 16.4 | 16.4 |
| ministral-3-14b | hard_002 | 2 | 13.9 | 14.0 |
| ministral-3-14b | hard_003 | 5 | 60.8 | 99.2 |
| ministral-3-14b | hard_004 | 2 | 17.0 | 17.0 |
