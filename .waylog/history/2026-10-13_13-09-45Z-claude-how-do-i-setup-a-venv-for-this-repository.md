# How do I setup a venv for this repository?
_Exported on 10/13/2026 at 15:10:40 GMT+2 from Claude via WayLog_


**User**

How do I setup a venv for this repository?

---


**Claude**

The repo has no requirements file, so you'll need to install the dependencies yourself. From the imports, they are `openai`, `pyshacl` and `rdflib`.

From the repo root:

```bash
cd /Users/maximilianalpgruder/Documents/TP_Logically_Constrained_Answer_Generation_with_LLMs

python3 -m venv .venv
source .venv/bin/activate

pip install --upgrade pip
pip install openai pyshacl rdflib
```

To leave the venv, run `deactivate`.

Optional steps:
- **Freeze the dependencies.** Run `pip freeze > requirements.txt`. Other people can then run `pip install -r requirements.txt`.
- **Ignore the venv in git.** Run `echo ".venv/" >> .gitignore`. The repo has no `.gitignore` yet, so the folder would otherwise show up as untracked.
- **API key.** `openai` is imported, probably by [maki_models.py](maki_models.py). Check that file for which environment variable it reads, such as `OPENAI_API_KEY`, or for a different base URL, and export it before running.
- **VS Code interpreter.** Run "Python: Select Interpreter" and pick `.venv/bin/python`.

I can add the `requirements.txt` and `.gitignore` for you if you want.

---


**User**

pip install openai pyshacl rdflib

---


**User**

[Request interrupted by user for tool use]

---


**User**

create a requirements file for this repository.

---


**Claude**

I created [requirements.txt](requirements.txt) with the three third-party packages the code imports: `openai`, `pyshacl` and `rdflib`. I left the versions unpinned because nothing has been installed yet, so there are no versions to freeze.

To set up the venv, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Once the install works, you can run `pip freeze > requirements.txt` to pin the exact versions.

---


**User**

<local-command-caveat>The command below was run directly in Claude Code, not sent to you as a request, and its output goes straight to the user. It's recorded here as context for later messages.</local-command-caveat>

---


**User**

> /model

---


**User**

> ⎿ Set model to `claude-opus-5-5`

---


**User**

analyse the repository and explain how the pipeline works. Shor what each step takes as input and output.

---


**Claude**

The repo has two pipelines. The first is a single-shot experiment: [problem1.py](problem1.py) to [problem3.py](problem3.py) prompt LLMs once and save the results. The second is a check-and-feedback pipeline ([checker.py](checker.py) and [verbalizer.py](verbalizer.py)), which grades one LLM answer and turns its errors into feedback. The loop that sends that feedback back to the LLM ("Part B": `prompts.py`, `loop.py`) isn't written yet.

## The task

An LLM gets books, each with a topic, and shelves, each with a topic and a capacity. It has to assign every book to a shelf and return the result as an RDF graph in Turtle (a text format for RDF). The rules are in [solution Checker/RULES.md](solution%20Checker/RULES.md):

1. Every book has exactly one topic.
2. Every book is stored on exactly one shelf.
3. A book's topic matches its shelf's topic.
4. A shelf holds no more books than its capacity, and the capacity is an integer.
5. Every shelf has exactly one topic.

## Pipeline 1: single-shot experiment

Each `problemN.py` script runs these steps for each of the 5 MAKI models (gemma4-26b, llama-3.3-70b, ministral-3-14b, qwen3.5-122b and qwen3.6-36b):

| Step | Input | Output |
|---|---|---|
| 1. Prompt the model through the MAKI API (OpenAI client, `MAKI_API_KEY`, temperature 0.7) | Hard-coded `PROMPT` with books, shelves, rules and RDF requirements | Raw text, saved as `results/problemN/<model>_raw.txt` |
| 2. Extract the Turtle (remove Markdown code fences) | Raw text | `<model>.ttl` |
| 3. Parse with rdflib | `.ttl` file | rdflib `Graph`, or a parse error |
| 4. SHACL validation with pySHACL | Graph, plus [shacl.ttl](solution%20Checker/shacl.ttl) and [ontology_owl.ttl](solution%20Checker/ontology_owl.ttl), with RDFS inference | Whether it conforms, plus the report in `<model>_validation.txt` |
| 5. Summarize | Results for each model | `experiment_summary.csv` |

