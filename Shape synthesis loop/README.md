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
| `[run] naming` | `"fixed"`: the prompt lists our names; `"free"`: own names + a mapping |
| `[run] fact_rules` | `false` (recommended): only rule shapes; the `problem:` shapes are added in Loop 2 |
| `[run] unstick_temperature` | Temperature for one round after the LLM repeats its previous reply |
| `[gate] seeds` | Random worlds per round (about 20-45 tests each) |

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
