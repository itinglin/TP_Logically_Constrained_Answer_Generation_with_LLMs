# Experiment 2026-11-08_2038_hard_repeat_03_run4

- **note**: Hard repeat T=0.3 run 4 of 5
- **wall-clock seconds**: 1324.5
- **started**: 2026-11-08T20:38:34+01:00
- **finished**: 2026-11-08T21:00:39+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | solved (r3) |
| qwen3.6-36b | solved (r2) | failed (r5) | solved (r2) | solved (r2) |
| minicpm5-2b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r4) | solved (r3) | failed (r5) |
| ministral-3-14b | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r5) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 1/3 | 2 | 0 | 3.0 | 0/1 | 0 | 17/18 | 73361 | 7896 | 410 | 317 | 79.3 | 17.6 |
| qwen3.6-36b | 3/3 | 0 | 0 | 2.0 | 0/1 | 0 | 6/11 | 56425 | 15293 | 341 | 301 | 75.2 | 27.3 |
| minicpm5-2b | 1/3 | 2 | 0 | 3.0 | 1/1 | 1 | 9/14 | 128826 | 13730 | 444 | 425 | 106.3 | 30.4 |
| ministral-3-14b | 2/3 | 1 | 2 | 1.0 | 1/1 | 1 | 9/9 | 18059 | 7340 | 129 | 104 | 25.9 | 11.5 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 1/18 | 0 | 0 | 0 |
| qwen3.6-36b | 6/11 | 0 | 0 | 0 |
| minicpm5-2b | 12/14 | 4 | 2 | 1 |
| ministral-3-14b | 9/9 | 3 | 2 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 1 (-3/+1) -> 0 (-1/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| qwen3.6-36b | hard_001 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 11 -> 0 (-3/+0) | Topic Hierarchy Consistency x6, Rule 3 x5 |
| qwen3.6-36b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| minicpm5-2b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> 8 (-0/+3) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| minicpm5-2b | hard_003 | UNSOLVABLE? -> 8 (-0/+3) -> 0 (-3/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| minicpm5-2b | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> 9 (-0/+6) -> UNSOLVABLE? (-6/+0) -> 6 (-0/+3) -> UNSOLVABLE (-3/+0) | Topic Hierarchy Consistency x6, Rule 3 x5, Rule 4 x3 |
| ministral-3-14b | hard_003 | 0 | - |
| ministral-3-14b | hard_004 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 16.8 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 17.1 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 16.9 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 16.8 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 17.2 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_004 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3302 | 4096 | 16.6 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 0 | Turtle syntax @ - | none | 4175 | 3729 | 15.2 |
| qwen3.6-36b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 9777 | 51.4 |
| qwen3.6-36b | hard_001 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 12635 | 4909 | 26.6 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 8891 | 46.8 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 11806 | 2556 | 13.9 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 14566 | 2556 | 14.0 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 17326 | 2556 | 14.1 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 20086 | 2556 | 14.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 11 | - | - | 2707 | 7777 | 40.7 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Rule 3 @ S5, Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11136 | 2959 | 16.1 |
| qwen3.6-36b | hard_004 | 1 | 1 | 4 | - | - | 2691 | 10431 | 54.9 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 13409 | 1457 | 8.2 |
| minicpm5-2b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 14725 | 48.7 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 2851 | 7528 | 24.5 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 12202 | 40.1 |
| minicpm5-2b | hard_002 | 2 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 2892 | 16384 | 54.5 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3445 | 9987 | 32.9 |
| minicpm5-2b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 3715 | 3234 | 10.5 |
| minicpm5-2b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2629 | 9312 | 30.4 |
| minicpm5-2b | hard_003 | 2 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 2822 | 16384 | 54.3 |
| minicpm5-2b | hard_003 | 3 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3378 | 7415 | 24.3 |
| minicpm5-2b | hard_004 | 1 | 0 | 1 | - | - | 2618 | 10510 | 34.5 |
| minicpm5-2b | hard_004 | 2 | 0 | 1 | none | none | 4946 | 14647 | 48.8 |
| minicpm5-2b | hard_004 | 3 | 0 | 1 | none | none | 7274 | 2166 | 7.2 |
| minicpm5-2b | hard_004 | 4 | 0 | 1 | none | none | 9602 | 2166 | 7.3 |
| minicpm5-2b | hard_004 | 5 | 0 | 1 | none | none | 11930 | 2166 | 7.3 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1827 | 10.3 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE | none | none | 4523 | 1258 | 7.2 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1731 | 9.7 |
| ministral-3-14b | hard_002 | 2 | 1 | 9 | none | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S2, Rule 4 @ S4 (+2 more) | 4402 | 1945 | 11.0 |
| ministral-3-14b | hard_002 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S2, Rule 4 @ S4 (+2 more) | none | 6842 | 2790 | 16.1 |
| ministral-3-14b | hard_002 | 4 | 1 | 6 | none | Rule 3 @ S5, Rule 4 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 9684 | 2010 | 11.8 |
| ministral-3-14b | hard_002 | 5 | 1 | UNSOLVABLE | Rule 3 @ S5, Rule 4 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 12061 | 1984 | 11.9 |
| ministral-3-14b | hard_003 | 1 | 1 | 0 | - | - | 2620 | 2161 | 12.1 |
| ministral-3-14b | hard_004 | 1 | 1 | 0 | - | - | 2604 | 2353 | 13.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 89.8 | 117.6 |
| qwen3.8-flash-next | hard_002 | 5 | 92.6 | 119.8 |
| qwen3.8-flash-next | hard_003 | 5 | 85.8 | 111.6 |
| qwen3.8-flash-next | hard_004 | 3 | 49.1 | 61.0 |
| qwen3.6-36b | hard_001 | 2 | 78.0 | 91.2 |
| qwen3.6-36b | hard_002 | 5 | 102.9 | 103.0 |
| qwen3.6-36b | hard_003 | 2 | 56.9 | 70.5 |
| qwen3.6-36b | hard_004 | 2 | 63.1 | 76.7 |
| minicpm5-2b | hard_001 | 2 | 73.2 | 73.3 |
| minicpm5-2b | hard_002 | 4 | 137.9 | 143.6 |
| minicpm5-2b | hard_003 | 3 | 108.9 | 121.6 |
| minicpm5-2b | hard_004 | 5 | 105.2 | 105.3 |
| ministral-3-14b | hard_001 | 2 | 17.5 | 17.5 |
| ministral-3-14b | hard_002 | 5 | 60.6 | 72.0 |
| ministral-3-14b | hard_003 | 1 | 12.1 | 19.6 |
| ministral-3-14b | hard_004 | 1 | 13.3 | 19.9 |
