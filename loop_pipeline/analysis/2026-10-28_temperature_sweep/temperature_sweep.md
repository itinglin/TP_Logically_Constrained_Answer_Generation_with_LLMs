# Temperature in the Logic-Constrained Pipeline: Key Parameter or Fine-Tuning Knob?

**Questions.** The logic-constrained answer-generation pipeline can run each model at any sampling temperature, so the parameter has to be justified rather than tuned. This report asks two questions, in this order: **(Q1, primary) is temperature a key parameter here** — does it reorder the models, how large is its effect next to the capability gap between models, where does it enter (first answer or feedback loop), and which gaps survive resampling? **(Q2, secondary) if one sampling temperature has to be fixed, which value is the defensible default?**

The evaluation framework, metric definitions and the decision rule are inherited from `loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/model_comparison.md`. What is new is the treatment: the eight-model baseline held temperature at 0.7 and varied the model; here we hold the model fixed and vary temperature over 0.0, 0.3, 0.5, 0.7, 1.0. Four of those five temperatures are new runs (0.0, 0.3, 0.5, 1.0); the fifth, **T=0.7, is not new** — the 2026-10-25 baseline batch already ran these same four models at 0.7 on the same ten cases with the same feedback configuration, so it enters the sweep as an existing data point (marked † in every table) instead of being re-run. The four remaining models of the eight-model set are being measured separately and are not part of this sweep; the script is model-agnostic and the same report can be regenerated when their runs land.

**Short answer — Q1: is temperature a key parameter?**

- **No, not for ranking or for final accuracy.** The ordering of the four models is identical at every temperature (qwen3.8-27b-thinking > qwen3.8-27b > qwen3.8-flash-next > qwen3.6-36b), and for every model the whole five-temperature range is smaller than its distance to the strongest model, so temperature never crosses a capability tier.
- **It acts on the first answer, and the loop absorbs most of that.** qwen3.6-36b: 3.3 → 4.3 cases, qwen3.8-flash-next: 3 → 1 cases, qwen3.8-27b: 0 → 1 cases, qwen3.8-27b-thinking: 2 → 0 cases (first-round span → final span). Two models lose most of the effect once feedback is allowed; the weak model is the exception.
- **It is the weak model's only knob.** qwen3.6-36b is the one configuration family where temperature changes the final score beyond the noise floor (spread 4.3 cases).
- **The benchmark cannot resolve it either.** With ten cases a paired bootstrap resolves only gaps of roughly four cases or more: 1 of 9 non-zero temperature gaps survive resampling, and so do only 2 of 15 adjacent model gaps. Temperature effects below that resolution are invisible here — which is the practical answer to Q1 at this sample size.

**Short answer — Q2: which temperature to fix per model** (second order — only the weak model really needs a value):

- **qwen3.6-36b → T=0.5** — BTSR@K 0.452 (4/7 solvable solved, 1/3 unsolvable identified); range 0.143–0.452 over the five temperatures (4.3 cases, lowest at T=0.0); the runner-up T=0.7 (0.381) is only 1 case behind, inside the ≈1-case noise floor. Confidence: **low**.
- **qwen3.8-flash-next → T=0.0** — BTSR@K 0.690 (5/7 solvable solved, 2/3 unsolvable identified); range 0.619–0.690 over the five temperatures (1 case, lowest at T=0.3); it ties with T=0.5, T=0.7, T=1.0 at the same score, so the ranking is not resolved by this data; 77% of its rounds are cut off at the completion cap at every temperature. Confidence: **none**.
- **qwen3.8-27b → T=1.0** — BTSR@K 0.857 (5/7 solvable solved, 3/3 unsolvable identified); range 0.786–0.857 over the five temperatures (1 case, lowest at T=0.0); the runner-up T=0.0 (0.786) is only 1 case behind, inside the ≈1-case noise floor; it costs 88% more tokens per problem than T=0.5. Confidence: **low**.
- **qwen3.8-27b-thinking → T=0.3** — BTSR@K 1.000 (7/7 solvable solved, 3/3 unsolvable identified); identical at every temperature, so this is a cost/reliability choice, not an accuracy one. Confidence: **none**.
- **One temperature for all four → T=0.5** — highest mean BTSR@K (0.732) and highest worst-model BTSR@K (0.452), at the lowest mean token cost (11.9k per problem).

The analysis behind the Q1 bullets is §3; per-model evidence, per-case outcomes, cost and reliability are §4–§9.

---

## 1. Objective and experimental design

- **Models (4).** qwen3.6-36b, qwen3.8-flash-next, qwen3.8-27b, qwen3.8-27b-thinking.
- **Temperatures (5).** T=0.0, T=0.3, T=0.5, T=0.7, T=1.0 → 20 (model, temperature) configs, 200 problem runs, 458 LLM rounds.
- **Two batches, five temperatures.** T=0.0/0.3/0.5/1.0 come from this sweep (16 fresh experiment directories, 2026-10-28). T=0.7 comes from the existing 2026-10-25 baseline batch, which had already run the same four models at 0.7 on the same ten cases with the same feedback configuration — it is reused rather than re-run, and every table marks those rows †. Both batches use max_rounds 5, no precheck and the detailed feedback mode; the only design difference is which models were in the batch.
- **Benchmark.** 10 logic-constrained cases: 7 solvable and 3 unsolvable (easy 2 solvable / 1 unsolvable, medium 2 solvable / 1 unsolvable, hard 3 solvable / 1 unsolvable). The case set and expected answers are identical in every run.
- **Pipeline.** Detailed feedback for up to 5 rounds; a case stops as soon as one round conforms to the logical rules (or, for unsolvable cases, is recognised as unsolvable). No precheck, single trajectory per (model, temperature, case).
- **Intervention.** Temperature only. `loop_pipeline/configs/temp_0.0.toml`, `temp_0.3.toml`, `temp_0.5.toml` and `temp_1.0.toml` are otherwise identical: same endpoint, same decoding, same prompt, same feedback mode. The reused T=0.7 batch used the same endpoint and prompt; its config file no longer exists in the checkout, so it is treated as recorded metadata.
- **Runs.** Every directory records its own settings in `experiment.json` (temperature, max_rounds, feedback mode, model list) and its per-round behaviour in `stats.jsonl`. All twenty rows below are recomputed from `stats.jsonl`, never copied by hand, and each is cross-checked against the `solved x/7` and `UNSOLVABLE correct y/3` columns of that run's own `summary.md`.

One solvable case is worth 0.071 BTSR and one unsolvable case 0.167 BTSR, so all gaps below are also reported in case units: this is the granularity at which a temperature effect has to show up before it can be believed.

## 2. Evaluation framework

### 2.1 Metric families (inherited unchanged)

Balanced task success (BTSR) is the primary measure because the benchmark is deliberately unbalanced (7 solvable vs 3 unsolvable cases): a model that answers every case 'UNSOLVABLE' would score high on a naive accuracy metric while solving nothing. 

```
Pass@1        = (cases whose round-1 answer is correct) / 10
Pass@K        = (cases solved or correctly identified within K rounds) / 10
BTSR@1        = 0.5 * (solved_in_round_1 / 7 + identified_in_round_1 / 3)
BTSR@K        = 0.5 * (solved_final      / 7 + identified_final      / 3)
ΔAccuracy     = (Pass@K - Pass@1) / N        # gain attributable to the feedback loop
ΔBTSR         = BTSR@K - BTSR@1
recovery rate = cases that fail round 1 but end correct / N
```

