# Loop 2 on self-gate Loop 1 shapes: C vs C+R

Source: `loop_pipeline\results_self_free`. 2 complete runs, 40 problem runs. Setting: Hard, Loop 1 with the self-test gate (no gold knowledge), fixed naming, one Loop 1 run per model, Loop 2 at most 5 rounds, temperature 0.7.

## 0. Loop 1 shapes (self-test gate)

Rules OK = rules the gold judge accepts (evaluate_shapes.py, held-out seeds, no feedback).

| Model | Loop 1 run | Verified | Rounds | Rules OK (gold) | Rules not OK |
|---|---|---|---|---|---|
| qwen3.8-27b-thinking | `2026-12-07_2350_selffree_thinking_r1` | True | 7 | not evaluated | - |

## 1. Results per model and variant (wordings pooled)

| Model | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Avg tokens | Avg seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | C | 20 | 50% | 0% | 100% | 0% | 0% | 0% | 1.00 | 11340 | 18 |
| qwen3.8-27b-thinking | C+R | 20 | 50% | 0% | 100% | 0% | 0% | 0% | 1.10 | 13901 | 23 |

## 2. Own SHACL vs gold on the final answers

Counts of final answers that are not UNSOLVABLE. A false alarm is what C+R is meant to repair.

| Model | Variant | Both pass | False alarm | False accept | Both fail |
|---|---|---|---|---|---|
| qwen3.8-27b-thinking | C | 0 | 0 | 0 | 0 |
| qwen3.8-27b-thinking | C+R | 0 | 0 | 0 | 0 |

## 3. Paired comparisons (same model, wording and problem)

Success in both / only the first / only the second / neither, exact McNemar test on the discordant pairs (indicative: 20 problems per wording).

| Comparison | Pairs | Both | Only first | Only second | Neither | McNemar p |
|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking: C+R vs C | 20 | 10 | 0 | 0 | 10 | 1.000 |
| qwen3.8-27b-thinking: C self-gate vs C gold-gate | 20 | 10 | 0 | 10 | 0 | 0.002 |

## 4. C+R: does the model ask for a revision when its SHACL is wrong?

Per call B reply that refers to an answer graph. The SHACL is wrong on that answer when it disagrees with gold (false alarm or false accept). Requests re-run Loop 1, whose model revises the files, keeps them, or fails its own tests (rejected).

| Model | Replies | Requests | Right requests (SHACL wrong) | Unneeded requests | Missed (SHACL wrong, no request) | Revised / kept / rejected | False alarms removed | False accepts caught | Loop 1 tokens |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 0 | 2 | 0 | 0 | 0 | 0 / 2 / 0 | 0 | 0 | 16580 |

### Shape drift of accepted revisions

| Model | Case | Revision | Rules OK before (Loop 1) | Rules OK after | Rules dropped in the proposal |
|---|---|---|---|---|---|
| - | no accepted revision | | | | |

## 5. Most violated rules

Own SHACL: violations reported in the loop, all rounds. Gold: violations of the final answers under the gold SHACL.

| Model | Variant | Own SHACL (top 5) | Gold, final answers (top 5) |
|---|---|---|---|
| qwen3.8-27b-thinking | C | - | - |
| qwen3.8-27b-thinking | C+R | Answer (1) | - |

## Notes

- H: harmonic mean of the solved rate (solvable) and the detection rate (unsolvable), as in summarize_loop2_ac.py.
- C self-gate vs C gold-gate compares the same model and wording with the Loop 1 shapes of the two gates (`--upper-root`); the gold-gate runs come from run_loop2_ac.sh.
- One Loop 1 run per model: differences between models mix the model and its shapes.
