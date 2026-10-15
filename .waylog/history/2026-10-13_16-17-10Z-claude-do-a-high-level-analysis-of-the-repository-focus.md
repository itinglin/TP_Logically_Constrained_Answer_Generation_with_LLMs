# do a high level analysis of the repository. Focus 
_Exported on 10/13/2026 at 18:17:57 GMT+2 from Claude via WayLog_


**User**

do a high level analysis of the repository. Focus on @max_pipeline/

---


**Claude**

I read the whole repo, with most attention on `max_pipeline/`. In short, the root of the repo is a working "check a solution and give feedback" system. `max_pipeline/` is a plan for a more general version of it, and no code has been written there yet.

## The repository

**Research question:** can LLMs solve a small constraint problem (put books on shelves by topic, within shelf capacity), and can their answers be checked formally with OWL and SHACL?

| Layer | Files | State |
|---|---|---|
| Single-run experiments | [problems/problem1.py](problems/problem1.py), `problem2.py`, `problem3.py` | Working. Each sends one prompt to 5 models on the uni-mannheim server and saves the output to `results/` |
| Formal spec | [solution Checker/](solution%20Checker/) (`ontology_owl.ttl`, `shacl.ttl`, `RULES.md`) | Working. Rules 1–5 written as SHACL shapes |
| Problem data | [problems.py](problems.py) | `PROBLEMS` dict with the books and shelves hard-coded, plus `is_solvable()` (a simple capacity count per topic) |
| Checker | [checker.py](checker.py) | `check(response, problem)` runs 4 steps: extract the Turtle, parse it, compare it with the problem, run SHACL |
| Feedback | [verbalizer.py](verbalizer.py) | Turns violations into feedback text, either `raw` or `detailed` |
| Tests | [tests/](tests/) | 20 pytest cases plus `.ttl` test files |
| Feedback loop ("Part B") | — | Planned in the README (`prompts.py`, `loop.py`) but not written yet |

