# Sprint 2 answer loop

**Sprint 2 uses 20 problems per difficulty.** Hard has six wordings per problem (120 prompts); Easy and Medium use the CSV wording until their six wordings exist.

**The defaults are the main pipeline (P3):** Loop 1 shapes from the self-test gate with free naming, every verified Loop 1 run, the mapping written by call B in every answer, V1 in the loop and the gold score at the end. The upper bound (P1, P2) uses `--shape-gate gold --naming fixed`. The design is in the project doc `sprint2_experiment_design_v2.md`.

Loop 1 prepares two files per difficulty. The ontology defines the words an answer should use, such as book and shelf. SHACL defines checks, such as whether a shelf holds more books than its capacity. Loop 2 loads those files and asks an LLM to solve a specific problem. Both versions reuse the Sprint 1 generation and feedback loop.

## Sprint 2 experiment options

Use `generated_shacl_loop` for **V1** and `gold_shacl_loop` for **V2**. Both default to Hard and accept the options below.

| Option | What it changes | Default |
| --- | --- | --- |
| `--case ID` | Selects a problem. Repeat it for several, for example `--case hard_001 --case hard_002`. | `hard_001` |
| `--all-cases` | Runs all 20 Hard problems. Pair it with `--variant all` to cover all six wordings. | Off |
| `--variant NAME` | Selects one Sprint 2 wording (`pv1`, `pv2a`, `pv2b`, `pv2c`, `pv3a`, `pv3b`) or all six with `all`. | `pv1` |
| `--model NAME` | Chooses the model that answers this run. | `maki-chat` |
| `--shape-model NAME` | Chooses whose previously saved Loop 1 files to load, for example `maki-chat`, `qwen3.5-122b` or `qwen3.8-27b-thinking`. | `maki-chat` |
| `--difficulty LEVEL` | `Easy`, `Medium` or `Hard`. | `Hard` |
| `--shape-gate self\|gold` | Loads Loop 1 results from the self-test gate (`Loop1_output_self/<model>/<naming>/<level>/`, main pipeline) or from the gold-judge gate (`Loop1_output/`, upper bound). | `self` |
| `--naming free\|fixed` | Loads free-name or fixed-name Loop 1 results. | `free` |
| `--shape-run all\|NAME` | Self gate: runs every verified Loop 1 run (one output subfolder per run) or one run folder. | `all` |
| `--mapping FILE` | Variant (P4): a `mapping.json` from call C for one Loop 1 run. Without it, call B writes the mapping. | none |
| `--max-rounds N` | Limits how many rounds a problem can take. | 3 |

Choose either `--case` or `--all-cases` when specifying problems. Add `--help` to either entry point to see the full command reference.

## Quick start

Open the repository root, the folder containing `requirements.txt`. Use Python 3.11 or later and install the dependencies.

```bash
python -m pip install -r requirements.txt
```

Set `MAKI_API_KEY` in the same terminal. Replace `your-key` with your MAKI key.

| Terminal | Command |
| --- | --- |
| macOS or Linux | `export MAKI_API_KEY="your-key"` |
| Windows PowerShell | `$env:MAKI_API_KEY = "your-key"` |

Run both versions on the same problem to see how their checks behave.

```bash
python -m loop_pipeline.answer_loop.generated_shacl_loop --case hard_001 --variant pv1
python -m loop_pipeline.answer_loop.gold_shacl_loop --case hard_001 --variant pv1
```

These commands run the same first Hard problem with the PV1 wording, using every verified self-gate Loop 1 run of `maki-chat` (run Loop 1 first, see `Shape synthesis loop/README.md`). Each run allows up to three rounds by default.

Upper bound with the existing gold-gate shapes:

```bash
python -m loop_pipeline.answer_loop.generated_shacl_loop --shape-gate gold --naming fixed --all-cases --variant all   # P1
python -m loop_pipeline.answer_loop.gold_shacl_loop --shape-gate gold --naming fixed --all-cases --variant all        # P2
```

## How V1 and V2 check answers

```mermaid
flowchart TD
    P["Selected problem text"] --> A["Answer model writes Turtle (call B)"]
    S["Verified Loop 1 ontology + SHACL"] --> A
    A -->|"### MAPPING (free naming)"| V1
    A -->|"V1"| V1["Decisions + trusted facts, Loop 1 SHACL"]
    A -->|"V2"| V2["Full answer + given facts, gold SHACL"]
    V1 -->|"Violations, retry"| A
    V2 -->|"Violations, retry"| A
    V1 -->|"Pass or round limit"| G["Gold score: decisions + trusted facts, gold SHACL"]
    V2 -->|"Pass or round limit"| G
    G --> R["Save the final reply, outcome and loop_vs_gold"]
```

The Loop 1 ontology and the Loop 1 SHACL go into the model's prompt in both versions, so the prompts are identical and only the validator in the loop differs.

**Trusted facts (V1).** In a real system the books and shelves are stored data; the model only decides the placements. V1 therefore reads only the `:storedOn` triples of the answer and adds the facts (topics, sizes, rarity, series, capacities, topic hierarchy) from the problem file, translated into the model's vocabulary. The Loop 1 rule shapes then catch a missing placement (Rule 2) or an invented book. A model cannot change a capacity by restating it, so Loop 1 needs no fact shapes. In PV2c the books have no IDs, so their stated attributes are used only to tell which book is which.

