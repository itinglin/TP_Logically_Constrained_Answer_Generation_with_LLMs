# Validation gate: LLM-generated ontology + SHACL

An LLM writes the ontology and the SHACL from the rules text. Before that SHACL is used to check answers,
a **validation gate** tests it, and the gate's findings go back to the LLM until it passes (**Loop 1**).

```
rules_{level}.txt ──► LLM ──► ontology + SHACL ──► gate ──► pass? ── yes ──► Loop1_output/
                       ▲                             │
                       └──── feedback ◄──────────────┘ no   (until it passes or max_rounds)
```

**The verified ontology + SHACL of Loop 1 are in `Loop1_output/{model}/verifier_level{n}/{level}/`**
(`Loop1_output/{model}/free-mapping/verifier_level{n}/{level}/` with `naming = "free"`), where `n` is
the verifier level 1, 2 or 3. `status.json` there says whether
the gate passed. These files are the input of Loop 2. A verified result is never replaced by an
unverified one.

Flow, conclusions and results of Sprint 2: [sprint2/README.md](../sprint2/README.md). How to run the two
strongest generation methods (J and D) and their results: [sprint2/LOOP1_METHODS.md](../sprint2/LOOP1_METHODS.md).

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

`--models`, `--difficulties`, `--max-rounds` and `--naming` override the config.

| Config key | Meaning |
|---|---|
| `[llm] base_url`, `model`, `temperature` | MAKI endpoint, one model or a list, temperature (0.2 recommended) |
| `[run] difficulties`, `max_rounds` | Levels to run; LLM attempts per model and level |
| `[run] gate` | `"gold"` (default): gold-judge gate; `"self"`: self-test gate; `"syntax"`: syntax only, see above |
| `[run] repeats` | independent runs per model and difficulty (self gate: each kept in its own folder) |
| `[run] naming` | `"fixed"`: the prompt lists our names; `"free"`: own names + a mapping (from call A with the gold gate; with the self gate call B writes it in Loop 2) |
| `[run] fact_rules` | `false` (recommended): only rule shapes; the `problem:` shapes are added in Loop 2 |
| `[run] generation` | `"full"` (default): the LLM writes the SHACL; `"owl2shacl"`: method 4, structural shapes derived from OWL axioms; `"spec"` / `"spec_templates"`: it writes a SPEC that `compile_spec.py` compiles (methods 5 / 6, below) |
| `[run] unstick_temperature` | Temperature after the LLM repeats its previous reply, kept until the gate result changes |
| `[gate] level` | Verifier level 1, 2 or 3 (default 3), see below |
| `[gate] audit_level3` | Level 1 only: score the final files once with the full test battery |
| `[gate] seeds` | Random worlds per round (about 20-45 tests each) |
| `[gate] own_mutations` | self gate and level 2: the accepted valid examples, changed in generic ways read off the LLM's own ontology, must be rejected (stage `own_mutations`) |
| `[gate] dual_encoding`, `dual_worlds` | self gate and level 2 (method 7): a second encoding of the rules votes against the SHACL (stage `dual_encoding`, see below); `dual_worlds` random worlds per round (default 30) |

## Better feedback in the self gate (`configs/plan_JS2_self_loop1_ideas.toml`)

Six switches under `[gate]`, all off by default. They use only the rules text and the model's own files.

- `property_check`: when every other check has passed, the gate changes one value in the model's own valid examples (a
  second value, no value, a value outside a fixed list, a negative number). Changes that the SHACL still accepts go
  back as questions, because the gate cannot know whether the rules allow them. Unchanged files count as "allowed",
  and a question is sent at most twice. A run whose last open point is a question is still accepted;
  `status.json` lists it under `open_property_questions` (`property_check.py`).
- `examples_separate`: a missing example no longer stops the round. All other checks run first. If only examples are
  missing (stage `examples_missing`), the model sends just those, and its other files are kept.
- `direction_check`: adds a hint when a query uses a property against its own `rdfs:domain` and `rdfs:range`.
- `syntax_hints`: adds the lines around a Turtle error and the corrected line for common Turtle and SPARQL mistakes
  (`gate_hints.py`). Neither kind of hint decides whether a round passes.
- `case_examples` (`configs/plan_JS3_self_case_examples.toml`): some rules name several cases ("if A, B, or C", or what a
  book "may" do). The prompt then asks for a valid example per case, and for an invalid "near miss" that uses the same
  properties although no case holds. The cases are read from the rules text (`case_examples.py`).
- `plain_integers`: a range of `xsd:nonNegativeInteger` or `xsd:positiveInteger` also accepts a plain `5`.

## Method 4: OWL axioms + owl2shacl (`[run] generation = "owl2shacl"`)