The most useful finding so far is the comparison step. SHACL only checks whether an answer agrees with itself. In problem 2, some models "passed" by changing the given facts (a shelf capacity, a book's topic). Also, problem 2 cannot be solved at all.

## `max_pipeline/`

```
max_pipeline/
├── answer_generation.py      # 34 lines, all docstring/TODO — no code
├── max_checker.py            # empty
└── pipeline_input/
    ├── KG.txt                # problem 1 as plain text
    ├── ontology_owl.ttl      # identical copy of solution Checker/ontology_owl.ttl
    └── rules.txt             # rules 1–5 in prose (≈ RULES.md)
```

**The idea:** make the pipeline work from its inputs instead of from hard-coded data. It would read the KG, ontology and rules as files, build the problem from them, check whether it can be solved, and prompt the LLM. The system prompt would be the rules plus the ontology, and the user prompt would be the KG. It would then check the answer, turn errors into feedback, and loop. Later steps are to send only the relevant part of the KG, and to add a second verbalizer that turns the solution into plain language.

**What it changes compared with the root code:**
- **Problem source:** `problems.py` is hard-coded Python. Here the problem comes from `KG.txt`, so you need a parser from that text format to the `{books, shelves}` dict.
- **Rules:** the root code uses fixed SHACL that people wrote by hand. The first line of the docstring says *"Generate shacl file from the ontology and rules"*, which means turning `rules.txt` into SHACL automatically, probably with an LLM. This is the most ambitious part and the one least pinned down. It is also the reason `max_checker.py` would differ from `checker.py`, but the sentence that explains this stops mid-way: *"…but use the "*.
- **Prompt structure:** the root scripts put everything into one user message. Here the rules and ontology go in the system prompt and the KG in the user prompt.

## Issues to sort out before building

1. **Generated SHACL vs. `is_solvable()`:** if the rules become freely editable text, `is_solvable()` no longer applies. Its own docstring says it only holds for rules 1–5 and that new rules need a real solver. The same goes for `compare_with_problem()`, which assumes the books/shelves structure.
2. **Hard-coded paths:** `checker.py` always loads SHACL from `solution Checker/`. To use a generated or different SHACL file, either add a `shacl_path` parameter to `check()` or copy the module into `max_checker.py`. A parameter avoids a second copy of the checker drifting from the first.
3. **Imports:** `max_pipeline/` is not a package and sits one level below `checker.py`, `problems.py` and `verbalizer.py`. `from checker import check` will fail unless you run from the root (`python -m max_pipeline.answer_generation`) or add the root to `sys.path`.
4. **Duplicated inputs:** `pipeline_input/ontology_owl.ttl` is an exact copy, and `KG.txt` repeats problem 1 from `problems.py`. If the pipeline is meant to replace the old path, pick one source. Otherwise they will drift apart.
5. **Results go to the wrong folder:** `problems/problem1.py` was moved into `problems/` but still builds its output path from its own folder, so it now writes to `problems/results/problem1/` instead of `results/problem1/`.
6. **README is out of date:** it still lists `problem1–3.py` and `test.py` at the root.
7. **API key:** `problems/problem1.py` has `api_key=""`. `maki_models.py` reads `MAKI_API_KEY` from the environment, which is the safer pattern to copy into the new code.

## Suggested order

1. Parse `KG.txt` into a `PROBLEMS`-style dict, reusing `is_solvable`.
2. Prompt the LLM with the rules and ontology as the system prompt and the KG as the user message, then run the existing `check()` with the fixed SHACL. This gets a working loop quickly, which is what Part B needs.
3. Add the loop: `verbalize()` → feed the result back → stop after N rounds.
4. Only then replace the fixed SHACL with SHACL generated from `rules.txt`. The existing 20 tests can serve as a regression check: run them against the generated shapes and see whether they still pass.

I can start on step 1 or 2 if you like.

---


**User**

Implement the instructions between the sections "Inputs" (line 5) and Checker(line 21). Do not include the Checker. 

main function sould parse the 3 input files, create a system prompt, send the promp to an LLM, and print the output to the current folder. Use following files as examples: 

@problems.py  
@problems/problem1.py  

add your code starting from line 36.

---


**Claude**

Now a quick offline check of the parsing, the solvability check, and the prompt, without calling the API:

---


**Claude**

I added the code from line 36 in [answer_generation.py](max_pipeline/answer_generation.py). The input files are read and turned into a prompt correctly. I could not test the actual model call because `MAKI_API_KEY` isn't set in my shell.

**What `main()` does:**
1. **Reads the 3 input files** from `pipeline_input/`. `parse_kg()` turns `KG.txt` into the same `{books, shelves}` format that [problems.py](problems.py) uses, and stores it in `PROBLEMS = {"KG": ...}`. It stops with an error if it finds a line it can't parse.
2. **Checks solvability** with `is_solvable()`, copied from `problems.py` as your notes say. If the problem can't be solved, it prints and returns `"unsolvable"` without calling the model.
3. **Builds the prompts:** the system prompt is the rules, the ontology and the Turtle output instructions from [problems/problem1.py](problems/problem1.py). The user prompt is the KG text.
4. **Calls one model:** `MODEL = "qwen3.5-122b"` on the MAKI server, with `temperature=0.7` as in the example.
5. **Saves the answer** to `max_pipeline/qwen3.5-122b_raw.txt` (the script's own folder) and also prints it.

**What I tested without the API:** the parsed `KG.txt` exactly matches `PROBLEMS["problem1"]`, it counts as solvable, and the system prompt comes out as expected.

**Changes from the example:**
- The API key comes from the `MAKI_API_KEY` environment variable, as in [maki_models.py](maki_models.py), instead of being written in the file. Run it with `export MAKI_API_KEY=... && python max_pipeline/answer_generation.py`.
- It calls one model instead of looping over all five. To try another model, change `MODEL`.

The editor warning `Import "openai" could not be resolved` only means VS Code is using a different Python interpreter. The package is installed in `.venv` and imports fine. Selecting `.venv` as the interpreter in VS Code will clear the warning.

---


**User**

I changed the name KG to problem. check the file @max_pipeline/answer_generation.py and fix the issues I caused by renaming the variables

---


**Claude**

Found one issue: `problem` holds the raw text first, then gets overwritten by the parsed dict, so the dict (not the text) is sent as the user prompt.

---


**Claude**

The renaming caused one bug, and I've fixed it in [answer_generation.py:116-137](max_pipeline/answer_generation.py#L116-L137).

**The bug:** `problem` was used for two things in `main()`. It first held the text of `problem.txt`, then line 121 replaced it with the parsed dict. So the user prompt sent the Python dict as a string, e.g. `{'books': {'B1': 'Biology', ...}}`, instead of the readable problem text.

**The fix:** the file text is now stored in `problem_text`, which is used for parsing and as the user prompt. `problem` stays the parsed dict that `is_solvable()` uses.

The rest of the renaming is fine: `PROBLEM_FILE`, `parse_problem()` and the error message all match, and `pipeline_input/problem.txt` exists. I checked that `problem.txt` still parses to the same data and counts as solvable. I didn't call the model.

Your existing `max_pipeline/qwen3.5-122b_raw.txt` was probably produced by a run with the dict prompt, so run the script again to replace it.

---


**User**

<pasted_content id="798b">
populate the max_checker.py file in the same fashion as the checker.py file. 
The checker file should be used to check if the solution is valid against the schacl.ttl file.
the max_checker.py file should do the same as the checker.py file, but use the variables and functions from the max_pipeline/answer_generation.py file.
first plan the changes and let me approve.
</pasted_content id="798b">

---


**Claude**

Here's the plan. I haven't changed any files yet.

## Plan: `max_pipeline/max_checker.py`

**Goal:** the same checks as [checker.py](checker.py) (extract Turtle → parse → compare with the problem → SHACL), but every path and all problem data come from [answer_generation.py](max_pipeline/answer_generation.py) instead of `solution Checker/` and `problems.py`.

### 1. [answer_generation.py](max_pipeline/answer_generation.py): add one constant
```python
SHACL_FILE = BASE_DIR / "shacl.ttl"
```
I'd put it next to the other paths. Your new [max_pipeline/shacl.ttl](max_pipeline/shacl.ttl) is currently identical to `solution Checker/shacl.ttl`.

### 2. `max_checker.py`: what it uses from `answer_generation`
```python
from answer_generation import BASE_DIR, MODEL, ONTOLOGY_FILE, PROBLEM_FILE, SHACL_FILE, parse_problem
```

### 3. `max_checker.py`: what it copies from `checker.py`
These come over unchanged, so the result dict and messages stay compatible with [verbalizer.py](verbalizer.py):
- the `EX` / `SH` namespaces, `DEFAULT_PREFIXES`, `RULE_BY_PATH`, `RULE_BY_SHAPE`
- `SHACL_GRAPH` / `ONTOLOGY_GRAPH`, now loaded from `SHACL_FILE` and `ONTOLOGY_FILE`
- `short`, `violation`, `extract_turtle`, `is_unsolvable_answer`, `parse_turtle`
- `compare_with_problem`, `shacl_check`, and `check(response_text, problem)`, which returns the same `{conforms, unsolvable, violations, raw_report}` dict

### 4. `max_checker.py`: command line
```
python max_pipeline/max_checker.py [answer_file]
```
`answer_file` defaults to `max_pipeline/{MODEL}_raw.txt`. The problem comes from `parse_problem(PROBLEM_FILE)`. Following your TODO 4.1 ("print message directly"), it prints `valid solution` or `invalid solution` followed by one line per violation, without the verbalizer.

### 5. Not included
No feedback loop, no changes to the verbalizer, and no new rules from `medium_instances.csv` (size, rare, series). Those are your TODOs 2 and 6.

### Things to be aware of
- **Duplicated code:** this copies about 120 lines from `checker.py`, and the two copies can drift apart. The alternative is a small change to the root `checker.py`: add `shacl_file` / `ontology_file` parameters, and have `max_checker.py` only pass in your paths. I'll copy, as you asked, unless you prefer that.
- **Future import loop:** once `answer_generation.main()` calls `check()` for the loop, the two modules import each other. That works when `answer_generation.py` is run directly, but importing it from somewhere else would fail. The fix is to import `max_checker` inside `main()` rather than at the top of the file. I'll keep that in mind for the loop step.
- **Rules coverage:** `compare_with_problem` and the SHACL file only cover rules 1–5. When you add size, rare and series (TODO 2.1/2.2), both will need to be extended.

**One question:** should I also make `main()` in `answer_generation.py` call `check()` right after saving the answer and print `valid solution` / `invalid solution`, or keep the checker standalone for now?

Tell me whether to go ahead, and answer the question above.

---


**User**

what is the difference between the two options in your question?

---


**Claude**

It changes how many commands you run, and whether the generator file depends on the checker.

**Option A: `main()` also calls the checker**

One command does everything:
```
python max_pipeline/answer_generation.py
→ Sending problem.txt to qwen3.5-122b...
→ Response saved in .../qwen3.5-122b_raw.txt
→ invalid solution
→   [Rule 4] shelf S1 holds 3 books, but its capacity is 2.
```
- `answer_generation.py` starts depending on `max_checker.py`.
- This is the first step towards the feedback loop (TODO 6), because the loop needs generation and checking in one place.
- Each test of the checker also calls the LLM, unless you run `max_checker.py` on its own.

**Option B: the checker stays separate**

Two separate commands:
```
python max_pipeline/answer_generation.py      # generate and save the answer
python max_pipeline/max_checker.py            # check the saved answer
```
- `answer_generation.py` stays as it is now.
- You can check a saved answer, or answers from `results/`, again and again without calling the LLM. This makes it easier to test while you're still building the checker.
- Later, when you build the loop, you have to connect the two anyway.

Either way, `max_checker.py` itself is the same and can always be run on its own. Option A only adds about 5 lines to `main()`.

I'd go with **B** for now. You're still adjusting the ontology and SHACL (TODO 2), so being able to re-check without calling the LLM is more useful at this stage. We can connect them when you start the loop.

---


**User**

Implement option B

---


**Claude**

Now running it on the saved answer and on a few known-bad files:

---


**Claude**

`max_checker.py` is written and works. Running `python max_pipeline/max_checker.py` checks the saved answer `qwen3.5-122b_raw.txt` and prints `valid solution`. The generator and the checker stay separate (option B), and the existing 20 tests still pass.

**Changes:**
- **[answer_generation.py](max_pipeline/answer_generation.py):** added one line, `SHACL_FILE = BASE_DIR / "shacl.ttl"`, next to the other paths. `main()` is unchanged.
- **[max_checker.py](max_pipeline/max_checker.py):** imports `BASE_DIR, MODEL, ONTOLOGY_FILE, PROBLEM_FILE, SHACL_FILE, parse_problem` from `answer_generation` and loads the SHACL file and ontology from there. Everything below the setup is copied unchanged from [checker.py](checker.py); I compared the two with `diff`. So `check(response_text, problem)` returns the same result dict, and [verbalizer.py](verbalizer.py) can use it as it is.

**Usage:**
```
python max_pipeline/max_checker.py                        # checks max_pipeline/{MODEL}_raw.txt
python max_pipeline/max_checker.py path/to/answer.txt     # checks any other answer
```
It prints `valid solution` or `invalid solution`, followed by one line per problem it finds.

**Test runs:**
- `results/problem1/gemma4-26b.txt` → `valid solution`.
- `tests/capacity_exceeded.ttl` → reports the Rule 4 capacity violation.
- `tests/Book_stored_twice.ttl` → reports the Rule 2 violation (book stored twice).

The two `tests/*.ttl` files also produce a list of "Given facts" errors. That's expected, not a bug: those files use different IDs (`b1`, `shelf1`) from `problem.txt` (`B1`, `S1`), so the comparison with the problem flags them.

The SHACL file and the comparison step still only cover rules 1–5. They'll need extending when you add the new attributes from `medium_instances.csv` (size, rare, series), which is your TODO 2.

---


**User**

will running @max_pipeline/answer_generation.py  also call the @max_pipeline/max_checker.py ?

---


**Claude**

No. Running `answer_generation.py` does not call `max_checker.py`, because `answer_generation.py` never imports or mentions it.

When you run [answer_generation.py](max_pipeline/answer_generation.py), `main()` does this and then stops:
1. reads the three input files
2. checks whether the problem can be solved
3. calls the LLM
4. saves the answer to `max_pipeline/qwen3.5-122b_raw.txt`

The connection only goes the other way: [max_checker.py:26](max_pipeline/max_checker.py#L26) imports file paths, `MODEL` and `parse_problem` from `answer_generation.py`. That import doesn't start a generation run, because `main()` only runs when `answer_generation.py` is started directly.

So for now you run them one after the other:
```
python max_pipeline/answer_generation.py   # creates qwen3.5-122b_raw.txt
python max_pipeline/max_checker.py          # checks that file
```

The checker reads that saved file by default, so you don't need to pass a path. That was the point of option B. When you want a single command, I can add the check to the end of `main()`, which will also be the first step of the loop.

---


**User**

yes also add the check to the end of main() so that each time @max_pipeline/answer_generation.py is called, the checker is called also.

---


**Claude**

To avoid writing the printing code twice, I'll move it in `max_checker.py` into a function that both files call.

---


**Claude**

Testing the whole `main()` run with the LLM call replaced by the saved answer, so no API call is made:

---


**Claude**

Running `python max_pipeline/answer_generation.py` now checks the answer right after saving it. I tested the full run with the LLM call replaced by the saved answer; I didn't make a real API call. The output was:

```
Sending problem.txt to qwen3.5-122b...

Response saved in .../max_pipeline/qwen3.5-122b_raw.txt

Checked qwen3.5-122b_raw.txt against problem.txt and shacl.ttl

valid solution
```

**Changes:**
- **[answer_generation.py](max_pipeline/answer_generation.py), end of `main()`:** checks the model's answer against `problem` and prints the result. The import of `max_checker` is inside `main()` rather than at the top, because `max_checker.py` already imports from `answer_generation.py`, and two files importing each other at the top can fail.
- **[max_checker.py](max_pipeline/max_checker.py):** I moved the printing into a new function, `print_result(res, answer_name)`, so both files use the same code. `python max_pipeline/max_checker.py [answer_file]` still works on its own.

`main()` still returns the model's answer and only prints whether it is valid. It doesn't stop or retry on an invalid answer yet; that comes with the loop (TODO 6).

---


**User**

Does it make sense to create a yaml or similarly formatted file, where I can specify which steps of the loop to run? For example, the I would run @max_pipeline/answer_generation.py with the yaml file and specify which steps of the loop to execute. 

Some example scenarios are:
1) Only call the LLM and output the result file. 
2) take a pre-generated result file as input and run the checker 
3) take a pre-generated result file as input, run the checker and continue the loop. 