The other families are kept as in the baseline report: efficiency (tokens per problem, LLM seconds per problem and per round, average rounds), feedback effectiveness (ΔBTSR, recovery rate, violations fixed), and reliability (false UNSOLVABLE answers on solvable cases, syntax validity, persisting and newly introduced rule violations, output truncation). A config's letter class follows the baseline definition — **A** = BTSR@K ≥ 0.75 and not Pareto-dominated on (BTSR@K, tokens), **B** = ≥ 0.75 but dominated, **C** = 0.50–0.75, **D** = < 0.50 — evaluated across the 20 configs of this comparison.

### 2.2 What a temperature effect would have to look like

Temperature can only be treated as a real lever if it moves BTSR@K by more than the spread produced by rerunning the same configuration. The four new sweep temperatures were run once each, so the noise floor is borrowed from the only fixed-temperature replicate in the project: temperature 0.7 was run twice, in the 2026-10-25 and 2026-10-26 baseline batches, on the same cases and with the same settings. The second of those runs is used *only* to size the noise; the first is the T=0.7 data point of the sweep.

### 2.3 Noise floor: the duplicate T=0.7 runs

| Model | BTSR@K (2026-10-25) | BTSR@K (2026-10-26) | Difference | Difference (case units) |
|---|---|---|---|---|
| qwen3.6-36b | 0.381 | 0.286 | 0.095 | 1.3 |
| qwen3.8-flash-next | 0.690 | 0.619 | 0.071 | 1.0 |
| qwen3.8-27b | 0.786 | 0.714 | 0.071 | 1.0 |
| qwen3.8-27b-thinking | 1.000 | 1.000 | 0.000 | 0.0 |

The two T=0.7 batches differ by 0–1.3 solvable cases. **Practical noise floor: ≈1 case ≈ 0.07 BTSR.** A temperature gap of one case is therefore a tie; only gaps of two cases or more are treated as real. This floor is what a single unreplicated run can deliver, and it is also why the report separates *the shape of a curve* (which is reproducible) from *a ranking between two adjacent temperatures* (which often is not).

### 2.4 Temperature-selection rule and confidence labels

The rule is fixed before looking at the results, so the recommendation cannot be tuned per model:

1. **Maximise BTSR@K.** If one temperature is strictly best, it wins.
2. **Tie → fewer false UNSOLVABLE answers,** because giving up on a solvable case wastes a problem that a different sample might have solved.
3. **Still tied → higher BTSR@1,** because a config that is already correct on the first attempt needs fewer feedback rounds and is therefore cheaper and less exposed to feedback drift.
4. **Still tied → lower temperature,** because it is cheaper and its outputs are more deterministic and therefore easier to reproduce.

Three derived labels are used below. *Sensitivity*: BTSR@K range across temperatures — `temperature-insensitive` (0), `weak` (< 2 cases), `sensitive` (≥ 2 cases). *Confidence* in the recommendation: `high` (winner ≥ 2 cases ahead of the runner-up), `low` (< 2 cases), `none` (every temperature tied) or `n/a` (single temperature).

Two cautions about reading the rule. It answers **Q2 only** — *if* a value must be fixed, which one; whether temperature is a parameter worth fixing at all is decided independently in §3 by ranking invariance, effect size, the round-1/round-K split and the resampling check. And a `low` or `none` confidence is a finding, not a failure: it says the benchmark cannot separate those temperatures, so the recommendation degrades to 'fix the cheapest point of the plateau'.

## 3. Is temperature a key parameter?

Four tests decide whether temperature belongs in the parameter table at all: does it reorder the models, how large is its effect next to the capability gap between models, does the effect survive the feedback loop, and which gaps survive resampling of the ten cases. All four are computed from the same twenty configs whose full table is in §3.5.

### 3.1 Does temperature reorder the models?

| Model | Rank | T=0.0 | T=0.3 | T=0.5 | T=0.7† | T=1.0 | Own span (cases) |
|---|---|---|---|---|---|---|---|
| qwen3.8-27b-thinking | 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0 |
| qwen3.8-27b | 2 | 0.786 | 0.786 | 0.786 | 0.786 | 0.857 | 1 |
| qwen3.8-flash-next | 3 | 0.690 | 0.619 | 0.690 | 0.690 | 0.690 | 1 |
| qwen3.6-36b | 4 | 0.143 | 0.214 | 0.452 | 0.381 | 0.286 | 4.3 |

The model ordering is **identical at every temperature**: qwen3.8-27b-thinking > qwen3.8-27b > qwen3.8-flash-next > qwen3.6-36b. Temperature moves the score inside a row but never across rows. Two consequences: temperature cannot be used to rank models, and a model choice cannot be traded for a temperature setting.

### 3.2 How large is the temperature effect next to the capability gap?

| Model | Best T | BTSR@K there | Distance to the strongest model (cases) | Own temperature span (cases) | Distance ÷ span |
|---|---|---|---|---|---|
| qwen3.6-36b | 0.5 | 0.452 | 7.7 | 4.3 | 1.8× |
| qwen3.8-flash-next | 0.0 | 0.690 | 4.3 | 1 | 4.3× |
| qwen3.8-27b | 1.0 | 0.857 | 2 | 1 | 2.0× |
| qwen3.8-27b-thinking | 0.3 | 1.000 | 0 | 0 | — |

The capability gap beats the temperature span for every model that moves at all: the ratio runs from 1.8× (`qwen3.6-36b`) to 4.3× (`qwen3.8-flash-next`). Even for `qwen3.6-36b` — the most temperature-sensitive model here — the entire five-temperature range (4.3 cases) is narrower than its distance to the strongest model (7.7 cases). A hyper-parameter that cannot move a model across one capability tier is a second-order parameter for model comparison, however visible it is inside a single row.

### 3.3 Where does temperature act: first answer or feedback loop?

| Model | BTSR@1 span (cases) | BTSR@K span (cases) | ΔBTSR over the sweep | Reading |
|---|---|---|---|---|
| qwen3.6-36b | 3.3 | 4.3 | +0.071 → +0.214 | the loop amplifies it — repair itself is temperature-dependent |
| qwen3.8-flash-next | 3 | 1 | +0.000 → +0.286 | the loop absorbs the sampling difference |
| qwen3.8-27b | 0 | 1 | +0.333 → +0.405 | first answer is temperature-flat; the final gap is repair quality (ΔBTSR +0.333 → +0.405) |
| qwen3.8-27b-thinking | 2 | 0 | +0.000 → +0.143 | the loop absorbs the sampling difference |

For `qwen3.8-flash-next` and `qwen3.8-27b-thinking` the five-round loop shrinks the span that temperature opens on the first attempt: a sample that would have been wrong once is repaired by the symbolic feedback. `qwen3.8-27b` is already flat in round 1, so its whole final difference is produced by the repair gain. `qwen3.6-36b` moves the other way: the final span is wider than the first-round span, because what temperature changes there is the model's ability to repair at all — violations actually fixed over the sweep (Σfixed) go from 28 to 59 across the five temperatures.

![Round-1 span versus final span](figures/round1_vs_final.png)

### 3.4 Which gaps survive resampling of the ten cases?

Ten cases is a small sample, so every gap below is re-estimated by a paired bootstrap over the ten cases (2 000 resamples, same resampled case list scored under both configs, seed 20261029). A gap is called *resolved* when the 95% interval excludes zero. Gaps that are exactly zero are not listed.

