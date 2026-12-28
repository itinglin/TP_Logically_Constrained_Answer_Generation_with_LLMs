# Repeats report: how stable are the minicpm5-2b Loop 2 results? (n = 2 runs per cell)

Written by the repeats agent, 2026-12-28. All numbers come from saved files (`~/tp_minicpm_results/repeats/*.csv`, produced offline by `~/tp_repeats/repeats_tables.py` and `problem_level.py`, which reuse `~/tp_analysis/extras.py` and `cell_tables.py` unchanged). Nothing was corrected by hand. No prompt, TOML, pipeline code or Loop 2 setting was changed; the finished folders t5_standard and x5_flawed_makichat_run2 were not touched.

**Important: there are only two runs per cell. Both values are shown. A range of two values is not a confidence interval and no interval is claimed.**

## 1. What ran

| | Run 1 (existing) | Run 2 (new, this report) |
|---|---|---|
| Main cell (qwen3.8-27b-thinking SHACL, path in shared_shapes.json) | t5_standard | job R1: `loop_pipeline/results_test_plan/x8_repeat_main/minicpm5-2b/shared` |
| Flawed cell (maki-chat test 1 run 2 bundle, `--allow-unverified`) | x5_flawed_makichat_run2 | job R2: `.../x8_repeat_flawed/minicpm5-2b/shared` |

- Settings identical to run 1: module generated_shacl_loop, `--shape-gate self --naming free --difficulty Hard --max-rounds 5 --max-tokens 32768 --defer-gold --loop-mapping none` (+ `--allow-unverified` for the flawed cell), temperature 0.7 (checked on every result.json by cell_tables.py), 84 cases (42 problems x pv1/pv3b; 56 solvable, 28 unsolvable). Dry-run comparison of the first case's command: the only differing token is `--output-dir`. Scored with `rescore_loop2.py` and that bundle's `mapping_qwen3.8-27b-thinking.json`.
- Difference in execution only: 3 workers instead of 4 (shared MAKI server), driver `~/tp_repeats/run_repeat.py` (a copy of run_flawed.py logic).
- Both jobs finished: 84 of 84 results each, failed.json empty (0 technical failures), score exit 0 (20:44 and 20:47).

### Operational problems in run 2 (no effect on the protocol, but read the caveat)
- The laptop went to sleep three times (14:00-16:15 reported by Windows, lid closed 16:47-17:56 and 18:38-20:02; also earlier, 11:00 onward, with no activity). After each wake-up the network (DNS) was down for some minutes: running cases died with `getaddrinfo failed` / `APIConnectionError`, and started cases died with 0 replies, which used up the 2 attempts per case. A keep-awake process does not help against a lid close.
- Fix (operational only): at 18:04 I stopped my own jobs and restarted them with a driver that waits for DNS before every attempt and allows up to 8 attempts per case (same command, same folder, cases with a result are skipped). Because of this a case can have several attempt folders; only the first attempt that **completed** (has result.json) is counted, each as one fresh episode from round 1. Attempts without result: main 52 folders (10 with at least one reply, 42 with none), flawed 47 (7 and 40); wasted tokens 516,414 and 401,829 (in `*_tokens.csv`).
- Caveat: in run 2 there were also 11 (main) and 8 (flawed) `APITimeoutError`s (run 1: 1 and 0). Timeouts after a wake-up are probably sleep-related, but an attempt killed by a timeout is not purely random (very long generations are more likely to time out) and was replaced by a fresh attempt. This could lower the capped share and tokens in run 2 slightly; I cannot quantify it.
- Mistake I made: a regex edit of `~/tp_jobs.md` overwrote the status line of job 4 (ablation agent) at about 20:55; I restored it to RUNNING with a note. The owner should set the real status.

## 2. Results per cell (final answers, gold-scored)

S = solved solvable cases (of 56), U = unsolvable cases correctly detected (of 28), H = harmonic mean of S and U, FU = false UNSOLVABLE answers on solvable cases (final), tokens = tokens per completed episode, capped = replies cut at the 32,768 limit / all replies. Source: `summary_per_cell.csv`.

