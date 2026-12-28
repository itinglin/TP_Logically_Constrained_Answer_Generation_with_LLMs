# CHECKLIST

Package built locally on 2026-12-28. Nothing was committed or pushed. The Gemma4-12B folder on origin/main (commit aa9f3202) was read with `git show` and `git ls-tree` only.

## Recomputed numbers

The key numbers were recomputed from the `result.json` and `stats.jsonl` files of the three cells (outcome solved or unsolvable_correct counts as correct; 56 solvable and 28 unsolvable cases; H = 2SU/(S+U)). They agree with `~/tp_final_report.md`, `~/tp_comparison_report.md` and the CSV files. No difference was found.

| Quantity | Own recomputation | Same in the reports |
|---|---|---|
| Test 5 main: correct, S, U, H, false UNSOLVABLE | 43, 16/56, 27/28, 0.4408, 32 | yes |
| Test 5 main: mean rounds, tokens, replies, capped replies | 2.917, 5,249,433, 245, 33 | yes |
| Maki-chat run 1 cell (80 results, 4 missing counted wrong) | 39, 15/56, 24/28, 0.4082, 34 false UNSOLVABLE; 3.013 mean rounds; 5,079,983 tokens | yes |
| Flawed cell | 34, 6/56, 28/28, 0.1935, 39; 3.226 rounds; 6,128,561 tokens; 271 replies; 43 capped | yes |
| Hard and Hardest S, U, correct, false UNSOLVABLE per cell | from result.json plus tier of test5_8_cases.csv | yes |
| Test 5 and Test 8 first and final rows | counted from test5_8_cases.csv: first 6/56, 22/28, H 0.1886; final 16/56, 27/28, H 0.4408 | yes |
| McNemar main against flawed (all 84; Hard), maki against flawed (all 84), main against maki (all 84) | 12 against 3, p 0.0352; Hard 10 against 2, p 0.0386; 9 against 4, p 0.2668; 8 against 4, p 0.3877 | yes |
| Rounds of the solved flawed cases | all six used 5 rounds (main cell: 1 to 5 rounds) | consistent with the report |
| Rerun of the four maki-chat cases | 3 false UNSOLVABLE, 1 invalid solution; 465,684 tokens; merged cell 15/56, 24/28, 39/84, 37 false UNSOLVABLE | rerun log only |
| Test 1 of minicpm5-2b | 5 runs, 8 rounds each, 40 rounds, 28 length stops, 1,316,953 tokens (from test1_rounds.csv); run 3 and 5 files parsed with rdflib | yes |

## Where each README number comes from

| README number | File |
|---|---|
| Test 5 and Test 8 rows of the key-insights table and the tier and wording table | results/minicpm5-2b/plan_d4256deb/test5_8_summary.csv, main_by_tier_wording.csv, main_tokens.csv |
| maki-chat run 1 column | results/minicpm5-2b/extra_makichat_run1/summary.csv, maki_by_tier_wording.csv, maki_tokens.csv |
| Flawed column and McNemar p-values | results/minicpm5-2b/extra_flawed_validator/summary.csv, flawed_by_tier_wording.csv, flawed_tokens.csv, mcnemar_*.csv |
| 26 of 26 Gold-valid replies rejected, 3 of 19 and 7 of 21 in the other cells | extra_flawed_validator/loop_vs_gold_per_reply.csv |
| First reply to final answer: 16 wrong to right, 1 right to wrong; 34 to 32 and 29 to 39 | plan_d4256deb/main_first_to_final.csv, extra_flawed_validator/flawed_first_to_final.csv, test5_8_cases.csv |
| Test 1: 0 of 5 verified, 28 of 40 cut, 1,316,953 tokens | plan_d4256deb/test1_runs.csv, test1_rounds.csv, loop1_experiment.json |
| Run 3 ontology without `owl:` prefix, run 5 files do not parse | validators/minicpm5-2b_run3/Ontology.ttl, minicpm5-2b_run5/*.ttl (own rdflib check) |
| Audits 8/8 and 329/329 (Qwen and maki-chat run 1), 6/8 and 232/329 (maki-chat run 2) | validators/*/evaluation.json, extra_flawed_validator/validator_audit_bundles.csv |
| Gemma4-12B columns | her sprint2/gemma/README.md and results/gemma4-12b/plan_d4256deb/REPORT.md on origin/main (copied, not recomputed) |
| Rerun of four missing cases | extra_makichat_run1/recovered_cases.csv, recovery_raw.zip |

