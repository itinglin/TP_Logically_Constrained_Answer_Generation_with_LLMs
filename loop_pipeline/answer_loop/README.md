# Loop 2: answer loop (Sprint 2)

Call B answers a problem; a checker validates the answer and sends violations back, up to `--max-rounds`.
Every final answer is scored afterwards with the gold SHACL (see [evaluation](../../evaluation/README.md)).
Flow, conclusions and results: [sprint2/README.md](../../sprint2/README.md).

## Entry points

| Module | Variant | What checks every answer |
|---|---|---|
| `generated_shacl_loop` | C (A with `--hide-shacl`) | Loop 1 SHACL (shown in the prompt in C, hidden in A) |
| `revision_loop` | C+R | Loop 1 SHACL; the model may add a `### SHACL REVISION REQUEST` |
| `gold_shacl_loop` | V2 / upper bound | gold SHACL |
| `python_check_loop` | P | independent Python judge, no SHACL |

```bash
python -m loop_pipeline.answer_loop.generated_shacl_loop --case hard_001 --variant pv1
python -m loop_pipeline.answer_loop.revision_loop --shape-gate self --naming free --shape-model qwen3.8-27b \
    --model maki-chat --all-cases --variant pv1 --max-rounds 5
```

`run_loop2_self.sh` runs C and C+R for one model over all chosen wordings (see sprint2/README.md).

## Main options

| Option | Meaning | Default |
|---|---|---|
| `--case ID` / `--all-cases` | one or more problems / all 20 | `hard_001` |
| `--variant pv1\|pv2a\|pv3b\|all` | problem wording (the plan uses PV1, PV2a, PV3b) | `pv1` |
| `--dataset heldout` | the 40 held-out problems instead of the dev set | dev |
| `--model`, `--shape-model` | answering model; whose Loop 1 files to load | `maki-chat` |
| `--shape-gate self\|syntax\|gold`, `--naming free\|fixed`, `--shape-run all\|NAME` | which Loop 1 run | `self`, `free`, `all` |
| `--loop-mapping call_b\|none` | free naming: mapping-first, or the older own-vocabulary runs | `call_b` |
| `--hide-shacl` | variant A | off |
| `--history last\|full` | what earlier rounds the model sees | `last` |
| `--max-rounds N`, `--max-requests N` | round limit; C+R revision requests sent to Loop 1 | 3, 2 |
| `--defer-gold` | no gold score during the run (score later with `rescore_loop2.py`) | off |

## Mapping-first (free naming, default since 2026-12-13)

The answer has two parts: a `### MAPPING` (for every name of the rules text, such as `storedOn`,
`capacity`, `isRare`, `Large`, the term of the model's own Loop 1 ontology with that meaning) and a Turtle
block with **only its placements** (`:B1 :<its storedOn> :S2 .`). The loop then:

1. checks the mapping: every name mapped or `null`, every term declared, the right kind, no term used
   twice. Errors are fed back as `[Mapping]` violations and the SHACL step is skipped in that round;
2. builds the checked graph: the facts of the problem file plus the placements, written in the model's
   names through the mapping (trusted facts), so no fact can be miscopied;
3. validates that graph with the Loop 1 SHACL.

The final score uses the separate Call C mapping and the gold SHACL, never the loop's own mapping.
`result.json` records `answer_content` (`placements_only`) and `prompt_version` (`..._mapping_first`).

`--loop-mapping none` (runs before 2026-12-13): the answer restates every fact in its own vocabulary, and
[consistency.py](consistency.py) compares the IDs and values with the problem text.

## Prompt (v3, 2026-12-13)

Role, rules text, the Loop 1 ontology (+ SHACL in C and C+R), the output format (placements only, exact IDs
`:B1`, `:S1`), work steps (assign, check each shelf, fix, check the IDs, UNSOLVABLE only with the rule and
count that cannot be met), the mapping section, and in C+R the revision request. Feedback: the violations
plus a short footer; with `--history last` only the latest answer and feedback.

## C+R in short

A revision request re-runs Loop 1 (call A', T = 0.2) with the request, the answer graph and the violations.
The author keeps its files (`KEEP`, with a reason) or revises them; a revision must pass the self-test gate
within 3 replies or it is rejected. Accepted files hold for this problem only (`revisions/rev<n>/`).

## Output

`loop_pipeline/results*/<run>/<case>_<wording>/`: `result.json` (final answer, outcome, rounds,
`loop_vs_gold`, settings), `stats.jsonl` (one line per round), `problem.txt`, `*_roundN.txt` (replies).
`loop_vs_gold`: `both_pass`, `false_accept` (loop passed, gold fails), `false_alarm`, `both_fail`.

## Tests

```bash
python -m pytest -q tests/test_answer_loops.py tests/test_revision_loop.py tests/test_consistency.py \
    tests/test_self_gate_and_mapping.py
```
