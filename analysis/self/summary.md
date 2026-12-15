# Loop 2 on self-gate Loop 1 shapes: C vs C+R

Source: `loop_pipeline\results_self`. 3 complete runs, 60 problem runs. Setting: Hard, Loop 1 with the self-test gate (no gold knowledge), fixed naming, one Loop 1 run per model, Loop 2 at most 5 rounds, temperature 0.7.

## 0. Loop 1 shapes (self-test gate)

Rules OK = rules the gold judge accepts (evaluate_shapes.py, held-out seeds, no feedback).

| Model | Loop 1 run | Verified | Rounds | Rules OK (gold) | Rules not OK |
|---|---|---|---|---|---|
| qwen3.8-27b | `2026-12-07_1602_selfgate_27b_r1` | True | 8 | 3/8 | R4 INCOMPLETE, R5 INCOMPLETE, R6 INCOMPLETE, R7 INCOMPLETE, R9 MISSING |
| qwen3.8-27b-short | `2026-12-07_1602_selfgate_short_r1` | True | 3 | 3/8 | R4 INCOMPLETE, R5 INCOMPLETE, R6 INCOMPLETE, R7 INCOMPLETE, R9 MISSING |
| qwen3.8-27b-thinking | `2026-12-07_1602_selfgate_thinking_r1` | True | 5 | 1/8 | R1 INCOMPLETE, R2 INCOMPLETE, R4 INCOMPLETE, R5 INCOMPLETE, R6 INCOMPLETE, R7 INCOMPLETE, R9 MISSING |

## 1. Results per model and variant (wordings pooled)

| Model | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Avg tokens | Avg seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | C+R | 20 | 95% | 90% | 100% | 95% | 80% | 10% | 1.20 | 25558 | 34 |
| qwen3.8-27b-short | C+R | 20 | 100% | 100% | 100% | 100% | 90% | 10% | 1.10 | 26362 | 36 |
| qwen3.8-27b-thinking | C+R | 20 | 100% | 100% | 100% | 100% | 100% | 0% | 1.00 | 13980 | 30 |

## 2. Own SHACL vs gold on the final answers

Counts of final answers that are not UNSOLVABLE. A false alarm is what C+R is meant to repair.

| Model | Variant | Both pass | False alarm | False accept | Both fail |
|---|---|---|---|---|---|
| qwen3.8-27b | C+R | 9 | 0 | 0 | 0 |
| qwen3.8-27b-short | C+R | 10 | 0 | 0 | 0 |
| qwen3.8-27b-thinking | C+R | 10 | 0 | 0 | 0 |

## 3. Paired comparisons (same model, wording and problem)

Success in both / only the first / only the second / neither, exact McNemar test on the discordant pairs (indicative: 20 problems per wording).

| Comparison | Pairs | Both | Only first | Only second | Neither | McNemar p |
|---|---|---|---|---|---|---|

## 4. C+R: does the model ask for a revision when its SHACL is wrong?

Per call B reply that refers to an answer graph. The SHACL is wrong on that answer when it disagrees with gold (false alarm or false accept). Requests re-run Loop 1, whose model revises the files, keeps them, or fails its own tests (rejected).

| Model | Replies | Requests | Right requests (SHACL wrong) | Unneeded requests | Missed (SHACL wrong, no request) | Revised / kept / rejected | False alarms removed | False accepts caught | Loop 1 tokens |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.8-27b | 9 | 17 | 0 | 3 | 0 | 3 / 14 / 0 | 0 | 0 | 221078 |
| qwen3.8-27b-short | 11 | 17 | 0 | 5 | 0 | 8 / 9 / 0 | 0 | 0 | 246720 |
| qwen3.8-27b-thinking | 10 | 4 | 0 | 0 | 0 | 1 / 3 / 0 | 0 | 0 | 36740 |

### Shape drift of accepted revisions

| Model | Case | Revision | Rules OK before (Loop 1) | Rules OK after | Rules dropped in the proposal |
|---|---|---|---|---|---|
| qwen3.8-27b | hard_001_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b | hard_007_pv1 | 2 | 3 | 3/8 | - |
| qwen3.8-27b | hard_017_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_001_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_002_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_006_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_007_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_008_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_013_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_014_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-short | hard_016_pv1 | 1 | 3 | 3/8 | - |
| qwen3.8-27b-thinking | hard_013_pv1 | 1 | 1 | 1/8 | - |

## 5. Most violated rules

Own SHACL: violations reported in the loop, all rounds. Gold: violations of the final answers under the gold SHACL.

| Model | Variant | Own SHACL (top 5) | Gold, final answers (top 5) |
|---|---|---|---|
| qwen3.8-27b | C+R | - | - |
| qwen3.8-27b-short | C+R | Given facts (12) | - |
| qwen3.8-27b-thinking | C+R | - | - |

## Notes

- H: harmonic mean of the solved rate (solvable) and the detection rate (unsolvable), as in summarize_loop2_ac.py.
- C self-gate vs C gold-gate compares the same model and wording with the Loop 1 shapes of the two gates (`--upper-root`); the gold-gate runs come from run_loop2_ac.sh.
- One Loop 1 run per model: differences between models mix the model and its shapes.
