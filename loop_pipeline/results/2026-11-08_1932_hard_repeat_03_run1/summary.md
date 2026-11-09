# Experiment 2026-11-08_1932_hard_repeat_03_run1

- **note**: Hard repeat T=0.3 run 1 of 5
- **wall-clock seconds**: 1202.9
- **started**: 2026-11-08T19:32:54+01:00
- **finished**: 2026-11-08T19:52:57+01:00
- **max_rounds**: 5
- **temperature**: 0.3
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | solved (r3) |
| qwen3.6-36b | solved (r2) | failed (r5) | solved (r1) | solved (r1) |
| minicpm5-2b | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| ministral-3-14b | solved (r5) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 1/3 | 2 | 0 | 3.0 | 0/1 | 0 | 17/18 | 73271 | 7868 | 356 | 307 | 76.6 | 17.0 |
| qwen3.6-36b | 3/3 | 0 | 2 | 1.3 | 0/1 | 0 | 4/9 | 47868 | 14534 | 275 | 258 | 64.5 | 28.7 |
| minicpm5-2b | 0/3 | 3 | 0 | - | 0/1 | 0 | 16/20 | 96217 | 9772 | 411 | 319 | 79.6 | 15.9 |
| ministral-3-14b | 2/3 | 1 | 1 | 3.0 | 1/1 | 1 | 13/13 | 19994 | 7392 | 161 | 115 | 28.8 | 8.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 1/18 | 0 | 0 | 0 |
| qwen3.6-36b | 4/9 | 0 | 0 | 0 |
| minicpm5-2b | 19/20 | 2 | 2 | 0 |
| ministral-3-14b | 13/13 | 4 | 3 | 2 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 1 (-3/+1) -> 0 (-1/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| qwen3.6-36b | hard_001 | 3 -> 0 (-2/+0) | Rule 7 x2, Topic Hierarchy Consistency x1 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 0 | - |
| qwen3.6-36b | hard_004 | 0 | - |
| minicpm5-2b | hard_001 | 22 -> 23 (-12/+12) -> 23 (-1/+1) -> 23 (-0/+0) -> 23 (-0/+0) | Rule 4 x60, Rule 1 x25, Rule 2 x15 |
| minicpm5-2b | hard_002 | 28 -> 28 (-0/+0) -> UNSOLVABLE? (-28/+0) -> 28 (-0/+28) -> 28 (-0/+0) | Rule 4 x48, Rule 1 x20, Rule 2 x16 |
| minicpm5-2b | hard_003 | 8 -> 2 (-2/+0) -> 6 (-0/+1) -> 3 (-1/+2) -> 3 (-0/+0) | Topic Hierarchy Consistency x14, Rule 3 x4, Rule 4 x2 |
| minicpm5-2b | hard_004 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> 5 (-0/+2) -> 1 (-2/+1) -> UNSOLVABLE? (-1/+0) -> 0 (-0/+0) | Rule 3 x4, Topic Hierarchy Consistency x1, Rule 4 x1 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | 0 | - |
| ministral-3-14b | hard_004 | UNSOLVABLE? -> 9 (-0/+2) -> 9 (-0/+0) -> 9 (-0/+0) -> UNSOLVABLE (-2/+0) | Topic Hierarchy Consistency x18, Rule 3 x9 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 17.5 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 17.6 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 17.3 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 17.0 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 14.3 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 16.7 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 14.7 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 16.4 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 16.9 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 16.8 |
| qwen3.8-flash-next | hard_004 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3302 | 4096 | 16.9 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 0 | Turtle syntax @ - | none | 3754 | 3639 | 14.6 |
| qwen3.6-36b | hard_001 | 1 | 1 | 3 | - | - | 2729 | 8630 | 45.4 |
| qwen3.6-36b | hard_001 | 2 | 1 | 0 | Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11584 | 9588 | 54.5 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 7917 | 42.0 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 10832 | 3061 | 16.5 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 14096 | 2264 | 12.3 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 16563 | 2264 | 12.5 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 19030 | 2264 | 12.5 |
| qwen3.6-36b | hard_003 | 1 | 1 | 0 | - | - | 2707 | 7880 | 41.2 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 4000 | 21.0 |
| minicpm5-2b | hard_001 | 1 | 1 | 22 | - | - | 2653 | 6420 | 20.9 |
| minicpm5-2b | hard_001 | 2 | 1 | 23 | Rule 4 @ B1, Rule 4 @ B10, Rule 4 @ B11, Rule 4 @ B12 (+8 more) | Rule 4 @ Book, Rule 4 @ Book10, Rule 4 @ Book11, Rule 4 @ Book12 (+8 more) | 3939 | 6534 | 21.4 |
| minicpm5-2b | hard_001 | 3 | 1 | 23 | Rule 4 @ Book | Rule 4 @ Book1 | 5285 | 765 | 2.7 |
| minicpm5-2b | hard_001 | 4 | 1 | 23 | none | none | 6636 | 765 | 2.8 |
| minicpm5-2b | hard_001 | 5 | 1 | 23 | none | none | 7987 | 765 | 2.7 |
| minicpm5-2b | hard_002 | 1 | 1 | 28 | - | - | 2634 | 12395 | 40.8 |
| minicpm5-2b | hard_002 | 2 | 1 | 28 | none | none | 5169 | 4955 | 16.4 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+24 more) | none | 7704 | 6002 | 20.1 |
| minicpm5-2b | hard_002 | 4 | 1 | 28 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+24 more) | 7883 | 2033 | 6.8 |
| minicpm5-2b | hard_002 | 5 | 1 | 28 | none | none | 10418 | 8524 | 28.8 |
| minicpm5-2b | hard_003 | 1 | 1 | 8 | - | - | 2629 | 16384 | 54.3 |
| minicpm5-2b | hard_003 | 2 | 1 | 2 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3185 | 6667 | 21.8 |
| minicpm5-2b | hard_003 | 3 | 1 | 6 | none | Rule 3 @ S6 | 3976 | 612 | 2.1 |
| minicpm5-2b | hard_003 | 4 | 1 | 3 | Rule 3 @ S6 | Rule 3 @ S3, Rule 4 @ S3 | 4963 | 665 | 2.3 |
| minicpm5-2b | hard_003 | 5 | 1 | 3 | none | none | 5825 | 665 | 2.4 |
| minicpm5-2b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2618 | 3698 | 12.0 |
| minicpm5-2b | hard_004 | 2 | 0 | 1 | none | Turtle syntax @ - | 2863 | 7976 | 26.0 |
| minicpm5-2b | hard_004 | 3 | 0 | 1 | none | none | 3546 | 9256 | 30.4 |
| minicpm5-2b | hard_004 | 4 | 0 | 1 | none | none | 4282 | 568 | 1.9 |
| minicpm5-2b | hard_004 | 5 | 0 | 1 | none | none | 5018 | 568 | 1.9 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1763 | 10.0 |
| ministral-3-14b | hard_001 | 2 | 1 | 5 | none | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4459 | 2023 | 11.5 |
| ministral-3-14b | hard_001 | 3 | 1 | 1 | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S3 | 6807 | 1379 | 8.1 |
| ministral-3-14b | hard_001 | 4 | 1 | UNSOLVABLE? | Rule 4 @ S3 | none | 8286 | 512 | 3.1 |
| ministral-3-14b | hard_001 | 5 | 1 | 0 | none | none | 8850 | 1829 | 10.7 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1786 | 10.1 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4457 | 852 | 4.9 |
| ministral-3-14b | hard_003 | 1 | 1 | 0 | - | - | 2620 | 2664 | 15.0 |
| ministral-3-14b | hard_004 | 1 | 1 | UNSOLVABLE? | - | - | 2604 | 2739 | 15.5 |
| ministral-3-14b | hard_004 | 2 | 1 | 9 | none | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 5395 | 1310 | 7.5 |
| ministral-3-14b | hard_004 | 3 | 1 | 9 | none | none | 7242 | 1325 | 7.8 |
| ministral-3-14b | hard_004 | 4 | 1 | 9 | none | none | 9104 | 1377 | 8.2 |
| ministral-3-14b | hard_004 | 5 | 1 | UNSOLVABLE | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11018 | 435 | 2.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 87.3 | 104.8 |
| qwen3.8-flash-next | hard_002 | 5 | 91.8 | 103.6 |
| qwen3.8-flash-next | hard_003 | 5 | 79.1 | 91.4 |
| qwen3.8-flash-next | hard_004 | 3 | 48.3 | 55.9 |
| qwen3.6-36b | hard_001 | 2 | 99.9 | 105.7 |
| qwen3.6-36b | hard_002 | 5 | 95.8 | 95.8 |
| qwen3.6-36b | hard_003 | 1 | 41.2 | 47.1 |
| qwen3.6-36b | hard_004 | 1 | 21.0 | 26.6 |
| minicpm5-2b | hard_001 | 5 | 50.5 | 88.8 |
| minicpm5-2b | hard_002 | 5 | 112.9 | 136.4 |
| minicpm5-2b | hard_003 | 5 | 83.0 | 113.4 |
| minicpm5-2b | hard_004 | 5 | 72.2 | 72.3 |
| ministral-3-14b | hard_001 | 5 | 43.5 | 63.0 |
| ministral-3-14b | hard_002 | 2 | 15.0 | 15.0 |
| ministral-3-14b | hard_003 | 1 | 15.0 | 21.6 |
| ministral-3-14b | hard_004 | 5 | 41.7 | 61.0 |
