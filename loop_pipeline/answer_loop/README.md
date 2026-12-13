# Sprint 2 answer loop

**Sprint 2 uses 20 problems per difficulty.** Hard has six wordings per problem (120 prompts); Easy and Medium use the CSV wording until their six wordings exist.

**The defaults are the main pipeline (P3):** Loop 1 shapes from the self-test gate with free naming, every verified Loop 1 run, the mapping written by call B in every answer, V1 in the loop and the gold score at the end. The upper bound (P1, P2) uses `--shape-gate gold --naming fixed`. The design is in the project doc `sprint2_experiment_design_v2.md`.

Loop 1 prepares two files per difficulty. The ontology defines the words an answer should use, such as book and shelf. SHACL defines checks, such as whether a shelf holds more books than its capacity. Loop 2 loads those files and asks an LLM to solve a specific problem. Both versions reuse the Sprint 1 generation and feedback loop.

## Sprint 2 experiment options

Use `generated_shacl_loop` for **V1** (variant C), `gold_shacl_loop` for **V2**, `python_check_loop` for **P** (the independent Python judge, `solver.check_assignment`, checks every answer; no SHACL) and `revision_loop` for **C+R** (V1 in which the model may revise its own SHACL, see below). All default to Hard and accept the options below. The same runs can be configured in one TOML with `run_pipeline.py` (see the main README).

| Option | What it changes | Default |
| --- | --- | --- |
| `--case ID` | Selects a problem. Repeat it for several, for example `--case hard_001 --case hard_002`. | `hard_001` |
| `--all-cases` | Runs all 20 Hard problems. Pair it with `--variant all` to cover all six wordings. | Off |
| `--variant NAME` | Selects one Sprint 2 wording (`pv1`, `pv2a`, `pv2b`, `pv2c`, `pv3a`, `pv3b`) or all six with `all`. | `pv1` |
| `--model NAME` | Chooses the model that answers this run. | `maki-chat` |
| `--shape-model NAME` | Chooses whose previously saved Loop 1 files to load, for example `maki-chat`, `qwen3.5-122b` or `qwen3.8-27b-thinking`. | `maki-chat` |
| `--difficulty LEVEL` | `Easy`, `Medium` or `Hard`. | `Hard` |
| `--shape-gate self\|syntax\|gold` | Loads Loop 1 results from the self-test gate (`Loop1_output_self/<model>/<naming>/<level>/`, main pipeline), the syntax gate (`Loop1_output_syntax/...`, check 1) or the gold-judge gate (`Loop1_output/`, upper bound). | `self` |
| `--prompt-ontology gold\|loop1` | `gold_shacl_loop` and `python_check_loop` only: show the gold ontology (`pipeline_input/Ontology.ttl`, no Loop 1 run needed) or the ontology and SHACL of the selected Loop 1 run in the prompt. | `loop1` for V2, `gold` for P |
| `--naming free\|fixed` | Loads free-name or fixed-name Loop 1 results. | `free` |
| `--shape-run all\|NAME` | Self gate: runs every verified Loop 1 run (one output subfolder per run) or one run folder. | `all` |
| `--mapping FILE` | Variant (P4): a `mapping.json` from call C for one Loop 1 run. Without it, call B writes the mapping. | none |
| `--max-rounds N` | Limits how many rounds a problem can take. | 3 |
| `--consistency-check auto\|on\|off` | Own vocabulary (`--loop-mapping none`) only: also compare every answer graph with the problem text (see "Consistency check in the own vocabulary" below). `auto` = on with `--loop-mapping none`; `off` = SHACL only, as in runs before 2026-12-11. | `auto` |
| `--hide-shacl` | Variant A (`generated_shacl_loop` only): the Loop 1 SHACL is left out of the prompt but still checks every answer. Without it the run is variant C. | Off |
| `--history last\|full` | `last`: each round sends only the system prompt, the problem, the latest answer and the latest feedback. `full`: every earlier answer and feedback stays in the conversation (all runs before 2026-12-13). | `last` |
| `--max-requests N` | C+R only: revision requests per problem that are sent to the Loop 1 model; later requests are logged as `ignored` and not sent. | 2 |

Choose either `--case` or `--all-cases` when specifying problems. Add `--help` to either entry point to see the full command reference.

## Loop 2 prompt v3 (2026-12-13)

`prompt_version` = `sprint2_answer_v3` (C), `sprint2_answer_v3_no_shacl` (A), `sprint2_answer_v3_revision` (C+R). Runs before this change are v2 and are not comparable with v3 runs. The changes apply to the Sprint 2 answer loops only; the shared `OUTPUT_FORMAT`, `FOOTER` and `CONFIRMATION` of the other pipelines are unchanged (`runner.loop2_format`, `LOOP2_FOOTER`, `LOOP2_CONFIRMATION`).