| Model | Temperature gap | Δ BTSR@K | 95% interval | Resolved at 95% |
|---|---|---|---|---|
| qwen3.6-36b | T=0.5 vs T=0.0 | +0.310 | [+0.071, +0.714] | **yes** |
| qwen3.6-36b | T=0.5 vs T=0.3 | +0.238 | [-0.071, +0.667] | no |
| qwen3.6-36b | T=0.5 vs T=1.0 | +0.167 | [-0.214, +0.643] | no |
| qwen3.6-36b | T=0.5 vs T=0.7 | +0.071 | [-0.143, +0.286] | no |
| qwen3.8-27b | T=1.0 vs T=0.0 | +0.071 | [-0.143, +0.286] | no |
| qwen3.8-27b | T=1.0 vs T=0.3 | +0.071 | [-0.143, +0.286] | no |
| qwen3.8-27b | T=1.0 vs T=0.5 | +0.071 | [-0.143, +0.286] | no |
| qwen3.8-27b | T=1.0 vs T=0.7 | +0.071 | [+0.000, +0.214] | no |
| qwen3.8-flash-next | T=0.0 vs T=0.3 | +0.071 | [+0.000, +0.214] | no |

**1 of 9** non-zero temperature gaps resolve, and **2 of 15** adjacent model gaps at the same temperature do too. The number to keep is the resolution threshold, not the score: with ten cases only differences of roughly four cases (0.29 BTSR) and above come out of the resampling with an interval that excludes zero. Every temperature gap inside a model except the single largest one is below that threshold, and so are the separations among the three 3.8 models. Reading the tables: *unresolved* here means *this benchmark cannot see it*, not *it is zero* — the honest statement is that the sweep has the resolution to detect the weakest model's collapse, not to order temperatures or to separate neighbouring models.

| Temperature | Model gap (adjacent in the ranking) | Δ BTSR@K | 95% interval | Resolved at 95% |
|---|---|---|---|---|
| 0.0 | qwen3.8-27b-thinking > qwen3.8-27b | +0.214 | [+0.000, +0.429] | no |
| 0.0 | qwen3.8-27b > qwen3.8-flash-next | +0.095 | [-0.357, +0.571] | no |
| 0.0 | qwen3.8-flash-next > qwen3.6-36b | +0.548 | [+0.095, +1.024] | **yes** |
| 0.3 | qwen3.8-27b-thinking > qwen3.8-27b | +0.214 | [+0.000, +0.429] | no |
| 0.3 | qwen3.8-27b > qwen3.8-flash-next | +0.167 | [-0.286, +0.643] | no |
| 0.3 | qwen3.8-flash-next > qwen3.6-36b | +0.405 | [-0.071, +0.929] | no |
| 0.5 | qwen3.8-27b-thinking > qwen3.8-27b | +0.214 | [+0.071, +0.429] | **yes** |
| 0.5 | qwen3.8-27b > qwen3.8-flash-next | +0.095 | [-0.333, +0.571] | no |
| 0.5 | qwen3.8-flash-next > qwen3.6-36b | +0.238 | [-0.119, +0.643] | no |
| 0.7† | qwen3.8-27b-thinking > qwen3.8-27b | +0.214 | [+0.000, +0.429] | no |
| 0.7† | qwen3.8-27b > qwen3.8-flash-next | +0.095 | [-0.214, +0.500] | no |
| 0.7† | qwen3.8-flash-next > qwen3.6-36b | +0.310 | [-0.071, +0.714] | no |
| 1.0 | qwen3.8-27b-thinking > qwen3.8-27b | +0.143 | [+0.000, +0.357] | no |
| 1.0 | qwen3.8-27b > qwen3.8-flash-next | +0.167 | [-0.143, +0.571] | no |
| 1.0 | qwen3.8-flash-next > qwen3.6-36b | +0.405 | [+0.000, +0.833] | no |

### 3.5 Reference: the full 20-config table

*Sorting: model, then temperature. † marks the T=0.7 row, which comes from the 2026-10-25 baseline batch rather than this sweep. Class is the baseline A/B/C/D label recomputed for these 20 configs.*

| Model | T | Pass@1 | Pass@K | ΔAcc | Solvable solved | Unsolv. identified | BTSR@1 | BTSR@K | ΔBTSR | Avg rounds | False UNSOLV | Tokens/prob | LLM s/prob | Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 0.0 | 1/10 | 2/10 | +0.100 | 2/7 | 0/3 | 0.071 | 0.143 | +0.071 | 4.3 | 0 | 19.5k | 14 | D |
| qwen3.6-36b | 0.3 | 2/10 | 3/10 | +0.100 | 3/7 | 0/3 | 0.143 | 0.214 | +0.071 | 3.9 | 0 | 17.1k | 15 | D |
| qwen3.6-36b | 0.5 | 2/10 | 5/10 | +0.300 | 4/7 | 1/3 | 0.238 | 0.452 | +0.214 | 3.3 | 0 | 16.5k | 17 | D |
| qwen3.6-36b | 0.7† | 3/10 | 4/10 | +0.100 | 3/7 | 1/3 | 0.310 | 0.381 | +0.071 | 3.5 | 0 | 17.2k | 15 | D |
| qwen3.6-36b | 1.0 | 2/10 | 4/10 | +0.200 | 4/7 | 0/3 | 0.143 | 0.286 | +0.143 | 3.5 | 2 | 17.9k | 20 | D |
| qwen3.8-flash-next | 0.0 | 5/10 | 7/10 | +0.200 | 5/7 | 2/3 | 0.548 | 0.690 | +0.143 | 2.6 | 0 | 16.1k | 38 | C |
| qwen3.8-flash-next | 0.3 | 6/10 | 6/10 | +0.000 | 4/7 | 2/3 | 0.619 | 0.619 | +0.000 | 2.6 | 0 | 16.3k | 41 | C |
| qwen3.8-flash-next | 0.5 | 5/10 | 7/10 | +0.200 | 5/7 | 2/3 | 0.548 | 0.690 | +0.143 | 2.6 | 0 | 16.2k | 42 | C |
| qwen3.8-flash-next | 0.7† | 3/10 | 7/10 | +0.400 | 5/7 | 2/3 | 0.405 | 0.690 | +0.286 | 3.0 | 0 | 18.4k | 47 | C |
| qwen3.8-flash-next | 1.0 | 5/10 | 7/10 | +0.200 | 5/7 | 2/3 | 0.548 | 0.690 | +0.143 | 2.7 | 0 | 16.9k | 51 | C |
| qwen3.8-27b | 0.0 | 5/10 | 7/10 | +0.200 | 4/7 | 3/3 | 0.452 | 0.786 | +0.333 | 2.0 | 2 | 9.8k | 12 | B |
| qwen3.8-27b | 0.3 | 5/10 | 7/10 | +0.200 | 4/7 | 3/3 | 0.452 | 0.786 | +0.333 | 1.4 | 3 | 9.4k | 14 | B |
| qwen3.8-27b | 0.5 | 5/10 | 7/10 | +0.200 | 4/7 | 3/3 | 0.452 | 0.786 | +0.333 | 1.3 | 3 | 8.5k | 14 | B |
| qwen3.8-27b | 0.7† | 5/10 | 7/10 | +0.200 | 4/7 | 3/3 | 0.452 | 0.786 | +0.333 | 1.7 | 3 | 9.1k | 12 | B |
| qwen3.8-27b | 1.0 | 5/10 | 8/10 | +0.300 | 5/7 | 3/3 | 0.452 | 0.857 | +0.405 | 2.0 | 1 | 16.0k | 21 | B |
| qwen3.8-27b-thinking | 0.0 | 9/10 | 10/10 | +0.100 | 7/7 | 3/3 | 0.929 | 1.000 | +0.071 | 1.1 | 0 | 6.6k | 12 | B |
| qwen3.8-27b-thinking | 0.3 | 10/10 | 10/10 | +0.000 | 7/7 | 3/3 | 1.000 | 1.000 | +0.000 | 1.0 | 0 | 6.0k | 11 | B |
| qwen3.8-27b-thinking | 0.5 | 9/10 | 10/10 | +0.100 | 7/7 | 3/3 | 0.929 | 1.000 | +0.071 | 1.1 | 0 | 6.3k | 12 | B |
| qwen3.8-27b-thinking | 0.7† | 8/10 | 10/10 | +0.200 | 7/7 | 3/3 | 0.857 | 1.000 | +0.143 | 1.2 | 0 | 7.1k | 13 | B |
| qwen3.8-27b-thinking | 1.0 | 10/10 | 10/10 | +0.000 | 7/7 | 3/3 | 1.000 | 1.000 | +0.000 | 1.0 | 0 | 5.9k | 12 | A |

