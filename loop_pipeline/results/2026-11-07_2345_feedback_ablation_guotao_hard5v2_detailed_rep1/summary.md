# Experiment 2026-11-07_2345_feedback_ablation_guotao_hard5v2_detailed_rep1

- **started**: 2026-11-07T23:45:05+01:00
- **wall-clock seconds**: 169.4
- **finished**: 2026-11-07T23:47:54+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_009', 'hard_010', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_009 (unsolv) | hard_010 (unsolv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|
| maki-chat | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.8-27b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.6-36b | failed (r3) | failed (r3) | solved (r1) | solved (r2) | solved (r2) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 7/7 | 19678 | 6059 | 72 | 68 | 13.6 | 9.7 |
| qwen3.8-27b | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 7/7 | 24553 | 6991 | 84 | 81 | 16.1 | 11.5 |
| qwen3.6-36b | 3/3 | 0 | 1 | 1.7 | 0/2 | 0 | 5/11 | 26041 | 7042 | 169 | 164 | 32.7 | 14.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| maki-chat | 7/7 | 2 | 0 | 0 |
| qwen3.8-27b | 7/7 | 2 | 0 | 0 |
| qwen3.6-36b | 5/11 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| maki-chat | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_014 | 0 | - |
| maki-chat | hard_016 | 0 | - |
| maki-chat | hard_017 | 0 | - |
| qwen3.8-27b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_014 | 0 | - |
| qwen3.8-27b | hard_016 | 0 | - |
| qwen3.8-27b | hard_017 | 0 | - |
| qwen3.6-36b | hard_009 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_010 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_014 | 0 | - |
| qwen3.6-36b | hard_016 | 3 -> 0 (-1/+0) | Topic Hierarchy Consistency x3 |
| qwen3.6-36b | hard_017 | 2 -> 0 (-1/+0) | Topic Hierarchy Consistency x2 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 940 | 3.7 |
| maki-chat | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 3731 | 267 | 1.3 |
| maki-chat | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2563 | 10.0 |
| maki-chat | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5366 | 1120 | 3.8 |
| maki-chat | hard_014 | 1 | 1 | 0 | - | - | 2749 | 5410 | 18.4 |
| maki-chat | hard_016 | 1 | 1 | 0 | - | - | 2696 | 4895 | 16.6 |
| maki-chat | hard_017 | 1 | 1 | 0 | - | - | 2724 | 4483 | 14.1 |
| qwen3.8-27b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 2344 | 8.0 |
| qwen3.8-27b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 5135 | 529 | 2.1 |
| qwen3.8-27b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2803 | 9.8 |
| qwen3.8-27b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5606 | 710 | 2.6 |
| qwen3.8-27b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 5687 | 18.5 |
| qwen3.8-27b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 6642 | 21.1 |
| qwen3.8-27b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 5838 | 18.5 |
| qwen3.6-36b | hard_009 | 1 | 0 | 1 | - | - | 2730 | 1592 | 10.2 |
| qwen3.6-36b | hard_009 | 2 | 0 | 1 | none | none | 4525 | 582 | 3.7 |
| qwen3.6-36b | hard_009 | 3 | 0 | 1 | none | none | 5310 | 582 | 3.9 |
| qwen3.6-36b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 2120 | 12.8 |
| qwen3.6-36b | hard_010 | 2 | 0 | 1 | none | none | 5067 | 703 | 4.4 |
| qwen3.6-36b | hard_010 | 3 | 0 | 1 | none | none | 5973 | 703 | 4.3 |
| qwen3.6-36b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 5610 | 33.5 |
| qwen3.6-36b | hard_016 | 1 | 1 | 3 | - | - | 2696 | 6697 | 41.7 |
| qwen3.6-36b | hard_016 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 9627 | 1688 | 11.4 |
| qwen3.6-36b | hard_017 | 1 | 1 | 2 | - | - | 2724 | 4368 | 28.8 |
| qwen3.6-36b | hard_017 | 2 | 1 | 0 | Topic Hierarchy Consistency @ http://example.org/problem#TopicHierarchyCheck | none | 7275 | 1396 | 8.8 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| maki-chat | hard_009 | 2 | 5.0 | 5.0 |
| maki-chat | hard_010 | 2 | 13.8 | 13.8 |
| maki-chat | hard_014 | 1 | 18.4 | 19.6 |
| maki-chat | hard_016 | 1 | 16.6 | 17.7 |
| maki-chat | hard_017 | 1 | 14.1 | 15.3 |
| qwen3.8-27b | hard_009 | 2 | 10.2 | 10.2 |
| qwen3.8-27b | hard_010 | 2 | 12.5 | 12.5 |
| qwen3.8-27b | hard_014 | 1 | 18.5 | 19.8 |
| qwen3.8-27b | hard_016 | 1 | 21.1 | 22.1 |
| qwen3.8-27b | hard_017 | 1 | 18.5 | 19.7 |
| qwen3.6-36b | hard_009 | 3 | 17.8 | 17.9 |
| qwen3.6-36b | hard_010 | 3 | 21.5 | 21.5 |
| qwen3.6-36b | hard_014 | 1 | 33.5 | 34.8 |
| qwen3.6-36b | hard_016 | 2 | 53.1 | 55.2 |
| qwen3.6-36b | hard_017 | 2 | 37.6 | 40.0 |
