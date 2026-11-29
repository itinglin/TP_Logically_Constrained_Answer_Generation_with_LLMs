# Sprint 2 answer loop

**Sprint 2 uses 20 Hard problems with six wordings per problem.** A full run covers 120 prompts for each pipeline version and answer model.

Loop 1 prepares two files for the Hard rules. The ontology defines the words an answer should use, such as book and shelf. SHACL defines checks, such as whether a shelf holds more books than its capacity. Loop 2 loads those files and asks an LLM to solve a specific problem. Both versions reuse the Sprint 1 generation and feedback loop.

## Sprint 2 experiment options

Use `generated_shacl_loop` for **V1** and `gold_shacl_loop` for **V2**. Both default to Hard and accept the options below.

| Option | What it changes | Default |
| --- | --- | --- |
| `--case ID` | Selects a problem. Repeat it for several, for example `--case hard_001 --case hard_002`. | `hard_001` |
| `--all-cases` | Runs all 20 Hard problems. Pair it with `--variant all` to cover all six wordings. | Off |
| `--variant NAME` | Selects one Sprint 2 wording (`pv1`, `pv2a`, `pv2b`, `pv2c`, `pv3a`, `pv3b`) or all six with `all`. | `pv1` |
| `--model NAME` | Chooses the model that answers this run. | `maki-chat` |
| `--shape-model NAME` | Chooses whose previously saved Loop 1 files to load. The included choices are `maki-chat` and `qwen3.5-122b`. | `maki-chat` |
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

These commands run the same first Hard problem with the PV1 wording. The program uses `maki-chat` to answer and automatically picks the saved Hard files. Each run allows up to three rounds by default.

## How V1 and V2 check answers

```mermaid
flowchart TD
    P["Selected problem text"] --> A["Answer model writes Turtle"]
    S["Verified Loop 1 files"] --> A
    A -->|"V1"| V1["Check with generated SHACL"]
    A -->|"V2"| V2["Convert vocabulary and check with Gold SHACL and given facts"]
    V1 -->|"Violations, retry"| A
    V2 -->|"Violations, retry"| A
    V1 -->|"Pass"| G["Independent Gold check with given facts"]
    G --> R["Save the final reply and outcome"]
    V2 -->|"Pass"| R
```

The Loop 1 ontology and the Loop 1 SHACL go into the model's prompt in both versions, so the prompts are identical and only the validator in the loop differs. V2 converts the answer to the team's standard vocabulary for validation and reports violations in the model's vocabulary. With fixed naming, the vocabularies already match.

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

The runner loads `Ontology.ttl` and `SHACL.ttl` from `Shape synthesis loop/Loop1_output/<shape-model>/Hard/`. It reads `status.json` to confirm that the files are verified. The included `maki-chat` and `qwen3.5-122b` bundles can each be reused for all 20 problems and all six wordings.

## Find the results

The terminal prints the output path. By default it is under `loop_pipeline/results/`, in a new folder with a timestamp and either `generated_shacl` for V1 or `gold_shacl` for V2. Each case and prompt variant gets a subfolder such as `hard_002_pv2b/`.

| File | What to look for |
| --- | --- |
| `result.json` | Final reply, outcome, round count, the model that answered, and which saved rules were used |
| `stats.jsonl` | Per-round checks, feedback, and model usage |
| `problem.txt` | The prompt text for that case |
| `*_roundN.txt` and `*_raw.txt` | The replies generated during the run and a copy of the latest one |

For V1, use `result.json` for the final verdict. If the generated SHACL passes but the Gold check fails, the outcome is `gold_rejected` and both check results are recorded.

## Run the offline tests

```bash
python -m pytest -q tests/test_answer_loops.py
```
