# Update 12 Dec 2026, 09:50 local: audit fixes applied, rerun running

- Commit `efe69e1b` applies `audit_gates/gate_fixes.patch` (from the "Audit gates for hidden check bugs" thread)
  on top of the `?this` fix `cb8af007`. Before patching, the audit's `repro.py` confirmed all four bugs on this
  branch; after patching, the three that are in code paths it calls are fixed (item 2 is fixed inside
  `examples_check`, which repro.py does not call; a test covers it). Full suite: 507 passed (2 known files
  deselected).
  1. `evaluate_shapes.py` scored with strict query prefixes: even the gold `reference.ttl` failed at
     `sparql_syntax` (0 rules). Now `require_query_prefixes="file"`, as Loop 1. **Every held-out score before
     `efe69e1b` used strict mode**, so earlier tables can under-count runs whose queries rely on `@prefix`.
  2. A clause example that is not valid Turtle raised in `examples_check` and ended the run as `gate_error`;
     such runs have no `final/` and dropped out of the tables.
  3. `parse_reply` treated `# SHACL ...` comment lines inside code blocks as section headings (all methods).
  4. A clause label "missing topic" was counted as a "value left out" example.
- Old tables kept: `logs/compare_methods_strict_scoring.md` (= the overnight table), `logs/compare_methods_before_night.md`.
- Running on the VPS since 08:49 UTC: `nohup bash run_rerun_fixed.sh > logs/rerun_fixed.out 2>&1 &`
  1. moved all 279 old `final/evaluation` dirs to `final/evaluation_strict`;
  2. reruns D, E, I, J under the fixed code: tags `fixed_DEIJ` (Hard fixed), `fixed_DEIJ_free`, `fixed_DEIJ_med`;
  3. re-scores the old A, B, C (`plan_20261211`), B thinking (`plan_20261211_Bfix`), F, G, H (`final_EFGH`) with
     the fixed scorer only (their loops still ran with the old section parser);
  4. writes `logs/compare_methods_fixed.md`. Old D, E, I, J runs stay unscored, so they are not in it.
- Expected to take about 10 hours (the 6-cell overnight job took 4.5 h).

# Handoff: Loop 1 action plan (SHACL generation methods), 11 Dec 2026

Everything below is checked against files, not memory. Numbers come from `compare_methods.py`
(re-run it; it reads the score files).

## Branch and code

- Branch `feature/loop1-action-plan` (GitHub `itinglin/TP_Logically_Constrained_Answer_Generation_with_LLMs`),
  not merged into main. Latest commits: `75b530c4` (compare_methods total fix), `e4f6a6ac` (clause examples).
- Full test suite at `e4f6a6ac`: 502 passed, with `tests/test_run_batch_parallel.py` and
  `tests/test_run_batch_model.py` deselected (they fail on main too).
- Methods = configs `Shape synthesis loop/configs/plan_{A..J}_*.toml`:

| Cond. | Config | What it is |
|---|---|---|
| A | plan_A_self_v1 | LLM writes all SHACL, prompt v1, self gate |
| B | plan_B_level2_v1 | prompt v1, verifier level 2 |
| C | plan_C_self_v2 | prompt v2, self gate + own-ontology mutations |
| D | plan_D_level2_v2 | prompt v2, level 2 |
| E | plan_E_owl2shacl | OWL axioms + owl2shacl (`[run] generation = "owl2shacl"`), level 2 |
| F | plan_F_spec | JSON spec + compiler (`generation = "spec"`) |
| G | plan_G_spec_templates | spec + templates (`generation = "spec_templates"`) |
| H | plan_H_dual | D + own mutations + dual-encoding vote |
| I | plan_I_level2_v2_clauses | D + `[gate] clause_examples = true` (new tonight) |
| J | plan_J_owl2shacl_clauses | E + `[gate] clause_examples = true` (new tonight) |

- New tonight (`e4f6a6ac`): `[gate] clause_examples` at verifier level 2. The prompt asks for one invalid
  example per bullet that states an obligation (must / cannot / may only / not exceed) and, for every rule
  whose bullets contain "without" (a default), a valid and an invalid "value left out" example. The counts
  are read from the rules text (`prompts.rule_clauses`, `prompts.clause_example_problems`); missing examples
  are fed back as format problems. `run_gate.examples_check` validates the extra examples; a failing one
  fails its rule. Purpose: the remaining gold failures of D/E were INCOMPLETE Rules 5, 6, 7 (defaults and
  Rule 7 clause 2), never a missing rule.
