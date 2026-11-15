# Experiment 2026-11-07_2356_e4_b1_minimal

- **started**: 2026-11-07T23:56:04+01:00
- **wall-clock seconds**: 6766.2
- **finished**: 2026-11-08T01:48:51+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r3) | failed (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r3) | failed (r10) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r3) | failed (r3) | UNSOLVABLE ok (r2) |
| qwen3.6-36b | failed (r6) | solved (r1) | solved (r1) | failed (r9) | solved (r1) | solved (r1) | failed (r3) | failed (r10) | solved (r2) | solved (r1) | failed (r7) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 5/6 | 1 | 3 | 1.6 | 6/6 | 0 | 23/24 | 65964 | 5455 | 348 | 306 | 25.5 | 12.7 |
| gemma4-12b | 6/6 | 0 | 5 | 1.2 | 6/6 | 0 | 19/19 | 22934 | 4251 | 273 | 241 | 20.0 | 12.7 |
| ministral-3-14b | 2/6 | 4 | 1 | 2.0 | 5/6 | 3 | 34/35 | 41375 | 5567 | 312 | 240 | 20.0 | 6.9 |
| qwen3.6-36b | 6/6 | 0 | 5 | 1.2 | 0/6 | 0 | 7/52 | 89165 | 9805 | 522 | 488 | 40.6 | 9.4 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 17/24 | 6 | 0 | 0 |
| gemma4-12b | 19/19 | 6 | 0 | 0 |
| ministral-3-14b | 34/35 | 13 | 5 | 1 |
| qwen3.6-36b | 8/52 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_010 | 0 | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_016 | 8 -> 8 (-0/+0) -> 0 (-3/+0) | Topic Hierarchy Consistency x12, Book Consistency x2, Shelf Consistency x2 |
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
| gemma4-12b | hard_016 | 1 -> 0 (-1/+0) | Rule 3 x1 |
| gemma4-12b | hard_018 | 0 | - |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_009 | 0 | - |
| ministral-3-14b | easy_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | 10 -> UNSOLVABLE? (-3/+0) -> 0 (-0/+0) | Rule 3 x9, Rule 4 x1 |
| ministral-3-14b | medium_010 | 17 -> 17 (-0/+0) -> UNSOLVABLE? (-17/+0) -> 17 (-0/+17) -> 17 (-0/+0) -> UNSOLVABLE? (-17/+0) -> 17 (-0/+17) -> UNSOLVABLE? (-17/+0) -> 18 (-0/+18) -> 18 (-0/+0) | Rule 4 x56, Rule 1 x28, Rule 2 x21 |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| ministral-3-14b | hard_018 | 7 -> UNSOLVABLE? (-6/+0) -> UNSOLVABLE (-0/+0) | Rule 7 x3, Book Consistency x2, Rule 3 x2 |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> 5 (-0/+3) -> 6 (-1/+2) | Rule 3 x6, Topic Hierarchy Consistency x2, Rule 2 x1 |
| ministral-3-14b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x6 |
| qwen3.6-36b | easy_009 | 0 | - |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9 |
| qwen3.6-36b | medium_009 | 0 | - |
| qwen3.6-36b | medium_010 | 0 | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.6-36b | hard_018 | 0 | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x7 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1406 | 7.6 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2397 | 3332 | 15.9 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 1403 | 6.4 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 753 | 3.4 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 1491 | 7.8 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2410 | 873 | 4.3 |
| qwen3.8-flash-next | medium_009 | 1 | 0 | 1 | - | - | 2597 | 4096 | 18.6 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 0 | Turtle syntax @ - | none | 3057 | 3218 | 14.7 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3311 | 14.9 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 2787 | 13.2 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2946 | 2394 | 11.6 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 1075 | 6.2 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2748 | 909 | 4.5 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 2861 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 2990 | 3706 | 15.6 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 2924 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 3053 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 8 | none | none | 3182 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 2977 | 14.4 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3017 | 1438 | 6.9 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 3475 | 16.1 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3090 | 2744 | 12.7 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2722 | 28.1 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 4955 | 468 | 5.2 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 643 | 6.6 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 1140 | 11.6 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 1015 | 10.4 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3269 | 605 | 6.4 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1326 | 13.9 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1732 | 18.3 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 578 | 6.0 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3208 | 241 | 3.3 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 776 | 7.9 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3389 | 820 | 8.6 |
| gemma4-12b | hard_016 | 1 | 1 | 1 | - | - | 2675 | 2135 | 22.5 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | Rule 3 @ S5 | none | 4877 | 2512 | 27.6 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 1955 | 20.0 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1360 | 13.9 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 4110 | 457 | 4.9 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 1439 | 14.7 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4231 | 1010 | 10.6 |
| ministral-3-14b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2101 | 926 | 5.5 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3079 | 780 | 4.4 |
| ministral-3-14b | easy_009 | 1 | 1 | 0 | - | - | 2109 | 810 | 4.8 |
| ministral-3-14b | easy_010 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 696 | 4.0 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | none | none | 2864 | 1143 | 6.4 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 1054 | 5.9 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3228 | 1231 | 6.9 |
| ministral-3-14b | medium_009 | 1 | 1 | 10 | - | - | 2475 | 516 | 3.2 |
| ministral-3-14b | medium_009 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S2 | none | 3052 | 526 | 3.1 |
| ministral-3-14b | medium_009 | 3 | 1 | 0 | none | none | 3630 | 835 | 4.7 |
| ministral-3-14b | medium_010 | 1 | 1 | 17 | - | - | 2449 | 1080 | 6.3 |
| ministral-3-14b | medium_010 | 2 | 1 | 17 | none | none | 3590 | 1227 | 7.1 |
| ministral-3-14b | medium_010 | 3 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | none | 4878 | 777 | 5.0 |
| ministral-3-14b | medium_010 | 4 | 1 | 17 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | 5707 | 826 | 4.8 |
| ministral-3-14b | medium_010 | 5 | 1 | 17 | none | none | 6594 | 932 | 6.2 |
| ministral-3-14b | medium_010 | 6 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | none | 7587 | 385 | 3.1 |
| ministral-3-14b | medium_010 | 7 | 1 | 17 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | 8024 | 604 | 3.6 |
| ministral-3-14b | medium_010 | 8 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+13 more) | none | 8689 | 401 | 2.7 |
| ministral-3-14b | medium_010 | 9 | 1 | 18 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3 (+14 more) | 9142 | 617 | 3.7 |
| ministral-3-14b | medium_010 | 10 | 1 | 18 | none | none | 9820 | 743 | 4.8 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 1156 | 6.7 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3702 | 1415 | 8.1 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 574 | 3.3 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3102 | 1828 | 10.4 |
| ministral-3-14b | hard_016 | 1 | 0 | 1 | - | - | 2609 | 1219 | 7.0 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3936 | 1014 | 6.0 |
| ministral-3-14b | hard_016 | 3 | 1 | UNSOLVABLE | none | none | 5002 | 445 | 2.9 |
| ministral-3-14b | hard_018 | 1 | 1 | 7 | - | - | 2673 | 2811 | 15.7 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE? | Book Consistency @ B10, Book Consistency @ B8, Rule 3 @ S4, Rule 7 @ S3 (+2 more) | none | 5545 | 902 | 5.2 |
| ministral-3-14b | hard_018 | 3 | 1 | UNSOLVABLE | none | none | 6499 | 816 | 4.7 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 2268 | 12.6 |
| ministral-3-14b | hard_019 | 2 | 1 | 5 | none | Rule 2 @ B9, Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4943 | 3371 | 19.0 |
| ministral-3-14b | hard_019 | 3 | 1 | 6 | Rule 2 @ B9 | Rule 4 @ S4, Shelf Consistency @ S5 | 8375 | 4957 | 28.7 |
| ministral-3-14b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2663 | 840 | 4.7 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3555 | 1650 | 9.3 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 5974 | 31.9 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 8203 | 1661 | 9.0 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 9977 | 847 | 4.8 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 10937 | 773 | 4.4 |
| qwen3.6-36b | easy_005 | 5 | 0 | 1 | none | none | 11823 | 1429 | 7.8 |
| qwen3.6-36b | easy_005 | 6 | 0 | 1 | none | none | 13365 | 1429 | 7.9 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 2105 | 11.0 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2177 | 2037 | 10.8 |
| qwen3.6-36b | easy_020 | 1 | 0 | 1 | - | - | 2183 | 3975 | 21.0 |
| qwen3.6-36b | easy_020 | 2 | 0 | 1 | none | none | 6271 | 1162 | 6.3 |
| qwen3.6-36b | easy_020 | 3 | 0 | 1 | none | none | 7546 | 1168 | 6.7 |
| qwen3.6-36b | easy_020 | 4 | 0 | 1 | none | none | 8827 | 1162 | 6.3 |
| qwen3.6-36b | easy_020 | 5 | 0 | 1 | none | none | 10102 | 972 | 5.4 |
| qwen3.6-36b | easy_020 | 6 | 0 | 1 | none | none | 11187 | 1162 | 6.5 |
| qwen3.6-36b | easy_020 | 7 | 0 | 1 | none | none | 12462 | 972 | 5.4 |
| qwen3.6-36b | easy_020 | 8 | 0 | 1 | none | none | 13547 | 972 | 5.5 |
| qwen3.6-36b | easy_020 | 9 | 0 | 1 | none | none | 14632 | 972 | 5.6 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 5262 | 28.0 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 2995 | 16.1 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 1638 | 8.7 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 4331 | 790 | 4.3 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 5234 | 792 | 4.3 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 1814 | 9.6 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 4490 | 817 | 4.9 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 5420 | 779 | 4.2 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 6312 | 781 | 4.3 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 7206 | 777 | 4.5 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 8096 | 781 | 4.4 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 8990 | 777 | 4.6 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 9880 | 781 | 4.3 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 10774 | 781 | 4.5 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 11668 | 777 | 4.4 |
| qwen3.6-36b | hard_016 | 1 | 1 | 1 | - | - | 2696 | 5333 | 28.1 |
| qwen3.6-36b | hard_016 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8096 | 4836 | 28.8 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2759 | 7313 | 38.4 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 5477 | 31.4 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 8298 | 1066 | 5.8 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 9477 | 1066 | 5.9 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 10656 | 1066 | 5.8 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 11835 | 858 | 4.7 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 12806 | 858 | 4.8 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 13777 | 1066 | 5.9 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 3768 | 19.7 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 6630 | 890 | 4.9 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 7633 | 846 | 4.6 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 8592 | 835 | 4.6 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 9540 | 924 | 5.0 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 10577 | 926 | 5.1 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 11616 | 665 | 3.7 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 12394 | 927 | 5.1 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 13434 | 665 | 3.9 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 14212 | 666 | 3.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 2 | 23.6 | 23.6 |
| qwen3.8-flash-next | easy_009 | 1 | 6.4 | 8.7 |
| qwen3.8-flash-next | easy_010 | 1 | 3.4 | 7.5 |
| qwen3.8-flash-next | easy_020 | 2 | 12.1 | 12.1 |
| qwen3.8-flash-next | medium_009 | 2 | 33.3 | 39.8 |
| qwen3.8-flash-next | medium_010 | 1 | 14.9 | 20.5 |
| qwen3.8-flash-next | medium_016 | 2 | 24.8 | 24.8 |
| qwen3.8-flash-next | medium_020 | 2 | 10.7 | 10.7 |
| qwen3.8-flash-next | hard_016 | 3 | 52.3 | 67.2 |
| qwen3.8-flash-next | hard_018 | 4 | 74.1 | 83.4 |
| qwen3.8-flash-next | hard_019 | 2 | 21.3 | 21.3 |
| qwen3.8-flash-next | hard_020 | 2 | 28.7 | 28.7 |
| gemma4-12b | easy_005 | 2 | 33.3 | 33.4 |
| gemma4-12b | easy_009 | 1 | 6.6 | 8.8 |
| gemma4-12b | easy_010 | 1 | 11.6 | 16.5 |
| gemma4-12b | easy_020 | 2 | 16.9 | 16.9 |
| gemma4-12b | medium_009 | 1 | 13.9 | 20.3 |
| gemma4-12b | medium_010 | 1 | 18.3 | 23.9 |
| gemma4-12b | medium_016 | 2 | 9.3 | 9.3 |
| gemma4-12b | medium_020 | 2 | 16.5 | 16.5 |
| gemma4-12b | hard_016 | 2 | 50.0 | 60.5 |
| gemma4-12b | hard_018 | 1 | 20.0 | 22.6 |
| gemma4-12b | hard_019 | 2 | 18.7 | 18.7 |
| gemma4-12b | hard_020 | 2 | 25.3 | 25.3 |
| ministral-3-14b | easy_005 | 2 | 9.9 | 9.9 |
| ministral-3-14b | easy_009 | 1 | 4.8 | 7.2 |
| ministral-3-14b | easy_010 | 2 | 10.4 | 10.5 |
| ministral-3-14b | easy_020 | 2 | 12.8 | 12.8 |
| ministral-3-14b | medium_009 | 3 | 11.0 | 24.5 |
| ministral-3-14b | medium_010 | 10 | 47.3 | 94.8 |
| ministral-3-14b | medium_016 | 2 | 14.7 | 14.8 |
| ministral-3-14b | medium_020 | 2 | 13.7 | 13.7 |
| ministral-3-14b | hard_016 | 3 | 15.9 | 15.9 |
| ministral-3-14b | hard_018 | 3 | 25.5 | 28.3 |
| ministral-3-14b | hard_019 | 3 | 60.3 | 65.1 |
| ministral-3-14b | hard_020 | 2 | 14.0 | 14.1 |
| qwen3.6-36b | easy_005 | 6 | 65.8 | 65.9 |
| qwen3.6-36b | easy_009 | 1 | 11.0 | 13.4 |
| qwen3.6-36b | easy_010 | 1 | 10.8 | 15.9 |
| qwen3.6-36b | easy_020 | 9 | 68.7 | 68.9 |
| qwen3.6-36b | medium_009 | 1 | 28.0 | 34.6 |
| qwen3.6-36b | medium_010 | 1 | 16.1 | 21.7 |
| qwen3.6-36b | medium_016 | 3 | 17.3 | 17.4 |
| qwen3.6-36b | medium_020 | 10 | 49.7 | 50.0 |
| qwen3.6-36b | hard_016 | 2 | 56.9 | 68.1 |
| qwen3.6-36b | hard_018 | 1 | 38.4 | 41.1 |
| qwen3.6-36b | hard_019 | 7 | 64.4 | 64.7 |
| qwen3.6-36b | hard_020 | 10 | 60.5 | 60.7 |