Read each block: the spread inside a model's block is the temperature effect quantified in §3.1–3.3, the gap between blocks is the capability effect the baseline report characterised. qwen3.6-36b moves by at least two cases across the five temperatures; qwen3.8-flash-next, qwen3.8-27b, qwen3.8-27b-thinking stay inside the noise floor, so for them temperature is a cost/reliability dial rather than an accuracy dial. The † rows are the independent check on the shape of each curve: they were produced by a different batch on a different day.

### 3.6 Success by difficulty

| Model | T | Easy | Medium | Hard | BTSR@K |
|---|---|---|---|---|---|
| qwen3.6-36b | 0.0 | 1/2 · 0/1 | 0/2 · 0/1 | 1/3 · 0/1 | 0.143 |
| qwen3.6-36b | 0.3 | 1/2 · 0/1 | 0/2 · 0/1 | 2/3 · 0/1 | 0.214 |
| qwen3.6-36b | 0.5 | 1/2 · 0/1 | 1/2 · 1/1 | 2/3 · 0/1 | 0.452 |
| qwen3.6-36b | 0.7† | 2/2 · 0/1 | 0/2 · 1/1 | 1/3 · 0/1 | 0.381 |
| qwen3.6-36b | 1.0 | 2/2 · 0/1 | 2/2 · 0/1 | 0/3 · 0/1 | 0.286 |
| qwen3.8-flash-next | 0.0 | 2/2 · 1/1 | 2/2 · 1/1 | 1/3 · 0/1 | 0.690 |
| qwen3.8-flash-next | 0.3 | 2/2 · 1/1 | 2/2 · 1/1 | 0/3 · 0/1 | 0.619 |
| qwen3.8-flash-next | 0.5 | 2/2 · 1/1 | 2/2 · 1/1 | 1/3 · 0/1 | 0.690 |
| qwen3.8-flash-next | 0.7† | 2/2 · 1/1 | 2/2 · 1/1 | 1/3 · 0/1 | 0.690 |
| qwen3.8-flash-next | 1.0 | 2/2 · 1/1 | 2/2 · 1/1 | 1/3 · 0/1 | 0.690 |
| qwen3.8-27b | 0.0 | 0/2 · 1/1 | 1/2 · 1/1 | 3/3 · 1/1 | 0.786 |
| qwen3.8-27b | 0.3 | 0/2 · 1/1 | 1/2 · 1/1 | 3/3 · 1/1 | 0.786 |
| qwen3.8-27b | 0.5 | 1/2 · 1/1 | 1/2 · 1/1 | 2/3 · 1/1 | 0.786 |
| qwen3.8-27b | 0.7† | 1/2 · 1/1 | 2/2 · 1/1 | 1/3 · 1/1 | 0.786 |
| qwen3.8-27b | 1.0 | 1/2 · 1/1 | 2/2 · 1/1 | 2/3 · 1/1 | 0.857 |
| qwen3.8-27b-thinking | 0.0 | 2/2 · 1/1 | 2/2 · 1/1 | 3/3 · 1/1 | 1.000 |
| qwen3.8-27b-thinking | 0.3 | 2/2 · 1/1 | 2/2 · 1/1 | 3/3 · 1/1 | 1.000 |
| qwen3.8-27b-thinking | 0.5 | 2/2 · 1/1 | 2/2 · 1/1 | 3/3 · 1/1 | 1.000 |
| qwen3.8-27b-thinking | 0.7† | 2/2 · 1/1 | 2/2 · 1/1 | 3/3 · 1/1 | 1.000 |
| qwen3.8-27b-thinking | 1.0 | 2/2 · 1/1 | 2/2 · 1/1 | 3/3 · 1/1 | 1.000 |

Cells are `solvable solved / solvable total · unsolvable identified / unsolvable total`. Across the four models the most temperature-sensitive tier is **hard** (5 answers change across the sweep, against 4 on medium, 2 on easy): the effect lives in the cases that require more reasoning, not in the easy ones. qwen3.8-27b-thinking does not move at all on that tier.

### 3.7 If one temperature must serve all four models

| T | Mean BTSR@K | Min BTSR@K | Mean BTSR@1 | Mean tokens/problem | Mean LLM s/problem | Mean false UNSOLV |
|---|---|---|---|---|---|---|
| 0.0 | 0.655 | 0.143 | 0.500 | 13.0k | 19 | 0.50 |
| 0.3 | 0.655 | 0.214 | 0.554 | 12.2k | 20 | 0.75 |
| 0.5 **(best)** | 0.732 | 0.452 | 0.542 | 11.9k | 21 | 0.75 |
| 0.7† | 0.714 | 0.381 | 0.506 | 13.0k | 22 | 0.75 |
| 1.0 | 0.708 | 0.286 | 0.536 | 14.2k | 26 | 0.75 |

**T=0.5** gives both the highest mean BTSR@K (0.732) and the highest *worst-model* BTSR@K (0.452), so it is the best single temperature if the platform has to expose one value: it raises the mean by 0.077 over the weakest temperature and has the lowest cost of the five measured temperatures (16% below T=1.0, the most expensive).

## 4. Temperature response by model

Each block follows the model through the five temperatures: final success, where the effect sits (first answer vs feedback loop), cost, reliability, and the individual cases that change. † marks the reused T=0.7 row from the earlier batch.

### 4.1 qwen3.6-36b

| T | Pass@1 | Pass@K | BTSR@1 | BTSR@K | Avg rounds | Tokens/problem | LLM s/problem | False UNSOLV | Syntax valid | Class |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 1/10 | 2/10 | 0.071 | 0.143 | 4.3 | 19.5k | 14 | 0 | 37/43 | D |
| 0.3 | 2/10 | 3/10 | 0.143 | 0.214 | 3.9 | 17.1k | 15 | 0 | 33/39 | D |
| 0.5 | 2/10 | 5/10 | 0.238 | 0.452 | 3.3 | 16.5k | 17 | 0 | 33/33 | D |
| 0.7† | 3/10 | 4/10 | 0.310 | 0.381 | 3.5 | 17.2k | 15 | 0 | 34/35 | D |
| 1.0 | 2/10 | 4/10 | 0.143 | 0.286 | 3.5 | 17.9k | 20 | 2 | 26/35 | D |

