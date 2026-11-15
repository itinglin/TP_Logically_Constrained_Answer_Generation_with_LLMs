# Experiment 2026-11-08_0148_e4_b2_minimal

- **started**: 2026-11-08T01:48:52+01:00
- **wall-clock seconds**: 6331.9
- **finished**: 2026-11-08T03:34:23+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r6) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r3) | solved (r3) | solved (r1) | UNSOLVABLE ok (r2) | solved (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r7) | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r5) | UNSOLVABLE ok (r7) |
| qwen3.6-36b | failed (r7) | solved (r1) | failed (r6) | failed (r6) | failed (r5) | solved (r1) | failed (r10) | failed (r10) | failed (r6) | solved (r1) | failed (r8) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 4/6 | 2 | 3 | 1.2 | 6/6 | 0 | 24/28 | 80889 | 5770 | 392 | 368 | 30.7 | 13.2 |
| gemma4-12b | 6/6 | 0 | 6 | 1.0 | 6/6 | 0 | 18/18 | 22164 | 4140 | 240 | 227 | 19.0 | 12.6 |
| ministral-3-14b | 3/6 | 3 | 1 | 2.3 | 6/6 | 3 | 37/41 | 54047 | 6508 | 336 | 306 | 25.5 | 7.5 |
| qwen3.6-36b | 3/6 | 3 | 3 | 1.0 | 0/6 | 0 | 20/71 | 126662 | 10683 | 722 | 681 | 56.8 | 9.6 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 16/28 | 6 | 0 | 0 |
| gemma4-12b | 18/18 | 6 | 0 | 0 |
| ministral-3-14b | 38/41 | 15 | 6 | 2 |
| qwen3.6-36b | 20/71 | 0 | 0 | 0 |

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
| qwen3.8-flash-next | hard_016 | 8 -> 1 (-3/+1) -> 8 (-1/+3) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_018 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 1 (-3/+1) -> 1 (-0/+0) | Topic Hierarchy Consistency x18, Book Consistency x3, Shelf Consistency x3 |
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
| gemma4-12b | hard_016 | 0 | - |
| gemma4-12b | hard_018 | 0 | - |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_005 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| ministral-3-14b | easy_009 | 1 -> UNSOLVABLE? (-1/+0) -> 0 (-0/+0) | Turtle syntax x1 |
| ministral-3-14b | easy_010 | 0 | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | 6 -> UNSOLVABLE? (-2/+0) -> 0 (-0/+0) | Rule 3 x6 |
| ministral-3-14b | medium_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | 3 -> 3 (-0/+0) -> UNSOLVABLE? (-1/+0) -> 3 (-0/+1) -> 8 (-0/+3) -> UNSOLVABLE? (-4/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x12, Shelf Consistency x5 |
| ministral-3-14b | hard_018 | UNSOLVABLE? -> 6 (-0/+4) -> UNSOLVABLE? (-4/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x4, Rule 4 x1, Rule 7 x1 |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> 1 (-0/+1) -> 7 (-1/+3) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x6, Turtle syntax x1, Topic Hierarchy Consistency x1 |
| ministral-3-14b | hard_020 | 1 -> UNSOLVABLE? (-1/+0) -> 6 (-0/+4) -> 8 (-3/+3) -> 5 (-2/+1) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x9, Rule 3 x3, Rule 4 x2 |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x7 |
| qwen3.6-36b | easy_009 | 0 | - |
| qwen3.6-36b | easy_010 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 4 x24, Shelf Consistency x24 |
| qwen3.6-36b | easy_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x6 |
| qwen3.6-36b | medium_009 | 10 -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) | Book Consistency x50 |
| qwen3.6-36b | medium_010 | 0 | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 3 -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) | Topic Hierarchy Consistency x18 |
| qwen3.6-36b | hard_018 | 0 | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x8 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1700 | 8.2 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2403 | 1112 | 5.5 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 878 | 4.0 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 1664 | 7.7 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 2222 | 11.2 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2474 | 1300 | 6.7 |
| qwen3.8-flash-next | medium_009 | 1 | 0 | 1 | - | - | 2597 | 4096 | 18.5 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 0 | Turtle syntax @ - | none | 2727 | 3957 | 18.0 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3191 | 14.0 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 863 | 3.9 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2760 | 833 | 4.0 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 1080 | 5.0 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2786 | 1529 | 7.2 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 17.5 |
| qwen3.8-flash-next | hard_016 | 2 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 2861 | 4096 | 17.5 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3654 | 4096 | 19.2 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 8 | none | none | 3783 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 8 | none | none | 3912 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 8 | none | none | 4041 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 2924 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 3053 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_018 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 3182 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_018 | 5 | 0 | 1 | none | none | 3780 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 2962 | 14.1 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3001 | 3545 | 16.9 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 2561 | 11.8 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3060 | 2340 | 10.9 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1412 | 14.3 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3645 | 1702 | 17.7 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 1387 | 14.0 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 1007 | 10.3 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 745 | 7.5 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2999 | 329 | 3.5 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1403 | 14.3 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1635 | 16.6 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 574 | 5.8 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3204 | 456 | 4.7 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 792 | 8.0 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3405 | 714 | 7.4 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1538 | 15.6 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 3480 | 36.0 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 2489 | 25.5 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 5239 | 493 | 5.4 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 1266 | 13.0 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4058 | 742 | 7.8 |
| ministral-3-14b | easy_005 | 1 | 0 | 1 | - | - | 2101 | 1162 | 6.5 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3371 | 716 | 4.1 |
| ministral-3-14b | easy_005 | 3 | 1 | UNSOLVABLE | none | none | 4139 | 1109 | 6.3 |
| ministral-3-14b | easy_009 | 1 | 0 | 1 | - | - | 2109 | 808 | 4.5 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 3025 | 597 | 3.4 |
| ministral-3-14b | easy_009 | 3 | 1 | 0 | none | none | 3674 | 752 | 4.3 |
| ministral-3-14b | easy_010 | 1 | 1 | 0 | - | - | 2116 | 892 | 5.0 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 993 | 5.5 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3167 | 925 | 5.2 |
| ministral-3-14b | medium_009 | 1 | 1 | 6 | - | - | 2475 | 1857 | 10.4 |
| ministral-3-14b | medium_009 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S3 | none | 4393 | 1806 | 10.1 |
| ministral-3-14b | medium_009 | 3 | 1 | 0 | none | none | 6251 | 1461 | 8.3 |
| ministral-3-14b | medium_010 | 1 | 1 | UNSOLVABLE? | - | - | 2449 | 1175 | 6.5 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE | none | none | 3676 | 855 | 4.8 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 1438 | 8.0 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3984 | 778 | 4.4 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 738 | 4.1 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3266 | 896 | 5.0 |
| ministral-3-14b | hard_016 | 1 | 1 | 3 | - | - | 2609 | 2132 | 11.8 |
| ministral-3-14b | hard_016 | 2 | 1 | 3 | none | none | 4802 | 1448 | 8.2 |
| ministral-3-14b | hard_016 | 3 | 1 | UNSOLVABLE? | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6311 | 835 | 4.8 |
| ministral-3-14b | hard_016 | 4 | 1 | 3 | none | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7198 | 1147 | 6.6 |
| ministral-3-14b | hard_016 | 5 | 1 | 8 | none | Shelf Consistency @ S2, Shelf Consistency @ S4, Shelf Consistency @ S5 | 8406 | 1098 | 6.3 |
| ministral-3-14b | hard_016 | 6 | 1 | UNSOLVABLE? | Shelf Consistency @ S2, Shelf Consistency @ S4, Shelf Consistency @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9565 | 303 | 1.8 |
| ministral-3-14b | hard_016 | 7 | 1 | UNSOLVABLE | none | none | 9920 | 1806 | 10.5 |
| ministral-3-14b | hard_018 | 1 | 1 | UNSOLVABLE? | - | - | 2673 | 771 | 4.3 |
| ministral-3-14b | hard_018 | 2 | 1 | 6 | none | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S6, Rule 7 @ S4 | 3496 | 2787 | 15.6 |
| ministral-3-14b | hard_018 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S4, Rule 4 @ S6, Rule 7 @ S4 | none | 6344 | 1180 | 6.8 |
| ministral-3-14b | hard_018 | 4 | 1 | UNSOLVABLE | none | none | 7576 | 1716 | 9.8 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 1611 | 8.9 |
| ministral-3-14b | hard_019 | 2 | 0 | 1 | none | Turtle syntax @ - | 4286 | 1043 | 5.8 |
| ministral-3-14b | hard_019 | 3 | 1 | 7 | Turtle syntax @ - | Rule 3 @ S1, Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 5437 | 1538 | 8.7 |
| ministral-3-14b | hard_019 | 4 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7036 | 851 | 4.9 |
| ministral-3-14b | hard_019 | 5 | 1 | UNSOLVABLE | none | none | 7939 | 1260 | 7.2 |
| ministral-3-14b | hard_020 | 1 | 0 | 1 | - | - | 2663 | 2011 | 11.2 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4735 | 1140 | 6.4 |
| ministral-3-14b | hard_020 | 3 | 1 | 6 | none | Book Consistency @ B5, Rule 4 @ S2, Rule 7 @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 5927 | 3057 | 17.3 |
| ministral-3-14b | hard_020 | 4 | 1 | 8 | Book Consistency @ B5, Rule 4 @ S2, Rule 7 @ S2 | Rule 3 @ S3, Rule 4 @ S3, Shelf Consistency @ S2 | 9045 | 1264 | 7.3 |
| ministral-3-14b | hard_020 | 5 | 1 | 5 | Rule 3 @ S3, Rule 4 @ S3 | Rule 7 @ S6 | 10370 | 2586 | 15.0 |
| ministral-3-14b | hard_020 | 6 | 1 | UNSOLVABLE? | Rule 7 @ S6, Shelf Consistency @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 13017 | 454 | 2.7 |
| ministral-3-14b | hard_020 | 7 | 1 | UNSOLVABLE | none | none | 13523 | 3051 | 18.0 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 4218 | 22.1 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 6493 | 657 | 3.7 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 7263 | 664 | 3.7 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 8040 | 666 | 3.7 |
| qwen3.6-36b | easy_005 | 5 | 0 | 1 | none | none | 8819 | 615 | 3.5 |
| qwen3.6-36b | easy_005 | 6 | 0 | 1 | none | none | 9547 | 666 | 3.7 |
| qwen3.6-36b | easy_005 | 7 | 0 | 1 | none | none | 10326 | 615 | 3.5 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 1945 | 10.1 |
| qwen3.6-36b | easy_010 | 1 | 1 | 8 | - | - | 2177 | 2557 | 13.3 |
| qwen3.6-36b | easy_010 | 2 | 1 | 8 | none | none | 4801 | 1452 | 7.8 |
| qwen3.6-36b | easy_010 | 3 | 1 | 8 | none | none | 6320 | 1320 | 7.1 |
| qwen3.6-36b | easy_010 | 4 | 1 | 8 | none | none | 7707 | 1265 | 6.9 |
| qwen3.6-36b | easy_010 | 5 | 1 | 8 | none | none | 9039 | 1434 | 7.9 |
| qwen3.6-36b | easy_010 | 6 | 1 | 8 | none | none | 10540 | 1381 | 7.5 |
| qwen3.6-36b | easy_020 | 1 | 0 | 1 | - | - | 2183 | 4119 | 21.5 |
| qwen3.6-36b | easy_020 | 2 | 0 | 1 | none | none | 6415 | 2539 | 13.5 |
| qwen3.6-36b | easy_020 | 3 | 0 | 1 | none | none | 9067 | 1484 | 8.1 |
| qwen3.6-36b | easy_020 | 4 | 0 | 1 | none | none | 10664 | 1098 | 6.0 |
| qwen3.6-36b | easy_020 | 5 | 0 | 1 | none | none | 11875 | 962 | 5.3 |
| qwen3.6-36b | easy_020 | 6 | 0 | 1 | none | none | 12950 | 1450 | 8.6 |
| qwen3.6-36b | medium_009 | 1 | 1 | 10 | - | - | 2561 | 5953 | 31.1 |
| qwen3.6-36b | medium_009 | 2 | 1 | 10 | none | none | 8581 | 2935 | 15.7 |
| qwen3.6-36b | medium_009 | 3 | 1 | 10 | none | none | 11583 | 2866 | 15.5 |
| qwen3.6-36b | medium_009 | 4 | 1 | 10 | none | none | 14516 | 2831 | 15.4 |
| qwen3.6-36b | medium_009 | 5 | 1 | 10 | none | none | 17414 | 2831 | 15.5 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 5048 | 26.3 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 1538 | 8.0 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 4231 | 804 | 4.3 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 5148 | 804 | 4.3 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 6065 | 804 | 4.3 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 6982 | 804 | 4.4 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 7899 | 804 | 4.3 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 8816 | 804 | 4.4 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 9733 | 804 | 4.4 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 10650 | 804 | 4.4 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 11567 | 804 | 4.4 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 2844 | 14.8 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 5520 | 985 | 5.3 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 6618 | 985 | 5.3 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 7716 | 979 | 5.3 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 8808 | 985 | 5.4 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 9906 | 979 | 5.3 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 10998 | 541 | 3.1 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 11652 | 985 | 5.4 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 12750 | 985 | 5.4 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 13848 | 979 | 5.4 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 3942 | 20.6 |
| qwen3.6-36b | hard_016 | 2 | 1 | 3 | none | none | 6705 | 2497 | 13.2 |
| qwen3.6-36b | hard_016 | 3 | 1 | 3 | none | none | 9269 | 3296 | 17.6 |
| qwen3.6-36b | hard_016 | 4 | 1 | 3 | none | none | 12632 | 2618 | 14.2 |
| qwen3.6-36b | hard_016 | 5 | 1 | 3 | none | none | 15317 | 3292 | 17.9 |
| qwen3.6-36b | hard_016 | 6 | 1 | 3 | none | none | 18676 | 2618 | 14.4 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2759 | 5899 | 30.8 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 4500 | 23.5 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 7321 | 1544 | 8.3 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 8978 | 1565 | 8.4 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 10656 | 1565 | 8.4 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 12334 | 1565 | 8.5 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 14012 | 1565 | 8.6 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 15690 | 1565 | 8.6 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 17368 | 1565 | 8.7 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 3732 | 20.6 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 6594 | 1038 | 6.4 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 7745 | 1088 | 5.9 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 8946 | 1088 | 5.9 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 10147 | 1088 | 5.9 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 11348 | 1088 | 6.0 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 12549 | 1088 | 6.0 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 13750 | 1088 | 6.0 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 14951 | 1088 | 6.0 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 16152 | 1088 | 6.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 2 | 13.8 | 13.8 |
| qwen3.8-flash-next | easy_009 | 1 | 4.0 | 5.3 |
| qwen3.8-flash-next | easy_010 | 1 | 7.7 | 9.2 |
| qwen3.8-flash-next | easy_020 | 2 | 17.9 | 17.9 |
| qwen3.8-flash-next | medium_009 | 2 | 36.5 | 38.6 |
| qwen3.8-flash-next | medium_010 | 1 | 14.0 | 15.8 |
| qwen3.8-flash-next | medium_016 | 2 | 7.9 | 7.9 |
| qwen3.8-flash-next | medium_020 | 2 | 12.2 | 12.2 |
| qwen3.8-flash-next | hard_016 | 6 | 109.5 | 119.7 |
| qwen3.8-flash-next | hard_018 | 5 | 91.0 | 98.0 |
| qwen3.8-flash-next | hard_019 | 2 | 31.0 | 31.0 |
| qwen3.8-flash-next | hard_020 | 2 | 22.8 | 22.8 |
| gemma4-12b | easy_005 | 2 | 32.0 | 32.0 |
| gemma4-12b | easy_009 | 1 | 14.0 | 15.5 |
| gemma4-12b | easy_010 | 1 | 10.3 | 11.9 |
| gemma4-12b | easy_020 | 2 | 11.0 | 11.0 |
| gemma4-12b | medium_009 | 1 | 14.3 | 16.4 |
| gemma4-12b | medium_010 | 1 | 16.6 | 18.4 |
| gemma4-12b | medium_016 | 2 | 10.5 | 10.5 |
| gemma4-12b | medium_020 | 2 | 15.4 | 15.4 |
| gemma4-12b | hard_016 | 1 | 15.6 | 17.9 |
| gemma4-12b | hard_018 | 1 | 36.0 | 38.8 |
| gemma4-12b | hard_019 | 2 | 30.9 | 30.9 |
| gemma4-12b | hard_020 | 2 | 20.8 | 20.8 |
| ministral-3-14b | easy_005 | 3 | 16.9 | 16.9 |
| ministral-3-14b | easy_009 | 3 | 12.2 | 13.5 |
| ministral-3-14b | easy_010 | 1 | 5.0 | 6.5 |
| ministral-3-14b | easy_020 | 2 | 10.7 | 10.8 |
| ministral-3-14b | medium_009 | 3 | 28.8 | 32.9 |
| ministral-3-14b | medium_010 | 2 | 11.3 | 11.3 |
| ministral-3-14b | medium_016 | 2 | 12.4 | 12.4 |
| ministral-3-14b | medium_020 | 2 | 9.1 | 9.1 |
| ministral-3-14b | hard_016 | 7 | 49.9 | 59.4 |
| ministral-3-14b | hard_018 | 4 | 36.4 | 39.1 |
| ministral-3-14b | hard_019 | 5 | 35.5 | 38.2 |
| ministral-3-14b | hard_020 | 7 | 78.0 | 86.2 |
| qwen3.6-36b | easy_005 | 7 | 43.8 | 44.0 |
| qwen3.6-36b | easy_009 | 1 | 10.1 | 11.6 |
| qwen3.6-36b | easy_010 | 6 | 50.5 | 59.6 |
| qwen3.6-36b | easy_020 | 6 | 63.1 | 63.1 |
| qwen3.6-36b | medium_009 | 5 | 93.1 | 103.6 |
| qwen3.6-36b | medium_010 | 1 | 26.3 | 28.1 |
| qwen3.6-36b | medium_016 | 10 | 47.4 | 47.6 |
| qwen3.6-36b | medium_020 | 10 | 60.7 | 60.9 |
| qwen3.6-36b | hard_016 | 6 | 97.9 | 111.9 |
| qwen3.6-36b | hard_018 | 1 | 30.8 | 33.5 |
| qwen3.6-36b | hard_019 | 8 | 83.0 | 83.5 |
| qwen3.6-36b | hard_020 | 10 | 74.7 | 75.0 |
