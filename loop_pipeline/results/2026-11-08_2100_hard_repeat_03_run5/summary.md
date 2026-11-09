# Experiment 2026-11-08_2100_hard_repeat_03_run5

- **note**: Hard repeat T=0.3 run 5 of 5
- **wall-clock seconds**: 1318.2
- **started**: 2026-11-08T21:00:47+01:00
- **finished**: 2026-11-08T21:22:45+01:00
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
| minicpm5-2b | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r4) | failed (r5) | solved (r3) |
| ministral-3-14b | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | solved (r2) | solved (r4) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 20/20 | 81920 | 7994 | 433 | 352 | 88.0 | 17.6 |
| qwen3.6-36b | 2/3 | 1 | 1 | 1.5 | 0/1 | 0 | 4/13 | 46088 | 14366 | 256 | 245 | 61.3 | 18.9 |
| minicpm5-2b | 1/3 | 2 | 0 | 3.0 | 1/1 | 1 | 10/16 | 143993 | 13496 | 482 | 474 | 118.5 | 29.6 |
| ministral-3-14b | 2/3 | 1 | 0 | 3.0 | 1/1 | 1 | 12/13 | 22365 | 7577 | 147 | 128 | 32.0 | 9.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 0/20 | 0 | 0 | 0 |
| qwen3.6-36b | 4/13 | 0 | 0 | 0 |
| minicpm5-2b | 14/16 | 5 | 3 | 1 |
| ministral-3-14b | 12/13 | 3 | 2 | 1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.6-36b | hard_001 | 8 -> 1 (-3/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x4, Turtle syntax x4, Rule 3 x3 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 12 -> 0 (-4/+0) | Rule 3 x6, Topic Hierarchy Consistency x6 |
| qwen3.6-36b | hard_004 | 0 | - |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> 8 (-0/+3) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| minicpm5-2b | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | hard_004 | 12 -> UNSOLVABLE? (-3/+0) -> 0 (-0/+0) | Topic Hierarchy Consistency x8, Book Consistency x2, Shelf Consistency x2 |
| ministral-3-14b | hard_001 | 14 -> UNSOLVABLE? (-4/+0) -> 15 (-0/+3) -> 14 (-1/+0) -> UNSOLVABLE (-2/+0) | Rule 3 x23, Topic Hierarchy Consistency x18, Rule 4 x1 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | 1 -> 0 (-1/+0) | Book Consistency x1 |
| ministral-3-14b | hard_004 | 1 -> UNSOLVABLE? (-1/+0) -> 4 (-0/+1) -> 0 (-1/+0) | Topic Hierarchy Consistency x4, Turtle syntax x1 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 17.5 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 16.7 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 16.6 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 13.9 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 14.4 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 16.9 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 4452 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | none | none | 5027 | 4096 | 17.7 |
| qwen3.6-36b | hard_001 | 1 | 1 | 8 | - | - | 2729 | 8044 | 42.2 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | Rule 3 @ S1, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 11260 | 6267 | 33.8 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 17730 | 5 | 0.3 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 17929 | 5 | 0.2 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 18128 | 5 | 0.2 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 8510 | 44.6 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 11425 | 2004 | 10.9 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 13633 | 5 | 0.3 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 13832 | 2011 | 10.9 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 16047 | 2011 | 11.1 |
| qwen3.6-36b | hard_003 | 1 | 1 | 12 | - | - | 2707 | 6439 | 33.6 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 3 @ S1, Rule 3 @ S5, Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9852 | 3500 | 18.8 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 7282 | 38.1 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 8092 | 26.5 |
| minicpm5-2b | hard_001 | 2 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 2989 | 16384 | 54.2 |
| minicpm5-2b | hard_001 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3545 | 13032 | 43.2 |
| minicpm5-2b | hard_001 | 4 | 1 | UNSOLVABLE | none | none | 3613 | 12250 | 40.3 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 10830 | 35.4 |
| minicpm5-2b | hard_002 | 2 | 0 | 1 | none | Turtle syntax @ - | 2877 | 16384 | 54.2 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3375 | 7030 | 22.9 |
| minicpm5-2b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 3687 | 6910 | 22.5 |
| minicpm5-2b | hard_003 | 1 | 0 | 1 | - | - | 2629 | 11014 | 36.0 |
| minicpm5-2b | hard_003 | 2 | 0 | 1 | none | none | 4868 | 6192 | 20.3 |
| minicpm5-2b | hard_003 | 3 | 0 | 1 | none | none | 7098 | 3886 | 12.9 |
| minicpm5-2b | hard_003 | 4 | 0 | 1 | none | none | 9265 | 2020 | 6.8 |
| minicpm5-2b | hard_003 | 5 | 0 | 1 | none | none | 11432 | 2020 | 6.8 |
| minicpm5-2b | hard_004 | 1 | 1 | 12 | - | - | 2618 | 9924 | 32.6 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4077 | 10673 | 35.1 |
| minicpm5-2b | hard_004 | 3 | 1 | 0 | none | none | 4575 | 7352 | 24.1 |
| ministral-3-14b | hard_001 | 1 | 1 | 14 | - | - | 2644 | 3147 | 17.9 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6567 | 1274 | 7.3 |
| ministral-3-14b | hard_001 | 3 | 1 | 15 | none | Book Consistency @ B12, Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7893 | 2162 | 12.5 |
| ministral-3-14b | hard_001 | 4 | 1 | 14 | Book Consistency @ B12 | none | 10876 | 2812 | 16.6 |
| ministral-3-14b | hard_001 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 14477 | 396 | 2.5 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 2213 | 12.4 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4884 | 1851 | 10.5 |
| ministral-3-14b | hard_003 | 1 | 1 | 1 | - | - | 2620 | 2214 | 12.4 |
| ministral-3-14b | hard_003 | 2 | 1 | 0 | Book Consistency @ B4 | none | 4934 | 1772 | 10.1 |
| ministral-3-14b | hard_004 | 1 | 0 | 1 | - | - | 2604 | 1523 | 8.5 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4330 | 580 | 3.3 |
| ministral-3-14b | hard_004 | 3 | 1 | 4 | none | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4962 | 1482 | 8.4 |
| ministral-3-14b | hard_004 | 4 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6729 | 939 | 5.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 91.4 | 120.2 |
| qwen3.8-flash-next | hard_002 | 5 | 93.2 | 122.3 |
| qwen3.8-flash-next | hard_003 | 5 | 82.2 | 94.3 |
| qwen3.8-flash-next | hard_004 | 5 | 85.1 | 96.2 |
| qwen3.6-36b | hard_001 | 5 | 76.8 | 79.7 |
| qwen3.6-36b | hard_002 | 5 | 77.8 | 77.8 |
| qwen3.6-36b | hard_003 | 2 | 52.4 | 58.0 |
| qwen3.6-36b | hard_004 | 1 | 38.1 | 40.7 |
| minicpm5-2b | hard_001 | 4 | 164.2 | 166.6 |
| minicpm5-2b | hard_002 | 4 | 135.1 | 135.1 |
| minicpm5-2b | hard_003 | 5 | 82.8 | 83.0 |
| minicpm5-2b | hard_004 | 3 | 91.8 | 96.9 |
| ministral-3-14b | hard_001 | 5 | 56.8 | 65.2 |
| ministral-3-14b | hard_002 | 2 | 22.9 | 23.0 |
| ministral-3-14b | hard_003 | 2 | 22.5 | 27.8 |
| ministral-3-14b | hard_004 | 4 | 25.7 | 30.8 |