*Tier profile (solvable cases solved):* T=0.0 E 1/2 · M 0/2 · H 1/3 | T=0.3 E 1/2 · M 0/2 · H 2/3 | T=0.5 E 1/2 · M 1/2 · H 2/3 | T=0.7† E 2/2 · M 0/2 · H 1/3 | T=1.0 E 2/2 · M 2/2 · H 0/3.

**Final success varies by 0.310 BTSR@K = 4.3 cases** — well above the noise floor. T=0.5 reaches 0.452; the worst temperature (0.0) reaches only 0.143. The temperature effect is real for this model.

The top of the curve is flat rather than peaked: T=0.7 (0.381) is within two cases of the best point, so the precise temperature at the top is a preference while the collapse at the ends of the range is the reproducible finding.

Round-1 capability itself moves (BTSR@1 0.071–0.310), best at T=0.7; the final score then adds feedback gain ΔBTSR +0.071–+0.214.

Cost: 16.5k–19.5k tokens per problem (18% spread), 14–20 s per problem, 3.3–4.3 rounds. Cheapest point T=0.5; lowest latency T=0.0.

Reliability: false UNSOLVABLE 0–2 of 7 solvable cases; syntax-valid rounds 74%–100%; rule violations 132–240; truncated rounds none.

Cases whose final outcome is not stable across temperatures (7 of 10, codes in temperature order 0.0, 0.3, 0.5, 0.7, 1.0): `easy_003` F / F / F / S / S; `hard_001` F / S / F / F / U-; `hard_003` S / S / S / S / U-; `hard_004` F / F / S / F / F; `medium_001` F / F / S / F / S; `medium_002` F / F / F / F / S; `medium_004` (unsolvable) F / F / U+ / U+ / F.

**Verdict.** Recommended T=0.5 (0.452 BTSR@K, 4/7 solvable solved, 1/3 unsolvable identified, 16.5k tokens/problem, confidence low). The runner-up is T=0.7 at 0.381.

### 4.2 qwen3.8-flash-next

| T | Pass@1 | Pass@K | BTSR@1 | BTSR@K | Avg rounds | Tokens/problem | LLM s/problem | False UNSOLV | Syntax valid | Class |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 5/10 | 7/10 | 0.548 | 0.690 | 2.6 | 16.1k | 38 | 0 | 23/26 | C |
| 0.3 | 6/10 | 6/10 | 0.619 | 0.619 | 2.6 | 16.3k | 41 | 0 | 24/26 | C |
| 0.5 | 5/10 | 7/10 | 0.548 | 0.690 | 2.6 | 16.2k | 42 | 0 | 24/26 | C |
| 0.7† | 3/10 | 7/10 | 0.405 | 0.690 | 3.0 | 18.4k | 47 | 0 | 27/30 | C |
| 1.0 | 5/10 | 7/10 | 0.548 | 0.690 | 2.7 | 16.9k | 51 | 0 | 24/27 | C |

*Tier profile (solvable cases solved):* T=0.0 E 2/2 · M 2/2 · H 1/3 | T=0.3 E 2/2 · M 2/2 · H 0/3 | T=0.5 E 2/2 · M 2/2 · H 1/3 | T=0.7† E 2/2 · M 2/2 · H 1/3 | T=1.0 E 2/2 · M 2/2 · H 1/3.

**Final success varies by 0.071 BTSR@K = 1 case** — the best point is T=0.0 at 0.690 against 0.619 at the worst. That is at or below the ≈1 case noise floor, so the temperature ranking is a preference, not a demonstrated effect.

Round-1 capability itself moves (BTSR@1 0.405–0.619), best at T=0.3; the final score then adds feedback gain ΔBTSR +0.000–+0.286.

Cost: 16.1k–18.4k tokens per problem (15% spread), 38–51 s per problem, 2.6–3.0 rounds. Cheapest point T=0.0; lowest latency T=0.0.

Reliability: false UNSOLVABLE 0 of 7 solvable cases; syntax-valid rounds 88%–92%; rule violations 19–27; truncated rounds 19–20 — up to 77% of all rounds hit the completion cap, so this model's failures are partly length artifacts, not reasoning failures.

Cases whose final outcome is not stable across temperatures (2 of 10, codes in temperature order 0.0, 0.3, 0.5, 0.7, 1.0): `hard_003` F / F / F / F / S; `hard_004` S / F / S / S / F.

**Verdict.** Recommended T=0.0 (0.690 BTSR@K, 5/7 solvable solved, 2/3 unsolvable identified, 16.1k tokens/problem, confidence none). Every temperature is statistically tied on final success, so the fixed tie-break decides: T=0.0 wins because all candidates are tied on final success and on the number of false UNSOLVABLE answers; first-attempt accuracy narrows the choice to T=0.0, T=0.5, T=1.0, so the lowest temperature is taken for reproducibility. It is also the cheapest and the fastest of the tied temperatures.

### 4.3 qwen3.8-27b

| T | Pass@1 | Pass@K | BTSR@1 | BTSR@K | Avg rounds | Tokens/problem | LLM s/problem | False UNSOLV | Syntax valid | Class |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 5/10 | 7/10 | 0.452 | 0.786 | 2.0 | 9.8k | 12 | 2 | 18/20 | B |
| 0.3 | 5/10 | 7/10 | 0.452 | 0.786 | 1.4 | 9.4k | 14 | 3 | 12/14 | B |
| 0.5 | 5/10 | 7/10 | 0.452 | 0.786 | 1.3 | 8.5k | 14 | 3 | 12/13 | B |
| 0.7† | 5/10 | 7/10 | 0.452 | 0.786 | 1.7 | 9.1k | 12 | 3 | 15/17 | B |
| 1.0 | 5/10 | 8/10 | 0.452 | 0.857 | 2.0 | 16.0k | 21 | 1 | 13/20 | B |

*Tier profile (solvable cases solved):* T=0.0 E 0/2 · M 1/2 · H 3/3 | T=0.3 E 0/2 · M 1/2 · H 3/3 | T=0.5 E 1/2 · M 1/2 · H 2/3 | T=0.7† E 1/2 · M 2/2 · H 1/3 | T=1.0 E 1/2 · M 2/2 · H 2/3.

**Final success varies by 0.071 BTSR@K = 1 case** — the best point is T=1.0 at 0.857 against 0.786 at the worst. That is at or below the ≈1 case noise floor, so the temperature ranking is a preference, not a demonstrated effect.

Round-1 capability is flat (BTSR@1 = 0.452 at every temperature): temperature does not change what the model can do in one shot here, only how well the feedback loop converts that first attempt into a final answer (ΔBTSR +0.333 → +0.405).

Cost: 8.5k–16.0k tokens per problem (88% spread), 12–21 s per problem, 1.3–2.0 rounds. Cheapest point T=0.5; lowest latency T=0.0.

Reliability: false UNSOLVABLE 1–3 of 7 solvable cases; syntax-valid rounds 65%–92%; rule violations 5–36; truncated rounds none.

Cases whose final outcome is not stable across temperatures (6 of 10, codes in temperature order 0.0, 0.3, 0.5, 0.7, 1.0): `easy_001` F / U- / S / S / S; `hard_001` S / S / S / U- / F; `hard_003` S / S / S / U- / S; `hard_004` S / S / U- / S / S; `medium_001` S / U- / U- / S / S; `medium_002` U- / S / S / S / S.

**Verdict.** Recommended T=1.0 (0.857 BTSR@K, 5/7 solvable solved, 3/3 unsolvable identified, 16.0k tokens/problem, confidence low). The runner-up is T=0.0 / T=0.3 / T=0.5 / T=0.7 at 0.786. The choice is not free: T=1.0 costs 88% more tokens per problem than T=0.5, which is the price of the one extra case.

