# Experiment 2026-11-08_0334_e4_b3_detailed

- **started**: 2026-11-08T03:34:23+01:00
- **wall-clock seconds**: 6053.8
- **finished**: 2026-11-08T05:15:17+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r7) | UNSOLVABLE ok (r7) | UNSOLVABLE ok (r2) |
| qwen3.6-36b | failed (r10) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | failed (r10) | failed (r10) | solved (r2) | solved (r2) | failed (r10) | failed (r10) |
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r4) | failed (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 0/6 | 6 | 0 | - | 6/6 | 6 | 36/37 | 39364 | 5959 | 242 | 223 | 18.6 | 6.0 |
| qwen3.6-36b | 6/6 | 0 | 3 | 1.5 | 1/6 | 0 | 11/61 | 78201 | 9169 | 440 | 419 | 34.9 | 6.9 |
| qwen3.8-flash-next | 4/6 | 2 | 4 | 1.0 | 6/6 | 0 | 24/24 | 66207 | 5681 | 332 | 308 | 25.7 | 12.8 |
| gemma4-12b | 6/6 | 0 | 5 | 1.2 | 6/6 | 0 | 19/19 | 22249 | 4226 | 243 | 229 | 19.0 | 12.0 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| ministral-3-14b | 36/37 | 16 | 4 | 0 |
| qwen3.6-36b | 11/61 | 1 | 0 | 0 |
| qwen3.8-flash-next | 16/24 | 6 | 0 | 0 |
| gemma4-12b | 19/19 | 6 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> 4 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x4 |
| ministral-3-14b | medium_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | 5 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x5 |
| ministral-3-14b | hard_018 | UNSOLVABLE? -> 4 (-0/+3) -> 3 (-2/+1) -> UNSOLVABLE? (-2/+0) -> 3 (-0/+2) -> UNSOLVABLE? (-2/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x6, Book Consistency x2, Rule 7 x2 |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> 5 (-0/+2) -> 1 (-2/+1) -> 2 (-1/+2) -> 1 (-2/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x4, Topic Hierarchy Consistency x1, Turtle syntax x1 |
| ministral-3-14b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | easy_009 | 2 -> 0 (-1/+0) | Book Consistency x2 |
| qwen3.6-36b | easy_010 | 0 | - |
| qwen3.6-36b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | medium_009 | 0 | - |
| qwen3.6-36b | medium_010 | 0 | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.6-36b | hard_018 | 15 -> 0 (-8/+0) | Rule 3 x7, Topic Hierarchy Consistency x6, Rule 4 x1 |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | 0 | - |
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
| gemma4-12b | medium_010 | 0 | - |
| gemma4-12b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_016 | 0 | - |
| gemma4-12b | hard_018 | 2 -> 0 (-1/+0) | Rule 3 x2 |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2101 | 616 | 3.4 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2769 | 642 | 3.6 |
| ministral-3-14b | easy_009 | 1 | 1 | UNSOLVABLE? | - | - | 2109 | 424 | 2.5 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | none | none | 2585 | 880 | 4.9 |
| ministral-3-14b | easy_010 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 451 | 2.5 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | none | none | 2619 | 570 | 3.2 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 492 | 2.7 |
| ministral-3-14b | easy_020 | 2 | 1 | 4 | none | Rule 3 @ S3 | 2666 | 1005 | 5.6 |
| ministral-3-14b | easy_020 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S3 | none | 3927 | 277 | 1.6 |
| ministral-3-14b | easy_020 | 4 | 1 | UNSOLVABLE | none | none | 4256 | 983 | 5.5 |
| ministral-3-14b | medium_009 | 1 | 1 | UNSOLVABLE? | - | - | 2475 | 1181 | 6.5 |
| ministral-3-14b | medium_009 | 2 | 1 | UNSOLVABLE | none | none | 3708 | 646 | 3.6 |
| ministral-3-14b | medium_010 | 1 | 1 | UNSOLVABLE? | - | - | 2449 | 656 | 3.6 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE | none | none | 3157 | 800 | 4.5 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 541 | 3.0 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3087 | 565 | 3.2 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 1145 | 6.4 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3673 | 628 | 3.5 |
| ministral-3-14b | hard_016 | 1 | 1 | 5 | - | - | 2609 | 1280 | 7.1 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S5 | none | 4209 | 1359 | 7.6 |
| ministral-3-14b | hard_016 | 3 | 1 | UNSOLVABLE | none | none | 5619 | 1235 | 7.0 |
| ministral-3-14b | hard_018 | 1 | 1 | UNSOLVABLE? | - | - | 2673 | 1279 | 7.1 |
| ministral-3-14b | hard_018 | 2 | 1 | 4 | none | Book Consistency @ B10, Rule 3 @ S4, Rule 7 @ S4 | 4004 | 1373 | 7.7 |
| ministral-3-14b | hard_018 | 3 | 1 | 3 | Rule 3 @ S4, Rule 7 @ S4 | Rule 3 @ S3 | 5629 | 1845 | 10.4 |
| ministral-3-14b | hard_018 | 4 | 1 | UNSOLVABLE? | Book Consistency @ B10, Rule 3 @ S3 | none | 7677 | 1159 | 6.6 |
| ministral-3-14b | hard_018 | 5 | 1 | 3 | none | Rule 3 @ S3, Rule 7 @ S2 | 8888 | 1783 | 10.3 |
| ministral-3-14b | hard_018 | 6 | 1 | UNSOLVABLE? | Rule 3 @ S3, Rule 7 @ S2 | none | 10888 | 362 | 2.2 |
| ministral-3-14b | hard_018 | 7 | 1 | UNSOLVABLE | none | none | 11302 | 2096 | 12.2 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 2530 | 14.1 |
| ministral-3-14b | hard_019 | 2 | 1 | 5 | none | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 5205 | 1631 | 9.2 |
| ministral-3-14b | hard_019 | 3 | 0 | 1 | Rule 3 @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 7150 | 1395 | 8.0 |
| ministral-3-14b | hard_019 | 4 | 1 | 2 | Turtle syntax @ - | Rule 4 @ S4, Shelf Consistency @ S5 | 8747 | 1766 | 10.2 |
| ministral-3-14b | hard_019 | 5 | 1 | 1 | Rule 4 @ S4, Shelf Consistency @ S5 | Rule 6 @ B7 | 10647 | 1828 | 10.6 |
| ministral-3-14b | hard_019 | 6 | 1 | UNSOLVABLE? | Rule 6 @ B7 | none | 12578 | 303 | 1.8 |
| ministral-3-14b | hard_019 | 7 | 1 | UNSOLVABLE | none | none | 12933 | 980 | 5.8 |
| ministral-3-14b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2663 | 1559 | 8.7 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4274 | 1099 | 6.2 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 3738 | 19.4 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 6105 | 1110 | 6.0 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 7421 | 1530 | 8.3 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 9155 | 1449 | 7.8 |
| qwen3.6-36b | easy_005 | 5 | 0 | 1 | none | none | 10808 | 1449 | 7.8 |
| qwen3.6-36b | easy_005 | 6 | 0 | 1 | none | none | 12461 | 1449 | 7.9 |
| qwen3.6-36b | easy_005 | 7 | 0 | 1 | none | none | 14114 | 5 | 0.3 |
| qwen3.6-36b | easy_005 | 8 | 0 | 1 | none | none | 14313 | 5 | 0.2 |
| qwen3.6-36b | easy_005 | 9 | 0 | 1 | none | none | 14512 | 1449 | 7.9 |
| qwen3.6-36b | easy_005 | 10 | 0 | 1 | none | none | 16165 | 1449 | 8.0 |
| qwen3.6-36b | easy_009 | 1 | 1 | 2 | - | - | 2170 | 2725 | 14.1 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck | none | 5071 | 1024 | 5.5 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2177 | 2004 | 11.6 |
| qwen3.6-36b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2183 | 3070 | 16.0 |
| qwen3.6-36b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 5310 | 790 | 4.3 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 5909 | 30.8 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 4462 | 23.3 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 2624 | 13.7 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 5413 | 314 | 1.8 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 5931 | 903 | 4.8 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 7039 | 506 | 2.9 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 7748 | 305 | 1.7 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 8257 | 320 | 1.8 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 8781 | 272 | 1.6 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 9256 | 294 | 1.7 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 9754 | 294 | 1.7 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 10252 | 256 | 1.5 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 1824 | 9.5 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 4596 | 212 | 1.2 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 5012 | 5 | 0.1 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 5211 | 5 | 0.1 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 5410 | 5 | 0.1 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 5609 | 5 | 0.2 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 5808 | 5 | 0.1 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 6007 | 5 | 0.2 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 6206 | 5 | 0.1 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 6405 | 5 | 0.2 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 4520 | 23.6 |
| qwen3.6-36b | hard_016 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7450 | 1633 | 8.8 |
| qwen3.6-36b | hard_018 | 1 | 1 | 15 | - | - | 2759 | 8698 | 45.6 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S4, Rule 3 @ S5 (+4 more) | none | 12300 | 3320 | 18.0 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 5666 | 29.6 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 8577 | 959 | 5.2 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 9740 | 959 | 5.2 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 10903 | 5 | 0.2 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 11102 | 5 | 0.2 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 11301 | 5 | 0.2 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 11500 | 5 | 0.2 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 11699 | 5 | 0.2 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 11898 | 5 | 0.2 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 12097 | 5 | 0.2 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 3593 | 18.8 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 6547 | 765 | 4.2 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 7516 | 765 | 4.1 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 8485 | 765 | 4.2 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 9454 | 917 | 5.0 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 10575 | 765 | 4.2 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 11544 | 765 | 4.2 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 12513 | 765 | 4.2 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 13482 | 765 | 4.3 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 14451 | 765 | 4.2 |
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1847 | 9.4 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2383 | 1154 | 5.8 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 1680 | 7.6 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 1747 | 7.8 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 2332 | 11.5 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2426 | 1739 | 8.3 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2597 | 4044 | 19.1 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3440 | 15.6 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 1419 | 7.2 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2770 | 946 | 4.3 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 1006 | 4.7 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2739 | 1215 | 5.6 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 3307 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 8 | none | none | 3882 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 8 | none | none | 4448 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 19.0 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 3381 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 3967 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 8 | none | none | 4553 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 2084 | 10.2 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 2932 | 1493 | 7.5 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 3467 | 16.1 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3084 | 3826 | 17.9 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2343 | 23.8 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 4576 | 441 | 4.8 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 762 | 7.7 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 891 | 9.0 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 1258 | 12.6 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3512 | 303 | 3.2 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1700 | 17.3 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1889 | 19.2 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 838 | 8.5 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3468 | 612 | 6.3 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 630 | 6.4 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3243 | 543 | 5.6 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1973 | 20.4 |
| gemma4-12b | hard_018 | 1 | 1 | 2 | - | - | 2738 | 1783 | 18.3 |
| gemma4-12b | hard_018 | 2 | 1 | 0 | Rule 3 @ S3 | none | 4698 | 1213 | 12.9 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1810 | 18.5 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 4560 | 1049 | 11.2 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 1398 | 14.3 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4190 | 813 | 8.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_005 | 2 | 7.0 | 7.0 |
| ministral-3-14b | easy_009 | 2 | 7.3 | 7.4 |
| ministral-3-14b | easy_010 | 2 | 5.7 | 5.7 |
| ministral-3-14b | easy_020 | 4 | 15.5 | 17.2 |
| ministral-3-14b | medium_009 | 2 | 10.2 | 10.2 |
| ministral-3-14b | medium_010 | 2 | 8.1 | 8.1 |
| ministral-3-14b | medium_016 | 2 | 6.2 | 6.2 |
| ministral-3-14b | medium_020 | 2 | 9.9 | 9.9 |
| ministral-3-14b | hard_016 | 3 | 21.7 | 24.1 |
| ministral-3-14b | hard_018 | 7 | 56.6 | 64.6 |
| ministral-3-14b | hard_019 | 7 | 59.6 | 66.8 |
| ministral-3-14b | hard_020 | 2 | 14.9 | 14.9 |
| qwen3.6-36b | easy_005 | 10 | 73.6 | 73.7 |
| qwen3.6-36b | easy_009 | 2 | 19.7 | 22.6 |
| qwen3.6-36b | easy_010 | 1 | 11.6 | 13.2 |
| qwen3.6-36b | easy_020 | 2 | 20.3 | 20.3 |
| qwen3.6-36b | medium_009 | 1 | 30.8 | 32.8 |
| qwen3.6-36b | medium_010 | 1 | 23.3 | 25.1 |
| qwen3.6-36b | medium_016 | 10 | 33.3 | 33.8 |
| qwen3.6-36b | medium_020 | 10 | 12.0 | 12.2 |
| qwen3.6-36b | hard_016 | 2 | 32.3 | 36.9 |
| qwen3.6-36b | hard_018 | 2 | 63.6 | 69.1 |
| qwen3.6-36b | hard_019 | 10 | 41.3 | 41.8 |
| qwen3.6-36b | hard_020 | 10 | 57.4 | 58.0 |
| qwen3.8-flash-next | easy_005 | 2 | 15.1 | 15.1 |
| qwen3.8-flash-next | easy_009 | 1 | 7.6 | 9.1 |
| qwen3.8-flash-next | easy_010 | 1 | 7.8 | 9.3 |
| qwen3.8-flash-next | easy_020 | 2 | 19.8 | 19.8 |
| qwen3.8-flash-next | medium_009 | 1 | 19.1 | 21.2 |
| qwen3.8-flash-next | medium_010 | 1 | 15.6 | 17.2 |
| qwen3.8-flash-next | medium_016 | 2 | 11.5 | 11.5 |
| qwen3.8-flash-next | medium_020 | 2 | 10.3 | 10.3 |
| qwen3.8-flash-next | hard_016 | 4 | 75.0 | 83.2 |
| qwen3.8-flash-next | hard_018 | 4 | 74.3 | 83.8 |
| qwen3.8-flash-next | hard_019 | 2 | 17.7 | 17.7 |
| qwen3.8-flash-next | hard_020 | 2 | 34.0 | 34.0 |
| gemma4-12b | easy_005 | 2 | 28.5 | 28.5 |
| gemma4-12b | easy_009 | 1 | 7.7 | 9.2 |
| gemma4-12b | easy_010 | 1 | 9.0 | 10.6 |
| gemma4-12b | easy_020 | 2 | 15.8 | 15.8 |
| gemma4-12b | medium_009 | 1 | 17.3 | 19.3 |
| gemma4-12b | medium_010 | 1 | 19.2 | 20.9 |
| gemma4-12b | medium_016 | 2 | 14.9 | 14.9 |
| gemma4-12b | medium_020 | 2 | 12.0 | 12.1 |
| gemma4-12b | hard_016 | 1 | 20.4 | 22.6 |
| gemma4-12b | hard_018 | 2 | 31.2 | 36.7 |
| gemma4-12b | hard_019 | 2 | 29.7 | 29.7 |
| gemma4-12b | hard_020 | 2 | 22.8 | 22.8 |