What are the advantages and disadvantages of this approach?

---


**Claude**

OK, I've dropped the config plan and changed no code. `answer_generation.py` still runs every step: generate, save, then check. For scenario 2 (check a saved answer), you can already run `python max_pipeline/max_checker.py [answer_file]`.

---


**User**

<pasted_content id="798b">
Implement the case of checker returning an invalid solution.
    loop logic

    If the checker returns invalid solution, call the verbalizer to verbalize the error. Return this verbalized error back to the LLM as part of the system prompt.
    Should the second LLM call be made via answer_generation.py or via a new file? What are the pros and cons of each approach?

    The loop should continue either until the checker returns a valid solution or until a maximum number of iterations is reached. The maximum number of iterations should be set to 3.
</pasted_content id="798b">

---


**Claude**

I'll put the loop in `main()` and send the feedback as conversation messages. The verbalizer is in the repo root, so `answer_generation.py` needs the root on its import path.

---


**Claude**

Testing both paths with a mocked LLM: one where the answer gets fixed in round 2, and one that stays invalid for all 3 rounds.

---


**Claude**

The test harness doesn't add the script's folder to the import path the way `python script.py` does; I'll add it in the test. I'll also adjust the regex to the file's layout.

---


**Claude**

Both paths work. One small fix: from round 2 on, the "sending problem.txt" message is misleading, because those rounds send the feedback.

