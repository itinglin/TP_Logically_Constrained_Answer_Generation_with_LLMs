# Ablation report: minicpm5-2b with its own validator, thinking OFF in Loop 1 only (written 2026-12-28 21:30)

This is an ABLATION. It is not part of the pipeline test plan (commit d4256deb). The plan's results (t5_standard, t5_standard_makichat_shacl, x5_flawed_makichat_run2, t8_own_shapes, shared_shapes*.json, ~/tp_minicpm_results/ before this work) were not touched. Every number comes from saved files; nothing was corrected by hand. Job log: ~/tp_jobs.md (jobs 2, 3, 4), step log: ~/tp_notes_ablation.md. Copies of tables and scripts: ~/tp_minicpm_results/ablation/.

## 1. Task A: recovery of the 4 missing cases of t5_standard_makichat_shacl (job 2, DONE)
What: fi_020_pv1, fi_020_pv3b, fi_023_pv1, fi_023_pv3b, rerun with exactly the test 5 settings (same command as run_test_plan.command, --max-tokens 32768, 5 rounds, defer-gold, loop-mapping none) and the maki-chat test 1 run 1 bundle. New folder loop_pipeline/results_test_plan/x5_makichat_recovery/minicpm5-2b/shared (4 result.json, failed.json empty). Scored with rescore_loop2.py and that bundle's mapping_qwen3.8-27b-thinking.json. The original cell folder was not changed (the supplement is a separate table, like the teammate's recovery).
Result of the 4 cases: all four are solvable cases and all four are wrong: fi_020_pv1 UNSOLVABLE (false), fi_020_pv3b a solution that gold rejects ("failed"), fi_023_pv1 UNSOLVABLE (false), fi_023_pv3b UNSOLVABLE (false).

| cell | solved (of 56) | unsolvable detected (of 28) | H | false UNSOLVABLE | episodes with result | mean rounds | mean tokens per case | capped replies |
|---|---|---|---|---|---|---|---|---|
| original, as is (4 cases counted wrong) | 15 | 24 | 0.408 | 34 | 80 | 3.013 | 63,500 | 22 of 241 (9.1%) |
| with the 4 recovered cases added | 15 | 24 | 0.408 | 37 | 84 | 3.060 | 66,020 | 27 of 257 (10.5%) |

So the headline numbers of the maki-chat cell (S, U, H) do not change: the 4 missing cases were wrong under the plan rule and are wrong when actually run. Only false UNSOLVABLE (+3), rounds and tokens change. Source: ~/tp_minicpm_results/ablation/taskA_supplement.txt (script supplement_taskA.py). Note: maki-chat cell comparisons below use the original cell, as the plan rule counts it.

## 2. Task B: own validator of minicpm5-2b, thinking off in Loop 1 only
### Setup and the one difference
- Separate worktree C:\Users\<user>\tp_minicpm_nothink (branch modelfamily/minicpm5-2b-nothink from d4256deb; the only git change; no commit, no push). Own venv.
- Patch (3 lines, in call_llm of Shape synthesis loop/shape_loop.py, the only chat call of Loop 1 with the answering model; the call C mapping model qwen3.8-27b-thinking goes through mapping_call.py and is unchanged): if LOOP1_NO_THINK=1 and the model is minicpm5-2b, the request gets extra_body={"chat_template_kwargs": {"enable_thinking": False}}. Saved as ~/tp_minicpm_results/ablation_nothink.patch (identical to `git diff` of the worktree). Never applied to C:\Users\<user>\tp_minicpm (git status there: 0 modified files).
- Everything else as the plan: same prompts, gates, 8 rounds, temperature 0.2, max tokens 32768, free naming, Hard, tag tp1, JS condition (self gate), 5 runs, gold check (--behaviour-only) with qwen3.8-27b-thinking as mapping model.
- Probe (B3, before the real runs; log ~/tp_minicpm_results/ablation/probe_nothink.log): the server accepts the parameter; a real Loop 1 call returned content: round 1 5,672 completion tokens, round 2 7,048, finish_reason stop in both, no thinking text in the reply.
- Loop 2 (job 4) is unchanged: thinking ON for the answering model, same flags as test 5 plus --allow-unverified (see below: the bundle did not pass its own gate, so the loader refuses it without that existing flag).