The three scripts differ slightly:
- **Problem 1** is small (5 books, 3 shelves). It only saves the raw answers and `results.json`, with no validation.
- **Problem 2** has 18 books and 7 shelves. It runs the full flow above.
- **Problem 3** has 42 books and 12 shelves. It also has its own Python rule checks (`check_solution`), saved as `<model>_rule_checks.txt`.

## Pipeline 2: check and feedback

```
LLM answer ──► check(response_text, problem) ──► result dict ──► verbalize(result, mode) ──► feedback text
```

**[problems.py](problems.py)** holds the problem data that `check()` compares against.
- Input: none, since the data is defined in the file.
- Output: `PROBLEMS[name] = {"books": {"B1": "Biology", ...}, "shelves": {"S1": ("Biology", 3), ...}}`. The file also provides `is_solvable()`, which checks that each topic has enough total shelf capacity. By that check, problem 2 is unsolvable: it has 4 Physics books and one Physics shelf with capacity 3.

**[checker.py](checker.py)**, `check(response_text, problem)`, runs these sub-steps:

| Sub-step | Input | Output |
|---|---|---|
| a. Detect "UNSOLVABLE" | Raw text | If the answer is only that word, it returns `unsolvable=True` and stops |
| b. `extract_turtle` | Raw text | Turtle string with fences removed |
| c. `parse_turtle` | Turtle string | `Graph`. If parsing fails, it retries once with default `@prefix` lines added. If it still fails, it records a violation with `source="parse"` and stops |
| d. `shacl_check` | Graph | SHACL violations (rule, focus node, message, values) and the raw pySHACL report text |
| e. `compare_with_problem` | Graph and problem | Violations with `source="compare"`: missing or invented books and shelves, changed topics or capacities |

It returns:
```python
{"conforms": bool, "unsolvable": bool,
 "violations": [{"source", "rule", "focus", "message", "values"}, ...],
 "raw_report": str}
```

Step e exists because SHACL only checks whether the graph is consistent with itself. In `results/problem2`, two models passed SHACL by changing the problem data. gemma4-26b raised S5's capacity from 3 to 4, and ministral-3-14b changed B14's topic from Physics to ComputerScience.

**[verbalizer.py](verbalizer.py)**, `verbalize(result, mode)`, turns the result dict into feedback text for the next LLM round.
- `raw`: the unchanged pySHACL report, with any parse or compare problems listed above it.
- `detailed`: one numbered line per unique violation, such as `[Rule 4] ... shelf S5 holds 4 books, but its capacity is 3.` It adds the focus node and current values where the SHACL message doesn't already include them.
- Both modes use the same first and last line, so the comparison between them only measures how the violations are described.

You can run it on a saved answer from the command line:
```bash
python checker.py results/problem2/gemma4-26b_raw.txt problem2
```

## Tests

- The [tests/](tests/) folder has `.ttl` test cases: a valid baseline, a book with no topic, a book stored twice, a topic mismatch and a capacity overflow.
- [tests/test_checker.py](tests/test_checker.py) runs `check()` against those files and against one case for each error type.

## What's missing

- **No feedback loop yet.** Nothing sends the verbalizer's output back to the model; that is Part B.
- **README mentions a file that doesn't exist.** It says to run `test.py`, but the repo has no `test.py`. The tests run with `python -m pytest tests`.
- **Problem data is stored twice.** It's in each `problemN.py` prompt and again in `problems.py`, and the two can drift apart.
- **Prompts don't allow "UNSOLVABLE".** `check()` already handles that answer, but the current prompts never offer it, even though problem 2 can't be solved.

---


**User**

where is the problems.py file used?

---


**Claude**

There's an issue with the selected model (auto). It may not exist or you may not have access to it. Run --model to pick a different model.

---


**User**

where is the problems.py file used?

---


**Claude**

Only two places use it, and the experiment scripts aren't one of them.

