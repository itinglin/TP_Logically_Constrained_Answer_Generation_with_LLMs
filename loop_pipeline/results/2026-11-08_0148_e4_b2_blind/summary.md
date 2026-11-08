# Experiment 2026-11-08_0148_e4_b2_blind

- **started**: 2026-11-08T01:48:52+01:00
- **wall-clock seconds**: 6331.9
- **finished**: 2026-11-08T03:34:23+01:00
- **max_rounds**: 10
- **temperature**: 0.7
- **feedback_mode**: blind
- **precheck**: False
- **case_ids**: ['easy_009', 'easy_010', 'easy_005', 'easy_020', 'medium_009', 'medium_010', 'medium_016', 'medium_020', 'hard_016', 'hard_018', 'hard_019', 'hard_020']

## 1. Outcome per case (rN = rounds used)

| model | easy_005 (unsolv) | easy_009 (solv) | easy_010 (solv) | easy_020 (unsolv) | medium_009 (solv) | medium_010 (solv) | medium_016 (unsolv) | medium_020 (unsolv) | hard_016 (solv) | hard_018 (solv) | hard_019 (unsolv) | hard_020 (unsolv) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | UNSOLVABLE ok (r2) | solved (r4) | solved (r8) | UNSOLVABLE ok (r2) | solved (r6) | solved (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | failed (r6) | solved (r6) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| gemma4-12b | UNSOLVABLE ok (r2) | solved (r4) | solved (r10) | UNSOLVABLE ok (r2) | solved (r8) | solved (r3) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r8) | solved (r7) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) |
| ministral-3-14b | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | failed (r10) | UNSOLVABLE ok (r2) | failed (r10) | UNSOLVABLE wrong (r5) | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | UNSOLVABLE wrong (r2) | UNSOLVABLE wrong (r10) | failed (r10) | UNSOLVABLE ok (r3) |
| qwen3.6-36b | failed (r3) | solved (r3) | solved (r10) | failed (r5) | solved (r7) | solved (r1) | failed (r10) | failed (r10) | failed (r7) | solved (r4) | failed (r10) | failed (r9) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | 5/6 | 1 | 0 | 5.2 | 6/6 | 0 | 42/44 | 112766 | 5534 | 560 | 503 | 41.9 | 11.4 |
| gemma4-12b | 6/6 | 0 | 0 | 6.7 | 6/6 | 0 | 52/52 | 50589 | 6261 | 630 | 546 | 45.5 | 10.5 |
| ministral-3-14b | 0/6 | 6 | 0 | - | 5/6 | 4 | 56/60 | 58641 | 7157 | 405 | 334 | 27.8 | 5.6 |
| qwen3.6-36b | 5/6 | 1 | 1 | 5.0 | 0/6 | 0 | 32/79 | 146554 | 11422 | 858 | 788 | 65.7 | 10.0 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-flash-next | 31/44 | 6 | 0 | 0 |
| gemma4-12b | 52/52 | 6 | 0 | 0 |
| ministral-3-14b | 58/60 | 15 | 8 | 0 |
| qwen3.6-36b | 34/79 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-flash-next | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.8-flash-next | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_009 | 0 -> 2 (-0/+2) -> 2 (-0/+0) -> 1 (-2/+1) -> 1 (-0/+0) -> 0 (-1/+0) | Book Consistency x2, Shelf Consistency x2, Turtle syntax x2 |
| qwen3.8-flash-next | medium_010 | 0 -> 0 (-0/+0) | - |
| qwen3.8-flash-next | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_016 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 8 (-0/+0) -> 0 (-3/+0) -> 8 (-0/+3) | Topic Hierarchy Consistency x30, Book Consistency x5, Shelf Consistency x5 |
| qwen3.8-flash-next | hard_018 | 8 -> 8 (-0/+0) -> 8 (-0/+0) -> 0 (-3/+0) -> 8 (-0/+3) -> 0 (-3/+0) | Topic Hierarchy Consistency x24, Book Consistency x4, Shelf Consistency x4 |
| qwen3.8-flash-next | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-flash-next | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | easy_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | medium_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_016 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | hard_018 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| gemma4-12b | hard_019 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-12b | hard_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_005 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | easy_010 | 0 -> 1 (-0/+1) -> 0 (-1/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 1 (-0/+1) | Book Consistency x1, Turtle syntax x1 |
| ministral-3-14b | easy_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_009 | UNSOLVABLE? -> 0 (-0/+0) -> 0 (-0/+0) -> UNSOLVABLE? (-0/+0) -> 6 (-0/+4) -> UNSOLVABLE? (-4/+0) -> 7 (-0/+5) -> 7 (-0/+0) -> 7 (-1/+0) -> 9 (-1/+3) | Rule 3 x24, Shelf Consistency x6, Rule 4 x5 |
| ministral-3-14b | medium_010 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 1 (-0/+1) -> UNSOLVABLE (-1/+0) | Shelf Consistency x1 |
| ministral-3-14b | medium_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | medium_020 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_016 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| ministral-3-14b | hard_018 | 12 -> 17 (-3/+5) -> 16 (-3/+7) -> 11 (-3/+0) -> 12 (-0/+1) -> 12 (-1/+1) -> UNSOLVABLE? (-8/+0) -> 13 (-0/+9) -> 13 (-0/+0) -> UNSOLVABLE (-9/+0) | Shelf Consistency x70, Topic Hierarchy Consistency x17, Rule 3 x7 |
| ministral-3-14b | hard_019 | UNSOLVABLE? -> 1 (-0/+1) -> 7 (-1/+4) -> UNSOLVABLE? (-4/+0) -> 7 (-0/+4) -> UNSOLVABLE? (-4/+0) -> 1 (-0/+1) -> UNSOLVABLE? (-1/+0) -> 5 (-0/+3) -> 7 (-0/+2) | Rule 3 x18, Topic Hierarchy Consistency x4, Turtle syntax x2 |
| ministral-3-14b | hard_020 | 1 -> UNSOLVABLE? (-1/+0) -> UNSOLVABLE (-0/+0) | Turtle syntax x1 |
| qwen3.6-36b | easy_005 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | easy_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | easy_010 | 4 -> 0 (-2/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | Book Consistency x2, Shelf Consistency x2 |
| qwen3.6-36b | easy_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x5 |
| qwen3.6-36b | medium_009 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | medium_010 | 0 | - |
| qwen3.6-36b | medium_016 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | medium_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_016 | 3 -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) -> 3 (-0/+0) | Topic Hierarchy Consistency x21 |
| qwen3.6-36b | hard_018 | 0 -> 0 (-0/+0) -> 0 (-0/+0) -> 0 (-0/+0) | - |
| qwen3.6-36b | hard_019 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x10 |
| qwen3.6-36b | hard_020 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x9 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2198 | 1820 | 8.9 |
| qwen3.8-flash-next | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 2336 | 1876 | 9.4 |
| qwen3.8-flash-next | easy_009 | 1 | 1 | 0 | - | - | 2206 | 1961 | 8.9 |
| qwen3.8-flash-next | easy_009 | 2 | 1 | 0 | none | none | 2522 | 673 | 3.0 |
| qwen3.8-flash-next | easy_009 | 3 | 1 | 0 | none | none | 2838 | 763 | 3.3 |
| qwen3.8-flash-next | easy_009 | 4 | 1 | 0 | none | none | 3154 | 1278 | 5.8 |
| qwen3.8-flash-next | easy_010 | 1 | 1 | 0 | - | - | 2213 | 1608 | 7.3 |
| qwen3.8-flash-next | easy_010 | 2 | 1 | 0 | none | none | 2576 | 1601 | 7.6 |
| qwen3.8-flash-next | easy_010 | 3 | 1 | 0 | none | none | 2875 | 1076 | 5.2 |
| qwen3.8-flash-next | easy_010 | 4 | 1 | 0 | none | none | 3174 | 1644 | 7.3 |
| qwen3.8-flash-next | easy_010 | 5 | 1 | 0 | none | none | 3473 | 1363 | 6.2 |
| qwen3.8-flash-next | easy_010 | 6 | 1 | 0 | none | none | 3772 | 1431 | 7.0 |
| qwen3.8-flash-next | easy_010 | 7 | 1 | 0 | none | none | 4071 | 1359 | 6.3 |
| qwen3.8-flash-next | easy_010 | 8 | 1 | 0 | none | none | 4370 | 1046 | 5.0 |
| qwen3.8-flash-next | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2219 | 1477 | 7.3 |
| qwen3.8-flash-next | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2414 | 944 | 4.7 |
| qwen3.8-flash-next | medium_009 | 1 | 1 | 0 | - | - | 2597 | 3718 | 15.7 |
| qwen3.8-flash-next | medium_009 | 2 | 1 | 2 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | 3182 | 4096 | 19.2 |
| qwen3.8-flash-next | medium_009 | 3 | 1 | 2 | none | none | 3219 | 4096 | 18.7 |
| qwen3.8-flash-next | medium_009 | 4 | 0 | 1 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | Turtle syntax @ - | 3256 | 4096 | 18.6 |
| qwen3.8-flash-next | medium_009 | 5 | 0 | 1 | none | none | 3330 | 4096 | 18.8 |
| qwen3.8-flash-next | medium_009 | 6 | 1 | 0 | Turtle syntax @ - | none | 3514 | 2458 | 10.7 |
| qwen3.8-flash-next | medium_010 | 1 | 1 | 0 | - | - | 2572 | 3622 | 16.0 |
| qwen3.8-flash-next | medium_010 | 2 | 1 | 0 | none | none | 3045 | 3981 | 17.8 |
| qwen3.8-flash-next | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2616 | 1183 | 5.7 |
| qwen3.8-flash-next | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 2753 | 993 | 4.7 |
| qwen3.8-flash-next | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2599 | 903 | 4.2 |
| qwen3.8-flash-next | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 2745 | 538 | 2.5 |
| qwen3.8-flash-next | hard_016 | 1 | 1 | 8 | - | - | 2732 | 4096 | 18.4 |
| qwen3.8-flash-next | hard_016 | 2 | 1 | 8 | none | none | 2769 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_016 | 3 | 1 | 8 | none | none | 2806 | 4096 | 18.2 |
| qwen3.8-flash-next | hard_016 | 4 | 1 | 8 | none | none | 2843 | 4096 | 18.9 |
| qwen3.8-flash-next | hard_016 | 5 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 2880 | 3103 | 10.7 |
| qwen3.8-flash-next | hard_016 | 6 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3919 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_018 | 1 | 1 | 8 | - | - | 2795 | 4096 | 18.7 |
| qwen3.8-flash-next | hard_018 | 2 | 1 | 8 | none | none | 2832 | 4096 | 18.1 |
| qwen3.8-flash-next | hard_018 | 3 | 1 | 8 | none | none | 2869 | 4096 | 18.0 |
| qwen3.8-flash-next | hard_018 | 4 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 2906 | 2639 | 9.0 |
| qwen3.8-flash-next | hard_018 | 5 | 1 | 8 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 3906 | 4096 | 18.3 |
| qwen3.8-flash-next | hard_018 | 6 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 3943 | 3863 | 13.7 |
| qwen3.8-flash-next | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2744 | 2997 | 14.0 |
| qwen3.8-flash-next | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3062 | 2668 | 12.5 |
| qwen3.8-flash-next | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2785 | 2986 | 13.5 |
| qwen3.8-flash-next | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 3105 | 1946 | 8.7 |
| gemma4-12b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2176 | 1540 | 15.5 |
| gemma4-12b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3773 | 738 | 7.8 |
| gemma4-12b | easy_009 | 1 | 1 | 0 | - | - | 2184 | 807 | 8.3 |
| gemma4-12b | easy_009 | 2 | 1 | 0 | none | none | 3012 | 479 | 5.1 |
| gemma4-12b | easy_009 | 3 | 1 | 0 | none | none | 3512 | 578 | 6.0 |
| gemma4-12b | easy_009 | 4 | 1 | 0 | none | none | 4111 | 388 | 4.2 |
| gemma4-12b | easy_010 | 1 | 1 | 0 | - | - | 2191 | 893 | 9.2 |
| gemma4-12b | easy_010 | 2 | 1 | 0 | none | none | 3105 | 699 | 7.2 |
| gemma4-12b | easy_010 | 3 | 1 | 0 | none | none | 3825 | 599 | 6.3 |
| gemma4-12b | easy_010 | 4 | 1 | 0 | none | none | 4445 | 375 | 4.1 |
| gemma4-12b | easy_010 | 5 | 1 | 0 | none | none | 4841 | 375 | 4.1 |
| gemma4-12b | easy_010 | 6 | 1 | 0 | none | none | 5237 | 375 | 4.1 |
| gemma4-12b | easy_010 | 7 | 1 | 0 | none | none | 5633 | 375 | 4.1 |
| gemma4-12b | easy_010 | 8 | 1 | 0 | none | none | 6029 | 375 | 4.2 |
| gemma4-12b | easy_010 | 9 | 1 | 0 | none | none | 6425 | 375 | 4.2 |
| gemma4-12b | easy_010 | 10 | 1 | 0 | none | none | 6821 | 375 | 4.2 |
| gemma4-12b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2197 | 1155 | 11.8 |
| gemma4-12b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 3409 | 887 | 9.2 |
| gemma4-12b | medium_009 | 1 | 1 | 0 | - | - | 2554 | 1706 | 17.4 |
| gemma4-12b | medium_009 | 2 | 1 | 0 | none | none | 4281 | 1120 | 11.9 |
| gemma4-12b | medium_009 | 3 | 1 | 0 | none | none | 5422 | 1023 | 11.1 |
| gemma4-12b | medium_009 | 4 | 1 | 0 | none | none | 6466 | 1037 | 11.4 |
| gemma4-12b | medium_009 | 5 | 1 | 0 | none | none | 7524 | 1045 | 11.6 |
| gemma4-12b | medium_009 | 6 | 1 | 0 | none | none | 8590 | 1037 | 11.8 |
| gemma4-12b | medium_009 | 7 | 1 | 0 | none | none | 9648 | 1036 | 12.1 |
| gemma4-12b | medium_009 | 8 | 1 | 0 | none | none | 10705 | 1045 | 12.3 |
| gemma4-12b | medium_010 | 1 | 1 | 0 | - | - | 2529 | 1489 | 15.2 |
| gemma4-12b | medium_010 | 2 | 1 | 0 | none | none | 4039 | 842 | 8.8 |
| gemma4-12b | medium_010 | 3 | 1 | 0 | none | none | 4902 | 857 | 9.2 |
| gemma4-12b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2573 | 1159 | 11.9 |
| gemma4-12b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3789 | 857 | 8.9 |
| gemma4-12b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2556 | 731 | 7.4 |
| gemma4-12b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3344 | 304 | 3.2 |
| gemma4-12b | hard_016 | 1 | 1 | 0 | - | - | 2675 | 1840 | 18.8 |
| gemma4-12b | hard_016 | 2 | 1 | 0 | none | none | 4536 | 968 | 10.3 |
| gemma4-12b | hard_016 | 3 | 1 | 0 | none | none | 5525 | 1157 | 12.5 |
| gemma4-12b | hard_016 | 4 | 1 | 0 | none | none | 6703 | 1196 | 13.2 |
| gemma4-12b | hard_016 | 5 | 1 | 0 | none | none | 7920 | 1240 | 13.9 |
| gemma4-12b | hard_016 | 6 | 1 | 0 | none | none | 9181 | 1208 | 14.0 |
| gemma4-12b | hard_016 | 7 | 1 | 0 | none | none | 10410 | 1259 | 14.8 |
| gemma4-12b | hard_016 | 8 | 1 | 0 | none | none | 11690 | 1250 | 15.0 |
| gemma4-12b | hard_018 | 1 | 1 | 0 | - | - | 2738 | 2300 | 23.6 |
| gemma4-12b | hard_018 | 2 | 1 | 0 | none | none | 5059 | 1090 | 11.8 |
| gemma4-12b | hard_018 | 3 | 1 | 0 | none | none | 6170 | 994 | 11.0 |
| gemma4-12b | hard_018 | 4 | 1 | 0 | none | none | 7185 | 1149 | 13.1 |
| gemma4-12b | hard_018 | 5 | 1 | 0 | none | none | 8355 | 1183 | 13.4 |
| gemma4-12b | hard_018 | 6 | 1 | 0 | none | none | 9559 | 1183 | 13.8 |
| gemma4-12b | hard_018 | 7 | 1 | 0 | none | none | 10763 | 1182 | 14.0 |
| gemma4-12b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2693 | 1218 | 12.4 |
| gemma4-12b | hard_019 | 2 | 1 | UNSOLVABLE | none | none | 3968 | 469 | 5.0 |
| gemma4-12b | hard_020 | 1 | 1 | UNSOLVABLE? | - | - | 2735 | 2472 | 25.4 |
| gemma4-12b | hard_020 | 2 | 1 | UNSOLVABLE | none | none | 5264 | 555 | 6.0 |
| ministral-3-14b | easy_005 | 1 | 1 | UNSOLVABLE? | - | - | 2101 | 1063 | 6.0 |
| ministral-3-14b | easy_005 | 2 | 1 | UNSOLVABLE | none | none | 3216 | 282 | 1.7 |
| ministral-3-14b | easy_009 | 1 | 1 | UNSOLVABLE? | - | - | 2109 | 692 | 4.0 |
| ministral-3-14b | easy_009 | 2 | 1 | UNSOLVABLE | none | none | 2853 | 632 | 3.5 |
| ministral-3-14b | easy_010 | 1 | 1 | 0 | - | - | 2116 | 1263 | 7.2 |
| ministral-3-14b | easy_010 | 2 | 1 | 1 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck | 3393 | 851 | 4.8 |
| ministral-3-14b | easy_010 | 3 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck | none | 4258 | 814 | 4.7 |
| ministral-3-14b | easy_010 | 4 | 1 | 0 | none | none | 5086 | 759 | 4.4 |
| ministral-3-14b | easy_010 | 5 | 1 | 0 | none | none | 5859 | 807 | 4.6 |
| ministral-3-14b | easy_010 | 6 | 1 | 0 | none | none | 6680 | 788 | 4.5 |
| ministral-3-14b | easy_010 | 7 | 1 | 0 | none | none | 7482 | 791 | 4.6 |
| ministral-3-14b | easy_010 | 8 | 1 | 0 | none | none | 8287 | 818 | 4.8 |
| ministral-3-14b | easy_010 | 9 | 1 | 0 | none | none | 9119 | 876 | 5.1 |
| ministral-3-14b | easy_010 | 10 | 0 | 1 | none | Turtle syntax @ - | 10009 | 606 | 3.6 |
| ministral-3-14b | easy_020 | 1 | 1 | UNSOLVABLE? | - | - | 2122 | 735 | 4.2 |
| ministral-3-14b | easy_020 | 2 | 1 | UNSOLVABLE | none | none | 2909 | 723 | 4.1 |
| ministral-3-14b | medium_009 | 1 | 1 | UNSOLVABLE? | - | - | 2475 | 1813 | 10.1 |
| ministral-3-14b | medium_009 | 2 | 1 | 0 | none | none | 4340 | 1561 | 8.8 |
| ministral-3-14b | medium_009 | 3 | 1 | 0 | none | none | 5915 | 1163 | 6.6 |
| ministral-3-14b | medium_009 | 4 | 1 | UNSOLVABLE? | none | none | 7092 | 450 | 2.6 |
| ministral-3-14b | medium_009 | 5 | 1 | 6 | none | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S4, Shelf Consistency @ S4 | 7594 | 748 | 4.3 |
| ministral-3-14b | medium_009 | 6 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S3, Rule 4 @ S4, Shelf Consistency @ S4 | none | 8356 | 610 | 3.5 |
| ministral-3-14b | medium_009 | 7 | 1 | 7 | none | Rule 3 @ S1, Rule 3 @ S2, Rule 3 @ S3, Rule 4 @ S4 (+1 more) | 9018 | 613 | 3.5 |
| ministral-3-14b | medium_009 | 8 | 1 | 7 | none | none | 9645 | 707 | 4.1 |
| ministral-3-14b | medium_009 | 9 | 1 | 7 | Rule 3 @ S3 | none | 10366 | 674 | 3.9 |
| ministral-3-14b | medium_009 | 10 | 1 | 9 | Rule 4 @ S4 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Rule 4 @ S1, Shelf Consistency @ S2 | 11054 | 649 | 3.8 |
| ministral-3-14b | medium_010 | 1 | 1 | 0 | - | - | 2449 | 1367 | 7.6 |
| ministral-3-14b | medium_010 | 2 | 1 | 0 | none | none | 3830 | 924 | 5.2 |
| ministral-3-14b | medium_010 | 3 | 1 | 0 | none | none | 4768 | 1152 | 6.5 |
| ministral-3-14b | medium_010 | 4 | 1 | 1 | none | Shelf Consistency @ S3 | 5934 | 877 | 5.0 |
| ministral-3-14b | medium_010 | 5 | 1 | UNSOLVABLE | Shelf Consistency @ S3 | none | 6825 | 558 | 3.2 |
| ministral-3-14b | medium_016 | 1 | 1 | UNSOLVABLE? | - | - | 2494 | 1259 | 7.0 |
| ministral-3-14b | medium_016 | 2 | 1 | UNSOLVABLE | none | none | 3805 | 759 | 4.2 |
| ministral-3-14b | medium_020 | 1 | 1 | UNSOLVABLE? | - | - | 2476 | 1358 | 7.5 |
| ministral-3-14b | medium_020 | 2 | 1 | UNSOLVABLE | none | none | 3886 | 726 | 4.1 |
| ministral-3-14b | hard_016 | 1 | 1 | UNSOLVABLE? | - | - | 2609 | 835 | 4.8 |
| ministral-3-14b | hard_016 | 2 | 1 | UNSOLVABLE | none | none | 3496 | 1020 | 5.7 |
| ministral-3-14b | hard_018 | 1 | 1 | 12 | - | - | 2673 | 833 | 4.7 |
| ministral-3-14b | hard_018 | 2 | 1 | 17 | Rule 3 @ S3, Rule 3 @ S4, Rule 7 @ S4 | Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S5, Shelf Consistency @ S4 (+1 more) | 3520 | 1328 | 7.4 |
| ministral-3-14b | hard_018 | 3 | 1 | 16 | Rule 3 @ S5, Rule 4 @ S5, Rule 7 @ S5 | Rule 7 @ S3, Rule 7 @ Series2, Shelf Consistency @ S1, Shelf Consistency @ S2 (+3 more) | 4862 | 1240 | 7.0 |
| ministral-3-14b | hard_018 | 4 | 1 | 11 | Rule 7 @ S3, Rule 7 @ Series2, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6116 | 1224 | 7.0 |
| ministral-3-14b | hard_018 | 5 | 1 | 12 | none | Book Consistency @ http://example.org/problem#BookPresenceCheck | 7354 | 1398 | 8.0 |
| ministral-3-14b | hard_018 | 6 | 1 | 12 | Book Consistency @ http://example.org/problem#BookPresenceCheck | Book Consistency @ B13 | 8766 | 1253 | 7.2 |
| ministral-3-14b | hard_018 | 7 | 1 | UNSOLVABLE? | Book Consistency @ B13, Shelf Consistency @ S1, Shelf Consistency @ S2, Shelf Consistency @ S3 (+4 more) | none | 10033 | 350 | 2.1 |
| ministral-3-14b | hard_018 | 8 | 1 | 13 | none | Book Consistency @ B13, Book Consistency @ B9, Shelf Consistency @ S1, Shelf Consistency @ S2 (+5 more) | 10435 | 1050 | 6.1 |
| ministral-3-14b | hard_018 | 9 | 1 | 13 | none | none | 11499 | 1216 | 7.1 |
| ministral-3-14b | hard_018 | 10 | 1 | UNSOLVABLE | Book Consistency @ B13, Book Consistency @ B9, Shelf Consistency @ S1, Shelf Consistency @ S2 (+5 more) | none | 12729 | 414 | 2.5 |
| ministral-3-14b | hard_019 | 1 | 1 | UNSOLVABLE? | - | - | 2623 | 1040 | 5.8 |
| ministral-3-14b | hard_019 | 2 | 0 | 1 | none | Turtle syntax @ - | 3715 | 1172 | 6.5 |
| ministral-3-14b | hard_019 | 3 | 1 | 7 | Turtle syntax @ - | Rule 3 @ S1, Rule 3 @ S6, Rule 4 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 4901 | 1619 | 9.1 |
| ministral-3-14b | hard_019 | 4 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S6, Rule 4 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 6534 | 1314 | 7.5 |
| ministral-3-14b | hard_019 | 5 | 1 | 7 | none | Rule 3 @ S1, Rule 3 @ S6, Rule 4 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 7900 | 1024 | 5.9 |
| ministral-3-14b | hard_019 | 6 | 1 | UNSOLVABLE? | Rule 3 @ S1, Rule 3 @ S6, Rule 4 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 8938 | 1103 | 6.3 |
| ministral-3-14b | hard_019 | 7 | 0 | 1 | none | Turtle syntax @ - | 10093 | 1031 | 6.0 |
| ministral-3-14b | hard_019 | 8 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 11138 | 1032 | 6.0 |
| ministral-3-14b | hard_019 | 9 | 1 | 5 | none | Rule 3 @ S1, Rule 3 @ S6, Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | 12222 | 937 | 5.5 |
| ministral-3-14b | hard_019 | 10 | 1 | 7 | none | Shelf Consistency @ S2, Shelf Consistency @ S4 | 13173 | 951 | 5.6 |
| ministral-3-14b | hard_020 | 1 | 0 | 1 | - | - | 2663 | 3058 | 17.0 |
| ministral-3-14b | hard_020 | 2 | 1 | UNSOLVABLE? | Turtle syntax @ - | none | 5735 | 1343 | 7.7 |
| ministral-3-14b | hard_020 | 3 | 1 | UNSOLVABLE | none | none | 7130 | 388 | 2.2 |
| qwen3.6-36b | easy_005 | 1 | 0 | 1 | - | - | 2162 | 6162 | 32.2 |
| qwen3.6-36b | easy_005 | 2 | 0 | 1 | none | none | 8345 | 1377 | 7.6 |
| qwen3.6-36b | easy_005 | 3 | 0 | 1 | none | none | 9743 | 900 | 5.0 |
| qwen3.6-36b | easy_009 | 1 | 1 | 0 | - | - | 2170 | 1797 | 9.4 |
| qwen3.6-36b | easy_009 | 2 | 1 | 0 | none | none | 3988 | 1693 | 9.0 |
| qwen3.6-36b | easy_009 | 3 | 1 | 0 | none | none | 5702 | 1401 | 7.6 |
| qwen3.6-36b | easy_010 | 1 | 1 | 4 | - | - | 2177 | 1523 | 8.2 |
| qwen3.6-36b | easy_010 | 2 | 1 | 0 | Book Consistency @ http://example.org/problem#BookPresenceCheck, Shelf Consistency @ http://example.org/problem#ShelfPresenceCheck | none | 3721 | 1265 | 6.8 |
| qwen3.6-36b | easy_010 | 3 | 1 | 0 | none | none | 5007 | 948 | 5.3 |
| qwen3.6-36b | easy_010 | 4 | 1 | 0 | none | none | 5976 | 694 | 3.8 |
| qwen3.6-36b | easy_010 | 5 | 1 | 0 | none | none | 6691 | 823 | 4.5 |
| qwen3.6-36b | easy_010 | 6 | 1 | 0 | none | none | 7535 | 533 | 3.0 |
| qwen3.6-36b | easy_010 | 7 | 1 | 0 | none | none | 8089 | 729 | 4.0 |
| qwen3.6-36b | easy_010 | 8 | 1 | 0 | none | none | 8839 | 329 | 1.9 |
| qwen3.6-36b | easy_010 | 9 | 1 | 0 | none | none | 9189 | 493 | 2.9 |
| qwen3.6-36b | easy_010 | 10 | 1 | 0 | none | none | 9703 | 496 | 2.9 |
| qwen3.6-36b | easy_020 | 1 | 0 | 1 | - | - | 2183 | 6431 | 33.7 |
| qwen3.6-36b | easy_020 | 2 | 0 | 1 | none | none | 8635 | 1365 | 7.4 |
| qwen3.6-36b | easy_020 | 3 | 0 | 1 | none | none | 10021 | 1160 | 6.3 |
| qwen3.6-36b | easy_020 | 4 | 0 | 1 | none | none | 11202 | 919 | 5.1 |
| qwen3.6-36b | easy_020 | 5 | 0 | 1 | none | none | 12142 | 761 | 4.2 |
| qwen3.6-36b | medium_009 | 1 | 1 | 0 | - | - | 2561 | 4014 | 20.9 |
| qwen3.6-36b | medium_009 | 2 | 1 | 0 | none | none | 6596 | 3054 | 16.2 |
| qwen3.6-36b | medium_009 | 3 | 1 | 0 | none | none | 9671 | 2887 | 15.4 |
| qwen3.6-36b | medium_009 | 4 | 1 | 0 | none | none | 12579 | 2907 | 15.6 |
| qwen3.6-36b | medium_009 | 5 | 1 | 0 | none | none | 15507 | 2071 | 11.3 |
| qwen3.6-36b | medium_009 | 6 | 1 | 0 | none | none | 17599 | 2186 | 12.0 |
| qwen3.6-36b | medium_009 | 7 | 1 | 0 | none | none | 19806 | 2186 | 12.1 |
| qwen3.6-36b | medium_010 | 1 | 1 | 0 | - | - | 2536 | 5542 | 28.9 |
| qwen3.6-36b | medium_016 | 1 | 0 | 1 | - | - | 2580 | 5231 | 27.2 |
| qwen3.6-36b | medium_016 | 2 | 0 | 1 | none | none | 7832 | 1091 | 5.9 |
| qwen3.6-36b | medium_016 | 3 | 0 | 1 | none | none | 8944 | 1219 | 6.6 |
| qwen3.6-36b | medium_016 | 4 | 0 | 1 | none | none | 10184 | 1341 | 7.2 |
| qwen3.6-36b | medium_016 | 5 | 0 | 1 | none | none | 11546 | 1235 | 6.8 |
| qwen3.6-36b | medium_016 | 6 | 0 | 1 | none | none | 12802 | 1245 | 6.8 |
| qwen3.6-36b | medium_016 | 7 | 0 | 1 | none | none | 14068 | 1163 | 6.4 |
| qwen3.6-36b | medium_016 | 8 | 0 | 1 | none | none | 15252 | 1181 | 6.5 |
| qwen3.6-36b | medium_016 | 9 | 0 | 1 | none | none | 16454 | 1181 | 6.5 |
| qwen3.6-36b | medium_016 | 10 | 0 | 1 | none | none | 17656 | 1181 | 6.6 |
| qwen3.6-36b | medium_020 | 1 | 0 | 1 | - | - | 2563 | 1921 | 10.9 |
| qwen3.6-36b | medium_020 | 2 | 0 | 1 | none | none | 4505 | 886 | 4.8 |
| qwen3.6-36b | medium_020 | 3 | 0 | 1 | none | none | 5412 | 799 | 4.3 |
| qwen3.6-36b | medium_020 | 4 | 0 | 1 | none | none | 6232 | 1226 | 6.5 |
| qwen3.6-36b | medium_020 | 5 | 0 | 1 | none | none | 7479 | 797 | 4.4 |
| qwen3.6-36b | medium_020 | 6 | 0 | 1 | none | none | 8297 | 1273 | 6.8 |
| qwen3.6-36b | medium_020 | 7 | 0 | 1 | none | none | 9591 | 797 | 4.4 |
| qwen3.6-36b | medium_020 | 8 | 0 | 1 | none | none | 10409 | 797 | 4.4 |
| qwen3.6-36b | medium_020 | 9 | 0 | 1 | none | none | 11227 | 797 | 4.5 |
| qwen3.6-36b | medium_020 | 10 | 0 | 1 | none | none | 12045 | 797 | 4.4 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 7009 | 36.7 |
| qwen3.6-36b | hard_016 | 2 | 1 | 3 | none | none | 9726 | 2292 | 12.3 |
| qwen3.6-36b | hard_016 | 3 | 1 | 3 | none | none | 12039 | 2141 | 11.6 |
| qwen3.6-36b | hard_016 | 4 | 1 | 3 | none | none | 14201 | 2181 | 11.9 |
| qwen3.6-36b | hard_016 | 5 | 1 | 3 | none | none | 16403 | 2150 | 11.8 |
| qwen3.6-36b | hard_016 | 6 | 1 | 3 | none | none | 18574 | 2218 | 12.3 |
| qwen3.6-36b | hard_016 | 7 | 1 | 3 | none | none | 20813 | 2144 | 12.0 |
| qwen3.6-36b | hard_018 | 1 | 1 | 0 | - | - | 2759 | 7679 | 40.2 |
| qwen3.6-36b | hard_018 | 2 | 1 | 0 | none | none | 10459 | 3376 | 18.1 |
| qwen3.6-36b | hard_018 | 3 | 1 | 0 | none | none | 13856 | 3376 | 18.3 |
| qwen3.6-36b | hard_018 | 4 | 1 | 0 | none | none | 17253 | 3376 | 18.4 |
| qwen3.6-36b | hard_019 | 1 | 0 | 1 | - | - | 2708 | 3278 | 17.1 |
| qwen3.6-36b | hard_019 | 2 | 0 | 1 | none | none | 6007 | 1051 | 5.7 |
| qwen3.6-36b | hard_019 | 3 | 0 | 1 | none | none | 7079 | 1051 | 5.7 |
| qwen3.6-36b | hard_019 | 4 | 0 | 1 | none | none | 8151 | 1051 | 5.7 |
| qwen3.6-36b | hard_019 | 5 | 0 | 1 | none | none | 9223 | 903 | 5.0 |
| qwen3.6-36b | hard_019 | 6 | 0 | 1 | none | none | 10147 | 903 | 4.9 |
| qwen3.6-36b | hard_019 | 7 | 0 | 1 | none | none | 11071 | 903 | 5.0 |
| qwen3.6-36b | hard_019 | 8 | 0 | 1 | none | none | 11995 | 837 | 4.6 |
| qwen3.6-36b | hard_019 | 9 | 0 | 1 | none | none | 12853 | 903 | 5.0 |
| qwen3.6-36b | hard_019 | 10 | 0 | 1 | none | none | 13777 | 903 | 5.0 |
| qwen3.6-36b | hard_020 | 1 | 0 | 1 | - | - | 2749 | 5361 | 28.0 |
| qwen3.6-36b | hard_020 | 2 | 0 | 1 | none | none | 8131 | 1116 | 6.1 |
| qwen3.6-36b | hard_020 | 3 | 0 | 1 | none | none | 9268 | 1076 | 5.9 |
| qwen3.6-36b | hard_020 | 4 | 0 | 1 | none | none | 10365 | 1076 | 5.8 |
| qwen3.6-36b | hard_020 | 5 | 0 | 1 | none | none | 11462 | 1080 | 5.9 |
| qwen3.6-36b | hard_020 | 6 | 0 | 1 | none | none | 12563 | 1080 | 5.9 |
| qwen3.6-36b | hard_020 | 7 | 0 | 1 | none | none | 13664 | 1076 | 6.0 |
| qwen3.6-36b | hard_020 | 8 | 0 | 1 | none | none | 14761 | 1080 | 5.9 |
| qwen3.6-36b | hard_020 | 9 | 0 | 1 | none | none | 15862 | 1080 | 6.0 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-flash-next | easy_005 | 2 | 18.3 | 18.3 |
| qwen3.8-flash-next | easy_009 | 4 | 20.9 | 26.6 |
| qwen3.8-flash-next | easy_010 | 8 | 51.8 | 64.3 |
| qwen3.8-flash-next | easy_020 | 2 | 12.0 | 12.0 |
| qwen3.8-flash-next | medium_009 | 6 | 101.7 | 109.5 |
| qwen3.8-flash-next | medium_010 | 2 | 33.8 | 37.3 |
| qwen3.8-flash-next | medium_016 | 2 | 10.4 | 10.4 |
| qwen3.8-flash-next | medium_020 | 2 | 6.8 | 6.8 |
| qwen3.8-flash-next | hard_016 | 6 | 102.6 | 115.4 |
| qwen3.8-flash-next | hard_018 | 6 | 95.8 | 110.9 |
| qwen3.8-flash-next | hard_019 | 2 | 26.5 | 26.5 |
| qwen3.8-flash-next | hard_020 | 2 | 22.1 | 22.2 |
| gemma4-12b | easy_005 | 2 | 23.3 | 23.3 |
| gemma4-12b | easy_009 | 4 | 23.6 | 29.1 |
| gemma4-12b | easy_010 | 10 | 51.6 | 67.6 |
| gemma4-12b | easy_020 | 2 | 21.0 | 21.1 |
| gemma4-12b | medium_009 | 8 | 99.7 | 116.7 |
| gemma4-12b | medium_010 | 3 | 33.3 | 38.9 |
| gemma4-12b | medium_016 | 2 | 20.8 | 20.9 |
| gemma4-12b | medium_020 | 2 | 10.6 | 10.7 |
| gemma4-12b | hard_016 | 8 | 112.5 | 131.6 |
| gemma4-12b | hard_018 | 7 | 100.7 | 120.5 |
| gemma4-12b | hard_019 | 2 | 17.3 | 17.4 |
| gemma4-12b | hard_020 | 2 | 31.4 | 31.6 |
| ministral-3-14b | easy_005 | 2 | 7.6 | 7.7 |
| ministral-3-14b | easy_009 | 2 | 7.5 | 7.5 |
| ministral-3-14b | easy_010 | 10 | 48.3 | 62.9 |
| ministral-3-14b | easy_020 | 2 | 8.2 | 8.3 |
| ministral-3-14b | medium_009 | 10 | 51.3 | 65.4 |
| ministral-3-14b | medium_010 | 5 | 27.4 | 34.7 |
| ministral-3-14b | medium_016 | 2 | 11.2 | 11.4 |
| ministral-3-14b | medium_020 | 2 | 11.6 | 11.7 |
| ministral-3-14b | hard_016 | 2 | 10.5 | 10.5 |
| ministral-3-14b | hard_018 | 10 | 59.0 | 82.8 |
| ministral-3-14b | hard_019 | 10 | 64.3 | 75.1 |
| ministral-3-14b | hard_020 | 3 | 26.9 | 27.1 |
| qwen3.6-36b | easy_005 | 3 | 44.8 | 44.9 |
| qwen3.6-36b | easy_009 | 3 | 26.0 | 30.1 |
| qwen3.6-36b | easy_010 | 10 | 43.4 | 59.3 |
| qwen3.6-36b | easy_020 | 5 | 56.6 | 56.8 |
| qwen3.6-36b | medium_009 | 7 | 103.6 | 118.3 |
| qwen3.6-36b | medium_010 | 1 | 28.9 | 30.7 |
| qwen3.6-36b | medium_016 | 10 | 86.6 | 87.1 |
| qwen3.6-36b | medium_020 | 10 | 55.4 | 56.4 |
| qwen3.6-36b | hard_016 | 7 | 108.5 | 125.1 |
| qwen3.6-36b | hard_018 | 4 | 95.0 | 106.7 |
| qwen3.6-36b | hard_019 | 10 | 63.7 | 65.7 |
| qwen3.6-36b | hard_020 | 9 | 75.6 | 76.5 |
