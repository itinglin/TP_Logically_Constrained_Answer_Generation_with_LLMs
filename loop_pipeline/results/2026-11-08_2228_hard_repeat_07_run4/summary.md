# Experiment 2026-11-08_2228_hard_repeat_07_run4

- **note**: Hard repeat T=0.7 run 4 of 5
- **wall-clock seconds**: 1208.2
- **started**: 2026-11-08T22:28:55+01:00
- **finished**: 2026-11-08T22:49:03+01:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hard_001', 'hard_002', 'hard_003', 'hard_004']

## 1. Outcome per case (rN = rounds used)

| model | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|
| qwen3.8-flash-next | failed (r5) | failed (r5) | failed (r5) | failed (r5) |
| qwen3.6-36b | solved (r2) | failed (r5) | solved (r2) | solved (r2) |
| minicpm5-2b | solved (r2) | UNSOLVABLE ok (r2) | solved (r2) | failed (r5) |
| ministral-3-14b | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r2) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 0/3 | 3 | 0 | - | 0/1 | 0 | 20/20 | 81920 | 7994 | 501 | 383 | 95.8 | 19.2 |
| qwen3.6-36b | 3/3 | 0 | 0 | 2.0 | 0/1 | 0 | 6/11 | 43875 | 13810 | 270 | 234 | 58.5 | 21.3 |
| minicpm5-2b | 2/3 | 1 | 0 | 2.0 | 1/1 | 0 | 7/11 | 85016 | 18254 | 305 | 281 | 70.1 | 25.5 |
| ministral-3-14b | 1/3 | 2 | 0 | 2.0 | 1/1 | 2 | 12/13 | 18814 | 6425 | 131 | 107 | 26.6 | 8.2 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 0/20 | 0 | 0 | 0 |
| qwen3.6-36b | 6/11 | 0 | 0 | 0 |
| minicpm5-2b | 9/11 | 2 | 1 | 0 |
| ministral-3-14b | 12/13 | 5 | 2 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_002 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_003 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_004 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.6-36b | hard_001 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.6-36b | hard_002 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_003 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_004 | 5 -> 0 (-2/+0) | Rule 3 x4, Rule 4 x1 |
| minicpm5-2b | hard_001 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| minicpm5-2b | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| minicpm5-2b | hard_003 | 34 -> 0 (-33/+0) | Rule 1 x12, Shelf Consistency x8, Rule 4 x7 |
| minicpm5-2b | hard_004 | 1 -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| ministral-3-14b | hard_001 | 1 -> UNSOLVABLE? (-1/+0) -> 10 (-0/+7) -> UNSOLVABLE? (-7/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x4, Rule 7 x4, Turtle syntax x1 |
| ministral-3-14b | hard_002 | UNSOLVABLE? -> 4 (-0/+3) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x2, Rule 4 x1, Topic Hierarchy Consistency x1 |
| ministral-3-14b | hard_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_004 | 4 -> 0 (-1/+0) | Topic Hierarchy Consistency x4 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 1 | 1 | 8 | - | - | 2765 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_001 | 2 | 1 | 8 | none | none | 3344 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_001 | 3 | 1 | 8 | none | none | 3923 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_001 | 4 | 1 | 8 | none | none | 4502 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_001 | 5 | 1 | 8 | none | none | 5081 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_002 | 1 | 1 | 8 | - | - | 2742 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_002 | 2 | 1 | 8 | none | none | 3317 | 4096 | 20.3 |
| qwen3.8-flash-next | hard_002 | 3 | 1 | 8 | none | none | 3892 | 4096 | 20.1 |
| qwen3.8-flash-next | hard_002 | 4 | 1 | 8 | none | none | 4467 | 4096 | 20.2 |
| qwen3.8-flash-next | hard_002 | 5 | 1 | 8 | none | none | 5042 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_003 | 1 | 1 | 8 | - | - | 2743 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_003 | 2 | 1 | 8 | none | none | 3321 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_003 | 3 | 1 | 8 | none | none | 3899 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_003 | 4 | 1 | 8 | none | none | 4477 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_003 | 5 | 1 | 8 | none | none | 5055 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_004 | 1 | 1 | 8 | - | - | 2727 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_004 | 2 | 1 | 8 | none | none | 3302 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_004 | 3 | 1 | 8 | none | none | 3877 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_004 | 4 | 1 | 8 | none | none | 4452 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_004 | 5 | 1 | 8 | none | none | 5027 | 4096 | 19.7 |
| qwen3.6-36b | hard_001 | 1 | 1 | 1 | - | - | 2729 | 11479 | 60.5 |
| qwen3.6-36b | hard_001 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 14359 | 1481 | 8.4 |
| qwen3.6-36b | hard_002 | 1 | 0 | 1 | - | - | 2706 | 10674 | 56.3 |
| qwen3.6-36b | hard_002 | 2 | 0 | 1 | none | none | 13589 | 2684 | 14.7 |
| qwen3.6-36b | hard_002 | 3 | 0 | 1 | none | none | 16476 | 5 | 0.4 |
| qwen3.6-36b | hard_002 | 4 | 0 | 1 | none | none | 16675 | 5 | 0.2 |
| qwen3.6-36b | hard_002 | 5 | 0 | 1 | none | none | 16874 | 5 | 0.2 |
| qwen3.6-36b | hard_003 | 1 | 1 | 2 | - | - | 2707 | 5803 | 30.4 |
| qwen3.6-36b | hard_003 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8690 | 1539 | 8.5 |
| qwen3.6-36b | hard_004 | 1 | 1 | 5 | - | - | 2691 | 7543 | 39.6 |
| qwen3.6-36b | hard_004 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 10536 | 2657 | 14.5 |
| minicpm5-2b | hard_001 | 1 | 1 | 1 | - | - | 2653 | 6865 | 22.0 |
| minicpm5-2b | hard_001 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3527 | 2300 | 7.5 |
| minicpm5-2b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2634 | 12492 | 40.4 |
| minicpm5-2b | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 2702 | 7571 | 24.1 |
| minicpm5-2b | hard_003 | 1 | 1 | 34 | - | - | 2629 | 4937 | 15.7 |
| minicpm5-2b | hard_003 | 2 | 1 | 0 | Book Consistency @ B2, Book Consistency @ B9, Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ B1 (+29 more) | none | 3776 | 11070 | 35.9 |
| minicpm5-2b | hard_004 | 1 | 0 | 1 | - | - | 2618 | 16384 | 53.3 |
| minicpm5-2b | hard_004 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 14803 | 3003 | 10.3 |
| minicpm5-2b | hard_004 | 3 | 0 | 1 | none | Turtle syntax @ - | 15026 | 16384 | 56.1 |
| minicpm5-2b | hard_004 | 4 | 0 | 1 | none | none | 31620 | 2005 | 7.7 |
| minicpm5-2b | hard_004 | 5 | 0 | 1 | none | none | 33793 | 2005 | 7.5 |
| ministral-3-14b | hard_001 | 1 | 0 | 1 | - | - | 2644 | 1187 | 6.7 |
| ministral-3-14b | hard_001 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4029 | 2337 | 13.1 |
| ministral-3-14b | hard_001 | 3 | 1 | 10 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S5, Rule 7 @ S1 (+3 more) | 6418 | 1130 | 6.4 |
| ministral-3-14b | hard_001 | 4 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S2, Rule 4 @ S5, Rule 7 @ S1 (+3 more) | none | 8080 | 419 | 2.6 |
| ministral-3-14b | hard_001 | 5 | 1 | UNSOLVABLE | none | none | 8551 | 979 | 5.7 |
| ministral-3-14b | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2619 | 1195 | 6.7 |
| ministral-3-14b | hard_002 | 2 | 1 | 4 | none | Rule 3 @ S5, Rule 4 @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3866 | 1773 | 9.9 |
| ministral-3-14b | hard_002 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S5, Rule 4 @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5889 | 1059 | 6.2 |
| ministral-3-14b | hard_002 | 4 | 1 | UNSOLVABLE | none | none | 7000 | 706 | 4.1 |
| ministral-3-14b | hard_003 | 1 | 1 | UNSOLVABLE? | - | - | 2620 | 2388 | 13.3 |
| ministral-3-14b | hard_003 | 2 | 1 | UNSOLVABLE | none | none | 5060 | 2184 | 12.3 |
| ministral-3-14b | hard_004 | 1 | 1 | 4 | - | - | 2604 | 2437 | 13.6 |
| ministral-3-14b | hard_004 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5326 | 1020 | 5.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hard_001 | 5 | 94.4 | 121.8 |
| qwen3.8-flash-next | hard_002 | 5 | 100.2 | 125.2 |
| qwen3.8-flash-next | hard_003 | 5 | 92.8 | 125.5 |
| qwen3.8-flash-next | hard_004 | 5 | 95.6 | 128.5 |
| qwen3.6-36b | hard_001 | 2 | 68.9 | 81.4 |
| qwen3.6-36b | hard_002 | 5 | 71.9 | 72.0 |
| qwen3.6-36b | hard_003 | 2 | 39.0 | 50.9 |
| qwen3.6-36b | hard_004 | 2 | 54.1 | 66.0 |
| minicpm5-2b | hard_001 | 2 | 29.5 | 41.6 |
| minicpm5-2b | hard_002 | 2 | 64.5 | 64.5 |
| minicpm5-2b | hard_003 | 2 | 51.6 | 63.6 |
| minicpm5-2b | hard_004 | 5 | 135.0 | 135.2 |
| ministral-3-14b | hard_001 | 5 | 34.5 | 41.4 |
| ministral-3-14b | hard_002 | 4 | 26.9 | 33.1 |
| ministral-3-14b | hard_003 | 2 | 25.6 | 25.6 |
| ministral-3-14b | hard_004 | 2 | 19.5 | 31.1 |
