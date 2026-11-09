# Experiment 2026-11-08_2122_hard_repeat_07_run1

- **note**: Hard repeat T=0.7 run 1 of 5
- **wall-clock seconds**: 1067.4
- **started**: 2026-11-08T21:22:55+01:00
- **finished**: 2026-11-08T21:40:43+01:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | solved (r3) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r2) | solved (r2) |
| minicpm5-2b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r1) | failed (r5) |
| ministral-3-14b | solved (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE wrong (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 1/3 | 2 | 0 | 3.0 | 0/1 | 0 | 17/18 | 73717 | 7890 | 381 | 340 | 85.1 | 18.9 |
| qwen3.6-36b | 2/3 | 1 | 0 | 2.0 | 0/1 | 0 | 4/14 | 57203 | 17256 | 345 | 309 | 77.2 | 22.1 |
| minicpm5-2b | 1/3 | 2 | 1 | 1.0 | 1/1 | 1 | 6/10 | 69688 | 10204 | 235 | 224 | 56.0 | 22.4 |
| ministral-3-14b | 2/3 | 1 | 0 | 2.0 | 1/1 | 1 | 8/8 | 11623 | 5025 | 105 | 66 | 16.5 | 8.2 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 1/18 | 0 | 0 | 0 |
| qwen3.6-36b | 5/14 | 0 | 0 | 0 |
| minicpm5-2b | 10/10 | 3 | 1 | 0 |
| ministral-3-14b | 8/8 | 2 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 1 (-3/+1) -> 0 (-1/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | 21 -> 1 (-7/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x8, Rule 3 x7, Turtle syntax x4 |
| qwen3.6-36b | hard_003 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_004 | 13 -> 0 (-2/+0) | Rule 3 x12, Rule 4 x1 |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 0 | - |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| ministral-3-14b | hard_001 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 20.4 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_004 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3302 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 0 | Turtle syntax @ - | none | 3699 | 4085 | 17.9 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 10454 | 55.1 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 13392 | 2451 | 13.7 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 16046 | 2451 | 13.4 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 18700 | 6 | 0.3 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 18901 | 2451 | 13.5 |
| qwen3.6-36b | hard_002 | 1 | 1 | 21 | - | - | 2706 | 12197 | 64.1 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 2 @ Book10, Rule 3 @ Shelf4, Rule 3 @ Shelf5 (+3 more) | Turtle syntax @ - | 16004 | 6593 | 36.2 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 22804 | 5 | 0.4 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 23003 | 5 | 0.3 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 23202 | 5 | 0.4 |
| qwen3.6-36b | hard_003 | 1 | 0 | 1 | - | - | 2707 | 7946 | 41.6 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Turtle syntax @ - | none | 10816 | 2680 | 14.5 |
| qwen3.6-36b | hard_004 | 1 | 1 | 13 | - | - | 2691 | 7297 | 40.7 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 10685 | 2662 | 14.5 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 3655 | 11.7 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 2960 | 11796 | 38.0 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 7389 | 23.6 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2825 | 9961 | 31.9 |
| minicpm5-2b | hard_003 | 1 | 1 | 0 | - | - | 2629 | 12742 | 41.0 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 10371 | 33.3 |
| minicpm5-2b | hard_004 | 2 | 0 | 1 | none | Turtle syntax @ - | 2795 | 7432 | 23.7 |
| minicpm5-2b | hard_004 | 3 | 0 | 1 | none | none | 3658 | 5170 | 16.6 |
| minicpm5-2b | hard_004 | 4 | 0 | 1 | none | none | 4412 | 586 | 2.0 |
| minicpm5-2b | hard_004 | 5 | 0 | 1 | none | none | 5166 | 586 | 2.0 |
| ministral-3-14b | hard_001 | 1 | 1 | 1 | - | - | 2644 | 2961 | 16.6 |
| ministral-3-14b | hard_001 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5729 | 827 | 4.8 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1147 | 6.5 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3818 | 1468 | 8.2 |
| ministral-3-14b | hard_003 | 1 | 1 | 2 | - | - | 2620 | 1951 | 10.8 |
| ministral-3-14b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4747 | 1096 | 6.3 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 1143 | 6.8 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE | none | none | 3799 | 1030 | 5.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 95.3 | 107.7 |
| qwen3.8-flash-next | hard_002 | 5 | 97.8 | 109.1 |
| qwen3.8-flash-next | hard_003 | 5 | 92.4 | 104.2 |
| qwen3.8-flash-next | hard_004 | 3 | 54.9 | 59.8 |
| qwen3.6-36b | hard_001 | 5 | 96.1 | 96.2 |
| qwen3.6-36b | hard_002 | 5 | 101.3 | 110.2 |
| qwen3.6-36b | hard_003 | 2 | 56.1 | 67.2 |
| qwen3.6-36b | hard_004 | 2 | 55.2 | 71.8 |
| minicpm5-2b | hard_001 | 2 | 49.7 | 49.7 |
| minicpm5-2b | hard_002 | 2 | 55.6 | 55.6 |
| minicpm5-2b | hard_003 | 1 | 41.0 | 52.1 |
| minicpm5-2b | hard_004 | 5 | 77.5 | 77.7 |
| ministral-3-14b | hard_001 | 2 | 21.4 | 42.0 |
| ministral-3-14b | hard_002 | 2 | 14.7 | 14.7 |
| ministral-3-14b | hard_003 | 2 | 17.2 | 36.0 |
| ministral-3-14b | hard_004 | 2 | 12.6 | 12.7 |
