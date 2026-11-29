# What changed (code review follow-up, 2026-11-16)

This file lists what the code-review action plan changed in the pipeline code, what it means for
your runs, and what was deliberately left alone. Experiment scripts (`loop_pipeline/experiments/`),
analysis scripts and saved results were not edited.

## In short

- **Your commands still work.** `python loop_pipeline/run_batch.py <config> --tag ...` and every
  existing config behave as before unless you opt in to a new option.
- **Old results stay valid.** The grading rule for replies with several fenced blocks changed, but
  re-grading all 4,520 saved rounds of the current prompt version changed **no verdict**.
- **New rows are marked.** Every round in `stats.jsonl` and every `experiment.json` now carries
  `checker_version = "checker_v2"`.
- **Tests:** 237 tests (190 before). The 8 tests that were failing on `main` pass again.

## 1. Grading (checker v2)

| Change | Before | Now |
|---|---|---|
| Which fenced block is graded | The block with most book/shelf subjects; blocks that did not parse were skipped. A valid draft followed by a broken final graph was graded as **valid**. | The block that mentions most books of the problem, ties to the later block. A block that does not parse still competes if it looks like an answer graph (untagged or `turtle`/`ttl`, contains `storedOn`); if it wins, the round is a syntax error. Snippets before or after the full graph are still ignored. |
| Empty reply | `Given facts` violation ("No resource uses the namespace"), `syntax_valid = 1` | `Turtle syntax` violation with `kind = "empty_reply"`, `syntax_valid = 0` |
| Reply cut off at the token limit (`finish_reason = "length"`) | Not recorded; feedback said "not valid Turtle" or gave the format hint | Logged as `truncated = true`; the feedback starts with a hint to keep the reasoning short (not in `self`/`blind`) |
| Duplicate violations | Two constraints with the same message (e.g. a string `:capacity`) counted as 2 | Counted as 1 (the model reads one sentence) |
| `fixed` / `persisting` / `new` | Keyed by (rule, focus): all `Given facts` violations without a focus were one key | Compare violations are also told apart by `kind` (`missing_books`, `unknown_shelves`, `changed:size`, ...). SHACL violations keep (rule, focus). |

Every violation now has a `kind` field. The names in `fixed_violations` / `new_violations` keep the
format `Rule 4 @ S1`.

**Effect on saved results** (`python loop_pipeline/rescore.py`, read-only, 50 folders with prompt
version `final_answer_v1`):

| | Rounds |
|---|---|
| Re-graded | 4,520 |
| A different block is graded | 2 |
| Verdict (valid / not valid) changes | **0** |
| Final outcome changes | **0** |
| Empty replies (now syntax errors, before `Given facts`) | 297 |

So solved/unsolved numbers of existing experiments are unaffected. What does change if you rebuild
statistics from old answers: per-rule counts for the 297 empty replies, and `n_violations` where
duplicates were counted.

**Not changed, on purpose** (these are design decisions for the team, see "Open decisions"):

- An answer may use properties outside the ontology, or leave out `a :Book` / `a :Shelf` (RDFS
  inference adds the types). Both still pass.
- A valid graph followed by a last line `UNSOLVABLE` is graded as `UNSOLVABLE` (as documented for
  `final_answer_v1`).

## 2. Robustness

- **Failed LLM requests.** New config key `[run] on_llm_error`:
  - `"raise"` (default): unchanged, the run stops.
  - `"continue"`: the problem gets one final row with `outcome = "llm_error"`,
    `stop_reason = "llm_error"` and the error text; the run goes on. In `self`/`blind` mode the
    rounds generated before the failure are graded and logged first.
- **`--resume FOLDER`** for `run_batch.py`: continues an interrupted experiment in its folder and
  skips every (model, case) that already has a final row. It refuses to resume with different
  `max_rounds`, temperature, feedback mode, consistency, prompt or checker version.
- **Client options.** Optional `[llm] timeout_s`, `max_retries` and `api_key_env`. Left out, nothing
  changes (client defaults, `MAKI_API_KEY`).
- **Incomplete runs** (no final row) are treated the same in `summarize.py`, `extract.py` and
  `results_table.py`: left out of ratios and averages. `summary.md` table 2 has a new column
  `incomplete`. Before, two of the three scripts counted them as unsolved. A rebuilt summary of an
  interrupted experiment can therefore show different ratios than the stored one.
- **Config errors** name the file and key (`ConfigError`). Keys with documented defaults
  (`difficulties`, `case_ids`, `limit`, `check`, `max_rounds`, `precheck`, `[feedback] mode`,
  `temperature`, `base_url`, `[output]`) may now really be left out.
