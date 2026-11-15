# Combined experiment report: shared_hard10_detailed_rep1

- **note**: Offline aggregation of two disjoint five-problem batches on two computers, not a new inference run. Model batch e2e s sums the two source batch durations; no common wall-clock duration is reported.
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_009', 'hard_010', 'hard_012', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_009 (unsolv) | hard_010 (unsolv) | hard_012 (solv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | solved (r1) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r2) | solved (r1) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | solved (r2) | solved (r1) | solved (r2) | solved (r2) |
| qwen3.5-122b | solved (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) | solved (r2) | solved (r1) |
| gemma4-12b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) | solved (r1) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 5/6 | 1 | 5 | 1.0 | 4/4 | 1 | 16/16 | 50329 | 7074 | 176 | 168 | 16.8 | 10.5 |
| qwen3.8-27b | 6/6 | 0 | 6 | 1.0 | 4/4 | 0 | 15/15 | 49831 | 7336 | 173 | 162 | 16.2 | 10.8 |
| qwen3.6-36b | 6/6 | 0 | 2 | 1.7 | 0/4 | 0 | 10/22 | 59924 | 7860 | 358 | 345 | 34.5 | 15.7 |
| qwen3.5-122b | 5/6 | 1 | 2 | 1.6 | 4/4 | 1 | 18/19 | 83544 | 11192 | 926 | 905 | 90.5 | 47.6 |
| gemma4-12b | 6/6 | 0 | 3 | 1.5 | 4/4 | 0 | 17/17 | 29691 | 5324 | 348 | 326 | 32.6 | 19.2 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 16/16 | 5 | 0 | 0 |
| qwen3.8-27b | 15/15 | 4 | 1 | 0 |
| qwen3.6-36b | 11/22 | 0 | 0 | 0 |
| qwen3.5-122b | 19/19 | 5 | 0 | 0 |
| gemma4-12b | 17/17 | 4 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_005 | 0 | - |
| maki-chat | hard_006 | 3 -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Rule 4 x3 |
| maki-chat | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_012 | 0 | - |
| maki-chat | hard_014 | 0 | - |
| maki-chat | hard_016 | 0 | - |
| maki-chat | hard_017 | 0 | - |
| qwen3.8-27b | hard_005 | 0 | - |
| qwen3.8-27b | hard_006 | 0 | - |
| qwen3.8-27b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_008 | UNSOLVABLE? -> 3 (-0/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x2, Rule 4 x1 |
| qwen3.8-27b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_012 | 0 | - |
| qwen3.8-27b | hard_014 | 0 | - |
| qwen3.8-27b | hard_016 | 0 | - |
| qwen3.8-27b | hard_017 | 0 | - |
| qwen3.6-36b | hard_005 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.6-36b | hard_006 | 0 | - |
| qwen3.6-36b | hard_007 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_008 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_009 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_010 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_012 | 3 -> 0 (-2/+0) | Topic Hierarchy Consistency x2, Shelf Consistency x1 |
| qwen3.6-36b | hard_014 | 0 | - |
| qwen3.6-36b | hard_016 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.6-36b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.5-122b | hard_005 | 0 | - |
| qwen3.5-122b | hard_006 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_008 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.5-122b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_012 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.5-122b | hard_014 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| qwen3.5-122b | hard_016 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.5-122b | hard_017 | 0 | - |
| gemma4-12b | hard_005 | 0 | - |
| gemma4-12b | hard_006 | 0 | - |
| gemma4-12b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_012 | 1 -> 0 (-1/+0) | Shelf Consistency x1 |
| gemma4-12b | hard_014 | 3 -> 0 (-2/+0) | Rule 7 x2, Topic Hierarchy Consistency x1 |
| gemma4-12b | hard_016 | 0 | - |
| gemma4-12b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 1 | 0 | - | - | 2720 | 3639 | 11.7 |
| maki-chat | hard_006 | 1 | 1 | 3 | - | - | 2754 | 911 | 2.4 |
| maki-chat | hard_006 | 2 | 1 | UNSOLVABLE? | Rule 4 @ S1, Rule 4 @ S5, Rule 4 @ S6 | none | 3842 | 6842 | 23.9 |
| maki-chat | hard_006 | 3 | 1 | UNSOLVABLE | none | none | 10745 | 2169 | 8.3 |
| maki-chat | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3262 | 10.4 |
| maki-chat | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6082 | 2086 | 7.1 |
| maki-chat | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 2888 | 9.4 |
| maki-chat | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 5697 | 2048 | 8.0 |
| maki-chat | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 940 | 3.7 |
| maki-chat | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3731 | 267 | 1.3 |
| maki-chat | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2563 | 10.0 |
| maki-chat | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5366 | 1120 | 3.8 |
| maki-chat | hard_012 | 1 | 1 | 0 | - | - | 2775 | 6806 | 19.3 |
| maki-chat | hard_014 | 1 | 1 | 0 | - | - | 2749 | 5410 | 18.4 |
| maki-chat | hard_016 | 1 | 1 | 0 | - | - | 2696 | 4895 | 16.6 |
| maki-chat | hard_017 | 1 | 1 | 0 | - | - | 2724 | 4483 | 14.1 |
| qwen3.8-27b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 4637 | 14.1 |
| qwen3.8-27b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 5712 | 17.7 |
| qwen3.8-27b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3969 | 13.8 |
| qwen3.8-27b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6789 | 466 | 2.0 |
| qwen3.8-27b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 4289 | 14.4 |
| qwen3.8-27b | hard_008 | 2 | 1 | 3 | none | Rule 3 @ S2, Rule 4 @ S4 | 7098 | 871 | 2.2 |
| qwen3.8-27b | hard_008 | 3 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 4 @ S4 | none | 8181 | 389 | 1.7 |
| qwen3.8-27b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 2344 | 8.0 |
| qwen3.8-27b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 5135 | 529 | 2.1 |
| qwen3.8-27b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2803 | 9.8 |
| qwen3.8-27b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5606 | 710 | 2.6 |
| qwen3.8-27b | hard_012 | 1 | 1 | 0 | - | - | 2775 | 4945 | 15.7 |
| qwen3.8-27b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 5687 | 18.5 |
| qwen3.8-27b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 6642 | 21.1 |
| qwen3.8-27b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 5838 | 18.5 |
| qwen3.6-36b | hard_005 | 1 | 1 | 3 | - | - | 2720 | 5112 | 26.9 |
| qwen3.6-36b | hard_005 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8134 | 1744 | 9.5 |
| qwen3.6-36b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 5354 | 28.0 |
| qwen3.6-36b | hard_007 | 1 | 0 | 1 | - | - | 2759 | 2432 | 12.8 |
| qwen3.6-36b | hard_007 | 2 | 0 | 1 | none | none | 5397 | 484 | 2.7 |
| qwen3.6-36b | hard_007 | 3 | 0 | 1 | none | none | 6083 | 5 | 0.2 |
| qwen3.6-36b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 4871 | 26.7 |
| qwen3.6-36b | hard_008 | 2 | 0 | 1 | none | none | 7767 | 1281 | 7.9 |
| qwen3.6-36b | hard_008 | 3 | 0 | 1 | none | none | 9252 | 1281 | 7.3 |
| qwen3.6-36b | hard_009 | 1 | 0 | 1 | - | - | 2730 | 1592 | 10.2 |
| qwen3.6-36b | hard_009 | 2 | 0 | 1 | none | none | 4525 | 582 | 3.7 |
| qwen3.6-36b | hard_009 | 3 | 0 | 1 | none | none | 5310 | 582 | 3.9 |
| qwen3.6-36b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 2120 | 12.8 |
| qwen3.6-36b | hard_010 | 2 | 0 | 1 | none | none | 5067 | 703 | 4.4 |
| qwen3.6-36b | hard_010 | 3 | 0 | 1 | none | none | 5973 | 703 | 4.3 |
| qwen3.6-36b | hard_012 | 1 | 1 | 3 | - | - | 2775 | 8213 | 43.0 |
| qwen3.6-36b | hard_012 | 2 | 1 | 0 | Shelf Consistency @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11199 | 3106 | 16.8 |
| qwen3.6-36b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 5610 | 33.5 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 6697 | 41.7 |
| qwen3.6-36b | hard_016 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9627 | 1688 | 11.4 |
| qwen3.6-36b | hard_017 | 1 | 1 | 2 | - | - | 2724 | 4368 | 28.8 |
| qwen3.6-36b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7275 | 1396 | 8.8 |
| qwen3.5-122b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 8577 | 96.2 |
| qwen3.5-122b | hard_006 | 1 | 1 | UNSOLVABLE? | - | - | 2754 | 9276 | 103.3 |
| qwen3.5-122b | hard_006 | 2 | 1 | UNSOLVABLE | none | none | 12087 | 1365 | 16.3 |
| qwen3.5-122b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 9379 | 106.8 |
| qwen3.5-122b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 12195 | 560 | 7.2 |
| qwen3.5-122b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 16384 | 165.9 |
| qwen3.5-122b | hard_008 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 19290 | 317 | 4.2 |
| qwen3.5-122b | hard_008 | 3 | 1 | UNSOLVABLE | none | none | 19664 | 703 | 6.4 |
| qwen3.5-122b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 908 | 10.8 |
| qwen3.5-122b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3695 | 284 | 4.0 |
| qwen3.5-122b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 1768 | 19.9 |
| qwen3.5-122b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 4566 | 770 | 9.0 |
| qwen3.5-122b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 8258 | 69.8 |
| qwen3.5-122b | hard_012 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11212 | 1361 | 12.4 |
| qwen3.5-122b | hard_014 | 1 | 1 | 1 | - | - | 2749 | 7700 | 86.4 |
| qwen3.5-122b | hard_014 | 2 | 1 | 0 | Rule 4 @ S6 | none | 10556 | 1696 | 20.0 |
| qwen3.5-122b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 5509 | 65.4 |
| qwen3.5-122b | hard_016 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8439 | 1301 | 15.6 |
| qwen3.5-122b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 7428 | 85.3 |
| gemma4-12b | hard_005 | 1 | 1 | 0 | - | - | 2704 | 1872 | 19.7 |
| gemma4-12b | hard_006 | 1 | 1 | 0 | - | - | 2736 | 6450 | 72.6 |
| gemma4-12b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2740 | 1804 | 19.7 |
| gemma4-12b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 4601 | 474 | 5.4 |
| gemma4-12b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 2591 | 28.0 |
| gemma4-12b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 5376 | 271 | 3.2 |
| gemma4-12b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2714 | 508 | 5.5 |
| gemma4-12b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3279 | 365 | 4.0 |
| gemma4-12b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2731 | 995 | 11.2 |
| gemma4-12b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 3783 | 438 | 4.8 |
| gemma4-12b | hard_012 | 1 | 1 | 1 | - | - | 2759 | 4058 | 43.2 |
| gemma4-12b | hard_012 | 2 | 1 | 0 | Shelf Consistency @ S1 | none | 6922 | 1739 | 19.6 |
| gemma4-12b | hard_014 | 1 | 1 | 3 | - | - | 2732 | 1861 | 19.8 |
| gemma4-12b | hard_014 | 2 | 1 | 0 | Rule 7 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4818 | 1695 | 19.1 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1540 | 17.6 |
| gemma4-12b | hard_017 | 1 | 1 | 2 | - | - | 2712 | 1915 | 20.8 |
| gemma4-12b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4810 | 1115 | 12.2 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 11.7 | 13.0 |
| maki-chat | hard_006 | 3 | 34.5 | 36.0 |
| maki-chat | hard_007 | 2 | 17.5 | 17.5 |
| maki-chat | hard_008 | 2 | 17.4 | 17.4 |
| maki-chat | hard_009 | 2 | 5.0 | 5.0 |
| maki-chat | hard_010 | 2 | 13.8 | 13.8 |
| maki-chat | hard_012 | 1 | 19.3 | 20.7 |
| maki-chat | hard_014 | 1 | 18.4 | 19.6 |
| maki-chat | hard_016 | 1 | 16.6 | 17.7 |
| maki-chat | hard_017 | 1 | 14.1 | 15.3 |
| qwen3.8-27b | hard_005 | 1 | 14.1 | 15.4 |
| qwen3.8-27b | hard_006 | 1 | 17.7 | 19.1 |
| qwen3.8-27b | hard_007 | 2 | 15.9 | 15.9 |
| qwen3.8-27b | hard_008 | 3 | 18.3 | 20.9 |
| qwen3.8-27b | hard_009 | 2 | 10.2 | 10.2 |
| qwen3.8-27b | hard_010 | 2 | 12.5 | 12.5 |
| qwen3.8-27b | hard_012 | 1 | 15.7 | 17.1 |
| qwen3.8-27b | hard_014 | 1 | 18.5 | 19.8 |
| qwen3.8-27b | hard_016 | 1 | 21.1 | 22.1 |
| qwen3.8-27b | hard_017 | 1 | 18.5 | 19.7 |
| qwen3.6-36b | hard_005 | 2 | 36.4 | 39.0 |
| qwen3.6-36b | hard_006 | 1 | 28.0 | 29.4 |
| qwen3.6-36b | hard_007 | 3 | 15.7 | 15.8 |
| qwen3.6-36b | hard_008 | 3 | 41.9 | 41.9 |
| qwen3.6-36b | hard_009 | 3 | 17.8 | 17.9 |
| qwen3.6-36b | hard_010 | 3 | 21.5 | 21.5 |
| qwen3.6-36b | hard_012 | 2 | 59.8 | 62.6 |
| qwen3.6-36b | hard_014 | 1 | 33.5 | 34.8 |
| qwen3.6-36b | hard_016 | 2 | 53.1 | 55.2 |
| qwen3.6-36b | hard_017 | 2 | 37.6 | 40.0 |
| qwen3.5-122b | hard_005 | 1 | 96.2 | 99.4 |
| qwen3.5-122b | hard_006 | 2 | 119.6 | 121.9 |
| qwen3.5-122b | hard_007 | 2 | 114.0 | 114.0 |
| qwen3.5-122b | hard_008 | 3 | 176.5 | 176.5 |
| qwen3.5-122b | hard_009 | 2 | 14.7 | 14.8 |
| qwen3.5-122b | hard_010 | 2 | 28.9 | 28.9 |
| qwen3.5-122b | hard_012 | 2 | 82.2 | 87.2 |
| qwen3.5-122b | hard_014 | 2 | 106.4 | 111.1 |
| qwen3.5-122b | hard_016 | 2 | 81.0 | 85.0 |
| qwen3.5-122b | hard_017 | 1 | 85.3 | 87.6 |
| gemma4-12b | hard_005 | 1 | 19.7 | 22.1 |
| gemma4-12b | hard_006 | 1 | 72.6 | 75.1 |
| gemma4-12b | hard_007 | 2 | 25.1 | 25.1 |
| gemma4-12b | hard_008 | 2 | 31.1 | 31.1 |
| gemma4-12b | hard_009 | 2 | 9.5 | 9.6 |
| gemma4-12b | hard_010 | 2 | 16.0 | 16.0 |
| gemma4-12b | hard_012 | 2 | 62.8 | 67.8 |
| gemma4-12b | hard_014 | 2 | 38.8 | 43.7 |
| gemma4-12b | hard_016 | 1 | 17.6 | 19.6 |
| gemma4-12b | hard_017 | 2 | 33.0 | 37.9 |
