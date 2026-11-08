# Experiment 2026-11-07_2356_e4_b1_detailed

- **started**: 2026-11-07T23:56:04+01:00
- **wall-clock seconds**: 6766.2
- **finished**: 2026-11-08T01:48:51+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r6) | failed (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r10) | UNSOLVABLE wrong (r8) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) |
| qwen3.6-36b | failed (r10) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | failed (r4) | failed (r10) | solved (r1) | solved (r1) | failed (r10) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 4/6 | 2 | 4 | 1.0 | 6/6 | 0 | 25/26 | 69316 | 5742 | 390 | 324 | 27.0 | 12.5 |
| gemma4-12b | 6/6 | 0 | 5 | 1.2 | 6/6 | 0 | 19/19 | 23446 | 4273 | 280 | 245 | 20.4 | 12.9 |
| ministral-3-14b | 2/6 | 4 | 2 | 1.0 | 6/6 | 3 | 36/37 | 47505 | 8062 | 342 | 278 | 23.2 | 7.5 |
| qwen3.6-36b | 6/6 | 0 | 6 | 1.0 | 1/6 | 0 | 8/52 | 62084 | 8406 | 367 | 340 | 28.3 | 6.5 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 16/26 | 6 | 0 | 0 |
| gemma4-12b | 19/19 | 6 | 0 | 0 |
| ministral-3-14b | 37/37 | 13 | 4 | 0 |
| qwen3.6-36b | 10/52 | 1 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | 0 | - |
| qwen3.8-flash-next | medium_010 | 0 | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_016 | 8 -> 8 (-0/+0) -> 1 (-3/+1) -> 8 (-1/+3) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_018 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x24, Book Consistency x4, Shelf Consistency x4 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_009 | 0 | - |
| gemma4-12b | easy_010 | 0 | - |
| gemma4-12b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_009 | 0 | - |
| gemma4-12b | medium_010 | 0 | - |
| gemma4-12b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_016 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| gemma4-12b | hard_018 | 0 | - |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_010 | 0 | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_010 | 0 | - |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | 11 -> UNSOLVABLE? (-3/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 2 (-1/+1) -> 1 (-1/+1) -> 3 (-0/+0) -> 2 (-0/+1) -> UNSOLVABLE? (-2/+0) -> 7 (-0/+3) | Topic Hierarchy Consistency x20, Rule 3 x5, Rule 4 x2 |
| ministral-3-14b | hard_018 | 6 -> UNSOLVABLE? (-4/+0) -> 1 (-0/+1) -> 6 (-1/+4) -> UNSOLVABLE? (-4/+0) -> 3 (-0/+3) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x6, Rule 7 x3, Shelf Consistency x3 |
| ministral-3-14b | hard_019 | 6 -> UNSOLVABLE? (-2/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x5, Topic Hierarchy Consistency x1 |
| ministral-3-14b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | easy_009 | 0 | - |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | medium_009 | 0 | - |
| qwen3.6-36b | medium_010 | 0 | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 0 | - |
| qwen3.6-36b | hard_018 | 0 | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1325 | 6.6 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2334 | 1144 | 5.9 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 2001 | 9.4 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 2201 | 10.3 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 1682 | 8.2 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2494 | 521 | 3.0 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2597 | 3884 | 18.1 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3107 | 14.3 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 1117 | 5.2 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2752 | 807 | 3.9 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 818 | 4.2 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2770 | 931 | 4.2 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 19.6 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 3307 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 3 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3882 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4174 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 8 | none | none | 4749 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 8 | none | none | 5324 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 19.8 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 3381 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 3967 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 8 | none | none | 4553 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 2558 | 12.2 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 2963 | 1715 | 7.7 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 2502 | 12.1 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3061 | 2043 | 9.6 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 921 | 9.3 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3154 | 434 | 4.6 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 1331 | 13.4 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 917 | 9.5 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 2110 | 21.6 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 4364 | 580 | 6.3 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1432 | 14.8 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1749 | 18.2 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 716 | 7.3 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3346 | 291 | 3.4 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 444 | 4.5 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3057 | 410 | 5.1 |
| gemma4-12b | hard_016 | 1 | 1 | 2 | - | - | 2675 | 2903 | 29.9 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | Rule 3 @ S5 | none | 5756 | 1424 | 15.6 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 3268 | 34.2 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1394 | 14.3 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 4144 | 935 | 9.9 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 1331 | 13.6 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4123 | 856 | 9.1 |
| ministral-3-14b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2101 | 929 | 5.5 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3082 | 757 | 4.2 |
| ministral-3-14b | easy_009 | 1 | 1 | UNSOLVABLE? | - | - | 2109 | 513 | 3.0 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | none | none | 2674 | 672 | 3.8 |
| ministral-3-14b | easy_010 | 1 | 1 | 0 | - | - | 2116 | 1107 | 6.3 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 746 | 4.2 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2920 | 412 | 2.5 |
| ministral-3-14b | medium_009 | 1 | 1 | UNSOLVABLE? | - | - | 2475 | 2035 | 11.5 |
| ministral-3-14b | medium_009 | 2 | 1 | UNSOLVABLE | none | none | 4562 | 556 | 3.3 |
| ministral-3-14b | medium_010 | 1 | 1 | 0 | - | - | 2449 | 1522 | 8.7 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 1061 | 5.9 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3607 | 320 | 1.9 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 883 | 5.1 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3411 | 603 | 3.5 |
| ministral-3-14b | hard_016 | 1 | 1 | 11 | - | - | 2609 | 2231 | 12.9 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S3, Rule 4 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5465 | 1991 | 11.8 |
| ministral-3-14b | hard_016 | 3 | 1 | 1 | none | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7508 | 2125 | 12.3 |
| ministral-3-14b | hard_016 | 4 | 1 | 1 | none | none | 9748 | 1568 | 9.3 |
| ministral-3-14b | hard_016 | 5 | 1 | 2 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S5 | 11431 | 1683 | 10.2 |
| ministral-3-14b | hard_016 | 6 | 1 | 1 | Rule 3 @ S5 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 13285 | 1586 | 9.8 |
| ministral-3-14b | hard_016 | 7 | 1 | 3 | none | none | 14986 | 1010 | 6.7 |
| ministral-3-14b | hard_016 | 8 | 1 | 2 | none | Rule 4 @ S5 | 16227 | 994 | 7.1 |
| ministral-3-14b | hard_016 | 9 | 1 | UNSOLVABLE? | Rule 4 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 17368 | 295 | 2.5 |
| ministral-3-14b | hard_016 | 10 | 1 | 7 | none | Book Consistency @ B10, Rule 3 @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 17715 | 895 | 5.5 |
| ministral-3-14b | hard_018 | 1 | 1 | 6 | - | - | 2673 | 2093 | 12.0 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE? | Book Consistency @ B8, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S4 | none | 5111 | 1200 | 6.8 |
| ministral-3-14b | hard_018 | 3 | 0 | 1 | none | Turtle syntax @ - | 6363 | 1675 | 9.6 |
| ministral-3-14b | hard_018 | 4 | 1 | 6 | Turtle syntax @ - | Rule 3 @ S4, Rule 7 @ S4, Shelf Consistency @ S5, Shelf Consistency @ S6 | 8193 | 2851 | 16.4 |
| ministral-3-14b | hard_018 | 5 | 1 | UNSOLVABLE? | Rule 3 @ S4, Rule 7 @ S4, Shelf Consistency @ S5, Shelf Consistency @ S6 | none | 11355 | 298 | 1.9 |
| ministral-3-14b | hard_018 | 6 | 1 | 3 | none | Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S5 | 11705 | 1223 | 7.2 |
| ministral-3-14b | hard_018 | 7 | 1 | UNSOLVABLE? | Rule 4 @ S2, Rule 4 @ S5, Rule 7 @ S5 | none | 13108 | 434 | 2.6 |
| ministral-3-14b | hard_018 | 8 | 1 | UNSOLVABLE | none | none | 13594 | 1806 | 10.7 |
| ministral-3-14b | hard_019 | 1 | 1 | 6 | - | - | 2623 | 3203 | 17.8 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6189 | 2121 | 12.1 |
| ministral-3-14b | hard_019 | 3 | 1 | UNSOLVABLE | none | none | 8362 | 1069 | 6.2 |
| ministral-3-14b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2663 | 1208 | 6.8 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3923 | 1830 | 10.3 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 3182 | 16.6 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 5493 | 903 | 5.0 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 6600 | 903 | 5.1 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 7707 | 783 | 4.3 |
| qwen3.6-36b | easy_005 | 5 | 0 | 1 | none | none | 8696 | 672 | 3.8 |
| qwen3.6-36b | easy_005 | 6 | 0 | 1 | none | none | 9572 | 672 | 3.8 |
| qwen3.6-36b | easy_005 | 7 | 0 | 1 | none | none | 10448 | 783 | 4.3 |
| qwen3.6-36b | easy_005 | 8 | 0 | 1 | none | none | 11437 | 672 | 3.9 |
| qwen3.6-36b | easy_005 | 9 | 0 | 1 | none | none | 12313 | 672 | 3.8 |
| qwen3.6-36b | easy_005 | 10 | 0 | 1 | none | none | 13189 | 672 | 4.0 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 1454 | 7.8 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2177 | 1282 | 6.8 |
| qwen3.6-36b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2183 | 3947 | 22.8 |
| qwen3.6-36b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 6187 | 822 | 4.6 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 4698 | 25.7 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 3830 | 20.7 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 1488 | 7.8 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 4277 | 631 | 3.4 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 5113 | 423 | 2.4 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 5740 | 371 | 2.2 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 1370 | 7.2 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 4142 | 396 | 2.2 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 4741 | 390 | 2.3 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 5334 | 390 | 2.2 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 5927 | 390 | 2.2 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 6520 | 390 | 2.3 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 7113 | 390 | 2.3 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 7706 | 390 | 2.2 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 8299 | 390 | 2.2 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 8892 | 390 | 2.3 |
| qwen3.6-36b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5034 | 26.8 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2759 | 6297 | 33.0 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 3366 | 17.6 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 6283 | 6 | 0.3 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 6484 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 6685 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 6886 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 7087 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 7288 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 7489 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 7690 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 7891 | 6 | 0.2 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 5603 | 29.3 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 8501 | 912 | 5.1 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 9616 | 880 | 4.8 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 10699 | 912 | 5.0 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 11814 | 880 | 5.0 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 12897 | 880 | 4.9 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 13980 | 880 | 4.9 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 15063 | 880 | 5.0 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 16146 | 880 | 5.0 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 17229 | 880 | 5.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 2 | 12.5 | 12.5 |
| qwen3.8-flash-next | easy_009 | 1 | 9.4 | 11.9 |
| qwen3.8-flash-next | easy_010 | 1 | 10.3 | 15.3 |
| qwen3.8-flash-next | easy_020 | 2 | 11.2 | 11.2 |
| qwen3.8-flash-next | medium_009 | 1 | 18.1 | 24.6 |
| qwen3.8-flash-next | medium_010 | 1 | 14.3 | 20.1 |
| qwen3.8-flash-next | medium_016 | 2 | 9.2 | 9.2 |
| qwen3.8-flash-next | medium_020 | 2 | 8.4 | 8.4 |
| qwen3.8-flash-next | hard_016 | 6 | 113.0 | 135.7 |
| qwen3.8-flash-next | hard_018 | 4 | 75.9 | 100.0 |
| qwen3.8-flash-next | hard_019 | 2 | 19.9 | 19.9 |
| qwen3.8-flash-next | hard_020 | 2 | 21.7 | 21.7 |
| gemma4-12b | easy_005 | 2 | 14.0 | 14.0 |
| gemma4-12b | easy_009 | 1 | 13.4 | 15.9 |
| gemma4-12b | easy_010 | 1 | 9.5 | 13.1 |
| gemma4-12b | easy_020 | 2 | 27.9 | 27.9 |
| gemma4-12b | medium_009 | 1 | 14.8 | 21.4 |
| gemma4-12b | medium_010 | 1 | 18.2 | 23.8 |
| gemma4-12b | medium_016 | 2 | 10.7 | 10.7 |
| gemma4-12b | medium_020 | 2 | 9.6 | 9.7 |
| gemma4-12b | hard_016 | 2 | 45.5 | 55.5 |
| gemma4-12b | hard_018 | 1 | 34.2 | 41.1 |
| gemma4-12b | hard_019 | 2 | 24.2 | 24.2 |
| gemma4-12b | hard_020 | 2 | 22.6 | 22.6 |
| ministral-3-14b | easy_005 | 2 | 9.8 | 9.8 |
| ministral-3-14b | easy_009 | 2 | 6.8 | 6.8 |
| ministral-3-14b | easy_010 | 1 | 6.3 | 10.4 |
| ministral-3-14b | easy_020 | 2 | 6.7 | 6.7 |
| ministral-3-14b | medium_009 | 2 | 14.7 | 14.8 |
| ministral-3-14b | medium_010 | 1 | 8.7 | 14.2 |
| ministral-3-14b | medium_016 | 2 | 7.9 | 7.9 |
| ministral-3-14b | medium_020 | 2 | 8.6 | 8.6 |
| ministral-3-14b | hard_016 | 10 | 88.0 | 129.5 |
| ministral-3-14b | hard_018 | 8 | 67.2 | 77.5 |
| ministral-3-14b | hard_019 | 3 | 36.1 | 38.6 |
| ministral-3-14b | hard_020 | 2 | 17.0 | 17.0 |
| qwen3.6-36b | easy_005 | 10 | 54.6 | 54.8 |
| qwen3.6-36b | easy_009 | 1 | 7.8 | 10.3 |
| qwen3.6-36b | easy_010 | 1 | 6.8 | 10.5 |
| qwen3.6-36b | easy_020 | 2 | 27.4 | 27.4 |
| qwen3.6-36b | medium_009 | 1 | 25.7 | 32.2 |
| qwen3.6-36b | medium_010 | 1 | 20.7 | 26.3 |
| qwen3.6-36b | medium_016 | 4 | 16.0 | 16.1 |
| qwen3.6-36b | medium_020 | 10 | 27.4 | 27.7 |
| qwen3.6-36b | hard_016 | 1 | 26.8 | 31.9 |
| qwen3.6-36b | hard_018 | 1 | 33.0 | 35.6 |
| qwen3.6-36b | hard_019 | 10 | 19.6 | 19.9 |
| qwen3.6-36b | hard_020 | 10 | 74.0 | 74.2 |