| Cell / run | S | U | H | FU | rounds | tokens/ep | capped |
|---|---|---|---|---|---|---|---|
| main run 1 | 16/56 (0.286) | 27/28 (0.964) | 0.441 | 32 | 2.917 | 62,493 | 33/245 (0.135) |
| main run 2 | 14/56 (0.250) | 28/28 (1.000) | 0.400 | 35 | 2.952 | 62,142 | 31/248 (0.125) |
| flawed run 1 | 6/56 (0.107) | 28/28 | 0.194 | 39 | 3.226 | 72,959 | 43/271 (0.159) |
| flawed run 2 | 8/56 (0.143) | 28/28 | 0.250 | 41 | 3.024 | 62,135 | 19/254 (0.075) |

By tier (Hard: 20 solvable + 10 unsolvable; Hardest: 36 + 18):

| Cell / run | tier | S | U | H | FU | rounds | tokens/ep | capped |
|---|---|---|---|---|---|---|---|---|
| main r1 | Hard | 14/20 | 10/10 | 0.824 | 3 | 2.667 | 43,977 | 2/80 (0.025) |
| main r2 | Hard | 13/20 | 10/10 | 0.788 | 4 | 3.000 | 51,764 | 4/90 (0.044) |
| flawed r1 | Hard | 6/20 | 10/10 | 0.462 | 7 | 3.533 | 68,336 | 9/106 (0.085) |
| flawed r2 | Hard | 8/20 | 10/10 | 0.571 | 7 | 3.833 | 70,562 | 5/115 (0.043) |
| main r1 | Hardest | 2/36 | 17/18 | 0.105 | 29 | 3.056 | 72,780 | 31/165 (0.188) |
| main r2 | Hardest | 1/36 | 18/18 | 0.054 | 31 | 2.926 | 67,908 | 27/158 (0.171) |
| flawed r1 | Hardest | 0/36 | 18/18 | 0.000 | 32 | 3.056 | 75,527 | 34/165 (0.206) |
| flawed r2 | Hardest | 0/36 | 18/18 | 0.000 | 34 | 2.574 | 57,454 | 14/139 (0.101) |

By wording (each 28 solvable + 14 unsolvable):

| Cell / run | wording | S | U | H | FU | rounds | tokens/ep | capped |
|---|---|---|---|---|---|---|---|---|
| main r1 | pv1 | 7/28 | 14/14 | 0.400 | 20 | 2.952 | 60,542 | 16/124 (0.129) |
| main r2 | pv1 | 6/28 | 14/14 | 0.353 | 19 | 3.143 | 62,665 | 20/132 (0.152) |
| flawed r1 | pv1 | 4/28 | 14/14 | 0.250 | 20 | 3.286 | 78,055 | 30/138 (0.217) |
| flawed r2 | pv1 | 4/28 | 14/14 | 0.250 | 23 | 2.976 | 60,522 | 10/125 (0.080) |
| main r1 | pv3b | 9/28 | 13/14 | 0.478 | 12 | 2.881 | 64,444 | 17/121 (0.140) |
| main r2 | pv3b | 8/28 | 14/14 | 0.444 | 16 | 2.762 | 61,620 | 11/116 (0.095) |
| flawed r1 | pv3b | 2/28 | 14/14 | 0.133 | 19 | 3.167 | 67,863 | 13/133 (0.098) |
| flawed r2 | pv3b | 4/28 | 14/14 | 0.250 | 18 | 3.071 | 63,748 | 9/129 (0.070) |

First reply only (before any feedback), H: main 0.189 and 0.189; flawed 0.131 and 0.219 (`summary_per_cell.csv`, first_reply_H). Rule violations, first-to-final transitions, loop-vs-gold and problem-level tables per run: `{main,flawed}_run{1,2}_*.csv`.

## 3. Run-to-run agreement per case (run 1 vs run 2 of the same cell)

