# Combined experiment report: shared_hard10_raw_rep1

- **note**: Offline aggregation of two disjoint five-problem batches on two computers, not a new inference run. Model batch e2e s sums the two source batch durations; no common wall-clock duration is reported.
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_009', 'hard_010', 'hard_012', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_009 (unsolv) | hard_010 (unsolv) | hard_012 (solv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | solved (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r3) | failed (r3) | UNSOLVABLE ok (r3) | failed (r3) | failed (r3) | solved (r2) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.5-122b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | failed (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) | solved (r1) | solved (r2) |
| gemma4-12b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r2) | solved (r1) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 6/6 | 0 | 6 | 1.0 | 4/4 | 0 | 14/14 | 51729 | 7489 | 179 | 171 | 17.1 | 12.2 |
| qwen3.8-27b | 6/6 | 0 | 4 | 1.5 | 4/4 | 0 | 17/17 | 57174 | 7609 | 195 | 185 | 18.5 | 10.9 |
| qwen3.6-36b | 5/6 | 1 | 4 | 1.2 | 1/4 | 0 | 8/21 | 71564 | 9223 | 413 | 406 | 40.6 | 19.3 |
| qwen3.5-122b | 5/6 | 1 | 4 | 1.2 | 3/4 | 1 | 15/18 | 101816 | 12351 | 1109 | 1095 | 109.5 | 60.8 |
| gemma4-12b | 5/6 | 1 | 3 | 1.4 | 4/4 | 1 | 17/17 | 22614 | 4701 | 267 | 250 | 25.0 | 14.7 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 14/14 | 4 | 0 | 0 |
| qwen3.8-27b | 17/17 | 5 | 1 | 1 |
| qwen3.6-36b | 8/21 | 1 | 0 | 0 |
| qwen3.5-122b | 16/18 | 5 | 1 | 0 |
| gemma4-12b | 17/17 | 5 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_005 | 0 | - |
| maki-chat | hard_006 | 0 | - |
| maki-chat | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_012 | 0 | - |
| maki-chat | hard_014 | 0 | - |
| maki-chat | hard_016 | 0 | - |
| maki-chat | hard_017 | 0 | - |
| qwen3.8-27b | hard_005 | 0 | - |
| qwen3.8-27b | hard_006 | 2 -> UNSOLVABLE? (-2/+0) -> 0 (-0/+0) | Rule 4 x2 |
| qwen3.8-27b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_012 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.8-27b | hard_014 | 0 | - |
| qwen3.8-27b | hard_016 | 0 | - |
| qwen3.8-27b | hard_017 | 0 | - |
| qwen3.6-36b | hard_005 | 0 | - |
| qwen3.6-36b | hard_006 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_007 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_008 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.6-36b | hard_009 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_010 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_012 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hard_014 | 0 | - |
| qwen3.6-36b | hard_016 | 0 | - |
| qwen3.6-36b | hard_017 | 0 | - |
| qwen3.5-122b | hard_005 | 0 | - |
| qwen3.5-122b | hard_006 | 0 | - |
| qwen3.5-122b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_008 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.5-122b | hard_009 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) | Turtle syntax x2 |
| qwen3.5-122b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_014 | 0 | - |
| qwen3.5-122b | hard_016 | 0 | - |
| qwen3.5-122b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| gemma4-12b | hard_005 | 0 | - |
| gemma4-12b | hard_006 | 0 | - |
| gemma4-12b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_014 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| gemma4-12b | hard_016 | 0 | - |
| gemma4-12b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5251 | 16.3 |
| maki-chat | hard_006 | 1 | 1 | 0 | - | - | 2754 | 5320 | 15.6 |
| maki-chat | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 4255 | 14.7 |
| maki-chat | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 7075 | 1406 | 5.3 |
| maki-chat | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 4456 | 14.9 |
| maki-chat | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 7265 | 520 | 2.1 |
| maki-chat | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1324 | 4.8 |
| maki-chat | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 4115 | 939 | 3.1 |
| maki-chat | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 4463 | 16.0 |
| maki-chat | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 7266 | 825 | 3.4 |
| maki-chat | hard_012 | 1 | 1 | 0 | - | - | 2775 | 6643 | 20.9 |
| maki-chat | hard_014 | 1 | 1 | 0 | - | - | 2749 | 6091 | 20.3 |
| maki-chat | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5541 | 18.7 |
| maki-chat | hard_017 | 1 | 1 | 0 | - | - | 2724 | 4695 | 15.3 |
| qwen3.8-27b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5847 | 18.3 |
| qwen3.8-27b | hard_006 | 1 | 1 | 2 | - | - | 2754 | 1049 | 2.6 |
| qwen3.8-27b | hard_006 | 2 | 1 | UNSOLVABLE? | Rule 4 @ S1, Rule 4 @ S3 | none | 4351 | 5586 | 18.7 |
| qwen3.8-27b | hard_006 | 3 | 1 | 0 | none | none | 9998 | 8359 | 27.5 |
| qwen3.8-27b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3544 | 11.3 |
| qwen3.8-27b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6364 | 1530 | 5.3 |
| qwen3.8-27b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 2780 | 9.4 |
| qwen3.8-27b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 5589 | 1213 | 4.0 |
| qwen3.8-27b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1440 | 4.7 |
| qwen3.8-27b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 4231 | 699 | 2.5 |
| qwen3.8-27b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2475 | 8.5 |
| qwen3.8-27b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5278 | 583 | 2.3 |
| qwen3.8-27b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 5465 | 16.0 |
| qwen3.8-27b | hard_012 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8971 | 936 | 2.2 |
| qwen3.8-27b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 7110 | 23.9 |
| qwen3.8-27b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 3977 | 12.9 |
| qwen3.8-27b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 4581 | 15.0 |
| qwen3.6-36b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5706 | 30.1 |
| qwen3.6-36b | hard_006 | 1 | 0 | 1 | - | - | 2754 | 9141 | 48.0 |
| qwen3.6-36b | hard_006 | 2 | 0 | 1 | none | none | 12085 | 2940 | 16.1 |
| qwen3.6-36b | hard_006 | 3 | 0 | 1 | none | none | 15215 | 2943 | 16.0 |
| qwen3.6-36b | hard_007 | 1 | 0 | 1 | - | - | 2759 | 5354 | 28.0 |
| qwen3.6-36b | hard_007 | 2 | 0 | 1 | none | none | 8308 | 1185 | 6.5 |
| qwen3.6-36b | hard_007 | 3 | 0 | 1 | none | none | 9682 | 994 | 5.5 |
| qwen3.6-36b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 4150 | 21.8 |
| qwen3.6-36b | hard_008 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 7087 | 997 | 5.5 |
| qwen3.6-36b | hard_008 | 3 | 1 | UNSOLVABLE | none | none | 8141 | 997 | 5.5 |
| qwen3.6-36b | hard_009 | 1 | 0 | 1 | - | - | 2730 | 1878 | 11.5 |
| qwen3.6-36b | hard_009 | 2 | 0 | 1 | none | none | 4799 | 350 | 2.3 |
| qwen3.6-36b | hard_009 | 3 | 0 | 1 | none | none | 5338 | 5 | 0.2 |
| qwen3.6-36b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 2864 | 17.9 |
| qwen3.6-36b | hard_010 | 2 | 0 | 1 | none | none | 5795 | 757 | 4.8 |
| qwen3.6-36b | hard_010 | 3 | 0 | 1 | none | none | 6742 | 672 | 4.2 |
| qwen3.6-36b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 8026 | 42.4 |
| qwen3.6-36b | hard_012 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 11528 | 1856 | 10.2 |
| qwen3.6-36b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 8518 | 50.9 |
| qwen3.6-36b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5052 | 31.4 |
| qwen3.6-36b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 7179 | 47.3 |
| qwen3.5-122b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5281 | 59.4 |
| qwen3.5-122b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 6112 | 68.3 |
| qwen3.5-122b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 8869 | 100.2 |
| qwen3.5-122b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 11683 | 685 | 8.7 |
| qwen3.5-122b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 16384 | 182.8 |
| qwen3.5-122b | hard_008 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 19275 | 794 | 9.2 |
| qwen3.5-122b | hard_008 | 3 | 1 | UNSOLVABLE | none | none | 20126 | 784 | 8.1 |
| qwen3.5-122b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1077 | 12.8 |
| qwen3.5-122b | hard_009 | 2 | 0 | 1 | none | Turtle syntax @ - | 3863 | 16384 | 185.1 |
| qwen3.5-122b | hard_009 | 3 | 0 | 1 | none | none | 20439 | 16384 | 182.5 |
| qwen3.5-122b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2249 | 21.9 |
| qwen3.5-122b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5048 | 920 | 10.0 |
| qwen3.5-122b | hard_012 | 1 | 1 | UNSOLVABLE? | - | - | 2775 | 1350 | 13.3 |
| qwen3.5-122b | hard_012 | 2 | 1 | UNSOLVABLE | none | none | 4181 | 516 | 5.3 |
| qwen3.5-122b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 8616 | 83.3 |
| qwen3.5-122b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 8918 | 87.5 |
| qwen3.5-122b | hard_017 | 1 | 1 | 2 | - | - | 2724 | 5043 | 43.8 |
| qwen3.5-122b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8498 | 1450 | 12.9 |
| gemma4-12b | hard_005 | 1 | 1 | 0 | - | - | 2704 | 1818 | 19.2 |
| gemma4-12b | hard_006 | 1 | 1 | 0 | - | - | 2736 | 4455 | 48.9 |
| gemma4-12b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2740 | 1110 | 13.2 |
| gemma4-12b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 3907 | 558 | 6.9 |
| gemma4-12b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 1350 | 14.5 |
| gemma4-12b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 4135 | 604 | 6.9 |
| gemma4-12b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2714 | 481 | 5.2 |
| gemma4-12b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3252 | 409 | 4.5 |
| gemma4-12b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2731 | 811 | 9.2 |
| gemma4-12b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 3599 | 463 | 5.0 |
| gemma4-12b | hard_012 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 2120 | 22.9 |
| gemma4-12b | hard_012 | 2 | 1 | UNSOLVABLE | none | none | 4936 | 962 | 10.8 |
| gemma4-12b | hard_014 | 1 | 1 | 1 | - | - | 2732 | 1869 | 20.0 |
| gemma4-12b | hard_014 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5024 | 1079 | 12.1 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1777 | 20.4 |
| gemma4-12b | hard_017 | 1 | 1 | 2 | - | - | 2712 | 1738 | 19.2 |
| gemma4-12b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5216 | 1010 | 11.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 16.3 | 17.6 |
| maki-chat | hard_006 | 1 | 15.6 | 16.9 |
| maki-chat | hard_007 | 2 | 20.1 | 20.1 |
| maki-chat | hard_008 | 2 | 17.0 | 17.0 |
| maki-chat | hard_009 | 2 | 8.0 | 8.1 |
| maki-chat | hard_010 | 2 | 19.4 | 19.4 |
| maki-chat | hard_012 | 1 | 20.9 | 22.2 |
| maki-chat | hard_014 | 1 | 20.3 | 21.6 |
| maki-chat | hard_016 | 1 | 18.7 | 19.7 |
| maki-chat | hard_017 | 1 | 15.3 | 16.5 |
| qwen3.8-27b | hard_005 | 1 | 18.3 | 19.6 |
| qwen3.8-27b | hard_006 | 3 | 48.8 | 51.4 |
| qwen3.8-27b | hard_007 | 2 | 16.6 | 16.6 |
| qwen3.8-27b | hard_008 | 2 | 13.4 | 13.4 |
| qwen3.8-27b | hard_009 | 2 | 7.2 | 7.3 |
| qwen3.8-27b | hard_010 | 2 | 10.8 | 10.8 |
| qwen3.8-27b | hard_012 | 2 | 18.2 | 20.9 |
| qwen3.8-27b | hard_014 | 1 | 23.9 | 25.2 |
| qwen3.8-27b | hard_016 | 1 | 12.9 | 13.9 |
| qwen3.8-27b | hard_017 | 1 | 15.0 | 16.2 |
| qwen3.6-36b | hard_005 | 1 | 30.1 | 31.3 |
| qwen3.6-36b | hard_006 | 3 | 80.1 | 80.1 |
| qwen3.6-36b | hard_007 | 3 | 40.0 | 40.1 |
| qwen3.6-36b | hard_008 | 3 | 32.8 | 32.8 |
| qwen3.6-36b | hard_009 | 3 | 14.0 | 14.1 |
| qwen3.6-36b | hard_010 | 3 | 26.9 | 26.9 |
| qwen3.6-36b | hard_012 | 2 | 52.5 | 55.2 |
| qwen3.6-36b | hard_014 | 1 | 50.9 | 52.2 |
| qwen3.6-36b | hard_016 | 1 | 31.4 | 32.5 |
| qwen3.6-36b | hard_017 | 1 | 47.3 | 48.5 |
| qwen3.5-122b | hard_005 | 1 | 59.4 | 61.8 |
| qwen3.5-122b | hard_006 | 1 | 68.3 | 70.9 |
| qwen3.5-122b | hard_007 | 2 | 108.9 | 108.9 |
| qwen3.5-122b | hard_008 | 3 | 200.1 | 200.2 |
| qwen3.5-122b | hard_009 | 3 | 380.4 | 380.6 |
| qwen3.5-122b | hard_010 | 2 | 32.0 | 32.0 |
| qwen3.5-122b | hard_012 | 2 | 18.6 | 18.7 |
| qwen3.5-122b | hard_014 | 1 | 83.3 | 85.6 |
| qwen3.5-122b | hard_016 | 1 | 87.5 | 89.6 |
| qwen3.5-122b | hard_017 | 2 | 56.7 | 61.2 |
| gemma4-12b | hard_005 | 1 | 19.2 | 21.6 |
| gemma4-12b | hard_006 | 1 | 48.9 | 51.4 |
| gemma4-12b | hard_007 | 2 | 20.1 | 20.1 |
| gemma4-12b | hard_008 | 2 | 21.4 | 21.4 |
| gemma4-12b | hard_009 | 2 | 9.6 | 9.8 |
| gemma4-12b | hard_010 | 2 | 14.2 | 14.2 |
| gemma4-12b | hard_012 | 2 | 33.6 | 33.6 |
| gemma4-12b | hard_014 | 2 | 32.1 | 37.0 |
| gemma4-12b | hard_016 | 1 | 20.4 | 22.4 |
| gemma4-12b | hard_017 | 2 | 30.7 | 35.4 |
