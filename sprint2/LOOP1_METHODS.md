# Loop 1 SHACL generation: the two strongest methods (J and D)

Back to [Sprint 2](README.md). Loop 1 code and every config key: [Shape synthesis loop/README.md](../Shape%20synthesis%20loop/README.md).

Ten ways of generating the Loop 1 SHACL (conditions A to J) were compared in December 2026; the full write-up is
the deck [Automatic SHACL generation: methods and results](https://claude.ai/artifact/8Lu9cN5tjH1Zd81XUgpbxE).
The two strongest are **J** and **D**. Both use prompt v2 and the verifier-level-2 gate (the LLM's own valid and
invalid example per rule decide; the gold test battery is used only to score afterwards).

| Method | Config | What the LLM writes | Hard fixed | Hard free | Medium | Trustworthy (of 36) |
|---|---|---|---|---|---|---|
| **J** | `configs/plan_J_owl2shacl_clauses.toml` | OWL axioms for the "Properties" part (owl2shacl derives those shapes) + SHACL for the numbered rules; extra clause and "value left out" examples | 8 of 8 | 8 of 8 | 9 of 9 | 25 |
| **D** | `configs/plan_D_level2_v2.toml` | all SHACL | 8 of 10 | 6 of 9 | 10 of 10 | 24 |

Cells: runs that are fully correct on held-out gold, of the runs that passed their own check (12 runs per cell:
4 models x 3 runs). J let no wrong result through; D lets 2 to 3 through per Hard setting but passes more runs.
Both were run on code `efe69e1b` or later (after the gate audit fixes). Easy was not rerun.

## What differs between the two configs

| Key | D | J |
|---|---|---|
| `[run] prompt_version` | `"v2"` | `"v2"` |
| `[run] generation` | `"full"` (default) | `"owl2shacl"` (`owl2shacl_gen.py`, vendored rules in `third_party/owl2shacl/`) |
| `[run] gate`, `[gate] level` | `"gold"`, `2` | `"gold"`, `2` |
| `[gate] clause_examples` | off | `true`: one invalid example per bullet that states an obligation, a valid and an invalid "value left out" example for rules with a default |
| `[output] loop1_dir` | `Loop1_output` | `Loop1_output_owl2shacl` |

Both configs: 4 MAKI models, temperature 0.2, at most 8 rounds, 3 repeats, Hard, fixed naming. Level 2 still runs
the static checks of level 1 first (syntax, terms, SPARQL, one shape per rule, the ontology check). To try
D with clause examples, use `configs/plan_I_level2_v2_clauses.toml` (condition I).

## Run one method

```bash
cd "Shape synthesis loop"
export MAKI_API_KEY=...        # or put "export MAKI_API_KEY=..." in ~/.maki_env for the scripts below
python shape_loop.py configs/plan_J_owl2shacl_clauses.toml --models qwen3.8-27b-thinking --tag my_j_test
python shape_loop.py configs/plan_D_level2_v2.toml --naming free --difficulties Medium --repeats 1 --tag my_d_test
```

`--models`, `--difficulties`, `--naming`, `--repeats` and `--max-rounds` override the config. Each run writes
`results/<date>_<tag>/<model>/<level>/[run<n>/]`:

- `final/`: `Ontology.ttl`, `SHACL.ttl` (for J: the LLM's SHACL plus the derived shapes), `mapping.json`,
  `status.json` (`verified` = passed its own check; `level3_score` = the gold battery's verdict on the loop's own
  seeds, never sent back to the LLM)
- per round: `round<n>_response.txt`, `round<n>_shacl.ttl`, `round<n>_examples.md`, `round<n>_feedback.txt`,
  `gate_round<n>/`; J also `round<n>_llm_shacl.ttl` and `round<n>_derived_shacl.ttl`
- `stats.jsonl` (one line per round) and `summary.md`

The latest result per model and level is also published, for Loop 2:
D to `Loop1_output/<model>/[free-mapping/]verifier_level2/<level>/`,
J to `Loop1_output_owl2shacl/<model>/[free-mapping/]owl2shacl/verifier_level2/<level>/`.

## Score a result on held-out gold

```bash
cd "Shape synthesis loop"
python evaluate_shapes.py --bundle "results/<exp>/<model>/Hard/run1/final"                      # fixed naming
python evaluate_shapes.py --bundle "<final dir>" --mapping "<final dir>/mapping.json"             # free naming
```

It writes `<final dir>/evaluation/evaluation.json` with the per-rule verdicts (OK, MISSING, INCOMPLETE, TOO STRICT),
`rules_ok` and `gold_gate_passed` (seeds 9000-9009, not used inside the loop).

## Run the comparison as in the study

```bash
CONDITIONS="D J" TAG=my_compare bash run_action_plan.sh                              # Hard, fixed naming
CONDITIONS="D J" TAG=my_compare_free NAMING=free bash run_action_plan.sh             # Hard, free naming
CONDITIONS="D J" TAG=my_compare_med DIFFICULTIES="Medium" bash run_action_plan.sh   # Medium
python compare_methods.py --out logs/compare_methods_mine.md                         # one table over all scored runs
```

`run_action_plan.sh` runs each model in its own process, scores every new `final/` with `evaluate_shapes.py`
and writes `logs/action_plan/<TAG>/summary.md`. `MODELS="..."` limits the models. Expect about an hour per
condition and setting for 4 models x 3 runs.

## Loop 2 on a D or J result

```bash
LOOP1_BUNDLE="Shape synthesis loop/results/<exp>/<model>/Hard/run1/final" bash run_loop2_self.sh <model>
bash run_loop2_action_plan.sh "<final dir>" ["<final dir>" ...]     # C and C+R on several bundles, then summary
```

See `run_loop2_action_plan.sh` for its options (variants, wordings, cases, `USE_TRUSTED=1`).

## The study's results (to build on)

- `Shape synthesis loop/results_best_methods/`: the final files of every D and J run of the study, by setting
  (`Hard_fixed`, `Hard_free`, `Medium_fixed`), method, model and run, each with `status.json` and its held-out
  `evaluation/evaluation.json`. `INDEX.md` lists every run; `compare_methods_fixed.md` is the table over all
  methods. Each run's `SOURCE.txt` names its folder on the VPS, where the round files, prompts and gate reports
  are (not in git).
- How the study was run and re-run: [notes/HANDOFF_loop1_action_plan.md](notes/HANDOFF_loop1_action_plan.md).


## Loop 2 on a Loop 1 bundle folder (e.g. verifier level 2)

Any Loop 1 result folder with `Ontology.ttl`, `SHACL.ttl` and `status.json` can be used directly, for
example a run of the gold-gate path at verifier level 2 with prompt v2
(`Shape synthesis loop/configs/plan_D_level2_v2.toml`, run by `run_action_plan.sh`):
`Shape synthesis loop/results/<experiment>/<model>/Hard/run<n>/final/`.

```bash
B="Shape synthesis loop/results/<experiment>/qwen3.8-27b/Hard/run1/final"
python loop1_decision.py --bundle "$B"                   # verified / partial / blocked, writes decision.json
LOOP1_BUNDLE="$B" bash run_loop2_self.sh qwen3.8-27b     # decision -> C, C+R -> gold steps
LOOP1_BUNDLE="$B" MIN_RULES_OK=6 USE_TRUSTED=1 bash run_loop2_self.sh qwen3.8-27b   # partial run, SHACL_trusted.ttl
TAG=<action-plan tag> bash run_loop2_action_plan.sh      # every verified condition-D bundle of the tag
CASES="hard_001 hard_002 hard_003 hard_004 hard_005" MAX_ROUNDS=2 bash run_loop2_action_plan.sh "$B"   # smoke run
```

- **Decision without gold.** A level-2 bundle has no `Tests.md`. It goes to Loop 2 if `status.json` says
  `verified` (the level-2 gate: syntax, terms, rule coverage, the model's own examples). An unverified run is
  `partial` only if the gate report of its published round (`gate_round<n>/report.json`) failed at the last
  stage (`examples`) and at least `MIN_RULES_OK` rules agree with their examples (7 rules have examples on
  Hard, so the default 8 means verified only). `level3_score` (the gold battery) is never read.
- **C+R** checks a revision with the model's own examples: `round<n>_examples.md` next to `final/`, or
  `Tests.md` of a self-gate run. A folder with neither (e.g. the setting J folders in `Loop1_output_J/`) also
  works: the Loop 1 model writes its own examples with its first revision.
- **Output.** Results go to `loop_pipeline/results_bundle/<bundle model>_<run folder>/<model>/`, or to
  `RESULTS_ROOT/<model>/` when it is set (the action-plan script uses `loop_pipeline/results_level2/<tag>/`). `result.json` records `shape_dir`, `shacl_file`,
  `trusted_shacl` and `trusted_rules`, and `rescore_loop2.py` reads the bundle from `shape_dir`.
  Summarize with `python summarize_loop2_self.py --root loop_pipeline/results_level2/<tag> --out
  analysis/level2/<tag> --by-bundle` (`--min-cases 5` for a smoke run).
- **Cost.** One bundle with the defaults (1 wording, C and C+R, 20 problems, at most 5 rounds) makes
  40 to 200 answer calls, plus up to 3 Loop 1 calls per C+R revision request.
