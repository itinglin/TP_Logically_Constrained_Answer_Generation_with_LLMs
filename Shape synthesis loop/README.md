# Validation gate: LLM-generated ontology + SHACL

An LLM writes the ontology and the SHACL from the rules text. Before that SHACL is used to check answers,
a **validation gate** tests it, and the gate's findings go back to the LLM until it passes (**Loop 1**).

```
rules_{level}.txt ──► LLM ──► ontology + SHACL ──► gate ──► pass? ── yes ──► Loop1_output/
                       ▲                             │
                       └──── feedback ◄──────────────┘ no   (until it passes or max_rounds)
```

**The verified ontology + SHACL of Loop 1 are in `Loop1_output/{model}/{level}/`**
(`Loop1_output/{model}/free-mapping/{level}/` with `naming = "free"`). `status.json` there says whether
the gate passed. These files are the input of Loop 2. A verified result is never replaced by an
unverified one.

## Three gates: `syntax`, `self` and `gold`

| `[run] gate` / `--gate` | Check | What decides that the shapes are accepted | Output folder |
|---|---|---|---|
| `syntax` | 1 | only that the files are well-formed: ontology Turtle + domain/range, SHACL Turtle, own-ontology terms, SPARQL, meta-SHACL (`self_gate.py`, `syntax_only`). No rule coverage, no tests; the reply has only `### ONTOLOGY` and `### SHACL` | `Loop1_output_syntax/{model}/{naming}/{level}/{experiment}_r{n}/` |
| `self` (main pipeline) | 2 | only what the LLM wrote: syntax, meta-SHACL, own-ontology terms, one shape per rule, and the LLM's own valid / invalid example per rule (`self_gate.py`) | `Loop1_output_self/{model}/{naming}/{level}/{experiment}_r{n}/` (one folder per run) |
| `gold` (default) | 3 | our random worlds, mutations and independent Python judge (`run_gate.py`) | `Loop1_output/` |

With `syntax` and `self`, `fact_rules` is always false and call A writes no mapping.
Loop 1 can also be run from the pipeline TOML (`python run_pipeline.py configs/pipeline.toml` at the
repository root), alone or followed by Loop 2.

The gold gate is not available in a real deployment (if we had a judge, we would not need
the SHACL). With `gate = "self"` no gold knowledge reaches the LLM: the prompt asks for a
`### TESTS` section with a valid and an invalid example answer for every rule, and the SHACL
must accept every valid example and reject every invalid one with a shape of that rule. When
they disagree, the feedback asks the LLM to decide which of the two is wrong. Call A then
writes no mapping (with free naming the answering model writes it in Loop 2, call B), and
`fact_rules` is always false because Loop 2 adds the given facts as trusted data.

The main pipeline runs every model on Easy, Medium and Hard, three independent runs each
(`[run] repeats = 3`); Loop 2 uses every verified run:

```bash
python shape_loop.py configs/self_gate.toml --tag self_free
```

The gold gate can still measure the quality of a self-gate result afterwards, without any
feedback and with new seeds:

```bash
python evaluate_shapes.py --bundle Loop1_output_self/qwen3.5-122b/free/Hard/<run folder> \
    --mapping reference_mapping.json
```

With free naming the evaluation needs a mapping: use the reference mapping written by hand for
that run (or a call C mapping). It writes `evaluation/evaluation.json` with the per-rule verdicts (`OK`, `MISSING`,
`INCOMPLETE`, `TOO STRICT`) and the ontology check against the concept inventory.

## Run

```bash
pip install rdflib pyshacl openai
$env:MAKI_API_KEY = "..."                     # never write the key into a file
python shape_loop.py configs/simple_easy.toml --tag first_try
python shape_loop.py configs/shape_loop.toml --difficulties Medium Hard --tag mh
python shape_loop.py configs/shape_loop.toml --naming free --tag free_names
```

`--models`, `--difficulties`, `--naming`, `--gate` and `--shacl-from` override the config. The round cap
cannot be changed per experiment: every Loop 1 run uses `LOOP1_MAX_ROUNDS = 15` (`shape_loop.py`), so all
models, namings and reruns get the same budget.

| Config key | Meaning |
|---|---|
| `[llm] base_url`, `model`, `temperature` | MAKI endpoint, one model or a list, temperature (0.2 recommended) |
| `[run] difficulties` | Levels to run (LLM attempts per model and level: `LOOP1_MAX_ROUNDS` = 15) |
| `[run] shacl_from` | `"llm"` (default): the LLM writes every shape; `"owl"`: SHACL from the ontology, see below |
| `[run] gate` | `"gold"` (default): gold-judge gate; `"self"`: self-test gate; `"syntax"`: syntax only, see above |
| `[run] repeats` | independent runs per model and difficulty (self gate: each kept in its own folder) |
| `[run] naming` | `"fixed"`: the prompt lists our names; `"free"`: own names + a mapping (from call A with the gold gate; with the self gate call B writes it in Loop 2) |
| `[run] fact_rules` | `false` (recommended): only rule shapes; the `problem:` shapes are added in Loop 2 |
| `[run] unstick_temperature` | Temperature for one round after the LLM repeats its previous reply |
| `[gate] seeds` | Random worlds per round (about 20-45 tests each) |