### 4.4 qwen3.8-27b-thinking

| T | Pass@1 | Pass@K | BTSR@1 | BTSR@K | Avg rounds | Tokens/problem | LLM s/problem | False UNSOLV | Syntax valid | Class |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 9/10 | 10/10 | 0.929 | 1.000 | 1.1 | 6.6k | 12 | 0 | 11/11 | B |
| 0.3 | 10/10 | 10/10 | 1.000 | 1.000 | 1.0 | 6.0k | 11 | 0 | 10/10 | B |
| 0.5 | 9/10 | 10/10 | 0.929 | 1.000 | 1.1 | 6.3k | 12 | 0 | 11/11 | B |
| 0.7† | 8/10 | 10/10 | 0.857 | 1.000 | 1.2 | 7.1k | 13 | 0 | 12/12 | B |
| 1.0 | 10/10 | 10/10 | 1.000 | 1.000 | 1.0 | 5.9k | 12 | 0 | 10/10 | A |

*Tier profile (solvable cases solved):* T=0.0 E 2/2 · M 2/2 · H 3/3 | T=0.3 E 2/2 · M 2/2 · H 3/3 | T=0.5 E 2/2 · M 2/2 · H 3/3 | T=0.7† E 2/2 · M 2/2 · H 3/3 | T=1.0 E 2/2 · M 2/2 · H 3/3.

**Final success is identical at every temperature** (BTSR@K = 1.000 in all five runs), so this model's accuracy is not temperature-sensitive inside 0.0–1.0 and the temperature decision is purely a cost/reliability decision.

Round-1 capability itself moves (BTSR@1 0.857–1.000), best at T=0.3 / T=1.0; the final score then adds feedback gain ΔBTSR +0.000–+0.143.

Cost: 5.9k–7.1k tokens per problem (19% spread), 11–13 s per problem, 1.0–1.2 rounds. Cheapest point T=1.0; lowest latency T=0.3.

Reliability: false UNSOLVABLE 0 of 7 solvable cases; syntax-valid rounds 100%; rule violations 0–7; truncated rounds none.

Every case ends with the same outcome at every temperature, which is the strongest form of temperature insensitivity available in a 10-case benchmark.

**Verdict.** Recommended T=0.3 (1.000 BTSR@K, 7/7 solvable solved, 3/3 unsolvable identified, 6.0k tokens/problem, confidence none). Every temperature is statistically tied on final success, so the fixed tie-break decides: T=0.3 wins because all candidates are tied on final success and on the number of false UNSOLVABLE answers; first-attempt accuracy narrows the choice to T=0.3, T=1.0, so the lowest temperature is taken for reproducibility. For reference the cheapest-token point is T=1.0.

## 5. Which temperature to fix per model (Q2 — the second-order question)

| Model | Recommended T | BTSR@K | Solved | Identified | Tokens/problem | LLM s/problem | Sensitivity | Confidence | Why |
|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | **0.5** | 0.452 | 4/7 | 1/3 | 16.5k | 17 | sensitive | low | margin of 1 case — inside the noise floor |
| qwen3.8-flash-next | **0.0** | 0.690 | 5/7 | 2/3 | 16.1k | 38 | weak | none | all temperatures tied at 0.690; BTSR@1 narrows to T=0.0 / T=0.5 / T=1.0, then lowest temperature |
| qwen3.8-27b | **1.0** | 0.857 | 5/7 | 3/3 | 16.0k | 21 | weak | low | margin of 1 case — inside the noise floor |
| qwen3.8-27b-thinking | **0.3** | 1.000 | 7/7 | 3/3 | 6.0k | 11 | temperature-insensitive | none | all temperatures tied at 1.000; BTSR@1 narrows to T=0.3 / T=1.0, then lowest temperature |

Where the recommendation is `low` or `none`, the honest reading is that the benchmark cannot separate the temperatures: the model should then be fixed at the cheaper end of the plateau to reduce cost and variance, not because that temperature is measurably more accurate.

## 6. Cost and efficiency response

| Model | Tokens at recommended T | Cheapest T | Cheapest tokens | Penalty for the recommended T | LLM s at recommended T | LLM s spread | Length-truncated rounds |
|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 16.5k | 0.5 | 16.5k | +0% | 17 | 14–20 | 0 |
| qwen3.8-flash-next | 16.1k | 0.0 | 16.1k | +0% | 38 | 38–51 | 19–20 |
| qwen3.8-27b | 16.0k | 0.5 | 8.5k | +88% | 21 | 12–21 | 0 |
| qwen3.8-27b-thinking | 6.0k | 1.0 | 5.9k | +1% | 11 | 11–13 | 0 |

Attention: **qwen3.8-flash-next** hits the completion cap on 73% of rounds at T=0.0, 77% of rounds at T=0.3, 73% of rounds at T=0.5, 67% of rounds at T=0.7, 74% of rounds at T=1.0. Those runs spend the full completion budget on most hard cases, and their token cost overstates useful work; the failures they produce are output-length artifacts rather than reasoning failures.

![Cost versus temperature](figures/cost_vs_temperature.png)

## 7. Output reliability and failure patterns

| Model | T | Syntax valid | False UNSOLV | Truncated | Σ violations | Fixed | New | Persisting cases | New-violation cases | Top rules |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-36b | 0.0 | 37/43 (86%) | 0 | 0 | 152 | 28 | 8 | 8 | 3 | Rule 3 ×98, Rule 4 ×21, Rule 7 ×14, Rule 9 ×7 |
| qwen3.6-36b | 0.3 | 33/39 (85%) | 0 | 0 | 133 | 35 | 14 | 7 | 6 | Rule 3 ×81, Rule 4 ×22, Given facts ×13, Rule 9 ×6 |
| qwen3.6-36b | 0.5 | 33/33 (100%) | 0 | 0 | 151 | 39 | 9 | 5 | 3 | Rule 3 ×95, Rule 7 ×17, Given facts ×14, Rule 4 ×14 |
| qwen3.6-36b | 0.7† | 34/35 (97%) | 0 | 0 | 240 | 59 | 26 | 6 | 6 | Rule 3 ×136, Rule 4 ×45, Given facts ×26, Rule 7 ×19 |
| qwen3.6-36b | 1.0 | 26/35 (74%) | 2 | 0 | 132 | 59 | 26 | 4 | 5 | Rule 3 ×61, Rule 4 ×21, Rule 7 ×16, Given facts ×10 |
| qwen3.8-flash-next | 0.0 | 23/26 (88%) | 0 | 19 | 20 | 6 | 4 | 3 | 2 | Given facts ×17, Turtle syntax ×3 |
| qwen3.8-flash-next | 0.3 | 24/26 (92%) | 0 | 20 | 20 | 3 | 3 | 4 | 1 | Given facts ×18, Turtle syntax ×2 |
| qwen3.8-flash-next | 0.5 | 24/26 (92%) | 0 | 19 | 19 | 6 | 4 | 3 | 2 | Given facts ×17, Turtle syntax ×2 |
| qwen3.8-flash-next | 0.7† | 27/30 (90%) | 0 | 20 | 27 | 8 | 4 | 3 | 2 | Given facts ×19, Rule 3 ×4, Turtle syntax ×3, Rule 4 ×1 |
| qwen3.8-flash-next | 1.0 | 24/27 (89%) | 0 | 20 | 20 | 5 | 3 | 3 | 2 | Given facts ×17, Turtle syntax ×3 |
| qwen3.8-27b | 0.0 | 18/20 (90%) | 2 | 0 | 36 | 15 | 2 | 1 | 1 | Rule 3 ×25, Given facts ×8, Turtle syntax ×2, Rule 4 ×1 |
| qwen3.8-27b | 0.3 | 12/14 (86%) | 3 | 0 | 5 | 4 | 0 | 0 | 0 | Rule 3 ×3, Turtle syntax ×2 |
| qwen3.8-27b | 0.5 | 12/13 (92%) | 3 | 0 | 8 | 5 | 0 | 0 | 0 | Rule 3 ×7, Turtle syntax ×1 |
| qwen3.8-27b | 0.7† | 15/17 (88%) | 3 | 0 | 15 | 6 | 0 | 0 | 0 | Rule 3 ×13, Turtle syntax ×2 |
| qwen3.8-27b | 1.0 | 13/20 (65%) | 1 | 0 | 18 | 8 | 3 | 1 | 1 | Rule 3 ×9, Turtle syntax ×7, Rule 4 ×2 |
| qwen3.8-27b-thinking | 0.0 | 11/11 (100%) | 0 | 0 | 2 | 2 | 0 | 0 | 0 | Rule 3 ×1, Rule 4 ×1 |
| qwen3.8-27b-thinking | 0.3 | 10/10 (100%) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| qwen3.8-27b-thinking | 0.5 | 11/11 (100%) | 0 | 0 | 2 | 2 | 0 | 0 | 0 | Rule 3 ×1, Rule 4 ×1 |
| qwen3.8-27b-thinking | 0.7† | 12/12 (100%) | 0 | 0 | 7 | 4 | 0 | 0 | 0 | Rule 3 ×5, Rule 4 ×2 |
| qwen3.8-27b-thinking | 1.0 | 10/10 (100%) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |

