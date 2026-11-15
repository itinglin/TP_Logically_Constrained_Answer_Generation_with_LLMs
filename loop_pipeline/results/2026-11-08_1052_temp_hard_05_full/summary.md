# Experiment 2026-11-08_1052_temp_hard_05_full

- **note**: Temp sensitivity hard-only T=0.5
- **wall-clock seconds**: 1173.3
- **started**: 2026-11-08T10:52:08+01:00
- **finished**: 2026-11-08T11:11:41+01:00
- **max_rounds**: 5
- **temperature**: 0.5
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | solved (r5) |
| qwen3.6-36b | failed (r5) | failed (r5) | solved (r2) | solved (r1) |
| minicpm5-2b | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r4) | failed (r5) | solved (r2) |
| ministral-3-14b | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE wrong (r5) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 1/3 | 2 | 0 | 5.0 | 0/1 | 0 | 18/20 | 81898 | 7961 | 502 | 362 | 90.5 | 18.1 |
| qwen3.6-36b | 2/3 | 1 | 1 | 1.5 | 0/1 | 0 | 3/13 | 39634 | 13834 | 233 | 214 | 53.5 | 16.5 |
| minicpm5-2b | 1/3 | 2 | 0 | 2.0 | 1/1 | 1 | 9/14 | 86585 | 9767 | 316 | 281 | 70.3 | 20.1 |
| ministral-3-14b | 1/3 | 2 | 0 | 2.0 | 1/1 | 2 | 11/13 | 17761 | 5850 | 122 | 100 | 25.1 | 7.7 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 1/20 | 0 | 0 | 0 |
| qwen3.6-36b | 3/13 | 0 | 0 | 0 |
| minicpm5-2b | 13/14 | 3 | 1 | 0 |
| ministral-3-14b | 12/13 | 5 | 3 | 1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 1 -> 8 (-1/+3) -> 8 (-0/+0) -> 1 (-3/+1) -> 0 (-1/+0) | Topic Hierarchy Consistency x12, Turtle syntax x2, Book Consistency x2 |
| qwen3.6-36b | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_004 | 0 | - |
| minicpm5-2b | hard_001 | 11 -> UNSOLVABLE? (-4/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x5, Rule 7 x3, Topic Hierarchy Consistency x2 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> 8 (-0/+3) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| minicpm5-2b | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| minicpm5-2b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |
| ministral-3-14b | hard_001 | UNSOLVABLE? -> 5 (-0/+4) -> UNSOLVABLE? (-4/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x2, Rule 4 x1, Rule 7 x1 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> 0 (-0/+0) | - |
| ministral-3-14b | hard_004 | 1 -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 31 (-1/+24) -> UNSOLVABLE (-24/+0) | Rule 4 x11, Topic Hierarchy Consistency x6, Rule 1 x5 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_004 | 1 | 0 | 1 | - | - | 2727 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3080 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3655 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_004 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 4230 | 4096 | 17.1 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 0 | Turtle syntax @ - | none | 5056 | 4074 | 17.1 |
| qwen3.6-36b | hard_001 | 1 | 0 | 1 | - | - | 2729 | 9568 | 50.3 |
| qwen3.6-36b | hard_001 | 2 | 0 | 1 | none | none | 12502 | 3631 | 19.7 |
| qwen3.6-36b | hard_001 | 3 | 0 | 1 | none | none | 16336 | 6 | 0.3 |
| qwen3.6-36b | hard_001 | 4 | 0 | 1 | none | none | 16537 | 3619 | 19.7 |
| qwen3.6-36b | hard_001 | 5 | 0 | 1 | none | none | 20359 | 6 | 0.3 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 8343 | 43.8 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 11258 | 2797 | 15.2 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 14258 | 5 | 0.3 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 14457 | 5 | 0.2 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 14656 | 5 | 0.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 6131 | 32.2 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9018 | 1239 | 6.9 |
| qwen3.6-36b | hard_004 | 1 | 1 | 0 | - | - | 2691 | 4279 | 24.9 |
| minicpm5-2b | hard_001 | 1 | 1 | 11 | - | - | 2653 | 5962 | 19.2 |
| minicpm5-2b | hard_001 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4134 | 3636 | 11.9 |
| minicpm5-2b | hard_001 | 3 | 1 | UNSOLVABLE | none | none | 4402 | 4467 | 14.4 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 13474 | 43.9 |
| minicpm5-2b | hard_002 | 2 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 2793 | 16384 | 53.6 |
| minicpm5-2b | hard_002 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3346 | 6400 | 20.8 |
| minicpm5-2b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 3587 | 7907 | 25.6 |
| minicpm5-2b | hard_003 | 1 | 0 | 1 | - | - | 2629 | 9813 | 31.6 |
| minicpm5-2b | hard_003 | 2 | 0 | 1 | none | none | 3348 | 8143 | 26.3 |
| minicpm5-2b | hard_003 | 3 | 0 | 1 | none | none | 4080 | 566 | 1.9 |
| minicpm5-2b | hard_003 | 4 | 0 | 1 | none | none | 4812 | 566 | 1.9 |
| minicpm5-2b | hard_003 | 5 | 0 | 1 | none | none | 5544 | 566 | 1.9 |
| minicpm5-2b | hard_004 | 1 | 1 | 4 | - | - | 2618 | 6713 | 21.8 |
| minicpm5-2b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3576 | 1988 | 6.5 |
| ministral-3-14b | hard_001 | 1 | 1 | UNSOLVABLE? | - | - | 2644 | 1217 | 6.9 |
| ministral-3-14b | hard_001 | 2 | 1 | 5 | none | Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3913 | 1398 | 7.8 |
| ministral-3-14b | hard_001 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5616 | 1134 | 6.5 |
| ministral-3-14b | hard_001 | 4 | 1 | UNSOLVABLE | none | none | 6802 | 2452 | 14.0 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1449 | 8.1 |
| ministral-3-14b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 4120 | 1617 | 9.0 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 1489 | 8.3 |
| ministral-3-14b | hard_003 | 2 | 1 | 0 | none | none | 4161 | 2110 | 11.8 |
| ministral-3-14b | hard_004 | 1 | 0 | 1 | - | - | 2604 | 1332 | 7.6 |
| ministral-3-14b | hard_004 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4125 | 282 | 1.6 |
| ministral-3-14b | hard_004 | 3 | 0 | 1 | none | Turtle syntax @ - | 4459 | 1965 | 11.0 |
| ministral-3-14b | hard_004 | 4 | 1 | 31 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+20 more) | 6579 | 817 | 4.7 |
| ministral-3-14b | hard_004 | 5 | 1 | UNSOLVABLE | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+20 more) | none | 8028 | 499 | 3.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 92.5 | 125.3 |
| qwen3.8-flash-next | hard_002 | 5 | 94.1 | 129.5 |
| qwen3.8-flash-next | hard_003 | 5 | 87.6 | 134.1 |
| qwen3.8-flash-next | hard_004 | 5 | 87.7 | 113.6 |
| qwen3.6-36b | hard_001 | 5 | 90.3 | 90.4 |
| qwen3.6-36b | hard_002 | 5 | 59.8 | 59.8 |
| qwen3.6-36b | hard_003 | 2 | 39.1 | 51.5 |
| qwen3.6-36b | hard_004 | 1 | 24.9 | 30.9 |
| minicpm5-2b | hard_001 | 3 | 45.5 | 52.0 |
| minicpm5-2b | hard_002 | 4 | 143.8 | 151.3 |
| minicpm5-2b | hard_003 | 5 | 63.5 | 63.7 |
| minicpm5-2b | hard_004 | 2 | 28.2 | 48.5 |
| ministral-3-14b | hard_001 | 4 | 35.2 | 43.4 |
| ministral-3-14b | hard_002 | 2 | 17.1 | 17.1 |
| ministral-3-14b | hard_003 | 2 | 20.1 | 25.9 |
| ministral-3-14b | hard_004 | 5 | 27.9 | 35.1 |