- **Fact check step.** A new step 4 asks the model to compare its graph with the problem text, book by book and shelf by shelf, in the order of the problem. All 12 false accepts of the 2026-12-11 C / C+R run were miscopied problem facts.
- **Individual names.** Every book and shelf must be named exactly by its problem ID (`:B1`, `:S1`, not `:Book1`); pv2c names only the shelves. pv3b answers had renamed B1 to `:Book1`.
- **A reason for UNSOLVABLE.** UNSOLVABLE needs the rule and the count from the problem's numbers that cannot be met. The feedback footer no longer offers UNSOLVABLE as a way out after a failed answer, and the confirmation asks the model to check its reason against the numbers.
- **Feedback history `last`** (default, `--history`): only the latest answer and feedback are sent, not the whole conversation.
- **C+R:** the revision hint after every failed answer is gone; a request needs a checked answer graph; at most `--max-requests` requests per problem reach the Loop 1 model. After an accepted revision the system prompt of call B is rebuilt with the revised ontology and SHACL (before v3 the answering model kept seeing the old files while it was checked with the new ones).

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

## Variant C+R: the model decides when its SHACL should be revised

`revision_loop` is variant C (Loop 1 ontology and SHACL in the prompt, Loop 1 SHACL checks every answer) plus one option and no extra call: in any reply the answering model (call B) may add a `### SHACL REVISION REQUEST` that quotes the sentence of the rules text the SHACL gets wrong and says what is wrong, together with its answer or without one. Since v3 the prompt asks it to fix its answer first and to request a revision only for an answer graph it has checked against the quoted sentence (too strict) or that breaks a sentence the SHACL does not check (too lenient).

```bash
NAMING=free bash run_loop2_self.sh qwen3.8-27b          # or directly:
python -m loop_pipeline.answer_loop.revision_loop --shape-gate self --naming free --shape-model qwen3.8-27b \
    --model qwen3.8-27b --all-cases --max-rounds 5
```

