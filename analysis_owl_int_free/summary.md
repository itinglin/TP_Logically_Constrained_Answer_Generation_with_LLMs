# Loop 2 on self-gate Loop 1 shapes: C vs C+R

Source: `loop_pipeline\results_owl_int_free`. 18 complete runs, 360 problem runs. Setting: Hard, Loop 1 with the self-test gate (no gold knowledge), fixed naming, one Loop 1 run per model, Loop 2 at most 5 rounds, temperature 0.7.

## 0. Loop 1 shapes (self-test gate)

Rules OK = rules the gold judge accepts (evaluate_shapes.py, held-out seeds, no feedback).

| Model | Loop 1 run | Verified | Rounds | Rules OK (gold) | Rules not OK |
|---|---|---|---|---|---|
| maki-chat | `2026-12-09_2339_owl_free_1209_int_r1` | True | 7 | not evaluated | - |
| qwen3.8-27b-thinking | `2026-12-09_2339_owl_free_1209_int_r1` | True | 11 | not evaluated | - |

## 1. Results per model and variant (wordings pooled)

| Model | Variant | n | Success | Solved | Detected | H | Round-1 solved | Rescued | Avg rounds | Avg tokens | Avg seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| maki-chat | C | 120 | 47% | 0% | 93% | 0% | 0% | 0% | 1.28 | 18478 | 70 |
| maki-chat | C+R | 60 | 50% | 0% | 100% | 0% | 0% | 0% | 1.10 | 31307 | 138 |
| qwen3.8-27b-thinking | C | 120 | 50% | 0% | 100% | 0% | 0% | 0% | 1.02 | 11468 | 58 |
| qwen3.8-27b-thinking | C+R | 60 | 50% | 0% | 100% | 0% | 0% | 0% | 1.03 | 12307 | 81 |

## 2. Own SHACL vs gold on the final answers

Counts of final answers that are not UNSOLVABLE. A false alarm is what C+R is meant to repair.

| Model | Variant | Both pass | False alarm | False accept | Both fail |
|---|---|---|---|---|---|
| maki-chat | C | 0 | 0 | 0 | 0 |
| maki-chat | C+R | 0 | 0 | 0 | 0 |
| qwen3.8-27b-thinking | C | 0 | 0 | 0 | 0 |
| qwen3.8-27b-thinking | C+R | 0 | 0 | 0 | 0 |

## 3. Paired comparisons (same model, wording and problem)

Success in both / only the first / only the second / neither, exact McNemar test on the discordant pairs (indicative: 20 problems per wording).

| Comparison | Pairs | Both | Only first | Only second | Neither | McNemar p |
|---|---|---|---|---|---|---|
| maki-chat: C+R vs C | 60 | 29 | 1 | 0 | 30 | 1.000 |
| maki-chat: C self-gate vs C gold-gate | 120 | 56 | 0 | 58 | 6 | 0.000 |
| qwen3.8-27b-thinking: C+R vs C | 60 | 30 | 0 | 0 | 30 | 1.000 |
| qwen3.8-27b-thinking: C self-gate vs C gold-gate | 120 | 60 | 0 | 60 | 0 | 0.000 |

## 4. C+R: does the model ask for a revision when its SHACL is wrong?

Per call B reply that refers to an answer graph. The SHACL is wrong on that answer when it disagrees with gold (false alarm or false accept). Requests re-run Loop 1, whose model revises the files, keeps them, or fails its own tests (rejected).

| Model | Replies | Requests | Right requests (SHACL wrong) | Unneeded requests | Missed (SHACL wrong, no request) | Revised / kept / rejected | False alarms removed | False accepts caught | Loop 1 tokens |
|---|---|---|---|---|---|---|---|---|---|
| maki-chat | 0 | 41 | 0 | 0 | 0 | 14 / 23 / 4 | 0 | 0 | 897382 |
| qwen3.8-27b-thinking | 0 | 1 | 0 | 0 | 0 | 0 / 1 / 0 | 0 | 0 | 8312 |

### Shape drift of accepted revisions

| Model | Case | Revision | Rules OK before (Loop 1) | Rules OK after | Rules dropped in the proposal |
|---|---|---|---|---|---|
| maki-chat | hard_005_pv1 | 1 | n/a | not evaluated | - |
| maki-chat | hard_009_pv1 | 1 | n/a | not evaluated | - |
| maki-chat | hard_019_pv1 | 2 | n/a | not evaluated | - |
| maki-chat | hard_005_pv2c | 1 | n/a | not evaluated | - |
| maki-chat | hard_018_pv2c | 1 | n/a | not evaluated | - |
| maki-chat | hard_019_pv2c | 1 | n/a | not evaluated | - |
| maki-chat | hard_001_pv3b | 1 | n/a | not evaluated | - |
| maki-chat | hard_002_pv3b | 1 | n/a | not evaluated | - |
| maki-chat | hard_004_pv3b | 1 | n/a | not evaluated | - |
| maki-chat | hard_005_pv3b | 1 | n/a | not evaluated | - |
| maki-chat | hard_010_pv3b | 1 | n/a | not evaluated | - |
| maki-chat | hard_012_pv3b | 1 | n/a | not evaluated | - |
| maki-chat | hard_014_pv3b | 1 | n/a | not evaluated | - |
| maki-chat | hard_016_pv3b | 1 | n/a | not evaluated | - |

## 5. Most violated rules

Own SHACL: violations reported in the loop, all rounds. Gold: violations of the final answers under the gold SHACL.

| Model | Variant | Own SHACL (top 5) | Gold, final answers (top 5) |
|---|---|---|---|
| maki-chat | C | n9923b685c95246239ec9e9011cbd3900b12 (33), n3994dfc2cbb84d318ade793420a97b58b12 (14), n9923b685c95246239ec9e9011cbd3900b15 (13), n4bbb8cd035314cb1aaa92234d6c4aca0b15 (11), n9923b685c95246239ec9e9011cbd3900b21 (8) | - |
| maki-chat | C+R | n6a0f570177ea40f581e392392caae3d3b21 (1) | - |
| qwen3.8-27b-thinking | C | - | - |
| qwen3.8-27b-thinking | C+R | Shape_Rule4 (1) | - |

## Notes

- H: harmonic mean of the solved rate (solvable) and the detection rate (unsolvable), as in summarize_loop2_ac.py.
- C self-gate vs C gold-gate compares the same model and wording with the Loop 1 shapes of the two gates (`--upper-root`); the gold-gate runs come from run_loop2_ac.sh.
- One Loop 1 run per model: differences between models mix the model and its shapes.

## Ignored folders

- `loop_pipeline\results_owl_int_free\maki-chat\2026-12-11_091312_revision_shacl_ezowerg4` (3 cases)
- `loop_pipeline\results_owl_int_free\qwen3.8-27b-thinking\2026-12-11_091312_revision_shacl_va20h745` (5 cases)
