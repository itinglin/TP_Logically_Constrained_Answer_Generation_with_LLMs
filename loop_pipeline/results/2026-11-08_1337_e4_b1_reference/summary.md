# Experiment 2026-11-08_1337_e4_b1_reference

- **started**: 2026-11-08T13:37:23+01:00
- **wall-clock seconds**: 683.9
- **finished**: 2026-11-08T15:59:05+01:00
- **max_rounds**: 1
- **temperature**: 0.7
- **precheck**: False
- **case_ids**: ['hardh_001', 'hardh_002', 'hardh_003', 'hardh_004', 'hardh_005', 'hardh_006', 'hardh_007', 'hardh_008', 'hardh_009', 'hardh_010', 'hardh_011', 'hardh_012', 'hardh_013', 'hardh_014', 'hardh_015', 'hardh_016', 'hardh_017', 'hardh_018', 'hardh_019', 'hardh_020', 'hardh_021', 'hardh_022', 'hardh_023', 'hardh_024', 'hardh_025', 'hardh_026', 'hardh_027', 'hardh_028', 'hardh_029', 'hardh_030']

## 1. Outcome per case (rN = rounds used)

| model | hardh_001 (unsolv) | hardh_002 (solv) | hardh_003 (unsolv) | hardh_004 (unsolv) | hardh_005 (solv) | hardh_006 (solv) | hardh_007 (unsolv) | hardh_008 (solv) | hardh_009 (solv) | hardh_010 (solv) | hardh_011 (solv) | hardh_012 (unsolv) | hardh_013 (unsolv) | hardh_014 (solv) | hardh_015 (solv) | hardh_016 (unsolv) | hardh_017 (unsolv) | hardh_018 (unsolv) | hardh_019 (unsolv) | hardh_020 (solv) | hardh_021 (solv) | hardh_022 (unsolv) | hardh_023 (solv) | hardh_024 (solv) | hardh_025 (unsolv) | hardh_026 (unsolv) | hardh_027 (solv) | hardh_028 (unsolv) | hardh_029 (solv) | hardh_030 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | UNSOLVABLE ok (r1) | solved (r1) | failed (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE wrong (r1) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | failed (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | failed (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) | solved (r1) | UNSOLVABLE ok (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | 13/15 | 2 | 13 | 1.0 | 13/15 | 1 | 28/30 | 353752 | 14531 | 2858 | 3003 | 100.1 | 100.1 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.5-122b-thinking | 27/30 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.5-122b-thinking | hardh_001 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_002 | 0 | - |
| qwen3.5-122b-thinking | hardh_003 | 1 | Turtle syntax x1 |
| qwen3.5-122b-thinking | hardh_004 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_005 | 0 | - |
| qwen3.5-122b-thinking | hardh_006 | 0 | - |
| qwen3.5-122b-thinking | hardh_007 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_008 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_009 | 0 | - |
| qwen3.5-122b-thinking | hardh_010 | 0 | - |
| qwen3.5-122b-thinking | hardh_011 | 0 | - |
| qwen3.5-122b-thinking | hardh_012 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_013 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_014 | 8 | Topic Hierarchy Consistency x6, Book Consistency x1, Shelf Consistency x1 |
| qwen3.5-122b-thinking | hardh_015 | 0 | - |
| qwen3.5-122b-thinking | hardh_016 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_017 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_018 | 1 | Turtle syntax x1 |
| qwen3.5-122b-thinking | hardh_019 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_020 | 0 | - |
| qwen3.5-122b-thinking | hardh_021 | 0 | - |
| qwen3.5-122b-thinking | hardh_022 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_023 | 0 | - |
| qwen3.5-122b-thinking | hardh_024 | 0 | - |
| qwen3.5-122b-thinking | hardh_025 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_026 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_027 | 0 | - |
| qwen3.5-122b-thinking | hardh_028 | UNSOLVABLE | - |
| qwen3.5-122b-thinking | hardh_029 | 0 | - |
| qwen3.5-122b-thinking | hardh_030 | UNSOLVABLE | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.5-122b-thinking | hardh_001 | 1 | 1 | UNSOLVABLE | - | - | 2734 | 6918 | 58.4 |
| qwen3.5-122b-thinking | hardh_002 | 1 | 1 | 0 | - | - | 2746 | 12877 | 109.0 |
| qwen3.5-122b-thinking | hardh_003 | 1 | 0 | 1 | - | - | 2728 | 6749 | 56.9 |
| qwen3.5-122b-thinking | hardh_004 | 1 | 1 | UNSOLVABLE | - | - | 2744 | 14185 | 120.3 |
| qwen3.5-122b-thinking | hardh_005 | 1 | 1 | 0 | - | - | 2717 | 11206 | 94.9 |
| qwen3.5-122b-thinking | hardh_006 | 1 | 1 | 0 | - | - | 2715 | 12104 | 102.4 |
| qwen3.5-122b-thinking | hardh_007 | 1 | 1 | UNSOLVABLE | - | - | 2748 | 10069 | 85.1 |
| qwen3.5-122b-thinking | hardh_008 | 1 | 1 | UNSOLVABLE | - | - | 2757 | 19610 | 167.7 |
| qwen3.5-122b-thinking | hardh_009 | 1 | 1 | 0 | - | - | 2723 | 10512 | 88.9 |
| qwen3.5-122b-thinking | hardh_010 | 1 | 1 | 0 | - | - | 2771 | 12099 | 102.5 |
| qwen3.5-122b-thinking | hardh_011 | 1 | 1 | 0 | - | - | 2734 | 12127 | 102.7 |
| qwen3.5-122b-thinking | hardh_012 | 1 | 1 | UNSOLVABLE | - | - | 2753 | 7596 | 64.3 |
| qwen3.5-122b-thinking | hardh_013 | 1 | 1 | UNSOLVABLE | - | - | 2740 | 6157 | 52.0 |
| qwen3.5-122b-thinking | hardh_014 | 1 | 1 | 8 | - | - | 2724 | 32768 | 282.4 |
| qwen3.5-122b-thinking | hardh_015 | 1 | 1 | 0 | - | - | 2726 | 9502 | 80.3 |
| qwen3.5-122b-thinking | hardh_016 | 1 | 1 | UNSOLVABLE | - | - | 2698 | 7086 | 59.9 |
| qwen3.5-122b-thinking | hardh_017 | 1 | 1 | UNSOLVABLE | - | - | 2762 | 8615 | 72.8 |
| qwen3.5-122b-thinking | hardh_018 | 1 | 0 | 1 | - | - | 2707 | 9350 | 79.1 |
| qwen3.5-122b-thinking | hardh_019 | 1 | 1 | UNSOLVABLE | - | - | 2760 | 9806 | 82.9 |
| qwen3.5-122b-thinking | hardh_020 | 1 | 1 | 0 | - | - | 2755 | 11995 | 101.6 |
| qwen3.5-122b-thinking | hardh_021 | 1 | 1 | 0 | - | - | 2747 | 14666 | 124.8 |
| qwen3.5-122b-thinking | hardh_022 | 1 | 1 | UNSOLVABLE | - | - | 2746 | 8389 | 70.8 |
| qwen3.5-122b-thinking | hardh_023 | 1 | 1 | 0 | - | - | 2771 | 18680 | 159.1 |
| qwen3.5-122b-thinking | hardh_024 | 1 | 1 | 0 | - | - | 2709 | 10752 | 90.9 |
| qwen3.5-122b-thinking | hardh_025 | 1 | 1 | UNSOLVABLE | - | - | 2749 | 8149 | 68.9 |
| qwen3.5-122b-thinking | hardh_026 | 1 | 1 | UNSOLVABLE | - | - | 2727 | 8184 | 69.1 |
| qwen3.5-122b-thinking | hardh_027 | 1 | 1 | 0 | - | - | 2757 | 9724 | 82.3 |
| qwen3.5-122b-thinking | hardh_028 | 1 | 1 | UNSOLVABLE | - | - | 2721 | 22019 | 188.2 |
| qwen3.5-122b-thinking | hardh_029 | 1 | 1 | 0 | - | - | 2742 | 11143 | 94.3 |
| qwen3.5-122b-thinking | hardh_030 | 1 | 1 | UNSOLVABLE | - | - | 2755 | 10715 | 90.6 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.5-122b-thinking | hardh_001 | 1 | 58.4 | 58.7 |
| qwen3.5-122b-thinking | hardh_002 | 1 | 109.0 | 113.3 |
| qwen3.5-122b-thinking | hardh_003 | 1 | 56.9 | 57.0 |
| qwen3.5-122b-thinking | hardh_004 | 1 | 120.3 | 120.3 |
| qwen3.5-122b-thinking | hardh_005 | 1 | 94.9 | 98.1 |
| qwen3.5-122b-thinking | hardh_006 | 1 | 102.4 | 105.9 |
| qwen3.5-122b-thinking | hardh_007 | 1 | 85.1 | 85.1 |
| qwen3.5-122b-thinking | hardh_008 | 1 | 167.7 | 167.8 |
| qwen3.5-122b-thinking | hardh_009 | 1 | 88.9 | 93.0 |
| qwen3.5-122b-thinking | hardh_010 | 1 | 102.5 | 105.3 |
| qwen3.5-122b-thinking | hardh_011 | 1 | 102.7 | 105.2 |
| qwen3.5-122b-thinking | hardh_012 | 1 | 64.3 | 64.3 |
| qwen3.5-122b-thinking | hardh_013 | 1 | 52.0 | 52.0 |
| qwen3.5-122b-thinking | hardh_014 | 1 | 282.4 | 284.6 |
| qwen3.5-122b-thinking | hardh_015 | 1 | 80.3 | 82.6 |
| qwen3.5-122b-thinking | hardh_016 | 1 | 59.9 | 59.9 |
| qwen3.5-122b-thinking | hardh_017 | 1 | 72.8 | 72.8 |
| qwen3.5-122b-thinking | hardh_018 | 1 | 79.1 | 79.1 |
| qwen3.5-122b-thinking | hardh_019 | 1 | 82.9 | 82.9 |
| qwen3.5-122b-thinking | hardh_020 | 1 | 101.6 | 104.2 |
| qwen3.5-122b-thinking | hardh_021 | 1 | 124.8 | 127.6 |
| qwen3.5-122b-thinking | hardh_022 | 1 | 70.8 | 70.8 |
| qwen3.5-122b-thinking | hardh_023 | 1 | 159.1 | 161.9 |
| qwen3.5-122b-thinking | hardh_024 | 1 | 90.9 | 93.3 |
| qwen3.5-122b-thinking | hardh_025 | 1 | 68.9 | 68.9 |
| qwen3.5-122b-thinking | hardh_026 | 1 | 69.1 | 69.1 |
| qwen3.5-122b-thinking | hardh_027 | 1 | 82.3 | 85.0 |
| qwen3.5-122b-thinking | hardh_028 | 1 | 188.2 | 188.2 |
| qwen3.5-122b-thinking | hardh_029 | 1 | 94.3 | 98.4 |
| qwen3.5-122b-thinking | hardh_030 | 1 | 90.6 | 90.6 |
