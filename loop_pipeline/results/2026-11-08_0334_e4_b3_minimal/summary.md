# Experiment 2026-11-08_0334_e4_b3_minimal

- **started**: 2026-11-08T03:34:23+01:00
- **wall-clock seconds**: 6053.8
- **finished**: 2026-11-08T05:15:17+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r4) | failed (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r9) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) |
| qwen3.6-36b | failed (r9) | solved (r1) | failed (r6) | failed (r4) | solved (r1) | solved (r1) | failed (r9) | failed (r10) | failed (r4) | solved (r1) | failed (r10) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 4/6 | 2 | 3 | 1.2 | 6/6 | 0 | 25/25 | 65117 | 5328 | 324 | 299 | 24.9 | 12.0 |
| gemma4-12b | 6/6 | 0 | 4 | 1.3 | 6/6 | 0 | 20/20 | 25776 | 4418 | 279 | 267 | 22.2 | 13.3 |
| ministral-3-14b | 2/6 | 4 | 2 | 1.0 | 6/6 | 4 | 31/33 | 37070 | 5774 | 228 | 209 | 17.4 | 6.3 |
| qwen3.6-36b | 4/6 | 2 | 4 | 1.0 | 0/6 | 0 | 14/66 | 119677 | 10940 | 669 | 641 | 53.4 | 9.7 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 17/25 | 7 | 1 | 1 |
| gemma4-12b | 20/20 | 8 | 2 | 2 |
| ministral-3-14b | 31/33 | 13 | 4 | 0 |
| qwen3.6-36b | 16/66 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | UNSOLVABLE? -> 0 (-0/+0) | - |
| qwen3.8-flash-next | medium_010 | 0 | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_016 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x24, Book Consistency x4, Shelf Consistency x4 |
| qwen3.8-flash-next | hard_018 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x24, Book Consistency x4, Shelf Consistency x4 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_009 | 0 | - |
| gemma4-12b | easy_010 | 0 | - |
| gemma4-12b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_009 | 0 | - |
| gemma4-12b | medium_010 | UNSOLVABLE? -> 0 (-0/+0) | - |
| gemma4-12b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_016 | UNSOLVABLE? -> 0 (-0/+0) | - |
| gemma4-12b | hard_018 | 0 | - |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_010 | 0 | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | 0 | - |
| ministral-3-14b | medium_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | UNSOLVABLE? -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> 1 (-1/+1) -> 3 (-1/+1) -> UNSOLVABLE? (-1/+0) -> 4 (-0/+2) -> UNSOLVABLE (-2/+0) | Topic Hierarchy Consistency x6, Rule 4 x3, Turtle syntax x1 |
| ministral-3-14b | hard_018 | UNSOLVABLE? -> 6 (-0/+3) -> 1 (-2/+0) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x4, Book Consistency x2, Rule 4 x1 |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_020 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9 |
| qwen3.6-36b | easy_009 | 0 | - |
| qwen3.6-36b | easy_010 | 7 -> 7 (-0/+0) -> 7 (-0/+0) -> 7 (-0/+0) -> 7 (-0/+0) -> 7 (-0/+0) | Book Consistency x42 |
| qwen3.6-36b | easy_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| qwen3.6-36b | medium_009 | 0 | - |
| qwen3.6-36b | medium_010 | 0 | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 19 -> 2 (-3/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x13, Topic Hierarchy Consistency x12 |
| qwen3.6-36b | hard_018 | 0 | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1835 | 8.8 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2506 | 1675 | 8.0 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 2517 | 10.9 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 1475 | 6.8 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 2297 | 11.0 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2528 | 539 | 2.6 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | UNSOLVABLE? | - | - | 2597 | 3292 | 15.7 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 0 | none | none | 2945 | 4062 | 17.8 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3373 | 14.9 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 832 | 4.2 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2762 | 759 | 3.7 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 1108 | 5.2 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2830 | 638 | 3.0 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 2861 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 8 | none | none | 2990 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 8 | none | none | 3119 | 4096 | 19.3 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 2924 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 3053 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 8 | none | none | 3182 | 4096 | 17.8 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 2548 | 12.3 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3048 | 1522 | 6.9 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 2439 | 11.8 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3047 | 1438 | 7.0 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2315 | 23.5 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 4548 | 963 | 10.5 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 754 | 7.7 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 1021 | 10.4 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 996 | 10.1 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3250 | 395 | 4.1 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1747 | 17.8 |
| gemma4-12b | medium_010 | 1 | 1 | UNSOLVABLE? | - | - | 2529 | 2551 | 26.1 |
| gemma4-12b | medium_010 | 2 | 1 | 0 | none | none | 5137 | 2037 | 22.2 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 1129 | 11.5 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3759 | 421 | 4.4 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 340 | 3.5 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2953 | 411 | 4.2 |
| gemma4-12b | hard_016 | 1 | 1 | UNSOLVABLE? | - | - | 2675 | 1531 | 15.6 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | none | none | 4263 | 2791 | 29.7 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 2054 | 21.0 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1236 | 12.6 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3986 | 292 | 3.1 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 2095 | 21.4 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4887 | 697 | 7.5 |
| ministral-3-14b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2101 | 1035 | 5.7 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3188 | 213 | 1.2 |
| ministral-3-14b | easy_009 | 1 | 1 | UNSOLVABLE? | - | - | 2109 | 438 | 2.4 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | none | none | 2599 | 386 | 2.2 |
| ministral-3-14b | easy_010 | 1 | 1 | 0 | - | - | 2116 | 609 | 3.4 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 1102 | 6.1 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3276 | 798 | 4.5 |
| ministral-3-14b | medium_009 | 1 | 1 | 0 | - | - | 2475 | 2168 | 12.2 |
| ministral-3-14b | medium_010 | 1 | 1 | UNSOLVABLE? | - | - | 2449 | 882 | 4.9 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE | none | none | 3383 | 1638 | 9.1 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 1422 | 7.9 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3968 | 939 | 5.3 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 666 | 3.7 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3194 | 1020 | 5.8 |
| ministral-3-14b | hard_016 | 1 | 1 | UNSOLVABLE? | - | - | 2609 | 1759 | 9.8 |
| ministral-3-14b | hard_016 | 2 | 1 | 1 | none | Rule 4 @ S5 | 4420 | 1195 | 6.7 |
| ministral-3-14b | hard_016 | 3 | 1 | UNSOLVABLE? | Rule 4 @ S5 | none | 5676 | 1082 | 6.1 |
| ministral-3-14b | hard_016 | 4 | 0 | 1 | none | Turtle syntax @ - | 6810 | 1147 | 6.5 |
| ministral-3-14b | hard_016 | 5 | 1 | 1 | Turtle syntax @ - | Rule 4 @ S2 | 8065 | 951 | 5.5 |
| ministral-3-14b | hard_016 | 6 | 1 | 3 | Rule 4 @ S2 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 9077 | 995 | 5.8 |
| ministral-3-14b | hard_016 | 7 | 1 | UNSOLVABLE? | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10133 | 334 | 2.0 |
| ministral-3-14b | hard_016 | 8 | 1 | 4 | none | Rule 4 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 10519 | 919 | 5.4 |
| ministral-3-14b | hard_016 | 9 | 1 | UNSOLVABLE | Rule 4 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11499 | 1341 | 7.8 |
| ministral-3-14b | hard_018 | 1 | 1 | UNSOLVABLE? | - | - | 2673 | 696 | 3.9 |
| ministral-3-14b | hard_018 | 2 | 1 | 6 | none | Book Consistency @ B10, Rule 3 @ S3, Rule 4 @ S3 | 3421 | 2053 | 11.4 |
| ministral-3-14b | hard_018 | 3 | 1 | 1 | Rule 3 @ S3, Rule 4 @ S3 | none | 5535 | 1553 | 8.8 |
| ministral-3-14b | hard_018 | 4 | 1 | UNSOLVABLE? | Book Consistency @ B10 | none | 7149 | 1128 | 6.4 |
| ministral-3-14b | hard_018 | 5 | 1 | UNSOLVABLE | none | none | 8329 | 1044 | 6.0 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 2627 | 14.6 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 5302 | 1774 | 10.0 |
| ministral-3-14b | hard_020 | 1 | 0 | 1 | - | - | 2663 | 1424 | 7.9 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 4195 | 568 | 3.2 |
| ministral-3-14b | hard_020 | 3 | 1 | UNSOLVABLE | none | none | 4815 | 1164 | 6.5 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 3691 | 19.1 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 5966 | 1294 | 7.0 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 7373 | 1294 | 7.0 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 8780 | 1288 | 6.9 |
| qwen3.6-36b | easy_005 | 5 | 0 | 1 | none | none | 10181 | 1288 | 6.9 |
| qwen3.6-36b | easy_005 | 6 | 0 | 1 | none | none | 11582 | 1288 | 7.0 |
| qwen3.6-36b | easy_005 | 7 | 0 | 1 | none | none | 12983 | 1288 | 7.0 |
| qwen3.6-36b | easy_005 | 8 | 0 | 1 | none | none | 14384 | 1288 | 7.0 |
| qwen3.6-36b | easy_005 | 9 | 0 | 1 | none | none | 15785 | 1288 | 7.2 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 1803 | 9.3 |
| qwen3.6-36b | easy_010 | 1 | 1 | 7 | - | - | 2177 | 1908 | 9.9 |
| qwen3.6-36b | easy_010 | 2 | 1 | 7 | none | none | 4152 | 2278 | 12.0 |
| qwen3.6-36b | easy_010 | 3 | 1 | 7 | none | none | 6497 | 2471 | 13.1 |
| qwen3.6-36b | easy_010 | 4 | 1 | 7 | none | none | 9035 | 1655 | 8.9 |
| qwen3.6-36b | easy_010 | 5 | 1 | 7 | none | none | 10757 | 1264 | 6.8 |
| qwen3.6-36b | easy_010 | 6 | 1 | 7 | none | none | 12088 | 1462 | 7.9 |
| qwen3.6-36b | easy_020 | 1 | 0 | 1 | - | - | 2183 | 2480 | 12.9 |
| qwen3.6-36b | easy_020 | 2 | 0 | 1 | none | none | 4776 | 1665 | 8.9 |
| qwen3.6-36b | easy_020 | 3 | 0 | 1 | none | none | 6554 | 1665 | 8.8 |
| qwen3.6-36b | easy_020 | 4 | 0 | 1 | none | none | 8332 | 1665 | 8.9 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 6497 | 35.6 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 4236 | 22.1 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 3532 | 18.4 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 6179 | 1376 | 7.4 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 7668 | 1421 | 7.7 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 9202 | 1421 | 7.7 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 10736 | 1421 | 7.7 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 12270 | 1421 | 7.7 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 13804 | 1421 | 7.8 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 15338 | 1421 | 7.8 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 16872 | 1421 | 7.8 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 2051 | 10.7 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 4681 | 1421 | 7.5 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 6215 | 762 | 4.1 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 7090 | 830 | 4.5 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 8033 | 827 | 4.5 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 8973 | 889 | 4.9 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 9975 | 836 | 4.5 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 10924 | 916 | 5.0 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 11953 | 916 | 5.0 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 12982 | 918 | 5.1 |
| qwen3.6-36b | hard_016 | 1 | 1 | 19 | - | - | 2696 | 3961 | 20.7 |
| qwen3.6-36b | hard_016 | 2 | 1 | 2 | Rule 3 @ S2, Rule 3 @ S5, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6724 | 2967 | 15.7 |
| qwen3.6-36b | hard_016 | 3 | 1 | 2 | none | none | 9758 | 2927 | 15.7 |
| qwen3.6-36b | hard_016 | 4 | 1 | 2 | none | none | 12752 | 2939 | 15.8 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2759 | 6886 | 36.0 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 3933 | 20.5 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 6754 | 1326 | 7.1 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 8193 | 1327 | 7.1 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 9633 | 1338 | 7.3 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 11084 | 1338 | 7.3 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 12535 | 1338 | 7.3 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 13986 | 1338 | 7.3 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 15437 | 1338 | 7.4 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 16888 | 1332 | 7.4 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 18333 | 1332 | 7.4 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 4662 | 24.3 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 7524 | 982 | 5.3 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 8619 | 1065 | 5.8 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 9797 | 1024 | 5.5 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 10934 | 1032 | 5.6 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 12079 | 975 | 5.3 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 13167 | 1030 | 5.7 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 14310 | 975 | 5.4 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 15398 | 975 | 5.4 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 16486 | 1060 | 5.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 2 | 16.8 | 16.8 |
| qwen3.8-flash-next | easy_009 | 1 | 10.9 | 12.4 |
| qwen3.8-flash-next | easy_010 | 1 | 6.8 | 8.7 |
| qwen3.8-flash-next | easy_020 | 2 | 13.5 | 13.6 |
| qwen3.8-flash-next | medium_009 | 2 | 33.5 | 35.7 |
| qwen3.8-flash-next | medium_010 | 1 | 14.9 | 16.6 |
| qwen3.8-flash-next | medium_016 | 2 | 7.9 | 7.9 |
| qwen3.8-flash-next | medium_020 | 2 | 8.2 | 8.2 |
| qwen3.8-flash-next | hard_016 | 4 | 74.3 | 82.3 |
| qwen3.8-flash-next | hard_018 | 4 | 74.0 | 83.7 |
| qwen3.8-flash-next | hard_019 | 2 | 19.1 | 19.1 |
| qwen3.8-flash-next | hard_020 | 2 | 18.8 | 18.8 |
| gemma4-12b | easy_005 | 2 | 34.0 | 34.0 |
| gemma4-12b | easy_009 | 1 | 7.7 | 9.3 |
| gemma4-12b | easy_010 | 1 | 10.4 | 12.0 |
| gemma4-12b | easy_020 | 2 | 14.2 | 14.2 |
| gemma4-12b | medium_009 | 1 | 17.8 | 19.8 |
| gemma4-12b | medium_010 | 2 | 48.3 | 50.1 |
| gemma4-12b | medium_016 | 2 | 15.9 | 15.9 |
| gemma4-12b | medium_020 | 2 | 7.7 | 7.7 |
| gemma4-12b | hard_016 | 2 | 45.3 | 47.7 |
| gemma4-12b | hard_018 | 1 | 21.0 | 23.7 |
| gemma4-12b | hard_019 | 2 | 15.7 | 15.7 |
| gemma4-12b | hard_020 | 2 | 28.9 | 29.0 |
| ministral-3-14b | easy_005 | 2 | 7.0 | 7.0 |
| ministral-3-14b | easy_009 | 2 | 4.6 | 4.6 |
| ministral-3-14b | easy_010 | 1 | 3.4 | 5.1 |
| ministral-3-14b | easy_020 | 2 | 10.6 | 10.6 |
| ministral-3-14b | medium_009 | 1 | 12.2 | 14.2 |
| ministral-3-14b | medium_010 | 2 | 14.0 | 14.1 |
| ministral-3-14b | medium_016 | 2 | 13.1 | 13.2 |
| ministral-3-14b | medium_020 | 2 | 9.5 | 9.5 |
| ministral-3-14b | hard_016 | 9 | 55.5 | 65.2 |
| ministral-3-14b | hard_018 | 5 | 36.5 | 42.2 |
| ministral-3-14b | hard_019 | 2 | 24.6 | 24.6 |
| ministral-3-14b | hard_020 | 3 | 17.7 | 17.7 |
| qwen3.6-36b | easy_005 | 9 | 75.2 | 75.3 |
| qwen3.6-36b | easy_009 | 1 | 9.3 | 10.8 |
| qwen3.6-36b | easy_010 | 6 | 58.7 | 68.5 |
| qwen3.6-36b | easy_020 | 4 | 39.5 | 39.5 |
| qwen3.6-36b | medium_009 | 1 | 35.6 | 37.7 |
| qwen3.6-36b | medium_010 | 1 | 22.1 | 23.8 |
| qwen3.6-36b | medium_016 | 9 | 80.0 | 80.1 |
| qwen3.6-36b | medium_020 | 10 | 55.9 | 56.1 |
| qwen3.6-36b | hard_016 | 4 | 67.9 | 77.2 |
| qwen3.6-36b | hard_018 | 1 | 36.0 | 38.8 |
| qwen3.6-36b | hard_019 | 10 | 86.1 | 86.4 |
| qwen3.6-36b | hard_020 | 10 | 74.2 | 74.5 |
