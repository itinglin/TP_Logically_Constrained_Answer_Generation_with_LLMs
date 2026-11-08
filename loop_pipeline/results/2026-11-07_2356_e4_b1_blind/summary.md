# Experiment 2026-11-07_2356_e4_b1_blind

- **started**: 2026-11-07T23:56:04+01:00
- **wall-clock seconds**: 6766.2
- **finished**: 2026-11-08T01:48:51+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: blind
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r3) | solved (r6) | UNSOLVABLE ok (r2) | solved (r5) | failed (r7) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r8) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r5) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r10) | solved (r10) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r6) | solved (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) |
| ministral-3-14b | UNSOLVABLE ok (r2) | solved (r9) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r10) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r10) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| qwen3.6-36b | failed (r4) | solved (r4) | solved (r6) | failed (r1) | solved (r6) | solved (r8) | failed (r3) | failed (r7) | failed (r7) | solved (r3) | failed (r5) | failed (r8) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 3/6 | 3 | 0 | 4.7 | 6/6 | 0 | 46/49 | 146599 | 5982 | 820 | 676 | 56.3 | 13.8 |
| gemma4-12b | 5/6 | 1 | 0 | 7.0 | 6/6 | 1 | 50/50 | 53224 | 6687 | 788 | 586 | 48.8 | 11.7 |
| ministral-3-14b | 1/6 | 5 | 0 | 9.0 | 6/6 | 4 | 46/49 | 59819 | 7806 | 452 | 348 | 29.0 | 7.1 |
| qwen3.6-36b | 5/6 | 1 | 0 | 5.4 | 0/6 | 0 | 34/62 | 160843 | 11728 | 1062 | 872 | 72.7 | 14.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 28/49 | 7 | 1 | 0 |
| gemma4-12b | 50/50 | 7 | 0 | 0 |
| ministral-3-14b | 46/49 | 17 | 8 | 4 |
| qwen3.6-36b | 36/62 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 2 (-0/+2) -> 0 (-2/+0) -> 0 (-0/+0) | Book Consistency x1, Shelf Consistency x1 |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | 1 -> 0 (-1/+0) -> 2 (-0/+2) -> 1 (-2/+1) -> 0 (-1/+0) | Turtle syntax x2, Book Consistency x1, Shelf Consistency x1 |
| qwen3.8-flash-next | medium_010 | 0 -> 2 (-0/+2) -> 2 (-0/+0) -> 2 (-0/+0) -> 0 (-2/+0) -> 2 (-0/+2) -> 2 (-0/+0) | Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_016 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 0 (-3/+0) -> 8 (-0/+3) -> 0 (-3/+0) -> 1 (-0/+1) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_018 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 0 (-3/+0) -> 8 (-0/+3) | Topic Hierarchy Consistency x24, Book Consistency x4, Shelf Consistency x4 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE? -> 8 (-0/+3) -> 8 (-0/+0) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x12, Book Consistency x2, Shelf Consistency x2 |
| gemma4-12b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | easy_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | medium_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_016 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | hard_018 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x1 |
| ministral-3-14b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_009 | 0 -> UNSOLVABLE? (-0/+0) -> 0 (-0/+0) -> UNSOLVABLE? (-0/+0) -> 0 (-0/+0) -> UNSOLVABLE? (-0/+0) -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> 0 (-0/+0) | Book Consistency x1 |
| ministral-3-14b | easy_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | UNSOLVABLE? -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> UNSOLVABLE? (-0/+0) -> 10 (-0/+6) -> UNSOLVABLE? (-6/+0) -> 2 (-0/+2) -> 2 (-2/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x6, Shelf Consistency x6, Rule 4 x1 |
| ministral-3-14b | medium_010 | 2 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x2 |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | 1 -> 2 (-1/+1) -> 1 (-1/+1) -> 5 (-1/+2) -> 12 (-1/+3) -> 5 (-1/+0) -> 1 (-3/+1) -> UNSOLVABLE? (-1/+0) -> 5 (-0/+3) -> 1 (-3/+1) | Topic Hierarchy Consistency x15, Rule 3 x9, Turtle syntax x3 |
| ministral-3-14b | hard_018 | 5 -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x2, Rule 7 x2, Rule 4 x1 |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| qwen3.6-36b | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | easy_020 | 1 | Turtle syntax x1 |
| qwen3.6-36b | medium_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | medium_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x7 |
| qwen3.6-36b | hard_016 | 3 -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) | Topic Hierarchy Consistency x21 |
| qwen3.6-36b | hard_018 | 0 -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x8 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 2462 | 12.2 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2393 | 734 | 4.1 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 2513 | 11.4 |
| qwen3.8-flash-next | easy_009 | 2 | 1 | 0 | none | none | 2603 | 1145 | 5.4 |
| qwen3.8-flash-next | easy_009 | 3 | 1 | 0 | none | none | 2877 | 3151 | 15.4 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 1589 | 7.2 |
| qwen3.8-flash-next | easy_010 | 2 | 1 | 0 | none | none | 2512 | 954 | 4.5 |
| qwen3.8-flash-next | easy_010 | 3 | 1 | 0 | none | none | 2811 | 2227 | 10.4 |
| qwen3.8-flash-next | easy_010 | 4 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3110 | 4096 | 20.5 |
| qwen3.8-flash-next | easy_010 | 5 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3147 | 1121 | 5.5 |
| qwen3.8-flash-next | easy_010 | 6 | 1 | 0 | none | none | 3446 | 1078 | 5.3 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 1567 | 8.5 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2417 | 1439 | 7.1 |
| qwen3.8-flash-next | medium_009 | 1 | 0 | 1 | - | - | 2597 | 4096 | 18.4 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 0 | Turtle syntax @ - | none | 2715 | 3843 | 17.3 |
| qwen3.8-flash-next | medium_009 | 3 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3258 | 4096 | 18.9 |
| qwen3.8-flash-next | medium_009 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Turtle syntax @ - | 3295 | 4096 | 18.1 |
| qwen3.8-flash-next | medium_009 | 5 | 1 | 0 | Turtle syntax @ - | none | 3414 | 3334 | 15.0 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3388 | 15.5 |
| qwen3.8-flash-next | medium_010 | 2 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3045 | 4096 | 19.5 |
| qwen3.8-flash-next | medium_010 | 3 | 1 | 2 | none | none | 3082 | 4096 | 19.1 |
| qwen3.8-flash-next | medium_010 | 4 | 1 | 2 | none | none | 3119 | 4096 | 20.3 |
| qwen3.8-flash-next | medium_010 | 5 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3156 | 1530 | 5.5 |
| qwen3.8-flash-next | medium_010 | 6 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3822 | 4096 | 19.2 |
| qwen3.8-flash-next | medium_010 | 7 | 1 | 2 | none | none | 3859 | 4096 | 18.9 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 1817 | 8.9 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2762 | 1458 | 7.0 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 747 | 3.6 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2735 | 475 | 2.4 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 2796 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 8 | none | none | 2833 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 8 | none | none | 2870 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 2907 | 3996 | 15.3 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3938 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_016 | 7 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3975 | 1696 | 5.8 |
| qwen3.8-flash-next | hard_016 | 8 | 0 | 1 | none | Turtle syntax @ - | 4756 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 2832 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 2869 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 2906 | 4062 | 14.3 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4142 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 2245 | 10.6 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3085 | 2416 | 11.8 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 3121 | 14.6 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3068 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_020 | 3 | 1 | 8 | none | none | 3105 | 4096 | 19.9 |
| qwen3.8-flash-next | hard_020 | 4 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3142 | 3946 | 18.4 |
| qwen3.8-flash-next | hard_020 | 5 | 1 | UNSOLVABLE | none | none | 3456 | 2529 | 12.6 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 5530 | 57.9 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 7763 | 623 | 7.4 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 702 | 7.6 |
| gemma4-12b | easy_009 | 2 | 1 | 0 | none | none | 2907 | 579 | 6.0 |
| gemma4-12b | easy_009 | 3 | 1 | 0 | none | none | 3507 | 554 | 6.0 |
| gemma4-12b | easy_009 | 4 | 1 | 0 | none | none | 4082 | 565 | 6.4 |
| gemma4-12b | easy_010 | 1 | 1 | UNSOLVABLE? | - | - | 2191 | 780 | 8.0 |
| gemma4-12b | easy_010 | 2 | 1 | UNSOLVABLE | none | none | 3028 | 492 | 5.7 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 1132 | 11.5 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3386 | 398 | 4.5 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 2145 | 22.2 |
| gemma4-12b | medium_009 | 2 | 1 | 0 | none | none | 4720 | 872 | 9.5 |
| gemma4-12b | medium_009 | 3 | 1 | 0 | none | none | 5613 | 865 | 9.6 |
| gemma4-12b | medium_009 | 4 | 1 | 0 | none | none | 6499 | 575 | 6.5 |
| gemma4-12b | medium_009 | 5 | 1 | 0 | none | none | 7095 | 575 | 6.5 |
| gemma4-12b | medium_009 | 6 | 1 | 0 | none | none | 7691 | 575 | 6.6 |
| gemma4-12b | medium_009 | 7 | 1 | 0 | none | none | 8287 | 575 | 6.7 |
| gemma4-12b | medium_009 | 8 | 1 | 0 | none | none | 8883 | 575 | 6.7 |
| gemma4-12b | medium_009 | 9 | 1 | 0 | none | none | 9479 | 575 | 7.5 |
| gemma4-12b | medium_009 | 10 | 1 | 0 | none | none | 10075 | 575 | 6.9 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1841 | 19.1 |
| gemma4-12b | medium_010 | 2 | 1 | 0 | none | none | 4391 | 746 | 8.0 |
| gemma4-12b | medium_010 | 3 | 1 | 0 | none | none | 5158 | 776 | 8.5 |
| gemma4-12b | medium_010 | 4 | 1 | 0 | none | none | 5955 | 669 | 7.5 |
| gemma4-12b | medium_010 | 5 | 1 | 0 | none | none | 6645 | 696 | 7.8 |
| gemma4-12b | medium_010 | 6 | 1 | 0 | none | none | 7362 | 449 | 5.4 |
| gemma4-12b | medium_010 | 7 | 1 | 0 | none | none | 7832 | 801 | 9.1 |
| gemma4-12b | medium_010 | 8 | 1 | 0 | none | none | 8654 | 449 | 5.3 |
| gemma4-12b | medium_010 | 9 | 1 | 0 | none | none | 9124 | 449 | 5.6 |
| gemma4-12b | medium_010 | 10 | 1 | 0 | none | none | 9594 | 449 | 5.2 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 1160 | 12.2 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3790 | 352 | 3.9 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 431 | 4.5 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3044 | 431 | 4.6 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 2279 | 24.6 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | none | none | 4975 | 1860 | 20.2 |
| gemma4-12b | hard_016 | 3 | 1 | 0 | none | none | 6856 | 1764 | 19.7 |
| gemma4-12b | hard_016 | 4 | 1 | 0 | none | none | 8641 | 1786 | 20.6 |
| gemma4-12b | hard_016 | 5 | 1 | 0 | none | none | 10448 | 1787 | 21.2 |
| gemma4-12b | hard_016 | 6 | 1 | 0 | none | none | 12256 | 1787 | 21.8 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 2331 | 24.9 |
| gemma4-12b | hard_018 | 2 | 1 | 0 | none | none | 5090 | 1324 | 14.8 |
| gemma4-12b | hard_018 | 3 | 1 | 0 | none | none | 6435 | 1200 | 13.4 |
| gemma4-12b | hard_018 | 4 | 1 | 0 | none | none | 7656 | 1333 | 14.9 |
| gemma4-12b | hard_018 | 5 | 1 | 0 | none | none | 9010 | 1253 | 14.8 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1645 | 17.1 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 4395 | 374 | 4.1 |
| gemma4-12b | hard_020 | 1 | 1 | 1 | - | - | 2735 | 2470 | 25.4 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S1 | none | 5226 | 468 | 5.2 |
| gemma4-12b | hard_020 | 3 | 1 | UNSOLVABLE | none | none | 5751 | 602 | 6.7 |
| ministral-3-14b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2101 | 1308 | 7.5 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3461 | 743 | 4.2 |
| ministral-3-14b | easy_009 | 1 | 1 | 0 | - | - | 2109 | 817 | 4.8 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE? | none | none | 2940 | 475 | 3.1 |
| ministral-3-14b | easy_009 | 3 | 1 | 0 | none | none | 3467 | 638 | 3.8 |
| ministral-3-14b | easy_009 | 4 | 1 | UNSOLVABLE? | none | none | 4119 | 309 | 1.9 |
| ministral-3-14b | easy_009 | 5 | 1 | 0 | none | none | 4480 | 613 | 3.5 |
| ministral-3-14b | easy_009 | 6 | 1 | UNSOLVABLE? | none | none | 5107 | 356 | 2.2 |
| ministral-3-14b | easy_009 | 7 | 1 | 1 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck | 5515 | 509 | 2.9 |
| ministral-3-14b | easy_009 | 8 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck | none | 6038 | 331 | 2.0 |
| ministral-3-14b | easy_009 | 9 | 1 | 0 | none | none | 6421 | 503 | 3.0 |
| ministral-3-14b | easy_010 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 946 | 5.4 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | none | none | 3114 | 1486 | 8.4 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 1342 | 7.5 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3516 | 1312 | 7.4 |
| ministral-3-14b | medium_009 | 1 | 1 | UNSOLVABLE? | - | - | 2475 | 3231 | 18.4 |
| ministral-3-14b | medium_009 | 2 | 1 | 0 | none | none | 5758 | 1307 | 7.6 |
| ministral-3-14b | medium_009 | 3 | 1 | 0 | none | none | 7079 | 1369 | 7.9 |
| ministral-3-14b | medium_009 | 4 | 1 | 0 | none | none | 8462 | 1463 | 8.5 |
| ministral-3-14b | medium_009 | 5 | 1 | UNSOLVABLE? | none | none | 9939 | 1875 | 10.9 |
| ministral-3-14b | medium_009 | 6 | 1 | 10 | none | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1, Shelf Consistency @ S1 (+2 more) | 11866 | 841 | 5.1 |
| ministral-3-14b | medium_009 | 7 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S1, Shelf Consistency @ S1 (+2 more) | none | 12721 | 966 | 5.8 |
| ministral-3-14b | medium_009 | 8 | 1 | 2 | none | Rule 5 @ B5, Shelf Consistency @ S3 | 13739 | 1280 | 7.7 |
| ministral-3-14b | medium_009 | 9 | 1 | 2 | Rule 5 @ B5, Shelf Consistency @ S3 | Shelf Consistency @ S1, Shelf Consistency @ S2 | 15033 | 911 | 5.5 |
| ministral-3-14b | medium_009 | 10 | 1 | UNSOLVABLE | Shelf Consistency @ S1, Shelf Consistency @ S2 | none | 15958 | 399 | 3.1 |
| ministral-3-14b | medium_010 | 1 | 1 | 2 | - | - | 2449 | 1269 | 7.2 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S4 | none | 3732 | 1162 | 6.5 |
| ministral-3-14b | medium_010 | 3 | 1 | UNSOLVABLE | none | none | 4946 | 1551 | 8.8 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 1704 | 9.6 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 4250 | 1410 | 8.0 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 604 | 3.4 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3132 | 650 | 3.8 |
| ministral-3-14b | hard_016 | 1 | 0 | 1 | - | - | 2609 | 1350 | 7.9 |
| ministral-3-14b | hard_016 | 2 | 1 | 2 | Turtle syntax @ - | Rule 3 @ S3 | 3973 | 1613 | 9.2 |
| ministral-3-14b | hard_016 | 3 | 1 | 1 | Rule 3 @ S3 | Rule 4 @ S2 | 5600 | 1976 | 11.3 |
| ministral-3-14b | hard_016 | 4 | 1 | 5 | Rule 4 @ S2 | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7590 | 3215 | 18.5 |
| ministral-3-14b | hard_016 | 5 | 1 | 12 | Rule 3 @ S1 | Rule 3 @ S5, Rule 6 @ B8, Shelf Consistency @ S2 | 10819 | 2028 | 12.0 |
| ministral-3-14b | hard_016 | 6 | 1 | 5 | Rule 3 @ S5 | none | 12861 | 2266 | 13.6 |
| ministral-3-14b | hard_016 | 7 | 0 | 1 | Rule 6 @ B8, Shelf Consistency @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 15141 | 541 | 3.3 |
| ministral-3-14b | hard_016 | 8 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 15696 | 2038 | 12.4 |
| ministral-3-14b | hard_016 | 9 | 1 | 5 | none | Rule 3 @ S2, Rule 6 @ B8, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 17786 | 812 | 5.1 |
| ministral-3-14b | hard_016 | 10 | 0 | 1 | Rule 3 @ S2, Rule 6 @ B8, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 18612 | 236 | 1.6 |
| ministral-3-14b | hard_018 | 1 | 1 | 5 | - | - | 2673 | 3295 | 18.6 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S3, Rule 4 @ S2, Rule 7 @ S2 | none | 5982 | 1203 | 7.1 |
| ministral-3-14b | hard_018 | 3 | 1 | UNSOLVABLE | none | none | 7237 | 1215 | 7.1 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 1043 | 6.0 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3718 | 717 | 4.1 |
| ministral-3-14b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2663 | 1224 | 6.9 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3939 | 1367 | 7.7 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 5301 | 27.7 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 7484 | 2083 | 11.3 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 9588 | 2083 | 11.3 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 11692 | 2083 | 11.8 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 1503 | 8.1 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | none | none | 3694 | 1299 | 6.9 |
| qwen3.6-36b | easy_009 | 3 | 1 | 0 | none | none | 5014 | 1203 | 6.9 |
| qwen3.6-36b | easy_009 | 4 | 1 | 0 | none | none | 6238 | 1338 | 7.2 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2177 | 3026 | 15.8 |
| qwen3.6-36b | easy_010 | 2 | 1 | 0 | none | none | 5224 | 1607 | 8.7 |
| qwen3.6-36b | easy_010 | 3 | 1 | 0 | none | none | 6852 | 1797 | 9.7 |
| qwen3.6-36b | easy_010 | 4 | 1 | 0 | none | none | 8670 | 1439 | 7.8 |
| qwen3.6-36b | easy_010 | 5 | 1 | 0 | none | none | 10130 | 1133 | 6.3 |
| qwen3.6-36b | easy_010 | 6 | 1 | 0 | none | none | 11284 | 1133 | 6.3 |
| qwen3.6-36b | easy_020 | 1 | 0 | 1 | - | - | 2183 | 16384 | 86.6 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 4424 | 24.6 |
| qwen3.6-36b | medium_009 | 2 | 1 | 0 | none | none | 7006 | 2583 | 13.9 |
| qwen3.6-36b | medium_009 | 3 | 1 | 0 | none | none | 9610 | 2813 | 15.1 |
| qwen3.6-36b | medium_009 | 4 | 1 | 0 | none | none | 12444 | 2813 | 15.3 |
| qwen3.6-36b | medium_009 | 5 | 1 | 0 | none | none | 15278 | 2813 | 15.4 |
| qwen3.6-36b | medium_009 | 6 | 1 | 0 | none | none | 18112 | 2813 | 15.7 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 3507 | 18.5 |
| qwen3.6-36b | medium_010 | 2 | 1 | 0 | none | none | 6064 | 2224 | 11.9 |
| qwen3.6-36b | medium_010 | 3 | 1 | 0 | none | none | 8309 | 2216 | 12.0 |
| qwen3.6-36b | medium_010 | 4 | 1 | 0 | none | none | 10546 | 2216 | 12.1 |
| qwen3.6-36b | medium_010 | 5 | 1 | 0 | none | none | 12783 | 2216 | 12.0 |
| qwen3.6-36b | medium_010 | 6 | 1 | 0 | none | none | 15020 | 2216 | 12.1 |
| qwen3.6-36b | medium_010 | 7 | 1 | 0 | none | none | 17257 | 2216 | 12.2 |
| qwen3.6-36b | medium_010 | 8 | 1 | 0 | none | none | 19494 | 2216 | 12.5 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 1451 | 7.6 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 4052 | 865 | 4.7 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 4938 | 1266 | 7.0 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 2594 | 13.5 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 5178 | 1132 | 6.3 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 6331 | 1256 | 6.8 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 7608 | 1321 | 7.4 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 8950 | 1321 | 7.2 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 10292 | 1232 | 6.8 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 11545 | 1233 | 6.8 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 6996 | 36.9 |
| qwen3.6-36b | hard_016 | 2 | 1 | 3 | none | none | 9713 | 2776 | 15.0 |
| qwen3.6-36b | hard_016 | 3 | 1 | 3 | none | none | 12510 | 2776 | 15.7 |
| qwen3.6-36b | hard_016 | 4 | 1 | 3 | none | none | 15307 | 2776 | 15.3 |
| qwen3.6-36b | hard_016 | 5 | 1 | 3 | none | none | 18104 | 2776 | 16.9 |
| qwen3.6-36b | hard_016 | 6 | 1 | 3 | none | none | 20901 | 2776 | 16.3 |
| qwen3.6-36b | hard_016 | 7 | 1 | 3 | none | none | 23698 | 2776 | 15.5 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2759 | 5485 | 29.1 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | none | none | 8265 | 5485 | 29.5 |
| qwen3.6-36b | hard_018 | 3 | 1 | 0 | none | none | 13771 | 5485 | 29.7 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 5374 | 28.1 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 8103 | 1309 | 7.1 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 9433 | 1548 | 8.4 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 11002 | 1526 | 8.3 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 12549 | 1425 | 7.8 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 3062 | 16.1 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 5832 | 910 | 5.0 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 6763 | 2315 | 12.3 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 9099 | 1837 | 9.9 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 10957 | 1837 | 9.9 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 12815 | 1837 | 10.0 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 14673 | 1550 | 8.5 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 16244 | 1837 | 10.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 2 | 16.2 | 16.3 |
| qwen3.8-flash-next | easy_009 | 3 | 32.2 | 39.6 |
| qwen3.8-flash-next | easy_010 | 6 | 53.3 | 83.1 |
| qwen3.8-flash-next | easy_020 | 2 | 15.6 | 15.6 |
| qwen3.8-flash-next | medium_009 | 5 | 87.8 | 106.7 |
| qwen3.8-flash-next | medium_010 | 7 | 118.1 | 154.3 |
| qwen3.8-flash-next | medium_016 | 2 | 16.0 | 16.0 |
| qwen3.8-flash-next | medium_020 | 2 | 6.0 | 6.1 |
| qwen3.8-flash-next | hard_016 | 8 | 133.0 | 166.9 |
| qwen3.8-flash-next | hard_018 | 5 | 90.0 | 102.8 |
| qwen3.8-flash-next | hard_019 | 2 | 22.3 | 22.4 |
| qwen3.8-flash-next | hard_020 | 5 | 85.5 | 90.3 |
| gemma4-12b | easy_005 | 2 | 65.3 | 65.3 |
| gemma4-12b | easy_009 | 4 | 26.0 | 41.0 |
| gemma4-12b | easy_010 | 2 | 13.8 | 13.8 |
| gemma4-12b | easy_020 | 2 | 16.0 | 16.1 |
| gemma4-12b | medium_009 | 10 | 88.7 | 154.1 |
| gemma4-12b | medium_010 | 10 | 81.4 | 137.4 |
| gemma4-12b | medium_016 | 2 | 16.1 | 16.2 |
| gemma4-12b | medium_020 | 2 | 9.1 | 9.2 |
| gemma4-12b | hard_016 | 6 | 128.1 | 159.4 |
| gemma4-12b | hard_018 | 5 | 82.7 | 114.2 |
| gemma4-12b | hard_019 | 2 | 21.1 | 21.2 |
| gemma4-12b | hard_020 | 3 | 37.3 | 40.1 |
| ministral-3-14b | easy_005 | 2 | 11.8 | 11.8 |
| ministral-3-14b | easy_009 | 9 | 27.3 | 47.8 |
| ministral-3-14b | easy_010 | 2 | 13.8 | 13.8 |
| ministral-3-14b | easy_020 | 2 | 14.8 | 14.9 |
| ministral-3-14b | medium_009 | 10 | 80.6 | 119.8 |
| ministral-3-14b | medium_010 | 3 | 22.5 | 28.9 |
| ministral-3-14b | medium_016 | 2 | 17.6 | 17.7 |
| ministral-3-14b | medium_020 | 2 | 7.2 | 7.3 |
| ministral-3-14b | hard_016 | 10 | 94.9 | 126.2 |
| ministral-3-14b | hard_018 | 3 | 32.8 | 39.2 |
| ministral-3-14b | hard_019 | 2 | 10.0 | 10.1 |
| ministral-3-14b | hard_020 | 2 | 14.6 | 14.8 |
| qwen3.6-36b | easy_005 | 4 | 62.2 | 62.3 |
| qwen3.6-36b | easy_009 | 4 | 29.1 | 45.2 |
| qwen3.6-36b | easy_010 | 6 | 54.6 | 85.5 |
| qwen3.6-36b | easy_020 | 1 | 86.6 | 86.7 |
| qwen3.6-36b | medium_009 | 6 | 100.0 | 139.0 |
| qwen3.6-36b | medium_010 | 8 | 103.3 | 148.6 |
| qwen3.6-36b | medium_016 | 3 | 19.3 | 19.4 |
| qwen3.6-36b | medium_020 | 7 | 54.9 | 55.3 |
| qwen3.6-36b | hard_016 | 7 | 131.7 | 170.2 |
| qwen3.6-36b | hard_018 | 3 | 88.3 | 107.0 |
| qwen3.6-36b | hard_019 | 5 | 59.8 | 60.1 |
| qwen3.6-36b | hard_020 | 8 | 82.0 | 82.4 |