### B4/B5: Loop 1 test 1, thinking off (job 3, DONE)
Operational notes: the laptop slept 10:56-16:15 and 16:46-17:56 (and later 18:35-20:03); runs lost to APIConnectionError were repeated with the existing --attempts flag (3, then 6). At 18:00 the monitor agent and I restarted job 3 at the same minute; this created a duplicate experiment folder (1802) and a 6th finished run. I killed only my own process tree. The 5 counted runs are the first five by experiment folder order (1045 run1; 1619 run1, run2; 1801 run1, run2); the surplus 6th run (1802 run1) is listed separately, was not gold-scored and is not used. Source: ~/tp_minicpm_results/ablation/loop1_nothink_runs.csv and loop1_plan_vs_nothink.csv.

| | plan, thinking ON (test 1) | ablation, thinking OFF (5 counted runs) |
|---|---|---|
| runs that passed the self gate | 0 of 5 | 0 of 5 |
| runs that passed the gold check | 0 of 5 | 0 of 5 |
| rounds per run | 8 (all 5) | 8 (all 5) |
| replies at the token cap (finish_reason length) | 28 of 40 (70%) | 8 of 40 (20%) |
| completion tokens per reply (mean) | 25,316 | 12,538 |
| tokens per run (total, mean) | 263,391 | 212,909 |

Per run (counted): 1045 run1 8 rounds, 0 capped, stages: format 2, ontology 1, ontology_syntax 5; Ontology.ttl does not parse (BadSyntax). 1619 run1: 8 rounds, 0 capped, ontology_syntax 5, Ontology and SHACL do not parse. 1619 run2: all 8 replies capped at 32,768 tokens, stage format 8, no files. 1801 run1: 8 rounds, 0 capped, last stages ontology/shacl_terms/sparql_syntax; Ontology.ttl and SHACL.ttl both parse (88 and 95 triples). 1801 run2: 8 rounds, 0 capped, format 8 (no files). The 8 capped replies are all in one run (1619 run2); in the other 4 counted runs no reply hit the cap.
Gold check: only 1801 run1 could be scored (the others have no parseable ontology or no files, so no mapping from call C and no scoring): it fails at stage sparql_syntax (invalid SPARQL in :ShelfShape and :BookShape), 0 rules judged OK. Reading: switching thinking off removes most of the token-cap failures (70% to 20%) and halves the tokens per reply, but does not make the model produce a SHACL file that passes its own gate: the failures move from "ran out of tokens while thinking" to "wrote files with syntax errors / wrong format".

### B6: choice of the validator
(a) no run passed both gates: none. (b) the parseable run with the best gold result: the only candidate among the 5 counted runs is 1801 run1 (parseable ontology and SHACL, gold: failed at sparql_syntax, 0 of the rules judged OK; all other counted runs are unparseable or have no files). It is used as is, no file edited by hand. Bundle: tp_minicpm_nothink/Shape synthesis loop/results/2026-12-28_1801_tp1_JS_minicpm5-2b/minicpm5-2b/Hard/run1/final, used with --allow-unverified (bundle verified=false). Important about its quality: its ontology does not declare :Book, :Shelf, :Topic, :Series (24 ontology problems in the gold check; mapping from call C maps terms to undeclared classes), and its SHACL contains invalid SPARQL. In Loop 2 the SHACL check never reported "conforms" for any reply (loop_conforms is False for all 279 replies); 70 of the 128 replies that were not an UNSOLVABLE claim got the feedback "SHACL runtime error" (pySHACL: pre-bound variables in a nested SELECT). So this validator cannot confirm a correct answer, and its feedback is mostly noise. It is a faithful analogue of "best failed attempt", not a good validator.