- Not done (decided): a "drop an optional value" mutation. Without gold, removing a value has no known
  expected verdict (the value might be required), so the "value left out" examples written by the model
  replace it.

## Not on the VPS yet: ?this fix

- The SPARQL focus check (PR #38, `run_gate.sparql_focus_problems`) rejected a query that uses `?this` but
  not `$this`. Both are the same SPARQL variable and pySHACL binds either (checked: a `SELECT ?this` shape
  reports the right focus node). The fix accepts both; it is on the branch after `c4447bb3`, but was NOT
  pulled on the VPS on purpose, so tonight's runs keep one code version. Impact before the fix: of all
  rounds that failed this check (B 19, D 7, E 6, G 10, H 1; B's were the `#`-in-IRI bug), only 2 (in E)
  contained `?this` at all, and none used `?this` alone in the whole file. Pull it before the next runs:
  `cd ~/TP_loop1_action_plan && git pull --ff-only`.

## Overnight job on the VPS

- Host: ssh `Hetzner_website`, clone `~/TP_loop1_action_plan` (on the branch above), MAKI key in
  `~/.maki_env` (read by the scripts, never in the repo).
- Started 22:45 UTC, 11 Dec, with: `nohup bash run_overnight.sh > logs/overnight.out 2>&1 &`
- It runs, in order (each: 4 models x 3 runs, then held-out scoring with `evaluate_shapes.py`):
  1. `TAG=night_IJ CONDITIONS="I J"` (Hard, fixed naming)
  2. `TAG=night_IJ_free NAMING=free CONDITIONS="I J"` (Hard, free naming)
  3. `TAG=night_IJ_med DIFFICULTIES=Medium CONDITIONS="I J"`
  4. Loop 2 (C and C+R, 20 Hard problems) on the first passing E bundle per model from `final_EFGH_E`
     (`TAG=loop2_E bash run_loop2_action_plan.sh ...`)
  5. `compare_methods.py --out logs/compare_methods.md`
- Progress: `tail -f ~/TP_loop1_action_plan/logs/overnight.out`; per model and condition
  `logs/action_plan/<tag>/<cond>_<model>.log`; Loop 2 logs `logs/loop2_level2/loop2_E/`.
- Outputs: per tag `logs/action_plan/<tag>/summary.md`; run folders
  `Shape synthesis loop/results/<date>_<tag>_<cond>_<model>/<model>/<level>/run<n>/final/`
  (`status.json`, `evaluation/evaluation.json`); Loop 2 `analysis/level2/loop2_E/summary.md`
  (compare with `analysis/level2/loop2_D/summary.md`); everything in one table:
  `logs/compare_methods.md` (state before tonight: `logs/compare_methods_before_night.md`).
- Check it is still running: `pgrep -af "run_overnight|shape_loop|evaluate_shapes"`.

## How to score / re-score

- One table over all runs (held-out gold): `.venv/bin/python compare_methods.py` (repo root on the VPS).
- A missing score: `SCORE_ONLY=1 TAG=<tag> CONDITIONS="I J" bash run_action_plan.sh` scores every
  unscored `final/` bundle of that tag and rewrites `logs/action_plan/<tag>/summary.md`.
- Which rules fail in passing runs: read `final/evaluation/evaluation.json` → `verdicts`
  (OK / MISSING / INCOMPLETE / TOO STRICT).

## What to compare in the morning

- I vs D and J vs E, same setting: does the share of passing runs that are fully correct go up
  (D: Hard fixed 9/9, Hard free 3/6, Medium 7/10; E: 7/8, 6/7, 6/10, from
  `logs/compare_methods_before_night.md`), and at what cost in rounds and in runs that never pass?
- Loop 2 on E shapes vs D shapes.
- Then update the doc (https://claude.ai/artifact/F8zBVHGXXEY4cZ4iXBRYYv, section "Final verdict") and the
  deck (https://claude.ai/artifact/8Lu9cN5tjH1Zd81XUgpbxE).
