# Logically Constrained Answer Generation with LLMs

An LLM assigns books to library shelves under a set of rules and answers with an RDF graph in
Turtle. The answer is checked against the problem, an OWL ontology and SHACL shapes. Violations
are turned into feedback and sent back to the model, for up to `max_rounds` rounds.

```
problem + rules + ontology ──► LLM ──► reply ──► final answer ──► check ──► valid? ── yes ──► done
                                ▲            (Turtle or UNSOLVABLE)           │
                                └──────────── feedback (violations) ◄─────────┘ no
```

Problem instances come from a generator. An exact solver labels every instance as solvable or
unsolvable, so each run is compared with a ground truth that does not depend on the checker.

Recent changes to the code are listed in [WHAT_CHANGED.md](WHAT_CHANGED.md).

## Contents

1. [Setup](#setup)
2. [Quick start](#quick-start)
3. [Repository layout](#repository-layout)
4. [The task](#the-task)
5. [How the pipeline works](#how-the-pipeline-works)
6. [Running experiments](#running-experiments)
7. [Config reference](#config-reference)
8. [Results and statistics](#results-and-statistics)
9. [Reports](#reports)
10. [Single-problem runs](#single-problem-runs)
11. [Instance generator and solver](#instance-generator-and-solver)
12. [Tests and code quality](#tests-and-code-quality)
13. [Known limitations](#known-limitations)

## Setup

Python 3.11 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

The models run on the MAKI server (`https://maki.uni-mannheim.de/v1`, OpenAI-compatible API). Set
the key in every new terminal:

```bash
export MAKI_API_KEY=...                # PowerShell: $env:MAKI_API_KEY = "..."
python maki_models.py                  # lists the available model IDs
```

Optional: `pip install -e ".[dev,reports]"` installs the two packages, `ruff`, `openpyxl` and
`pandas`. It is not needed to run the scripts.

## Quick start

Run all commands from the repository root.

```bash
# 1. copy the template and edit models, case_ids, max_rounds, feedback mode, ...
cp loop_pipeline/configs/batch_loop.toml loop_pipeline/configs/my_test.toml

# 2. run it -> loop_pipeline/results/{YYYY-MM-DD_HHMM}_my_test/
python loop_pipeline/run_batch.py loop_pipeline/configs/my_test.toml --tag my_test --note "what I am testing"

# 3. read loop_pipeline/results/{...}_my_test/summary.md
```

Copy the template instead of editing a config that someone else uses: an experiment config is part
of the experiment.

## Repository layout

```
Problem_instance_generator/
  generate_instances.py     instances -> generated_data/{easy,medium,hard}_instances.csv
  generate_hard_holdout.py  30 new Hard instances that no earlier dataset contains
  solver.py                 exact solver (ground truth), independent rule check, cheap pre-check
loop_pipeline/
  run_batch.py              run the instances of a batch config with its model(s)
  run_models.py             quick model comparison (wrapper around run_batch.py)
  answer_generation.py      the generate -> check -> feedback loop (run_loop); single-problem runner
  loop_checker.py           reply -> final answer -> Turtle -> given facts -> SHACL
  verbalizer.py             violations -> feedback text (the feedback modes)
  config.py                 TOML config loader: defaults and validation
  instances.py              CSV instance -> problem text; solution -> Turtle
  expected_graph.py         given facts as RDF (for consistency = "shacl")
  vocab.py                  namespaces, topic hierarchy helper
  summarize.py              stats.jsonl -> summary.md
  extract.py                stats.jsonl -> table.tsv (one row per model)
  results_table.py          one table over the last N experiments (Markdown, CSV, Excel)
  rescore.py                re-grade saved answers after a checker change
  shacl.ttl                 SHACL shapes (rules and given-facts shapes, all difficulty levels)
  pipeline_input/           Ontology.ttl, rules_{easy,medium,hard}.txt, problem.txt (example)
  configs/                  TOML run configs
  datasets/                 frozen shared datasets with their own README and verify.py
  experiments/              experiment runners and analyses (E4, component ablation), see its README
  results/                  one folder per experiment
  analysis/                 derived reports
tests/                      pytest suite (fake LLM, no API key needed); configs/batch_test.toml
maki_models.py              list the models on the MAKI server
```

## The task

Each instance lists books (topic, optionally size, rare flag and series) and shelves (capacity,
optionally size and collection). The model must store every book on a shelf. The rules file of the
instance's difficulty is part of the system prompt.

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

Rule numbers are the same on every level, so statistics per rule are comparable. Attributes that
are not given take the defaults of the rules (size Normal, not rare, no series, collection General).

## How the pipeline works

### 1. Prompt

System message: the task sentence, the rules file, the ontology, and the output format
(`OUTPUT_FORMAT` in `answer_generation.py`). User message: the problem text.

The model may reason first. It must end its reply with one of two final answers: the complete graph
in a ```` ```turtle ```` block, or a last line that contains only `UNSOLVABLE`.

### 2. Final answer

Only the end of the reply is graded (`loop_checker.py`):

1. **`UNSOLVABLE`**: the last non-empty line is exactly `UNSOLVABLE`. Case, Markdown emphasis, a
   trailing period and fence-only lines are ignored. Earlier graphs in the reply are ignored.
2. **Graph**: otherwise the fenced blocks. The block that mentions most books of the problem is
   graded; ties go to the later block. This is the last complete graph, so a snippet before or
   after it is ignored. If that block does not parse, the round is a syntax error, also when an
   earlier draft was valid.
3. **No format**: without a fenced block the whole reply is parsed as Turtle
   (`format_followed = false`).
4. **Empty reply**: a syntax error.

### 3. Check

| Step | What | Reported as |
|---|---|---|
| Parse | Turtle syntax; missing `@prefix` lines are added | `Turtle syntax` |
| Given facts | Missing, invented or renamed books and shelves; changed, omitted or added attributes; `:ParentTopic` links | `Given facts`, `Rule 9` (mode `python`) or `Book/Shelf/Topic Hierarchy Consistency` (mode `shacl`) |
| Rules | `shacl.ttl` with `Ontology.ttl` and RDFS inference | `Rule 1` – `Rule 7` |

`[input] consistency` selects who checks the given facts: `"python"` (default, a comparison in
`loop_checker.py`) or `"shacl"` (the `problem:` shapes of `shacl.ttl`; the expected graph is merged
into the answer first). A SHACL check in `"shacl"` mode takes about 3 s, in `"python"` mode 0.3 s.

`loop_checker.CHECKER_VERSION` names these grading rules and is logged with every round. Results
made with different checker versions should not be compared without re-grading (`rescore.py`).

### 4. Feedback

`[feedback] mode` is the variable most experiments compare:

| Mode | The next user message | Checker inside the loop |
|---|---|---|
| `detailed` | One numbered sentence per violation (at most 20), naming book, shelf and values | yes |
| `raw` | The unchanged pySHACL report, with parse and given-facts problems above it | yes |
| `minimal` | Only "your solution is not valid yet" | yes |
| `self` | A neutral "review your answer" instruction | no: all rounds run, answers are graded afterwards, the last one counts |
| `blind` | The same as `self`, but a time budget is allowed (E4 control) | no |

Two hints can precede the feedback in `detailed`, `raw` and `minimal`: the reply had no final
answer, or it was cut off at the output-token limit (`finish_reason = "length"`).

### 5. When a problem ends

`answer_generation.stop_decision` is the only place that decides this.

| `stop_reason` | Meaning |
|---|---|
| `conforms` | Valid solution |
| `unsolvable_confirmed` | Second `UNSOLVABLE` in a row. After the first one the loop asks "Are you sure?" instead of sending feedback |
| `unsolvable_last_round` | `UNSOLVABLE` in the last round (also with `max_rounds = 1`): nothing is left to confirm it |
| `max_rounds` | Last round, no valid solution |
| `time_budget` | The optional time budget of the problem is used up |
| `unchecked` | `check = false`: one answer, not graded |
| `llm_error` | A request failed and `on_llm_error = "continue"` |

## Running experiments

### `run_batch.py`

```bash
python loop_pipeline/run_batch.py loop_pipeline/configs/my_test.toml --tag my_test
```

| Option | Default | Meaning |
|---|---|---|
| `config` | `configs/batch_loop.toml` | Batch config |
| `--tag` | `batch` | Name of the results folder |
| `--note` | `""` | Free text saved in `experiment.json` |
| `--limit N` | from config | At most N instances per CSV file |
| `--difficulty` | from config | Only `Easy`, `Medium` or `Hard` |
| `--model NAME ...` | from config | Run these models instead of `[llm] model` |
| `--parallel N` | 1 | Run up to N models at the same time. Each model still works through its instances one after another; console lines are prefixed with `[model]` |
| `--resume FOLDER` | – | Continue an interrupted experiment, see below |

Every run creates a new folder `loop_pipeline/results/{YYYY-MM-DD_HHMM}_{tag}/` and never
overwrites an old one.

### Interrupted runs and failed requests

- A failed LLM request (timeout, connection, wrong model name) stops the run by default. The rounds
  logged so far are kept and the error is saved in `experiment.json`.
- Continue with the same config and options plus `--resume`:

  ```bash
  python loop_pipeline/run_batch.py loop_pipeline/configs/my_test.toml --resume loop_pipeline/results/2026-11-16_1200_my_test
  ```

  Every (model, case) that already has a final row is skipped. The others run again from round 1.
  Resuming with different settings (rounds, temperature, feedback mode, consistency, prompt or
  checker version) is refused.
- With `[run] on_llm_error = "continue"` a failed request does not stop the run: that problem gets
  the outcome `llm_error` (counted as a failure) and the next problem starts.
- `[llm] timeout_s` and `max_retries` limit how long one request may take and how often it is
  retried.

### `run_models.py`

A shortcut for a quick comparison of several models, with other defaults: 5 models, `--max-rounds 3`,
one instance per CSV file (all listed ones with `--case-ids`), `precheck = false`,
`on_llm_error = "continue"`.

```bash
python loop_pipeline/run_models.py --tag solv_unsolv --case-ids easy_001 easy_002 medium_001 hard_001
python loop_pipeline/run_models.py --models llama-3.3-70b gemma4-26b --max-rounds 5 --tag llama_gemma
```

If the config has `case_ids` and `--case-ids` is not given, `--limit` still defaults to 1. Pass
`--limit 0` to run all of them. For everything else use `run_batch.py`.

### Experiment runners

The E4 time-budget experiment and the component ablation have their own runners and documentation
in [loop_pipeline/experiments/](loop_pipeline/experiments/README.md). The shared datasets are
described in `loop_pipeline/datasets/*/README.md`.

## Config reference

All paths are relative to `loop_pipeline/`. Text values need double quotes. Keys with a default may
be left out; a missing required key or a wrong value stops the run with a message that names the
file and the key.

| Key | Default | Meaning |
|---|---|---|
| `[input] instances_files` | required | Instance CSV files |
| `[input] ontology_file`, `shacl_file` | required | Ontology (part of the system prompt) and SHACL shapes |
| `[input.rules_files] Easy/Medium/Hard` | required | Rules file per difficulty |
| `[input] consistency` | `"python"` | Who checks the given facts: `"python"` or `"shacl"` |
| `[run] difficulties` | `[]` (all) | Filter, e.g. `["Easy"]` |
| `[run] case_ids` | `[]` (all) | Filter, e.g. `["easy_001", "hard_004"]` |
| `[run] limit` | `0` (all) | At most this many instances per CSV file |
| `[run] check` | `true` | `false` = only generate (needs `max_rounds = 1`) |
| `[run] max_rounds` | `3` | `1` = one-shot baseline; `> 1` = feedback loop |
| `[run] precheck` | `false` | `true` = skip instances that are clearly unsolvable. Keep `false` to test Rule 8 |
| `[run] on_llm_error` | `"raise"` | `"raise"` or `"continue"`, see above |
| `[run] time_budget_s`, `time_budget_basis` | none | Time budget per problem; basis `"problem"` (end-to-end) or `"llm"` (response time only). Used by E4 |
| `[llm] model` | required | One model ID or a list |
| `[llm] temperature` | `0.7` | Sampling temperature |
| `[llm] base_url` | MAKI URL | OpenAI-compatible endpoint |
| `[llm] max_tokens` | not sent | Output-token limit per request. The MAKI default is 4096, which reasoning models can use up before they answer |
| `[llm] seed` | not sent | Sampling seed |
| `[llm] timeout_s`, `max_retries` | client default | Request timeout in seconds; automatic retries |
| `[llm] api_key_env` | `"MAKI_API_KEY"` | Environment variable that holds the API key |
| `[feedback] mode` | `"detailed"` | `detailed`, `raw`, `minimal`, `self` or `blind` |
| `[output] ...` | optional | Not used by `run_batch.py` / `run_models.py`; both write to `results/` |

## Results and statistics

```
loop_pipeline/results/{YYYY-MM-DD_HHMM}_{tag}/
    experiment.json   settings, versions, errors, times
    stats.jsonl       one JSON line per round (all models)
    answers/          {case_id}_{model}_round{n}.txt, {case_id}_{model}_raw.txt (latest round)
    problems/         {case_id}.txt, the problem text sent to the models
    summary.md        result tables
```

### Outcomes

Every run of a (model, case) ends with one row that has `final = true` and an `outcome`:

| `outcome` | Meaning |
|---|---|
| `solved` | Valid solution |
| `unsolvable_correct` | Answered `UNSOLVABLE`, and the instance is unsolvable |
| `unsolvable_wrong` | Answered `UNSOLVABLE`, but the instance is solvable |
| `failed` | No valid solution and no `UNSOLVABLE` after the last round |
| `llm_error` | A request failed (`on_llm_error = "continue"`); counts as a failure |
| `checker_mismatch` | The checker accepted a solution for an unsolvable instance (a bug; should never happen) |

A run without a final row is **incomplete** (the experiment was interrupted). All reports leave
incomplete runs out of ratios and averages and show them separately.

### `stats.jsonl`

| Field | Meaning |
|---|---|
| `experiment_id`, `run_id`, `config` | Experiment folder; start time + config name; config file |
| `model`, `temperature`, `feedback_mode`, `consistency`, `max_rounds`, `precheck` | Settings of the run |
| `prompt_version`, `checker_version` | Output format + Rule 8 (`final_answer_v1`); grading rules (`checker_v2`). Missing in older runs |
| `case_id`, `difficulty`, `problem_file`, `rules_file` | Instance, its level, CSV file and rules file |
| `expected_solvable` | Ground truth from the solver |
| `round`, `timestamp`, `answer_source`, `answer_file` | Round number, end time, `"llm"` or `"file"`, saved answer |
| `conforms` | The answer is a valid solution |
| `syntax_valid` | 1 = valid Turtle or `UNSOLVABLE`; 0 = not parsable or empty |
| `unsolvable` | The final answer is `UNSOLVABLE` |
| `format_followed` | The reply ends with `UNSOLVABLE` or contains a fenced block |
| `graded_block` | Which fenced block was graded, e.g. `"3/4"`; `"whole_text"` without fences; `null` for `UNSOLVABLE` or unparsable replies |
| `truncated` | The reply ended at the output-token limit |
| `confirmation_requested`, `unsolvable_confirmed` | This `UNSOLVABLE` got the confirmation question; this `UNSOLVABLE` confirmed the previous one |
| `n_violations`, `by_rule`, `by_source` | Number of violations, per rule and per source (`parse`, `compare`, `shacl`) |
| `violations` | The violations: `source`, `rule`, `focus`, `message`, `values`, `kind` |
| `fixed`, `persisting`, `new` | Compared with the previous round; `null` in round 1 |
| `fixed_violations`, `new_violations` | Which ones, e.g. `"Rule 4 @ S1"` |
| `feedback_received` | The feedback this round answered (`null` in round 1) |
| `prompt_tokens`, `completion_tokens`, `total_tokens`, `finish_reason` | Usage of the LLM call |
| `llm_seconds` (`seconds` = legacy alias) | Response time of this round's request |
| `elapsed_seconds`, `llm_seconds_total` | End-to-end time and LLM time of the problem up to this round |
| `final`, `stop_reason`, `outcome` | Last round of the run, why it ended, result |
| `round_outcome` | What the outcome would be if this round were the last |
| `total_rounds`, `problem_seconds` | Final round only: rounds used; end-to-end time of the problem |
| `unsolvable_identified` | Final round, unsolvable instances: 1 = answered `UNSOLVABLE` |
| `unsolved` | Final round, solvable instances: 1 = no valid solution |
| `time_budget_s`, `time_budget_basis`, `stopped_by_budget` | Time budget, if one was set |
| `evaluation_deferred` | `self`/`blind`: the round was graded after the loop |
| `error` | Error text, only on `llm_error` rows |

In `self` and `blind` mode the rounds are also written to `stats_generation.jsonl` as soon as they
are generated, so usage and latency survive a failed request.

### `experiment.json`

Settings (`models`, `case_ids`, `max_rounds`, `temperature`, `feedback_mode`, `consistency`,
`prompt_version`, `checker_version`, `on_llm_error`, `parallel`, `note`), `errors`, and times:

| Field | Meaning |
|---|---|
| `started`, `finished` | Start and end of the experiment |
| `wall_seconds` (`seconds` = legacy alias) | Wall-clock duration of the experiment |
| `model_times.{model}.batch_seconds` | Wall-clock time of the model: all problems, LLM calls, checks and files |
| `model_times.{model}.llm_seconds` | Only the LLM response time; the difference is pipeline overhead |
| `resumed` | Timestamps of `--resume` calls |

The file is rewritten after each model, so an interrupted experiment keeps the finished models.

## Reports

```bash
# rebuild summary.md (or write it elsewhere with --output)
python loop_pipeline/summarize.py loop_pipeline/results/<folder>

# table.tsv, one row per model, for Excel with a decimal comma
python loop_pipeline/extract.py loop_pipeline/results/<folder>

# one table over the last N finished experiments
python loop_pipeline/results_table.py -n 6 --tag baseline_shacl --csv out.csv --xlsx out.xlsx

# what would another checker version change in saved answers? (read-only)
python loop_pipeline/rescore.py [loop_pipeline/results/<folder> ...] [--output report.md]
```

`summary.md` contains: outcome per model and case; totals per model (solved, incomplete, tokens,
batch and LLM time); answer format and `UNSOLVABLE` confirmations; violations per round with
fixed/new counts; every round in detail; timing per problem.

To compare experiments yourself, load several `stats.jsonl` files (`pip install pandas`):

```python
import pandas as pd
from pathlib import Path
df = pd.concat(pd.read_json(f, lines=True) for f in Path("loop_pipeline/results").glob("*/stats.jsonl"))
runs = df[df["final"]]                                                  # one row per run
runs.groupby(["experiment_id", "model"])["outcome"].value_counts()
```

## Single-problem runs

`answer_generation.py` runs the loop on one problem file. This is useful for debugging the checker
or the feedback.

```bash
python loop_pipeline/answer_generation.py loop_pipeline/configs/full_loop.toml
python loop_pipeline/loop_checker.py <answer_file> [config.toml]     # check one saved answer, no API key
```

| Config | Scenario | LLM calls |
|---|---|---|
| `generate_only.toml` | Generate an answer, no check | 1 |
| `generate_check.toml` | Generate and check once | 1 |
| `full_loop.toml` | Generate, check, feedback loop | 1 to `max_rounds` |
| `check_file.toml` | Check a saved answer | 0 |
| `check_file_loop.toml` | Use a saved answer as round 1, then continue the loop | 0 to `max_rounds - 1` |

These configs use `[input] problem_file` and `rules_file` instead of `instances_files` /
`rules_files`, and `[run] answer_file` (`""` = generate round 1 with the LLM; a path = use this
saved answer as round 1). Answers go to `[output] dir` and statistics are appended to
`[output] log_file`; no results folder or summary is written.

`pipeline_input/problem.txt` is unsolvable (Series1 mixes Genetics and Physics) but passes the
pre-check, so it tests Rule 8.

## Instance generator and solver

```bash
python Problem_instance_generator/generate_instances.py --cases 20 --seed 42 [--out folder]
python Problem_instance_generator/generate_hard_holdout.py --cases 30 --seed 2027
```

`generate_instances.py` writes `generated_data/{easy,medium,hard}_instances.csv` with `--cases`
instances per level, half solvable and half unsolvable. Unsolvable instances still pass the cheap
pre-check, so none is trivially unsolvable. `generate_hard_holdout.py` writes Hard instances that
are in none of the earlier datasets (`KNOWN_CSV_FILES`).

CSV columns: `case_id`, `difficulty`, `seed`, `solvable`, `passes_precheck`, `n_books`, `n_shelves`,
`books`, `shelves`, `topic_hierarchy`, `solution` (one valid assignment of a solvable instance).

| Setting (in `generate_instances.py`) | Value | Meaning |
|---|---|---|
| `SETTINGS` | Easy 6–9 books / 3–4 shelves, Medium 8–11 / 4–5, Hard 11–14 / 5–6 | Size per level; total capacity = books + small slack |
| `P_LARGE`, `P_RARE` | 0.3, 0.3 | A book is Large / rare |
| `P_OVERSIZED`, `P_SPECIAL` | 0.5, 0.5 | A shelf is Oversized / Special |
| `P_UNSPECIFIED` | 0.2 | An optional attribute is left out (defaults apply) |
| `P_SAME_TOPIC_SERIES` | 0.8 | A series shares one top-level topic (otherwise it can never be placed) |

`solver.py` provides `solve(problem)` (exact backtracking; an assignment or `None`),
`check_assignment(problem, assignment)` (a rule check written independently of the solver) and
`passes_precheck(problem)` (necessary conditions only).

## Tests and code quality

```bash
python -m pytest -q            # 237 tests, no API key or network needed, a few minutes
ruff check loop_pipeline/*.py Problem_instance_generator tests
```

Both run on every push and pull request (`.github/workflows/tests.yml`).

| File | Covers |
|---|---|
| `test_tiered_pipeline.py` | Rules files, solver against brute force on 1,500 small problems, checker against `check_assignment`, generator, statistics, loop with a fake LLM |
| `test_checker_extraction.py` | Fenced-block extraction, both consistency modes |
| `test_final_answer_format.py` | Final-answer rules, `UNSOLVABLE` confirmation |
| `test_robustness.py` | Checker v2 block selection, empty and truncated replies, violation keys, stop policy, failed requests, `--resume`, incomplete runs, config |
| `test_run_batch_model.py`, `test_run_batch_parallel.py` | `--model`, `--parallel` |
| `test_e4_*.py`, `test_component_ablation.py`, `test_model_comparison.py` | Experiment runners and analyses |

The `run_batch` tests use their own config, `tests/configs/batch_test.toml`. Do not point tests at
a config in `loop_pipeline/configs/`: those change with the experiments.

When you change the checker or the feedback texts so that a verdict can change, increase
`CHECKER_VERSION` (`loop_checker.py`); for the output format or Rule 8, increase `PROMPT_VERSION`
(`answer_generation.py`). Then run `rescore.py` to see what the change does to saved answers.

## Known limitations

- `UNSOLVABLE` must be spelled exactly. A reply that ends with a variant such as `UNSATISFIABLE`
  is graded as a graph, which usually means a syntax error.
- A reply that contains a valid graph and then ends with `UNSOLVABLE` is graded as `UNSOLVABLE`.
- The checker does not reject properties or classes outside the ontology, and it accepts books and
  shelves without `a :Book` / `a :Shelf` (RDFS inference adds the types).
- Block selection is a heuristic. A final block that only re-assigns some books, after a complete
  draft, is treated as a snippet and the draft is graded.
- On Hard instances Rule 3 uses the `:ParentTopic` links the model writes. A missing link gives a
  `Rule 9` violation and also `Rule 3` violations for books that are actually compatible.
- A time budget is only checked between rounds. One slow request can exceed it; set
  `[llm] timeout_s` to bound that.
- Runs are not deterministic at temperature 0.7 without a seed; repeat experiments with new tags to
  compare.
- The output format before 2026-11-07 ("return only Turtle", `UNSOLVABLE` first) is the git tag
  `turtle-only-format`. Results from before that date used it and are not re-graded by `rescore.py`.