The LLM states every constraint of the "Properties" part as OWL axioms in its ontology (cardinality
restrictions or `owl:FunctionalProperty`, `rdfs:range` with xsd types, `owl:oneOf` for enumerations, a
datatype restriction for "non-negative") and writes SHACL only for the numbered rules
(`prompts.PROMPT_OWL2SHACL`). `owl2shacl_gen.py` derives the structural shapes from the axioms with
[owl2shacl](https://github.com/sparna-git/owl2shacl) (LGPL-3.0, vendored in `third_party/owl2shacl/`, run
with pySHACL's SHACL-AF rules) plus our supplement `owl2shacl_extra.py`, and appends them to the LLM's
SHACL. The gate, the feedback and the published `SHACL.ttl` use the merged file; the LLM's own SHACL is
kept in `round{n}_llm_shacl.ttl` and the derived shapes in `round{n}_derived_shacl.ttl`. Derived shapes
say "derived from the ontology" in their messages, and the feedback then asks the LLM to fix the OWL
axiom. Works with every gate, level and naming. Condition E: `configs/plan_E_owl2shacl.toml`
(published to `Loop1_output_owl2shacl/`).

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

## Methods 5 and 6: the LLM writes a SPEC, a compiler writes the SHACL

With `[run] generation = "spec"` (method 5, `configs/plan_F_spec.toml`) or `"spec_templates"` (method 6,
`configs/plan_G_spec_templates.toml`) the LLM writes no SHACL. Its reply has `### ONTOLOGY`, a `### SPEC`
JSON block and `### RULES`; `compile_spec.py` turns them into the SHACL that the gate, the level-3 audit
and publishing use (`round{n}_shacl.ttl`; the raw SPEC is kept as `round{n}_spec.json` and `final/Spec.json`).

```json
{"properties": {"capacity": {"subject": "Shelf", "value": "xsd:integer", "min": 1, "max": 1,
                             "minInclusive": 0, "rule": "4"},
                "bookSize": {"subject": "Book", "value": "BookSize", "max": 1, "oneOf": ["Normal", "Large"],
                             "default": "Normal", "rule": "5"}},
 "rules": [{"id": "4", "focus": "Shelf", "template": "count_at_most",
            "params": {"path": "storedOn", "limit": "capacity"}}]}
```

- **Properties** compile to SHACL Core: `min` -> `sh:minCount`, `max` -> `sh:maxCount`, a class value ->
  `sh:class` + `sh:nodeKind sh:IRI`, an xsd value -> `sh:datatype` (+ `sh:minInclusive` / `sh:maxInclusive`),
  `oneOf` -> `sh:in`, each with `sh:description "Rule N"`.
- **Method 5:** every rule clause is a block in `### RULES` (`#### Rule 7, clause 2`, `focus:`, `message:`
  and a ```` ```sparql ```` `SELECT $this WHERE {...}`); the compiler adds the PREFIX lines and wraps it in an
  `sh:SPARQLConstraint` with `sh:description "Rule 7, clause 2"`.
- **Method 6:** every rule clause is a template call in the SPEC's `"rules"`. The library is domain-generic:
  `count_at_most`, `if_then_via`, `group_same_target`, `homogeneous_target`, `compatible_via_hierarchy`
  (documented in `compile_spec.TEMPLATES`). The escape hatch `"template": "custom"` takes a query as in
  method 5; how often it is used is in `stats.jsonl` and `status.json` (`spec_stats.custom_rules`).
- Before compiling, static checks compare the SPEC with the ontology (min > max, a default outside `oneOf`,
  unknown classes / properties / individuals, a value type that is not the property's `rdfs:range`, unknown
  templates or parameters). Their problems, and JSON / JSON Schema errors, go back to the LLM with the SPEC
  path (`SPEC properties.capacity: ...`), without running the gate (`failed_stage` `spec_format` /
  `spec_check`). Gate feedback ends with the SPEC entries of the failing rules.
- Works with fixed and free naming and with all gates (gold levels 1-3, self, syntax), but not with
  `fact_rules = true` (rejected by `load_config`). Gold-gate results are published to
  `Loop1_output/{model}/[free-mapping/]{generation}/verifier_level{n}/{difficulty}/`.

## Verifier levels

The gate has three levels of strictness (`[gate] level`). The level-1 checks run at every level, and
their failures are always sent back to the LLM.

| Level | Checks | Feedback to the LLM |
|---|---|---|
| 1 | Steps 1-3 below: syntax, terms, SPARQL, every rule has a shape (named `Rule N` in the SHACL) | level-1 problems |
| 2 | Level 1 + the LLM also writes a valid and an invalid example answer per rule; its SHACL must accept the valid one and reject the invalid one | level-1 problems + disagreements with its own examples, shown next to its own shape for the rule |
| 3 | Level 1 + the full behaviour test battery (step 4) | everything (default) |

At level 2 our own tests never decide anything and never go back to the LLM. After the loop, the final
files get one score with the full battery (level 3), stored in `status.json` (`level3_score`) and in
section 3 of `summary.md`. Whether the LLM labelled its examples correctly is also logged
(`example_labels_right` in `stats.jsonl`). At level 1 the same score is optional (`audit_level3 = true`).

## Method 7: two encodings that vote (`[gate] dual_encoding = true`)

After a reply passed every other check of verifier level 2 (or of the self gate), one extra LLM call
(`prompts.PROMPT_DUAL`, same model) sees only the rules text and the LLM's own ontology, never its
SHACL, and writes every rule clause again as a SPARQL violation query (`SELECT ?this` or `ASK`).
Both encodings judge the same worlds, none of them from gold knowledge: the LLM's own valid and
invalid examples, their own-ontology mutations, and `dual_worlds` random well-typed worlds of its
ontology (`own_worlds.py`, fixed seed per round). Where the SHACL verdict for a rule (results whose
description names "Rule N") and the queries' verdict differ, one of the two is wrong: per rule the
smallest such world, reduced triple by triple, goes back with both verdicts, and call A decides
against the rules text (the second encoding may be the wrong one). The second encoding is written
anew in every round that reaches the stage and kept as `round{n}_dual.md`; `stats.jsonl` has
`dual_disagreements` and `dual_rules_checked`. Rules whose queries are missing or fail are not
judged, and a failed second call does not fail the stage. `configs/plan_H_dual.toml` is plan D plus
`own_mutations` and `dual_encoding` (condition H).

## What the gate checks

It stops at the first failing step:

| Step | Checks | Typical catch |
|---|---|---|
| 1. Ontology | valid Turtle; exactly the classes, properties and values the rules need, with the right domains and ranges | missing `:capacity`, capacity typed `nonNegativeInteger` |
| 2. SHACL | valid Turtle; only terms of the ontology; valid SPARQL with declared prefixes; every query uses `$this`; no subquery uses an outer variable it does not return | `] ;` instead of `] .`, `lib:` without `PREFIX lib:`, `SELECT ?shelf WHERE { ?shelf a :Shelf ...}` |
| 3. Shapes per rule | every rule has a shape (the SHACL names it `Rule N`); hints: every rule mentions its terms, no property used backwards | no shape for Rule 6; `$this :storedOn ?book` in a shape for shelves |
| 4. Behaviour (level 3) | the SHACL accepts every correct test answer and rejects every wrong one | missing rule, forgotten default, too-strict rule |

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
        round{n}_examples.md      the LLM's own example answers (verifier level 2)
        round{n}_feedback.txt     what went back to the LLM
        gate_round{n}/            log.txt, report.json, failures/
        final/                    last ontology + SHACL + status.json (+ level3_score/ at levels 1-2)
Loop1_output/{model}/verifier_level{n}/{level}/   final ontology + SHACL (+ status.json), the input of Loop 2
```