**V2** keeps the Sprint 1 check in the loop: the full answer, including the restated facts, is compared with the given facts and checked with the gold SHACL. V2 converts the answer to the team's standard vocabulary for validation and reports violations in the model's vocabulary. With fixed naming, the vocabularies already match.

**Gold score (both versions).** Every final answer that is not `UNSOLVABLE` is scored the same way: its decisions plus the trusted facts, checked with the gold SHACL. This also happens when the round limit is reached with violations. `outcome` comes from this score. `loop_conforms`, `gold_conforms` and `loop_vs_gold` (`both_pass`, `false_accept`, `false_alarm`, `both_fail`) record how the loop validator's last verdict compares with the gold score.

If the round limit is reached, the run saves the last reply and its outcome. Both versions use the existing confirmation protocol for a final `UNSOLVABLE` claim and grade the claim against the exact solver.

## Problems and prompt variants

The Sprint 2 problem IDs run from `hard_001` through `hard_020`. The six wordings describe the same underlying problem. For example, `--case hard_001 --variant pv1` and `--case hard_001 --variant pv2b` use the same books, shelves, and rules.

| Variant | How the books are described |
| --- | --- |
| `pv1` | A list of the attributes of each book |
| `pv2a` | A list by book with some default attributes omitted |
| `pv2b` | Books grouped by topic, with their IDs |
| `pv2c` | Counts grouped by topic and attributes |
| `pv3a` | One sentence per book and shelf |
| `pv3b` | Prose that combines descriptions of similar books |

In PV2c the model assigns unique IDs to anonymous books. The checker matches the number of books with each combination of topic, size, rarity and series.

- Repeat `--case` to run several problems, for example `--case hard_001 --case hard_002`.
- Use `--case hard_001 --variant all` to run all six versions of one prompt.
- Use `--all-cases --variant all` to run all 120 Hard prompts for the selected entry point and model. Each prompt can use up to the configured number of rounds.

To run the full Sprint 2 set:

```bash
python -m loop_pipeline.answer_loop.generated_shacl_loop --all-cases --variant all
python -m loop_pipeline.answer_loop.gold_shacl_loop --all-cases --variant all
```

## Where the saved rules come from

The runner loads `Ontology.ttl` and `SHACL.ttl` from `Shape synthesis loop/Loop1_output_self/<shape-model>/<naming>/<level>/<experiment>_r<n>/` (self gate, one folder per Loop 1 run; by default every verified run) or from `Shape synthesis loop/Loop1_output/<shape-model>/<level>/` (gold-judge gate). It reads `status.json` to confirm that the files are verified. Each run is reused for all prompts of its level. With several runs, the output folder has one subfolder per run, and `result.json` records it in `shape_run`.

## Mapping (free naming only)

With free naming the Loop 1 model chooses its own names, so a mapping (standard term -> model term) is needed to put the trusted facts into the model's vocabulary and to score the decisions. With fixed naming there is no mapping.

**Default: call B writes it.** The answer prompt lists the standard names with their kind, domain and range, and asks for a `### MAPPING` section with one JSON object before the final Turtle block. Every answer is checked on its own mapping: every standard name answered (or `null`), each ontology term used once, declared in the Loop 1 ontology with the right kind, and the namespace of the ontology. A missing or invalid mapping is a `[Mapping]` violation of that round. `result.json` keeps the mapping of the final answer in `answer_mapping`.

**Variant (P4): call C.** A separate call, possibly with another model, writes `mapping.json` once per Loop 1 run:

```bash
python -m loop_pipeline.answer_loop.mapping_call \
    --bundle "Shape synthesis loop/Loop1_output_self/qwen3.5-122b/free/Hard/<run folder>" --model maki-chat
python -m loop_pipeline.answer_loop.generated_shacl_loop --shape-model qwen3.5-122b --shape-run <run folder> \
    --mapping "Shape synthesis loop/Loop1_output_self/qwen3.5-122b/free/Hard/<run folder>/mapping_maki-chat.json"
```

Call C checks its reply only for structure and against the Loop 1 ontology (every concept answered, names unique, declared with the right kind) and sends problems back for up to three rounds. A concept the ontology does not model may be answered with `null`; it is listed under `missing`. The log of the call is saved as `mapping_<model>_call_c.json`.

## Find the results

The terminal prints the output path. By default it is under `loop_pipeline/results/`, in a new folder with a timestamp and either `generated_shacl` for V1 or `gold_shacl` for V2. Each case and prompt variant gets a subfolder such as `hard_002_pv2b/`.

| File | What to look for |
| --- | --- |
| `result.json` | Final reply, outcome, round count, the model that answered, and which saved rules were used |
| `stats.jsonl` | Per-round checks, feedback, and model usage |
| `problem.txt` | The prompt text for that case |
| `*_roundN.txt` and `*_raw.txt` | The replies generated during the run and a copy of the latest one |

Use `result.json` for the final verdict of both versions. `round_validator_result` is the loop validator's last check and `gold_result` the gold score; `loop_vs_gold` compares the two (`false_accept` = the loop validator passed an answer that gold rejects).

## Run the offline tests

```bash
python -m pytest -q tests/test_answer_loops.py tests/test_self_gate_and_mapping.py
```
