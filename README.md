# Logically Constrained Answer Generation with LLMs

An LLM assigns books to library shelves under a set of rules and answers in Turtle (RDF).
The answer is checked against the problem, an OWL ontology and SHACL shapes. Violations are
turned into feedback and sent back to the model, for up to `max_rounds` rounds.

```
problem + rules + ontology ──► LLM ──► answer (Turtle or UNSOLVABLE) ──► check ──► valid? ── yes ──► done
                                ▲                                                   │
                                └──────────── feedback (verbalized violations) ◄────┘ no
```

Problem instances come from a generator. An exact solver labels each instance as solvable or
unsolvable, so every run can be compared with the ground truth.

Sprint 2 adds two versions of the answer loop. See the [Sprint 2 run instructions](loop_pipeline/answer_loop/README.md).

## Contents

- [Structure](#structure)
- [Setup](#setup)
- [Quick start](#quick-start)
- [The task: rules per difficulty](#the-task-rules-per-difficulty)
- [Running experiments](#running-experiments)
- [Batch config (`batch_loop.toml`)](#batch-config-batch_looptoml)
- [Single-problem runs (`answer_generation.py`)](#single-problem-runs-answer_generationpy)
- [Results](#results)
- [How an answer is checked](#how-an-answer-is-checked)
- [Instance generator and solver](#instance-generator-and-solver)
- [Tests](#tests)
- [Known limitations](#known-limitations)

## Structure

```
Problem_instance_generator/
  generate_instances.py       instance generator -> generated_data/{easy,medium,hard}_instances.csv
  solver.py                   exact solver (ground truth), independent rule check, cheap pre-check
loop_pipeline/
  run_batch.py                run the instances of a batch config with the model(s) in it
  run_models.py               the same for a list of models given on the command line
  answer_generation.py        the generate -> check -> feedback loop (run_loop); also runs one problem
  instances.py                CSV instance -> problem text (user prompt); solution -> Turtle
  loop_checker.py             answer -> Turtle -> compare with the problem -> SHACL
  verbalizer.py               violations -> feedback text
  summarize.py                stats.jsonl -> summary.md
  shacl.ttl                   SHACL shapes (one file for all difficulty levels)
  pipeline_input/             Ontology.ttl, rules_{easy,medium,hard}.txt, problem.txt (example problem)
  configs/                    TOML run configs
  results/                    one folder per experiment
maki_models.py                list the models available on the MAKI server
tests/test_tiered_pipeline.py pytest suite (no API key needed)
```

## Setup

Python 3.11 or newer (the code uses `tomllib`).

```bash
python3 -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

The models run on the MAKI server (`https://maki.uni-mannheim.de/v1`, OpenAI-compatible API).
Set the key in every new terminal:

```bash
export MAKI_API_KEY=...                # PowerShell: $env:MAKI_API_KEY = "..."
```

List the available model IDs: `python maki_models.py`

## Quick start

Run from the repository root:

```bash
# 1. copy the batch config and edit models, case_ids, max_rounds, feedback mode, ...
cp loop_pipeline/configs/batch_loop.toml loop_pipeline/configs/my_test.toml

# 2. run it -> loop_pipeline/results/{YYYY-MM-DD_HHMM}_my_test/
python loop_pipeline/run_batch.py loop_pipeline/configs/my_test.toml --tag my_test

# 3. read loop_pipeline/results/{...}_my_test/summary.md
```

## The task: rules per difficulty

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

## Running experiments

There are two ways to run experiments. Each run is saved as one experiment folder under
`loop_pipeline/results/` (see [Results](#results)).

### `run_batch.py`: everything from the TOML file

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

### `run_models.py`: models and rounds from the command line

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

### Which one to use

| | `run_batch.py` | `run_models.py` |
|---|---|---|
| Models | `[llm] model` in the config (one or a list) | `--models` |
| Settings | Config only | Config + command-line overrides |
| Precheck | As in the config | Always off |
| One model fails (wrong name, timeout, ...) | The run stops; the error is saved in `experiment.json` | Error saved, the other models continue |

Both write the same output: a new folder `results/{YYYY-MM-DD_HHMM}_{tag}/` with `experiment.json`,
`stats.jsonl`, `answers/`, `problems/` and `summary.md`.

## Batch config (`batch_loop.toml`)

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

## Single-problem runs (`answer_generation.py`)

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

## Results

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

### Run time (`experiment.json`)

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

### Statistics (`stats.jsonl`)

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

## How an answer is checked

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

## Instance generator and solver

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

## Tests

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

## Known limitations

- `UNSOLVABLE` must be spelled exactly. Variants such as `UNSCOLVABLE`, `UN_SOLVABLE` or
  `UNSATISFIABLE` are counted as Turtle syntax errors, and the feedback then asks for valid Turtle.
- On Hard instances the topic check (Rule 3) uses the `:ParentTopic` links the model writes. If
  a link is missing, the answer gets a `Rule 9` violation and also `Rule 3` violations for books that are actually compatible.
- Each instance runs once per model at temperature 0.7, so single results vary; repeat experiments
  with new tags to compare.
