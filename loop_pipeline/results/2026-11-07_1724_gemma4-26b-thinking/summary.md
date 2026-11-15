# Experiment 2026-11-07_1724_gemma4-26b-thinking

- **started**: 2026-11-07T17:24:59+03:00
- **wall-clock seconds**: 2164.3
- **finished**: 2026-11-07T18:01:03+03:00
- **max_rounds**: 5
- **temperature**: 0.7
- **feedback_mode**: detailed
- **precheck**: False
- **prompt_version**: final_answer_v1
- **case_ids**: ['easy_001', 'easy_002', 'easy_003', 'hard_001', 'hard_002', 'hard_003', 'hard_004', 'medium_001', 'medium_002', 'medium_004']

## 1. Outcome per case (rN = rounds used)

| model | easy_001 (solv) | easy_002 (unsolv) | easy_003 (solv) | medium_001 (solv) | medium_002 (solv) | medium_004 (unsolv) | hard_001 (solv) | hard_002 (unsolv) | hard_003 (solv) | hard_004 (solv) |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | solved (r1) | UNSOLVABLE ok (r2) | solved (r1) | solved (r1) | solved (r1) | UNSOLVABLE ok (r2) | solved (r5) | UNSOLVABLE ok (r2) | solved (r3) | solved (r4) |

## 2. Per model

| model | solved | unsolved | solved in r1 | avg rounds (solved) | UNSOLVABLE correct | gave up on solvable | syntax valid rounds | completion tokens | avg tokens/round | model batch e2e s | model LLM s | avg problem LLM s | avg LLM response s/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | 7/7 | 0 | 4 | 2.3 | 3/3 | 0 | 13/22 | 220828 | 13578 | 2164 | 2152 | 215.2 | 97.8 |

### Answer format and UNSOLVABLE confirmations

| model | rounds with final answer format | UNSOLVABLE confirmations asked | UNSOLVABLE withdrawn | withdrawn, then solved |
|---|---|---|---|---|
| gemma4-26b-thinking | 22/22 | 3 | 0 | 0 |

## 3. Violations per round (-fixed/+new compared with the previous round)

| model | case | violations per round | top rules (all rounds) |
|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 0 | - |
| gemma4-26b-thinking | easy_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | easy_003 | 0 | - |
| gemma4-26b-thinking | medium_001 | 0 | - |
| gemma4-26b-thinking | medium_002 | 0 | - |
| gemma4-26b-thinking | medium_004 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_001 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x4 |
| gemma4-26b-thinking | hard_002 | UNSOLVABLE? -> UNSOLVABLE (-0/+0) | - |
| gemma4-26b-thinking | hard_003 | 1 -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x2 |
| gemma4-26b-thinking | hard_004 | 1 -> 1 (-0/+0) -> 1 (-0/+0) -> 0 (-1/+0) | Turtle syntax x3 |

## 4. Per round

| model | case | round | syntax valid | violations | fixed | new | prompt tokens | completion tokens | LLM response s |
|---|---|---|---|---|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 1 | 0 | - | - | 2183 | 4437 | 31.6 |
| gemma4-26b-thinking | easy_002 | 1 | 1 | UNSOLVABLE? | - | - | 2189 | 4702 | 21.5 |
| gemma4-26b-thinking | easy_002 | 2 | 1 | UNSOLVABLE | none | none | 2709 | 5571 | 26.8 |
| gemma4-26b-thinking | easy_003 | 1 | 1 | 0 | - | - | 2175 | 2892 | 11.3 |
| gemma4-26b-thinking | medium_001 | 1 | 1 | 0 | - | - | 2547 | 10384 | 55.5 |
| gemma4-26b-thinking | medium_002 | 1 | 1 | 0 | - | - | 2545 | 8718 | 44.4 |
| gemma4-26b-thinking | medium_004 | 1 | 1 | UNSOLVABLE? | - | - | 2549 | 4584 | 20.5 |
| gemma4-26b-thinking | medium_004 | 2 | 1 | UNSOLVABLE | none | none | 2927 | 3725 | 16.7 |
| gemma4-26b-thinking | hard_001 | 1 | 0 | 1 | - | - | 2714 | 12684 | 95.6 |
| gemma4-26b-thinking | hard_001 | 2 | 0 | 1 | none | none | 3555 | 11442 | 79.6 |
| gemma4-26b-thinking | hard_001 | 3 | 0 | 1 | none | none | 4386 | 17154 | 140.1 |
| gemma4-26b-thinking | hard_001 | 4 | 0 | 1 | none | none | 5225 | 9678 | 57.9 |
| gemma4-26b-thinking | hard_001 | 5 | 1 | 0 | Turtle syntax @ - | none | 6064 | 11529 | 78.0 |
| gemma4-26b-thinking | hard_002 | 1 | 1 | UNSOLVABLE? | - | - | 2692 | 22631 | 829.6 |
| gemma4-26b-thinking | hard_002 | 2 | 1 | UNSOLVABLE | none | none | 3488 | 19765 | 164.4 |
| gemma4-26b-thinking | hard_003 | 1 | 0 | 1 | - | - | 2687 | 12434 | 93.6 |
| gemma4-26b-thinking | hard_003 | 2 | 0 | 1 | none | none | 3505 | 9121 | 49.6 |
| gemma4-26b-thinking | hard_003 | 3 | 1 | 0 | Turtle syntax @ - | none | 4338 | 11284 | 69.6 |
| gemma4-26b-thinking | hard_004 | 1 | 0 | 1 | - | - | 2677 | 9273 | 58.6 |
| gemma4-26b-thinking | hard_004 | 2 | 0 | 1 | none | none | 4793 | 8134 | 46.2 |
| gemma4-26b-thinking | hard_004 | 3 | 0 | 1 | none | none | 5540 | 10486 | 76.4 |
| gemma4-26b-thinking | hard_004 | 4 | 1 | 0 | Turtle syntax @ - | none | 6390 | 10200 | 84.3 |

## 5. Per problem timing

| model | case | rounds | LLM s | problem e2e s |
|---|---|---|---|---|
| gemma4-26b-thinking | easy_001 | 1 | 31.6 | 32.9 |
| gemma4-26b-thinking | easy_002 | 2 | 48.3 | 48.3 |
| gemma4-26b-thinking | easy_003 | 1 | 11.3 | 12.6 |
| gemma4-26b-thinking | medium_001 | 1 | 55.5 | 57.1 |
| gemma4-26b-thinking | medium_002 | 1 | 44.4 | 46.3 |
| gemma4-26b-thinking | medium_004 | 2 | 37.2 | 37.2 |
| gemma4-26b-thinking | hard_001 | 5 | 451.2 | 453.4 |
| gemma4-26b-thinking | hard_002 | 2 | 994.1 | 994.1 |
| gemma4-26b-thinking | hard_003 | 3 | 212.8 | 214.9 |
| gemma4-26b-thinking | hard_004 | 4 | 265.5 | 267.4 |
