# Run configs for the loop pipeline

Each `.toml` file in this folder describes one run of [`answer_generation.py`](../answer_generation.py): which input files to use, which model to call, and which steps of the pipeline to execute.

```
generate (LLM) ──► check (loop_checker.py) ──► valid? ── yes ──► stop
                                               │
                                               no
                                               ▼
                         verbalize errors ──► send as feedback ──► next round
```

## Usage

Run from the repository root:

```bash
export MAKI_API_KEY=...          # not needed for check_file.toml
python loop_pipeline/answer_generation.py loop_pipeline/configs/<config>.toml
```

Without a config argument, `full_loop.toml` is used.

To check a single answer file without a config scenario:

```bash
python loop_pipeline/loop_checker.py <answer_file> [config.toml]
```

## Scenarios

| Config | Scenario | LLM calls | API key |
|---|---|---|---|
| `generate_only.toml` | 1. Generate an answer | 1 | yes |
| `generate_check.toml` | 2. Generate and check once | 1 | yes |
| `full_loop.toml` | 3. Generate, check, feedback loop (default) | 1 to `max_rounds` | yes |
| `check_file.toml` | 4. Check a saved answer | 0 | no |
| `check_file_loop.toml` | 5. Check a saved answer, then feedback loop | 0 to `max_rounds - 1` | only if the answer is invalid |

### 1. `generate_only.toml`: generate an answer
Sends the problem to the LLM and saves the answer. Nothing is checked. Use it to collect raw answers, e.g. for several models, and check them later with scenario 4.

### 2. `generate_check.toml`: generate and check once
Generates one answer and checks it against the problem and the SHACL shapes. No feedback is sent. This is the **one-shot baseline**: how well does the model do without help?

### 3. `full_loop.toml`: full feedback loop
Generates an answer and checks it. If the answer is invalid, the errors are verbalized and sent back to the model, and the model tries again. Stops when the answer is valid or after `max_rounds` rounds.

### 4. `check_file.toml`: check a saved answer
Checks an existing answer file without calling the LLM. Use it after changing `shacl.ttl` or the ontology, or to check answers from `results/`. Set `answer_file` to the file you want to check.

### 5. `check_file_loop.toml`: check a saved answer, then continue the loop
Uses a saved answer as round 1. If it is invalid, the feedback loop continues from there with LLM calls. Use it to test the feedback step on a known wrong answer without paying for a new first answer.

## Settings

All paths are relative to `loop_pipeline/` (absolute paths also work).

