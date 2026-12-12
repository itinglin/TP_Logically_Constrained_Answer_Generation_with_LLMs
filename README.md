# Logically Constrained Answer Generation with LLMs

An LLM assigns books to library shelves under a set of rules and answers in Turtle (RDF). Answers are
checked with an OWL ontology and SHACL shapes, and the violations are fed back to the model.

The project has two stages:

- **Sprint 1, the answer loop with gold shapes.** The model gets a problem and the rules. Its answer is
  checked against a hand-written ontology and SHACL (`loop_pipeline/shacl.ttl`), and the violations go back
  to it as feedback. See [Reference: Sprint 1 baseline loop](#reference-sprint-1-baseline-loop).
- **Sprint 2, two loops and no gold knowledge in the loop (current work).** An LLM first writes the
  ontology and SHACL itself (**Loop 1**, call A). A second LLM then answers problems and is checked
  against those generated shapes (**Loop 2**, call B). The gold SHACL is used **only after all answers
  are written**, to score them.

```
            ┌───────────────── Loop 1 (call A) ─────────────────┐
rules ────► │ LLM ──► Ontology + SHACL + Tests ──► self-test gate │──► decision point ──┐
            │  ▲                                      │          │   (loop1_decision)  │
            │  └──────────── feedback ◄───────────────┘ fail     │                     │
            └───────────────────────────────────────────────────┘                     ▼
            ┌───────────────── Loop 2 (call B) ─────────────────┐
problem ──► │ LLM ──► answer (Turtle | UNSOLVABLE) ──► own SHACL │──► final answers ──► gold score
            │  ▲                                      │          │                  (rescore_loop2.py)
            │  └──── feedback (+ optional SHACL ◄─────┘ fail     │
            │        revision request, C+R → call A')            │
            └───────────────────────────────────────────────────┘
```

## Contents

- [Latest changes](#latest-changes)
- [Repository map](#repository-map)
- [Setup](#setup)
- [Running from one TOML (`run_pipeline.py`)](#running-from-one-toml-run_pipelinepy)
- [Sprint 2 workflow](#sprint-2-workflow)
- [Best SHACL generation methods: J and D (branch feature/loop1-action-plan)](#best-shacl-generation-methods-j-and-d-branch-featureloop1-action-plan)
- [Loop 2 variants: A, C and C+R](#loop-2-variants-a-c-and-cr)
- [Current results](#current-results)
- [Open work](#open-work)
- [Bonus: Independent Evaluation (optional)](#bonus-independent-evaluation-optional)
- [Tests](#tests)
- [Reference: Sprint 1 baseline loop](#reference-sprint-1-baseline-loop)

## Latest changes

Newest first. Details and hand-off notes are in [HANDOFF_loop2_self_gate.md](HANDOFF_loop2_self_gate.md).

| Date | Change |
|---|---|
| 2026-12-11 | **Loop 2 on any Loop 1 bundle folder** (branch `loop2/level2-bundles`), e.g. the gold-gate runs at verifier level 2 with prompt v2 (action plan D). `loop1_decision.py --bundle <final dir>` decides from the run's own gate (`status.json` `verified`, else its own gate report), never from `level3_score`. `LOOP1_BUNDLE=<dir> bash run_loop2_self.sh <model>` runs C and C+R on it; `USE_TRUSTED=1` uses `SHACL_trusted.ttl` of a partial run. [run_loop2_action_plan.sh](run_loop2_action_plan.sh) runs every bundle of a tag and summarizes into `analysis_level2/<tag>/`. See [Loop 2 on a Loop 1 bundle folder](#loop-2-on-a-loop-1-bundle-folder-eg-verifier-level-2). |
| 2026-12-09 | **One TOML for Loop 1, Loop 2 or both** ([run_pipeline.py](run_pipeline.py), example [configs/pipeline.toml](configs/pipeline.toml)). **Check 1, the syntax gate** (`gate = "syntax"`): Loop 1 accepts the shapes once the ontology and the SHACL are well-formed, with no self-tests (output in `Loop1_output_syntax/`). **Loop 2 check options** when Loop 2 runs on its own: the independent Python judge (new `python_check_loop`, variant P), the gold SHACL, or the SHACL of a saved Loop 1 run. With the Python or gold check the prompt shows the gold ontology by default (`--prompt-ontology gold`), so no Loop 1 run is needed. |
| 2026-12-08 | **Loop 1 self-gate runs, Loop 2 C / C+R, stress test** (merge of `loop2-self-gate-cr`). Loop 1 runs with the self-test gate for 4 models (Hard, fixed and free naming). New decision point [loop1_decision.py](loop1_decision.py). Loop 2 runs variants C and C+R on these shapes with [run_loop2_self.sh](run_loop2_self.sh). Free naming runs in the model's own vocabulary (`--loop-mapping none`). All gold scoring is deferred (`--defer-gold`) and done afterwards with [rescore_loop2.py](rescore_loop2.py). The **stress test** gives Loop 2 shapes that *failed* their own tests. New summaries: [summarize_loop2_self.py](summarize_loop2_self.py), output in `analysis_self/`, `analysis_self_free/` and `analysis_stress_free/`. |
| 2026-12-08 | **C+R v2 prompts** in `loop_pipeline/answer_loop/revision.py`. The author (call A') sees the answer graph and every violation. It must add an answer that its SHACL wrongly rejects to `Tests.md`, and it must name the rule sentence when it keeps the files (KEEP). Call B may request a revision only with evidence. The runs listed below still used the v1 prompts. |
| 2026-12-06 | **Loop 2 variant A** (`--hide-shacl`): the Loop 1 SHACL is left out of the prompt but still checks every answer. `result.json` records `loop2_variant`. [run_loop2_ac.sh](run_loop2_ac.sh) runs C and A for one model on the gold-gate shapes. Results for 4 models × 6 wordings × 20 problems are in `loop_pipeline/results_ac/`, summarized by [summarize_loop2_ac.py](summarize_loop2_ac.py) in `analysis_ac/`. |
| 2026-11-30 | **Sprint 2 main pipeline.** Loop 1 has a `self` gate (no gold knowledge) next to the `gold` gate. Call B writes the mapping (free naming), and V1 reads only the `:storedOn` decisions from an answer (**trusted facts**). Every final answer gets the same gold score plus `loop_vs_gold`. Call C (`mapping_call.py`) is kept as variant P4. |
| 2026-11-29 | **Sprint 2 answer loops** (PR #31): V1 `generated_shacl_loop` (Loop 1 SHACL in the loop) and V2 `gold_shacl_loop` (gold SHACL in the loop). They share one prompt (`sprint2_answer_v2`). Six problem wordings (`Problem Sets/`, PV1–PV3b) were added and validated. Loop 1 results were added for qwen3.8-27b(-short/-thinking) and maki-chat. |

## Repository map

Sprint 2 additions are marked **new**.

```
Problem_instance_generator/     instance generator, exact solver, problem-set validation
Problem Sets/                   new  6 wordings (PV1, PV2a/b/c, PV3a/b) of the same 20 Hard instances = 120 prompts
Shape synthesis loop/           Loop 1 (call A): the LLM writes ontology + SHACL (+ Tests.md)
  shape_loop.py                 the loop; --gate gold|self, --naming fixed|free
  self_gate.py                  new  self-test gate: syntax, terms, SPARQL, meta-SHACL, one shape per rule, own examples;
                                     syntax_only = check 1 (syntax gate)
  evaluate_shapes.py            new  gold evaluation of a Loop 1 result, offline, no feedback
  configs/self_gate*.toml       new  self-gate configs (self_gate_hard_4models.toml = all Sprint 2 runs)
  Loop1_output/                 verified gold-gate shapes (upper bound)
  Loop1_output_self/            new  self-gate shapes: <model>/<fixed|free>/Hard/<run>/
  Loop1_output_syntax/          new  syntax-gate shapes, same layout (created by the first syntax-gate run)
loop_pipeline/
  answer_loop/                  new  Loop 2 (call B)
    generated_shacl_loop.py     V1 / variant C (and A with --hide-shacl): Loop 1 SHACL checks the answer
    gold_shacl_loop.py          V2: gold SHACL checks the answer
    python_check_loop.py        variant P: the independent Python judge checks the answer, no SHACL
    revision_loop.py, revision.py  variant C+R: call B may request a SHACL revision (call A')
    mapping_call.py             call C: writes mapping.json for free naming
    checking.py, vocabulary.py, runner.py, problems.py
  results_ac/                   new  Loop 2 A vs C, gold-gate shapes
  results_self/                 new  Loop 2 C+R, self-gate shapes, fixed naming
  results_self_free/            new  Loop 2 C / C+R, self-gate shapes, free naming
  results_stress_free/          new  stress test: free naming, shapes that failed their own tests
  run_batch.py, answer_generation.py, loop_checker.py, ...   Sprint 1 loop (see reference below)
run_pipeline.py                 new  one TOML runs Loop 1, Loop 2 or both (configs/pipeline.toml)
loop1_decision.py               new  decision point: which Loop 1 runs go to Loop 2
run_loop2_ac.sh                 new  Loop 2 C + A for one model (gold-gate shapes)
run_loop2_self.sh               new  whole pipeline for one model: decision -> C, C+R -> deferred gold steps
run_loop2_action_plan.sh        new  Loop 2 C, C+R on many Loop 1 bundle folders (e.g. level 2) -> analysis_level2/<tag>/
rescore_loop2.py                new  gold score after the run (needs a mapping for free naming)
summarize_loop2_ac.py           new  -> analysis_ac/
summarize_loop2_self.py         new  -> analysis_self*/, analysis_stress_free/
HANDOFF_loop2_self_gate.md      new  hand-off for the Loop 1 team and the mapping team
Sprint Review 1/                sprint 1 report (LaTeX + PDF)
tests/                          pytest suite (no API key needed)
```

## Setup

Python 3.11 or newer (the code uses `tomllib`).

```bash
python3 -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export MAKI_API_KEY=...                # PowerShell: $env:MAKI_API_KEY = "..."
python maki_models.py                  # list the model IDs available on the MAKI server
```

The models run on the MAKI server (`https://maki.uni-mannheim.de/v1`, OpenAI-compatible API).
Run every command below from the repository root. The shell scripts need bash (on Windows, Git Bash). On
macOS, prefix long runs with `caffeinate -i` so the Mac does not sleep.

## Running from one TOML (`run_pipeline.py`)

```bash
cp configs/pipeline.toml configs/my_run.toml          # edit [pipeline] run, [loop1], [loop2]
python run_pipeline.py configs/my_run.toml --dry-run  # validate it and print what would run
python run_pipeline.py configs/my_run.toml
```

`[pipeline] run` chooses what runs:

| `run` | What happens | Sections used |
|---|---|---|
| `"loop1"` | Loop 1 only, with the Loop 1 config named in `[loop1] config` | `[loop1]` |
| `"loop2"` | Loop 2 only, on saved inputs; `[loop2] check` chooses the check | `[loop2]` (+ `[loop2.loop1_run]`) |
| `"both"` | Loop 1, then Loop 2 on every Loop 1 run it has just produced, checked by that run's SHACL | `[loop1]`, `[loop2]` |

**Loop 1 checks** (`[loop1] gate`, overrides the Loop 1 config):

| Gate | Check | What must pass |
|---|---|---|
| `"syntax"` | 1: syntax only | ontology Turtle + domain/range, SHACL Turtle, only own terms, SPARQL, meta-SHACL |
| `"self"` | 2: syntax + self-check | the syntax steps, one shape per rule, and the model's own valid / invalid examples |
| `"gold"` | 3: golden check | our random worlds, mutations and independent judge |

**Loop 2 checks** when Loop 2 runs on its own (`[loop2] check`):

| `check` | What checks every answer | Prompt ontology (`prompt_ontology`) | Needs a saved Loop 1 run |
|---|---|---|---|
| `"python"` | the independent Python judge (`solver.check_assignment`), no SHACL | `"gold"` (default) or `"loop1"` | only with `"loop1"` |
| `"shacl"` | the gold SHACL, `loop_pipeline/shacl.ttl` | `"gold"` (default) or `"loop1"` | only with `"loop1"` |
| `"loop1_shacl"` | `SHACL.ttl` of a saved Loop 1 run | always that run's ontology | yes |

The saved Loop 1 run is chosen in `[loop2.loop1_run]`: `shape_model`, `gate` (`syntax` / `self` / `gold`),
`naming`, `run` (`"all"` verified runs or one run folder), or `bundle = "<run folder>"`. With `"loop1_shacl"`,
`show_shacl = false` gives variant A and `revision = true` gives C+R (self-gate runs only). In `run = "both"`,
Loop 2 always uses the SHACL that Loop 1 has just produced. `model = "same"` (the default there) lets each
Loop 1 model answer with its own shapes. Runs that failed their gate are skipped unless `allow_unverified = true`.

Whatever the check in the loop, every final answer still gets the gold score. A record of each pipeline run
(resolved config, Loop 1 experiment, Loop 2 output folders, skipped runs) is written to
`pipeline_runs/<date>_<tag>.json`. The scripts in the workflow below still work as before.

## Sprint 2 workflow

One rule applies to every step: **no gold knowledge inside any loop.** Gold is used only after all
answers have been written.

### 1. Loop 1: generate the shapes (self-test gate)

```bash
python "Shape synthesis loop/shape_loop.py" "Shape synthesis loop/configs/self_gate_hard_4models.toml" \
    --gate self --naming free --max-rounds 15 --tag selffree_v2
```

The prompt asks for `### ONTOLOGY`, `### SHACL` and `### TESTS` (one valid and one invalid example per
rule). The self gate checks, in order: Turtle syntax, terms, SPARQL, meta-SHACL, one shape per rule
(`sh:description "Rule N"`), and finally whether the SHACL accepts each valid example and rejects each
invalid one. The best round is published, not the last one, to
`Shape synthesis loop/Loop1_output_self/<model>/<naming>/Hard/<run>/`. The gate is described in
detail in [Shape synthesis loop/README.md](Shape%20synthesis%20loop/README.md).

### 2. Decision point

```bash
python loop1_decision.py --naming free                  # table for all models
python loop1_decision.py --naming free --min-rules-ok 6 # let "partial" runs through as well
```

| Decision | Condition | Goes to Loop 2? |
|---|---|---|
| `verified` | passed its self-test gate | yes |
| `partial` | failed only its own examples, with at least `--min-rules-ok` rules agreeing | yes, reported apart (`--allow-unverified`) |
| `blocked` | anything else | no (or use another model's shapes with `FALLBACK_FROM`) |

The decision is written to `<run>/decision.json`. It is recomputed from the published files, without gold.

### 3. Loop 2: answer the problems

The whole pipeline for one model runs in one command (models can run in parallel, one terminal each):

```bash
bash run_loop2_self.sh qwen3.8-27b                       # fixed naming: decision -> C, C+R -> gold steps
NAMING=free bash run_loop2_self.sh qwen3.8-27b           # free naming, own vocabulary in the loop
NAMING=free MAPPING_MODEL=qwen3.5-122b bash run_loop2_self.sh qwen3.8-27b   # + call C writes mapping.json
VARIANTS="CR" WORDINGS="pv1 pv2a" bash run_loop2_self.sh qwen3.8-27b
RUN_LOOP1=1 bash run_loop2_self.sh qwen3.8-27b           # run a new Loop 1 first
bash run_loop2_self.sh qwen3.8-27b --with-a              # also variant A
```

Results go to `loop_pipeline/results_self[_free]/<model>/`. For the upper-bound A vs C comparison on the
gold-gate shapes, run:

```bash
bash run_loop2_ac.sh qwen3.8-27b-short            # all six wordings, C and A -> loop_pipeline/results_ac/
bash run_loop2_ac.sh qwen3.8-27b-short pv1        # one wording
```

Single runs and every flag are documented in [loop_pipeline/answer_loop/README.md](loop_pipeline/answer_loop/README.md).

#### Loop 2 on a Loop 1 bundle folder (e.g. verifier level 2)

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
- **C+R** checks a revision with the model's own examples: `round<n>_examples.md` next to `final/`.
- **Output.** Results go to `loop_pipeline/results_level2/<model>/` (`RESULTS_ROOT`; the action-plan
  script uses `loop_pipeline/results_level2/<tag>/`). `result.json` records `shape_dir`, `shacl_file`,
  `trusted_shacl` and `trusted_rules`, and `rescore_loop2.py` reads the bundle from `shape_dir`.
  Summarize with `python summarize_loop2_self.py --root loop_pipeline/results_level2/<tag> --out
  analysis_level2/<tag> --by-bundle` (`--min-cases 5` for a smoke run).
- **Cost.** One bundle with the defaults (1 wording, C and C+R, 20 problems, at most 5 rounds) makes
  40 to 200 answer calls, plus up to 3 Loop 1 calls per C+R revision request.

### 4. Gold score (after all answers)

```bash
python rescore_loop2.py --results loop_pipeline/results_self/qwen3.8-27b-short          # fixed naming
python rescore_loop2.py --results loop_pipeline/results_self_free/qwen3.8-27b-thinking \
    --mapping "Shape synthesis loop/Loop1_output_self/qwen3.8-27b-thinking/free/Hard/<run>/mapping_<model>.json"
python "Shape synthesis loop/evaluate_shapes.py" --bundle <Loop 1 run folder> [--mapping <mapping.json>]
```

`rescore_loop2.py` adds `gold_result`, `gold_conforms`, `loop_vs_gold` and `outcome` to each final answer.
It also grades every C+R choice. The old values are kept under `gold_before_rescore`.

A free-naming result needs a mapping (standard term → the model's own term), in this format:
`{"namespace": "...", "terms": {"<standard term>": "<own term>", ...}}`. The standard terms are in
`Shape synthesis loop/concepts_hard.json`.

### 5. Summaries

```bash
python summarize_loop2_ac.py                                                        # -> analysis_ac/
python summarize_loop2_self.py --root loop_pipeline/results_self        --out analysis_self
python summarize_loop2_self.py --root loop_pipeline/results_self_free   --out analysis_self_free
python summarize_loop2_self.py --root loop_pipeline/results_stress_free --out analysis_stress_free
```

Each writes `summary.md`, `per_run.csv` and `per_case.csv`. **Success** = `solved` on a solvable problem
or `unsolvable_correct` on an unsolvable one. **H** = harmonic mean of the solved rate and the detection
rate.

## Best SHACL generation methods: J and D (branch feature/loop1-action-plan)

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

### What differs between the two configs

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

### Run one method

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

### Score a result on held-out gold

```bash
cd "Shape synthesis loop"
python evaluate_shapes.py --bundle "results/<exp>/<model>/Hard/run1/final"                      # fixed naming
python evaluate_shapes.py --bundle "<final dir>" --mapping "<final dir>/mapping.json"             # free naming
```

It writes `<final dir>/evaluation/evaluation.json` with the per-rule verdicts (OK, MISSING, INCOMPLETE, TOO STRICT),
`rules_ok` and `gold_gate_passed` (seeds 9000-9009, not used inside the loop).

### Run the comparison as in the study

```bash
CONDITIONS="D J" TAG=my_compare bash run_action_plan.sh                              # Hard, fixed naming
CONDITIONS="D J" TAG=my_compare_free NAMING=free bash run_action_plan.sh             # Hard, free naming
CONDITIONS="D J" TAG=my_compare_med DIFFICULTIES="Medium" bash run_action_plan.sh   # Medium
python compare_methods.py --out logs/compare_methods_mine.md                         # one table over all scored runs
```

`run_action_plan.sh` runs each model in its own process, scores every new `final/` with `evaluate_shapes.py`
and writes `logs/action_plan/<TAG>/summary.md`. `MODELS="..."` limits the models. Expect about an hour per
condition and setting for 4 models x 3 runs.

### Loop 2 on a D or J result

```bash
LOOP1_BUNDLE="Shape synthesis loop/results/<exp>/<model>/Hard/run1/final" bash run_loop2_self.sh <model>
bash run_loop2_action_plan.sh "<final dir>" ["<final dir>" ...]     # C and C+R on several bundles, then summary
```

See `run_loop2_action_plan.sh` for its options (variants, wordings, cases, `USE_TRUSTED=1`).

### The study's results (to build on)

- `Shape synthesis loop/results_best_methods/`: the final files of every D and J run of the study, by setting
  (`Hard_fixed`, `Hard_free`, `Medium_fixed`), method, model and run, each with `status.json` and its held-out
  `evaluation/evaluation.json`. `INDEX.md` lists every run; `compare_methods_fixed.md` is the table over all
  methods. Each run's `SOURCE.txt` names its folder on the VPS, where the round files, prompts and gate reports
  are (not in git).
- How the study was run and re-run: `HANDOFF_loop1_action_plan.md`.

## Loop 2 variants: A, C and C+R

| Variant | Loop 1 SHACL in the prompt | What checks the answer | Model may ask to revise the SHACL | Entry point |
|---|---|---|---|---|
| **A** | no | Loop 1 SHACL | no | `generated_shacl_loop --hide-shacl` |
| **C** (V1) | yes | Loop 1 SHACL | no | `generated_shacl_loop` |
| **C+R** | yes | Loop 1 SHACL | yes, with `### SHACL REVISION REQUEST` | `revision_loop` |
| V2 (B) | yes (default) or the gold ontology (`--prompt-ontology gold`) | the gold SHACL | no | `gold_shacl_loop` |
| **P** | the gold ontology (default) or a Loop 1 run (`--prompt-ontology loop1`) | the Python judge, no SHACL | no | `python_check_loop` |

- **Trusted facts (V1, C, C+R, P).** Only the `:storedOn` decisions are read from the answer. Topics, sizes,
  capacities etc. come from the problem file, so a model cannot change a capacity by restating it.
- **C+R.** A revision request re-runs Loop 1 (call A', the shape model, T = 0.2). The author either keeps
  its files (`KEEP`, with an explanation that goes back to call B) or revises them. A revision must pass
  the self-test gate within 3 replies, otherwise it is rejected. An accepted revision applies to this
  problem only. Revisions are saved in `<case>/revisions/rev<n>/`.
- **loop vs gold.** `loop_vs_gold` compares the verdict of the model's own SHACL on the final answer with
  the gold verdict: `both_pass`, `false_alarm` (own SHACL too strict), `false_accept` (own SHACL too
  lenient) or `both_fail`.

## Current results

All runs: Hard, temperature 0.7, at most 5 Loop 2 rounds, one run per condition. The six wordings are
paired representations of the same 20 instances, not independent samples.

### A vs C on gold-gate shapes (upper bound, `analysis_ac/`)

4 models × 6 wordings × 20 problems × 2 variants = 960 problem runs.

| Model | Success C | Success A | Round-1 solved C / A | McNemar p (A vs C) |
|---|---|---|---|---|
| maki-chat | 95% | 95% | 75% / 67% | 1.000 |
| qwen3.8-27b | 92% | 93% | 58% / 63% | 1.000 |
| qwen3.8-27b-short | 96% | 93% | 67% / 60% | 0.549 |
| qwen3.8-27b-thinking | 100% | 100% | 93% / 92% | 1.000 |

Showing the SHACL in the prompt makes no significant difference to success.

### Loop 1 with the self-test gate

- **4 of 8 Loop 1 runs pass:** 3 of 4 with fixed naming, 1 of 4 with free naming (only qwen3.8-27b-thinking).
- **Passing does not mean correct.** Against gold, the verified fixed-naming SHACL gets only 1–3 of 8
  rules right. Every gap is too lenient (Rule 9 is missing in all of them) and none is too strict: the
  self-tests check only the rules the model wrote, not the ones it left out.
- Reruns with a 15-round cap did not help.

### C+R on verified self-gate shapes, fixed naming (`analysis_self/`)

| Model | Success | Requests | Revised / kept / rejected | Right requests | False alarms / accepts |
|---|---|---|---|---|---|
| qwen3.8-27b | 95% | 17 | 3 / 14 / 0 | 0 | 0 / 0 |
| qwen3.8-27b-short | 100% | 17 | 8 / 9 / 0 | 0 | 0 / 0 |
| qwen3.8-27b-thinking | 100% | 4 | 1 / 3 / 0 | 0 | 0 / 0 |

The lenient shapes never disagreed with gold on a final answer, so C+R had nothing to repair. All
requests were unneeded, and accepted revisions did not change the gold rule count (no shape drift).

### Free naming and stress test (gold score pending)

`analysis_self_free/` (verified free-naming shapes, qwen3.8-27b-thinking) and `analysis_stress_free/`
(maki-chat, qwen3.8-27b, qwen3.8-27b-short with shapes that **failed** their own tests) show **0% solved**.
That figure only means the answers are not scored yet. These solvable answers still have
`"gold_pending": true` because no mapping exists yet. `UNSOLVABLE` answers are graded against the solver
and are already final. Loop verdicts so far:

- Verified free shapes (qwen3.8-27b-thinking): all 20 unsolvable problems are detected, and all 20 answers
  to solvable problems pass the model's own SHACL. C and C+R behave the same.
- Stress test: the broken SHACL blocks correct work in C (4 / 3 / 7 solvable problems need extra rounds),
  and C+R does not repair it. Of 57 requests, 4 were accepted, 39 were KEEP and 14 were rejected, and
  success did not change. 9 solvable problems were wrongly answered `UNSOLVABLE`.

## Open work

- **Mapping team:** write one `mapping.json` per free-naming Loop 1 ontology, then run `rescore_loop2.py`
  and `summarize_loop2_self.py`. The bundles are listed in [HANDOFF_loop2_self_gate.md](HANDOFF_loop2_self_gate.md).
  An accepted C+R revision may rename terms, so the Loop 1 mapping may not cover `revisions/rev<n>/`.
- **Loop 1 team:** the self-check must catch missing rules (especially Rule 9), not only test the rules
  the model wrote.
- **C+R v2:** rerun C+R with the v2 prompts that are already in `revision.py`.
- **Easy / Medium:** the six wordings exist only for Hard so far. Easy and Medium use the CSV wording.
- `summarize_loop2_self.py` labels every setting "fixed naming" in the header of `summary.md`, including
  the free-naming folders.

## Bonus: Independent Evaluation (optional)

The optional `evaluation/` module adds an independent post-run evaluation path:
Call C mapping generator -> RDFLib/SPARQL CONSTRUCT -> trusted problem facts ->
the existing Gold SHACL and Exact Solver. It does not replace `run_pipeline.py`,
change `configs/pipeline.toml`, or enable additional calls in the default pipeline.

The bonus includes mapping reliability/model-comparison reports, version-aware
assignment scoring and operational loop-versus-Gold/request analysis. Its published
220-case results use the saved Hard/pv1 self-gate and stress snapshot `03384098`;
they do not evaluate the newer syntax-gate/P settings. Original experiment files
and reports remain unchanged, including any pending scores in `result.json`.

Replay the published bonus evaluation without an API key or new model calls:

```bash
python -m evaluation.evaluation_pipeline \
  --source-ref 03384098 \
  --mapping-cache evaluation/results/connected_evaluation_2026-12-09/mapping_cache \
  --output /tmp/bonus-evaluation-replay
```

Outputs are written to a new directory. Live mapping requires the explicit
`--generate-missing` flag; starting new experiments requires `--run-loop2-model`.
The supplied cache includes one separately reviewed mapping override, with its
original LLM failure retained; it is not an unaided automatic-mapping success.
Full SHACL behavior/repair scoring and the Max frontend are not integrated here.

See [Bonus evaluation guide](evaluation/CONNECTED_EVALUATION.md),
[Pipeline overview](evaluation/PIPELINE.md), and
[220-case report](evaluation/results/connected_evaluation_2026-12-09/REPORT.md).

## Tests

```bash
python -m pytest -q                                                    # everything, no API key needed
python -m pytest -q tests/test_answer_loops.py tests/test_self_gate_and_mapping.py tests/test_revision_loop.py \
    tests/test_run_pipeline.py                                         # Sprint 2 + run_pipeline.py
python -m pytest -q tests/test_tiered_pipeline.py                      # Sprint 1 pipeline, ~1 minute
```

---

## Reference: Sprint 1 baseline loop

The Sprint 1 loop is still the basis of Loop 2: Loop 2 reuses its generation, feedback, answer format and
confirmation protocol for `UNSOLVABLE`. Problem instances come from a generator, and an exact solver labels
each instance as solvable or unsolvable, so every run can be compared with the ground truth.

```bash
cp loop_pipeline/configs/batch_loop.toml loop_pipeline/configs/my_test.toml   # edit models, case_ids, ...
python loop_pipeline/run_batch.py loop_pipeline/configs/my_test.toml --tag my_test
# -> loop_pipeline/results/{YYYY-MM-DD_HHMM}_my_test/summary.md
```

### The task: rules per difficulty

Each instance lists books (topic, optionally size, rare flag and series) and shelves (capacity,
optionally size and collection). The model must store every book on a shelf. The rules file
of the instance's difficulty becomes the system prompt.

| Level | Rules | Rules file | Instance attributes |
|---|---|---|---|
| Easy | 1–4, 8 | `rules_easy.txt` | books: topic; shelves: capacity |
| Medium | 1–8 | `rules_medium.txt` | + book size, rare, series; shelf size, collection |
| Hard | 1–9 | `rules_hard.txt` | + sub-topics (topic hierarchy) |

| Rule | Content |
|---|---|
| 1 | Every book has exactly one topic |
| 2 | Every book is stored on exactly one shelf |
| 3 | All books on a shelf have the same topic (Hard: the same top-level topic) |
| 4 | A shelf holds at most `capacity` books |
| 5 | `:Large` books go on `:Oversized` shelves |
| 6 | Rare books go on `:Special` shelves |
| 7 | All books of a series share one shelf, and a shelf with a series book holds only series books |
| 8 | If no valid assignment exists, the reply explains why and ends with a last line that contains only `UNSOLVABLE` |
| 9 | Topic hierarchy (`Genetics` → `Biology`, `Optics` → `Physics`, ...) |

**Answer format** (prompt version `final_answer_v1`): the model may reason first. Only the end of the
reply is graded: a last line that is exactly `UNSOLVABLE` (case, Markdown emphasis and a trailing period
are ignored), otherwise the last complete fenced ```` ```turtle ```` graph. A reply without a fenced block
is parsed as Turtle as a whole and logged with `format_followed = false`. An `UNSOLVABLE` counts only when
it is confirmed: the loop replies "Are you sure? Check again for a valid answer." and two consecutive
`UNSOLVABLE` answers end the run. An `UNSOLVABLE` in the last round (also with `max_rounds = 1`) counts
without confirmation. The previous format ("return only Turtle", `UNSOLVABLE` first) is the git tag
`turtle-only-format`; all results before 2026-11-07 used it.

Rule numbers are the same on every level, so statistics per rule stay comparable. Attributes that
are not given take the defaults in the rules (size Normal, not rare, no series, collection General).

### Running experiments

There are two ways to run experiments. Each run is saved as one experiment folder under
`loop_pipeline/results/` (see [Results](#results)).

#### `run_batch.py`: everything from the TOML file

```bash
python loop_pipeline/run_batch.py loop_pipeline/configs/my_test.toml --tag my_test --note "what I am testing"
```

| Parameter | Default | Meaning |
|---|---|---|
| `config` | `configs/batch_loop.toml` | Batch config |
| `--tag` | `batch` | Name of the results folder |
| `--note` | `""` | Free text saved in `experiment.json` |
| `--limit` | from config | At most N instances per CSV file |
| `--difficulty` | from config | Only `Easy`, `Medium` or `Hard` |

Models, instances, rounds, temperature and feedback mode all come from the config.
`[llm] model` can be one model or a list; the models run one after another on all selected instances.

#### `run_models.py`: models and rounds from the command line

```bash
python loop_pipeline/run_models.py --tag solv_unsolv --case-ids easy_001 easy_002 medium_001 medium_004 hard_001 hard_002
python loop_pipeline/run_models.py --models llama-3.3-70b gemma4-26b --max-rounds 5 --tag llama_gemma
```

| Parameter | Default | Meaning |
|---|---|---|
| `config` | `configs/batch_loop.toml` | Base config |
| `--models` | 5 models (`MODELS` in the file) | MAKI model IDs |
| `--case-ids` | from config | Instances to run, e.g. `easy_002 hard_002` |
| `--limit` | 1 (with `--case-ids`: all) | Instances per CSV file |
| `--max-rounds` | 3 | Max rounds (1 = no feedback) |
| `--tag` | `run` | Name of the results folder |
| `--note` | `""` | Free text saved in `experiment.json` |

`run_models.py` uses the config as a base and **overrides** `[llm] model`, `[run] max_rounds`
(always `--max-rounds`, default 3), `[run] precheck` (always `false`) and `[run] limit`.

If `case_ids` are set in the config but `--case-ids` is not given, `--limit` still defaults to 1,
so only the first matching instance per CSV file runs. Pass `--limit 0` to run all of them.

#### Which one to use

| | `run_batch.py` | `run_models.py` |
|---|---|---|
| Models | `[llm] model` in the config (one or a list) | `--models` |
| Settings | Config only | Config + command-line overrides |
| Precheck | As in the config | Always off |
| One model fails (wrong name, timeout, ...) | The run stops; the error is saved in `experiment.json` | Error saved, the other models continue |

Both write the same output: a new folder `results/{YYYY-MM-DD_HHMM}_{tag}/` with `experiment.json`,
`stats.jsonl`, `answers/`, `problems/` and `summary.md`.

### Batch config (`batch_loop.toml`)

All paths are relative to `loop_pipeline/`. Copy `batch_loop.toml` and change only the values you need.
Text values need double quotes, e.g. `case_ids = ["easy_001", "easy_004"]`.

| Key | Default | Meaning |
|---|---|---|
| `[input] instances_files` | easy/medium/hard CSV | Generated instances |
| `[input] ontology_file`, `shacl_file` | `Ontology.ttl`, `shacl.ttl` | Ontology (part of the system prompt) and SHACL shapes |
| `[input.rules_files] Easy/Medium/Hard` | `rules_{level}.txt` | Rules (system prompt) per difficulty |
| `[run] difficulties` | `[]` (all) | Filter, e.g. `["Easy"]` |
| `[run] case_ids` | `[]` (all) | Filter, e.g. `["easy_001", "hard_004"]` |
| `[run] limit` | `0` (all) | At most this many instances per CSV file |
| `[run] check` | `true` | Check the answers (`false` = only generate; needs `max_rounds = 1`) |
| `[run] max_rounds` | `3` | `1` = one-shot baseline; `> 1` = feedback loop |
| `[run] precheck` | `false` | `true` = skip instances that are clearly unsolvable (capacity, large/rare books, series size). Keep `false` to test Rule 8 |
| `[llm] model` | `"qwen3.5-122b"` | One MAKI model ID or a list: `["qwen3.5-122b", "llama-3.3-70b"]` |
| `[llm] temperature` | `0.7` | Sampling temperature |
| `[llm] base_url` | MAKI URL | OpenAI-compatible endpoint; the key comes from `MAKI_API_KEY` |
| `[feedback] mode` | `"detailed"` | `"detailed"` = one sentence per violation; `"raw"` = unchanged pySHACL report |
| `[output] ...` | optional | Not used by `run_batch.py` / `run_models.py`; both write to `results/` |

The config is validated before anything runs: unknown difficulties, `max_rounds < 1`,
`check = false` with `max_rounds > 1`, an unknown feedback mode, missing input files or an
empty model list stop with an error.

### Single-problem runs (`answer_generation.py`)

`answer_generation.py` runs the loop on one problem file, e.g. the example
`pipeline_input/problem.txt` with the Hard rules. This is useful for debugging the checker or the feedback.

```bash
python loop_pipeline/answer_generation.py loop_pipeline/configs/full_loop.toml   # default config
python loop_pipeline/loop_checker.py <answer_file> [config.toml]                  # check one saved answer
```

| Config | Scenario | LLM calls |
|---|---|---|
| `generate_only.toml` | Generate an answer, no check | 1 |
| `generate_check.toml` | Generate and check once (one-shot baseline) | 1 |
| `full_loop.toml` | Generate, check, feedback loop | 1 to `max_rounds` |
| `check_file.toml` | Check a saved answer (no API key needed) | 0 |
| `check_file_loop.toml` | Use a saved answer as round 1, then continue the loop | 0 to `max_rounds - 1` |

These configs use `[input] problem_file` and `rules_file` (one problem) instead of
`instances_files` / `rules_files`, and `[run] answer_file`: `""` = generate round 1 with the LLM,
a path = use this saved answer as round 1. `check_file.toml` and `check_file_loop.toml` need an
`answer_file` that exists; set it to a file from a results folder.

Output: answers go to `[output] dir` (default `loop_pipeline/`) as `{model}_round{n}.txt` and
`{model}_raw.txt` (latest answer), and statistics are appended to `[output] log_file`
(default `loop_pipeline/stats.jsonl`). Unlike batch runs, no results folder or summary is written.

`pipeline_input/problem.txt` is unsolvable (Series1 mixes Genetics and Physics), but it passes
the pre-check, so it tests Rule 8.

### Results

The completed five-model study is published in
[Component Ablation: 30 October 2026](loop_pipeline/results/2026-10-30_component_ablation/README.md),
including the original Xi/Zheng result archives, English summary, accuracy gains,
and offline reproduction instructions. The runner and shared setup are documented in
[Component Ablation Study](loop_pipeline/experiments/COMPONENT_ABLATION.md).

```
loop_pipeline/results/{YYYY-MM-DD_HHMM}_{tag}/
    experiment.json   settings (models, case_ids, max_rounds, temperature, feedback mode, note), errors, times
    stats.jsonl       one JSON line per round (all models); every line has experiment_id
    answers/          {case_id}_{model}_round{n}.txt, {case_id}_{model}_raw.txt (latest round)
    problems/         {case_id}.txt, the problem text sent to the models
    summary.md        result tables
```

A new experiment never overwrites an old one. `summary.md` contains five tables: outcome per model
and case, totals per model (including batch and LLM time), violations per round (with fixed/new
counts), every round in detail, and per-problem timing. Rebuild it with:

```bash
python loop_pipeline/summarize.py loop_pipeline/results/<folder>
```

To preserve an experiment's original summary, write a derived report elsewhere:

```bash
python loop_pipeline/summarize.py loop_pipeline/results/<folder> \
  --output loop_pipeline/analysis/<folder>/summary_timing_fixed.md
```

#### Run time (`experiment.json`)

| Field | Meaning |
|---|---|
| `started`, `finished` | Timezone-aware start and end timestamps of the whole experiment |
| `wall_seconds` | Monotonic wall-clock duration of the whole experiment (all models) |
| `seconds` | Legacy alias of `wall_seconds` |
| `model_times.{model}.started`, `finished` | When this model started and finished |
| `model_times.{model}.batch_seconds` | Wall-clock time of the whole model batch: all problems, LLM calls, checks and files |
| `model_times.{model}.seconds` | Legacy alias of `batch_seconds` |
| `model_times.{model}.llm_seconds` | Only the LLM response time (sum of `seconds` in `stats.jsonl`); `seconds - llm_seconds` = pipeline overhead |

`experiment.json` is rewritten after each model, so an interrupted experiment keeps the times of the
finished models. A model that stops with an error also gets its time, next to its entry in `errors`.

#### Statistics (`stats.jsonl`)

| Field | Meaning |
|---|---|
| `experiment_id`, `run_id`, `config` | Experiment folder; start time + config name; config file |
| `model`, `temperature`, `feedback_mode`, `max_rounds`, `precheck` | Settings of the run |
| `case_id`, `difficulty`, `problem_file`, `rules_file` | Instance, its level, CSV file and rules file |
| `expected_solvable` | Ground truth from the solver (in the instance CSV) |
| `round`, `timestamp`, `answer_source`, `answer_file` | Round number, end time, `"llm"` or `"file"`, saved answer |
| `conforms` | The answer is a valid solution |
| `syntax_valid` | 1 = valid Turtle or `UNSOLVABLE`, 0 = could not be parsed |
| `unsolvable` | The final answer is `UNSOLVABLE` (last line); the run ends once it is confirmed |
| `format_followed` | The reply ends with `UNSOLVABLE` or contains a fenced block; `false` = the whole reply was parsed as Turtle |
| `graded_block` | Which fenced block was graded, e.g. `"3/4"`; `"whole_text"` without fences; `null` for `UNSOLVABLE` or unparsable replies |
| `confirmation_requested`, `unsolvable_confirmed` | This `UNSOLVABLE` got the confirmation question; this `UNSOLVABLE` confirmed the previous one |
| `prompt_version` | Version of the output format and Rule 8 (`final_answer_v1`); missing in older runs |
| `n_violations`, `by_rule`, `by_source` | Number of violations, per rule (`Rule 1`–`Rule 9`, `Given facts`, `Turtle syntax`) and per source (`parse`, `compare`, `shacl`) |
| `fixed`, `persisting`, `new` | Compared with the previous round, by (rule, book/shelf); `null` in round 1 |
| `fixed_violations`, `new_violations` | Which ones, e.g. `"Rule 4 @ S1"` |
| `prompt_tokens`, `completion_tokens`, `total_tokens`, `llm_seconds`, `finish_reason` | LLM call; `llm_seconds` is per-round API latency and `finish_reason = "length"` means the answer was cut off |
| `seconds` | Legacy alias of the per-round `llm_seconds` field |
| `final` | `true` on the last round of a run (one line per run) |
| `stop_reason` | `conforms`, `unsolvable_confirmed`, `unsolvable_last_round`, `max_rounds`, `time_budget` (older runs: `unsolvable`) |
| `outcome` | Final round only, see below |
| `total_rounds` | Final round only: rounds used |
| `unsolvable_identified` | Final round, unsolvable instances only: 1 = answered `UNSOLVABLE` |
| `unsolved` | Final round, solvable instances only: 1 = no valid solution |
| `problem_seconds` | Final round only: end-to-end problem-loop time through final validation; excludes batch preparation |

| `outcome` | Meaning |
|---|---|
| `solved` | Valid solution |
| `unsolvable_correct` | Answered `UNSOLVABLE`, and the instance is unsolvable |
| `unsolvable_wrong` | Answered `UNSOLVABLE`, but the instance is solvable |
| `failed` | No valid solution and no `UNSOLVABLE` after the last round |
| `checker_mismatch` | The checker accepted a solution for an unsolvable instance (a bug; should never happen) |

To compare experiments, load several `stats.jsonl` files:

```python
import pandas as pd
from pathlib import Path
df = pd.concat(pd.read_json(f, lines=True) for f in Path("loop_pipeline/results").glob("*/stats.jsonl"))
runs = df[df["final"]]                                                  # one row per run
runs.groupby(["experiment_id", "model"])["outcome"].value_counts()
runs.groupby(["difficulty", "expected_solvable"])["outcome"].value_counts()
```

(`pandas` is not in `requirements.txt`; install it separately.)

### How an answer is checked

`loop_checker.check()` runs these steps:

1. **Rule 8:** a reply that starts with the word `UNSOLVABLE` ends the run.
2. **Parse:** Markdown fences are removed; missing `@prefix` lines are added. A parse error is a
   `Turtle syntax` violation.
3. **Compare with the problem** (`Given facts`, `Rule 9`): missing, invented or renamed books and
   shelves; changed, left out or added attributes; missing or invented `:ParentTopic` links.
4. **SHACL** (`shacl.ttl` with `Ontology.ttl`, RDFS inference): Rules 1–7. One SHACL file
   serves all levels; the shapes for Rules 5–7 only fire when the answer contains sizes, rare flags or series.

`verbalizer.py` turns the violations into the next user message: in `detailed` mode, one numbered
sentence per violation (at most 20); in `raw` mode, the pySHACL report plus the parse/compare problems.

### Instance generator and solver

```bash
python Problem_instance_generator/generate_instances.py --cases 20 --seed 42 [--out folder]
```

This writes `generated_data/{easy,medium,hard}_instances.csv` with `--cases` instances per level, half
solvable and half unsolvable. Unsolvable instances still pass the cheap pre-check, so none is
trivially unsolvable. Case IDs are `easy_001`, `medium_001`, `hard_001`, ...
CSV columns: `case_id`, `difficulty`, `seed`, `solvable`, `passes_precheck`, `n_books`, `n_shelves`,
`books`, `shelves`, `topic_hierarchy`, `solution` (one valid assignment of a solvable instance).

| Setting | Default | Meaning |
|---|---|---|
| `--cases` | 20 | Instances per difficulty |
| `--seed` | 42 | Random seed |
| `--out` | `generated_data/` | Output folder |
| `SETTINGS` (in code) | Easy 6–9 books / 3–4 shelves, Medium 8–11 / 4–5, Hard 11–14 / 5–6 | Size per level; total capacity = books + small slack |
| `P_LARGE`, `P_RARE` (in code) | 0.3, 0.3 | Probability a book is Large / rare |
| `P_OVERSIZED`, `P_SPECIAL` (in code) | 0.5, 0.5 | Probability a shelf is Oversized / Special |
| `P_UNSPECIFIED` (in code) | 0.2 | Probability an optional attribute is left out (defaults apply) |
| `P_SAME_TOPIC_SERIES` (in code) | 0.8 | Probability a series shares one top-level topic (otherwise it can never be placed) |

`solver.py` provides `solve(problem)` (exact backtracking; an assignment or `None`),
`check_assignment(problem, assignment)` (independent rule check) and `passes_precheck(problem)`
(necessary conditions only, used by `precheck`).

### Tests

```bash
python -m pytest -q tests/test_tiered_pipeline.py      # no API key needed, ~1 minute
```

The tests cover:
- the rules files: the rule numbers per level, and that Rule 9 matches the generator's topic hierarchy;
- the solver: it agrees with brute force on 1,500 small problems;
- the checker: SHACL + compare give the same verdict and rules as `check_assignment`;
- the generator: datasets are balanced, and the problem text round-trips;
- the statistics fields;
- the loop with a fake LLM.

### Known limitations

- `UNSOLVABLE` must be spelled exactly. Variants such as `UNSCOLVABLE`, `UN_SOLVABLE` or
  `UNSATISFIABLE` are counted as Turtle syntax errors, and the feedback then asks for valid Turtle.
- On Hard instances the topic check (Rule 3) uses the `:ParentTopic` links the model writes. If
  a link is missing, the answer gets a `Rule 9` violation and also `Rule 3` violations for books that are actually compatible.
- Each instance runs once per model at temperature 0.7, so single results vary; repeat experiments
  with new tags to compare.
