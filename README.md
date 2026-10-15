# Logically Constrained Answer Generation with LLMs

Can an LLM solve a small constraint problem correctly, and can it repair its answer when a formal checker tells it what is wrong?

The task: assign books to library shelves so that every book is on exactly one shelf, each shelf only holds books of its own topic, and no shelf exceeds its capacity. The LLM answers with an RDF graph in Turtle syntax. The answer is validated with an OWL ontology and SHACL shapes. If it is invalid, the violations are turned into feedback text and sent back to the model, for up to `max_rounds` rounds.

```
problem.txt ─┐
rules.txt   ─┼─► LLM ──► answer (Turtle) ──► check ──► valid? ── yes ──► done
ontology    ─┘    ▲                           │
                  │                           no
                  └──── feedback text ◄── verbalize violations
```

Every round is logged to `loop_pipeline/stats.jsonl` for later analysis.

## Repository structure

```
.
├── loop_pipeline/
│   ├── answer_generation.py     # entry point: config → prompt → LLM → check → feedback loop → stats log
│   ├── loop_checker.py          # check(answer, problem, shacl, ontology) → result dict; also runnable on its own
│   ├── verbalizer.py            # verbalize(result, mode) → feedback text ("detailed" or "raw")
│   ├── shacl.ttl                # SHACL shapes for rules 1–5
│   ├── configs/                 # one TOML file per scenario + README.md with all settings
│   ├── pipeline_input/
│   │   ├── problem.txt          # the problem instance (books and shelves)
│   │   ├── rules.txt            # rules in natural language (part of the system prompt)
│   │   ├── ontology_owl.ttl     # OWL ontology (system prompt + SHACL validation)
│   │   └── medium_instances.csv # generated problem instances, not used by the pipeline yet
│   ├── {model}_round{n}.txt     # model answers of the last run
│   ├── stats.jsonl              # statistics log, one line per round, appended across runs
│   └── notes.txt                # working notes and TODOs
├── tests/
│   ├── test_checker.py          # pytest suite (currently broken, see Known issues)
│   └── *.ttl                    # hand-written answers: valid baseline + one per rule violation
├── maki_models.py               # lists the models available on the MAKI server
└── requirements.txt
```

## Setup

Python 3.11 or newer is required (`tomllib`). The project was developed with 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export MAKI_API_KEY=...          # key for https://maki.uni-mannheim.de/v1
python maki_models.py            # optional: list available models
```

The API key is only needed for runs that call the LLM. Checking a saved answer works without it.

## Usage

Run from the repository root and pass a config file:

```bash
python loop_pipeline/answer_generation.py loop_pipeline/configs/full_loop.toml
```

| Config | What it does |
|---|---|
| `generate_only.toml` | Generate one answer, no check |
| `generate_check.toml` | Generate and check once (one-shot baseline) |
| `full_loop.toml` | Generate, check, feedback loop up to 3 rounds (default without argument) |
| `check_file.toml` | Check a saved answer, no LLM call |
| `check_file_loop.toml` | Check a saved answer, then continue the feedback loop |

Model, temperature, input files, feedback mode, number of rounds and output locations are set in the config. All settings and the statistics log fields are documented in [loop_pipeline/configs/README.md](loop_pipeline/configs/README.md).

Check a single answer file directly:

```bash
python loop_pipeline/loop_checker.py loop_pipeline/qwen3.5-122b_round1.txt
```

## How the pipeline works

### 1. Input and prompt
`problem.txt` is parsed into books (`{id: topic}`) and shelves (`{id: (topic, capacity)}`). Expected format:

```
Books:
- B1: Biology

Shelves:
- S1: Biology, capacity 2
```

Before any LLM call, `is_solvable()` checks that every topic has enough shelf capacity for its books. If not, the run stops with `unsolvable`. This check only covers rules 1–5.

The system prompt contains the rules, the ontology and the required output format. The user message is the problem text.

### 2. Checking (`loop_checker.py`)
1. **Extract** the Turtle from the answer (removes Markdown fences); an answer of only `UNSOLVABLE` is recognised.
2. **Parse** with rdflib; missing `@prefix` lines are added automatically.
3. **Compare with the problem**: missing, invented or renamed books and shelves, and changed topics or capacities. SHACL cannot detect this on its own, because it only checks that the answer is consistent with itself. In earlier experiments, models "passed" SHACL by changing a shelf capacity or a book's topic.
4. **SHACL validation** against `shacl.ttl` and `ontology_owl.ttl`.

Each violation is labelled with a rule: `Rule 1`–`Rule 5` (see `rules.txt`), `Given facts` (step 3) or `Turtle syntax` (step 2).

### 3. Feedback (`verbalizer.py`)
- `detailed`: one numbered sentence per violation, naming the book or shelf and the values.
- `raw`: the unchanged pySHACL report, with the parse and comparison problems listed above it.

The feedback is added to the conversation: the model's previous answer as an assistant message, the feedback as a new user message. Comparing the two modes is one of the planned evaluations.

### 4. Statistics (`stats.jsonl`)
One JSON line per round: run settings, check result, violations per rule and per type, violations fixed / persisting / new compared with the previous round, tokens, response time and stop reason. Load it with `pandas.read_json("loop_pipeline/stats.jsonl", lines=True)`.

## Rules

1. Every book has exactly one topic.
2. Every book is stored on exactly one shelf.
3. A shelf only contains books of its own topic.
4. A shelf holds no more books than its capacity (exactly one integer capacity).
5. Every shelf has exactly one topic.


## Next steps

From `loop_pipeline/notes.txt`:

1. Parse the generated instances in `medium_instances.csv` into problem files.
2. Extend the rules, ontology and SHACL shapes for the new attributes in those instances (book size, rare books, series, shelf collection and supported size).
3. Test the loop with harder instances and weaker models.
4. Later: generate the SHACL shapes automatically from the ontology and rules.
