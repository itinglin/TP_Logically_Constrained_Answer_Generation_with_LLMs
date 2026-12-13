# Loop 2 run plan for the team (held-out set, setting J)

All runs use the 30 held-out problems (`Problem Sets Heldout/`: 20 Hard + 10 Harder; wordings PV1, PV2a, PV3b),
free naming, mapping-first, at most 5 rounds, T = 0.7, gold only after the run (`--defer-gold`).
Loop 1 is always setting J, run1 of each model, no reruns:

| Loop 1 folder | Model | Passed its own gate |
|---|---|---|
| `Shape synthesis loop/Loop1_output_J/maki-chat/free/Hard/run1` | maki-chat | yes |
| `Shape synthesis loop/Loop1_output_J/qwen3.8-27b-thinking/free/Hard/run1` | qwen3.8-27b-thinking | yes |

Source: `origin/feature/loop1-action-plan`, `Shape synthesis loop/results_best_methods/Hard_free/J_owl2shacl_clauses/<model>/run1/`.
The `mapping.json` in these folders is the Loop 1 model's own; mapping-first ignores it (call B writes the mapping).

## Order

1. **Start now, all in parallel (4 cells):** maki's own J with A, C and C+R, and the Gold SHACL upper bound.
2. **After step 1 (1 cell):** the best of A / C / C+R + verbalizer.
3. **After step 2 (1 cell):** thinking's J, maki-chat answers, with the best pipeline of steps 1 and 2.

## Commands (repo root, Git Bash, `MAKI_API_KEY` exported)

```bash
J_MAKI="Shape synthesis loop/Loop1_output_J/maki-chat/free/Hard/run1"
J_THINK="Shape synthesis loop/Loop1_output_J/qwen3.8-27b-thinking/free/Hard/run1"
export NAMING=free DATASET=heldout WORDINGS="pv1 pv2a pv3b" MAPPING_MODEL=qwen3.5-122b

# 1a. maki's own J: A, C and C+R (step 1, in parallel with 1b)
LOOP1_BUNDLE="$J_MAKI" VARIANTS="A C CR" bash run_loop2_self.sh maki-chat

# 1b. Upper bound (step 1): gold ontology in the prompt, gold SHACL checks every answer (--prompt-ontology gold is required)
for v in pv1 pv2a pv3b; do
  python -m loop_pipeline.answer_loop.gold_shacl_loop --prompt-ontology gold --difficulty Hard --all-cases --dataset heldout \
      --variant $v --model maki-chat --max-rounds 5 --output-dir loop_pipeline/results_bundle/gold/maki-chat
done

# 2. Best variant of step 1 (here C) + verbalizer: thinking rewrites the raw SHACL report in plain English
LOOP1_BUNDLE="$J_MAKI" VARIANTS="C" VERBALIZER_MODEL=qwen3.8-27b-thinking bash run_loop2_self.sh maki-chat

# 3. thinking's J, maki-chat answers, with the best pipeline of steps 1 and 2
LOOP1_BUNDLE="$J_THINK" VARIANTS="C" bash run_loop2_self.sh maki-chat
```

Output: `loop_pipeline/results_bundle/<Loop 1 model>_run1/maki-chat[_verbalizer]/`. The script checks that the folder
passed its own gate and has free naming, and logs the folder it used in `logs/self_free_maki-chat/steps.log`.

## How C+R and the verbalizer work

- **C+R.** In any reply maki-chat may add a `### SHACL REVISION REQUEST` (at most 2 per problem). The Loop 1 model of
  the folder (call A') then keeps the files or sends revised ones. The J folders have no `Tests.md`, so with its first
  revision the author also writes a valid and an invalid example per rule; the revised files must pass the
  self-test gate on these examples. The revised SHACL is edited as text (no new owl2shacl run).
- **Verbalizer** (Ozlem's method, from Loop 1): after every failed round the raw SHACL report goes to a second LLM
  (thinking), which rewrites it as 3-6 plain English repair instructions. maki-chat gets these instructions plus the
  unchanged answer-format footer. Each call is logged in `<case>/stats_verbalizer.jsonl` (report, plain text, tokens).

## Baseline

No separate run: the first reply of every A case is the answer without any loop; it is scored as the baseline.