---


**Claude**

The feedback loop is now in `main()` of [answer_generation.py](max_pipeline/answer_generation.py). Each round checks the answer, and if it's invalid the errors go back to the model, for at most 3 rounds. I tested it only with a fake LLM that returns prepared answers, not with the real API.

**How a round works:**
1. Send the conversation to the LLM. Save the answer as `{MODEL}_round{n}.txt` and also as `{MODEL}_raw.txt`, so `max_checker.py` on its own still checks the latest answer.
2. Check it and print the result.
3. If it's valid, stop.
4. If it's invalid, turn the errors into feedback text with `verbalize(result, FEEDBACK_MODE)`. Then add the model's answer and the feedback to the conversation, as you chose.
5. After 3 invalid rounds it prints `No valid solution after 3 round(s).`

**New settings** next to `MODEL`:
- `MAX_ROUNDS = 3`. Setting it to 1 gives the one-shot run without feedback, to compare against.
- `FEEDBACK_MODE = "detailed"`, or `"raw"` for the unchanged SHACL report. This is the comparison planned in the README.

**Test runs (fake LLM):**
- **Fixed in round 2:** round 1 put B5 on S1, which breaks Rule 3 (wrong topic) and Rule 4 (over capacity). The feedback named both errors, and round 2 was `valid solution`. That took 2 calls, and the last call contained `system, user, assistant, user`.
- **Never fixed:** a wrong answer, then text that isn't Turtle, then the wrong answer again. It stopped after exactly 3 calls with the "No valid solution" message.

