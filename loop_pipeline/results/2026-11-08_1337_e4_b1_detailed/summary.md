# Experiment 2026-11-08_1337_e4_b1_detailed

- **started**: 2026-11-08T13:37:23+01:00
- **wall-clock seconds**: 683.9
- **finished**: 2026-11-08T15:59:05+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **case_ids**: ['hardh_001', 'hardh_002', 'hardh_003', 'hardh_004', 'hardh_005', 'hardh_006', 'hardh_007', 'hardh_008', 'hardh_009', 'hardh_010', 'hardh_011', 'hardh_012', 'hardh_013', 'hardh_014', 'hardh_015', 'hardh_016', 'hardh_017', 'hardh_018', 'hardh_019', 'hardh_020', 'hardh_021', 'hardh_022', 'hardh_023', 'hardh_024', 'hardh_025', 'hardh_026', 'hardh_027', 'hardh_028', 'hardh_029', 'hardh_030']

## 1. Outcome per case (rN = rounds used)

| model | hardh_001 (unsolv) | hardh_002 (solv) | hardh_003 (unsolv) | hardh_004 (unsolv) | hardh_005 (solv) | hardh_006 (solv) | hardh_007 (unsolv) | hardh_008 (solv) | hardh_009 (solv) | hardh_010 (solv) | hardh_011 (solv) | hardh_012 (unsolv) | hardh_013 (unsolv) | hardh_014 (solv) | hardh_015 (solv) | hardh_016 (unsolv) | hardh_017 (unsolv) | hardh_018 (unsolv) | hardh_019 (unsolv) | hardh_020 (solv) | hardh_021 (solv) | hardh_022 (unsolv) | hardh_023 (solv) | hardh_024 (solv) | hardh_025 (unsolv) | hardh_026 (unsolv) | hardh_027 (solv) | hardh_028 (unsolv) | hardh_029 (solv) | hardh_030 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r1) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | solved (r1) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r4) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r2) | UNSOLVABLE wrong (r2) | failed (r4) | failed (r10) | solved (r1) | solved (r1) | failed (r10) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r8) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r4) | UNSOLVABLE wrong (r8) | failed (r10) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r8) |
| qwen3.6-36b | failed (r7) | solved (r2) | failed (r10) | failed (r10) | solved (r1) | solved (r2) | failed (r10) | failed (r5) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | failed (r10) | solved (r2) | solved (r2) | failed (r10) | failed (r10) | failed (r10) | failed (r10) | solved (r1) | solved (r2) | failed (r10) | solved (r3) | solved (r1) | failed (r10) | failed (r10) | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | failed (r10) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 15/15 | 0 | 14 | 1.1 | 15/15 | 0 | 46/46 | 206339 | 7382 | 971 | 914 | 30.5 | 19.9 |
| gemma4-12b | 11/15 | 4 | 9 | 1.2 | 15/15 | 4 | 52/52 | 82723 | 5247 | 907 | 866 | 28.9 | 16.7 |
| ministral-3-14b | 3/15 | 12 | 2 | 1.3 | 13/15 | 10 | 109/111 | 173300 | 9243 | 1142 | 992 | 33.1 | 8.9 |
| qwen3.6-36b | 14/15 | 1 | 8 | 1.5 | 2/15 | 0 | 27/157 | 293281 | 10693 | 1656 | 1581 | 52.7 | 10.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 46/46 | 15 | 0 | 0 |
| gemma4-12b | 52/52 | 20 | 1 | 1 |
| ministral-3-14b | 109/111 | 43 | 20 | 0 |
| qwen3.6-36b | 28/157 | 3 | 1 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | hardh_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_002 | 0 | - |
| qwen3.8-flash-next | hardh_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_005 | 0 | - |
| qwen3.8-flash-next | hardh_006 | 0 | - |
| qwen3.8-flash-next | hardh_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_008 | 0 | - |
| qwen3.8-flash-next | hardh_009 | 0 | - |
| qwen3.8-flash-next | hardh_010 | 0 | - |
| qwen3.8-flash-next | hardh_011 | 0 | - |
| qwen3.8-flash-next | hardh_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_013 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_014 | 0 | - |
| qwen3.8-flash-next | hardh_015 | 0 | - |
| qwen3.8-flash-next | hardh_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_017 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_018 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_020 | 0 | - |
| qwen3.8-flash-next | hardh_021 | 0 | - |
| qwen3.8-flash-next | hardh_022 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_023 | 0 | - |
| qwen3.8-flash-next | hardh_024 | 0 | - |
| qwen3.8-flash-next | hardh_025 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_026 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_027 | 5 -> 0 (-2/+0) | Book Consistency x5 |
| qwen3.8-flash-next | hardh_028 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hardh_029 | 0 | - |
| qwen3.8-flash-next | hardh_030 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_002 | 0 | - |
| gemma4-12b | hardh_003 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 7 x1 |
| gemma4-12b | hardh_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_005 | 0 | - |
| gemma4-12b | hardh_006 | 0 | - |
| gemma4-12b | hardh_007 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_008 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_009 | 0 | - |
| gemma4-12b | hardh_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_011 | 0 | - |
| gemma4-12b | hardh_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_013 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_014 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| gemma4-12b | hardh_015 | 0 | - |
| gemma4-12b | hardh_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_017 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_018 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_020 | 0 | - |
| gemma4-12b | hardh_021 | 0 | - |
| gemma4-12b | hardh_022 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_023 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_024 | 0 | - |
| gemma4-12b | hardh_025 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_026 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_027 | UNSOLVABLE? -> 0 (-0/+0) | - |
| gemma4-12b | hardh_028 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_029 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hardh_030 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_001 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_002 | 5 -> 2 (-2/+1) -> UNSOLVABLE? (-2/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x3, Rule 4 x2, Topic Hierarchy Consistency x2 |
| ministral-3-14b | hardh_003 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_005 | 1 -> 0 (-1/+0) | Rule 4 x1 |
| ministral-3-14b | hardh_006 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_007 | 11 -> 6 (-3/+2) -> 4 (-2/+3) -> 4 (-3/+1) | Rule 3 x15, Shelf Consistency x4, Rule 4 x2 |
| ministral-3-14b | hardh_008 | UNSOLVABLE? -> 8 (-0/+3) -> 2 (-3/+2) -> UNSOLVABLE? (-2/+0) -> 4 (-0/+2) -> 8 (-2/+3) -> UNSOLVABLE? (-3/+0) -> 5 (-0/+3) -> 8 (-3/+3) -> 5 (-3/+3) | Topic Hierarchy Consistency x12, Rule 7 x10, Rule 3 x7 |
| ministral-3-14b | hardh_009 | 0 | - |
| ministral-3-14b | hardh_010 | 0 | - |
| ministral-3-14b | hardh_011 | 8 -> UNSOLVABLE? (-3/+0) -> 8 (-0/+3) -> 7 (-3/+6) -> UNSOLVABLE? (-6/+0) -> 9 (-0/+7) -> UNSOLVABLE? (-7/+0) -> 6 (-0/+3) -> UNSOLVABLE? (-3/+0) -> 7 (-0/+6) | Topic Hierarchy Consistency x13, Rule 3 x13, Shelf Consistency x5 |
| ministral-3-14b | hardh_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_013 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_014 | 8 -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x5, Topic Hierarchy Consistency x2, Rule 4 x1 |
| ministral-3-14b | hardh_015 | 3 -> UNSOLVABLE? (-2/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x2, Rule 3 x1 |
| ministral-3-14b | hardh_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_017 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_018 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_021 | 1 -> UNSOLVABLE? (-1/+0) -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1, Rule 3 x1 |
| ministral-3-14b | hardh_022 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_023 | 1 -> 7 (-1/+4) -> UNSOLVABLE? (-4/+0) -> 5 (-0/+5) -> UNSOLVABLE? (-5/+0) -> 2 (-0/+1) -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x8, Rule 4 x2, Turtle syntax x1 |
| ministral-3-14b | hardh_024 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_025 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_026 | 19 -> 20 (-7/+2) -> UNSOLVABLE? (-3/+0) -> UNSOLVABLE (-0/+0) | Topic Hierarchy Consistency x18, Rule 3 x14, Rule 7 x4 |
| ministral-3-14b | hardh_027 | 16 -> 16 (-1/+0) -> UNSOLVABLE? (-5/+0) -> 15 (-0/+5) -> UNSOLVABLE? (-5/+0) -> 15 (-0/+5) -> UNSOLVABLE? (-5/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x37, Topic Hierarchy Consistency x24, Rule 4 x1 |
| ministral-3-14b | hardh_028 | UNSOLVABLE? -> 22 (-0/+7) -> UNSOLVABLE? (-7/+0) -> 20 (-0/+8) -> UNSOLVABLE? (-8/+0) -> 17 (-0/+8) -> UNSOLVABLE? (-8/+0) -> 17 (-0/+7) -> UNSOLVABLE? (-7/+0) -> 15 (-0/+5) | Rule 3 x46, Topic Hierarchy Consistency x30, Rule 7 x7 |
| ministral-3-14b | hardh_029 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hardh_030 | UNSOLVABLE? -> 5 (-0/+4) -> UNSOLVABLE? (-4/+0) -> 11 (-0/+7) -> UNSOLVABLE? (-7/+0) -> 11 (-0/+7) -> UNSOLVABLE? (-7/+0) -> UNSOLVABLE (-0/+0) | Rule 3 x9, Rule 7 x9, Rule 4 x4 |
| qwen3.6-36b | hardh_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x7 |
| qwen3.6-36b | hardh_002 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.6-36b | hardh_003 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_005 | 0 | - |
| qwen3.6-36b | hardh_006 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.6-36b | hardh_007 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_008 | UNSOLVABLE? -> 1 (-0/+1) -> 1 (-0/+0) -> 24 (-1/+21) -> 1 (-21/+1) | Shelf Consistency x9, Rule 4 x6, Rule 5 x4 |
| qwen3.6-36b | hardh_009 | 0 | - |
| qwen3.6-36b | hardh_010 | 0 | - |
| qwen3.6-36b | hardh_011 | 0 | - |
| qwen3.6-36b | hardh_012 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | hardh_013 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_014 | 12 -> 0 (-4/+0) | Topic Hierarchy Consistency x6, Rule 3 x5, Rule 2 x1 |
| qwen3.6-36b | hardh_015 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |
| qwen3.6-36b | hardh_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_017 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_020 | 0 | - |
| qwen3.6-36b | hardh_021 | 1 -> 0 (-1/+0) | Topic Hierarchy Consistency x1 |
| qwen3.6-36b | hardh_022 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_023 | 9 -> 1 (-4/+1) -> 0 (-1/+0) | Rule 3 x6, Book Consistency x2, Rule 4 x1 |
| qwen3.6-36b | hardh_024 | 0 | - |
| qwen3.6-36b | hardh_025 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_026 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hardh_027 | 0 | - |
| qwen3.6-36b | hardh_028 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.6-36b | hardh_029 | 0 | - |
| qwen3.6-36b | hardh_030 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | hardh_001 | 1 | 1 | UNSOLVABLE? | - | - | 2772 | 1928 | 8.9 |
| qwen3.8-flash-next | hardh_001 | 2 | 1 | UNSOLVABLE | none | none | 3042 | 3659 | 17.0 |
| qwen3.8-flash-next | hardh_002 | 1 | 1 | 0 | - | - | 2784 | 6331 | 27.3 |
| qwen3.8-flash-next | hardh_003 | 1 | 1 | UNSOLVABLE? | - | - | 2766 | 2615 | 11.7 |
| qwen3.8-flash-next | hardh_003 | 2 | 1 | UNSOLVABLE | none | none | 3158 | 2763 | 12.8 |
| qwen3.8-flash-next | hardh_004 | 1 | 1 | UNSOLVABLE? | - | - | 2782 | 5734 | 26.4 |
| qwen3.8-flash-next | hardh_004 | 2 | 1 | UNSOLVABLE | none | none | 3198 | 3557 | 17.4 |
| qwen3.8-flash-next | hardh_005 | 1 | 1 | 0 | - | - | 2755 | 5585 | 23.9 |
| qwen3.8-flash-next | hardh_006 | 1 | 1 | 0 | - | - | 2753 | 6410 | 28.2 |
| qwen3.8-flash-next | hardh_007 | 1 | 1 | UNSOLVABLE? | - | - | 2786 | 3473 | 15.9 |
| qwen3.8-flash-next | hardh_007 | 2 | 1 | UNSOLVABLE | none | none | 3069 | 3012 | 14.0 |
| qwen3.8-flash-next | hardh_008 | 1 | 1 | 0 | - | - | 2795 | 9176 | 41.5 |
| qwen3.8-flash-next | hardh_009 | 1 | 1 | 0 | - | - | 2761 | 7296 | 30.6 |
| qwen3.8-flash-next | hardh_010 | 1 | 1 | 0 | - | - | 2809 | 7430 | 31.8 |
| qwen3.8-flash-next | hardh_011 | 1 | 1 | 0 | - | - | 2772 | 7838 | 34.2 |
| qwen3.8-flash-next | hardh_012 | 1 | 1 | UNSOLVABLE? | - | - | 2791 | 1381 | 6.5 |
| qwen3.8-flash-next | hardh_012 | 2 | 1 | UNSOLVABLE | none | none | 3019 | 1211 | 5.6 |
| qwen3.8-flash-next | hardh_013 | 1 | 1 | UNSOLVABLE? | - | - | 2778 | 1312 | 5.9 |
| qwen3.8-flash-next | hardh_013 | 2 | 1 | UNSOLVABLE | none | none | 2968 | 1478 | 6.7 |
| qwen3.8-flash-next | hardh_014 | 1 | 1 | 0 | - | - | 2762 | 7381 | 31.0 |
| qwen3.8-flash-next | hardh_015 | 1 | 1 | 0 | - | - | 2764 | 7235 | 29.7 |
| qwen3.8-flash-next | hardh_016 | 1 | 1 | UNSOLVABLE? | - | - | 2736 | 1333 | 6.3 |
| qwen3.8-flash-next | hardh_016 | 2 | 1 | UNSOLVABLE | none | none | 2932 | 1108 | 5.6 |
| qwen3.8-flash-next | hardh_017 | 1 | 1 | UNSOLVABLE? | - | - | 2800 | 3218 | 15.3 |
| qwen3.8-flash-next | hardh_017 | 2 | 1 | UNSOLVABLE | none | none | 3083 | 1662 | 7.9 |
| qwen3.8-flash-next | hardh_018 | 1 | 1 | UNSOLVABLE? | - | - | 2745 | 1851 | 8.8 |
| qwen3.8-flash-next | hardh_018 | 2 | 1 | UNSOLVABLE | none | none | 3055 | 2466 | 11.8 |
| qwen3.8-flash-next | hardh_019 | 1 | 1 | UNSOLVABLE? | - | - | 2798 | 1784 | 8.1 |
| qwen3.8-flash-next | hardh_019 | 2 | 1 | UNSOLVABLE | none | none | 3090 | 1539 | 6.9 |
| qwen3.8-flash-next | hardh_020 | 1 | 1 | 0 | - | - | 2793 | 10463 | 44.1 |
| qwen3.8-flash-next | hardh_021 | 1 | 1 | 0 | - | - | 2785 | 10731 | 45.8 |
| qwen3.8-flash-next | hardh_022 | 1 | 1 | UNSOLVABLE? | - | - | 2784 | 2622 | 12.7 |
| qwen3.8-flash-next | hardh_022 | 2 | 1 | UNSOLVABLE | none | none | 3064 | 1575 | 7.0 |
| qwen3.8-flash-next | hardh_023 | 1 | 1 | 0 | - | - | 2809 | 12073 | 53.5 |
| qwen3.8-flash-next | hardh_024 | 1 | 1 | 0 | - | - | 2747 | 7629 | 33.4 |
| qwen3.8-flash-next | hardh_025 | 1 | 1 | UNSOLVABLE? | - | - | 2787 | 943 | 4.5 |
| qwen3.8-flash-next | hardh_025 | 2 | 1 | UNSOLVABLE | none | none | 2942 | 1455 | 6.7 |
| qwen3.8-flash-next | hardh_026 | 1 | 1 | UNSOLVABLE? | - | - | 2765 | 993 | 4.8 |
| qwen3.8-flash-next | hardh_026 | 2 | 1 | UNSOLVABLE | none | none | 2924 | 1179 | 5.6 |
| qwen3.8-flash-next | hardh_027 | 1 | 1 | 5 | - | - | 2795 | 10876 | 45.3 |
| qwen3.8-flash-next | hardh_027 | 2 | 1 | 0 | Book Consistency @ B11, Book Consistency @ B12 | none | 3914 | 6141 | 27.1 |
| qwen3.8-flash-next | hardh_028 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 9394 | 44.1 |
| qwen3.8-flash-next | hardh_028 | 2 | 1 | UNSOLVABLE | none | none | 3362 | 5977 | 27.2 |
| qwen3.8-flash-next | hardh_029 | 1 | 1 | 0 | - | - | 2780 | 7120 | 29.9 |
| qwen3.8-flash-next | hardh_030 | 1 | 1 | UNSOLVABLE? | - | - | 2793 | 2946 | 13.8 |
| qwen3.8-flash-next | hardh_030 | 2 | 1 | UNSOLVABLE | none | none | 3105 | 2456 | 11.3 |
| gemma4-12b | hardh_001 | 1 | 1 | UNSOLVABLE? | - | - | 2718 | 865 | 8.8 |
| gemma4-12b | hardh_001 | 2 | 1 | UNSOLVABLE | none | none | 3640 | 623 | 6.5 |
| gemma4-12b | hardh_002 | 1 | 1 | 0 | - | - | 2728 | 2500 | 25.7 |
| gemma4-12b | hardh_003 | 1 | 1 | 1 | - | - | 2714 | 1897 | 19.4 |
| gemma4-12b | hardh_003 | 2 | 1 | UNSOLVABLE? | Rule 7 @ S5 | none | 4735 | 1269 | 13.5 |
| gemma4-12b | hardh_003 | 3 | 1 | UNSOLVABLE | none | none | 6061 | 872 | 9.6 |
| gemma4-12b | hardh_004 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 2330 | 23.9 |
| gemma4-12b | hardh_004 | 2 | 1 | UNSOLVABLE | none | none | 5115 | 1134 | 12.2 |
| gemma4-12b | hardh_005 | 1 | 1 | 0 | - | - | 2700 | 1996 | 20.4 |
| gemma4-12b | hardh_006 | 1 | 1 | 0 | - | - | 2704 | 1803 | 18.4 |
| gemma4-12b | hardh_007 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 1284 | 13.2 |
| gemma4-12b | hardh_007 | 2 | 1 | UNSOLVABLE | none | none | 4069 | 552 | 5.9 |
| gemma4-12b | hardh_008 | 1 | 1 | UNSOLVABLE? | - | - | 2741 | 6600 | 70.3 |
| gemma4-12b | hardh_008 | 2 | 1 | UNSOLVABLE | none | none | 9398 | 1668 | 19.7 |
| gemma4-12b | hardh_009 | 1 | 1 | 0 | - | - | 2708 | 1605 | 16.5 |
| gemma4-12b | hardh_010 | 1 | 1 | UNSOLVABLE? | - | - | 2752 | 3556 | 36.9 |
| gemma4-12b | hardh_010 | 2 | 1 | UNSOLVABLE | none | none | 6365 | 1115 | 12.4 |
| gemma4-12b | hardh_011 | 1 | 1 | 0 | - | - | 2719 | 3020 | 31.2 |
| gemma4-12b | hardh_012 | 1 | 1 | UNSOLVABLE? | - | - | 2739 | 693 | 7.1 |
| gemma4-12b | hardh_012 | 2 | 1 | UNSOLVABLE | none | none | 3489 | 352 | 3.6 |
| gemma4-12b | hardh_013 | 1 | 1 | UNSOLVABLE? | - | - | 2727 | 668 | 6.8 |
| gemma4-12b | hardh_013 | 2 | 1 | UNSOLVABLE | none | none | 3452 | 321 | 3.4 |
| gemma4-12b | hardh_014 | 1 | 1 | 2 | - | - | 2709 | 1537 | 15.8 |
| gemma4-12b | hardh_014 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 4427 | 1000 | 10.6 |
| gemma4-12b | hardh_015 | 1 | 1 | 0 | - | - | 2712 | 1890 | 19.3 |
| gemma4-12b | hardh_016 | 1 | 1 | UNSOLVABLE? | - | - | 2686 | 693 | 7.0 |
| gemma4-12b | hardh_016 | 2 | 1 | UNSOLVABLE | none | none | 3436 | 421 | 4.4 |
| gemma4-12b | hardh_017 | 1 | 1 | UNSOLVABLE? | - | - | 2750 | 1515 | 15.5 |
| gemma4-12b | hardh_017 | 2 | 1 | UNSOLVABLE | none | none | 4322 | 385 | 4.1 |
| gemma4-12b | hardh_018 | 1 | 1 | UNSOLVABLE? | - | - | 2694 | 1165 | 11.9 |
| gemma4-12b | hardh_018 | 2 | 1 | UNSOLVABLE | none | none | 3916 | 650 | 6.8 |
| gemma4-12b | hardh_019 | 1 | 1 | UNSOLVABLE? | - | - | 2746 | 658 | 6.7 |
| gemma4-12b | hardh_019 | 2 | 1 | UNSOLVABLE | none | none | 3461 | 509 | 5.3 |
| gemma4-12b | hardh_020 | 1 | 1 | 0 | - | - | 2739 | 2434 | 25.0 |
| gemma4-12b | hardh_021 | 1 | 1 | 0 | - | - | 2733 | 2655 | 27.2 |
| gemma4-12b | hardh_022 | 1 | 1 | UNSOLVABLE? | - | - | 2728 | 4692 | 49.0 |
| gemma4-12b | hardh_022 | 2 | 1 | UNSOLVABLE | none | none | 7477 | 628 | 7.3 |
| gemma4-12b | hardh_023 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 3735 | 38.6 |
| gemma4-12b | hardh_023 | 2 | 1 | UNSOLVABLE | none | none | 6551 | 1145 | 12.7 |
| gemma4-12b | hardh_024 | 1 | 1 | 0 | - | - | 2695 | 1835 | 18.7 |
| gemma4-12b | hardh_025 | 1 | 1 | UNSOLVABLE? | - | - | 2737 | 561 | 5.7 |
| gemma4-12b | hardh_025 | 2 | 1 | UNSOLVABLE | none | none | 3355 | 367 | 3.8 |
| gemma4-12b | hardh_026 | 1 | 1 | UNSOLVABLE? | - | - | 2715 | 452 | 4.6 |
| gemma4-12b | hardh_026 | 2 | 1 | UNSOLVABLE | none | none | 3224 | 255 | 2.6 |
| gemma4-12b | hardh_027 | 1 | 1 | UNSOLVABLE? | - | - | 2743 | 1978 | 20.3 |
| gemma4-12b | hardh_027 | 2 | 1 | 0 | none | none | 4778 | 1884 | 20.1 |
| gemma4-12b | hardh_028 | 1 | 1 | UNSOLVABLE? | - | - | 2709 | 5201 | 54.7 |
| gemma4-12b | hardh_028 | 2 | 1 | UNSOLVABLE | none | none | 7967 | 2267 | 25.9 |
| gemma4-12b | hardh_029 | 1 | 1 | UNSOLVABLE? | - | - | 2725 | 2186 | 22.5 |
| gemma4-12b | hardh_029 | 2 | 1 | UNSOLVABLE | none | none | 4968 | 1011 | 10.9 |
| gemma4-12b | hardh_030 | 1 | 1 | UNSOLVABLE? | - | - | 2739 | 1386 | 14.2 |
| gemma4-12b | hardh_030 | 2 | 1 | UNSOLVABLE | none | none | 4182 | 905 | 9.5 |
| ministral-3-14b | hardh_001 | 1 | 1 | UNSOLVABLE? | - | - | 2649 | 980 | 5.4 |
| ministral-3-14b | hardh_001 | 2 | 1 | UNSOLVABLE | none | none | 3681 | 1069 | 6.0 |
| ministral-3-14b | hardh_002 | 1 | 1 | 5 | - | - | 2663 | 2504 | 13.9 |
| ministral-3-14b | hardh_002 | 2 | 1 | 2 | Rule 3 @ S4, Rule 4 @ S4 | Rule 4 @ S2 | 5472 | 1939 | 11.0 |
| ministral-3-14b | hardh_002 | 3 | 1 | UNSOLVABLE? | Rule 4 @ S2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7564 | 1875 | 10.7 |
| ministral-3-14b | hardh_002 | 4 | 1 | UNSOLVABLE | none | none | 9491 | 2019 | 11.7 |
| ministral-3-14b | hardh_003 | 1 | 1 | UNSOLVABLE? | - | - | 2643 | 674 | 3.8 |
| ministral-3-14b | hardh_003 | 2 | 1 | UNSOLVABLE | none | none | 3369 | 260 | 1.5 |
| ministral-3-14b | hardh_004 | 1 | 1 | UNSOLVABLE? | - | - | 2659 | 2885 | 16.1 |
| ministral-3-14b | hardh_004 | 2 | 1 | UNSOLVABLE | none | none | 5596 | 1345 | 7.6 |
| ministral-3-14b | hardh_005 | 1 | 1 | 1 | - | - | 2631 | 1930 | 10.7 |
| ministral-3-14b | hardh_005 | 2 | 1 | 0 | Rule 4 @ S3 | none | 4661 | 1106 | 6.2 |
| ministral-3-14b | hardh_006 | 1 | 1 | UNSOLVABLE? | - | - | 2630 | 905 | 5.0 |
| ministral-3-14b | hardh_006 | 2 | 1 | UNSOLVABLE | none | none | 3587 | 1698 | 9.5 |
| ministral-3-14b | hardh_007 | 1 | 1 | 11 | - | - | 2663 | 4404 | 24.6 |
| ministral-3-14b | hardh_007 | 2 | 1 | 6 | Rule 3 @ S3, Rule 4 @ S3, Rule 7 @ S3 | Shelf Consistency @ S1, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7664 | 3354 | 19.3 |
| ministral-3-14b | hardh_007 | 3 | 1 | 4 | Rule 3 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 4 @ S2, Rule 7 @ S2, Shelf Consistency @ S2 | 11378 | 2728 | 15.9 |
| ministral-3-14b | hardh_007 | 4 | 1 | 4 | Rule 4 @ S2, Rule 7 @ S2, Shelf Consistency @ S2 | Rule 3 @ S4 | 14323 | 2632 | 15.6 |
| ministral-3-14b | hardh_008 | 1 | 1 | UNSOLVABLE? | - | - | 2675 | 2540 | 14.1 |
| ministral-3-14b | hardh_008 | 2 | 1 | 8 | none | Rule 3 @ S6, Rule 4 @ S6, Rule 7 @ S2 | 5267 | 2114 | 11.9 |
| ministral-3-14b | hardh_008 | 3 | 1 | 2 | Rule 3 @ S6, Rule 4 @ S6, Rule 7 @ S2 | Rule 3 @ S5, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 7829 | 1432 | 8.2 |
| ministral-3-14b | hardh_008 | 4 | 1 | UNSOLVABLE? | Rule 3 @ S5, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 9422 | 491 | 2.9 |
| ministral-3-14b | hardh_008 | 5 | 1 | 4 | none | Rule 4 @ S2, Rule 7 @ S2 | 9965 | 1107 | 6.4 |
| ministral-3-14b | hardh_008 | 6 | 1 | 8 | Rule 4 @ S2, Rule 7 @ S2 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 11313 | 576 | 3.4 |
| ministral-3-14b | hardh_008 | 7 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 12419 | 961 | 5.7 |
| ministral-3-14b | hardh_008 | 8 | 1 | 5 | none | Book Consistency @ B5, Rule 4 @ S2, Rule 7 @ S2 | 13432 | 1953 | 11.5 |
| ministral-3-14b | hardh_008 | 9 | 1 | 8 | Book Consistency @ B5, Rule 4 @ S2, Rule 7 @ S2 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 15655 | 434 | 2.7 |
| ministral-3-14b | hardh_008 | 10 | 1 | 5 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Book Consistency @ B8, Rule 4 @ S2, Rule 7 @ S2 | 16619 | 1157 | 7.2 |
| ministral-3-14b | hardh_009 | 1 | 1 | 0 | - | - | 2639 | 3148 | 17.5 |
| ministral-3-14b | hardh_010 | 1 | 1 | 0 | - | - | 2687 | 3092 | 17.2 |
| ministral-3-14b | hardh_011 | 1 | 1 | 8 | - | - | 2651 | 4182 | 23.4 |
| ministral-3-14b | hardh_011 | 2 | 1 | UNSOLVABLE? | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7355 | 460 | 2.7 |
| ministral-3-14b | hardh_011 | 3 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7867 | 2177 | 12.5 |
| ministral-3-14b | hardh_011 | 4 | 1 | 7 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S1 (+2 more) | 10566 | 1906 | 11.1 |
| ministral-3-14b | hardh_011 | 5 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S1 (+2 more) | none | 12847 | 424 | 2.5 |
| ministral-3-14b | hardh_011 | 6 | 1 | 9 | none | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S5 (+3 more) | 13323 | 2639 | 15.6 |
| ministral-3-14b | hardh_011 | 7 | 1 | UNSOLVABLE? | Rule 3 @ S4, Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S5 (+3 more) | none | 16426 | 483 | 3.0 |
| ministral-3-14b | hardh_011 | 8 | 1 | 6 | none | Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1 | 16961 | 2828 | 17.0 |
| ministral-3-14b | hardh_011 | 9 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 4 @ S1, Rule 7 @ S1 | none | 20134 | 416 | 2.6 |
| ministral-3-14b | hardh_011 | 10 | 1 | 7 | none | Rule 3 @ S2, Rule 4 @ S2, Rule 4 @ S5, Rule 6 @ B9 (+2 more) | 20602 | 2681 | 16.5 |
| ministral-3-14b | hardh_012 | 1 | 1 | UNSOLVABLE? | - | - | 2668 | 568 | 3.2 |
| ministral-3-14b | hardh_012 | 2 | 1 | UNSOLVABLE | none | none | 3288 | 276 | 1.6 |
| ministral-3-14b | hardh_013 | 1 | 1 | UNSOLVABLE? | - | - | 2653 | 507 | 2.8 |
| ministral-3-14b | hardh_013 | 2 | 1 | UNSOLVABLE | none | none | 3212 | 562 | 3.1 |
| ministral-3-14b | hardh_014 | 1 | 1 | 8 | - | - | 2641 | 2236 | 12.4 |
| ministral-3-14b | hardh_014 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S6, Rule 4 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5338 | 776 | 4.4 |
| ministral-3-14b | hardh_014 | 3 | 1 | UNSOLVABLE | none | none | 6166 | 626 | 3.6 |
| ministral-3-14b | hardh_015 | 1 | 1 | 3 | - | - | 2642 | 3241 | 18.1 |
| ministral-3-14b | hardh_015 | 2 | 1 | UNSOLVABLE? | Rule 3 @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6109 | 985 | 5.6 |
| ministral-3-14b | hardh_015 | 3 | 1 | UNSOLVABLE | none | none | 7146 | 1325 | 7.6 |
| ministral-3-14b | hardh_016 | 1 | 1 | UNSOLVABLE? | - | - | 2613 | 1841 | 10.2 |
| ministral-3-14b | hardh_016 | 2 | 1 | UNSOLVABLE | none | none | 4506 | 630 | 3.6 |
| ministral-3-14b | hardh_017 | 1 | 1 | UNSOLVABLE? | - | - | 2677 | 1815 | 10.1 |
| ministral-3-14b | hardh_017 | 2 | 1 | UNSOLVABLE | none | none | 4544 | 1356 | 7.6 |
| ministral-3-14b | hardh_018 | 1 | 1 | UNSOLVABLE? | - | - | 2622 | 722 | 4.0 |
| ministral-3-14b | hardh_018 | 2 | 1 | UNSOLVABLE | none | none | 3396 | 736 | 4.1 |
| ministral-3-14b | hardh_019 | 1 | 1 | UNSOLVABLE? | - | - | 2674 | 857 | 4.8 |
| ministral-3-14b | hardh_019 | 2 | 1 | UNSOLVABLE | none | none | 3583 | 3360 | 18.8 |
| ministral-3-14b | hardh_020 | 1 | 1 | UNSOLVABLE? | - | - | 2671 | 1425 | 7.9 |
| ministral-3-14b | hardh_020 | 2 | 1 | UNSOLVABLE | none | none | 4148 | 1236 | 6.9 |
| ministral-3-14b | hardh_021 | 1 | 0 | 1 | - | - | 2663 | 2647 | 14.7 |
| ministral-3-14b | hardh_021 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 5509 | 288 | 1.7 |
| ministral-3-14b | hardh_021 | 3 | 1 | 1 | none | Rule 3 @ S2 | 5849 | 1526 | 8.6 |
| ministral-3-14b | hardh_021 | 4 | 1 | UNSOLVABLE? | Rule 3 @ S2 | none | 7492 | 2311 | 13.2 |
| ministral-3-14b | hardh_021 | 5 | 1 | UNSOLVABLE | none | none | 9855 | 1967 | 11.4 |
| ministral-3-14b | hardh_022 | 1 | 1 | UNSOLVABLE? | - | - | 2660 | 1135 | 6.3 |
| ministral-3-14b | hardh_022 | 2 | 1 | UNSOLVABLE | none | none | 3847 | 733 | 4.1 |
| ministral-3-14b | hardh_023 | 1 | 0 | 1 | - | - | 2689 | 1535 | 8.6 |
| ministral-3-14b | hardh_023 | 2 | 1 | 7 | Turtle syntax @ - | Rule 3 @ S6, Rule 4 @ S6, Shelf Consistency @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4423 | 924 | 5.2 |
| ministral-3-14b | hardh_023 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S6, Rule 4 @ S6, Shelf Consistency @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 5740 | 1220 | 6.9 |
| ministral-3-14b | hardh_023 | 4 | 1 | 5 | none | Rule 3 @ S2, Rule 3 @ S6, Rule 4 @ S4, Rule 6 @ B12 (+1 more) | 7012 | 1943 | 11.1 |
| ministral-3-14b | hardh_023 | 5 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S6, Rule 4 @ S4, Rule 6 @ B12 (+1 more) | none | 9240 | 238 | 1.4 |
| ministral-3-14b | hardh_023 | 6 | 1 | 2 | none | Rule 3 @ S6 | 9530 | 1260 | 7.3 |
| ministral-3-14b | hardh_023 | 7 | 1 | UNSOLVABLE? | Rule 3 @ S6 | none | 10960 | 415 | 2.5 |
| ministral-3-14b | hardh_023 | 8 | 1 | UNSOLVABLE | none | none | 11427 | 1076 | 6.3 |
| ministral-3-14b | hardh_024 | 1 | 1 | UNSOLVABLE? | - | - | 2625 | 1539 | 8.6 |
| ministral-3-14b | hardh_024 | 2 | 1 | UNSOLVABLE | none | none | 4216 | 1150 | 6.5 |
| ministral-3-14b | hardh_025 | 1 | 1 | UNSOLVABLE? | - | - | 2666 | 1832 | 10.2 |
| ministral-3-14b | hardh_025 | 2 | 1 | UNSOLVABLE | none | none | 4550 | 124 | 0.7 |
| ministral-3-14b | hardh_026 | 1 | 1 | 19 | - | - | 2644 | 850 | 4.7 |
| ministral-3-14b | hardh_026 | 2 | 1 | 20 | Rule 3 @ S2, Rule 3 @ S5, Rule 4 @ S2, Rule 4 @ S5 (+3 more) | Book Consistency @ B9, Rule 3 @ S3 | 4492 | 4629 | 26.2 |
| ministral-3-14b | hardh_026 | 3 | 1 | UNSOLVABLE? | Book Consistency @ B9, Rule 3 @ S3, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10216 | 327 | 2.0 |
| ministral-3-14b | hardh_026 | 4 | 1 | UNSOLVABLE | none | none | 10595 | 1954 | 11.3 |
| ministral-3-14b | hardh_027 | 1 | 1 | 16 | - | - | 2673 | 2023 | 11.3 |
| ministral-3-14b | hardh_027 | 2 | 1 | 16 | Rule 4 @ S2 | none | 5579 | 4269 | 24.2 |
| ministral-3-14b | hardh_027 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6 (+1 more) | none | 10752 | 575 | 3.4 |
| ministral-3-14b | hardh_027 | 4 | 1 | 15 | none | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6 (+1 more) | 11379 | 1037 | 6.1 |
| ministral-3-14b | hardh_027 | 5 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6 (+1 more) | none | 13266 | 504 | 3.0 |
| ministral-3-14b | hardh_027 | 6 | 1 | 15 | none | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6 (+1 more) | 13822 | 2770 | 16.4 |
| ministral-3-14b | hardh_027 | 7 | 1 | UNSOLVABLE? | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 3 @ S6 (+1 more) | none | 17442 | 551 | 3.4 |
| ministral-3-14b | hardh_027 | 8 | 1 | UNSOLVABLE | none | none | 18045 | 2616 | 15.8 |
| ministral-3-14b | hardh_028 | 1 | 1 | UNSOLVABLE? | - | - | 2636 | 2422 | 13.5 |
| ministral-3-14b | hardh_028 | 2 | 1 | 22 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+3 more) | 5110 | 2142 | 12.1 |
| ministral-3-14b | hardh_028 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+3 more) | none | 8328 | 2260 | 13.0 |
| ministral-3-14b | hardh_028 | 4 | 1 | 20 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+4 more) | 10639 | 1520 | 8.9 |
| ministral-3-14b | hardh_028 | 5 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+4 more) | none | 13229 | 820 | 4.9 |
| ministral-3-14b | hardh_028 | 6 | 1 | 17 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+4 more) | 14101 | 1408 | 8.3 |
| ministral-3-14b | hardh_028 | 7 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+4 more) | none | 16400 | 400 | 2.5 |
| ministral-3-14b | hardh_028 | 8 | 1 | 17 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+3 more) | 16852 | 1278 | 7.7 |
| ministral-3-14b | hardh_028 | 9 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4 (+3 more) | none | 19037 | 354 | 2.3 |
| ministral-3-14b | hardh_028 | 10 | 1 | 15 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S4, Rule 7 @ S1 (+1 more) | 19443 | 1272 | 7.8 |
| ministral-3-14b | hardh_029 | 1 | 1 | UNSOLVABLE? | - | - | 2657 | 1631 | 9.1 |
| ministral-3-14b | hardh_029 | 2 | 1 | UNSOLVABLE | none | none | 4340 | 1125 | 6.3 |
| ministral-3-14b | hardh_030 | 1 | 1 | UNSOLVABLE? | - | - | 2670 | 1377 | 7.7 |
| ministral-3-14b | hardh_030 | 2 | 1 | 5 | none | Rule 3 @ S6, Rule 4 @ S3, Rule 4 @ S6, Rule 7 @ S3 | 4099 | 1945 | 10.9 |
| ministral-3-14b | hardh_030 | 3 | 1 | UNSOLVABLE? | Rule 3 @ S6, Rule 4 @ S3, Rule 4 @ S6, Rule 7 @ S3 | none | 6323 | 1112 | 6.3 |
| ministral-3-14b | hardh_030 | 4 | 1 | 11 | none | Book Consistency @ B10, Rule 3 @ S5, Rule 4 @ S3, Rule 7 @ S3 (+3 more) | 7487 | 3097 | 17.7 |
| ministral-3-14b | hardh_030 | 5 | 1 | UNSOLVABLE? | Book Consistency @ B10, Rule 3 @ S5, Rule 4 @ S3, Rule 7 @ S3 (+3 more) | none | 11160 | 2039 | 11.9 |
| ministral-3-14b | hardh_030 | 6 | 1 | 11 | none | Book Consistency @ B10, Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S3 (+3 more) | 13251 | 1819 | 10.7 |
| ministral-3-14b | hardh_030 | 7 | 1 | UNSOLVABLE? | Book Consistency @ B10, Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S3 (+3 more) | none | 15632 | 462 | 2.8 |
| ministral-3-14b | hardh_030 | 8 | 1 | UNSOLVABLE | none | none | 16146 | 2261 | 13.6 |
| qwen3.6-36b | hardh_001 | 1 | 0 | 1 | - | - | 2736 | 3276 | 17.1 |
| qwen3.6-36b | hardh_001 | 2 | 0 | 1 | none | none | 6221 | 1347 | 7.2 |
| qwen3.6-36b | hardh_001 | 3 | 0 | 1 | none | none | 7772 | 1347 | 7.3 |
| qwen3.6-36b | hardh_001 | 4 | 0 | 1 | none | none | 9323 | 1347 | 7.3 |
| qwen3.6-36b | hardh_001 | 5 | 0 | 1 | none | none | 10874 | 1347 | 7.3 |
| qwen3.6-36b | hardh_001 | 6 | 0 | 1 | none | none | 12425 | 1341 | 7.3 |
| qwen3.6-36b | hardh_001 | 7 | 0 | 1 | none | none | 13970 | 1341 | 7.4 |
| qwen3.6-36b | hardh_002 | 1 | 1 | 1 | - | - | 2748 | 7800 | 40.9 |
| qwen3.6-36b | hardh_002 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10674 | 2464 | 13.3 |
| qwen3.6-36b | hardh_003 | 1 | 0 | 1 | - | - | 2730 | 6255 | 32.7 |
| qwen3.6-36b | hardh_003 | 2 | 0 | 1 | none | none | 9194 | 887 | 4.9 |
| qwen3.6-36b | hardh_003 | 3 | 0 | 1 | none | none | 10285 | 5 | 0.2 |
| qwen3.6-36b | hardh_003 | 4 | 0 | 1 | none | none | 10484 | 5 | 0.2 |
| qwen3.6-36b | hardh_003 | 5 | 0 | 1 | none | none | 10683 | 5 | 0.1 |
| qwen3.6-36b | hardh_003 | 6 | 0 | 1 | none | none | 10882 | 5 | 0.1 |
| qwen3.6-36b | hardh_003 | 7 | 0 | 1 | none | none | 11081 | 5 | 0.2 |
| qwen3.6-36b | hardh_003 | 8 | 0 | 1 | none | none | 11280 | 5 | 0.2 |
| qwen3.6-36b | hardh_003 | 9 | 0 | 1 | none | none | 11479 | 5 | 0.2 |
| qwen3.6-36b | hardh_003 | 10 | 0 | 1 | none | none | 11678 | 5 | 0.2 |
| qwen3.6-36b | hardh_004 | 1 | 0 | 1 | - | - | 2746 | 7635 | 40.0 |
| qwen3.6-36b | hardh_004 | 2 | 0 | 1 | none | none | 10529 | 1473 | 8.0 |
| qwen3.6-36b | hardh_004 | 3 | 0 | 1 | none | none | 12206 | 2066 | 11.2 |
| qwen3.6-36b | hardh_004 | 4 | 0 | 1 | none | none | 14476 | 2126 | 11.6 |
| qwen3.6-36b | hardh_004 | 5 | 0 | 1 | none | none | 16806 | 1966 | 10.8 |
| qwen3.6-36b | hardh_004 | 6 | 0 | 1 | none | none | 18976 | 5 | 0.3 |
| qwen3.6-36b | hardh_004 | 7 | 0 | 1 | none | none | 19175 | 5 | 0.2 |
| qwen3.6-36b | hardh_004 | 8 | 0 | 1 | none | none | 19374 | 5 | 0.2 |
| qwen3.6-36b | hardh_004 | 9 | 0 | 1 | none | none | 19573 | 5 | 0.2 |
| qwen3.6-36b | hardh_004 | 10 | 0 | 1 | none | none | 19772 | 5 | 0.2 |
| qwen3.6-36b | hardh_005 | 1 | 1 | 0 | - | - | 2719 | 5401 | 28.2 |
| qwen3.6-36b | hardh_006 | 1 | 1 | 3 | - | - | 2717 | 5590 | 30.3 |
| qwen3.6-36b | hardh_006 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8540 | 1913 | 11.2 |
| qwen3.6-36b | hardh_007 | 1 | 0 | 1 | - | - | 2750 | 3305 | 17.2 |
| qwen3.6-36b | hardh_007 | 2 | 0 | 1 | none | none | 6260 | 1149 | 6.2 |
| qwen3.6-36b | hardh_007 | 3 | 0 | 1 | none | none | 7612 | 1149 | 6.2 |
| qwen3.6-36b | hardh_007 | 4 | 0 | 1 | none | none | 8964 | 1149 | 6.3 |
| qwen3.6-36b | hardh_007 | 5 | 0 | 1 | none | none | 10316 | 1149 | 6.2 |
| qwen3.6-36b | hardh_007 | 6 | 0 | 1 | none | none | 11668 | 1149 | 6.3 |
| qwen3.6-36b | hardh_007 | 7 | 0 | 1 | none | none | 13020 | 1149 | 6.3 |
| qwen3.6-36b | hardh_007 | 8 | 0 | 1 | none | none | 14372 | 1149 | 6.3 |
| qwen3.6-36b | hardh_007 | 9 | 0 | 1 | none | none | 15724 | 1149 | 6.4 |
| qwen3.6-36b | hardh_007 | 10 | 0 | 1 | none | none | 17076 | 1149 | 6.4 |
| qwen3.6-36b | hardh_008 | 1 | 1 | UNSOLVABLE? | - | - | 2759 | 12849 | 67.6 |
| qwen3.6-36b | hardh_008 | 2 | 0 | 1 | none | Turtle syntax @ - | 15665 | 5424 | 29.9 |
| qwen3.6-36b | hardh_008 | 3 | 0 | 1 | none | none | 21292 | 4185 | 26.1 |
| qwen3.6-36b | hardh_008 | 4 | 1 | 24 | Turtle syntax @ - | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3 (+17 more) | 25680 | 4082 | 22.8 |
| qwen3.6-36b | hardh_008 | 5 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 4 @ S1, Rule 4 @ S2, Rule 4 @ S3 (+17 more) | Turtle syntax @ - | 30542 | 4280 | 24.1 |
| qwen3.6-36b | hardh_009 | 1 | 1 | 0 | - | - | 2725 | 7644 | 40.0 |
| qwen3.6-36b | hardh_010 | 1 | 1 | 0 | - | - | 2773 | 6973 | 36.5 |
| qwen3.6-36b | hardh_011 | 1 | 1 | 0 | - | - | 2736 | 8966 | 46.9 |
| qwen3.6-36b | hardh_012 | 1 | 1 | UNSOLVABLE? | - | - | 2755 | 1632 | 8.6 |
| qwen3.6-36b | hardh_012 | 2 | 1 | UNSOLVABLE | none | none | 4444 | 598 | 3.2 |
| qwen3.6-36b | hardh_013 | 1 | 0 | 1 | - | - | 2742 | 1690 | 8.8 |
| qwen3.6-36b | hardh_013 | 2 | 0 | 1 | none | none | 4637 | 528 | 2.9 |
| qwen3.6-36b | hardh_013 | 3 | 0 | 1 | none | none | 5368 | 627 | 3.4 |
| qwen3.6-36b | hardh_013 | 4 | 0 | 1 | none | none | 6200 | 637 | 3.5 |
| qwen3.6-36b | hardh_013 | 5 | 0 | 1 | none | none | 7041 | 519 | 2.9 |
| qwen3.6-36b | hardh_013 | 6 | 0 | 1 | none | none | 7763 | 630 | 3.4 |
| qwen3.6-36b | hardh_013 | 7 | 0 | 1 | none | none | 8598 | 519 | 2.9 |
| qwen3.6-36b | hardh_013 | 8 | 0 | 1 | none | none | 9320 | 519 | 2.9 |
| qwen3.6-36b | hardh_013 | 9 | 0 | 1 | none | none | 10042 | 519 | 2.9 |
| qwen3.6-36b | hardh_013 | 10 | 0 | 1 | none | none | 10764 | 519 | 2.9 |
| qwen3.6-36b | hardh_014 | 1 | 1 | 12 | - | - | 2726 | 6728 | 35.1 |
| qwen3.6-36b | hardh_014 | 2 | 1 | 0 | Rule 2 @ B4, Rule 3 @ S3, Rule 3 @ S4, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10129 | 4347 | 23.3 |
| qwen3.6-36b | hardh_015 | 1 | 1 | 2 | - | - | 2728 | 5232 | 27.3 |
| qwen3.6-36b | hardh_015 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8140 | 3298 | 17.6 |
| qwen3.6-36b | hardh_016 | 1 | 0 | 1 | - | - | 2700 | 1459 | 7.7 |
| qwen3.6-36b | hardh_016 | 2 | 0 | 1 | none | none | 4364 | 699 | 3.8 |
| qwen3.6-36b | hardh_016 | 3 | 0 | 1 | none | none | 5266 | 699 | 3.8 |
| qwen3.6-36b | hardh_016 | 4 | 0 | 1 | none | none | 6168 | 693 | 3.7 |
| qwen3.6-36b | hardh_016 | 5 | 0 | 1 | none | none | 7064 | 693 | 3.8 |
| qwen3.6-36b | hardh_016 | 6 | 0 | 1 | none | none | 7960 | 693 | 3.8 |
| qwen3.6-36b | hardh_016 | 7 | 0 | 1 | none | none | 8856 | 693 | 3.8 |
| qwen3.6-36b | hardh_016 | 8 | 0 | 1 | none | none | 9752 | 693 | 3.8 |
| qwen3.6-36b | hardh_016 | 9 | 0 | 1 | none | none | 10648 | 693 | 3.8 |
| qwen3.6-36b | hardh_016 | 10 | 0 | 1 | none | none | 11544 | 693 | 3.8 |
| qwen3.6-36b | hardh_017 | 1 | 0 | 1 | - | - | 2764 | 2435 | 12.8 |
| qwen3.6-36b | hardh_017 | 2 | 0 | 1 | none | none | 5404 | 939 | 5.1 |
| qwen3.6-36b | hardh_017 | 3 | 0 | 1 | none | none | 6546 | 686 | 3.7 |
| qwen3.6-36b | hardh_017 | 4 | 0 | 1 | none | none | 7435 | 939 | 5.0 |
| qwen3.6-36b | hardh_017 | 5 | 0 | 1 | none | none | 8577 | 691 | 3.8 |
| qwen3.6-36b | hardh_017 | 6 | 0 | 1 | none | none | 9471 | 685 | 3.8 |
| qwen3.6-36b | hardh_017 | 7 | 0 | 1 | none | none | 10359 | 685 | 3.8 |
| qwen3.6-36b | hardh_017 | 8 | 0 | 1 | none | none | 11247 | 933 | 5.2 |
| qwen3.6-36b | hardh_017 | 9 | 0 | 1 | none | none | 12383 | 685 | 3.8 |
| qwen3.6-36b | hardh_017 | 10 | 0 | 1 | none | none | 13271 | 933 | 5.2 |
| qwen3.6-36b | hardh_018 | 1 | 0 | 1 | - | - | 2709 | 3211 | 16.8 |
| qwen3.6-36b | hardh_018 | 2 | 0 | 1 | none | none | 6125 | 1185 | 6.4 |
| qwen3.6-36b | hardh_018 | 3 | 0 | 1 | none | none | 7514 | 1185 | 6.4 |
| qwen3.6-36b | hardh_018 | 4 | 0 | 1 | none | none | 8903 | 1185 | 6.5 |
| qwen3.6-36b | hardh_018 | 5 | 0 | 1 | none | none | 10292 | 5 | 0.2 |
| qwen3.6-36b | hardh_018 | 6 | 0 | 1 | none | none | 10491 | 5 | 0.2 |
| qwen3.6-36b | hardh_018 | 7 | 0 | 1 | none | none | 10690 | 5 | 0.1 |
| qwen3.6-36b | hardh_018 | 8 | 0 | 1 | none | none | 10889 | 1185 | 6.6 |
| qwen3.6-36b | hardh_018 | 9 | 0 | 1 | none | none | 12278 | 1185 | 7.3 |
| qwen3.6-36b | hardh_018 | 10 | 0 | 1 | none | none | 13667 | 1185 | 7.1 |
| qwen3.6-36b | hardh_019 | 1 | 0 | 1 | - | - | 2762 | 1736 | 9.1 |
| qwen3.6-36b | hardh_019 | 2 | 0 | 1 | none | none | 4703 | 912 | 4.9 |
| qwen3.6-36b | hardh_019 | 3 | 0 | 1 | none | none | 5818 | 912 | 4.9 |
| qwen3.6-36b | hardh_019 | 4 | 0 | 1 | none | none | 6933 | 912 | 5.0 |
| qwen3.6-36b | hardh_019 | 5 | 0 | 1 | none | none | 8048 | 912 | 5.0 |
| qwen3.6-36b | hardh_019 | 6 | 0 | 1 | none | none | 9163 | 912 | 5.0 |
| qwen3.6-36b | hardh_019 | 7 | 0 | 1 | none | none | 10278 | 728 | 4.0 |
| qwen3.6-36b | hardh_019 | 8 | 0 | 1 | none | none | 11209 | 912 | 5.1 |
| qwen3.6-36b | hardh_019 | 9 | 0 | 1 | none | none | 12324 | 912 | 5.0 |
| qwen3.6-36b | hardh_019 | 10 | 0 | 1 | none | none | 13439 | 477 | 2.8 |
| qwen3.6-36b | hardh_020 | 1 | 1 | 0 | - | - | 2757 | 8054 | 42.2 |
| qwen3.6-36b | hardh_021 | 1 | 1 | 1 | - | - | 2749 | 7329 | 38.3 |
| qwen3.6-36b | hardh_021 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 10198 | 3752 | 20.1 |
| qwen3.6-36b | hardh_022 | 1 | 0 | 1 | - | - | 2748 | 2859 | 14.9 |
| qwen3.6-36b | hardh_022 | 2 | 0 | 1 | none | none | 5812 | 697 | 3.8 |
| qwen3.6-36b | hardh_022 | 3 | 0 | 1 | none | none | 6712 | 1019 | 5.5 |
| qwen3.6-36b | hardh_022 | 4 | 0 | 1 | none | none | 7934 | 822 | 4.5 |
| qwen3.6-36b | hardh_022 | 5 | 0 | 1 | none | none | 8959 | 1009 | 5.5 |
| qwen3.6-36b | hardh_022 | 6 | 0 | 1 | none | none | 10171 | 822 | 4.5 |
| qwen3.6-36b | hardh_022 | 7 | 0 | 1 | none | none | 11196 | 822 | 4.6 |
| qwen3.6-36b | hardh_022 | 8 | 0 | 1 | none | none | 12221 | 822 | 4.5 |
| qwen3.6-36b | hardh_022 | 9 | 0 | 1 | none | none | 13246 | 822 | 4.6 |
| qwen3.6-36b | hardh_022 | 10 | 0 | 1 | none | none | 14271 | 818 | 4.5 |
| qwen3.6-36b | hardh_023 | 1 | 1 | 9 | - | - | 2773 | 11856 | 65.2 |
| qwen3.6-36b | hardh_023 | 2 | 1 | 1 | Book Consistency @ B1, Book Consistency @ B11, Rule 3 @ S6, Rule 4 @ S6 | Rule 7 @ S5 | 15104 | 5429 | 29.5 |
| qwen3.6-36b | hardh_023 | 3 | 1 | 0 | Rule 7 @ S5 | none | 20655 | 6065 | 33.3 |
| qwen3.6-36b | hardh_024 | 1 | 1 | 0 | - | - | 2711 | 5193 | 27.2 |
| qwen3.6-36b | hardh_025 | 1 | 0 | 1 | - | - | 2751 | 1636 | 8.6 |
| qwen3.6-36b | hardh_025 | 2 | 0 | 1 | none | none | 4592 | 395 | 2.2 |
| qwen3.6-36b | hardh_025 | 3 | 0 | 1 | none | none | 5190 | 6 | 0.2 |
| qwen3.6-36b | hardh_025 | 4 | 0 | 1 | none | none | 5391 | 395 | 2.2 |
| qwen3.6-36b | hardh_025 | 5 | 0 | 1 | none | none | 5989 | 395 | 2.2 |
| qwen3.6-36b | hardh_025 | 6 | 0 | 1 | none | none | 6587 | 395 | 2.2 |
| qwen3.6-36b | hardh_025 | 7 | 0 | 1 | none | none | 7185 | 395 | 2.2 |
| qwen3.6-36b | hardh_025 | 8 | 0 | 1 | none | none | 7783 | 395 | 2.2 |
| qwen3.6-36b | hardh_025 | 9 | 0 | 1 | none | none | 8381 | 395 | 2.2 |
| qwen3.6-36b | hardh_025 | 10 | 0 | 1 | none | none | 8979 | 395 | 2.3 |
| qwen3.6-36b | hardh_026 | 1 | 0 | 1 | - | - | 2729 | 1477 | 7.7 |
| qwen3.6-36b | hardh_026 | 2 | 0 | 1 | none | none | 4415 | 404 | 2.2 |
| qwen3.6-36b | hardh_026 | 3 | 0 | 1 | none | none | 5023 | 340 | 1.9 |
| qwen3.6-36b | hardh_026 | 4 | 0 | 1 | none | none | 5566 | 340 | 1.9 |
| qwen3.6-36b | hardh_026 | 5 | 0 | 1 | none | none | 6109 | 340 | 1.9 |
| qwen3.6-36b | hardh_026 | 6 | 0 | 1 | none | none | 6652 | 340 | 1.9 |
| qwen3.6-36b | hardh_026 | 7 | 0 | 1 | none | none | 7195 | 340 | 1.9 |
| qwen3.6-36b | hardh_026 | 8 | 0 | 1 | none | none | 7738 | 340 | 1.9 |
| qwen3.6-36b | hardh_026 | 9 | 0 | 1 | none | none | 8281 | 340 | 1.9 |
| qwen3.6-36b | hardh_026 | 10 | 0 | 1 | none | none | 8824 | 340 | 2.0 |
| qwen3.6-36b | hardh_027 | 1 | 1 | 0 | - | - | 2759 | 5547 | 28.9 |
| qwen3.6-36b | hardh_028 | 1 | 1 | UNSOLVABLE? | - | - | 2723 | 9101 | 49.2 |
| qwen3.6-36b | hardh_028 | 2 | 1 | UNSOLVABLE | none | none | 11880 | 4517 | 24.3 |
| qwen3.6-36b | hardh_029 | 1 | 1 | 0 | - | - | 2744 | 6871 | 36.0 |
| qwen3.6-36b | hardh_030 | 1 | 0 | 1 | - | - | 2757 | 3287 | 17.1 |
| qwen3.6-36b | hardh_030 | 2 | 0 | 1 | none | none | 6249 | 823 | 4.5 |
| qwen3.6-36b | hardh_030 | 3 | 0 | 1 | none | none | 7275 | 584 | 3.2 |
| qwen3.6-36b | hardh_030 | 4 | 0 | 1 | none | none | 8062 | 714 | 3.9 |
| qwen3.6-36b | hardh_030 | 5 | 0 | 1 | none | none | 8979 | 584 | 3.3 |
| qwen3.6-36b | hardh_030 | 6 | 0 | 1 | none | none | 9766 | 674 | 3.7 |
| qwen3.6-36b | hardh_030 | 7 | 0 | 1 | none | none | 10643 | 585 | 3.3 |
| qwen3.6-36b | hardh_030 | 8 | 0 | 1 | none | none | 11431 | 584 | 3.2 |
| qwen3.6-36b | hardh_030 | 9 | 0 | 1 | none | none | 12218 | 584 | 3.3 |
| qwen3.6-36b | hardh_030 | 10 | 0 | 1 | none | none | 13005 | 675 | 3.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | hardh_001 | 2 | 25.9 | 26.0 |
| qwen3.8-flash-next | hardh_002 | 1 | 27.3 | 31.4 |
| qwen3.8-flash-next | hardh_003 | 2 | 24.5 | 24.5 |
| qwen3.8-flash-next | hardh_004 | 2 | 43.8 | 43.8 |
| qwen3.8-flash-next | hardh_005 | 1 | 23.9 | 28.3 |
| qwen3.8-flash-next | hardh_006 | 1 | 28.2 | 31.7 |
| qwen3.8-flash-next | hardh_007 | 2 | 29.9 | 29.9 |
| qwen3.8-flash-next | hardh_008 | 1 | 41.5 | 46.1 |
| qwen3.8-flash-next | hardh_009 | 1 | 30.6 | 34.6 |
| qwen3.8-flash-next | hardh_010 | 1 | 31.8 | 34.6 |
| qwen3.8-flash-next | hardh_011 | 1 | 34.2 | 36.8 |
| qwen3.8-flash-next | hardh_012 | 2 | 12.0 | 12.1 |
| qwen3.8-flash-next | hardh_013 | 2 | 12.6 | 12.6 |
| qwen3.8-flash-next | hardh_014 | 1 | 31.0 | 33.4 |
| qwen3.8-flash-next | hardh_015 | 1 | 29.7 | 32.2 |
| qwen3.8-flash-next | hardh_016 | 2 | 11.9 | 11.9 |
| qwen3.8-flash-next | hardh_017 | 2 | 23.2 | 23.2 |
| qwen3.8-flash-next | hardh_018 | 2 | 20.7 | 20.7 |
| qwen3.8-flash-next | hardh_019 | 2 | 15.0 | 15.0 |
| qwen3.8-flash-next | hardh_020 | 1 | 44.1 | 46.9 |
| qwen3.8-flash-next | hardh_021 | 1 | 45.8 | 48.4 |
| qwen3.8-flash-next | hardh_022 | 2 | 19.6 | 19.6 |
| qwen3.8-flash-next | hardh_023 | 1 | 53.5 | 56.3 |
| qwen3.8-flash-next | hardh_024 | 1 | 33.4 | 35.8 |
| qwen3.8-flash-next | hardh_025 | 2 | 11.1 | 11.2 |
| qwen3.8-flash-next | hardh_026 | 2 | 10.3 | 10.4 |
| qwen3.8-flash-next | hardh_027 | 2 | 72.4 | 83.5 |
| qwen3.8-flash-next | hardh_028 | 2 | 71.3 | 71.3 |
| qwen3.8-flash-next | hardh_029 | 1 | 29.9 | 34.0 |
| qwen3.8-flash-next | hardh_030 | 2 | 25.1 | 25.1 |
| gemma4-12b | hardh_001 | 2 | 15.3 | 15.4 |
| gemma4-12b | hardh_002 | 1 | 25.7 | 29.3 |
| gemma4-12b | hardh_003 | 3 | 42.5 | 46.2 |
| gemma4-12b | hardh_004 | 2 | 36.1 | 36.1 |
| gemma4-12b | hardh_005 | 1 | 20.4 | 23.9 |
| gemma4-12b | hardh_006 | 1 | 18.4 | 21.7 |
| gemma4-12b | hardh_007 | 2 | 19.0 | 19.1 |
| gemma4-12b | hardh_008 | 2 | 90.1 | 90.1 |
| gemma4-12b | hardh_009 | 1 | 16.5 | 20.8 |
| gemma4-12b | hardh_010 | 2 | 49.3 | 49.4 |
| gemma4-12b | hardh_011 | 1 | 31.2 | 33.7 |
| gemma4-12b | hardh_012 | 2 | 10.8 | 10.8 |
| gemma4-12b | hardh_013 | 2 | 10.2 | 10.2 |
| gemma4-12b | hardh_014 | 2 | 26.3 | 31.3 |
| gemma4-12b | hardh_015 | 1 | 19.3 | 21.6 |
| gemma4-12b | hardh_016 | 2 | 11.4 | 11.4 |
| gemma4-12b | hardh_017 | 2 | 19.6 | 19.6 |
| gemma4-12b | hardh_018 | 2 | 18.7 | 18.8 |
| gemma4-12b | hardh_019 | 2 | 12.1 | 12.1 |
| gemma4-12b | hardh_020 | 1 | 25.0 | 27.7 |
| gemma4-12b | hardh_021 | 1 | 27.2 | 30.1 |
| gemma4-12b | hardh_022 | 2 | 56.3 | 56.3 |
| gemma4-12b | hardh_023 | 2 | 51.3 | 51.3 |
| gemma4-12b | hardh_024 | 1 | 18.7 | 21.1 |
| gemma4-12b | hardh_025 | 2 | 9.5 | 9.5 |
| gemma4-12b | hardh_026 | 2 | 7.3 | 7.3 |
| gemma4-12b | hardh_027 | 2 | 40.4 | 44.9 |
| gemma4-12b | hardh_028 | 2 | 80.6 | 80.9 |
| gemma4-12b | hardh_029 | 2 | 33.3 | 33.4 |
| gemma4-12b | hardh_030 | 2 | 23.7 | 23.8 |
| ministral-3-14b | hardh_001 | 2 | 11.4 | 11.4 |
| ministral-3-14b | hardh_002 | 4 | 47.3 | 54.8 |
| ministral-3-14b | hardh_003 | 2 | 5.3 | 5.3 |
| ministral-3-14b | hardh_004 | 2 | 23.7 | 23.7 |
| ministral-3-14b | hardh_005 | 2 | 17.0 | 24.3 |
| ministral-3-14b | hardh_006 | 2 | 14.5 | 14.6 |
| ministral-3-14b | hardh_007 | 4 | 75.6 | 90.3 |
| ministral-3-14b | hardh_008 | 10 | 74.1 | 108.8 |
| ministral-3-14b | hardh_009 | 1 | 17.5 | 21.9 |
| ministral-3-14b | hardh_010 | 1 | 17.2 | 20.1 |
| ministral-3-14b | hardh_011 | 10 | 106.9 | 122.2 |
| ministral-3-14b | hardh_012 | 2 | 4.7 | 4.8 |
| ministral-3-14b | hardh_013 | 2 | 6.0 | 6.0 |
| ministral-3-14b | hardh_014 | 3 | 20.4 | 22.9 |
| ministral-3-14b | hardh_015 | 3 | 31.2 | 33.7 |
| ministral-3-14b | hardh_016 | 2 | 13.8 | 13.8 |
| ministral-3-14b | hardh_017 | 2 | 17.7 | 17.7 |
| ministral-3-14b | hardh_018 | 2 | 8.1 | 8.2 |
| ministral-3-14b | hardh_019 | 2 | 23.6 | 23.7 |
| ministral-3-14b | hardh_020 | 2 | 14.9 | 14.9 |
| ministral-3-14b | hardh_021 | 5 | 49.7 | 52.4 |
| ministral-3-14b | hardh_022 | 2 | 10.4 | 10.4 |
| ministral-3-14b | hardh_023 | 8 | 49.3 | 57.9 |
| ministral-3-14b | hardh_024 | 2 | 15.0 | 15.0 |
| ministral-3-14b | hardh_025 | 2 | 10.9 | 10.9 |
| ministral-3-14b | hardh_026 | 4 | 44.2 | 49.7 |
| ministral-3-14b | hardh_027 | 8 | 83.7 | 95.4 |
| ministral-3-14b | hardh_028 | 10 | 80.9 | 98.4 |
| ministral-3-14b | hardh_029 | 2 | 15.4 | 15.6 |
| ministral-3-14b | hardh_030 | 8 | 81.7 | 93.8 |
| qwen3.6-36b | hardh_001 | 7 | 61.0 | 61.1 |
| qwen3.6-36b | hardh_002 | 2 | 54.2 | 62.4 |
| qwen3.6-36b | hardh_003 | 10 | 39.0 | 39.2 |
| qwen3.6-36b | hardh_004 | 10 | 82.6 | 83.2 |
| qwen3.6-36b | hardh_005 | 1 | 28.2 | 32.7 |
| qwen3.6-36b | hardh_006 | 2 | 41.4 | 48.2 |
| qwen3.6-36b | hardh_007 | 10 | 73.9 | 74.0 |
| qwen3.6-36b | hardh_008 | 5 | 170.5 | 175.2 |
| qwen3.6-36b | hardh_009 | 1 | 40.0 | 44.0 |
| qwen3.6-36b | hardh_010 | 1 | 36.5 | 39.3 |
| qwen3.6-36b | hardh_011 | 1 | 46.9 | 49.5 |
| qwen3.6-36b | hardh_012 | 2 | 11.8 | 11.8 |
| qwen3.6-36b | hardh_013 | 10 | 36.5 | 36.8 |
| qwen3.6-36b | hardh_014 | 2 | 58.4 | 63.2 |
| qwen3.6-36b | hardh_015 | 2 | 44.9 | 49.8 |
| qwen3.6-36b | hardh_016 | 10 | 41.8 | 42.1 |
| qwen3.6-36b | hardh_017 | 10 | 52.2 | 52.6 |
| qwen3.6-36b | hardh_018 | 10 | 57.7 | 58.2 |
| qwen3.6-36b | hardh_019 | 10 | 50.9 | 51.2 |
| qwen3.6-36b | hardh_020 | 1 | 42.2 | 45.0 |
| qwen3.6-36b | hardh_021 | 2 | 58.4 | 63.9 |
| qwen3.6-36b | hardh_022 | 10 | 57.0 | 57.2 |
| qwen3.6-36b | hardh_023 | 3 | 128.0 | 136.4 |
| qwen3.6-36b | hardh_024 | 1 | 27.2 | 29.6 |
| qwen3.6-36b | hardh_025 | 10 | 26.4 | 26.8 |
| qwen3.6-36b | hardh_026 | 10 | 25.4 | 25.7 |
| qwen3.6-36b | hardh_027 | 1 | 28.9 | 34.1 |
| qwen3.6-36b | hardh_028 | 2 | 73.5 | 73.6 |
| qwen3.6-36b | hardh_029 | 1 | 36.0 | 39.8 |
| qwen3.6-36b | hardh_030 | 10 | 49.3 | 49.5 |