1. **[checker.py:179-183](checker.py#L179-L183)** imports it, but only inside the `if __name__ == "__main__":` block, the code that runs when you call checker.py from the command line. `PROBLEMS[problem_name]` there turns the name you pass (e.g. `problem2`) into the problem data for `check()`. The `check()` function never imports `problems.py`; whoever calls it passes the problem in as an argument.

2. **[tests/test_checker.py:12](tests/test_checker.py#L12)** imports `PROBLEMS` and `is_solvable`:
   - `P1 = PROBLEMS["problem1"]` is the problem most of the checker tests compare against.
   - `test_is_solvable` ([line 135](tests/test_checker.py#L135)) asserts that problems 1 and 3 are solvable and problem 2 isn't.

[problem1.py](problem1.py) to [problem3.py](problem3.py) don't use it at all; each one has its own books and shelves typed into its prompt. So the data exists twice, and nothing checks that `problems.py` still matches the prompts. Its main use will be in the future feedback loop (Part B), which will need to pass the right problem to `check()` on every round.

---


**User**

what is the difference between checker.py and test_checker.py? What are their purposes?

---


**Claude**

[checker.py](checker.py) is part of the pipeline: it grades LLM answers. [tests/test_checker.py](tests/test_checker.py) is the test suite that checks whether checker.py grades them correctly.

## checker.py: the grader

It takes one LLM answer and the problem it was meant to solve, and decides whether the answer is a valid solution. The main function is `check(response_text, problem)`:

1. If the answer is only "UNSOLVABLE", it marks it so and stops.
2. It removes Markdown code fences and parses the Turtle. If parsing fails, it retries once with the default `@prefix` lines added.
3. It runs the SHACL rules (Rules 1 to 5).
4. It compares the graph with the problem to catch changed, missing or invented books and shelves.
5. It returns `{conforms, unsolvable, violations, raw_report}`.

The output goes to [verbalizer.py](verbalizer.py), which turns it into feedback for the LLM. You can also run checker.py by hand: `python checker.py <answer file> <problem>`.

## test_checker.py: the tests

This file runs under pytest (`python -m pytest -q tests`). No LLM is called. It uses a hand-written valid solution for problem 1 (`VALID_P1`) and breaks one thing at a time, then asserts that checker.py reports the right violation:

| Test group | What it checks |
|---|---|
| Existing `.ttl` files ([lines 41-55](tests/test_checker.py#L41-L55)) | Each file in `tests/` (baseline, no topic, stored twice, topic mismatch, capacity exceeded) triggers exactly the expected rule in [shacl.ttl](solution%20Checker/shacl.ttl) |
| `check()` cases ([lines 60-121](tests/test_checker.py#L60-L121)) | The valid answer passes, a missing prefix is repaired, plus one case for each error type: parse error, "UNSOLVABLE", changed capacity, changed topic, missing book, invented shelf, wrong namespace, capacity written as a string, capacity exceeded, topic mismatch |
| Verbalizer and problems ([lines 126-136](tests/test_checker.py#L126-L136)) | Both feedback modes give the expected text, and `is_solvable()` returns True, False, True for problems 1 to 3 |

Several tests reproduce real model mistakes from `results/`, noted in comments next to them. One example is gemma4-26b changing S5's capacity.

If you change [shacl.ttl](solution%20Checker/shacl.ttl), checker.py or verbalizer.py, run the tests to make sure the checking still behaves the same.

---


**User**

@"max pipeline/" 

Implement the "Inputs" part of the answer_generation.py file. add your code starting from line 30.

---


**Claude**

I added the Inputs part to [answer_generation.py](max%20pipeline/answer_generation.py). Line 30 was inside the file's opening comment block (the docstring), so I closed that block at line 30 and the code starts right after it. All your notes above it are unchanged.

The new `load_inputs()` function reads the three files from `pipeline_input/` and returns them in one dict:

| Key | Contents | Used later for |
|---|---|---|
| `kg_text` | KG.txt as text | User prompt |
| `kg_graph` | KG.txt parsed as an RDF graph | Building `PROBLEMS` and the solvability check |
| `ontology_text` | ontology_owl.ttl as text | System prompt |
| `rules_text` | rules.txt as text | System prompt |

I also parse the KG at load time. That way a broken KG.txt fails here rather than at the LLM call, and the Runtime step can read books and shelves straight from the graph. If you run the file directly, it prints a short check. Running it with the venv printed: `KG: 27 triples`, `Ontology: 692 characters`, `Rules: 812 characters`.

Two things you might trip over:
- **VS Code warning.** It reports `Import "rdflib" could not be resolved` because it isn't using the venv. Run "Python: Select Interpreter" and pick `.venv/bin/python` to clear it.
- **KG.txt doesn't match `problems.py`.** It uses lowercase IDs (`b1`, `shelf1`), capacities of 3 and already includes the `storedOn` assignments, so it is closer to a finished solution than to an empty problem. When you build `PROBLEMS` from it in the Runtime step, `check()` will expect exactly those IDs. You may also want to remove the `storedOn` lines so the LLM has something left to assign.

---
