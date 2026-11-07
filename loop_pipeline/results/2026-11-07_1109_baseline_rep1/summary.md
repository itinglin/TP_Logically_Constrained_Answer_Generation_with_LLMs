# Experiment 2026-11-07_1109_baseline_rep1

- **note**: baseline repetition 1 of 3
- **wall-clock seconds**: 2575.2
- **started**: 2026-11-07T11:09:13+03:00
- **finished**: 2026-11-07T11:52:08+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r3) | solved (r2) | solved (r1) |
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | solved (r5) | solved (r2) |
| llama-3.3-70b | solved (r1) | failed (r5) | solved (r1) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | failed (r5) | incomplete (r3) | - |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | 7/7 | 0 | 4 | 1.4 | 3/3 | 0 | 17/17 | 37055 | 6431 | 409 | 406 | 40.6 | 23.9 |
| gemma4-26b-thinking | 7/7 | 0 | 4 | 1.9 | 3/3 | 0 | 15/19 | 179030 | 12528 | 1098 | 1096 | 109.6 | 57.7 |
| llama-3.3-70b | 2/6 | 4 | 2 | 1.0 | 0/3 | 0 | 32/35 | 34683 | 6094 | 1068 | 868 | 96.4 | 24.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-12b | 17/17 | 3 | 0 | 0 |
| gemma4-26b-thinking | 19/19 | 3 | 0 | 0 |
| llama-3.3-70b | 32/35 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-12b | easy_001 | 0 | - |
| gemma4-12b | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_003 | 0 | - |
| gemma4-12b | medium_001 | 8 -> 0 (-8/+0) | Given facts x8 |
| gemma4-12b | medium_002 | 0 | - |
| gemma4-12b | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_001 | 6 -> 0 (-6/+0) | Given facts x6 |
| gemma4-12b | hard_002 | 18 -> UNSOLVABLE? (-11/+0) -> UNSOLVABLE (-0/+0) | Given facts x12, Rule 9 x3, Rule 3 x3 |
| gemma4-12b | hard_003 | 7 -> 0 (-7/+0) | Given facts x7 |
| gemma4-12b | hard_004 | 0 | - |
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_001 | 1 -> 0 (-1/+0) | Given facts x1 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x4 |
| gemma4-26b-thinking | hard_004 | 12 -> 0 (-12/+0) | Rule 1 x5, Rule 4 x5, Given facts x2 |
| llama-3.3-70b | easy_001 | 0 | - |
| llama-3.3-70b | easy_002 | 21 -> 17 (-18/+15) -> 17 (-1/+1) -> 17 (-1/+1) -> 17 (-0/+0) | Rule 4 x41, Rule 1 x15, Rule 2 x15 |
| llama-3.3-70b | easy_003 | 0 | - |
| llama-3.3-70b | medium_001 | 7 -> 4 (-1/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 1 (-1/+1) | Rule 3 x14, Rule 4 x1, Turtle syntax x1 |
| llama-3.3-70b | medium_002 | 27 -> 20 (-12/+6) -> 18 (-4/+3) -> 18 (-0/+0) -> 18 (-0/+0) | Rule 4 x46, Rule 1 x25, Rule 2 x14 |
| llama-3.3-70b | medium_004 | 18 -> 1 (-12/+1) -> 7 (-1/+5) -> 6 (-5/+5) -> 7 (-4/+4) | Rule 3 x16, Given facts x10, Rule 7 x8 |
| llama-3.3-70b | hard_001 | 33 -> 1 (-18/+1) -> 6 (-1/+5) -> 6 (-5/+4) -> 2 (-4/+2) | Given facts x20, Rule 3 x13, Rule 7 x7 |
| llama-3.3-70b | hard_002 | 12 -> 4 (-6/+0) -> 4 (-1/+4) -> 6 (-3/+4) -> 2 (-5/+2) | Rule 3 x13, Rule 4 x6, Rule 9 x3 |
| llama-3.3-70b | hard_003 | 10 -> 1 (-10/+1) -> 1 (-1/+1) | Given facts x7, Rule 9 x2, Rule 4 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 1 | 0 | - | - | 2184 | 864 | 10.1 |
| gemma4-12b | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2190 | 934 | 9.5 |
| gemma4-12b | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 3181 | 544 | 5.7 |
| gemma4-12b | easy_003 | 1 | 1 | 0 | - | - | 2176 | 678 | 6.9 |
| gemma4-12b | medium_001 | 1 | 1 | 8 | - | - | 2548 | 2837 | 29.3 |
| gemma4-12b | medium_001 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+4 more) | none | 5692 | 535 | 6.4 |
| gemma4-12b | medium_002 | 1 | 1 | 0 | - | - | 2546 | 1626 | 16.8 |
| gemma4-12b | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2550 | 379 | 4.0 |
| gemma4-12b | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2986 | 380 | 4.0 |
| gemma4-12b | hard_001 | 1 | 1 | 6 | - | - | 2715 | 11684 | 129.8 |
| gemma4-12b | hard_001 | 2 | 1 | 0 | Given facts @ B10, Given facts @ B12, Given facts @ B5, Given facts @ B6 (+2 more) | none | 14650 | 2313 | 30.2 |
| gemma4-12b | hard_002 | 1 | 1 | 18 | - | - | 2693 | 1741 | 17.9 |
| gemma4-12b | hard_002 | 2 | 1 | UNSOLVABLE? | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B4 (+7 more) | none | 5134 | 3866 | 42.5 |
| gemma4-12b | hard_002 | 3 | 1 | UNSOLVABLE | none | none | 9057 | 911 | 11.0 |
| gemma4-12b | hard_003 | 1 | 1 | 7 | - | - | 2688 | 3642 | 37.9 |
| gemma4-12b | hard_003 | 2 | 1 | 0 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B5 (+3 more) | none | 6609 | 750 | 8.9 |
| gemma4-12b | hard_004 | 1 | 1 | 0 | - | - | 2678 | 3371 | 34.9 |
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 2802 | 10.7 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 6323 | 30.6 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2901 | 5823 | 28.4 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 3103 | 12.2 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 11436 | 65.0 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2545 | 10140 | 53.5 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 2619 | 11.1 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2871 | 2469 | 10.4 |
| gemma4-26b-thinking | hard_001 | 1 | 1 | 1 | - | - | 2714 | 11144 | 60.3 |
| gemma4-26b-thinking | hard_001 | 2 | 1 | 0 | Given facts @ B1 | none | 3693 | 11292 | 66.5 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2692 | 24154 | 194.9 |
| gemma4-26b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3656 | 20685 | 168.4 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2687 | 9442 | 51.3 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3286 | 10966 | 62.7 |
| gemma4-26b-thinking | hard_003 | 3 | 0 | 1 | none | none | 3961 | 11333 | 68.2 |
| gemma4-26b-thinking | hard_003 | 4 | 0 | 1 | none | none | 4608 | 7520 | 42.4 |
| gemma4-26b-thinking | hard_003 | 5 | 1 | 0 | Turtle syntax @ - | none | 5255 | 8494 | 51.0 |
| gemma4-26b-thinking | hard_004 | 1 | 1 | 12 | - | - | 2677 | 7759 | 38.8 |
| gemma4-26b-thinking | hard_004 | 2 | 1 | 0 | Given facts @ -, Given facts @ B1, Rule 1 @ S1, Rule 1 @ S2 (+8 more) | none | 3810 | 11526 | 69.0 |
| llama-3.3-70b | easy_001 | 1 | 1 | 0 | - | - | 2054 | 619 | 15.6 |
| llama-3.3-70b | easy_002 | 1 | 1 | 21 | - | - | 2060 | 1365 | 32.9 |
| llama-3.3-70b | easy_002 | 2 | 1 | 17 | Given facts @ S1, Given facts @ S2, Given facts @ S3, Rule 1 @ Shelf1 (+14 more) | Rule 1 @ S1, Rule 1 @ S2, Rule 1 @ S3, Rule 2 @ S1 (+11 more) | 4053 | 1401 | 34.3 |
| llama-3.3-70b | easy_002 | 3 | 1 | 17 | Rule 3 @ S3 | Rule 4 @ S2 | 5929 | 1773 | 43.7 |
| llama-3.3-70b | easy_002 | 4 | 1 | 17 | Rule 4 @ S2 | Rule 3 @ S3 | 8161 | 1485 | 37.1 |
| llama-3.3-70b | easy_002 | 5 | 1 | 17 | none | none | 10121 | 926 | 23.5 |
| llama-3.3-70b | easy_003 | 1 | 1 | 0 | - | - | 2046 | 1484 | 35.7 |
| llama-3.3-70b | medium_001 | 1 | 1 | 7 | - | - | 2427 | 731 | 18.1 |
| llama-3.3-70b | medium_001 | 2 | 1 | 4 | Rule 4 @ S2 | none | 3545 | 674 | 16.5 |
| llama-3.3-70b | medium_001 | 3 | 1 | 2 | none | none | 4480 | 783 | 29.5 |
| llama-3.3-70b | medium_001 | 4 | 1 | 2 | none | none | 5430 | 1210 | 30.0 |
| llama-3.3-70b | medium_001 | 5 | 0 | 1 | Rule 3 @ S2 | Turtle syntax @ - | 6807 | 373 | 9.6 |
| llama-3.3-70b | medium_002 | 1 | 1 | 27 | - | - | 2425 | 949 | 22.9 |
| llama-3.3-70b | medium_002 | 2 | 1 | 20 | Rule 1 @ nd37778d5c509420fac65d22b6d51bf27b1, Rule 1 @ nd37778d5c509420fac65d22b6d51bf27b2, Rule 1 @ nd37778d5c509420fac65d22b6d51bf27b3, Rule 2 @ nd37778d5c509420fac65d22b6d51bf27b1 (+8 more) | Rule 1 @ S1, Rule 2 @ S1, Rule 2 @ S5, Rule 4 @ S1 (+2 more) | 4242 | 771 | 19.1 |
| llama-3.3-70b | medium_002 | 3 | 1 | 18 | Rule 2 @ S1, Rule 4 @ S1, Rule 4 @ S5, Rule 7 @ S5 | Rule 1 @ S2, Rule 2 @ S2, Rule 2 @ S3 | 5597 | 830 | 20.7 |
| llama-3.3-70b | medium_002 | 4 | 1 | 18 | none | none | 6894 | 964 | 24.0 |
| llama-3.3-70b | medium_002 | 5 | 1 | 18 | none | none | 8325 | 1000 | 25.0 |
| llama-3.3-70b | medium_004 | 1 | 1 | 18 | - | - | 2429 | 1603 | 38.6 |
| llama-3.3-70b | medium_004 | 2 | 0 | 1 | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | Turtle syntax @ - | 4778 | 953 | 23.6 |
| llama-3.3-70b | medium_004 | 3 | 1 | 7 | Turtle syntax @ - | Given facts @ S2, Given facts @ S4, Rule 3 @ S4, Rule 7 @ S2 (+1 more) | 5933 | 473 | 11.9 |
| llama-3.3-70b | medium_004 | 4 | 1 | 6 | Given facts @ S2, Given facts @ S4, Rule 3 @ S4, Rule 7 @ S2 (+1 more) | Rule 3 @ S2, Rule 4 @ S1, Rule 7 @ S1, Rule 7 @ S4 (+1 more) | 6760 | 473 | 12.0 |
| llama-3.3-70b | medium_004 | 5 | 1 | 7 | Rule 3 @ S2, Rule 7 @ S1, Rule 7 @ S4, Rule 7 @ Series2 | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S3, Rule 7 @ Series1 | 7563 | 473 | 12.2 |
| llama-3.3-70b | hard_001 | 1 | 1 | 33 | - | - | 2597 | 1399 | 34.5 |
| llama-3.3-70b | hard_001 | 2 | 0 | 1 | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B12 (+14 more) | Turtle syntax @ - | 4717 | 516 | 13.1 |
| llama-3.3-70b | hard_001 | 3 | 1 | 6 | Turtle syntax @ - | Given facts @ S3, Given facts @ S5, Rule 6 @ B3, Rule 6 @ B4 (+1 more) | 5432 | 935 | 23.0 |
| llama-3.3-70b | hard_001 | 4 | 1 | 6 | Given facts @ S3, Given facts @ S5, Rule 6 @ B3, Rule 6 @ B4 (+1 more) | Given facts @ S1, Rule 3 @ S5, Rule 4 @ S5, Rule 5 @ B2 | 6648 | 1161 | 28.7 |
| llama-3.3-70b | hard_001 | 5 | 1 | 2 | Given facts @ S1, Rule 3 @ S5, Rule 4 @ S5, Rule 5 @ B2 | Rule 4 @ S3, Rule 6 @ B2 | 8126 | 1564 | 38.8 |
| llama-3.3-70b | hard_002 | 1 | 1 | 12 | - | - | 2575 | 882 | 21.8 |
| llama-3.3-70b | hard_002 | 2 | 1 | 4 | Rule 3 @ S4, Rule 4 @ S4, Rule 7 @ S4, Rule 9 @ InorganicChemistry (+2 more) | none | 4061 | 1145 | 28.2 |
| llama-3.3-70b | hard_002 | 3 | 1 | 4 | Rule 3 @ S5 | Rule 4 @ S1, Rule 4 @ S2, Rule 5 @ B8, Rule 5 @ B9 | 5471 | 865 | 21.5 |
| llama-3.3-70b | hard_002 | 4 | 1 | 6 | Rule 4 @ S1, Rule 5 @ B8, Rule 5 @ B9 | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S4, Rule 7 @ S4 | 6543 | 771 | 19.1 |
| llama-3.3-70b | hard_002 | 5 | 1 | 2 | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S4 (+1 more) | Rule 4 @ S1, Rule 5 @ B9 | 7645 | 802 | 20.1 |
| llama-3.3-70b | hard_003 | 1 | 1 | 10 | - | - | 2576 | 1610 | 38.9 |
| llama-3.3-70b | hard_003 | 2 | 1 | 1 | Given facts @ B1, Given facts @ B10, Given facts @ B3, Given facts @ B5 (+6 more) | Rule 3 @ S1 | 4563 | 899 | 22.6 |
| llama-3.3-70b | hard_003 | 3 | 1 | 1 | Rule 3 @ S1 | Rule 4 @ S6 | 5585 | 821 | 20.5 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-12b | easy_001 | 1 | 10.1 | 10.5 |
| gemma4-12b | easy_002 | 2 | 15.2 | 15.2 |
| gemma4-12b | easy_003 | 1 | 6.9 | 7.1 |
| gemma4-12b | medium_001 | 2 | 35.7 | 36.1 |
| gemma4-12b | medium_002 | 1 | 16.8 | 17.0 |
| gemma4-12b | medium_004 | 2 | 8.0 | 8.0 |
| gemma4-12b | hard_001 | 2 | 160.0 | 160.7 |
| gemma4-12b | hard_002 | 3 | 71.3 | 71.7 |
| gemma4-12b | hard_003 | 2 | 46.8 | 47.4 |
| gemma4-12b | hard_004 | 1 | 34.9 | 35.2 |
| gemma4-26b-thinking | easy_001 | 1 | 10.7 | 11.0 |
| gemma4-26b-thinking | easy_002 | 2 | 59.0 | 59.0 |
| gemma4-26b-thinking | easy_003 | 1 | 12.2 | 12.3 |
| gemma4-26b-thinking | medium_001 | 1 | 65.0 | 65.3 |
| gemma4-26b-thinking | medium_002 | 1 | 53.5 | 53.8 |
| gemma4-26b-thinking | medium_004 | 2 | 21.5 | 21.5 |
| gemma4-26b-thinking | hard_001 | 2 | 126.8 | 127.3 |
| gemma4-26b-thinking | hard_002 | 2 | 363.3 | 363.4 |
| gemma4-26b-thinking | hard_003 | 5 | 275.6 | 275.9 |
| gemma4-26b-thinking | hard_004 | 2 | 107.8 | 108.4 |
| llama-3.3-70b | easy_001 | 1 | 15.6 | 15.8 |
| llama-3.3-70b | easy_002 | 5 | 171.5 | 173.5 |
| llama-3.3-70b | easy_003 | 1 | 35.7 | 35.9 |
| llama-3.3-70b | medium_001 | 5 | 103.8 | 104.8 |
| llama-3.3-70b | medium_002 | 5 | 111.7 | 114.2 |
| llama-3.3-70b | medium_004 | 5 | 98.3 | 99.3 |
| llama-3.3-70b | hard_001 | 5 | 138.2 | 139.3 |
| llama-3.3-70b | hard_002 | 5 | 110.8 | 112.1 |
| llama-3.3-70b | hard_003 | 3 | 82.0 | - |