- **No extra call B.** Every call B reply is one round of `--max-rounds`, as in C. After a failed check the feedback reminds the model of the option. An answer that passes ends the run, as in C.
- **A request re-runs Loop 1 (call A').** The Loop 1 model (the shape model of the bundle, T = 0.2) gets its Loop 1 prompt, its own ontology, SHACL and tests, the request, and what the SHACL said about the current answer. It decides itself: `KEEP` (its explanation goes back to call B), or all three sections revised.
- **C+R v2 prompts (2026-12-08).** The author (call A') also gets the answer graph the request refers to and every violation its SHACL reports (with focus node). If the answer satisfies the quoted rule, the SHACL is too strict: the author revises it and adds the answer (or a reduced version) to `Tests.md` as a valid example, which the revised SHACL must accept. A KEEP must name the sentence of the rules text the shape checks. Call B may request a revision only for a specific answer graph (shape, violation message, triples), not because it finds no solution (then it answers UNSOLVABLE), and not again for the same rule after a KEEP. Runs before this change used the v1 prompts.
- **Revised files pass the Loop 1 self-test gate or are rejected.** The gate runs on the new files and tests (coverage of every rule, syntax, the model's own valid and invalid examples). A failed gate is fed back to the Loop 1 model, at most 3 replies; then the revision is rejected and the files stay as they were.
- **After the request the answer is checked again** with the current files: the new answer of the reply, or the previous one. Accepted files hold for this problem only.
- **Loop 1 self-gate results only** (`--shape-gate self`): they have `Tests.md`. Gold-gate results do not, so the command stops with an error. Fixed and free naming both work. With free naming, Loop 2 is **mapping-first** (default `--loop-mapping call_b`, also in `run_loop2_self.sh` since 2026-12-13; see "Mapping-first" below). `--loop-mapping none` keeps the older own-vocabulary runs: call B sees only its own ontology and SHACL, no `### MAPPING` task, restates every fact, and the loop checks the answer graph as written (plus the consistency check). In both cases the gold score needs a mapping.json written outside the loop (call C): pass it with `--mapping` (used for scoring only), or score the results later with `python rescore_loop2.py --results <run folder> --mapping <mapping.json>` (`result.json`: `gold_pending`). `--defer-gold` (also set by `run_loop2_self.sh`, for both namings) computes no gold score at all while the run is going on; every gold step (call C mapping, gold score of the answers and of the C+R choices, gold evaluation of the shapes) runs after the last answer, with `rescore_loop2.py` (no `--mapping` needed for fixed naming).
- **Right choice.** For every reply that refers to an answer graph: a request is right if the SHACL (before the revision) disagrees with gold on that answer (false alarm or false accept); no request is right if they agree. `n_missed` counts replies without a request although the SHACL was wrong.

In addition to the V1 files, C+R writes:

| File or field | What to look for |
| --- | --- |
| `revisions/rev<n>/` | The Loop 1 re-run of request n: `loop1_round<k>.txt` replies, `gate_round<k>.json`, and if files were written `Ontology.ttl`, `SHACL.ttl`, `Tests.md`, `status.json` (Loop 1 layout, so `evaluate_shapes.py` can score a revision for shape drift) |
| `result.json` `revision` | Replies judged, requests (right / unneeded), missed, `right_choice_rate`, revisions revised / kept by the author / rejected, Loop 1 tokens and seconds, and per entry the choices and revisions (critique, quotes, decision, gate stages, `rules_dropped`, the answer's loop and gold verdict before and after) |
| `result.json` | `loop2_variant` = `C+R`; `answer` is the last answer graph; `last_reply_was_revision` is true when the last reply had no answer |
| `stats.jsonl` | One line per call B reply; the Loop 1 re-runs are not rounds and are logged in `revision` |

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

## Mapping-first (free naming, `--loop-mapping call_b`, default since 2026-12-13)

The answer of call B has two parts: a `### MAPPING` (one JSON object: for every name of the rules text,
such as `storedOn`, `capacity`, `isRare`, `Large`, the local name of the term of its own Loop 1 ontology
with that meaning) and a Turtle block with **only its placements** (`:B1 :<its storedOn> :S2 .`). It does
not restate the facts of the problem. The loop then:

1. checks the mapping: every name mapped or null, every term declared in the ontology, the right kind
   (class, object property, datatype property, individual), no term used twice; errors are fed back as
   `[Mapping]` violations;
2. builds the checked graph: the facts of the problem file plus the placements, written in the model's
   own names through the mapping (`trusted_graph`), so no fact can be miscopied;
3. validates that graph with the Loop 1 SHACL.

The mapping is written again in every answer; in this experiment it maps the same rules text each time.
PV2c (books without IDs) keeps the full graph, because its books are told apart only by their restated
attributes. `result.json` records `answer_content` (`placements_only` or `full_graph`) and a
`prompt_version` ending in `_mapping_first`. The final score uses the separate call C mapping and the gold
SHACL, never the loop's own mapping, and is one score (assignment) only.

## Consistency check in the own vocabulary (`--loop-mapping none`)

Without a mapping in the loop there are no trusted facts: the Loop 1 SHACL sees only the facts the model chose
to write. Without a further check, an answer with invented IDs (`:Book1`, `:Shelf1`), a missing book, an empty
graph or a miscopied value (capacity 2 written as 5) can pass the loop. Since 2026-12-11 the loop therefore
also compares the answer graph with the problem text ([consistency.py](consistency.py), on by default with
`--loop-mapping none`, `--consistency-check off` to turn it off). It uses no gold schema and no mapping:

- **Expected IDs and values** come from the problem text the model saw (its parse, `ProblemCase.facts`):
  only values the text states, no defaults.
- **The answer is read through its own names and structure.** A value counts as given when an object of
  that ID spells it (IRI local name, literal or `rdf:type`, also with a prefix or suffix such as
  `:SpecialCollection`), whatever the property is called. A placement is any non-type triple between a book
  and a shelf of the problem, in either direction.

| Rule label in the feedback | Reported when |
| --- | --- |
| `Problem IDs` | the graph is empty; a book or shelf ID of the problem is missing; a node is used as a book or shelf that the problem does not have (an invented ID); a book is on no shelf of the problem |
| `Problem values` | a number or a true/false value differs from the text (a number the text does not give, or `true` the text does not state, also counts); a stated value (topic, size, collection, series) is missing for that ID; a size or collection the text does not give for that ID (`Large`, `Oversized`, `Special`; restating the defaults `Normal` and `General` is fine) |

PV2c books have no IDs: the answer books are matched one-to-one to the stated book profiles (topic and
attributes, any order); unmatched profiles are reported as missing books, unmatched answer books as books
that match none. The findings are violations like SHACL violations (`source` = `consistency`, listed first),
so the model gets them as feedback and in C+R can use them before deciding whether its SHACL is wrong.
`result.json` records `consistency_check`; each round result has `n_consistency_violations`.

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
python -m pytest -q tests/test_answer_loops.py tests/test_self_gate_and_mapping.py tests/test_revision_loop.py \
    tests/test_consistency.py
```
