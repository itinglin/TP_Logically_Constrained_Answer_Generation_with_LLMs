# Loop 1 gates G1 (syntax only) and G1.5 (syntax + smoke run) vs method J, 2026-12-17

**Question (RQ1):** does a cheaper Loop 1 gate that only checks syntax give usable SHACL, and how much does it save?

- **G1:** J's generation (OWL axioms + owl2shacl, prompt v2), gate = `syntax` (Turtle parses, domain/range,
  own terms declared, SPARQL parses, meta-SHACL). No examples; feedback = syntax errors only.
  Config `Shape synthesis loop/configs/plan_G1_owl2shacl_syntax.toml`, frozen on main (2f7ea58c) before the runs.
- **J (rerun):** `configs/plan_J_owl2shacl_clauses.toml --naming free`, run at the same time under the same API load,
  because the token/time logs of the original J runs are only on the VPS.
- Hard rules, free naming, 3 runs per model, at most 8 rounds. Gold is used only afterwards:
  call C mapping (qwen3.5-122b) + `evaluate_shapes.py` (seeds 9000-9009), the same scoring as the J bundles.

## Results

| Model | Gate | Passed own gate | Rounds (mean) | Tokens per run (mean, prompt + completion) | LLM time per run (mean) | Gold: all 8 rules OK |
|---|---|---|---|---|---|---|
| maki-chat | G1 | 3/3 | 2.7 | 21.1k | 48 s | 0/3 (SHACL crashes at runtime) |
| maki-chat | J | 3/3 | 5.7 | 90.8k | 130 s | 3/3 |
| qwen3.8-27b | G1 | 3/3 | 1.3 | 8.7k | 33 s | 0/3 (2 crash at runtime, 1 ontology structure) |
| qwen3.8-27b | J | 0/3 | 8 | 129.2k | 172 s | 0/3 (not passed, crash at runtime) |
| qwen3.8-27b-thinking | G1 | 3/3 | 1.0 | 14.0k | 64 s | 0/3 (ontology structure) |
| qwen3.8-27b-thinking | J | 3/3 | 5.7 | 112.0k | 209 s | 3/3 |

Per-run numbers: `Shape synthesis loop/results/2026-12-17_2203_*/stats.jsonl`; gold verdicts:
`.../run<n>/final/evaluation/evaluation.json`. Gate time (J's own example checks) is 3-9 s per run, not included.

## What this shows

1. **G1 is 4-10x cheaper in Loop 1** (tokens) and 2-4x faster, and passes its own gate in 1-5 rounds.
2. **None of the 9 G1 shapes is usable as it is.** 6 of 9 make pySHACL fail at validation time
   ("pre-bound variables must be selected from a nested SELECT", i.e. a SPARQL rule query without `$this` in a
   subquery): the files parse, but they cannot validate any answer, so in Loop 2 every check would error.
   The other 3 thinking runs and 1 qwen3.8-27b run stop at the gold ontology check (one `Normal` individual
   per size class instead of a shared one), so their rules are not scored.
3. **J's examples are what catch these errors:** running its own examples through pySHACL hits the same
   runtime error and the LLM fixes it. qwen3.8-27b never got past it in 8 rounds (0/3, earlier J run1 passed),
   maki-chat and thinking did (6/6 Gold-equivalent, same as the original J runs).
4. For RQ3/RQ4 this means G1's SHACL cannot be fed into Loop 2 as planned: 6 of 9 runs give no working validator.

## G1.5: syntax + smoke run (added after the G1 result)

- **G1.5:** G1 plus one check: the SHACL must run without a pySHACL error on 2 small sample graphs generated
  from the model's own ontology (`own_worlds.random_world`, no gold knowledge). Whether the samples conform is
  not looked at; no own examples. Config `configs/plan_G1_5_owl2shacl_syntax_smoke.toml`, code `self_gate.py`
  (`smoke_run`), frozen on main (35ed40bf) before the runs. Offline, the check rejects all 9 G1 files and
  accepts all 6 working J files.

| Model | Gate | Passed own gate | Rounds (mean) | Tokens per run (mean) | LLM time per run (mean) | Gold: all 8 rules OK |
|---|---|---|---|---|---|---|
| maki-chat | G1 | 3/3 | 2.7 | 21.1k | 48 s | 0/3 |
| maki-chat | G1.5 | 2/3 | 6.0 | 53.2k | 60 s | 1/3 (1 of 2 passed) |
| maki-chat | J | 3/3 | 5.7 | 90.8k | 130 s | 3/3 |
| qwen3.8-27b | G1 | 3/3 | 1.3 | 8.7k | 33 s | 0/3 |
| qwen3.8-27b | G1.5 | 1/3 | 7.0 | 60.2k | 66 s | 0/3 |
| qwen3.8-27b | J | 0/3 | 8 | 129.2k | 172 s | 0/3 |
| qwen3.8-27b-thinking | G1 | 3/3 | 1.0 | 14.0k | 64 s | 0/3 |
| qwen3.8-27b-thinking | G1.5 | 3/3 | 3.3 | 44.3k | 90 s | 2/3 |
| qwen3.8-27b-thinking | J | 3/3 | 5.7 | 112.0k | 209 s | 3/3 |

Totals over the 9 runs: G1 0/9 usable at 131k tokens, G1.5 3/9 (3 of 6 passed) at 455k, J 6/9 (6 of 6 passed) at 996k.

5. **The smoke run fixes the runtime crash.** Every G1.5 run that passed has SHACL that runs on data; most rounds
   were spent on exactly this error (`shacl_runtime`), which the models fix from the pySHACL message alone.
6. **What G1.5 still lets through is the ontology design.** The 3 passed-but-wrong runs (maki-chat run2,
   qwen3.8-27b run2, thinking run3) all declare one `Normal` size per class (book / shelf) instead of a shared
   value, so the gold ontology check stops them and their rules are not scored. J has no such run; a likely reason (not tested) is that its
   examples compare book and shelf sizes directly, which fails when the two use different individuals.
7. **Cost:** G1.5 costs about half of J's tokens and a third to a half of its time, for half the usable runs.
   Per usable run: G1.5 about 152k tokens, J about 166k, so G1.5 is not clearly cheaper per working SHACL.
