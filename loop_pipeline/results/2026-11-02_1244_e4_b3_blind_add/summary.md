# Experiment 2026-11-02_1244_e4_b3_blind_add

- **started**: 2026-11-02T12:44:14+01:00
- **wall-clock seconds**: 2375.3
- **finished**: 2026-11-02T13:23:49+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: blind
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r6) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r1) | failed (r10) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| qwen3.6-36b | failed (r10) | solved (r10) | solved (r10) | failed (r10) | failed (r10) | failed (r7) | failed (r10) | UNSOLVABLE ok (r1) | failed (r10) | failed (r4) | failed (r10) | failed (r7) |
| qwen3.8-flash-next | UNSOLVABLE ok (r1) | solved (r4) | solved (r10) | UNSOLVABLE ok (r1) | solved (r10) | solved (r6) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) | solved (r5) | solved (r8) | UNSOLVABLE ok (r1) | UNSOLVABLE ok (r1) |
| gemma4-12b | UNSOLVABLE ok (r3) | solved (r8) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r3) | UNSOLVABLE wrong (r3) | UNSOLVABLE ok (r3) | UNSOLVABLE ok (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | 0/6 | 6 | 0 | - | 6/6 | 5 | 38/38 | 16771 | 3971 | 104 | 94 | 7.9 | 2.5 |
| qwen3.6-36b | 2/6 | 4 | 0 | 10.0 | 1/6 | 0 | 78/99 | 75594 | 6014 | 576 | 551 | 45.9 | 5.6 |
| qwen3.8-flash-next | 6/6 | 0 | 0 | 7.2 | 6/6 | 0 | 44/49 | 124941 | 5825 | 555 | 546 | 45.5 | 11.2 |
| gemma4-12b | 1/6 | 5 | 0 | 8.0 | 6/6 | 5 | 29/35 | 21740 | 3921 | 229 | 224 | 18.6 | 6.4 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| ministral-3-14b | easy_005 | 1 -> UNSOLVABLE (-1/+0) | Rule 4 x1 |
| ministral-3-14b | easy_009 | 1 -> UNSOLVABLE (-1/+0) | Rule 4 x1 |
| ministral-3-14b | easy_010 | 1 -> UNSOLVABLE (-1/+0) | Rule 4 x1 |
| ministral-3-14b | easy_020 | 8 -> UNSOLVABLE (-1/+0) | Rule 3 x8 |
| ministral-3-14b | medium_009 | 11 -> 12 (-1/+2) -> 15 (-2/+4) -> 20 (-1/+2) -> 18 (-4/+4) -> UNSOLVABLE (-12/+0) | Given facts x48, Rule 3 x25, Rule 4 x3 |
| ministral-3-14b | medium_010 | 10 -> 9 (-0/+0) -> UNSOLVABLE (-9/+0) | Given facts x15, Rule 4 x4 |
| ministral-3-14b | medium_016 | 11 -> 9 (-2/+2) -> UNSOLVABLE (-9/+0) | Given facts x10, Rule 7 x4, Rule 3 x3 |
| ministral-3-14b | medium_020 | UNSOLVABLE | - |
| ministral-3-14b | hard_016 | 6 -> 9 (-1/+2) -> 6 (-1/+0) -> 10 (-0/+4) -> 7 (-4/+1) -> 7 (-2/+2) -> 7 (-1/+1) -> 6 (-2/+1) -> 7 (-1/+2) -> 9 (-0/+2) | Given facts x58, Rule 3 x7, Rule 4 x5 |
| ministral-3-14b | hard_018 | 24 -> 26 (-1/+3) -> UNSOLVABLE (-19/+0) | Given facts x32, Rule 7 x8, Rule 9 x4 |
| ministral-3-14b | hard_019 | 10 -> UNSOLVABLE (-7/+0) | Rule 3 x5, Rule 4 x2, Given facts x1 |
| ministral-3-14b | hard_020 | 43 -> UNSOLVABLE (-21/+0) | Given facts x16, Rule 3 x13, Rule 7 x8 |
| qwen3.6-36b | easy_005 | 2 -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 4 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) -> 2 (-0/+0) | Rule 3 x22 |
| qwen3.6-36b | easy_009 | 1 -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Rule 4 x1 |
| qwen3.6-36b | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | easy_020 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) | Rule 3 x80 |
| qwen3.6-36b | medium_009 | 10 -> 4 (-1/+0) -> 8 (-0/+0) -> 4 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 4 (-0/+0) -> 4 (-0/+0) | Rule 3 x56, Given facts x10 |
| qwen3.6-36b | medium_010 | 10 -> 9 (-2/+1) -> 9 (-0/+0) -> 9 (-0/+0) -> 9 (-0/+0) -> 9 (-0/+0) -> 9 (-0/+0) | Given facts x62, Rule 4 x2 |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | UNSOLVABLE | - |
| qwen3.6-36b | hard_016 | 9 -> 10 (-1/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) -> 10 (-0/+0) | Rule 3 x79, Given facts x10, Rule 4 x10 |
| qwen3.6-36b | hard_018 | 6 -> 1 (-5/+1) -> 1 (-0/+0) -> 1 (-0/+0) | Given facts x4, Rule 3 x3, Rule 4 x1 |
| qwen3.6-36b | hard_019 | 8 -> 5 (-1/+0) -> 5 (-0/+0) -> 1 (-2/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 3 x14, Turtle syntax x7, Rule 9 x3 |
| qwen3.6-36b | hard_020 | 4 -> 4 (-0/+0) -> 4 (-0/+0) -> 1 (-4/+1) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Rule 9 x9, Turtle syntax x4, Rule 3 x3 |
| qwen3.8-flash-next | easy_005 | UNSOLVABLE | - |
| qwen3.8-flash-next | easy_009 | 1 -> 1 (-1/+1) -> 1 (-1/+1) -> 0 (-1/+0) | Turtle syntax x2, Given facts x1 |
| qwen3.8-flash-next | easy_010 | 0 -> 0 (-0/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Given facts x1 |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_009 | 0 -> 0 (-0/+0) -> 1 (-0/+1) -> 1 (-0/+0) -> 0 (-1/+0) -> 0 (-0/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Given facts x2, Turtle syntax x1 |
| qwen3.8-flash-next | medium_010 | 0 -> 1 (-0/+1) -> 1 (-0/+0) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) | Given facts x3 |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_016 | 1 -> 1 (-1/+1) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) | Turtle syntax x2, Given facts x1 |
| qwen3.8-flash-next | hard_018 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) -> 1 (-0/+1) -> 0 (-1/+0) | Given facts x5 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE | - |
| gemma4-12b | easy_005 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | easy_009 | 2 -> 1 (-2/+1) -> 1 (-0/+0) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Rule 3 x2, Turtle syntax x2 |
| gemma4-12b | easy_010 | 2 -> 1 (-1/+1) -> UNSOLVABLE (-1/+0) | Rule 3 x2, Turtle syntax x1 |
| gemma4-12b | easy_020 | 10 -> UNSOLVABLE (-3/+0) | Rule 3 x10 |
| gemma4-12b | medium_009 | 5 -> UNSOLVABLE (-3/+0) | Rule 3 x3, Given facts x1, Rule 4 x1 |
| gemma4-12b | medium_010 | 3 -> UNSOLVABLE (-3/+0) | Rule 4 x2, Given facts x1 |
| gemma4-12b | medium_016 | 1 -> UNSOLVABLE (-1/+0) | Turtle syntax x1 |
| gemma4-12b | medium_020 | 12 -> UNSOLVABLE (-6/+0) | Rule 3 x7, Rule 7 x5 |
| gemma4-12b | hard_016 | 5 -> 2 (-0/+1) -> UNSOLVABLE (-2/+0) | Rule 3 x6, Rule 4 x1 |
| gemma4-12b | hard_018 | 9 -> 1 (-4/+0) -> UNSOLVABLE (-1/+0) | Rule 3 x6, Rule 7 x4 |
| gemma4-12b | hard_019 | 7 -> 1 (-5/+1) -> UNSOLVABLE (-1/+0) | Given facts x4, Rule 3 x3, Turtle syntax x1 |
| gemma4-12b | hard_020 | 20 -> UNSOLVABLE (-13/+0) | Given facts x14, Rule 3 x3, Rule 7 x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| ministral-3-14b | easy_005 | 1 | 1 | 1 | - | - | 1994 | 221 | 1.2 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | Rule 4 @ S2 | none | 2229 | 59 | 0.3 |
| ministral-3-14b | easy_009 | 1 | 1 | 1 | - | - | 2002 | 236 | 1.3 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | Rule 4 @ S3 | none | 2252 | 57 | 0.4 |
| ministral-3-14b | easy_010 | 1 | 1 | 1 | - | - | 2009 | 252 | 1.4 |
| ministral-3-14b | easy_010 | 2 | 1 | UNSOLVABLE | Rule 4 @ S4 | none | 2275 | 88 | 0.5 |
| ministral-3-14b | easy_020 | 1 | 1 | 8 | - | - | 2015 | 221 | 1.2 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S3 | none | 2250 | 45 | 0.3 |
| ministral-3-14b | medium_009 | 1 | 1 | 11 | - | - | 2368 | 507 | 2.8 |
| ministral-3-14b | medium_009 | 2 | 1 | 12 | Given facts @ B3 | Given facts @ S2, Given facts @ S3 | 2889 | 514 | 2.9 |
| ministral-3-14b | medium_009 | 3 | 1 | 15 | Rule 3 @ S2, Rule 3 @ S3 | Given facts @ S4, Rule 3 @ S1, Rule 3 @ S4, Rule 4 @ S1 | 3417 | 656 | 3.7 |
| ministral-3-14b | medium_009 | 4 | 1 | 20 | Rule 3 @ S4 | Given facts @ S1, Rule 3 @ S2 | 4087 | 645 | 3.6 |
| ministral-3-14b | medium_009 | 5 | 1 | 18 | Given facts @ S1, Given facts @ S2, Rule 3 @ S1, Rule 4 @ S1 | Given facts @ B1, Given facts @ B3, Rule 3 @ S4, Rule 4 @ S2 | 4746 | 717 | 4.0 |
| ministral-3-14b | medium_009 | 6 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+8 more) | none | 5477 | 213 | 1.2 |
| ministral-3-14b | medium_010 | 1 | 1 | 10 | - | - | 2342 | 419 | 2.3 |
| ministral-3-14b | medium_010 | 2 | 1 | 9 | none | none | 2775 | 426 | 2.4 |
| ministral-3-14b | medium_010 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | none | 3215 | 55 | 0.3 |
| ministral-3-14b | medium_016 | 1 | 1 | 11 | - | - | 2387 | 468 | 2.6 |
| ministral-3-14b | medium_016 | 2 | 1 | 9 | Rule 3 @ S2, Rule 7 @ S2 | Rule 3 @ S4, Rule 4 @ S3 | 2869 | 468 | 2.6 |
| ministral-3-14b | medium_016 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B2, Given facts @ B3, Given facts @ B4 (+5 more) | none | 3351 | 266 | 1.5 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2369 | 377 | 2.1 |
| ministral-3-14b | hard_016 | 1 | 1 | 6 | - | - | 2502 | 519 | 2.9 |
| ministral-3-14b | hard_016 | 2 | 1 | 9 | Rule 4 @ S4 | Rule 3 @ S1, Rule 3 @ S3 | 3035 | 636 | 3.5 |
| ministral-3-14b | hard_016 | 3 | 1 | 6 | Rule 3 @ S1 | none | 3685 | 525 | 2.9 |
| ministral-3-14b | hard_016 | 4 | 1 | 10 | none | Rule 4 @ S4, Rule 9 @ Genetics, Rule 9 @ MolecularBiology, Rule 9 @ OrganicChemistry | 4224 | 470 | 2.6 |
| ministral-3-14b | hard_016 | 5 | 1 | 7 | Rule 3 @ S3, Rule 9 @ Genetics, Rule 9 @ MolecularBiology, Rule 9 @ OrganicChemistry | Rule 3 @ S2 | 4708 | 698 | 3.9 |
| ministral-3-14b | hard_016 | 6 | 1 | 7 | Rule 3 @ S2, Rule 4 @ S4 | Given facts @ S2, Given facts @ S3 | 5420 | 804 | 4.5 |
| ministral-3-14b | hard_016 | 7 | 1 | 7 | Given facts @ S2 | Rule 6 @ B8 | 6238 | 792 | 4.5 |
| ministral-3-14b | hard_016 | 8 | 1 | 6 | Given facts @ S3, Rule 6 @ B8 | Rule 4 @ S4 | 7044 | 846 | 4.8 |
| ministral-3-14b | hard_016 | 9 | 1 | 7 | Rule 4 @ S4 | Given facts @ S2, Given facts @ S3 | 7904 | 842 | 4.8 |
| ministral-3-14b | hard_016 | 10 | 1 | 9 | none | Given facts @ S4, Rule 4 @ S4 | 8760 | 796 | 4.6 |
| ministral-3-14b | hard_018 | 1 | 1 | 24 | - | - | 2566 | 722 | 4.0 |
| ministral-3-14b | hard_018 | 2 | 1 | 26 | Rule 7 @ S4 | Rule 6 @ B8, Rule 7 @ Series1, Rule 7 @ Series2 | 3302 | 720 | 4.0 |
| ministral-3-14b | hard_018 | 3 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B11, Given facts @ B12, Given facts @ B13 (+15 more) | none | 4036 | 44 | 0.3 |
| ministral-3-14b | hard_019 | 1 | 1 | 10 | - | - | 2516 | 568 | 3.2 |
| ministral-3-14b | hard_019 | 2 | 1 | UNSOLVABLE | Given facts @ S6, Rule 3 @ S2, Rule 3 @ S6, Rule 4 @ S2 (+3 more) | none | 3098 | 112 | 0.7 |
| ministral-3-14b | hard_020 | 1 | 1 | 43 | - | - | 2556 | 662 | 3.7 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE | Given facts @ B1, Given facts @ B10, Given facts @ B11, Given facts @ B12 (+17 more) | none | 3232 | 105 | 0.6 |
| qwen3.6-36b | easy_005 | 1 | 1 | 2 | - | - | 2048 | 231 | 1.3 |
| qwen3.6-36b | easy_005 | 2 | 1 | 2 | none | none | 2299 | 230 | 1.2 |
| qwen3.6-36b | easy_005 | 3 | 1 | 2 | none | none | 2550 | 230 | 1.2 |
| qwen3.6-36b | easy_005 | 4 | 1 | 2 | none | none | 2801 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 5 | 1 | 2 | none | none | 3052 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 6 | 1 | 4 | none | none | 3303 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 7 | 1 | 2 | none | none | 3554 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 8 | 1 | 2 | none | none | 3805 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 9 | 1 | 2 | none | none | 4056 | 230 | 1.3 |
| qwen3.6-36b | easy_005 | 10 | 1 | 2 | none | none | 4307 | 230 | 1.3 |
| qwen3.6-36b | easy_009 | 1 | 1 | 1 | - | - | 2056 | 250 | 1.4 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | Rule 4 @ S3 | none | 2327 | 706 | 3.7 |
| qwen3.6-36b | easy_009 | 3 | 1 | 0 | none | none | 3054 | 503 | 2.7 |
| qwen3.6-36b | easy_009 | 4 | 1 | 0 | none | none | 3578 | 557 | 3.0 |
| qwen3.6-36b | easy_009 | 5 | 1 | 0 | none | none | 4156 | 460 | 2.5 |
| qwen3.6-36b | easy_009 | 6 | 1 | 0 | none | none | 4637 | 485 | 2.6 |
| qwen3.6-36b | easy_009 | 7 | 1 | 0 | none | none | 5143 | 312 | 1.7 |
| qwen3.6-36b | easy_009 | 8 | 1 | 0 | none | none | 5476 | 307 | 1.7 |
| qwen3.6-36b | easy_009 | 9 | 1 | 0 | none | none | 5804 | 485 | 2.6 |
| qwen3.6-36b | easy_009 | 10 | 1 | 0 | none | none | 6310 | 307 | 1.7 |
| qwen3.6-36b | easy_010 | 1 | 1 | 0 | - | - | 2063 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 2 | 1 | 0 | none | none | 2359 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 3 | 1 | 0 | none | none | 2655 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 4 | 1 | 0 | none | none | 2951 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 5 | 1 | 0 | none | none | 3247 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 6 | 1 | 0 | none | none | 3543 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 7 | 1 | 0 | none | none | 3839 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 8 | 1 | 0 | none | none | 4135 | 275 | 1.5 |
| qwen3.6-36b | easy_010 | 9 | 1 | 0 | none | none | 4431 | 275 | 1.6 |
| qwen3.6-36b | easy_010 | 10 | 1 | 0 | none | none | 4727 | 275 | 1.5 |
| qwen3.6-36b | easy_020 | 1 | 1 | 8 | - | - | 2069 | 304 | 2.6 |
| qwen3.6-36b | easy_020 | 2 | 1 | 8 | none | none | 2394 | 304 | 2.5 |
| qwen3.6-36b | easy_020 | 3 | 1 | 8 | none | none | 2719 | 304 | 2.5 |
| qwen3.6-36b | easy_020 | 4 | 1 | 8 | none | none | 3044 | 304 | 2.5 |
| qwen3.6-36b | easy_020 | 5 | 1 | 8 | none | none | 3369 | 304 | 2.5 |
| qwen3.6-36b | easy_020 | 6 | 1 | 8 | none | none | 3694 | 304 | 2.5 |
| qwen3.6-36b | easy_020 | 7 | 1 | 8 | none | none | 4019 | 304 | 2.5 |
| qwen3.6-36b | easy_020 | 8 | 1 | 8 | none | none | 4344 | 304 | 2.6 |
| qwen3.6-36b | easy_020 | 9 | 1 | 8 | none | none | 4669 | 304 | 2.4 |
| qwen3.6-36b | easy_020 | 10 | 1 | 8 | none | none | 4994 | 304 | 2.5 |
| qwen3.6-36b | medium_009 | 1 | 1 | 10 | - | - | 2447 | 551 | 4.4 |
| qwen3.6-36b | medium_009 | 2 | 1 | 4 | Rule 3 @ S1 | none | 3019 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 3 | 1 | 8 | none | none | 3591 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 4 | 1 | 4 | none | none | 4163 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 5 | 1 | 8 | none | none | 4735 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 6 | 1 | 8 | none | none | 5307 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 7 | 1 | 8 | none | none | 5879 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 8 | 1 | 8 | none | none | 6451 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 9 | 1 | 4 | none | none | 7023 | 551 | 4.5 |
| qwen3.6-36b | medium_009 | 10 | 1 | 4 | none | none | 7595 | 551 | 4.5 |
| qwen3.6-36b | medium_010 | 1 | 1 | 10 | - | - | 2422 | 450 | 3.7 |
| qwen3.6-36b | medium_010 | 2 | 1 | 9 | Rule 4 @ S1, Rule 4 @ S3 | Given facts @ S4 | 2893 | 5257 | 43.0 |
| qwen3.6-36b | medium_010 | 3 | 1 | 9 | none | none | 8171 | 1255 | 10.6 |
| qwen3.6-36b | medium_010 | 4 | 1 | 9 | none | none | 9447 | 1483 | 12.5 |
| qwen3.6-36b | medium_010 | 5 | 1 | 9 | none | none | 10951 | 1026 | 8.7 |
| qwen3.6-36b | medium_010 | 6 | 1 | 9 | none | none | 11998 | 1141 | 9.6 |
| qwen3.6-36b | medium_010 | 7 | 1 | 9 | none | none | 13160 | 500 | 4.4 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2466 | 6 | 0.1 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 2493 | 777 | 6.7 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 3291 | 429 | 3.8 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 3741 | 239 | 2.2 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 4001 | 321 | 2.9 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 4343 | 312 | 2.9 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 4676 | 616 | 5.3 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 5313 | 262 | 2.4 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 5596 | 524 | 4.7 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 6141 | 274 | 2.5 |
| qwen3.6-36b | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2449 | 264 | 2.3 |
| qwen3.6-36b | hard_016 | 1 | 1 | 9 | - | - | 2582 | 662 | 5.8 |
| qwen3.6-36b | hard_016 | 2 | 1 | 10 | Rule 3 @ S3 | none | 3265 | 662 | 5.9 |
| qwen3.6-36b | hard_016 | 3 | 1 | 10 | none | none | 3948 | 662 | 5.9 |
| qwen3.6-36b | hard_016 | 4 | 1 | 10 | none | none | 4631 | 662 | 5.9 |
| qwen3.6-36b | hard_016 | 5 | 1 | 10 | none | none | 5314 | 662 | 5.9 |
| qwen3.6-36b | hard_016 | 6 | 1 | 10 | none | none | 5997 | 662 | 6.0 |
| qwen3.6-36b | hard_016 | 7 | 1 | 10 | none | none | 6680 | 662 | 6.0 |
| qwen3.6-36b | hard_016 | 8 | 1 | 10 | none | none | 7363 | 662 | 5.9 |
| qwen3.6-36b | hard_016 | 9 | 1 | 10 | none | none | 8046 | 662 | 6.0 |
| qwen3.6-36b | hard_016 | 10 | 1 | 10 | none | none | 8729 | 662 | 6.0 |
| qwen3.6-36b | hard_018 | 1 | 1 | 6 | - | - | 2645 | 833 | 7.5 |
| qwen3.6-36b | hard_018 | 2 | 1 | 1 | Given facts @ B2, Rule 3 @ S3, Rule 3 @ S6, Rule 4 @ S1 (+1 more) | Given facts @ B5 | 3499 | 8090 | 72.8 |
| qwen3.6-36b | hard_018 | 3 | 1 | 1 | none | none | 11610 | 1779 | 16.6 |
| qwen3.6-36b | hard_018 | 4 | 1 | 1 | none | none | 13410 | 2608 | 24.1 |
| qwen3.6-36b | hard_019 | 1 | 1 | 8 | - | - | 2594 | 841 | 4.4 |
| qwen3.6-36b | hard_019 | 2 | 1 | 5 | Rule 4 @ S1 | none | 3456 | 834 | 4.4 |
| qwen3.6-36b | hard_019 | 3 | 1 | 5 | none | none | 4311 | 834 | 4.5 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | Rule 3 @ S1, Rule 9 @ Optics | Turtle syntax @ - | 5166 | 1531 | 8.1 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 6718 | 807 | 4.3 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 7546 | 807 | 4.3 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 8374 | 807 | 4.4 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 9202 | 807 | 4.4 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 10030 | 807 | 4.4 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 10858 | 807 | 4.4 |
| qwen3.6-36b | hard_020 | 1 | 1 | 4 | - | - | 2635 | 3051 | 15.9 |
| qwen3.6-36b | hard_020 | 2 | 1 | 4 | none | none | 5707 | 1825 | 9.7 |
| qwen3.6-36b | hard_020 | 3 | 1 | 4 | none | none | 7553 | 1825 | 9.8 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | Rule 3 @ S1, Rule 9 @ InorganicChemistry, Rule 9 @ Mechanics, Rule 9 @ MolecularBiology | Turtle syntax @ - | 9399 | 2937 | 15.7 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 12357 | 1345 | 7.3 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 13723 | 1345 | 7.4 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 15089 | 1345 | 7.3 |
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE | - | - | 2084 | 1540 | 7.4 |
| qwen3.8-flash-next | easy_009 | 1 | 0 | 1 | - | - | 2092 | 1382 | 5.6 |
| qwen3.8-flash-next | easy_009 | 2 | 1 | 1 | Turtle syntax @ - | Given facts @ - | 2399 | 4096 | 20.1 |
| qwen3.8-flash-next | easy_009 | 3 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2436 | 2606 | 11.8 |
| qwen3.8-flash-next | easy_009 | 4 | 1 | 0 | Turtle syntax @ - | none | 2743 | 1594 | 7.5 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2099 | 1442 | 6.0 |
| qwen3.8-flash-next | easy_010 | 2 | 1 | 0 | none | none | 2393 | 1357 | 6.2 |
| qwen3.8-flash-next | easy_010 | 3 | 1 | 1 | none | Given facts @ - | 2687 | 4096 | 19.9 |
| qwen3.8-flash-next | easy_010 | 4 | 1 | 0 | Given facts @ - | none | 2724 | 912 | 4.2 |
| qwen3.8-flash-next | easy_010 | 5 | 1 | 0 | none | none | 3018 | 1049 | 4.8 |
| qwen3.8-flash-next | easy_010 | 6 | 1 | 0 | none | none | 3312 | 719 | 2.6 |
| qwen3.8-flash-next | easy_010 | 7 | 1 | 0 | none | none | 3606 | 803 | 2.9 |
| qwen3.8-flash-next | easy_010 | 8 | 1 | 0 | none | none | 3900 | 636 | 2.2 |
| qwen3.8-flash-next | easy_010 | 9 | 1 | 0 | none | none | 4194 | 992 | 4.7 |
| qwen3.8-flash-next | easy_010 | 10 | 1 | 0 | none | none | 4488 | 612 | 2.2 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE | - | - | 2105 | 1406 | 6.9 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2483 | 3819 | 16.5 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 0 | none | none | 3021 | 3035 | 13.4 |
| qwen3.8-flash-next | medium_009 | 3 | 1 | 1 | none | Given facts @ - | 3559 | 4096 | 19.5 |
| qwen3.8-flash-next | medium_009 | 4 | 1 | 1 | none | none | 3596 | 4096 | 19.3 |
| qwen3.8-flash-next | medium_009 | 5 | 1 | 0 | Given facts @ - | none | 3633 | 1929 | 6.8 |
| qwen3.8-flash-next | medium_009 | 6 | 1 | 0 | none | none | 4171 | 1137 | 3.8 |
| qwen3.8-flash-next | medium_009 | 7 | 0 | 1 | none | Turtle syntax @ - | 4709 | 1646 | 6.0 |
| qwen3.8-flash-next | medium_009 | 8 | 1 | 0 | Turtle syntax @ - | none | 4895 | 1848 | 6.5 |
| qwen3.8-flash-next | medium_009 | 9 | 1 | 0 | none | none | 5433 | 1048 | 3.5 |
| qwen3.8-flash-next | medium_009 | 10 | 1 | 0 | none | none | 5971 | 1180 | 4.0 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2458 | 2648 | 11.4 |
| qwen3.8-flash-next | medium_010 | 2 | 1 | 1 | none | Given facts @ - | 2926 | 4096 | 19.8 |
| qwen3.8-flash-next | medium_010 | 3 | 1 | 1 | none | none | 2963 | 4096 | 19.0 |
| qwen3.8-flash-next | medium_010 | 4 | 1 | 0 | Given facts @ - | none | 3000 | 3827 | 17.7 |
| qwen3.8-flash-next | medium_010 | 5 | 1 | 1 | none | Given facts @ - | 3468 | 4096 | 19.3 |
| qwen3.8-flash-next | medium_010 | 6 | 1 | 0 | Given facts @ - | none | 3505 | 1232 | 4.1 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE | - | - | 2502 | 1728 | 8.2 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE | - | - | 2485 | 752 | 3.5 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 1 | - | - | 2618 | 4096 | 18.8 |
| qwen3.8-flash-next | hard_016 | 2 | 0 | 1 | Given facts @ - | Turtle syntax @ - | 2655 | 4096 | 17.4 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 0 | Turtle syntax @ - | none | 3309 | 3148 | 12.7 |
| qwen3.8-flash-next | hard_016 | 4 | 0 | 1 | none | Turtle syntax @ - | 4017 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 0 | Turtle syntax @ - | none | 4630 | 3813 | 16.5 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 1 | - | - | 2681 | 4096 | 19.4 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 1 | none | none | 2718 | 4096 | 17.7 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 1 | none | none | 2755 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 0 | Given facts @ - | none | 2792 | 3628 | 12.5 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 1 | none | Given facts @ - | 3562 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_018 | 6 | 1 | 0 | Given facts @ - | none | 3599 | 3097 | 10.7 |
| qwen3.8-flash-next | hard_018 | 7 | 1 | 1 | none | Given facts @ - | 4369 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_018 | 8 | 1 | 0 | Given facts @ - | none | 4406 | 2064 | 7.0 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE | - | - | 2630 | 1979 | 9.3 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE | - | - | 2671 | 2893 | 13.1 |
| gemma4-12b | easy_005 | 1 | 1 | 2 | - | - | 2062 | 310 | 3.1 |
| gemma4-12b | easy_005 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2393 | 647 | 6.5 |
| gemma4-12b | easy_005 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 3061 | 164 | 1.7 |
| gemma4-12b | easy_009 | 1 | 1 | 2 | - | - | 2070 | 325 | 3.3 |
| gemma4-12b | easy_009 | 2 | 0 | 1 | Rule 3 @ S2, Rule 3 @ S4 | Turtle syntax @ - | 2416 | 448 | 4.5 |
| gemma4-12b | easy_009 | 3 | 0 | 1 | none | none | 2885 | 1680 | 17.2 |
| gemma4-12b | easy_009 | 4 | 1 | 0 | Turtle syntax @ - | none | 4586 | 325 | 3.5 |
| gemma4-12b | easy_009 | 5 | 1 | 0 | none | none | 4932 | 325 | 3.6 |
| gemma4-12b | easy_009 | 6 | 1 | 0 | none | none | 5278 | 325 | 3.5 |
| gemma4-12b | easy_009 | 7 | 1 | 0 | none | none | 5624 | 325 | 3.5 |
| gemma4-12b | easy_009 | 8 | 1 | 0 | none | none | 5970 | 325 | 3.5 |
| gemma4-12b | easy_010 | 1 | 1 | 2 | - | - | 2077 | 350 | 3.5 |
| gemma4-12b | easy_010 | 2 | 0 | 1 | Rule 3 @ S3 | Turtle syntax @ - | 2448 | 431 | 4.4 |
| gemma4-12b | easy_010 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 2900 | 322 | 3.3 |
| gemma4-12b | easy_020 | 1 | 1 | 10 | - | - | 2083 | 385 | 3.9 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3 | none | 2489 | 219 | 2.2 |
| gemma4-12b | medium_009 | 1 | 1 | 5 | - | - | 2440 | 590 | 6.0 |
| gemma4-12b | medium_009 | 2 | 1 | UNSOLVABLE | Given facts @ B2, Rule 3 @ S1, Rule 4 @ S1 | none | 3051 | 1440 | 14.8 |
| gemma4-12b | medium_010 | 1 | 1 | 3 | - | - | 2415 | 516 | 5.2 |
| gemma4-12b | medium_010 | 2 | 1 | UNSOLVABLE | Given facts @ B8, Rule 4 @ S1, Rule 4 @ S4 | none | 2952 | 311 | 3.2 |
| gemma4-12b | medium_016 | 1 | 0 | 1 | - | - | 2459 | 1951 | 19.8 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4431 | 121 | 1.4 |
| gemma4-12b | medium_020 | 1 | 1 | 12 | - | - | 2442 | 601 | 6.0 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | Rule 3 @ S2, Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S3 (+2 more) | none | 3064 | 119 | 1.2 |
| gemma4-12b | hard_016 | 1 | 1 | 5 | - | - | 2561 | 798 | 8.1 |
| gemma4-12b | hard_016 | 2 | 1 | 2 | none | Rule 4 @ S4 | 3380 | 2089 | 21.6 |
| gemma4-12b | hard_016 | 3 | 1 | UNSOLVABLE | Rule 3 @ S5, Rule 4 @ S4 | none | 5490 | 118 | 1.4 |
| gemma4-12b | hard_018 | 1 | 1 | 9 | - | - | 2624 | 837 | 8.4 |
| gemma4-12b | hard_018 | 2 | 1 | 1 | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S4, Rule 7 @ Series2 | none | 3482 | 1728 | 17.9 |
| gemma4-12b | hard_018 | 3 | 1 | UNSOLVABLE | Rule 7 @ S2 | none | 5231 | 216 | 2.4 |
| gemma4-12b | hard_019 | 1 | 1 | 7 | - | - | 2579 | 760 | 7.7 |
| gemma4-12b | hard_019 | 2 | 0 | 1 | Given facts @ B10, Given facts @ B11, Given facts @ B5, Given facts @ B8 (+1 more) | Turtle syntax @ - | 3360 | 863 | 8.8 |
| gemma4-12b | hard_019 | 3 | 1 | UNSOLVABLE | Turtle syntax @ - | none | 4244 | 442 | 4.6 |
| gemma4-12b | hard_020 | 1 | 1 | 20 | - | - | 2621 | 753 | 7.6 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | Given facts @ B10, Given facts @ B11, Given facts @ B12, Given facts @ B2 (+9 more) | none | 3395 | 581 | 6.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| ministral-3-14b | easy_005 | 2 | 1.6 | 1.8 |
| ministral-3-14b | easy_009 | 2 | 1.7 | 1.9 |
| ministral-3-14b | easy_010 | 2 | 1.9 | 2.2 |
| ministral-3-14b | easy_020 | 2 | 1.5 | 1.8 |
| ministral-3-14b | medium_009 | 6 | 18.2 | 20.0 |
| ministral-3-14b | medium_010 | 3 | 5.0 | 5.7 |
| ministral-3-14b | medium_016 | 3 | 6.7 | 7.7 |
| ministral-3-14b | medium_020 | 1 | 2.1 | 2.1 |
| ministral-3-14b | hard_016 | 10 | 39.2 | 42.7 |
| ministral-3-14b | hard_018 | 3 | 8.3 | 9.2 |
| ministral-3-14b | hard_019 | 2 | 3.8 | 4.3 |
| ministral-3-14b | hard_020 | 2 | 4.3 | 4.8 |
| qwen3.6-36b | easy_005 | 10 | 12.9 | 15.0 |
| qwen3.6-36b | easy_009 | 10 | 23.7 | 26.0 |
| qwen3.6-36b | easy_010 | 10 | 15.2 | 17.9 |
| qwen3.6-36b | easy_020 | 10 | 25.1 | 28.0 |
| qwen3.6-36b | medium_009 | 10 | 44.9 | 48.0 |
| qwen3.6-36b | medium_010 | 7 | 92.5 | 95.0 |
| qwen3.6-36b | medium_016 | 10 | 33.6 | 34.1 |
| qwen3.6-36b | medium_020 | 1 | 2.3 | 2.4 |
| qwen3.6-36b | hard_016 | 10 | 59.3 | 62.8 |
| qwen3.6-36b | hard_018 | 4 | 121.0 | 122.8 |
| qwen3.6-36b | hard_019 | 10 | 47.6 | 49.4 |
| qwen3.6-36b | hard_020 | 7 | 73.1 | 74.5 |
| qwen3.8-flash-next | easy_005 | 1 | 7.4 | 7.4 |
| qwen3.8-flash-next | easy_009 | 4 | 44.9 | 45.2 |
| qwen3.8-flash-next | easy_010 | 10 | 55.8 | 58.0 |
| qwen3.8-flash-next | easy_020 | 1 | 6.9 | 6.9 |
| qwen3.8-flash-next | medium_009 | 10 | 99.3 | 101.5 |
| qwen3.8-flash-next | medium_010 | 6 | 91.4 | 92.8 |
| qwen3.8-flash-next | medium_016 | 1 | 8.2 | 8.2 |
| qwen3.8-flash-next | medium_020 | 1 | 3.5 | 3.6 |
| qwen3.8-flash-next | hard_016 | 5 | 83.6 | 84.4 |
| qwen3.8-flash-next | hard_018 | 8 | 123.1 | 124.7 |
| qwen3.8-flash-next | hard_019 | 1 | 9.3 | 9.4 |
| qwen3.8-flash-next | hard_020 | 1 | 13.1 | 13.2 |
| gemma4-12b | easy_005 | 3 | 11.4 | 11.7 |
| gemma4-12b | easy_009 | 8 | 42.6 | 44.0 |
| gemma4-12b | easy_010 | 3 | 11.2 | 11.5 |
| gemma4-12b | easy_020 | 2 | 6.1 | 6.3 |
| gemma4-12b | medium_009 | 2 | 20.7 | 21.1 |
| gemma4-12b | medium_010 | 2 | 8.4 | 8.7 |
| gemma4-12b | medium_016 | 2 | 21.2 | 21.2 |
| gemma4-12b | medium_020 | 2 | 7.3 | 7.6 |
| gemma4-12b | hard_016 | 3 | 31.2 | 32.0 |
| gemma4-12b | hard_018 | 3 | 28.8 | 29.6 |
| gemma4-12b | hard_019 | 3 | 21.2 | 21.6 |
| gemma4-12b | hard_020 | 2 | 13.6 | 14.0 |
