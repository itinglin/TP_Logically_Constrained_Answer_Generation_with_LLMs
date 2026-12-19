# Logically Constrained Answer Generation with LLMs

An LLM assigns books to library shelves under a set of rules and answers in Turtle (RDF). The answers are
checked with an OWL ontology and SHACL shapes, and the violations are fed back to the model.

| Sprint | Question | Start here |
|---|---|---|
| **Sprint 1** | Does SHACL feedback (gold shapes) make LLMs more reliable? | [sprint1/README.md](sprint1/README.md) |
| **Sprint 2** (current) | Can LLM-written ontology + SHACL (Loop 1) check another LLM's answers (Loop 2), with gold only for scoring? | [sprint2/README.md](sprint2/README.md) |

Each sprint README has the flow, the conclusions and links to the experiment results.

New held-out evaluation: [independent mapping-first results](evaluation/results/heldout_mapping_first_2026-12-14/REPORT.md)
and [offline scoring commands](evaluation/MAPPING_FIRST.md).
Loop 1 SHACL generation, the two strongest methods (J and D): [how to run them and their results](sprint2/LOOP1_METHODS.md).

Evaluation page (GitHub Pages): https://itinglin.github.io/TP_Logically_Constrained_Answer_Generation_with_LLMs/ ,
source in [docs/](docs/README.md); it redeploys automatically when a change to `docs/` is merged into `main`.

## Code map

```
Problem_instance_generator/   generator, exact solver, problem-set validation              (Sprint 1)
Problem Sets/                 20 Hard problems in six wordings = dev set                    (Sprint 2)
Problem Sets Heldout/         30 held-out problems in PV1, PV2a, PV3b                       (Sprint 2)
loop_pipeline/                Sprint 1 loop (run_batch.py, loop_checker.py, gold shacl.ttl) and results
  answer_loop/                Loop 2 (call B): variants A, C, C+R, mapping-first            (Sprint 2)
  results_*/                  Loop 2 results                                                (Sprint 2)
Shape synthesis loop/         Loop 1 (call A): LLM writes ontology + SHACL; gates: syntax,  (Sprint 2)
                              self-test, gold verifier levels 1-3; methods D, J (owl2shacl), ...
evaluation/                   Call C mapping and gold scoring of saved answers              (Sprint 2)
analysis/                     Loop 2 summary tables                                         (Sprint 2)
run_pipeline.py, run_loop2_*.sh, loop1_decision.py, rescore_loop2.py, summarize_loop2_*.py  (Sprint 2)
run_action_plan.sh, compare_methods.py   Loop 1 method comparison (sprint2/LOOP1_METHODS.md)       (Sprint 2)
sprint1/, sprint2/            reports, notes and the index of results per sprint
tests/                        pytest suite, no API key needed
```

## Setup

Python 3.11 or newer. The models run on the MAKI server (OpenAI-compatible API).

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export MAKI_API_KEY=...                                # PowerShell: $env:MAKI_API_KEY = "..."
python -m pytest -q                                    # all tests, offline
```

Run every command from the repository root. The shell scripts need bash (Git Bash on Windows).