Source: `agreement_*_run1_vs_run2_final.csv`, `case_changes_*.csv` (list of the changed cases), `mcnemar_*_run1_vs_run2_final_matched.csv` (no technical failures, so matched = all 84).

| Cell | same correctness | changed | wrong -> right | right -> wrong | right in both | wrong in both | exact McNemar p |
|---|---|---|---|---|---|---|---|
| main | 77/84 (91.7%) | 7 | 3 | 4 | 39 | 38 | 1.00 |
| flawed | 70/84 (83.3%) | 14 | 8 | 6 | 28 | 42 | 0.79 |

- Main: 6 of the 7 changes are solvable cases (2 up, 4 down), 1 unsolvable case went from wrong to right (27 -> 28). Of the 18 solvable episodes solved in at least one run, 12 were solved in both: the solved set is largely reproducible.
- Flawed: all 14 changes are Hard-tier solvable cases (8 up, 6 down); the 28 unsolvable and all 36 Hardest solvable episodes are identical in both runs. Of the 14 solvable episodes solved in at least one run, **none** was solved in both: the 6 and 8 successes are different cases each time.
- Neither McNemar test shows a systematic shift between the runs (main 4 vs 3, flawed 6 vs 8 discordant cases). With so few discordant pairs the test has little power: "no significant difference" is not proof of equality.

## 4. Pooled over the two runs (two values and range, not a CI)

Source: `pooled_two_runs.csv`. "Mean" = mean of the two run values (H computed per run, then averaged); `H_of_pooled_counts` is H of the summed counts (112 solvable / 56 unsolvable episodes) and differs by at most 0.001.

| Cell | scope | S (r1, r2; mean) | U (r1, r2; mean) | H (r1, r2; mean) | FU r1, r2 |
|---|---|---|---|---|---|
| main | all | 0.286, 0.250; 0.268 | 0.964, 1.000; 0.982 | 0.441, 0.400; 0.420 | 32, 35 |
| flawed | all | 0.107, 0.143; 0.125 | 1.000, 1.000; 1.000 | 0.194, 0.250; 0.222 | 39, 41 |
| main | Hard | 0.700, 0.650; 0.675 | 1.0; 1.0 | 0.824, 0.788; 0.806 | 3, 4 |
| flawed | Hard | 0.300, 0.400; 0.350 | 1.0; 1.0 | 0.462, 0.571; 0.516 | 7, 7 |
| main | Hardest | 0.056, 0.028; 0.042 | 0.944, 1.000; 0.972 | 0.105, 0.054; 0.079 | 29, 31 |
| flawed | Hardest | 0.000, 0.000 | 1.0; 1.0 | 0.000, 0.000 | 32, 34 |

Run-to-run range of H: main 0.400-0.441 (width 0.041), flawed 0.194-0.250 (width 0.056); on the Hard tier alone the flawed cell moves 0.462-0.571 (width 0.109). So the noise on overall H seen here is about 0.04-0.06 for two runs; this is a small sample and the true spread may be larger.

## 5. Main vs flawed validator, repeated

Paired by (case, wording), final answers. Sources: `mcnemar_main_vs_flawed_run{1,2}_final_matched.csv`, `main_vs_flawed_both_runs_combined.csv`, `main_vs_flawed_problem_level_both_runs.csv`.

| Comparison | correct main vs flawed | only main / only flawed | exact p (two-sided) |
|---|---|---|---|
| Run 1 (the earlier test, reproduced from files) | 43 vs 34 | 12 / 3 | 0.035 |
| Run 2 | 42 vs 36 | 8 / 2 | 0.109 |
| Run 2, solvable only | 14 vs 8 | 8 / 2 | 0.109 |
| Run 2, Hard tier | 23 vs 18 | 7 / 2 | 0.180 |
| Run 2, Hardest tier | 19 vs 18 | 1 / 0 | 1.000 |