### B7: Loop 2 with this validator, all 84 cases (job 4, DONE)
Output: ~/tp_minicpm/loop_pipeline/results_test_plan/x6_own_nothink_validator/minicpm5-2b/shared (84 result.json, failed.json empty), scored with rescore_loop2.py and the bundle's mapping_qwen3.8-27b-thinking.json (score exit 0). The first pass finished 80/84; 4 cases (fi_006_pv3b, fi_011_pv3b, fi_012_pv1, fi_012_pv3b) had their first attempt interrupted by a laptop sleep and the second died at wake-up, so job 4 was restarted with ATTEMPTS=4 (tp.ATTEMPTS, same mechanism as the --attempts flag) for these 4 only. A probe case fi_001_pv1 was run earlier into x6_probe (not used).

### B8: results, all cells (final answer, 84 cases; S of 56 solvable, U of 28 unsolvable; H = harmonic mean of S/56 and U/28)
Sources: ~/tp_minicpm_results/ablation/{main,maki,flawed,own}_by_tier_wording.csv, *_tokens.csv, *_loop_vs_gold.csv, tables_main_maki_flawed_own.md; own cell cases/rounds in ablation/x6_own_nothink_validator/.

| cell | validator | solved | detected | H | false UNSOLVABLE | mean rounds | mean tokens / case | capped replies |
|---|---|---|---|---|---|---|---|---|
| main (t5_standard) | qwen3.8-27b-thinking run1, passed both gates | 16 | 27 | 0.441 | 32 | 2.92 | 62,493 | 33 of 245 (13.5%) |
| maki (t5_standard_makichat_shacl, original cell) | maki-chat run1, passed both gates | 15 | 24 | 0.408 | 34 | 3.01 (80 cases) | 63,500 (80 cases) | 22 of 241 (9.1%) |
| flawed (x5_flawed_makichat_run2) | maki-chat run2, failed own gate | 6 | 28 | 0.194 | 39 | 3.23 | 72,959 | 43 of 271 (15.9%) |
| own (x6_own_nothink_validator) | minicpm5-2b own, thinking off in Loop 1, failed both gates | 10 | 28 | 0.303 | 40 | 3.32 | 61,475 | 28 of 279 (10.0%) |

Own cell in detail: first reply S 3/56, U 25/28, H 0.101; final S 10/56, U 28/28, H 0.303. pv1 4/28 solved, pv3b 6/28. Tier: Hard 10 of 20 solvable solved (H 0.667), Hardest 0 of 36 solved (all 18 unsolvable detected). Outcomes of the 56 solvable cases: 10 solved, 40 false UNSOLVABLE, 3 invalid solutions at the end (2 gold violations, 1 identity failure), 3 without a usable final answer (1 missing answer, 2 parse failures). First to final: 10 cases wrong to right, 0 right to wrong; false UNSOLVABLE answers rise from 30 (first replies) to 40 (final). Loop vs gold: 10 false alarms (the loop rejected an answer that gold accepts), 6 both fail; 9 episodes had a gold-valid reply before the last round but continued (the validator never accepts). 15 of 84 episodes had a capped reply; first replies capped: 6 (main 15, maki 8, flawed 14).

Exact McNemar tests, final answers (own = B). Discordant pairs: main-only right / own-only right; matched = cases with a result in both cells; p two-sided exact.
| comparison | all 84 | solvable (56) | unsolvable (28) | Hard (30) | Hardest (54) |
|---|---|---|---|---|---|
| main vs own | 8 vs 3, p 0.227 (43 vs 38 correct) | 8 vs 2, p 0.109 | 0 vs 1, p 1.0 | 6 vs 2, p 0.289 | 2 vs 1, p 1.0 |
| maki (original) vs own | 6 vs 5, p 1.0 (39 vs 38) | 6 vs 1, p 0.125 | 0 vs 4, p 0.125 | 6 vs 1, p 0.125 | 0 vs 4, p 0.125 |
| flawed vs own | 2 vs 6, p 0.289 (34 vs 38) | 2 vs 6, p 0.289 | 0 vs 0, p 1.0 | 2 vs 6, p 0.289 | 0 vs 0, p 1.0 |
Problem level (sign test on correct wordings per problem, ties dropped): main vs own p 0.344, maki vs own p 1.0, flawed vs own p 0.453. For the maki comparison with the 80 matched cases the numbers are the same except n (80 instead of 84): see mcnemar_maki_vs_own_final_matched.csv. No comparison reaches p < 0.05.

