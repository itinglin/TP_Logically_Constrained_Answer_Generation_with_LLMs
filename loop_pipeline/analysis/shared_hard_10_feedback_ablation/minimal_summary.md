# Combined experiment report: shared_hard10_minimal_rep1

- **note**: Offline aggregation of two disjoint five-problem batches on two computers, not a new inference run. Model batch e2e s sums the two source batch durations; no common wall-clock duration is reported.
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: minimal
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_005', 'hard_006', 'hard_007', 'hard_008', 'hard_009', 'hard_010', 'hard_012', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_005 (solv) | hard_006 (solv) | hard_007 (unsolv) | hard_008 (unsolv) | hard_009 (unsolv) | hard_010 (unsolv) | hard_012 (solv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | solved (r1) | UNSOLVABLE wrong (r2) | failed (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b | solved (r1) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r3) | failed (r3) | solved (r1) | solved (r1) |
| qwen3.6-36b | solved (r1) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | failed (r3) | solved (r1) | solved (r1) |
| qwen3.5-122b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r3) | solved (r1) | failed (r3) | solved (r1) | solved (r1) |
| gemma4-12b | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | failed (r3) | solved (r2) | failed (r3) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 5/6 | 1 | 5 | 1.0 | 3/4 | 1 | 16/16 | 53415 | 7292 | 183 | 174 | 17.4 | 10.9 |
| qwen3.8-27b | 3/6 | 3 | 3 | 1.0 | 4/4 | 1 | 20/20 | 61900 | 8514 | 207 | 194 | 19.4 | 9.7 |
| qwen3.6-36b | 3/6 | 3 | 3 | 1.0 | 0/4 | 0 | 9/24 | 84761 | 10626 | 479 | 466 | 46.6 | 19.4 |
| qwen3.5-122b | 5/6 | 1 | 5 | 1.0 | 4/4 | 0 | 16/17 | 90930 | 11966 | 1012 | 994 | 99.4 | 58.4 |
| gemma4-12b | 3/6 | 3 | 2 | 1.3 | 4/4 | 1 | 20/20 | 30998 | 5470 | 362 | 341 | 34.1 | 17.0 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 16/16 | 5 | 1 | 0 |
| qwen3.8-27b | 20/20 | 5 | 1 | 0 |
| qwen3.6-36b | 9/24 | 0 | 0 | 0 |
| qwen3.5-122b | 17/17 | 4 | 0 | 0 |
| gemma4-12b | 20/20 | 6 | 1 | 1 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_005 | 0 | - |
| maki-chat | hard_006 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_007 | 9 -> UNSOLVABLE? (-4/+0) -> 9 (-0/+4) | Rule 3 x12, Rule 4 x2, Rule 5 x2 |
| maki-chat | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_012 | 0 | - |
| maki-chat | hard_014 | 0 | - |
| maki-chat | hard_016 | 0 | - |
| maki-chat | hard_017 | 0 | - |
| qwen3.8-27b | hard_005 | 0 | - |
| qwen3.8-27b | hard_006 | UNSOLVABLE? -> 2 (-0/+2) -> UNSOLVABLE (-2/+0) | Rule 3 x1, Rule 4 x1 |
| qwen3.8-27b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_012 | 2 -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x6 |
| qwen3.8-27b | hard_014 | 4 -> 2 (-1/+0) -> 2 (-0/+0) | Shelf Consistency x6, Book Consistency x2 |
| qwen3.8-27b | hard_016 | 0 | - |
| qwen3.8-27b | hard_017 | 0 | - |
| qwen3.6-36b | hard_005 | 0 | - |
| qwen3.6-36b | hard_006 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_007 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_008 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_009 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_010 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_012 | 2 -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x6 |
| qwen3.6-36b | hard_014 | 4 -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x6 |
| qwen3.6-36b | hard_016 | 0 | - |
| qwen3.6-36b | hard_017 | 0 | - |
| qwen3.5-122b | hard_005 | 0 | - |
| qwen3.5-122b | hard_006 | 0 | - |
| qwen3.5-122b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.5-122b | hard_010 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.5-122b | hard_012 | 0 | - |
| qwen3.5-122b | hard_014 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x3 |
| qwen3.5-122b | hard_016 | 0 | - |
| qwen3.5-122b | hard_017 | 0 | - |
| gemma4-12b | hard_005 | 0 | - |
| gemma4-12b | hard_006 | 0 | - |
| gemma4-12b | hard_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_014 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Topic Hierarchy Consistency x3 |
| gemma4-12b | hard_016 | UNSOLVABLE? -> 0 (-0/+0) | - |
| gemma4-12b | hard_017 | 2 -> 2 (-0/+0) -> 2 (-0/+0) | Topic Hierarchy Consistency x6 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 1 | 0 | - | - | 2720 | 4578 | 14.2 |
| maki-chat | hard_006 | 1 | 1 | UNSOLVABLE? | - | - | 2754 | 6246 | 22.3 |
| maki-chat | hard_006 | 2 | 1 | UNSOLVABLE | none | none | 9061 | 2932 | 11.3 |
| maki-chat | hard_007 | 1 | 1 | 9 | - | - | 2759 | 863 | 2.3 |
| maki-chat | hard_007 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 4 @ S4, Rule 5 @ B14, Rule 6 @ B12 | none | 3693 | 1436 | 5.1 |
| maki-chat | hard_007 | 3 | 1 | 9 | none | Rule 3 @ S2, Rule 4 @ S4, Rule 5 @ B14, Rule 6 @ B12 | 5190 | 856 | 2.3 |
| maki-chat | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 3312 | 11.1 |
| maki-chat | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 6121 | 630 | 2.2 |
| maki-chat | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 2153 | 6.8 |
| maki-chat | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 4944 | 822 | 2.1 |
| maki-chat | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 4056 | 14.5 |
| maki-chat | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 6859 | 430 | 1.7 |
| maki-chat | hard_012 | 1 | 1 | 0 | - | - | 2775 | 6557 | 21.1 |
| maki-chat | hard_014 | 1 | 1 | 0 | - | - | 2749 | 7167 | 21.9 |
| maki-chat | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5357 | 16.8 |
| maki-chat | hard_017 | 1 | 1 | 0 | - | - | 2724 | 6020 | 18.3 |
| qwen3.8-27b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5759 | 18.2 |
| qwen3.8-27b | hard_006 | 1 | 1 | UNSOLVABLE? | - | - | 2754 | 7521 | 24.9 |
| qwen3.8-27b | hard_006 | 2 | 1 | 2 | none | Rule 3 @ S1, Rule 4 @ S1 | 10336 | 3800 | 12.2 |
| qwen3.8-27b | hard_006 | 3 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 4 @ S1 | none | 14207 | 1514 | 5.7 |
| qwen3.8-27b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 2024 | 6.9 |
| qwen3.8-27b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 4844 | 666 | 2.4 |
| qwen3.8-27b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 3968 | 13.3 |
| qwen3.8-27b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 6777 | 1234 | 4.4 |
| qwen3.8-27b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 2430 | 8.1 |
| qwen3.8-27b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 5221 | 788 | 2.5 |
| qwen3.8-27b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2706 | 8.0 |
| qwen3.8-27b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5509 | 1075 | 3.6 |
| qwen3.8-27b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 5337 | 15.3 |
| qwen3.8-27b | hard_012 | 2 | 1 | 2 | none | none | 8183 | 2536 | 7.1 |
| qwen3.8-27b | hard_012 | 3 | 1 | 2 | none | none | 10790 | 898 | 2.2 |
| qwen3.8-27b | hard_014 | 1 | 1 | 4 | - | - | 2749 | 3853 | 11.8 |
| qwen3.8-27b | hard_014 | 2 | 1 | 2 | Book Consistency @ http://example.org/problem#BookPresenceCheck | none | 6673 | 1694 | 4.6 |
| qwen3.8-27b | hard_014 | 3 | 1 | 2 | none | none | 8438 | 1277 | 3.5 |
| qwen3.8-27b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 6393 | 20.4 |
| qwen3.8-27b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 6427 | 19.3 |
| qwen3.6-36b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 4546 | 24.0 |
| qwen3.6-36b | hard_006 | 1 | 0 | 1 | - | - | 2754 | 9586 | 52.6 |
| qwen3.6-36b | hard_006 | 2 | 0 | 1 | none | none | 12453 | 1311 | 8.0 |
| qwen3.6-36b | hard_006 | 3 | 0 | 1 | none | none | 13877 | 1378 | 7.7 |
| qwen3.6-36b | hard_007 | 1 | 0 | 1 | - | - | 2759 | 2204 | 11.6 |
| qwen3.6-36b | hard_007 | 2 | 0 | 1 | none | none | 5076 | 718 | 4.0 |
| qwen3.6-36b | hard_007 | 3 | 0 | 1 | none | none | 5907 | 1047 | 5.7 |
| qwen3.6-36b | hard_008 | 1 | 0 | 1 | - | - | 2748 | 16384 | 86.8 |
| qwen3.6-36b | hard_008 | 2 | 0 | 1 | none | none | 19246 | 945 | 5.6 |
| qwen3.6-36b | hard_008 | 3 | 0 | 1 | none | none | 20304 | 939 | 5.3 |
| qwen3.6-36b | hard_009 | 1 | 0 | 1 | - | - | 2730 | 1402 | 8.2 |
| qwen3.6-36b | hard_009 | 2 | 0 | 1 | none | none | 4245 | 473 | 3.0 |
| qwen3.6-36b | hard_009 | 3 | 0 | 1 | none | none | 4831 | 473 | 3.1 |
| qwen3.6-36b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 1697 | 10.2 |
| qwen3.6-36b | hard_010 | 2 | 0 | 1 | none | none | 4552 | 669 | 3.9 |
| qwen3.6-36b | hard_010 | 3 | 0 | 1 | none | none | 5334 | 586 | 3.3 |
| qwen3.6-36b | hard_012 | 1 | 1 | 2 | - | - | 2775 | 8008 | 41.9 |
| qwen3.6-36b | hard_012 | 2 | 1 | 2 | none | none | 10850 | 2938 | 15.9 |
| qwen3.6-36b | hard_012 | 3 | 1 | 2 | none | none | 13855 | 2588 | 14.1 |
| qwen3.6-36b | hard_014 | 1 | 1 | 4 | - | - | 2749 | 6428 | 35.0 |
| qwen3.6-36b | hard_014 | 2 | 1 | 1 | none | none | 9244 | 3793 | 20.6 |
| qwen3.6-36b | hard_014 | 3 | 1 | 1 | none | none | 13104 | 3785 | 22.5 |
| qwen3.6-36b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5955 | 32.3 |
| qwen3.6-36b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 6908 | 41.1 |
| qwen3.5-122b | hard_005 | 1 | 1 | 0 | - | - | 2720 | 5382 | 60.4 |
| qwen3.5-122b | hard_006 | 1 | 1 | 0 | - | - | 2754 | 10351 | 115.3 |
| qwen3.5-122b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3608 | 41.2 |
| qwen3.5-122b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 6424 | 949 | 11.1 |
| qwen3.5-122b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2748 | 5217 | 59.1 |
| qwen3.5-122b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 8021 | 818 | 9.8 |
| qwen3.5-122b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1148 | 13.9 |
| qwen3.5-122b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3934 | 585 | 6.9 |
| qwen3.5-122b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 16384 | 186.0 |
| qwen3.5-122b | hard_010 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 19193 | 1031 | 13.3 |
| qwen3.5-122b | hard_010 | 3 | 1 | UNSOLVABLE | none | none | 20281 | 771 | 9.5 |
| qwen3.5-122b | hard_012 | 1 | 1 | 0 | - | - | 2775 | 9559 | 108.5 |
| qwen3.5-122b | hard_014 | 1 | 1 | 1 | - | - | 2749 | 5774 | 65.8 |
| qwen3.5-122b | hard_014 | 2 | 1 | 1 | none | none | 8590 | 9989 | 103.2 |
| qwen3.5-122b | hard_014 | 3 | 1 | 1 | none | none | 18646 | 5401 | 53.7 |
| qwen3.5-122b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5579 | 53.3 |
| qwen3.5-122b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 8384 | 82.4 |
| gemma4-12b | hard_005 | 1 | 1 | 0 | - | - | 2704 | 2206 | 23.4 |
| gemma4-12b | hard_006 | 1 | 1 | 0 | - | - | 2736 | 1773 | 18.7 |
| gemma4-12b | hard_007 | 1 | 1 | UNSOLVABLE? | - | - | 2740 | 2303 | 26.4 |
| gemma4-12b | hard_007 | 2 | 1 | UNSOLVABLE | none | none | 5100 | 1133 | 13.6 |
| gemma4-12b | hard_008 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 1886 | 21.1 |
| gemma4-12b | hard_008 | 2 | 1 | UNSOLVABLE | none | none | 4671 | 723 | 8.1 |
| gemma4-12b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2714 | 791 | 8.5 |
| gemma4-12b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3562 | 431 | 5.4 |
| gemma4-12b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2731 | 1136 | 12.1 |
| gemma4-12b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 3924 | 788 | 8.6 |
| gemma4-12b | hard_012 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 2606 | 28.1 |
| gemma4-12b | hard_012 | 2 | 1 | UNSOLVABLE | none | none | 5422 | 1564 | 17.8 |
| gemma4-12b | hard_014 | 1 | 1 | 1 | - | - | 2732 | 2306 | 25.0 |
| gemma4-12b | hard_014 | 2 | 1 | 1 | none | none | 5105 | 1263 | 14.6 |
| gemma4-12b | hard_014 | 3 | 1 | 1 | none | none | 6435 | 1065 | 12.5 |
| gemma4-12b | hard_016 | 1 | 1 | UNSOLVABLE? | - | - | 2675 | 1616 | 17.4 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | none | none | 4348 | 1783 | 19.2 |
| gemma4-12b | hard_017 | 1 | 1 | 2 | - | - | 2712 | 2757 | 28.5 |
| gemma4-12b | hard_017 | 2 | 1 | 2 | none | none | 5536 | 1467 | 15.9 |
| gemma4-12b | hard_017 | 3 | 1 | 2 | none | none | 7070 | 1401 | 15.9 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_005 | 1 | 14.2 | 15.4 |
| maki-chat | hard_006 | 2 | 33.6 | 33.6 |
| maki-chat | hard_007 | 3 | 9.7 | 12.4 |
| maki-chat | hard_008 | 2 | 13.3 | 13.3 |
| maki-chat | hard_009 | 2 | 8.9 | 9.1 |
| maki-chat | hard_010 | 2 | 16.2 | 16.2 |
| maki-chat | hard_012 | 1 | 21.1 | 22.5 |
| maki-chat | hard_014 | 1 | 21.9 | 23.2 |
| maki-chat | hard_016 | 1 | 16.8 | 17.9 |
| maki-chat | hard_017 | 1 | 18.3 | 19.5 |
| qwen3.8-27b | hard_005 | 1 | 18.2 | 19.4 |
| qwen3.8-27b | hard_006 | 3 | 42.9 | 44.2 |
| qwen3.8-27b | hard_007 | 2 | 9.3 | 9.3 |
| qwen3.8-27b | hard_008 | 2 | 17.7 | 17.7 |
| qwen3.8-27b | hard_009 | 2 | 10.6 | 10.7 |
| qwen3.8-27b | hard_010 | 2 | 11.6 | 11.6 |
| qwen3.8-27b | hard_012 | 3 | 24.6 | 28.6 |
| qwen3.8-27b | hard_014 | 3 | 19.9 | 23.7 |
| qwen3.8-27b | hard_016 | 1 | 20.4 | 21.4 |
| qwen3.8-27b | hard_017 | 1 | 19.3 | 20.5 |
| qwen3.6-36b | hard_005 | 1 | 24.0 | 25.2 |
| qwen3.6-36b | hard_006 | 3 | 68.3 | 68.3 |
| qwen3.6-36b | hard_007 | 3 | 21.3 | 22.2 |
| qwen3.6-36b | hard_008 | 3 | 97.7 | 97.7 |
| qwen3.6-36b | hard_009 | 3 | 14.3 | 14.4 |
| qwen3.6-36b | hard_010 | 3 | 17.4 | 17.4 |
| qwen3.6-36b | hard_012 | 3 | 71.9 | 75.9 |
| qwen3.6-36b | hard_014 | 3 | 78.2 | 82.5 |
| qwen3.6-36b | hard_016 | 1 | 32.3 | 33.3 |
| qwen3.6-36b | hard_017 | 1 | 41.1 | 42.3 |
| qwen3.5-122b | hard_005 | 1 | 60.4 | 62.8 |
| qwen3.5-122b | hard_006 | 1 | 115.3 | 117.9 |
| qwen3.5-122b | hard_007 | 2 | 52.2 | 52.2 |
| qwen3.5-122b | hard_008 | 2 | 68.9 | 68.9 |
| qwen3.5-122b | hard_009 | 2 | 20.8 | 20.9 |
| qwen3.5-122b | hard_010 | 3 | 208.8 | 208.9 |
| qwen3.5-122b | hard_012 | 1 | 108.5 | 111.0 |
| qwen3.5-122b | hard_014 | 3 | 222.8 | 229.9 |
| qwen3.5-122b | hard_016 | 1 | 53.3 | 55.3 |
| qwen3.5-122b | hard_017 | 1 | 82.4 | 84.7 |
| gemma4-12b | hard_005 | 1 | 23.4 | 25.8 |
| gemma4-12b | hard_006 | 1 | 18.7 | 21.2 |
| gemma4-12b | hard_007 | 2 | 40.0 | 40.0 |
| gemma4-12b | hard_008 | 2 | 29.2 | 29.2 |
| gemma4-12b | hard_009 | 2 | 13.9 | 14.0 |
| gemma4-12b | hard_010 | 2 | 20.7 | 20.7 |
| gemma4-12b | hard_012 | 2 | 46.0 | 46.0 |
| gemma4-12b | hard_014 | 3 | 52.1 | 59.3 |
| gemma4-12b | hard_016 | 2 | 36.7 | 38.8 |
| gemma4-12b | hard_017 | 3 | 60.3 | 67.1 |
