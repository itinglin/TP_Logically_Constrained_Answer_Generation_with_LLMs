# Session Scripts

Run all scripts from the **"Shape synthesis loop"** directory:
```
cd "C:\Users\I775013\TP_Logically_Constrained_Answer_Generation_with_LLMs\Shape synthesis loop"
session_scripts\00_pilot.bat
```

## Experiment plan

| Script | Phase | Contents | Est. time |
|--------|-------|----------|-----------|
| `00_pilot.bat` | Pilot | 1 rep × 4 models × 3 diff × NL only | ~25 min |
| `01_baseline_session_A.bat` | Baseline | reps 1–3 × (NL + ctrl) | ~30 min |
| `02_baseline_session_B.bat` | Baseline | reps 4–6 × (NL + ctrl) | ~30 min |
| `03_baseline_session_C.bat` | Baseline | reps 7–10 × (NL + ctrl) | ~40 min |
| `04_histfull_session_A.bat` | History=full | reps 1–3 × (NL + ctrl) | ~35 min |
| `05_histfull_session_B.bat` | History=full | reps 4–6 × (NL + ctrl) | ~35 min |
| `06_histfull_session_C.bat` | History=full | reps 7–10 × (NL + ctrl) | ~45 min |
| `07_crossreph_session_1.bat` | Cross-model rephraser | maki→3 others; short→maki | ~35 min |
| `08_crossreph_session_2.bat` | Cross-model rephraser | short→2 others; thinking→maki,short | ~35 min |
| `09_crossreph_session_3.bat` | Cross-model rephraser | thinking→base; base→3 others | ~35 min |

## What each experiment tracks (new fields since pilot)

Per round in `stats.jsonl`:
- `nl_tokens` — tokens used by the NL rephraser call
- `nl_seconds` — wall time for the rephraser call
- `nl_fallback` — true if rephraser threw an exception and raw feedback was used
- `nl_rephraser_model` — model name used for rephrasing (null if control)

Per experiment in `experiment.json`:
- `nl_feedback` — true/false
- `rephraser_model` — model name (null = same as main model)

Per experiment in return value / summary:
- `total_llm_tokens` — sum of all round LLM tokens
- `total_nl_tokens` — sum of all round NL rephraser tokens
- `total_llm_seconds` — total LLM time
- `total_nl_seconds` — total NL rephraser time
- `nl_fallback_rounds` — list of rounds where fallback was used
- `stage_sequence` — list of gate stages that failed per round

## Config used

All scripts use `configs/full_experiment.toml`:
- Gate level: 1 (fast feedback loop)
- audit-level3: true (scores final shapes with full battery)
- max_rounds: 8
- history: last (overridden to `full` in histfull scripts)
- 4 models: maki-chat, qwen3.8-27b-short, qwen3.8-27b-thinking, qwen3.8-27b

## Order

1. Run pilot first — verify new fields appear in stats.jsonl
2. Run baseline A/B/C (can be in separate sittings)
3. Run histfull A/B/C (can be in separate sittings)
4. Run crossreph 1/2/3 (can be in separate sittings)
