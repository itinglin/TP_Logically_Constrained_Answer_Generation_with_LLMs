# Loop 2 run plan for the team (held-out set, setting J)

All runs use the 40 held-out problems (`Problem Sets Heldout/`: 30 Hard + 10 Harder; wordings PV1, PV2a, PV3b),
free naming, mapping-first, at most 5 rounds, T = 0.7, gold only after the run (`--defer-gold`).
Loop 1 is always setting J, run1 of each model, no reruns:

| Loop 1 folder | Model | Passed its own gate |
|---|---|---|
| `Shape synthesis loop/Loop1_output_J/maki-chat/free/Hard/run1` | maki-chat | yes |
| `Shape synthesis loop/Loop1_output_J/qwen3.8-27b-thinking/free/Hard/run1` | qwen3.8-27b-thinking | yes |

Source: `origin/feature/loop1-action-plan`, `Shape synthesis loop/results_best_methods/Hard_free/J_owl2shacl_clauses/<model>/run1/`.
The `mapping.json` in these folders is the Loop 1 model's own; mapping-first ignores it (call B writes the mapping).

## Order

1. maki's own J (Loop 1 and Loop 2 = maki-chat): A, C, C+R
2. Upper bound: gold SHACL in the loop
3. Best of A / C / C+R + verbalizer
4. thinking's J, maki-chat answers: the best pipeline

## Commands (repo root, Git Bash, `MAKI_API_KEY` exported)

```bash
J_MAKI="Shape synthesis loop/Loop1_output_J/maki-chat/free/Hard/run1"
J_THINK="Shape synthesis loop/Loop1_output_J/qwen3.8-27b-thinking/free/Hard/run1"
export NAMING=free DATASET=heldout WORDINGS="pv1 pv2a pv3b" MAPPING_MODEL=qwen3.5-122b

# 1. maki's own J: A and C (C+R: see "Not ready yet")
LOOP1_BUNDLE="$J_MAKI" VARIANTS="A C" bash run_loop2_self.sh maki-chat

# 2. Upper bound: gold ontology in the prompt, gold SHACL checks every answer (--prompt-ontology gold is required)
for v in pv1 pv2a pv3b; do
  python -m loop_pipeline.answer_loop.gold_shacl_loop --prompt-ontology gold --difficulty Hard --all-cases --dataset heldout \
      --variant $v --model maki-chat --max-rounds 5 --output-dir loop_pipeline/results_bundle/gold/maki-chat
done

# 4. thinking's J, maki-chat answers (replace "A C" by the best variant of step 1)
LOOP1_BUNDLE="$J_THINK" VARIANTS="A C" bash run_loop2_self.sh maki-chat
```

Output: `loop_pipeline/results_bundle/<Loop 1 model>_run1/maki-chat/`. The script checks that the folder passed
its own gate and has free naming, and logs the folder it used in `logs/self_free_maki-chat/steps.log`.

## Not ready yet

- **C+R on J.** A revision must regenerate the SHACL with owl2shacl, and C+R needs the Loop 1 model's own
  examples. Neither is in main: the J folders have no `Tests.md` (the round examples are on the VPS) and the
  owl2shacl revision code is only on `loop1-owl2shacl` / `feature/loop1-action-plan`. The runner stops with an error.
- **Verbalizer.** Means a second LLM (thinking) rewrites the raw SHACL report into plain language before it goes back
  to maki-chat. Loop 2 has no such mode yet (`verbalizer.py` only has rule-based modes).

## Baseline

No separate run: the first reply of every A case is the answer without any loop; it is scored as the baseline.