- **File names.** Model names with `/` or `:` no longer break the answer files (`org/model` ->
  `org_model_round1.txt`). Usual names are unchanged.
- **Held-out generator.** `generate_hard_holdout.py` now fails if a file in `KNOWN_CSV_FILES` is
  missing, instead of skipping it silently. The generated data is unchanged.

## 3. Structure

- **Real package.** `loop_pipeline/` and `Problem_instance_generator/` have an `__init__.py`, and
  there is a `pyproject.toml`. All imports are `from loop_pipeline.x import ...`. Before,
  `answer_generation` was loaded twice under two names. Scripts still run by path.
- **New modules**
  - `loop_pipeline/config.py`: one loader with defaults and validation for both config kinds
    (replaces two copies of the validation).
  - `loop_pipeline/vocab.py`: the namespaces and the topic-ancestor walk (were defined three times).
  - `loop_pipeline/rescore.py`: re-grades saved answers with checker v1 and v2.
- **`run_loop` split up.** `call_llm()` (one request), `stop_decision()` (the only place that decides
  when a loop ends and why) and `evaluate_deferred()` (`self`/`blind` grading). `stop_decision` has
  a table test with 18 cases.
- **`run_models.py`** is now a 60-line wrapper around `run_batch.run_experiment`. Same options and
  defaults as before, plus `--parallel`. Differences: `experiment.json` has the same fields as a
  `run_batch.py` run (`limit_per_file` instead of `limit_per_difficulty`), and a failed request is
  recorded per problem (`llm_error`) instead of per model.
- **Removed:** `answer_generation.is_solvable` (use `solver.passes_precheck`),
  `generate_{easy,medium,hard}_instance` (use `generate_instance(difficulty, seed)`),
  `expected_graph.get_ancestors` (use `vocab.ancestors`). Nothing in the repository used them.

Names that other code imports are unchanged: `run_loop`, `round_stats`, `final_stats`,
`append_log`, `LLM_FIELDS`, `load_config`, `run_batch.load_batch_config`, `load_selection`,
`prepare`, `main`, `run_experiment`, `check`, `claims_unsolvable`, `extract_turtle`,
`is_unsolvable_answer`.

## 4. Tests, lint, repository

- **Why 8 tests failed:** they read `configs/example_batch_loop.toml`, which had been edited for an
  experiment (Hard only). The tests now use their own frozen `tests/configs/batch_test.toml`.
- **New:** `tests/test_robustness.py` (47 tests: block selection, empty and truncated replies,
  violation keys, stop policy, failed requests, resume, incomplete runs, config).
- **CI:** `.github/workflows/tests.yml` runs `ruff` and `pytest` on every push and pull request.
  Ruff settings are in `pyproject.toml`; the pipeline, generator and test code is clean.
- **Untracked** (the files stay on disk, now in `.gitignore`): `loop_pipeline/stats.jsonl` (output
  of single-problem runs) and `baseline_reps.log`.
- Stale docstrings (`max_pipeline`, `checker.py`, `TP_tiered_pipeline`) are corrected, and
  `batch_loop.toml` documents the new optional keys.

## New fields

| Where | Field | Meaning |
|---|---|---|
| `stats.jsonl`, `experiment.json` | `checker_version` | Grading rules (`checker_v2`) |
| `stats.jsonl` | `truncated` | The reply ended at the output-token limit |
| `stats.jsonl` | `violations[].kind` | What exactly is wrong |
| `stats.jsonl` | `error` | Error text of a failed request (only on `llm_error` rows) |
| `stats.jsonl` | `outcome = "llm_error"`, `stop_reason = "llm_error"` | Only with `on_llm_error = "continue"` |
| `experiment.json` | `on_llm_error`, `resumed` | Error policy; timestamps of `--resume` calls |

## Not done

- **Results were not moved out of the repository** (about 13,800 files, 120 MB). That changes how
  everyone works and should be a team decision.
- **No slow/fast test markers.** After the test-config fix the suite needs no split.
- **Experiment and analysis scripts were not linted or refactored.** `ruff` reports 18 findings in
  `loop_pipeline/experiments/`; CI does not check that folder.
- **`defaults/` stays**: `experiments/e4_time_budget.py` and `component_ablation_data.py` read
  `defaults/problem_list.txt`, which is empty.
- Nothing is committed. `git status` shows the changes; the two untracked files are staged as
  removals from the index.

## Open decisions

1. Should an answer with properties or classes outside the ontology fail (closed-world check)?
2. Should a reply with a valid graph and a final `UNSOLVABLE` line count as solved, as commit
   `77f65f3` once did?
3. Should new experiments use `on_llm_error = "continue"` by default?

Each of these changes verdicts or outcomes, so it needs a new `checker_version` or a note in the
experiment.