**Other things to know:**
- `answer_generation.py` now adds the repo root to Python's import path so it can import [verbalizer.py](verbalizer.py), which lives there.
- If the model answers only `UNSOLVABLE`, the verbalizer has no errors to list. In that case the feedback says the problem is solvable and asks for the full Turtle graph. The loop only starts after `is_solvable()` has passed, so that statement is true.
- Each run overwrites the files from the previous run.

---


**User**

what is the difference between raw and round files?

---


**Claude**

They hold the same kind of content, the model's answer as written. The difference is which round they keep.

- **`qwen3.5-122b_round1.txt`, `_round2.txt`, `_round3.txt`:** one file per round, so you can see how the answer changed after each piece of feedback. A run only creates files for the rounds it actually reaches. If round 1 is already valid, only `_round1.txt` exists.
- **`qwen3.5-122b_raw.txt`:** always the latest answer, so it's a copy of the last round file. It exists so that `python max_pipeline/max_checker.py` without an argument checks the final answer, as it did before the loop.

So after a run that needed 2 rounds, `_raw.txt` has the same content as `_round2.txt`.

Old round files can be left over from an earlier run. If the last run needed 3 rounds and the current one only 1, the `_round2.txt` and `_round3.txt` you see are from the earlier run. If that's confusing, I can delete the old round files at the start of each run.

