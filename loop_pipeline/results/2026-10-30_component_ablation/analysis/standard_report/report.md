# Component Ablation Study

Commit: `db151fd343db4e5315e5f6e93a20306d3ad0d37d`; dataset: `component_ablation_v1`.

SSR/FRR use all planned solvable cases; UDR uses all planned unsolvable cases.
Final means the last answer, including S1; no best-of-rounds selection.
UDR-R: **pending**. No validated infeasibility taxonomy or reason scorer is available.
Sampling: **independent**. Seed submission does not guarantee that the server honors it.
Error/missing trajectories: **17**. They remain in the denominators.

| Model | Variant | Complete/planned | SSR | FRR | UDR | UDR-R |
|---|---|---:|---:|---:|---:|---|
| gemma4-26b-thinking | B1 | 89/90 | 0.422 | 0.000 | 1.000 | pending |
| gemma4-26b-thinking | B1.5 | 87/90 | 0.444 | 0.000 | 0.978 | pending |
| gemma4-26b-thinking | B2 | 86/90 | 0.933 | 0.000 | 0.978 | pending |
| gemma4-26b-thinking | Ours | 88/90 | 0.844 | 0.000 | 1.000 | pending |
| gemma4-26b-thinking | S1 | 85/90 | 0.556 | 0.000 | 0.978 | pending |
| llama-3.3-70b | B1 | 90/90 | 0.200 | 0.000 | 0.089 | pending |
| llama-3.3-70b | B1.5 | 90/90 | 0.356 | 0.133 | 0.422 | pending |
| llama-3.3-70b | B2 | 90/90 | 0.644 | 0.022 | 0.222 | pending |
| llama-3.3-70b | Ours | 90/90 | 0.667 | 0.000 | 0.089 | pending |
| llama-3.3-70b | S1 | 88/90 | 0.200 | 0.067 | 0.089 | pending |
| qwen3.6-36b | B1 | 90/90 | 0.178 | 0.022 | 0.044 | pending |
| qwen3.6-36b | B1.5 | 90/90 | 0.467 | 0.156 | 0.378 | pending |
| qwen3.6-36b | B2 | 90/90 | 0.444 | 0.111 | 0.289 | pending |
| qwen3.6-36b | Ours | 90/90 | 0.378 | 0.111 | 0.400 | pending |
| qwen3.6-36b | S1 | 90/90 | 0.289 | 0.133 | 0.111 | pending |
| qwen3.8-27b-thinking | B1 | 90/90 | 0.978 | 0.000 | 0.956 | pending |
| qwen3.8-27b-thinking | B1.5 | 90/90 | 1.000 | 0.000 | 0.978 | pending |
| qwen3.8-27b-thinking | B2 | 90/90 | 1.000 | 0.000 | 1.000 | pending |
| qwen3.8-27b-thinking | Ours | 90/90 | 1.000 | 0.000 | 1.000 | pending |
| qwen3.8-27b-thinking | S1 | 90/90 | 0.489 | 0.000 | 1.000 | pending |
| qwen3.8-flash-next | B1 | 90/90 | 0.644 | 0.000 | 0.933 | pending |
| qwen3.8-flash-next | B1.5 | 90/90 | 0.800 | 0.022 | 0.933 | pending |
| qwen3.8-flash-next | B2 | 90/90 | 0.689 | 0.000 | 0.911 | pending |
| qwen3.8-flash-next | Ours | 90/90 | 0.667 | 0.000 | 0.933 | pending |
| qwen3.8-flash-next | S1 | 90/90 | 0.533 | 0.000 | 0.933 | pending |

Per-repetition metrics, tokens, latency and stopping counts: `metrics.csv` / `metrics.json`.
Round outcomes and full violations remain in each source trajectory's `stats.jsonl`.