## Facts that could not be verified

- The package was not run again from a clean checkout. The reproduction steps in the README, including where the validator files go, are untested. The scripts write to hard-coded folders under `~/tp_minicpm_results`, which belong to other agents, so I did not run them.
- The `extras.py` command in the README (`--cells main,maki,flawed --compare main:maki,main:flawed,maki:flawed`) is inferred from the names of its output files.
- The Gemma4-12B numbers are copied from her published files. I did not recompute them.
- The earlier family run (commit 4884646, `~/family_minicpm`): the 16,384-token limit and "Loop 2 H = 0 on a different problem set" come from the briefing and were not checked. The experiment.json files there list 34 minicpm5-2b results, all not verified, not 33.
- The cause of the four missing maki-chat cases (interrupted attempts) is not established. Number of workers and start time of that cell are not saved in a result file.
- Why Rule3Shape rejects valid replies in the flawed bundle was not analysed. The comparison report offers a reading of the SHACL file that I did not test.
- The loop-against-Gold categories (`both_pass`, `both_fail`, `false_alarm`) and per-reply counts come from the comparison agent's scripts. I checked only that all six solved flawed cases ran five rounds.
- The rerun of the four cases was started by another agent. From `result.json` I saw temperature 0.7, 5 rounds and the maki-chat run 1 bundle. I did not audit the command line.
- The Gold audit of minicpm5-2b's own runs does not exist (no passing run, no Call C mapping), so no statement about their rules can be made.
- The raw archives differ from the original files in the replacement of the local path and user name. `original.sha256` lists the original digests, but the originals are not shipped.
- `scripts/job1.sh`: the local log path was replaced by `$HOME/tp_analysis/job1.log` before publishing (the only change to the copied script).
- Wall-clock times (for example Test 5 from 23:51 to 02:30) come from the supervisor's chain log and the final report.

## Files