---


**User**

Now we will implement the toml logic to make the different components of the loop testable. 

<pasted_content id="798b">
Toml file config:
Scenarios:
1) Generate only the result 
2) result + first checker call
3) full loop
4) provide the path to a ttl result, run checker only
5) provide the path to a ttl result, run checker and start the loop. 
6) Do you have any recommendations?

variables to change in the toml file:
- MAX_ROUNDS: maximum number of iterations in the loop.
- what other variables should be changable from the toml file?
</pasted_content id="798b">

---


**Claude**

Now `max_checker.py`: the paths come in as arguments instead of being imported, and the graphs are loaded once per path.

---


**Claude**

Now the five scenario configs. They all have the same structure and differ only in the `[run]` section:

---


**Claude**

Testing all five scenarios. Scenario 4 runs without an API key; the others use the mocked LLM again, so no API calls are made.

---


**Claude**

All five scenarios now run from TOML config files. You pick one when you start the script:

```
python max_pipeline/answer_generation.py max_pipeline/configs/check_file.toml
```

With no argument, it uses `configs/full_loop.toml`, so it behaves as before.

| Config | Scenario | `answer_file` | `check` | `max_rounds` |
|---|---|---|---|---|
| [generate_only.toml](max_pipeline/configs/generate_only.toml) | 1. generate only | `""` | false | 1 |
| [generate_check.toml](max_pipeline/configs/generate_check.toml) | 2. generate and check once | `""` | true | 1 |
| [full_loop.toml](max_pipeline/configs/full_loop.toml) | 3. full loop (default) | `""` | true | 3 |
| [check_file.toml](max_pipeline/configs/check_file.toml) | 4. check a saved answer | path | true | 1 |
| [check_file_loop.toml](max_pipeline/configs/check_file_loop.toml) | 5. check a saved answer, then loop | path | true | 3 |

In scenarios 4 and 5 the saved answer counts as round 1, so `max_rounds = 3` means at most 2 LLM calls after it. Scenario 4 never calls the LLM and runs without `MAKI_API_KEY`.

**Tests:** I ran all 5 scenarios, using a fake LLM wherever a real call would happen. Each made the expected number of calls and sent the right messages. A config that turns the loop on without the check stops with a clear error.

