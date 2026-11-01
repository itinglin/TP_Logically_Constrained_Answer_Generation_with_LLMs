## Performance Stratification by Problem Difficulty

To examine how external feedback behaves under varying problem complexities, we disaggregate model performance across the pre-defined difficulty levels: Easy (9 problems), Medium (9 problems), and Hard (12 problems). The tables report equal-model macro averages across all five models and three repetitions.

### Balanced Task Success Rate (BTSR) across Difficulties

| Variant | Easy | Medium | Hard | 
| ----- | ----- | ----- | ----- | 
| B1 Direct Open-Loop | 63.7% | 59.7% | 44.4% | 
| S1 Self-Refinement | 66.3% | 54.3% | 40.0% | 
| B1.5 Minimal Feedback | 82.5% | 72.3% | 53.3% | 
| B2 Raw Diagnostic Feedback | 75.2% | 74.3% | 66.1% | 
| Ours Detailed Feedback | 73.3% | 75.5% | 62.8% | 

### Solvable Success Rate (SSR) across Difficulties

| Variant | Easy | Medium | Hard | 
| ----- | ----- | ----- | ----- | 
| B1 Direct Open-Loop | 70.0% | 56.0% | 27.8% | 
| S1 Self-Refinement | 70.0% | 45.3% | 18.9% | 
| B1.5 Minimal Feedback | 85.0% | 68.0% | 40.0% | 
| B2 Raw Diagnostic Feedback | 85.0% | 78.7% | 63.3% | 
| Ours Detailed Feedback | 80.0% | 82.7% | 55.6% | 

### Unsolvable Detection Rate (UDR) across Difficulties

| Variant | Easy | Medium | Hard | 
| ----- | ----- | ----- | ----- | 
| B1 Direct Open-Loop | 57.3% | 63.3% | 61.1% | 
| S1 Self-Refinement | 62.7% | 63.3% | 61.1% | 
| B1.5 Minimal Feedback | 80.0% | 76.7% | 66.7% | 
| B2 Raw Diagnostic Feedback | 65.3% | 70.0% | 68.9% | 
| Ours Detailed Feedback | 66.7% | 68.3% | 70.0% | 

### Key Observations and Analysis

1. **External feedback is the most consistent source of improvement.** Relative to B1, all variants equipped with an external checker exhibit performance gains across all three difficulty levels, with the most pronounced margin observed on Hard problems (BTSR increases from 44.4% to 53.3%–66.1%; SSR increases from 27.8% to 40.0%–63.3%). In contrast, S1 without external signals fails to outperform B1, achieving lower SSR on both Medium and Hard tasks (45.3% vs. 56.0%; 18.9% vs. 27.8%). While consistent with the observation that multi-round self-inspection alone cannot reliably resolve constraint violations, verifying whether S1 actively degrades initially valid solutions requires round-by-round trajectory tracking.

2. **Feedback informativeness matters most as task complexity increases.** On Hard solvable instances, the binary pass/fail signal in B1.5 yields an SSR of 40.0%, whereas violation-specific feedback in B2 and Ours achieves 63.3% and 55.6%, respectively. Pinpointing violated constraints becomes increasingly critical as complexity grows, whereas on Easy tasks, B1.5 (82.5% BTSR) performs on par with or slightly above B2 (75.2%) and Ours (73.3%).

3. **Verbalization yields no consistent descriptive advantage over raw diagnostic feedback (B2).** While Ours scores slightly higher on Medium tasks (SSR: 82.7% vs. 78.7%, an absolute difference of ~3 trajectories; BTSR: 75.5% vs. 74.3%) and on Hard UDR (70.0% vs. 68.9%, a 1-trajectory difference), B2 performs better on Easy and Hard SSR, as well as Hard BTSR (Hard SSR: 63.3% vs. 55.6%, an absolute difference of ~7 trajectories). These margins mostly fall within expected small-sample variance across repetitions; existing data do not demonstrate a robust empirical advantage for verbalized feedback over raw validator output.

4. **The performance drop of Ours on Hard solvable tasks remains an open hypothesis.** One possible explanation is that detailed natural language verbalization inflates context length, potentially causing models with strict generation limits (such as Qwen Flash at 4,096 tokens) to be truncated prior to convergence. However, this remains speculative; reporting truncation rates and FRR (false `UNSOLVABLE` answers on solvable problems) across models, variants, and difficulty splits is necessary to distinguish between context truncation, premature surrender, and ineffective feedback.

5. **UDR requires cautious interpretation.** Because emitting the strict `UNSOLVABLE` keyword triggers immediate loop termination, elevated UDR can reflect a propensity to give up rather than genuine conflict detection. For instance, B1.5 achieves higher UDR than Ours on Easy and Medium problems (80.0% and 76.7% vs. 66.7% and 68.3%), underscoring that a higher UDR does not inherently signify superior feedback quality. Reliable validation requires evaluating UDR jointly with FRR and UDR-R (correctness of stated infeasibility reasons).

### Token Economy, Convergence Efficiency, and Cost-Benefit

To evaluate the operational cost and efficiency of different feedback mechanisms, we analyze token consumption, execution latency, and convergence speed across all five models.

#### Table: Efficiency and Resource Consumption Metrics (Macro Averages)

| Variant | BTSR | Mean Prompt Tokens | Mean Completion Tokens | Mean Total Tokens | Avg. Rounds to Success | Truncation Rate | Latency (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1 (Direct Open-Loop) | 54.5% | 2,379 | 2,742 | 5,121 | 1.00 | 4.2% | 19.9 |
| S1 (Self-Refinement) | 52.3% | 13,506 | 9,969 | 23,476 | 5.00 | 5.6% | 204.6 |
| B1.5 (Minimal Feedback) | 67.9% | 8,613 | 6,751 | 15,365 | 1.63 | 2.4% | 146.0 |
| B2 (Raw Diagnostic Feedback) | 71.8% | 11,097 | 5,107 | 16,204 | 1.80 | 4.0% | 97.5 |
| Ours (Detailed Feedback) | 70.0% | 8,536 | 5,248 | 13,784 | 1.76 | 4.0% | 115.9 |

*Note: BTSR and SSR in this view reflect complete runs where token telemetry was recorded. "Avg. Rounds to Success" is computed strictly over successfully solved solvable tasks. Truncation rate measures trajectories ending with finish/stop reason `length`.*

#### Key Observations and Analysis

1. **Verbalization Compresses Prompt Context.** 
   While B2 (Raw) achieves a slightly higher BTSR (71.8% vs. 70.0%), it does so at the expense of substantially longer prompt context (11,097 prompt tokens vs. 8,536 for Ours, a 23.1% reduction). Feeding raw validator and reasoner logs introduces verbose formatting overhead, whereas verbalizing constraint violations into structured natural language delivers essential diagnostic cues more concisely.

2. **Total Token Economy and Convergence Speed.** 
   In terms of overall computational cost, Ours requires 14.9% fewer total tokens per trajectory than B2 (13,784 vs. 16,204 tokens). Furthermore, among successfully solved tasks, Ours converges marginally faster than B2 (1.76 rounds vs. 1.80 rounds), indicating that concise natural language explanations provide actionable guidance without requiring additional trial-and-error cycles.

3. **Inefficiency of Unassisted Self-Refinement.** 
   S1 consumes the highest volume of resources across all metrics (23,476 total tokens and 204.6 seconds of latency) while yielding the lowest BTSR (52.3%). This demonstrates that large language models require external, authoritative guidance to self-correct; iterative prompting without objective constraint verification merely induces ungrounded drift.