| File | Size in bytes |
|---|---:|
| README.md | 12979 |
| results/minicpm5-2b/extra_flawed_validator/REPORT.md | 7138 |
| results/minicpm5-2b/extra_flawed_validator/attempts.csv | 3542 |
| results/minicpm5-2b/extra_flawed_validator/cases.csv | 41766 |
| results/minicpm5-2b/extra_flawed_validator/disagreements_main_vs_flawed.csv | 1021 |
| results/minicpm5-2b/extra_flawed_validator/disagreements_maki_vs_flawed.csv | 1203 |
| results/minicpm5-2b/extra_flawed_validator/flawed_by_tier_wording.csv | 1428 |
| results/minicpm5-2b/extra_flawed_validator/flawed_first_to_final.csv | 1121 |
| results/minicpm5-2b/extra_flawed_validator/flawed_loop_vs_gold.csv | 736 |
| results/minicpm5-2b/extra_flawed_validator/flawed_problem_level.csv | 85 |
| results/minicpm5-2b/extra_flawed_validator/flawed_rule_violations.csv | 427 |
| results/minicpm5-2b/extra_flawed_validator/flawed_tokens.csv | 679 |
| results/minicpm5-2b/extra_flawed_validator/loop_vs_gold_per_reply.csv | 331 |
| results/minicpm5-2b/extra_flawed_validator/mcnemar_main_vs_flawed_final_all84.csv | 573 |
| results/minicpm5-2b/extra_flawed_validator/mcnemar_main_vs_flawed_first_all84.csv | 566 |
| results/minicpm5-2b/extra_flawed_validator/mcnemar_maki_vs_flawed_final_all84.csv | 572 |
| results/minicpm5-2b/extra_flawed_validator/original.sha256 | 130066 |
| results/minicpm5-2b/extra_flawed_validator/raw.sha256 | 74 |
| results/minicpm5-2b/extra_flawed_validator/raw.zip | 750863 |
| results/minicpm5-2b/extra_flawed_validator/rounds.csv | 70609 |
| results/minicpm5-2b/extra_flawed_validator/summary.csv | 1227 |
| results/minicpm5-2b/extra_flawed_validator/tables_main_maki_flawed.md | 36878 |
| results/minicpm5-2b/extra_flawed_validator/validator_audit_bundles.csv | 488 |
| results/minicpm5-2b/extra_makichat_run1/REPORT.md | 3761 |
| results/minicpm5-2b/extra_makichat_run1/attempts.csv | 3686 |
| results/minicpm5-2b/extra_makichat_run1/cases.csv | 40680 |
| results/minicpm5-2b/extra_makichat_run1/disagreements_main_vs_maki.csv | 1087 |
| results/minicpm5-2b/extra_makichat_run1/failed.json | 75 |
| results/minicpm5-2b/extra_makichat_run1/interrupted_first_replies.csv | 190 |
| results/minicpm5-2b/extra_makichat_run1/maki_by_tier_wording.csv | 1450 |
| results/minicpm5-2b/extra_makichat_run1/maki_first_to_final.csv | 975 |
| results/minicpm5-2b/extra_makichat_run1/maki_loop_vs_gold.csv | 533 |
| results/minicpm5-2b/extra_makichat_run1/maki_problem_level.csv | 79 |
| results/minicpm5-2b/extra_makichat_run1/maki_rule_violations.csv | 396 |
| results/minicpm5-2b/extra_makichat_run1/maki_tokens.csv | 662 |
| results/minicpm5-2b/extra_makichat_run1/mcnemar_main_vs_maki_final_all84.csv | 552 |
| results/minicpm5-2b/extra_makichat_run1/mcnemar_main_vs_maki_final_matched.csv | 554 |
| results/minicpm5-2b/extra_makichat_run1/original.sha256 | 126413 |
| results/minicpm5-2b/extra_makichat_run1/raw.sha256 | 74 |
| results/minicpm5-2b/extra_makichat_run1/raw.zip | 707849 |
| results/minicpm5-2b/extra_makichat_run1/recovered_cases.csv | 291 |
| results/minicpm5-2b/extra_makichat_run1/recovery_original.sha256 | 7040 |
| results/minicpm5-2b/extra_makichat_run1/recovery_raw.sha256 | 83 |
| results/minicpm5-2b/extra_makichat_run1/recovery_raw.zip | 34841 |
| results/minicpm5-2b/extra_makichat_run1/rounds.csv | 62846 |
| results/minicpm5-2b/extra_makichat_run1/summary.csv | 1348 |
| results/minicpm5-2b/plan_d4256deb/REPORT.md | 8936 |
| results/minicpm5-2b/plan_d4256deb/failed.json | 4 |
| results/minicpm5-2b/plan_d4256deb/first_reply_t8.json | 1475 |
| results/minicpm5-2b/plan_d4256deb/generated_rounds.csv | 53178 |
| results/minicpm5-2b/plan_d4256deb/loop1_experiment.json | 1889 |
| results/minicpm5-2b/plan_d4256deb/loop1_original.sha256 | 23081 |
| results/minicpm5-2b/plan_d4256deb/loop1_raw.sha256 | 80 |
| results/minicpm5-2b/plan_d4256deb/loop1_raw.zip | 133755 |
| results/minicpm5-2b/plan_d4256deb/loop1_summary.md | 3765 |
| results/minicpm5-2b/plan_d4256deb/main_by_tier_wording.csv | 1530 |
| results/minicpm5-2b/plan_d4256deb/main_first_to_final.csv | 982 |
| results/minicpm5-2b/plan_d4256deb/main_loop_vs_gold.csv | 449 |
| results/minicpm5-2b/plan_d4256deb/main_problem_level.csv | 79 |
| results/minicpm5-2b/plan_d4256deb/main_rule_violations.csv | 396 |
| results/minicpm5-2b/plan_d4256deb/main_tokens.csv | 645 |
| results/minicpm5-2b/plan_d4256deb/original.sha256 | 119503 |
| results/minicpm5-2b/plan_d4256deb/plan.toml | 2575 |
| results/minicpm5-2b/plan_d4256deb/raw.sha256 | 74 |
| results/minicpm5-2b/plan_d4256deb/raw.zip | 656234 |
| results/minicpm5-2b/plan_d4256deb/source_config_plan_JS_self_owl2shacl_clauses.toml | 1849 |
| results/minicpm5-2b/plan_d4256deb/test1_rounds.csv | 2006 |
| results/minicpm5-2b/plan_d4256deb/test1_runs.csv | 885 |
| results/minicpm5-2b/plan_d4256deb/test5_8_cases.csv | 73087 |
| results/minicpm5-2b/plan_d4256deb/test5_8_summary.csv | 2434 |
| results/minicpm5-2b/plan_d4256deb/test8_assignment.csv | 3547 |
| results/minicpm5-2b/validators/maki-chat_run1/Ontology.ttl | 4453 |
| results/minicpm5-2b/validators/maki-chat_run1/SHACL.ttl | 14236 |
| results/minicpm5-2b/validators/maki-chat_run1/Tests.md | 8883 |
| results/minicpm5-2b/validators/maki-chat_run1/evaluation.json | 998 |
| results/minicpm5-2b/validators/maki-chat_run1/mapping_checked.json | 862 |
| results/minicpm5-2b/validators/maki-chat_run1/mapping_qwen3.8-27b-thinking.json | 720 |
| results/minicpm5-2b/validators/maki-chat_run1/status.json | 467 |
| results/minicpm5-2b/validators/maki-chat_run2/Ontology.ttl | 4694 |
| results/minicpm5-2b/validators/maki-chat_run2/SHACL.ttl | 14220 |
| results/minicpm5-2b/validators/maki-chat_run2/Tests.md | 8617 |
| results/minicpm5-2b/validators/maki-chat_run2/evaluation.json | 1031 |
| results/minicpm5-2b/validators/maki-chat_run2/mapping_checked.json | 862 |
| results/minicpm5-2b/validators/maki-chat_run2/mapping_qwen3.8-27b-thinking.json | 720 |
| results/minicpm5-2b/validators/maki-chat_run2/status.json | 472 |
| results/minicpm5-2b/validators/minicpm5-2b_run3/Ontology.ttl | 4144 |
| results/minicpm5-2b/validators/minicpm5-2b_run3/SHACL.ttl | 9633 |
| results/minicpm5-2b/validators/minicpm5-2b_run3/Tests.md | 53725 |
| results/minicpm5-2b/validators/minicpm5-2b_run3/status.json | 548 |
| results/minicpm5-2b/validators/minicpm5-2b_run5/Ontology.ttl | 4913 |
| results/minicpm5-2b/validators/minicpm5-2b_run5/SHACL.ttl | 7615 |
| results/minicpm5-2b/validators/minicpm5-2b_run5/Tests.md | 8096 |
| results/minicpm5-2b/validators/minicpm5-2b_run5/status.json | 548 |
| results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/Ontology.ttl | 5383 |
| results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/SHACL.ttl | 13923 |
| results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/Tests.md | 11016 |
| results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/evaluation.json | 849 |
| results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/mapping_checked.json | 755 |
| results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/mapping_qwen3.8-27b-thinking.json | 720 |
| results/minicpm5-2b/validators/qwen3.8-27b-thinking_run1/status.json | 478 |
| results/minicpm5-2b/validators/shared_shapes.json | 137 |
| results/minicpm5-2b/validators/shared_shapes_makichat_run1.json | 115 |
| scripts/cell_tables.py | 9183 |
| scripts/check_loop2.py | 2025 |
| scripts/check_tp1.py | 1634 |
| scripts/extras.py | 16468 |
| scripts/job1.sh | 718 |
| scripts/minicpm_plan_tables.py | 13273 |
| scripts/run_flawed.py | 1996 |

## Second commit (repeats and ablation)
- Added `results/minicpm5-2b/extra_repeats/`, `extra_nothink_ablation/`, the validator `minicpm5-2b_nothink_1801_run1` and `scripts/repeats/`, `scripts/ablation/`. Numbers were recomputed from the `result.json` files (S, U, H of all four new cells). The McNemar values in the README are copied from the agents' reports and CSVs and were not recomputed.
- The text files and archives were scanned: no API key text and no `I775013`. The user name in report text and logs was replaced by `<user>`.
- Not run again from a clean checkout.
