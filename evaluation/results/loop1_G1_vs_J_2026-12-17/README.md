# Loop 1 gate G1 (syntax only) vs method J, 2026-12-17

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
