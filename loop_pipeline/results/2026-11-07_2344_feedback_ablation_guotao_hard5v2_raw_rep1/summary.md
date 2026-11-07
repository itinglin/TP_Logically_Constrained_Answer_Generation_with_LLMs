# Experiment 2026-11-07_2344_feedback_ablation_guotao_hard5v2_raw_rep1

- **started**: 2026-11-07T23:44:48+01:00
- **wall-clock seconds**: 174.1
- **finished**: 2026-11-07T23:47:42+01:00
- **max_rounds**: 3
- **temperature**: 0.7
- **feedback_mode**: raw
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['hard_009', 'hard_010', 'hard_014', 'hard_016', 'hard_017']

## 1. Outcome per case (rN = rounds used)

| model | hard_009 (unsolv) | hard_010 (unsolv) | hard_014 (solv) | hard_016 (solv) | hard_017 (solv) |
|---|---|---|---|---|---|
| qwen3.8-27b | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) |
| maki-chat | UNSOLVABLE ok (r2) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) |
| qwen3.6-36b | failed (r3) | failed (r3) | solved (r1) | solved (r1) | solved (r1) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 7/7 | 20865 | 6288 | 74 | 70 | 14.0 | 10.0 |
| maki-chat | 3/3 | 0 | 3 | 1.0 | 2/2 | 0 | 7/7 | 23878 | 6986 | 85 | 82 | 16.3 | 11.7 |
| qwen3.6-36b | 3/3 | 0 | 3 | 1.0 | 0/2 | 0 | 3/9 | 27275 | 7066 | 174 | 170 | 34.1 | 18.9 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| qwen3.8-27b | 7/7 | 2 | 0 | 0 |
| maki-chat | 7/7 | 2 | 0 | 0 |
| qwen3.6-36b | 3/9 | 0 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| qwen3.8-27b | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| qwen3.8-27b | hard_014 | 0 | - |
| qwen3.8-27b | hard_016 | 0 | - |
| qwen3.8-27b | hard_017 | 0 | - |
| maki-chat | hard_009 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_010 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| maki-chat | hard_014 | 0 | - |
| maki-chat | hard_016 | 0 | - |
| maki-chat | hard_017 | 0 | - |
| qwen3.6-36b | hard_009 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_010 | 1 -> 1 (-0/+0) -> 1 (-0/+0) | Turtle syntax x3 |
| qwen3.6-36b | hard_014 | 0 | - |
| qwen3.6-36b | hard_016 | 0 | - |
| qwen3.6-36b | hard_017 | 0 | - |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1440 | 4.7 |
| qwen3.8-27b | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 4231 | 699 | 2.5 |
| qwen3.8-27b | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 2475 | 8.5 |
| qwen3.8-27b | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 5278 | 583 | 2.3 |
| qwen3.8-27b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 7110 | 23.9 |
| qwen3.8-27b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 3977 | 12.9 |
| qwen3.8-27b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 4581 | 15.0 |
| maki-chat | hard_009 | 1 | 1 | UNSOLVABLE? | - | - | 2730 | 1324 | 4.8 |
| maki-chat | hard_009 | 2 | 1 | UNSOLVABLE | none | none | 4115 | 939 | 3.1 |
| maki-chat | hard_010 | 1 | 1 | UNSOLVABLE? | - | - | 2742 | 4463 | 16.0 |
| maki-chat | hard_010 | 2 | 1 | UNSOLVABLE | none | none | 7266 | 825 | 3.4 |
| maki-chat | hard_014 | 1 | 1 | 0 | - | - | 2749 | 6091 | 20.3 |
| maki-chat | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5541 | 18.7 |
| maki-chat | hard_017 | 1 | 1 | 0 | - | - | 2724 | 4695 | 15.3 |
| qwen3.6-36b | hard_009 | 1 | 0 | 1 | - | - | 2730 | 1878 | 11.5 |
| qwen3.6-36b | hard_009 | 2 | 0 | 1 | none | none | 4799 | 350 | 2.3 |
| qwen3.6-36b | hard_009 | 3 | 0 | 1 | none | none | 5338 | 5 | 0.2 |
| qwen3.6-36b | hard_010 | 1 | 0 | 1 | - | - | 2742 | 2864 | 17.9 |
| qwen3.6-36b | hard_010 | 2 | 0 | 1 | none | none | 5795 | 757 | 4.8 |
| qwen3.6-36b | hard_010 | 3 | 0 | 1 | none | none | 6742 | 672 | 4.2 |
| qwen3.6-36b | hard_014 | 1 | 1 | 0 | - | - | 2749 | 8518 | 50.9 |
| qwen3.6-36b | hard_016 | 1 | 1 | 0 | - | - | 2696 | 5052 | 31.4 |
| qwen3.6-36b | hard_017 | 1 | 1 | 0 | - | - | 2724 | 7179 | 47.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| qwen3.8-27b | hard_009 | 2 | 7.2 | 7.3 |
| qwen3.8-27b | hard_010 | 2 | 10.8 | 10.8 |
| qwen3.8-27b | hard_014 | 1 | 23.9 | 25.2 |
| qwen3.8-27b | hard_016 | 1 | 12.9 | 13.9 |
| qwen3.8-27b | hard_017 | 1 | 15.0 | 16.2 |
| maki-chat | hard_009 | 2 | 8.0 | 8.1 |
| maki-chat | hard_010 | 2 | 19.4 | 19.4 |
| maki-chat | hard_014 | 1 | 20.3 | 21.6 |
| maki-chat | hard_016 | 1 | 18.7 | 19.7 |
| maki-chat | hard_017 | 1 | 15.3 | 16.5 |
| qwen3.6-36b | hard_009 | 3 | 14.0 | 14.1 |
| qwen3.6-36b | hard_010 | 3 | 26.9 | 26.9 |
| qwen3.6-36b | hard_014 | 1 | 50.9 | 52.2 |
| qwen3.6-36b | hard_016 | 1 | 31.4 | 32.5 |
| qwen3.6-36b | hard_017 | 1 | 47.3 | 48.5 |
