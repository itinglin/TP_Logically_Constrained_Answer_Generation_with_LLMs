# Experiment 2026-11-08_0334_e4_b3_blind

- **started**: 2026-11-08T03:34:23+01:00
- **wall-clock seconds**: 6053.8
- **finished**: 2026-11-08T05:15:17+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: blind
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r10) | solved (r8) | UNSOLVABLE ok (r2) | failed (r4) | failed (r7) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r4) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r10) | solved (r9) | UNSOLVABLE ok (r2) | solved (r6) | solved (r9) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r5) | solved (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | failed (r10) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r10) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) |
| qwen3.6-36b | failed (r7) | solved (r10) | solved (r10) | UNSOLVABLE ok (r1) | solved (r5) | solved (r7) | failed (r10) | failed (r10) | failed (r3) | solved (r4) | failed (r10) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 3/6 | 3 | 0 | 7.3 | 6/6 | 0 | 49/50 | 126972 | 5685 | 643 | 577 | 48.1 | 11.5 |
| gemma4-12b | 6/6 | 0 | 0 | 7.0 | 6/6 | 0 | 54/54 | 50350 | 6017 | 620 | 540 | 45.0 | 10.0 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 6/6 | 5 | 39/41 | 47661 | 6740 | 304 | 270 | 22.5 | 6.6 |
| qwen3.6-36b | 5/6 | 1 | 0 | 7.2 | 1/6 | 0 | 40/87 | 151046 | 10294 | 888 | 812 | 67.7 | 9.3 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 37/50 | 6 | 0 | 0 |
| gemma4-12b | 54/54 | 6 | 0 | 0 |
| ministral-3-14b | 39/41 | 14 | 4 | 0 |
| qwen3.6-36b | 41/87 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | 0 -> 2 (-0/+2) -> 2 (-0/+0) -> 2 (-0/+0) | Book Consistency x3, Shelf Consistency x3 |
| qwen3.8-flash-next | medium_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 2 (-0/+2) -> 0 (-2/+0) -> 0 (-0/+0) -> 2 (-0/+2) | Book Consistency x2, Shelf Consistency x2 |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_016 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 0 (-3/+0) | Topic Hierarchy Consistency x18, Book Consistency x3, Shelf Consistency x3 |
| qwen3.8-flash-next | hard_018 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 1 (-3/+1) -> 8 (-1/+3) | Topic Hierarchy Consistency x24, Book Consistency x4, Shelf Consistency x4 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | medium_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_016 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | hard_018 | 0 -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_010 | 1 -> UNSOLVABLE? (-1/+0) -> 0 (-0/+0) -> 2 (-0/+1) -> 4 (-0/+1) -> 2 (-1/+0) -> 3 (-0/+1) -> 4 (-0/+1) -> 1 (-2/+0) -> 3 (-1/+2) | Rule 3 x17, Shelf Consistency x2, Turtle syntax x1 |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_018 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-1/+1) -> 1 (-1/+1) -> 6 (-0/+3) -> UNSOLVABLE? (-4/+0) -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> 2 (-0/+2) -> UNSOLVABLE (-2/+0) | Shelf Consistency x6, Book Consistency x5, Turtle syntax x1 |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_020 | 8 -> UNSOLVABLE? (-5/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x4, Topic Hierarchy Consistency x3, Rule 4 x1 |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x7 |
| qwen3.6-36b | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | easy_020 | UNSOLVABLE | - |
| qwen3.6-36b | medium_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | medium_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 3 -> 3 (-0/+0) -> 3 (-0/+0) | Topic Hierarchy Consistency x9 |
| qwen3.6-36b | hard_018 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1437 | 7.0 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2461 | 1413 | 7.0 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 1281 | 5.7 |
| qwen3.8-flash-next | easy_009 | 2 | 1 | 0 | none | none | 2480 | 1141 | 5.5 |
| qwen3.8-flash-next | easy_009 | 3 | 1 | 0 | none | none | 2754 | 1030 | 4.7 |
| qwen3.8-flash-next | easy_009 | 4 | 1 | 0 | none | none | 3028 | 2088 | 9.8 |
| qwen3.8-flash-next | easy_009 | 5 | 1 | 0 | none | none | 3302 | 753 | 3.4 |
| qwen3.8-flash-next | easy_009 | 6 | 1 | 0 | none | none | 3576 | 2663 | 12.4 |
| qwen3.8-flash-next | easy_009 | 7 | 1 | 0 | none | none | 3850 | 1075 | 5.1 |
| qwen3.8-flash-next | easy_009 | 8 | 1 | 0 | none | none | 4124 | 1316 | 6.0 |
| qwen3.8-flash-next | easy_009 | 9 | 1 | 0 | none | none | 4398 | 908 | 3.2 |
| qwen3.8-flash-next | easy_009 | 10 | 1 | 0 | none | none | 4916 | 1308 | 5.7 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 1853 | 8.8 |
| qwen3.8-flash-next | easy_010 | 2 | 1 | 0 | none | none | 2512 | 1937 | 9.3 |
| qwen3.8-flash-next | easy_010 | 3 | 1 | 0 | none | none | 2811 | 1093 | 5.0 |
| qwen3.8-flash-next | easy_010 | 4 | 1 | 0 | none | none | 3110 | 2658 | 12.1 |
| qwen3.8-flash-next | easy_010 | 5 | 1 | 0 | none | none | 3409 | 2545 | 12.2 |
| qwen3.8-flash-next | easy_010 | 6 | 1 | 0 | none | none | 3708 | 645 | 2.7 |
| qwen3.8-flash-next | easy_010 | 7 | 1 | 0 | none | none | 4007 | 2259 | 10.5 |
| qwen3.8-flash-next | easy_010 | 8 | 1 | 0 | none | none | 4306 | 3916 | 19.4 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 2027 | 10.2 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2484 | 1024 | 5.2 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2597 | 4019 | 17.3 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3140 | 4096 | 18.3 |
| qwen3.8-flash-next | medium_009 | 3 | 1 | 2 | none | none | 3177 | 4096 | 18.6 |
| qwen3.8-flash-next | medium_009 | 4 | 1 | 2 | none | none | 3214 | 4096 | 18.9 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3328 | 15.3 |
| qwen3.8-flash-next | medium_010 | 2 | 1 | 0 | none | none | 3045 | 2454 | 11.0 |
| qwen3.8-flash-next | medium_010 | 3 | 1 | 0 | none | none | 3518 | 3220 | 15.0 |
| qwen3.8-flash-next | medium_010 | 4 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3991 | 4096 | 19.0 |
| qwen3.8-flash-next | medium_010 | 5 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 4028 | 2929 | 12.8 |
| qwen3.8-flash-next | medium_010 | 6 | 1 | 0 | none | none | 4501 | 2945 | 13.1 |
| qwen3.8-flash-next | medium_010 | 7 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 4974 | 4096 | 19.1 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 1602 | 7.2 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2805 | 2496 | 11.9 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 1024 | 4.9 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2771 | 670 | 3.1 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 2769 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 8 | none | none | 2806 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 2843 | 3447 | 12.1 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 2832 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 2869 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_018 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 2906 | 4096 | 14.3 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3453 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 1855 | 9.0 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3042 | 1661 | 8.1 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 3169 | 14.8 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3090 | 2535 | 11.6 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2078 | 21.1 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 4311 | 915 | 9.6 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 1065 | 10.8 |
| gemma4-12b | easy_009 | 2 | 1 | 0 | none | none | 3270 | 592 | 6.3 |
| gemma4-12b | easy_009 | 3 | 1 | 0 | none | none | 3883 | 330 | 3.6 |
| gemma4-12b | easy_009 | 4 | 1 | 0 | none | none | 4234 | 330 | 3.5 |
| gemma4-12b | easy_009 | 5 | 1 | 0 | none | none | 4585 | 330 | 3.5 |
| gemma4-12b | easy_009 | 6 | 1 | 0 | none | none | 4936 | 330 | 3.5 |
| gemma4-12b | easy_009 | 7 | 1 | 0 | none | none | 5287 | 330 | 3.6 |
| gemma4-12b | easy_009 | 8 | 1 | 0 | none | none | 5638 | 330 | 3.6 |
| gemma4-12b | easy_009 | 9 | 1 | 0 | none | none | 5989 | 330 | 3.5 |
| gemma4-12b | easy_009 | 10 | 1 | 0 | none | none | 6340 | 330 | 3.6 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 1002 | 10.2 |
| gemma4-12b | easy_010 | 2 | 1 | 0 | none | none | 3214 | 666 | 6.9 |
| gemma4-12b | easy_010 | 3 | 1 | 0 | none | none | 3901 | 589 | 6.2 |
| gemma4-12b | easy_010 | 4 | 1 | 0 | none | none | 4511 | 613 | 6.5 |
| gemma4-12b | easy_010 | 5 | 1 | 0 | none | none | 5145 | 613 | 6.6 |
| gemma4-12b | easy_010 | 6 | 1 | 0 | none | none | 5779 | 619 | 6.7 |
| gemma4-12b | easy_010 | 7 | 1 | 0 | none | none | 6419 | 642 | 7.1 |
| gemma4-12b | easy_010 | 8 | 1 | 0 | none | none | 7082 | 586 | 6.6 |
| gemma4-12b | easy_010 | 9 | 1 | 0 | none | none | 7689 | 616 | 6.9 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 1090 | 10.9 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3344 | 720 | 7.5 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1730 | 17.7 |
| gemma4-12b | medium_009 | 2 | 1 | 0 | none | none | 4305 | 996 | 10.7 |
| gemma4-12b | medium_009 | 3 | 1 | 0 | none | none | 5322 | 981 | 10.6 |
| gemma4-12b | medium_009 | 4 | 1 | 0 | none | none | 6324 | 953 | 10.4 |
| gemma4-12b | medium_009 | 5 | 1 | 0 | none | none | 7298 | 903 | 10.1 |
| gemma4-12b | medium_009 | 6 | 1 | 0 | none | none | 8222 | 958 | 10.9 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1809 | 18.6 |
| gemma4-12b | medium_010 | 2 | 1 | 0 | none | none | 4359 | 863 | 9.2 |
| gemma4-12b | medium_010 | 3 | 1 | 0 | none | none | 5243 | 854 | 9.3 |
| gemma4-12b | medium_010 | 4 | 1 | 0 | none | none | 6118 | 876 | 9.6 |
| gemma4-12b | medium_010 | 5 | 1 | 0 | none | none | 7015 | 772 | 8.6 |
| gemma4-12b | medium_010 | 6 | 1 | 0 | none | none | 7808 | 896 | 10.1 |
| gemma4-12b | medium_010 | 7 | 1 | 0 | none | none | 8725 | 798 | 9.2 |
| gemma4-12b | medium_010 | 8 | 1 | 0 | none | none | 9544 | 857 | 10.0 |
| gemma4-12b | medium_010 | 9 | 1 | 0 | none | none | 10422 | 852 | 10.1 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 715 | 7.3 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3345 | 404 | 4.2 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 553 | 5.6 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3166 | 269 | 2.8 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1928 | 19.8 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | none | none | 4624 | 1207 | 12.8 |
| gemma4-12b | hard_016 | 3 | 1 | 0 | none | none | 5852 | 1119 | 12.2 |
| gemma4-12b | hard_016 | 4 | 1 | 0 | none | none | 6992 | 1186 | 13.1 |
| gemma4-12b | hard_016 | 5 | 1 | 0 | none | none | 8199 | 1155 | 13.1 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 5837 | 61.6 |
| gemma4-12b | hard_018 | 2 | 1 | 0 | none | none | 8596 | 1167 | 13.6 |
| gemma4-12b | hard_018 | 3 | 1 | 0 | none | none | 9784 | 1124 | 13.5 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1118 | 11.3 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3868 | 641 | 6.7 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 1299 | 13.2 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4091 | 484 | 5.1 |
| ministral-3-14b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2101 | 1120 | 6.2 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3273 | 860 | 4.8 |
| ministral-3-14b | easy_009 | 1 | 1 | UNSOLVABLE? | - | - | 2109 | 614 | 3.5 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | none | none | 2775 | 438 | 2.5 |
| ministral-3-14b | easy_010 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 548 | 3.1 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | none | none | 2716 | 620 | 3.5 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 1351 | 7.5 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3525 | 828 | 4.6 |
| ministral-3-14b | medium_009 | 1 | 1 | UNSOLVABLE? | - | - | 2475 | 1440 | 8.0 |
| ministral-3-14b | medium_009 | 2 | 1 | UNSOLVABLE | none | none | 3967 | 1300 | 7.3 |
| ministral-3-14b | medium_010 | 1 | 0 | 1 | - | - | 2449 | 610 | 3.4 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3073 | 1152 | 6.4 |
| ministral-3-14b | medium_010 | 3 | 1 | 0 | none | none | 4277 | 1041 | 5.8 |
| ministral-3-14b | medium_010 | 4 | 1 | 2 | none | Rule 3 @ S3 | 5332 | 850 | 4.8 |
| ministral-3-14b | medium_010 | 5 | 1 | 4 | none | Rule 3 @ S4 | 6196 | 1252 | 7.1 |
| ministral-3-14b | medium_010 | 6 | 1 | 2 | Rule 3 @ S4 | none | 7462 | 739 | 4.2 |
| ministral-3-14b | medium_010 | 7 | 1 | 3 | none | Rule 3 @ S4 | 8215 | 1052 | 6.0 |
| ministral-3-14b | medium_010 | 8 | 1 | 4 | none | Shelf Consistency @ S3 | 9281 | 1158 | 6.7 |
| ministral-3-14b | medium_010 | 9 | 1 | 1 | Rule 3 @ S3, Rule 3 @ S4 | none | 10453 | 730 | 4.3 |
| ministral-3-14b | medium_010 | 10 | 1 | 3 | Shelf Consistency @ S3 | Rule 3 @ S3, Rule 3 @ S4 | 11197 | 789 | 4.6 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 1802 | 10.0 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 4348 | 845 | 4.8 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 1494 | 8.3 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 4022 | 1023 | 5.7 |
| ministral-3-14b | hard_016 | 1 | 1 | UNSOLVABLE? | - | - | 2609 | 2629 | 14.7 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE | none | none | 5290 | 930 | 5.2 |
| ministral-3-14b | hard_018 | 1 | 1 | UNSOLVABLE? | - | - | 2673 | 1116 | 6.2 |
| ministral-3-14b | hard_018 | 2 | 1 | 1 | none | Book Consistency @ B10 | 3841 | 1738 | 9.7 |
| ministral-3-14b | hard_018 | 3 | 0 | 1 | Book Consistency @ B10 | Turtle syntax @ - | 5593 | 1160 | 6.6 |
| ministral-3-14b | hard_018 | 4 | 1 | 1 | Turtle syntax @ - | Book Consistency @ B10 | 6767 | 1445 | 8.2 |
| ministral-3-14b | hard_018 | 5 | 1 | 6 | none | Shelf Consistency @ S4, Shelf Consistency @ S5, Shelf Consistency @ S6 | 8226 | 1332 | 7.6 |
| ministral-3-14b | hard_018 | 6 | 1 | UNSOLVABLE? | Book Consistency @ B10, Shelf Consistency @ S4, Shelf Consistency @ S5, Shelf Consistency @ S6 | none | 9572 | 2094 | 12.1 |
| ministral-3-14b | hard_018 | 7 | 1 | 1 | none | Book Consistency @ B10 | 11718 | 1239 | 7.2 |
| ministral-3-14b | hard_018 | 8 | 1 | UNSOLVABLE? | Book Consistency @ B10 | none | 12971 | 1915 | 11.3 |
| ministral-3-14b | hard_018 | 9 | 1 | 2 | none | Book Consistency @ B10, Shelf Consistency @ S5 | 14938 | 1261 | 7.5 |
| ministral-3-14b | hard_018 | 10 | 1 | UNSOLVABLE | Book Consistency @ B10, Shelf Consistency @ S5 | none | 16213 | 506 | 3.1 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 771 | 4.3 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3446 | 1142 | 6.4 |
| ministral-3-14b | hard_020 | 1 | 1 | 8 | - | - | 2663 | 2141 | 11.9 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S3 (+1 more) | none | 4818 | 1406 | 7.9 |
| ministral-3-14b | hard_020 | 3 | 1 | UNSOLVABLE | none | none | 6276 | 1180 | 6.7 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 3213 | 16.7 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 5396 | 1690 | 9.0 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 7107 | 2232 | 11.9 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 9360 | 1527 | 8.2 |
| qwen3.6-36b | easy_005 | 5 | 0 | 1 | none | none | 10908 | 1527 | 8.2 |
| qwen3.6-36b | easy_005 | 6 | 0 | 1 | none | none | 12456 | 1527 | 8.3 |
| qwen3.6-36b | easy_005 | 7 | 0 | 1 | none | none | 14004 | 1527 | 8.3 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 1841 | 9.5 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | none | none | 4032 | 939 | 5.0 |
| qwen3.6-36b | easy_009 | 3 | 1 | 0 | none | none | 4992 | 633 | 3.5 |
| qwen3.6-36b | easy_009 | 4 | 1 | 0 | none | none | 5646 | 441 | 2.4 |
| qwen3.6-36b | easy_009 | 5 | 1 | 0 | none | none | 6108 | 317 | 1.8 |
| qwen3.6-36b | easy_009 | 6 | 1 | 0 | none | none | 6446 | 500 | 2.8 |
| qwen3.6-36b | easy_009 | 7 | 1 | 0 | none | none | 6967 | 499 | 2.8 |
| qwen3.6-36b | easy_009 | 8 | 1 | 0 | none | none | 7487 | 499 | 2.8 |
| qwen3.6-36b | easy_009 | 9 | 1 | 0 | none | none | 8007 | 506 | 2.8 |
| qwen3.6-36b | easy_009 | 10 | 1 | 0 | none | none | 8534 | 498 | 2.8 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2177 | 1684 | 8.7 |
| qwen3.6-36b | easy_010 | 2 | 1 | 0 | none | none | 3882 | 1097 | 5.8 |
| qwen3.6-36b | easy_010 | 3 | 1 | 0 | none | none | 5000 | 1001 | 5.4 |
| qwen3.6-36b | easy_010 | 4 | 1 | 0 | none | none | 6022 | 561 | 3.1 |
| qwen3.6-36b | easy_010 | 5 | 1 | 0 | none | none | 6604 | 656 | 3.6 |
| qwen3.6-36b | easy_010 | 6 | 1 | 0 | none | none | 7281 | 700 | 3.8 |
| qwen3.6-36b | easy_010 | 7 | 1 | 0 | none | none | 8002 | 716 | 3.9 |
| qwen3.6-36b | easy_010 | 8 | 1 | 0 | none | none | 8739 | 657 | 3.6 |
| qwen3.6-36b | easy_010 | 9 | 1 | 0 | none | none | 9417 | 717 | 3.9 |
| qwen3.6-36b | easy_010 | 10 | 1 | 0 | none | none | 10155 | 717 | 3.9 |
| qwen3.6-36b | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2183 | 8636 | 45.1 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 4078 | 21.2 |
| qwen3.6-36b | medium_009 | 2 | 1 | 0 | none | none | 6660 | 1589 | 8.5 |
| qwen3.6-36b | medium_009 | 3 | 1 | 0 | none | none | 8270 | 2940 | 15.6 |
| qwen3.6-36b | medium_009 | 4 | 1 | 0 | none | none | 11231 | 3336 | 17.9 |
| qwen3.6-36b | medium_009 | 5 | 1 | 0 | none | none | 14588 | 2902 | 15.7 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 4531 | 23.6 |
| qwen3.6-36b | medium_010 | 2 | 1 | 0 | none | none | 7088 | 2297 | 12.2 |
| qwen3.6-36b | medium_010 | 3 | 1 | 0 | none | none | 9406 | 2275 | 12.2 |
| qwen3.6-36b | medium_010 | 4 | 1 | 0 | none | none | 11702 | 2275 | 12.3 |
| qwen3.6-36b | medium_010 | 5 | 1 | 0 | none | none | 13998 | 2275 | 12.3 |
| qwen3.6-36b | medium_010 | 6 | 1 | 0 | none | none | 16294 | 2275 | 12.5 |
| qwen3.6-36b | medium_010 | 7 | 1 | 0 | none | none | 18590 | 2275 | 12.5 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 2601 | 14.3 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 5202 | 1280 | 6.9 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 6503 | 1309 | 7.0 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 7833 | 1309 | 7.0 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 9163 | 1309 | 7.1 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 10493 | 1309 | 7.1 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 11823 | 1309 | 7.1 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 13153 | 1309 | 7.2 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 14483 | 1309 | 7.2 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 15813 | 1309 | 7.3 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 1903 | 9.9 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 4487 | 519 | 2.9 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 5027 | 603 | 3.3 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 5651 | 581 | 3.1 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 6253 | 673 | 3.6 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 6947 | 551 | 3.1 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 7519 | 669 | 3.6 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 8209 | 551 | 3.0 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 8781 | 710 | 3.9 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 9512 | 559 | 3.1 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 5053 | 29.0 |
| qwen3.6-36b | hard_016 | 2 | 1 | 3 | none | none | 7770 | 4713 | 25.0 |
| qwen3.6-36b | hard_016 | 3 | 1 | 3 | none | none | 12504 | 4713 | 25.3 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2759 | 4847 | 25.3 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | none | none | 7627 | 4122 | 21.9 |
| qwen3.6-36b | hard_018 | 3 | 1 | 0 | none | none | 11770 | 4109 | 22.1 |
| qwen3.6-36b | hard_018 | 4 | 1 | 0 | none | none | 15900 | 3399 | 18.5 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 3131 | 16.4 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 5860 | 987 | 5.3 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 6868 | 941 | 5.1 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 7830 | 1097 | 5.9 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 8948 | 879 | 4.8 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 9848 | 1383 | 7.4 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 11252 | 1402 | 7.6 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 12675 | 1402 | 7.6 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 14098 | 1402 | 7.6 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 15521 | 1402 | 7.7 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 4799 | 25.5 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 7569 | 1165 | 6.3 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 8755 | 1061 | 5.8 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 9837 | 1059 | 5.7 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 10917 | 1257 | 6.9 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 12195 | 1151 | 6.3 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 13367 | 1151 | 6.3 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 14539 | 881 | 4.8 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 15441 | 881 | 4.9 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 16343 | 881 | 4.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 2 | 13.9 | 14.0 |
| qwen3.8-flash-next | easy_009 | 10 | 61.6 | 76.3 |
| qwen3.8-flash-next | easy_010 | 8 | 79.9 | 92.8 |
| qwen3.8-flash-next | easy_020 | 2 | 15.4 | 15.4 |
| qwen3.8-flash-next | medium_009 | 4 | 73.2 | 80.6 |
| qwen3.8-flash-next | medium_010 | 7 | 105.3 | 117.8 |
| qwen3.8-flash-next | medium_016 | 2 | 19.1 | 19.2 |
| qwen3.8-flash-next | medium_020 | 2 | 8.1 | 8.1 |
| qwen3.8-flash-next | hard_016 | 4 | 68.0 | 76.5 |
| qwen3.8-flash-next | hard_018 | 5 | 89.5 | 99.0 |
| qwen3.8-flash-next | hard_019 | 2 | 17.1 | 17.2 |
| qwen3.8-flash-next | hard_020 | 2 | 26.3 | 26.4 |
| gemma4-12b | easy_005 | 2 | 30.6 | 30.8 |
| gemma4-12b | easy_009 | 10 | 45.5 | 60.5 |
| gemma4-12b | easy_010 | 9 | 63.8 | 79.2 |
| gemma4-12b | easy_020 | 2 | 18.4 | 18.5 |
| gemma4-12b | medium_009 | 6 | 70.4 | 82.7 |
| gemma4-12b | medium_010 | 9 | 94.7 | 111.8 |
| gemma4-12b | medium_016 | 2 | 11.5 | 11.6 |
| gemma4-12b | medium_020 | 2 | 8.4 | 8.6 |
| gemma4-12b | hard_016 | 5 | 71.0 | 82.7 |
| gemma4-12b | hard_018 | 3 | 88.7 | 97.5 |
| gemma4-12b | hard_019 | 2 | 18.1 | 18.1 |
| gemma4-12b | hard_020 | 2 | 18.4 | 18.6 |
| ministral-3-14b | easy_005 | 2 | 11.0 | 11.1 |
| ministral-3-14b | easy_009 | 2 | 5.9 | 6.1 |
| ministral-3-14b | easy_010 | 2 | 6.6 | 6.6 |
| ministral-3-14b | easy_020 | 2 | 12.1 | 12.5 |
| ministral-3-14b | medium_009 | 2 | 15.3 | 15.4 |
| ministral-3-14b | medium_010 | 10 | 53.5 | 68.2 |
| ministral-3-14b | medium_016 | 2 | 14.8 | 14.9 |
| ministral-3-14b | medium_020 | 2 | 14.0 | 14.2 |
| ministral-3-14b | hard_016 | 2 | 20.0 | 20.0 |
| ministral-3-14b | hard_018 | 10 | 79.5 | 94.5 |
| ministral-3-14b | hard_019 | 2 | 10.7 | 10.7 |
| ministral-3-14b | hard_020 | 3 | 26.5 | 29.4 |
| qwen3.6-36b | easy_005 | 7 | 70.7 | 70.9 |
| qwen3.6-36b | easy_009 | 10 | 36.1 | 51.7 |
| qwen3.6-36b | easy_010 | 10 | 45.8 | 61.9 |
| qwen3.6-36b | easy_020 | 1 | 45.1 | 45.1 |
| qwen3.6-36b | medium_009 | 5 | 79.0 | 89.4 |
| qwen3.6-36b | medium_010 | 7 | 97.7 | 109.8 |
| qwen3.6-36b | medium_016 | 10 | 78.1 | 78.7 |
| qwen3.6-36b | medium_020 | 10 | 39.5 | 40.4 |
| qwen3.6-36b | hard_016 | 3 | 79.3 | 86.2 |
| qwen3.6-36b | hard_018 | 4 | 87.7 | 99.3 |
| qwen3.6-36b | hard_019 | 10 | 75.6 | 76.7 |
| qwen3.6-36b | hard_020 | 10 | 77.5 | 78.2 |
