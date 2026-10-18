# Tiered rules + generator → LLM pipeline (proposal, based on `Loop_v1` @ f006814)

Branch `eden/tiered-pipeline`. Compare with Max's version: `git diff Loop_v1 eden/tiered-pipeline`.

## Files in this branch

**New**

| File | What it adds |
|---|---|
| `CHANGES_tiered.md` | This summary |
| `Problem_instance_generator/solver.py` | Exact solver (`solve`), independent rule check (`check_assignment`), cheap pre-check (`passes_precheck`) |
| `Problem_instance_generator/generate_instances.py` | Xi's generator rewritten: Easy/Medium/Hard, no shelf topics, capacities, solvable label, 50/50 balance |
| `Problem_instance_generator/generated_data/{easy,medium,hard}_instances.csv` | 20 instances per level (10 solvable, 10 unsolvable), seed 42 |
| `loop_pipeline/pipeline_input/rules_easy.txt` | Rules 1–4, 8 |
| `loop_pipeline/pipeline_input/rules_medium.txt` | Rules 1–8 |
| `loop_pipeline/pipeline_input/rules_hard.txt` | Rules 1–9 (replaces `rules.txt`) |
| `loop_pipeline/instances.py` | Converter: instance → problem text (user prompt); solution → Turtle |
| `loop_pipeline/run_batch.py` | Batch run: CSV → problem text → LLM loop → `stats.jsonl` |
| `loop_pipeline/configs/batch_loop.toml` | Config for `run_batch.py` (rules file per difficulty) |
| `loop_pipeline/mock_llm.py` | Mock LLM (OpenAI interface) to test without an API key |
| `tests/test_tiered_pipeline.py` | 26 tests: solver, SHACL vs solver, generator, converter, end-to-end with the mock |

**Modified**

| File | Change |
|---|---|
| `loop_pipeline/answer_generation.py` | Loop moved into `run_loop()` (shared with `run_batch.py`); topics from Rule 9 only if present; `is_solvable()` uses the solver's pre-check; new log fields `case_id`, `difficulty`, `rules_file`, `expected_solvable`, `precheck`, `outcome` |
| `loop_pipeline/shacl.ttl` | Rule 3 no longer exempts series books; comments |
| `loop_pipeline/pipeline_input/Ontology.ttl` | Comments only (no structural change) |
| `loop_pipeline/configs/{check_file,check_file_loop,full_loop,generate_check,generate_only}.toml` | `rules_file` → `rules_hard.txt` (one line each) |
| `loop_pipeline/configs/README.md` | New log fields + batch run section |

**Moved:** `loop_pipeline/pipeline_input/rules.txt` → `pipeline_input/archive/old_rules_max.txt` (content unchanged).

**Not changed** (identical to `Loop_v1`): `README.md`, `.gitignore`, `.vscode/settings.json`, `requirements.txt`, `maki_models.py`,
`loop_pipeline/loop_checker.py`, `loop_pipeline/verbalizer.py`, `loop_pipeline/notes.txt`, `loop_pipeline/stats.jsonl`,
`loop_pipeline/pipeline_input/problem.txt`, `loop_pipeline/pipeline_input/archive/old_ontology_owl.ttl`,
`loop_pipeline/pipeline_input/archive/old_problem_example.txt`, `loop_pipeline/qwen3.5-122b_{raw,round1,round2,round3}.txt`,
`tests/test_checker.py` (still broken, as before), `tests/*.ttl`.

## 1. Rules: three difficulty levels, simpler series rules

| File | Level | Rules |
|---|---|---|
| `loop_pipeline/pipeline_input/rules_easy.txt` | Easy | 1–4, 8 (topic + capacity only) |
| `loop_pipeline/pipeline_input/rules_medium.txt` | Medium | 1–8 (+ size, rare, series) |
| `loop_pipeline/pipeline_input/rules_hard.txt` | Hard | 1–9 (+ topic hierarchy) |

Rule numbers are the same on every level, so `by_rule` stays comparable. Max's `rules.txt` moved to `pipeline_input/archive/`.

**New Rule 7**
- All books of a series must be stored on the same shelf.
- A shelf that holds a book of a series may only hold books that belong to a series.

