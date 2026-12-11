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
  (`status.json`, `evaluation/evaluation.json`); Loop 2 `analysis_level2/loop2_E/summary.md`
  (compare with `analysis_level2/loop2_D/summary.md`); everything in one table:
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
