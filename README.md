# Logically Constrained Answer Generation with LLMs

An LLM assigns books to library shelves under a set of rules and answers in Turtle (RDF).
The answer is checked with an OWL ontology and SHACL shapes. Violations are sent back to the
model as feedback, for up to `max_rounds` rounds.

```
problem + rules + ontology -> LLM -> answer (Turtle) -> check -> valid? -> done
                               ^                          |
                               +------ feedback <---------+ no
```

## Structure

```
Problem_instance_generator/   instance generator (CSV) and exact solver (ground truth)
loop_pipeline/
  run_models.py               run several MAKI models, one results folder per experiment
  run_batch.py                run all instances of the CSV files with one model
  answer_generation.py        run one problem (configs/*.toml)
  loop_checker.py             Turtle parsing + SHACL check
  verbalizer.py               violations -> feedback text
  summarize.py                result tables (summary.md)
  shacl.ttl, pipeline_input/  SHACL shapes, rules (easy/medium/hard), ontology
  configs/                    TOML configs, see configs/README.md
  results/                    experiment results, see results/README.md
tests/                        pytest
```

## Rules per level

| Level | Rules | Rules file |
|---|---|---|
| Easy | 1-4, 8 | `rules_easy.txt` |
| Medium | 1-8 | `rules_medium.txt` |
| Hard | 1-9 | `rules_hard.txt` |

Rule 8: if no valid assignment exists, the model must answer `UNSOLVABLE`.

## Setup

Python 3.11 or newer.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Set the MAKI key (https://maki.uni-mannheim.de/v1) in every new terminal:

```bash
$env:MAKI_API_KEY = "..."       # PowerShell (macOS/Linux: export MAKI_API_KEY=...)
```

## Run

```bash
# several models, chosen instances -> loop_pipeline/results/{date_time}_{tag}/
python loop_pipeline/run_models.py --tag my_test --case-ids easy_001 easy_002 medium_001 medium_004 hard_001 hard_002

# one problem with one config
python loop_pipeline/answer_generation.py loop_pipeline/configs/full_loop.toml

# tests (no API key needed)
python -m pytest -q tests/test_tiered_pipeline.py
```

List the available models: `python maki_models.py`

## Parameters

### `run_models.py` (command line)

| Parameter | Default | Meaning |
|---|---|---|
| `config` | `configs/batch_loop.toml` | Base config |
| `--models` | 5 models in `MODELS` | MAKI model IDs |
| `--case-ids` | all | Instances to run, e.g. `easy_002 hard_002` |
| `--limit` | 1 (all with `--case-ids`) | Instances per difficulty |
| `--max-rounds` | 3 | Max feedback rounds (1 = no feedback) |
| `--tag` | `run` | Name of the results folder |
| `--note` | `""` | Free text saved in `experiment.json` |

### `configs/batch_loop.toml`

| Key | Default | Meaning |
|---|---|---|
| `[input] instances_files` | easy/medium/hard CSV | Generated instances |
| `[input] ontology_file`, `shacl_file` | `Ontology.ttl`, `shacl.ttl` | Ontology and SHACL shapes |
| `[input.rules_files]` | `rules_{level}.txt` | Rules (system prompt) per difficulty |
| `[run] difficulties` | `[]` (all) | Filter, e.g. `["Easy"]` |
| `[run] case_ids` | `[]` (all) | Filter by instance ID |
| `[run] limit` | 0 (all) | Instances per CSV file |
| `[run] check` | `true` | Check the answers |
| `[run] max_rounds` | 3 | Max feedback rounds |
| `[run] precheck` | `false` | `true` = skip clearly unsolvable instances |
| `[llm] model` | `qwen3.5-122b` | MAKI model ID |
| `[llm] temperature` | 0.7 | Sampling temperature |
| `[llm] base_url` | MAKI URL | OpenAI-compatible endpoint |
| `[feedback] mode` | `detailed` | `detailed` or `raw` (pySHACL report) |
| `[output] dir`, `problem_dir`, `log_file` | `runs/batch`, `stats.jsonl` | Output paths (`run_models.py` overrides them) |

`run_models.py` overrides `model`, `max_rounds`, `precheck` (always `false`), `case_ids` and the output paths.
The single-problem configs (`full_loop.toml`, ...) use the same keys plus `problem_file`, `rules_file` and
`answer_file`; see `configs/README.md`.

### Instance generator

`python Problem_instance_generator/generate_instances.py --cases 20 --seed 42 [--out folder]`

| Parameter | Default | Meaning |
|---|---|---|
| `--cases` | 20 | Instances per difficulty (half solvable) |
| `--seed` | 42 | Random seed |
| `--out` | `generated_data/` | Output folder |
| `SETTINGS` (in code) | see file | Books, shelves and slack per difficulty |
| `P_LARGE`, `P_RARE` (in code) | 0.3, 0.3 | Probability a book is Large / rare |
| `P_OVERSIZED`, `P_SPECIAL` (in code) | 0.5, 0.5 | Probability a shelf is Oversized / Special |
| `P_UNSPECIFIED` (in code) | 0.2 | Probability an optional attribute is left out |
| `P_SAME_TOPIC_SERIES` (in code) | 0.8 | Probability a series shares one top-level topic |