## SHACL from the ontology (`shacl_from = "owl"`, self or syntax gate)

The ontology is the single source of truth. Every rule OWL can express is an OWL axiom on the class it is
about (`rdfs:subClassOf` an `owl:Restriction`: cardinality, qualified cardinality, `someValuesFrom`,
`allValuesFrom`, `hasValue`), with the rule number in the restriction's `rdfs:comment` (`"Rule 2"`).
`owl2shacl.py` converts these axioms to SHACL without an LLM. What OWL cannot express (two paths that meet
at one node: a join, counting, comparisons, "no other ...": a join plus negation) the LLM writes by hand
as `sh:SPARQLConstraint` in the `### SHACL` section, which may hold nothing else. The self gate then runs on
both parts merged. Published files: `SHACL.ttl` (merged, used by Loop 2) and `SHACL_sparql.ttl` (the
hand-written part). C+R revisions follow the same split.

## One round of Loop 1

1. The LLM gets the rules of one level and returns `### ONTOLOGY` and `### SHACL` (and `### MAPPING`
   with free naming).
2. The gate checks them (below).
3. If the gate fails, the feedback goes back to the LLM: the rules that passed (*keep them*), the failing
   rules quoted from the rules file, and one small answer the SHACL got wrong, e.g.

```
1. Rule 5:
   > A shelf without a size is not `:Oversized`.
   INCOMPLETE. Your shapes accept: a Large book on a shelf that has no :shelfSize at all.
   Example your SHACL accepted (it must be rejected):
   :S3 a :Shelf ; :capacity 4 .
   :B1 a :Book ; :bookTopic :Mechanics ; :storedOn :S3 ; :bookSize :Large .
```

4. Repeat until the gate passes or `max_rounds` is reached.

## What the gate checks

It stops at the first failing step:

| Step | Checks | Typical catch |
|---|---|---|
| 1. Ontology | valid Turtle; exactly the classes, properties and values the rules need, with the right domains and ranges | missing `:capacity`, capacity typed `nonNegativeInteger` |
| 2. SHACL | valid Turtle; only terms of the ontology; valid SPARQL with declared prefixes | `] ;` instead of `] .`, `lib:` without `PREFIX lib:` |
| 3. Hints | every rule mentions its terms; no property used backwards (never fails on its own) | `$this :storedOn ?book` in a shape for shelves |
| 4. Behaviour | the SHACL accepts every correct test answer and rejects every wrong one | missing rule, forgotten default, too-strict rule |

### Behaviour tests

- **Random correct worlds** (books, shelves, topics, sizes, series, capacities) for the level, new every
  round, so the LLM cannot pass by fixing only the examples it was shown.
- **Valid edge cases** that must be accepted: a shelf that is exactly full, an empty shelf with capacity 0,
  a book without a size, sibling topics on one shelf, two series sharing a shelf, ...
- **Wrong answers** that each break one rule and must be rejected: one book too many, a Large book on a
  shelf without a size, a capacity written as `"3"`, a series split over two shelves, ...
- **An independent judge:** which answers are right is decided by a separate Python implementation of the
  rules, never by the SHACL under test.

### Verdicts

| Verdict | Meaning |
|---|---|
| `OK` | every wrong answer for the rule rejected, no correct answer rejected |
| `MISSING` | no wrong answer for the rule rejected |
| `INCOMPLETE` | some kinds of violation rejected, others accepted |
| `TOO STRICT` | correct answers rejected (the gate shows the smallest one) |

The gate passes only if every rule is `OK`.

## Output of a run

```
results/{date_time}_{tag}/
    summary.md                    outcome per model and level + per-round table
    stats.jsonl                   one line per round: stage, verdicts, tokens, time
    {model}/{level}/
        round{n}_response.txt     raw reply
        round{n}_ontology.ttl, round{n}_shacl.ttl
        round{n}_feedback.txt     what went back to the LLM
        gate_round{n}/            log.txt, report.json, failures/
        final/                    last ontology + SHACL + status.json
Loop1_output/{model}/{level}/     final ontology + SHACL (+ status.json), the input of Loop 2
```

## Files

| File | Role |
|---|---|
| `shape_loop.py` | Loop 1: prompt, LLM call, gate, feedback, rounds, storage |
| `self_gate.py` | the self-test gate (`gate = "self"`) and the syntax gate (`gate = "syntax"`): no gold knowledge |
| `evaluate_shapes.py` | scores a Loop 1 result with the gold gate, without feedback |
| `prompts.py`, `feedback.py` | the prompt and reading the reply; the feedback text |
| `run_gate.py` | the gate |
| `check_ontology.py` | gate step 1 |
| `scenario.py`, `mutations.py`, `checker.py` | random worlds, test answers, the independent judge |
| `render.py` | translates tests into the LLM's names |
| `concepts_*.json`, `rules/` | what each level needs; the rules text |

## Checking a SHACL file directly

```bash
python run_gate.py --shacl shacl/reference.ttl --shacl-vocab rules --variant v0 --difficulty Hard
```

Every rule should be `OK`. Tests the SHACL gets wrong are saved in `gate_out/failures/` with the SHACL's
messages. `--no-fact-rules` skips the `problem:` tests; `--dry-run` only writes the test answers.