| Section | Key | Meaning |
|---|---|---|
| `[input]` | `problem_file` | Problem description (books and shelves); also the first user message |
| | `ontology_file` | OWL ontology, part of the system prompt and used by the SHACL check |
| | `rules_file` | Rules in natural language, part of the system prompt |
| | `shacl_file` | SHACL shapes the answer is validated against |
| `[run]` | `answer_file` | `""` = generate round 1 with the LLM; a path = use this saved answer as round 1 |
| | `check` | `true` = check each answer; `false` = only generate (scenario 1) |
| | `max_rounds` | `1` = no feedback; `> 1` = feedback loop until valid or this many rounds. A saved `answer_file` counts as round 1 |
| | `precheck` | `true` = stop before the LLM call if `is_solvable()` finds the problem certainly unsolvable (capacity, large/rare books, series; topics are not checked); `false` = always send the problem, e.g. to test whether the model answers `UNSOLVABLE` itself (Rule 8) |
| `[llm]` | `model` | Model name on the MAKI server, e.g. `qwen3.5-122b`, `llama-3.3-70b`, `gemma4-26b` |
| | `temperature` | Sampling temperature |
| | `base_url` | API endpoint; the key is read from the environment variable `MAKI_API_KEY` |
| `[feedback]` | `mode` | `"detailed"` = one sentence per violation; `"raw"` = unchanged pySHACL report; `"minimal"` = only "not valid" |
| `[output]` | `dir` | Where answers are written |
| | `log_file` | Statistics log (JSON Lines); one line is appended per round, see [Statistics log](#statistics-log) |

### Combinations that are not allowed

The config is validated before anything runs. These stop with an error:

- `check = false` together with an `answer_file` (nothing would happen)
- `check = false` together with `max_rounds > 1` (the loop needs the check)
- `max_rounds < 1`
- a `precheck` other than `true` or `false`
- an `answer_file` that does not exist
- a feedback `mode` other than `"minimal"`, `"raw"` or `"detailed"`

## Output files

Answers are written to `[output] dir` (statistics: see the next section):

- `{model}_round{n}.txt`: the model's answer in round `n`
- `{model}_raw.txt`: always the latest answer (default input of `loop_checker.py`)

Files are overwritten by the next run. Round files from an earlier, longer run can still be in the folder.

## Statistics log

Every round appends one line to `[output] log_file` (default `loop_pipeline/runs/single/stats.jsonl`; `loop_pipeline/runs/` is not in git). The file is created by the first run and never overwritten, so it collects all runs of all configs. Each line is one JSON object:

```json
{"run_id": "2026-10-14T15:30:12_full_loop", "config": "full_loop.toml", "model": "qwen3.5-122b",
 "temperature": 0.7, "problem_file": "problem.txt", "feedback_mode": "detailed", "max_rounds": 3,
 "timestamp": "2026-10-14T15:30:18", "round": 2, "answer_source": "llm", "answer_file": "qwen3.5-122b_round2.txt",
 "conforms": true, "unsolvable": false, "n_violations": 0, "by_rule": {}, "by_source": {},
 "fixed": 3, "persisting": 0, "new": 0,
 "prompt_tokens": 1850, "completion_tokens": 420, "seconds": 6.3, "finish_reason": "stop", "final": true}
```

| Field | Meaning |
|---|---|
| `run_id` | Start time + config name; the same for all rounds of one run |
| `config` … `max_rounds` | Settings of the run |
| `round`, `timestamp` | Round number and when it finished |
| `answer_source` | `"llm"` or `"file"` (saved answer in scenarios 4 and 5) |
| `conforms`, `unsolvable` | Check result; `unsolvable` = the reply starts with `UNSOLVABLE` (Rule 8), which ends the run without feedback |
| `n_violations`, `by_rule`, `by_source` | Number of violations, split by rule (`Rule 1`–`Rule 7`, `Rule 9` (topic hierarchy), `Given facts`, `Turtle syntax`) and by source (`parse`, `compare`, `shacl`) |
| `fixed`, `persisting`, `new` | Compared with the previous round, by (rule, book/shelf): violations that disappeared, stayed, or appeared. `null` in round 1 |
| `prompt_tokens`, `completion_tokens`, `seconds`, `finish_reason` | LLM call: tokens, response time, stop reason (`"length"` = answer was cut off). `null` for a saved answer |
| `final` | `true` on the last round of a run, so `final == true` gives one line per run |
| `rules_file`, `case_id`, `difficulty` | Rules file of the run; generated instance and its level (`Easy`/`Medium`/`Hard`; `null` for `problem.txt` runs) |
| `expected_solvable`, `precheck` | Ground truth from the exact solver (`Problem_instance_generator/solver.py`); `precheck` setting of the run |
| `outcome` | Final round only: `solved`, `unsolvable_correct`, `unsolvable_wrong` (said UNSOLVABLE on a solvable problem), `failed` (no valid answer after the last round), `checker_mismatch` (should never happen) |

Check fields are `null` when `check = false` (scenario 1). A run stopped by the pre-check (`precheck = true`) writes no line.

Load the log for analysis:

```python
import pandas as pd
df = pd.read_json("loop_pipeline/runs/single/stats.jsonl", lines=True)
runs = df[df["final"]]                                   # one row per run
runs.groupby("model")["conforms"].mean()                 # success rate per model
runs.groupby("feedback_mode")["round"].mean()            # average rounds per feedback mode
runs.groupby(["difficulty", "expected_solvable"])["outcome"].value_counts()   # batch runs
```

## Batch runs: generated instances → LLM (`batch_loop.toml`)

`run_batch.py` connects the instance generator to the loop. For every instance in the CSV files of the config it
converts the instance to problem text (`instances.py`), uses the rules file of its difficulty as the system prompt,
and runs the same generate → check → feedback loop as `answer_generation.py`.

```bash
python Problem_instance_generator/generate_instances.py --cases 20      # 20 per level, half solvable
python loop_pipeline/run_batch.py --difficulty Easy --limit 2           # real MAKI run (MAKI_API_KEY)
python loop_pipeline/run_batch.py loop_pipeline/configs/batch_loop.toml # all instances
```

| Section | Key | Meaning |
|---|---|---|
| `[input]` | `instances_files` | CSV files written by the generator |
| | `ontology_file`, `shacl_file` | One ontology and one SHACL file for all levels |
| `[input.rules_files]` | `Easy`, `Medium`, `Hard` | System prompt per difficulty: `rules_easy.txt` (Rules 1–4, 8), `rules_medium.txt` (1–8), `rules_hard.txt` (1–9) |
| `[run]` | `difficulties`, `case_ids` | Filters (`[]` = all) |
| | `limit` | At most this many instances per CSV file (`0` = all) |
| | `check`, `max_rounds`, `precheck` | As above; keep `precheck = false` so unsolvable instances reach the model |
| `[output]` | `dir` | Answers as `{case_id}_{model}_round{n}.txt` |
| | `problem_dir` | Problem text sent to the model, `{case_id}.txt` (`""` = not written) |
| | `log_file` | Same statistics log as above, with `case_id`, `difficulty`, `expected_solvable`, `outcome` |

## Several models: `run_models.py`

`run_models.py` runs `batch_loop.toml` for a list of MAKI models (overrides: model, `max_rounds`,
`precheck = false`, output paths). Each call is one experiment with its own folder in
`loop_pipeline/results/` (see `results/README.md`), including a `summary.md` with the result tables.

```bash
python loop_pipeline/run_models.py --tag solv_unsolv --case-ids easy_001 easy_002 medium_001 medium_004 hard_001 hard_002
python loop_pipeline/run_models.py --tag llama_5rounds --models llama-3.3-70b --max-rounds 5 --note "more rounds for llama"
python loop_pipeline/summarize.py loop_pipeline/results/<folder>      # rebuild summary.md
```

## Creating a new config

Copy the scenario closest to what you need and change only the values. Every config contains all keys; there are no hidden defaults in the code. Example: run the full loop with Llama and raw SHACL feedback:

```toml
[llm]
model = "llama-3.3-70b"

[feedback]
mode = "raw"
```
(Change these two values in a copy of `full_loop.toml`; leave the other sections as they are.)
