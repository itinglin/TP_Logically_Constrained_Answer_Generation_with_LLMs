# Loop 2 run plan for the team (held-out set, setting J)

All runs use the 30 held-out problems (`Problem Sets Heldout/`: 20 Hard + 10 Harder; wordings PV1, PV2a, PV3b),
free naming, mapping-first, at most 5 rounds, T = 0.7, gold only after the run (`--defer-gold`).
Loop 1 is always setting J, run1 of each model, no reruns:

| Loop 1 folder (`Shape synthesis loop/Loop1_output_J/<model>/free/Hard/run1`) | Passed its own gate |
|---|---|
| maki-chat | yes |
| qwen3.8-27b | yes |
| qwen3.8-27b-short | **no** (failed at shacl_runtime): no own-J cells, counted as a Loop 1 failure |
| qwen3.8-27b-thinking | yes |

Source: `origin/feature/loop1-action-plan`, `Shape synthesis loop/results_best_methods/Hard_free/J_owl2shacl_clauses/<model>/run1/`.
The `mapping.json` in these folders is the Loop 1 model's own; mapping-first ignores it (call B writes the mapping).
`run_loop2_self.sh` refuses a folder that did not pass its own gate (exit code 2).

## Order (4 answering models; each cell = 30 problems x 3 wordings = 90 cases)

1. **Start now, all in parallel (13 cells):** A, C and C+R with each model's own J (maki-chat, 27b, thinking),
   and the Gold SHACL upper bound for all 4 models.
2. **After step 1 (3 cells):** each of maki-chat, 27b and thinking: its best of A / C / C+R + verbalizer.
3. **After step 2 (3 cells):** thinking's J; maki-chat, 27b and 27b-short answer with their best pipeline
   (27b-short: the best pipeline of the other small models).

19 cells = 1,710 cases; about 3,100 call B requests (at most 8,550).

## Commands (repo root, Git Bash, `MAKI_API_KEY` exported)

```bash
J="Shape synthesis loop/Loop1_output_J"
export NAMING=free DATASET=heldout WORDINGS="pv1 pv2a pv3b" MAPPING_MODEL=qwen3.5-122b

# 1a. Each model's own J: A, C and C+R (step 1; one terminal per model)
for m in maki-chat qwen3.8-27b qwen3.8-27b-thinking; do
  LOOP1_BUNDLE="$J/$m/free/Hard/run1" VARIANTS="A C CR" bash run_loop2_self.sh $m
done

# 1b. Upper bound (step 1): gold ontology in the prompt, gold SHACL checks every answer (--prompt-ontology gold is required)
for m in maki-chat qwen3.8-27b qwen3.8-27b-short qwen3.8-27b-thinking; do
  for v in pv1 pv2a pv3b; do
    python -m loop_pipeline.answer_loop.gold_shacl_loop --prompt-ontology gold --difficulty Hard --all-cases \
        --dataset heldout --variant $v --model $m --max-rounds 5 --output-dir loop_pipeline/results_bundle/gold/$m
  done
done

# 2. Each model's best variant of step 1 (here C) + verbalizer: thinking rewrites the raw SHACL report
for m in maki-chat qwen3.8-27b qwen3.8-27b-thinking; do
  LOOP1_BUNDLE="$J/$m/free/Hard/run1" VARIANTS="C" VERBALIZER_MODEL=qwen3.8-27b-thinking bash run_loop2_self.sh $m
done

# 3. thinking's J, the other models answer with their best pipeline (add VERBALIZER_MODEL=... if step 2 won)
for m in maki-chat qwen3.8-27b qwen3.8-27b-short; do
  LOOP1_BUNDLE="$J/qwen3.8-27b-thinking/free/Hard/run1" VARIANTS="C" bash run_loop2_self.sh $m
done
```

Output: `loop_pipeline/results_bundle/<Loop 1 model>_run1/<answering model>[_verbalizer]/`. The script checks that the
folder passed its own gate and has free naming, and logs the folder it used in `logs/self_free_<model>/steps.log`.

## How C+R and the verbalizer work

- **C+R.** In any reply the answering model may add a `### SHACL REVISION REQUEST` (at most 2 per problem). The Loop 1 model of
  the folder (call A') then keeps the files or sends revised ones. The J folders have no `Tests.md`, so with its first
  revision the author also writes a valid and an invalid example per rule; the revised files must pass the
  self-test gate on these examples. The revised SHACL is edited as text (no new owl2shacl run).
- **Verbalizer** (Ozlem's method, from Loop 1): after every failed round the raw SHACL report goes to a second LLM
  (thinking), which rewrites it as 3-6 plain English repair instructions. maki-chat gets these instructions plus the
  unchanged answer-format footer. Each call is logged in `<case>/stats_verbalizer.jsonl` (report, plain text, tokens).

## Baseline

No separate run: the first reply of every A case is the answer without any loop; it is scored as the baseline.