## 3. What this ablation shows and does not show
Shows:
- With thinking off, Loop 1 of minicpm5-2b needs about half the tokens per reply and the share of replies that end at the token cap falls from 70% to 20% (8 of 40, all in one run). The cap problem of the plan's test 1 is largely a thinking-length problem.
- It still gets 0 of 5 runs through its own gate and 0 of 5 through the gold check: the output has format, Turtle syntax and SPARQL errors (stages format, ontology_syntax, sparql_syntax). Thinking off does not make this model a validator author on this task.
- A validator that cannot accept anything (never conforms) and returns mostly runtime-error feedback is, in Loop 2, about as useful as a broken one: the own cell (S 10/56, H 0.303) sits between the flawed maki-chat validator (S 6/56, H 0.194) and the two good validators (S 15 to 16/56, H 0.41 to 0.44). It never answered UNSOLVABLE wrongly on an unsolvable case (U 28/28), and it solves only Hard-tier cases (10 of 20), 0 of 36 Hardest, the same pattern as the other cells (Hardest: 0 to 2 of 36).
Does not show:
- No difference is statistically supported: all exact McNemar tests have p > 0.1 (n = 84 cases, 42 problems, two wordings per problem, one Loop 1 bundle per cell). The differences between cells are mostly in solvable Hard cases (a handful of cases).
- It is a different generation condition from the plan (thinking off, only for Loop 1, only for minicpm5-2b via a chat-template parameter that the plan does not use). It must not be put next to the plan's results for other models without that caveat, and it is not comparable to the teammate's Gemma4-12B "fixed own validator" in strength: her validator was the best of several failed attempts that still parsed and ran; here the single parseable candidate failed at sparql_syntax, so its mapping and ontology are broken.
- Only 1 of 5 counted Loop 1 runs was usable; the validator choice therefore rests on a single bundle and one sample of Loop 2 (no repeats). The 6th (surplus) Loop 1 run (1802 run1: parseable files, ended at gate stage self_tests) was not scored and not used; a different pick could give a different cell.
- The cell uses --allow-unverified; the scoring (rescore_loop2.py, call C mapping qwen3.8-27b-thinking) is the same as for the other cells, but the mapping of this bundle maps terms to classes its ontology does not declare, which can make the vocabulary check reject answers (4 replies were "vocabulary_mismatch", counted wrong).
- Laptop sleeps interrupted jobs 3 and 4; interrupted attempts were repeated with extra attempts (ATTEMPTS=3/4/6), which differs from the plan's "at most 2 attempts"; no result was edited.

## 4. Files
- Patch: ~/tp_minicpm_results/ablation_nothink.patch
- Loop 1: ~/tp_minicpm_nothink/Shape synthesis loop/results/2026-12-28_{1045,1615,1619,1801,1802}_tp1_JS_minicpm5-2b/ (1615 holds only connection-error runs), logs/action_plan/tp1/summary.md (it lists 6 runs incl. the surplus one; the counted 5 are in loop1_nothink_runs.csv). Probe: results/2026-12-28_1043_probenothink, Loop1_output_probe.
- Loop 2: ~/tp_minicpm/loop_pipeline/results_test_plan/x6_own_nothink_validator/ (and x6_probe, x5_makichat_recovery).
- Tables: ~/tp_minicpm_results/ablation/ (this report's numbers: loop1_plan_vs_nothink.csv, loop1_nothink_runs.csv, own_*.csv, mcnemar_*_vs_own_*.csv, taskA_supplement.txt, tables_main_maki_flawed_own.md). Scripts: ~/tp_analysis/ (run_recovery.py, run_own.py, extras_nothink.py, loop1_compare.py, supplement_taskA.py, job2.sh to job4.sh).