Two failure patterns are worth separating. (i) *Rule-violation loops*: the model keeps returning the same violating clause, so feedback cannot repair it — this is what produces a final `failed` after 5 rounds. (ii) *Output truncation*: the reply is cut at the completion cap before the answer block is finished, which the pipeline scores as a failure although the model was still reasoning. Only the second pattern is insensitive to temperature in this sweep.

![Reliability versus temperature](figures/reliability_vs_temperature.png)

## 8. Case-level sensitivity

Codes: **S** = solved, **U+** = correctly identified as unsolvable, **U-** = wrongly declared unsolvable on a solvable case (false UNSOLVABLE), **F** = failed at the round limit.

| Model | Case | T=0.0 | T=0.3 | T=0.5 | T=0.7† | T=1.0 | Expected |
|---|---|---|---|---|---|---|---|
| qwen3.6-36b | easy_001 | S | S | S | S | S | solvable |
| qwen3.6-36b | easy_002 | F | F | F | F | F | unsolvable |
| qwen3.6-36b | easy_003 | F | F | F | S | S | solvable |
| qwen3.6-36b | medium_001 | F | F | S | F | S | solvable |
| qwen3.6-36b | medium_002 | F | F | F | F | S | solvable |
| qwen3.6-36b | medium_004 | F | F | U+ | U+ | F | unsolvable |
| qwen3.6-36b | hard_001 | F | S | F | F | U- | solvable |
| qwen3.6-36b | hard_002 | F | F | F | F | F | unsolvable |
| qwen3.6-36b | hard_003 | S | S | S | S | U- | solvable |
| qwen3.6-36b | hard_004 | F | F | S | F | F | solvable |
| qwen3.8-flash-next | easy_001 | S | S | S | S | S | solvable |
| qwen3.8-flash-next | easy_002 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-flash-next | easy_003 | S | S | S | S | S | solvable |
| qwen3.8-flash-next | medium_001 | S | S | S | S | S | solvable |
| qwen3.8-flash-next | medium_002 | S | S | S | S | S | solvable |
| qwen3.8-flash-next | medium_004 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-flash-next | hard_001 | F | F | F | F | F | solvable |
| qwen3.8-flash-next | hard_002 | F | F | F | F | F | unsolvable |
| qwen3.8-flash-next | hard_003 | F | F | F | F | S | solvable |
| qwen3.8-flash-next | hard_004 | S | F | S | S | F | solvable |
| qwen3.8-27b | easy_001 | F | U- | S | S | S | solvable |
| qwen3.8-27b | easy_002 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-27b | easy_003 | U- | U- | U- | U- | U- | solvable |
| qwen3.8-27b | medium_001 | S | U- | U- | S | S | solvable |
| qwen3.8-27b | medium_002 | U- | S | S | S | S | solvable |
| qwen3.8-27b | medium_004 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-27b | hard_001 | S | S | S | U- | F | solvable |
| qwen3.8-27b | hard_002 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-27b | hard_003 | S | S | S | U- | S | solvable |
| qwen3.8-27b | hard_004 | S | S | U- | S | S | solvable |
| qwen3.8-27b-thinking | easy_001 | S | S | S | S | S | solvable |
| qwen3.8-27b-thinking | easy_002 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-27b-thinking | easy_003 | S | S | S | S | S | solvable |
| qwen3.8-27b-thinking | medium_001 | S | S | S | S | S | solvable |
| qwen3.8-27b-thinking | medium_002 | S | S | S | S | S | solvable |
| qwen3.8-27b-thinking | medium_004 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-27b-thinking | hard_001 | S | S | S | S | S | solvable |
| qwen3.8-27b-thinking | hard_002 | U+ | U+ | U+ | U+ | U+ | unsolvable |
| qwen3.8-27b-thinking | hard_003 | S | S | S | S | S | solvable |
| qwen3.8-27b-thinking | hard_004 | S | S | S | S | S | solvable |

![Per-case outcomes](figures/case_outcomes_heatmap.png)

![BTSR versus temperature](figures/btsr_vs_temperature.png)

## 9. The reused T=0.7 point and the noise floor

Two things are checked here. First, whether the reused T=0.7 point († rows) agrees with the curve fitted through the four new temperatures — it was produced by a different batch on a different day, so it is a partial out-of-sample test of the shapes in §4. Second, the noise floor: the duplicate T=0.7 runs are the only fixed-temperature replicate in the project, and they set the scale against which every gap in this report is judged.

### 9.1 Where the reused T=0.7 point sits

| Model | BTSR@K at T=0.7 | Best new-sweep T | BTSR@K there | Gap | Gap in cases | Standing of T=0.7 (ties shared) |
|---|---|---|---|---|---|---|
| qwen3.6-36b | 0.381 | 0.5 | 0.452 | 0.071 | 1 | 2 |
| qwen3.8-flash-next | 0.690 | 0.0 | 0.690 | 0.000 | 0 | 1 (tied ×4) |
| qwen3.8-27b | 0.786 | 1.0 | 0.857 | 0.071 | 1 | 2 (tied ×4) |
| qwen3.8-27b-thinking | 1.000 | 0.0 | 1.000 | 0.000 | 0 | 1 (tied ×5) |

All 4 reused points land within 1 case of the best new-sweep value for that model, so the earlier batch contradicts none of the curves. The gap is at most 0.071 BTSR@K, i.e. 1 case against a two-case (0.143) threshold.