My first test run showed every "bad" answer as valid, but that was a fault in the test, not the code: your new saved answer is formatted differently, so my edit never broke it. With a properly broken file, all scenarios report the violations correctly.

Your saved answers are back as they were.

**Other settings now in the TOML file (your question):**
- `[input]`: the problem, ontology, rules and SHACL files. You can switch problems without touching code, which you'll need for `medium_instances.csv`.
- `[llm]`: `model`, `temperature`, `base_url`. Comparing models is the main experiment, so these belong in the config.
- `[feedback] mode`: `"detailed"` or `"raw"`, the comparison planned in the README.
- `[output] dir`: where answers are written. Set to `"."` (the `max_pipeline/` folder), so files land where they did before.

**Code changes:**
- [answer_generation.py](max_pipeline/answer_generation.py): the constants (`MODEL`, `MAX_ROUNDS`, the paths) are replaced by `load_config()`. That function reads the TOML and rejects contradictory settings.
- [max_checker.py](max_pipeline/max_checker.py): `check()` now takes the SHACL and ontology paths as arguments. The command line is `max_checker.py [answer_file] [config]`.
- TOML support is built into Python 3.12, so nothing new to install.

**Recommendations (your point 6), not implemented:**
1. **One folder per run**, e.g. `runs/2026-10-14_1530_full_loop/`, with a copy of the config inside. Each result then records how it was produced, and old round files can't get mixed up with new ones. I'd do this next.
2. **A results log:** one JSON per run with the rounds needed, violations per round, and whether it ended valid. That gives you the numbers to compare models and feedback modes.
3. **A batch mode** that runs one config over several problems or models, once you start using `medium_instances.csv`.

---


**User**

also create a readme file o how to use the toml files and add descriptions of each scenario. Save this file under the configs folder.

---


**Claude**

Written for: you and your teammates running the pipeline, assuming you know the project but not the config files.

I saved the guide as [max_pipeline/configs/README.md](max_pipeline/configs/README.md). It covers:
- **How to run:** the commands to use, which config runs when none is given, and when the `MAKI_API_KEY` is needed.
- **The 5 scenarios:** a summary table (number of LLM calls, API key needed) and a short description of each, saying what it does and when to use it.
- **Every setting:** each value in the config file, section by section.
- **Rejected combinations:** the settings the script refuses before it starts, so a failed run makes sense.
- **Output files:** what the round files and the `_raw` file contain, and that each run overwrites them.
- **Making a new config:** copy the closest scenario and change only what's needed, with an example using Llama and raw feedback.

---


**User**

What kind of statistics can I gather during the loop execution?

---


**Claude**

You can collect quite a lot, because each round already produces a structured check result, and the API response also carries token counts and a stop reason. I've grouped the options by level, starting with what matters most for your experiment.

## Per round
| Statistic | Source | Why it's useful |
|---|---|---|
| Valid or not | `result["conforms"]` | The basic outcome |
| Number of violations | `len(result["violations"])` | Shows whether the answer gets better from round to round |
| Violations per rule | `v["rule"]`: Rule 1–5, `Given facts`, `Turtle syntax` | Shows which rules models break most |
| Violations per type | `v["source"]`: `parse` / `compare` / `shacl` | Separates broken Turtle, changed facts and rule breaks |
| Changed given facts | `compare` violations | The "cheating" you found in problem 2 (changed capacities or topics) |
| Answered UNSOLVABLE | `result["unsolvable"]` | Wrongly giving up |
| Tokens used | `response.usage.prompt_tokens` / `completion_tokens` | Cost; the prompt grows every round |
| Response time | time around `client.chat.completions.create` | Speed comparison between models |
| Cut-off answer | `response.choices[0].finish_reason == "length"` | Explains broken Turtle that comes from hitting the length limit |

## Between rounds
The most interesting level for a feedback loop. Give each violation a key of `(rule, focus)` and compare round *n* with round *n+1*:
- **Fixed:** in round *n*, gone in *n+1*. Shows whether the feedback works.
- **Persisting:** still there. Shows feedback the model ignores or doesn't understand.
- **New:** wasn't there before. Shows the model breaking something else while fixing.

From these you can compute a **repair rate per rule**, e.g. "capacity errors get fixed 80% of the time, topic errors only 40%".

