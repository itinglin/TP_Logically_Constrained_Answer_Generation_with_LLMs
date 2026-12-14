# Reproduce: held-out step 1 on all 50 problems

Same protocol as [heldout_mapping_first_2026-12-14_with_thinking](../heldout_mapping_first_2026-12-14_with_thinking/REPRODUCE.md),
extended with the other 20 problems of the held-out pool draw:

- ho_031-ho_050 (6 Hard + 14 Harder) were added by `generate_heldout_set.py --add-rest-of-pool`
  (ho_001-ho_030 unchanged) and run with every step 1 setting: own J A / C / C+R for maki-chat, qwen3.8-27b and
  qwen3.8-27b-thinking (each with its own Loop 1 J bundle, run1), and Gold SHACL in the loop for all four models.
  Same settings as the first 30: prompt v3 mapping-first, at most 5 rounds, `--defer-gold`. 780 new case-runs.
- 50 problems (26 Hard + 24 Harder) x PV1 / PV2a / PV3b = 150 cases per cell; 1,950 case-runs in total.

The data are pinned to `f45bbb2a`. No API key and no LLM calls are needed.

From the repository root (Windows: set `PYTHONUTF8=1` first):

```bash
python -m evaluation.evaluation_pipeline --source-ref f45bbb2a --results loop_pipeline/results_bundle \
  --reuse-equivalent-ontology-mappings --output /tmp/heldout-connected
python -m evaluation.analyze_saved_evaluation --connected /tmp/heldout-connected --output /tmp/heldout-analysis
python -m evaluation.heldout_step1_tables --connected /tmp/heldout-connected --output STEP1_ANALYSIS.md --max-case 50
python -m evaluation.heldout_step1_tables --connected /tmp/heldout-connected --output STEP1_ANALYSIS_ho031-050.md \
  --min-case 31 --max-case 50
```

Rescoring changes nothing for ho_001-ho_030: `heldout_step1_tables --max-case 30` on this run gives the same tables as
[the 30-problem analysis](../heldout_mapping_first_2026-12-14_with_thinking/STEP1_ANALYSIS.md).
[STEP1_ANALYSIS.md](STEP1_ANALYSIS.md) covers all 50 problems, [STEP1_ANALYSIS_ho031-050.md](STEP1_ANALYSIS_ho031-050.md)
the new 20 alone. `connected_run.json` is the evaluation run record; the replay's `answers/` folder (raw RDF, trusted
graphs) is not copied, so `artifact_path` refers to that replay.
