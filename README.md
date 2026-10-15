# OWL and SHACL Solution Validation

This project investigates the use of OWL ontologies and SHACL constraints to validate solutions provided by an LLM. It includes an ontology, SHACL validation rules, test cases, and experiments using multiple MAKI language models to generate RDF/Turtle solutions under different problem settings.

## Project Structure

* **`solution Checker/`** contains the OWL ontology, SHACL shapes, and written specification of the validation rules.
* **`tests/`** contains Turtle (`.ttl`) test cases used to check whether solutions conform to the SHACL constraints.
* **`results/`** stores the outputs of the experiments, organized by problem.
* **`maki_models.py`** contains the model-related functionality used by the experiment scripts.
* **`problem1.py`–`problem3.py`** run experiments with different problem configurations.
* **`test.py`** runs the validation test battery.

## Requirements and Setup

Install the required dependencies:

```bash
pip install rdflib pyshacl openai pytest
```

## Solution Validator

The validator uses an OWL ontology to define the relevant concepts and relationships, and SHACL to check whether generated RDF solutions satisfy the specified rules.

The validation rules are documented in `solution Checker/RULES.md` and implemented in `solution Checker/shacl.ttl`. They cover requirements for books, shelves, topics, storage assignments, shelf capacities, and related consistency constraints.

## Running the Test Battery

From the project root, run:

```powershell
python .\test.py
```

The script loads the ontology and SHACL shapes, then runs the validation checks against the Turtle test files in the `tests` directory. It reports whether each test conforms to the constraints and displays validation messages for failed tests.

## Running a Specific Test

To validate one test file directly with `pySHACL`, run:

```powershell
python -m pyshacl -s ".\solution Checker\shacl.ttl" -e ".\solution Checker\ontology_owl.ttl" -f human ".\tests\Baseline_test.ttl"
```

Replace `Baseline_test.ttl` with the name of another test file in `tests` to validate that file instead.

## Feedback Pipeline – Part A: Checking & Feedback

Checks one LLM answer against the given problem and turns the violations into feedback for the next round. The loop itself (`prompts.py`, `loop.py`) is Part B.

```
LLM answer ──► checker.py ──────────────────────────────────────► verbalizer.py ──► feedback text
               1 extract Turtle / detect "UNSOLVABLE"
               2 parse (rdflib, missing @prefix lines added)
               3 compare with the problem (problems.py)
               4 SHACL (solution Checker/shacl.ttl + ontology_owl.ttl)
```

| File | Status | Purpose |
|---|---|---|
| `problems.py` | new | Books and shelves of problems 1–3 (same data as `problem1–3.py`), plus `is_solvable()` |
| `checker.py` | new | `check(response_text, problem)` → result dict |
| `verbalizer.py` | new | `verbalize(result, mode)` → feedback text |
| `solution Checker/shacl.ttl` | changed | Rule 3/4 messages name the book, shelf and numbers; capacity must be exactly one integer |
| `tests/test_checker.py` | new | 20 tests (existing `tests/*.ttl` + one case per error type) |

`problem1–3.py` are unchanged and remain the single-shot baseline.

### Why the comparison step (3) is needed

SHACL only checks whether the answer is consistent *with itself*. It cannot know what the problem gave. In `results/problem2`, two models "passed" SHACL by changing the problem:

* gemma4-26b changed S5 capacity 3 → 4 (and S7 2 → 1)
* ministral-3-14b changed B14 Physics → ComputerScience (and B17 ComputerScience → Mathematics)

Step 3 reports missing, invented or renamed books and shelves, and changed topics or capacities.

### Usage

```python
from checker import check
from problems import PROBLEMS
from verbalizer import verbalize

result = check(response_text, PROBLEMS["problem2"])
feedback = verbalize(result, "detailed")      # or "raw"
```

Check a saved answer from the command line:

```powershell
python checker.py results\problem2\gemma4-26b_raw.txt problem2
```

Run the tests:

```powershell
pip install pytest
python -m pytest -q tests
```

### `check()` result

```python
{
  "conforms": False,
  "unsolvable": False,        # True if the answer is only "UNSOLVABLE" (no other checks run)
  "violations": [
    {"source": "compare", "rule": "Given facts", "focus": "S5", "values": [],
     "message": "Shelf S5 has capacity 3 in the problem, but you wrote 4. Do not change given facts."},
    {"source": "shacl", "rule": "Rule 4", "focus": "S5", "values": [],
     "message": "A shelf cannot contain more books than its capacity: shelf S5 holds 4 books, but its capacity is 3."}
  ],
  "raw_report": "Validation Report\nConforms: False ..."   # pySHACL text, "" if SHACL did not run
}
```

* `source`: `parse` (invalid Turtle), `compare` (answer differs from the problem), `shacl` (rule violation)
* `rule`: `Rule 1`–`Rule 5` as in `solution Checker/RULES.md`, `Given facts`, or `Turtle syntax`
* `values`: current values of the violated property (e.g. both shelves of a book stored twice)

### Feedback modes (`verbalize`)

Both modes share the same first and last line, so only the description of the violations differs. This is the variable to compare in the evaluation.

* `raw`: the unchanged pySHACL report. Parse/compare problems are listed above it, because SHACL does not produce them.
* `detailed`: one numbered line per violation, e.g.
  ```
  Your solution is not valid yet. I found 1 problem(s):
  1. [Rule 4] A shelf cannot contain more books than its capacity: shelf S5 holds 4 books, but its capacity is 3.
  Fix all problems and return the complete corrected Turtle graph.
  ```

Where the wording comes from: SPARQL constraints (Rules 3 and 4) put the book, shelf and numbers into the message via `shacl.ttl`. Core constraints (`minCount`, `datatype`, ...) cannot, so `verbalizer.py` adds the focus node and current values. A new rule only needs an `sh:message` in `shacl.ttl`; no Python change is required. An LLM-based verbalizer is planned for the next sprint.

### Notes

* `is_solvable()` only holds for rules 1–5. By that check, **problem 2 is unsolvable** (4 Physics books, only S5 with capacity 3).
* SHACL validates the graph as the model wrote it. If the model changed a capacity, step 3 reports the change, and Rule 4 is checked against the changed value.
* The prompts do not yet allow the answer `UNSOLVABLE`. `check()` already recognises it for when Part B adds that option.