## Files

| File | Role |
|---|---|
| `shape_loop.py` | Loop 1: prompt, LLM call, gate, feedback, rounds, storage |
| `self_gate.py` | the self-test gate (`gate = "self"`) and the syntax gate (`gate = "syntax"`): no gold knowledge |
| `dual_encoding.py`, `own_worlds.py` | method 7: the second encoding and its vote; random worlds of the LLM's own ontology |
| `evaluate_shapes.py` | scores a Loop 1 result with the gold gate, without feedback |
| `prompts.py`, `feedback.py` | the prompt and reading the reply; the feedback text |
| `compile_spec.py` | methods 5 / 6: SPEC schema, static checks, template library, SPEC -> SHACL compiler |
| `run_gate.py` | the gate |
| `check_ontology.py` | gate step 1 |
| `owl2shacl_gen.py`, `owl2shacl_extra.py`, `third_party/owl2shacl/` | method 4: shapes derived from the OWL axioms |
| `scenario.py`, `mutations.py`, `checker.py` | random worlds, test answers, the independent judge |
| `render.py` | translates tests into the LLM's names |
| `concepts_*.json`, `rules/` | what each level needs; the rules text |

## Checking a SHACL file directly

```bash
python run_gate.py --shacl shacl/reference.ttl --shacl-vocab rules --variant v0 --difficulty Hard
```

Every rule should be `OK`. Tests the SHACL gets wrong are saved in `gate_out/failures/` with the SHACL's
messages. `--no-fact-rules` skips the `problem:` tests; `--dry-run` only writes the test answers.
`--level 1` or `--level 2 --examples examples.md` runs a weaker verifier level.