Both runs combined, two ways of pairing (how exactly):
1. **By case (84 cases), sign test.** For each (case, wording) count the correct runs out of 2 under each validator; compare the counts; cases with equal counts are dropped. Result: main better in 16 cases, flawed better in 5, equal in 63; exact sign test p = 0.027. Solvable only 16 vs 4 (p = 0.012); Hard tier 13 vs 4 (p = 0.049); Hardest 3 vs 1 (p = 0.625); unsolvable 0 vs 1 (p = 1.0).
2. **By problem (42 problems, both wordings and both runs summed, i.e. 4 episodes per problem per cell), sign test.** Main better in 9 problems, flawed better in 2, equal in 31; p = 0.065 (more conservative, because the two wordings of one problem are not independent). Solvable problems 9 vs 1 (p = 0.0215); Hard 7 vs 1 (p = 0.070); Hardest 2 vs 1 (p = 1.0).
- Also in the CSV, for completeness only: stacking run 1 and run 2 as 168 pairs gives 20 vs 5 (p = 0.004). I do not rely on it, because the two runs of one case are not independent, so that p is too optimistic.
- No correction for the many scopes tested; sub-scope p-values are exploratory.

## 6. Interpretation (honest)

- **Does the validator effect repeat? The direction repeats, the size is smaller the second time, and the evidence is moderate.** Main beats flawed in both runs (S 16 vs 6, then 14 vs 8; H 0.441 vs 0.194, then 0.400 vs 0.250). Run 2 alone is not significant (p = 0.109); both runs combined give p = 0.027 by case and 0.065 by problem. The effect sits entirely in solvable cases of the Hard tier; on the Hardest tier both validators give nearly nothing (S 2/36 and 1/36 vs 0/36 twice), and unsolvable detection is ~100% for both, so the validator does not change U. Wording: pv3b shows the larger gap in run 1 (S 9 vs 2), less in run 2 (8 vs 4).
- **The "flawed" successes are not reproducible, the main ones largely are.** Main: 12 of 18 solved solvable episodes were solved in both runs. Flawed: 0 of 14. So with the flawed validator the few solved cases look like chance hits, with the good validator they look more like cases the model can really do (this is my reading of the two runs; n = 2).
- **The earlier token/capped-share difference did not repeat.** Run 1 flawed used 72,959 tokens/episode and 15.9% capped replies vs 62,493 and 13.5% for main. In run 2 they are 62,135 and 7.5% vs 62,142 and 12.5%. Treat any statement that the flawed validator costs more tokens as unsupported (caveat: timeouts in run 2, section 1). Mean rounds are 2.92/2.95 (main) and 3.23/3.02 (flawed).
- **Noise on H:** about 0.04 (main) and 0.06 (flawed) between two runs overall, up to 0.11 on the Hard tier of the flawed cell. Differences in H smaller than about 0.1 between single runs should not be interpreted.
- **False UNSOLVABLE** remains the dominant error in all four runs (32, 35, 39, 41 of 56 solvable cases ended with a wrong UNSOLVABLE), and is stable between runs.
- Limits: n = 2 per cell; one problem set; one answering model; run 2 had interrupted and repeated attempts (section 1); the exact tests treat the 84 episodes as independent although each problem appears with two wordings.

## 7. Files

- Tables and CSVs: `~/tp_minicpm_results/repeats/` (cell tables `main_run1/2_*`, `flawed_run1/2_*`; `x8_repeat_main/` and `x8_repeat_flawed/` with cases.csv, rounds.csv, attempts.csv, summary.csv from cell_tables.py; `tables_repeats.md`; scripts in `repeats/scripts/`; logs and failed.json in `repeats/logs/`).
- Job logs: `~/tp_repeats/jobR1.log`, `jobR2.log`; step log `~/tp_notes_repeats.md`; registry blocks "job R1" and "job R2" in `~/tp_jobs.md`.
- Raw results: `~/tp_minicpm/loop_pipeline/results_test_plan/x8_repeat_main/` and `x8_repeat_flawed/` (not zipped, not hashed).