Read per model: for `qwen3.6-36b` the 0.7 point lands second at 0.381, exactly where the 0.0→0.5→1.0 curve of §4 would put it, and confirms that the sweep's peak at 0.5 is not a single-run artefact in the sense of being unreachable by another batch. For `qwen3.8-27b` 0.786 at 0.7 is *identical* to 0.0/0.3/0.5, which makes the 1.0 result (0.857) the one point that still needs replication. For `qwen3.8-27b-thinking` 1.000 at 0.7 matches four of its five temperatures. For `qwen3.8-flash-next` 0.690 at 0.7 matches its 0.0/0.5/1.0 plateau, and its truncation rate (20 of 30 rounds, 67%) matches the 73–77% seen in the sweep — the same behaviour, reproduced on another day.

### 9.2 The duplicate T=0.7 runs (noise floor)

Both rows of the table below are temperature 0.7, same cases, same settings; the second batch was not part of this sweep and is used only to size the noise. 2026-10-25 is recomputed from its own logs; the 2026-10-26 batch is available only as its `summary.md`, so its two counts are transcribed.

| Model | BTSR@K 2026-10-25 (T=0.7) | BTSR@K 2026-10-26 (T=0.7) | Difference | In cases |
|---|---|---|---|---|
| qwen3.6-36b | 0.381 | 0.286 | 0.095 | 1.3 |
| qwen3.8-flash-next | 0.690 | 0.619 | 0.071 | 1.0 |
| qwen3.8-27b | 0.786 | 0.714 | 0.071 | 1.0 |
| qwen3.8-27b-thinking | 1.000 | 1.000 | 0.000 | 0.0 |

The two batches differ by 0.000–0.095 BTSR@K (0.0–1.3 cases). For three of the four models the difference is at most one case, i.e. the same magnitude as almost every temperature gap in this sweep; the largest difference belongs to the weakest model, which is consistent with it having the noisiest per-case behaviour overall. Any temperature advantage smaller than about one case should therefore be read as a tie.


## 10. Sensitivity, limitations, and what to run next

1. **Ten cases, one trajectory each.** BTSR@K moves in quantum of 0.071; with a single sample per (model, temperature, case) the design cannot separate a 1-case difference from sampling noise. Replicate each temperature ≥3 times before treating a 1-case ranking as a finding.
2. **The T=0.7 point is cross-batch, and that is a real confound.** It comes from the 2026-10-25 baseline batch, which ran fourteen models in one experiment on a different day. Any 0.5-vs-0.7 comparison therefore mixes temperature with batch effects — a different concurrent load on the endpoint, a different model mix in the same job, and a different point in time for the service aliases. The duplicate T=0.7 runs say the batch-to-batch spread is about one case, which is small but not zero; treat a 0.5-vs-0.7 gap of one case as unresolved.
3. **No replicate at the four new temperatures.** Only 0.7 was run twice. The other four points are single trajectories, so the noise floor is imported rather than measured under sweep conditions.
4. **Temperature is not an independent lever for every model.** For `qwen3.8-flash-next` the limiting factor is the server-side completion cap, not sampling: its hard cases are truncated at the same budget at every temperature. Raising the cap is a more promising experiment for that model than changing temperature.
5. **Cap is not a pipeline parameter.** No `max_tokens` is set anywhere in `loop_pipeline/*.py`; the 4096-token completion limit is applied by the serving endpoint, so it cannot be changed from the config files.
6. **Config provenance.** The `loop_pipeline/configs/temp_*.toml` files currently on disk record `max_rounds = 3`, while every `experiment.json` and every `stats.jsonl` of these runs shows 5 rounds were executed (no CLI override exists that could explain the difference). The run logs are authoritative for what happened; the config files appear to have been edited after the batch.
7. **One case set, one domain.** All cases are logic-constrained answer-generation problems with Turtle/RDF answers and the same rule set. Temperature optima may not transfer to other task families or to longer answers.
8. **Serve-side aliases.** Model names are service aliases recorded at run time; an alias can be re-pointed upstream without notice, so absolute scores are dated. Compare models only within the same batch.
9. **Class A/B labels are relative.** Dominance is computed inside these twenty configs only; a config that is Pareto-optimal here need not be optimal against the full eight-model set.

**Next experiments, in priority order.**

1. **Separate the temperature effect from the feedback effect** (already planned): run `qwen3.6-36b` and `qwen3.8-27b-thinking` at T ∈ {0.0, 0.5} crossed with max_rounds ∈ {1, 3, 5} — twelve runs. The prediction from §3.3 is testable: the 0.0-vs-0.5 gap should be widest at one round and shrink as rounds increase. If it shrinks to nothing at five rounds, the loop is compensating for sampling noise and temperature is not an independent lever; if it stays, temperature is changing something the feedback cannot fix.
2. Replicate the four new temperatures for the two temperature-sensitive models (at minimum `qwen3.6-36b` at 0.0/0.3/0.5/1.0) with 3 seeds, and report the mean and seed spread rather than one trajectory.
3. Re-run the 2026-10-25 batch's T=0.7 configuration *inside* the sweep batch, so the 0.5-vs-0.7 comparison for `qwen3.6-36b` stops mixing temperature with batch effects.
4. Fine-ladder `qwen3.6-36b` and `qwen3.8-27b` at 0.4 / 0.6 — the only untested interior points. The 0.7 point already shows that `qwen3.6-36b` keeps 0.381 there (second of five), so the finding to confirm is a plateau from ≈0.3 to ≈0.7 rather than a peak at exactly 0.5.
5. For `qwen3.8-flash-next`, repeat the sweep with a larger completion budget (server-side) before drawing any temperature conclusion: its current failures are truncations.
6. Add the remaining four models and test whether the per-temperature means (T=0.5 best in this half of the set) survive a wider model population.
7. Log the full sampling configuration (temperature, top_p, seed, max_tokens, endpoint revision) in `experiment.json`, so the failed-run diagnoses above do not have to be reconstructed from behaviour.

## 11. Reproducing this report

```bash
# from the repository root
/opt/anaconda3/bin/python3 loop_pipeline/analysis/2026-10-28_temperature_sweep/analyze_temperature.py
```

The script reads every directory matching `loop_pipeline/results/2026-10-28_*_temp*`, validates the run metadata and the round sequences, recomputes every metric from `stats.jsonl`, cross-checks the solved and UNSOLVABLE-correct counts against each run's own `summary.md`, and writes `temperature_sweep.csv`, this report and the four figures. The T=0.7 rows are additionally read from `loop_pipeline/results/2026-10-25_0118_baseline` (override with `--anchor-dir`, or drop them with `--no-anchor` to see the four-temperature sweep alone). Point `--results-root` at a different batch (for example once the remaining four models are measured) to regenerate the same tables for the full eight-model set.

### Validation log

- validated 16 sweep run directories, 20 (model, temperature) configs
- metadata: all checks passed
- summary.md cross-check: solved and UNSOLVABLE-correct counts match for all runs
- anchor: 2026-10-25_0118_baseline supplies 4 T=0.7 rows for qwen3.6-36b, qwen3.8-27b, qwen3.8-27b-thinking, qwen3.8-flash-next (max_rounds 5, cases 10)
- anchor summary.md cross-check: solved and UNSOLVABLE-correct counts match

---

*Metric definitions: `loop_pipeline/analysis/2026-10-25_0118_baseline_model_comparison/analyze_baseline.py`. Data: `loop_pipeline/results/2026-10-28_*` (T=0.0/0.3/0.5/1.0) and `loop_pipeline/results/2026-10-25_0118_baseline` (T=0.7). Generated by `loop_pipeline/analysis/2026-10-28_temperature_sweep/analyze_temperature.py`.*