**Removed lines and why**

| Removed | Reason |
|---|---|
| R3 *"Only exception … books in a Series … different :Topic"* | Contradicted *"All books on a shelf have the same top-level topic"* (e.g. Series1 = Genetics + Physics in `problem.txt`). It also tied Rule 3 to Rule 7, so the rules could not be split into levels. Rule 3 now applies to every book. |
| R3 *"Shelves may also hold multiple Series."* | Redundant: nothing forbids it. |
| R7 *"A book may belong to at most one series."* / *"does not have to belong to a series."* | Input properties, already in *Optional properties* and in the ontology (`:series` is functional). |
| R7 *"A series may contain books with different topics."* | Describes data, not placement; invites the reading that series override topics. A mixed series is still allowed in the input. It simply makes the instance unsolvable, which is a Rule 8 test case. |
| R7 *"If no shelf can accommodate the entire series … invalid."* | Duplicates Rule 8, hints where unsolvability comes from, and "invalid" clashes with UNSOLVABLE. |

Rule 3 is now "same top-level topic". On Easy/Medium (no sub-topics) this means "same topic".

## 2. SHACL and ontology
- `shacl.ttl`: Rule 3 no longer exempts series books. One SHACL file serves all levels, because the size, rare, series and hierarchy shapes only fire when those properties appear.
- `Ontology.ttl`: no structural change. Comments updated: Rule 3 on `:Shelf`, Rule 7 on `:Series`, and a note that `:series` is functional.

## 3. Generator (`Problem_instance_generator/generate_instances.py`, based on Xi's)
- Easy / Medium / Hard. Shelves have **no topic** but a **capacity**. Total capacity = books + small slack.
- Topic names without spaces (`MolecularBiology`), identical to Rule 9. A test checks that the two match.
- Optional attributes are left out with 20 % probability, so the rule defaults get exercised.
- Series are usually within one top-level topic; 20 % are mixed (a deliberate trap).
- `generate_dataset()` produces **50 % solvable / 50 % unsolvable** per level. Unsolvable instances pass the cheap pre-check, so none of them is trivially unsolvable.
- New CSV columns: `solvable`, `passes_precheck`, `n_books`, `n_shelves`, `solution`.

## 4. Solver (`Problem_instance_generator/solver.py`)
- `solve(problem)` is an exact backtracking solver. It returns a valid assignment or `None`.
- `check_assignment()` is an independent rule check. `passes_precheck()` holds the old `is_solvable()` logic.

## 5. Converter and batch run
- `loop_pipeline/instances.py`: converts an instance to problem text in the `problem.txt` format, which is the user prompt. Also converts a solution to Turtle (used for tests and the mock).
- `loop_pipeline/run_batch.py` + `configs/batch_loop.toml`: runs CSV → problem text → LLM loop. The rules file is chosen per difficulty.
- `answer_generation.py`: the loop is now `run_loop()`, reused by `main()` and `run_batch.py`. Topics come from Rule 9 if present. New log fields: `case_id`, `difficulty`, `rules_file`, `expected_solvable`, `precheck`, `outcome`.
- `loop_pipeline/mock_llm.py`: an OpenAI-compatible mock for testing without an API key.

## 6. Tests: `python -m pytest -q tests/test_tiered_pipeline.py` (26 tests)
- The solver agrees with brute force on 1,500 random small problems.
- SHACL + checker and the solver's rule check give the **same verdict and the same rules** on random assignments, for all levels.
- Every solver solution passes the SHACL checker.
- The CSV is balanced and labelled correctly, and the problem text round-trips through `parse_problem`.
- End to end: generator → CSV → problem text → mock LLM → check → feedback → round 2 → `stats.jsonl`.

## Notes
- Under the new rules, Max's example `problem.txt` is **unsolvable**: Series1 = Genetics + Physics.
- `tests/test_checker.py` was already broken before this change (it imports the old `checker.py` / `problems.py`).
- The real MAKI call was not tested here, because MAKI is not reachable from the sandbox. Run
  `python loop_pipeline/run_batch.py --difficulty Easy --limit 1` with `MAKI_API_KEY` set.
