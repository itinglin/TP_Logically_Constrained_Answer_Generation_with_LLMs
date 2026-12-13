# Loop 2 on self-gate Loop 1 shapes: C vs C+R

Source: `loop_pipeline\results_stress_free`. 6 complete runs, 120 problem runs. Setting: Hard, Loop 1 with the self-test gate (no gold knowledge), fixed naming, one Loop 1 run per model, Loop 2 at most 5 rounds, temperature 0.7.

## 0. Loop 1 shapes (self-test gate)

Rules OK = rules the gold judge accepts (evaluate_shapes.py, held-out seeds, no feedback).

| Model | Loop 1 run | Verified | Rounds | Rules OK (gold) | Rules not OK |
|---|---|---|---|---|---|
| maki-chat | `2026-12-07_2350_selffree_maki_r1` | False | 8 | not evaluated | - |
| qwen3.8-27b | `2026-12-07_2349_selffree_27b_r1` | False | 8 | not evaluated | - |
| qwen3.8-27b-short | `2026-12-07_2349_selffree_short_r1` | False | 8 | not evaluated | - |

## 1. Results per model and variant (wordings pooled)

| Model | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Avg tokens | Avg seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | C | 20 | 50% | 0% | 100% | 0% | 0% | 0% | 3.60 | 36603 | 38 |
| maki-chat | C+R | 20 | 45% | 0% | 90% | 0% | 0% | 0% | 3.00 | 82654 | 99 |
| qwen3.8-27b | C | 20 | 50% | 0% | 100% | 0% | 0% | 0% | 1.40 | 17836 | 23 |
| qwen3.8-27b | C+R | 20 | 50% | 0% | 100% | 0% | 0% | 0% | 1.20 | 33239 | 37 |
| qwen3.8-27b-short | C | 20 | 50% | 0% | 100% | 0% | 0% | 0% | 1.80 | 16611 | 21 |
| qwen3.8-27b-short | C+R | 20 | 45% | 0% | 90% | 0% | 0% | 0% | 1.00 | 31028 | 35 |

## 2. Own SHACL vs gold on the final answers

Counts of final answers that are not UNSOLVABLE. A false alarm is what C+R is meant to repair.

| Model | Variant | Both pass | False alarm | False accept | Both fail |
|---|---|---|---|---|---|
| maki-chat | C | 0 | 0 | 0 | 0 |
| maki-chat | C+R | 0 | 0 | 0 | 0 |
| qwen3.8-27b | C | 0 | 0 | 0 | 0 |
| qwen3.8-27b | C+R | 0 | 0 | 0 | 0 |
| qwen3.8-27b-short | C | 0 | 0 | 0 | 0 |
| qwen3.8-27b-short | C+R | 0 | 0 | 0 | 0 |

## 3. Paired comparisons (same model, wording and problem)

Success in both / only the first / only the second / neither, exact McNemar test on the discordant pairs (indicative: 20 problems per wording).

| Comparison | Pairs | Both | Only first | Only second | Neither | McNemar p |
|---|---|---|---|---|---|---|
| maki-chat: C+R vs C | 20 | 9 | 0 | 1 | 10 | 1.000 |
| maki-chat: C self-gate vs C gold-gate | 20 | 10 | 0 | 10 | 0 | 0.002 |
| qwen3.8-27b: C+R vs C | 20 | 10 | 0 | 0 | 10 | 1.000 |
| qwen3.8-27b: C self-gate vs C gold-gate | 20 | 9 | 1 | 10 | 0 | 0.012 |
| qwen3.8-27b-short: C+R vs C | 20 | 9 | 0 | 1 | 10 | 1.000 |
| qwen3.8-27b-short: C self-gate vs C gold-gate | 20 | 10 | 0 | 9 | 1 | 0.004 |

## 4. C+R: does the model ask for a revision when its SHACL is wrong?

Per call B reply that refers to an answer graph. The SHACL is wrong on that answer when it disagrees with gold (false alarm or false accept). Requests re-run Loop 1, whose model revises the files, keeps them, or fails its own tests (rejected).

| Model | Replies | Requests | Right requests (SHACL wrong) | Unneeded requests | Missed (SHACL wrong, no request) | Revised / kept / rejected | False alarms removed | False accepts caught | Loop 1 tokens |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 0 | 28 | 0 | 0 | 0 | 2 / 16 / 10 | 0 | 0 | 851816 |
| qwen3.8-27b | 0 | 17 | 0 | 0 | 0 | 0 / 15 / 2 | 0 | 0 | 274761 |
| qwen3.8-27b-short | 0 | 12 | 0 | 0 | 0 | 2 / 8 / 2 | 0 | 0 | 259566 |

### Shape drift of accepted revisions

| Model | Case | Revision | Rules OK before (Loop 1) | Rules OK after | Rules dropped in the proposal |
|---|---|---|---|---|---|
| maki-chat | hard_004_pv1 | 2 | n/a | not evaluated | - |
| maki-chat | hard_012_pv1 | 4 | n/a | not evaluated | - |
| qwen3.8-27b-short | hard_010_pv1 | 1 | n/a | not evaluated | - |
| qwen3.8-27b-short | hard_012_pv1 | 1 | n/a | not evaluated | - |

## 5. Most violated rules

Own SHACL: violations reported in the loop, all rounds. Gold: violations of the final answers under the gold SHACL.

| Model | Variant | Own SHACL (top 5) | Gold, final answers (top 5) |
|---|---|---|---|
| maki-chat | C | http://example.org/library#Rule3Shape (49), http://example.org/library#Rule4Shape (7), http://example.org/library#Rule7bShape (3), http://example.org/library#Rule7aShape (3), http://example.org/library#Rule6Shape (1) | - |
| maki-chat | C+R | http://example.org/library#Rule3Shape (23), Turtle syntax (3), Answer (3) | - |
| qwen3.8-27b | C | http://example.org/ontology#Rule3Shape (17), http://example.org/ontology#Rule4Shape (8), http://example.org/ontology#Rule7Shape2 (4), n628109267aec42408b6d44133f750d76b1 (1), n628109267aec42408b6d44133f750d76b2 (1) | - |
| qwen3.8-27b | C+R | n1e0458d577ad4fa3948d997436ccc9f0b2 (1), Answer (1) | - |
| qwen3.8-27b-short | C | http://example.org/ontology#Rule4Shape (8), http://example.org/ontology#Rule3Shape (7), http://example.org/ontology#Rule7PurityShape (3), http://example.org/ontology#Rule6Shape (3), Turtle syntax (1) | - |
| qwen3.8-27b-short | C+R | Answer (3) | - |

## Notes

- H: harmonic mean of the solved rate (solvable) and the detection rate (unsolvable), as in summarize_loop2_ac.py.
- C self-gate vs C gold-gate compares the same model and wording with the Loop 1 shapes of the two gates (`--upper-root`); the gold-gate runs come from run_loop2_ac.sh.
- One Loop 1 run per model: differences between models mix the model and its shapes.
