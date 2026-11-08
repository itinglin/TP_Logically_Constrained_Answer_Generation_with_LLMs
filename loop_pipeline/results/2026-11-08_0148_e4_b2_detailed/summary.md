# Experiment 2026-11-08_0148_e4_b2_detailed

- **started**: 2026-11-08T01:48:52+01:00
- **wall-clock seconds**: 6331.9
- **finished**: 2026-11-08T03:34:23+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r7) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| qwen3.6-36b | failed (r4) | solved (r1) | solved (r2) | failed (r10) | solved (r1) | solved (r1) | failed (r10) | failed (r10) | solved (r2) | solved (r2) | failed (r10) | failed (r10) |
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r6) | failed (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 6/6 | 0 | 6 | 1.0 | 6/6 | 0 | 18/18 | 21484 | 4162 | 233 | 221 | 18.4 | 12.3 |
| ministral-3-14b | 1/6 | 5 | 1 | 1.0 | 6/6 | 5 | 30/30 | 28300 | 4834 | 171 | 159 | 13.3 | 5.3 |
| qwen3.6-36b | 6/6 | 0 | 3 | 1.5 | 0/6 | 0 | 10/63 | 95648 | 10233 | 532 | 512 | 42.7 | 8.1 |
| qwen3.8-flash-next | 4/6 | 2 | 2 | 1.5 | 6/6 | 0 | 25/29 | 82962 | 6045 | 406 | 378 | 31.5 | 13.0 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 18/18 | 6 | 0 | 0 |
| ministral-3-14b | 30/30 | 13 | 2 | 0 |
| qwen3.6-36b | 11/63 | 1 | 1 | 0 |
| qwen3.8-flash-next | 16/29 | 6 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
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
| ministral-3-14b | easy_005 | 2 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x2 |
| ministral-3-14b | easy_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | 0 | - |
| ministral-3-14b | medium_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> 11 (-0/+4) -> 59 (-0/+23) -> UNSOLVABLE? (-27/+0) -> 8 (-0/+7) -> UNSOLVABLE? (-7/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x37, Rule 7 x11, Rule 2 x9 |
| ministral-3-14b | hard_016 | 13 -> UNSOLVABLE? (-5/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x6, Topic Hierarchy Consistency x6, Rule 4 x1 |
| ministral-3-14b | hard_018 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x4 |
| qwen3.6-36b | easy_009 | 0 | - |
| qwen3.6-36b | easy_010 | 8 -> 0 (-8/+0) | Rule 4 x4, Shelf Consistency x4 |
| qwen3.6-36b | easy_020 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9 |
| qwen3.6-36b | medium_009 | 0 | - |
| qwen3.6-36b | medium_010 | 0 | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.6-36b | hard_018 | 3 -> 0 (-2/+0) | Rule 3 x2, Rule 4 x1 |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 | - |
| qwen3.8-flash-next | easy_010 | 0 | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_010 | 1 -> 0 (-1/+0) | Turtle syntax x1 |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_016 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 1 (-3/+1) -> 8 (-1/+3) -> 1 (-3/+1) | Topic Hierarchy Consistency x24, Book Consistency x4, Shelf Consistency x4 |
| qwen3.8-flash-next | hard_018 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 2567 | 26.2 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 4800 | 1514 | 16.2 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 3039 | 31.6 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 792 | 8.0 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 922 | 9.2 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3176 | 242 | 2.5 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1450 | 14.7 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1130 | 11.4 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 612 | 6.2 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3242 | 161 | 1.7 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 569 | 5.8 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3182 | 224 | 2.4 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1535 | 15.6 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 2080 | 21.3 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1744 | 17.8 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 4494 | 602 | 6.4 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 1939 | 19.8 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 4731 | 362 | 4.0 |
| ministral-3-14b | easy_005 | 1 | 1 | 2 | - | - | 2101 | 598 | 3.4 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S3 | none | 2861 | 638 | 3.7 |
| ministral-3-14b | easy_005 | 3 | 1 | UNSOLVABLE | none | none | 3551 | 607 | 3.4 |
| ministral-3-14b | easy_009 | 1 | 1 | UNSOLVABLE? | - | - | 2109 | 595 | 3.4 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | none | none | 2756 | 422 | 2.4 |
| ministral-3-14b | easy_010 | 1 | 1 | UNSOLVABLE? | - | - | 2116 | 712 | 4.2 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | none | none | 2880 | 666 | 3.8 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 563 | 3.1 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2737 | 366 | 2.0 |
| ministral-3-14b | medium_009 | 1 | 1 | 0 | - | - | 2475 | 1993 | 11.1 |
| ministral-3-14b | medium_010 | 1 | 1 | UNSOLVABLE? | - | - | 2449 | 1479 | 8.2 |
| ministral-3-14b | medium_010 | 2 | 1 | UNSOLVABLE | none | none | 3980 | 1027 | 5.8 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 2148 | 11.9 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 4694 | 1090 | 6.1 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 1372 | 7.6 |
| ministral-3-14b | medium_020 | 2 | 1 | 11 | none | Rule 3 @ S4, Rule 4 @ S4, Rule 6 @ B4, Rule 7 @ S4 | 3900 | 474 | 2.7 |
| ministral-3-14b | medium_020 | 3 | 1 | 59 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S2, Rule 2 @ B1, Rule 2 @ B2 (+19 more) | 4935 | 1607 | 9.1 |
| ministral-3-14b | medium_020 | 4 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 1 @ S2, Rule 2 @ B1, Rule 2 @ B2 (+23 more) | none | 7348 | 191 | 1.2 |
| ministral-3-14b | medium_020 | 5 | 1 | 8 | none | Rule 3 @ S1, Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S1 (+3 more) | 7591 | 1101 | 6.3 |
| ministral-3-14b | medium_020 | 6 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S3, Rule 3 @ S4, Rule 4 @ S1 (+3 more) | none | 9086 | 439 | 2.6 |
| ministral-3-14b | medium_020 | 7 | 1 | UNSOLVABLE | none | none | 9577 | 1519 | 8.8 |
| ministral-3-14b | hard_016 | 1 | 1 | 13 | - | - | 2609 | 1571 | 8.7 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S5, Rule 4 @ S5 (+1 more) | none | 4911 | 869 | 4.9 |
| ministral-3-14b | hard_016 | 3 | 1 | UNSOLVABLE | none | none | 5832 | 646 | 3.7 |
| ministral-3-14b | hard_018 | 1 | 1 | UNSOLVABLE? | - | - | 2673 | 1005 | 5.6 |
| ministral-3-14b | hard_018 | 2 | 1 | UNSOLVABLE | none | none | 3730 | 813 | 4.5 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 1065 | 5.9 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3740 | 868 | 4.8 |
| ministral-3-14b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2663 | 997 | 5.5 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3712 | 859 | 4.8 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 5058 | 26.6 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 7369 | 1463 | 8.1 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 9036 | 1463 | 8.0 |
| qwen3.6-36b | easy_005 | 4 | 0 | 1 | none | none | 10703 | 1463 | 8.0 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 1595 | 8.4 |
| qwen3.6-36b | easy_010 | 1 | 1 | 8 | - | - | 2177 | 1988 | 10.4 |
| qwen3.6-36b | easy_010 | 2 | 1 | 0 | Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3, Rule 4 @ S4 (+4 more) | none | 4539 | 1335 | 7.2 |
| qwen3.6-36b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2183 | 6107 | 31.8 |
| qwen3.6-36b | easy_020 | 2 | 0 | 1 | none | Turtle syntax @ - | 8347 | 1178 | 6.4 |
| qwen3.6-36b | easy_020 | 3 | 0 | 1 | none | none | 9728 | 773 | 4.3 |
| qwen3.6-36b | easy_020 | 4 | 0 | 1 | none | none | 10704 | 5 | 0.2 |
| qwen3.6-36b | easy_020 | 5 | 0 | 1 | none | none | 10903 | 5 | 0.1 |
| qwen3.6-36b | easy_020 | 6 | 0 | 1 | none | none | 11102 | 5 | 0.2 |
| qwen3.6-36b | easy_020 | 7 | 0 | 1 | none | none | 11301 | 1208 | 6.5 |
| qwen3.6-36b | easy_020 | 8 | 0 | 1 | none | none | 12712 | 5 | 0.2 |
| qwen3.6-36b | easy_020 | 9 | 0 | 1 | none | none | 12911 | 5 | 0.1 |
| qwen3.6-36b | easy_020 | 10 | 0 | 1 | none | none | 13110 | 5 | 0.2 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 8173 | 42.8 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 4093 | 21.3 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 4296 | 22.4 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 7085 | 1195 | 6.5 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 8484 | 1195 | 6.5 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 9883 | 1195 | 6.5 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 11282 | 6 | 0.3 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 11483 | 6 | 0.2 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 11684 | 6 | 0.2 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 11885 | 6 | 0.2 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 12086 | 6 | 0.2 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 12287 | 1195 | 6.5 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 1936 | 10.1 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 4708 | 894 | 4.9 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 5804 | 884 | 4.8 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 6888 | 6 | 0.3 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 7089 | 6 | 0.2 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 7290 | 6 | 0.2 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 7491 | 6 | 0.2 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 7692 | 886 | 4.8 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 8780 | 6 | 0.2 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 8981 | 6 | 0.2 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 7177 | 37.5 |
| qwen3.6-36b | hard_016 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10107 | 1582 | 8.6 |
| qwen3.6-36b | hard_018 | 1 | 1 | 3 | - | - | 2759 | 6325 | 33.0 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | Rule 3 @ S1, Rule 4 @ S1 | none | 9292 | 4670 | 24.9 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 2841 | 14.9 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 5758 | 1083 | 5.9 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 7044 | 1065 | 5.8 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 8312 | 6 | 0.2 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 8513 | 1065 | 5.8 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 9781 | 1065 | 5.8 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 11049 | 1065 | 5.8 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 12317 | 1065 | 5.8 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 13585 | 1065 | 5.9 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 14853 | 1065 | 5.9 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 5055 | 26.4 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 8011 | 808 | 4.5 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 9022 | 1348 | 7.3 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 10573 | 746 | 4.1 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 11522 | 746 | 4.1 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 12471 | 1353 | 7.4 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 14027 | 746 | 4.2 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 14976 | 1346 | 7.4 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 16525 | 1346 | 7.4 |
| qwen3.6-36b | hard_020 | 10 | 0 | 1 | none | none | 18074 | 1346 | 7.5 |
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1673 | 8.2 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2375 | 1057 | 5.4 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 963 | 4.4 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 1955 | 9.1 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 2388 | 11.9 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2439 | 1329 | 6.5 |
| qwen3.8-flash-next | medium_009 | 1 | 0 | 1 | - | - | 2597 | 4096 | 17.8 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 0 | Turtle syntax @ - | none | 3333 | 3763 | 15.8 |
| qwen3.8-flash-next | medium_010 | 1 | 0 | 1 | - | - | 2572 | 4096 | 18.6 |
| qwen3.8-flash-next | medium_010 | 2 | 1 | 0 | Turtle syntax @ - | none | 3088 | 2160 | 9.4 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 2793 | 13.3 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2763 | 867 | 4.2 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 891 | 4.0 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2740 | 750 | 3.4 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 19.5 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 3307 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 8 | none | none | 3882 | 4096 | 17.9 |
| qwen3.8-flash-next | hard_016 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 4457 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 8 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 5006 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_016 | 6 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Turtle syntax @ - | 5581 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 18.6 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 3381 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 3967 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 8 | none | none | 4553 | 4096 | 19.1 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 8 | none | none | 5139 | 4096 | 18.5 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 1478 | 7.0 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 2978 | 2241 | 10.5 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 2241 | 10.8 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3080 | 3165 | 14.4 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_005 | 2 | 42.4 | 42.4 |
| gemma4-12b | easy_009 | 1 | 31.6 | 33.0 |
| gemma4-12b | easy_010 | 1 | 8.0 | 9.5 |
| gemma4-12b | easy_020 | 2 | 11.8 | 11.8 |
| gemma4-12b | medium_009 | 1 | 14.7 | 16.8 |
| gemma4-12b | medium_010 | 1 | 11.4 | 13.1 |
| gemma4-12b | medium_016 | 2 | 7.9 | 7.9 |
| gemma4-12b | medium_020 | 2 | 8.1 | 8.1 |
| gemma4-12b | hard_016 | 1 | 15.6 | 18.0 |
| gemma4-12b | hard_018 | 1 | 21.3 | 23.9 |
| gemma4-12b | hard_019 | 2 | 24.2 | 24.2 |
| gemma4-12b | hard_020 | 2 | 23.8 | 23.8 |
| ministral-3-14b | easy_005 | 3 | 10.5 | 11.8 |
| ministral-3-14b | easy_009 | 2 | 5.8 | 5.9 |
| ministral-3-14b | easy_010 | 2 | 7.9 | 7.9 |
| ministral-3-14b | easy_020 | 2 | 5.2 | 5.2 |
| ministral-3-14b | medium_009 | 1 | 11.1 | 13.1 |
| ministral-3-14b | medium_010 | 2 | 13.9 | 14.0 |
| ministral-3-14b | medium_016 | 2 | 18.1 | 18.1 |
| ministral-3-14b | medium_020 | 7 | 38.2 | 44.0 |
| ministral-3-14b | hard_016 | 3 | 17.3 | 19.7 |
| ministral-3-14b | hard_018 | 2 | 10.1 | 10.2 |
| ministral-3-14b | hard_019 | 2 | 10.8 | 10.8 |
| ministral-3-14b | hard_020 | 2 | 10.3 | 10.4 |
| qwen3.6-36b | easy_005 | 4 | 50.6 | 50.7 |
| qwen3.6-36b | easy_009 | 1 | 8.4 | 9.7 |
| qwen3.6-36b | easy_010 | 2 | 17.6 | 20.8 |
| qwen3.6-36b | easy_020 | 10 | 50.2 | 50.4 |
| qwen3.6-36b | medium_009 | 1 | 42.8 | 44.6 |
| qwen3.6-36b | medium_010 | 1 | 21.3 | 23.2 |
| qwen3.6-36b | medium_016 | 10 | 49.3 | 49.9 |
| qwen3.6-36b | medium_020 | 10 | 25.8 | 25.9 |
| qwen3.6-36b | hard_016 | 2 | 46.1 | 50.7 |
| qwen3.6-36b | hard_018 | 2 | 58.0 | 63.4 |
| qwen3.6-36b | hard_019 | 10 | 61.7 | 61.9 |
| qwen3.6-36b | hard_020 | 10 | 80.5 | 80.7 |
| qwen3.8-flash-next | easy_005 | 2 | 13.7 | 13.7 |
| qwen3.8-flash-next | easy_009 | 1 | 4.4 | 5.8 |
| qwen3.8-flash-next | easy_010 | 1 | 9.1 | 10.6 |
| qwen3.8-flash-next | easy_020 | 2 | 18.4 | 18.4 |
| qwen3.8-flash-next | medium_009 | 2 | 33.6 | 35.8 |
| qwen3.8-flash-next | medium_010 | 2 | 28.0 | 29.8 |
| qwen3.8-flash-next | medium_016 | 2 | 17.5 | 17.5 |
| qwen3.8-flash-next | medium_020 | 2 | 7.4 | 7.4 |
| qwen3.8-flash-next | hard_016 | 6 | 110.5 | 118.9 |
| qwen3.8-flash-next | hard_018 | 5 | 93.1 | 105.0 |
| qwen3.8-flash-next | hard_019 | 2 | 17.6 | 17.6 |
| qwen3.8-flash-next | hard_020 | 2 | 25.3 | 25.3 |