## Per run
- final result: valid, or still invalid after the round limit
- **rounds until valid**
- total tokens and total time
- whether the answer ever got worse (more violations than the round before)

## Across runs
These answer the research questions, once you run several models, problems and feedback modes:
- **Success rate after k rounds:** e.g. 40% valid after round 1, 75% after round 3. The gap between round 1 and round 3 is how much the loop helps.
- **Average rounds until valid**, per model
- **`detailed` vs `raw` feedback:** compare success rate and repair rate between the two
- **Effect of problem size:** problem 1 vs 3, and the `medium_instances.csv` problems
- **Correctly reporting UNSOLVABLE:** on problems that really can't be solved, such as problem 2, does the model say so?

## What I'd start with
Write one JSON file per run that contains the config plus one entry per round:
```json
{"round": 2, "conforms": false, "n_violations": 1,
 "by_rule": {"Rule 4": 1}, "fixed": 2, "persisting": 1, "new": 0,
 "prompt_tokens": 1850, "completion_tokens": 420, "seconds": 6.3, "finish_reason": "stop"}
```
This captures everything above except the cross-run comparisons, and those can be computed later from the JSON files with a small script. Recording it costs about 30 lines in the loop and makes no extra API calls.

It works best together with the one-folder-per-run idea from before, so each JSON file sits next to its config and answers. I can implement both if you want.

---


**User**

create a mechanism that logs these statistics per round. The log file should be created once and each subsequent log should be appended.

---


**Claude**

The file had changed on disk before my edit, so I'll check that it's still consistent:

---


**Claude**

The imports I added are missing, so the file was probably saved over from your editor after my first edit. Checking which of my changes are still there:

---


**Claude**

Now the configs and the README:

---


**Claude**

Now the checks from the plan. They use temporary configs whose logs and answers go to the scratchpad, so your files stay untouched:

---


**Claude**

The log works as planned. There's a `qwen3.5-122b_round2.txt` in `max_pipeline/` that my tests shouldn't have written, so I'll check where it came from:

---


**Claude**

Every round is now logged to `max_pipeline/stats.jsonl`. The first run creates the file and every later round adds one line to the end; nothing is overwritten. I tested it with fake LLM answers and a temporary log, not with real API calls.

That leftover `qwen3.5-122b_round2.txt` is from 23:05, before these tests, so it comes from one of your own runs. My test files went to the temporary folder, and `max_pipeline/stats.jsonl` doesn't exist yet. It will appear on your next real run.

Also: while I was working, your editor saved its copy of `answer_generation.py` and overwrote all my code changes. I re-applied them on top of your current version, and your new "15.10 Thursday" notes are kept. Reload the file in the editor before you edit it again.

**What each line contains:** run settings (`run_id`, model, temperature, problem file, feedback mode), the round number, and whether the answer came from the LLM or a saved file. Then the check result: `conforms`, the number of violations and how they split by rule and by type. Then the comparison with the previous round: `fixed`, `persisting` and `new`. Then the LLM call: tokens, time and stop reason. Finally `final`, which is `true` on the last round of each run.

**Test results:**

| Run | Log lines | Check |
|---|---|---|
| Full loop: wrong answer, then correct | 2 | Round 2 shows `fixed=3, persisting=0, new=0, conforms=true, final=true` |
| Same config again | 4 | Appended, not overwritten; a second `run_id` |
| Generate only | 5 | Check fields `null` |
| Check a saved answer, no API key | 6 | `answer_source="file"`, LLM fields `null` |

All 6 lines are valid JSON.

**Changes:**
- [answer_generation.py](max_pipeline/answer_generation.py): new statistics functions `violation_keys`, `round_stats` and `append_log`. The loop times each LLM call, reads the token counts and stop reason, and writes one line per round.
- All 5 configs: new setting `[output] log_file = "stats.jsonl"`.
- [configs/README.md](max_pipeline/configs/README.md): new "Statistics log" section explaining every field, plus pandas examples such as success rate per model.

**Limitations:**
- A violation counts as "the same" in the next round if its rule and book/shelf match. Two violations without a specific book or shelf under the same rule (e.g. "books missing" and "invented books", both "Given facts") count as one.
- A run that stops because the problem can't be solved writes no line.

---
