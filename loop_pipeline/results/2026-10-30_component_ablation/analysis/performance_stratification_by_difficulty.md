## Performance Stratification by Problem Difficulty

To examine how external feedback behaves under varying problem complexities, we disaggregate model performance across the pre-defined difficulty levels: Easy (9 problems), Medium (9 problems), and Hard (12 problems). The tables report equal-model macro averages across all five models and three repetitions.

Each level contains both solvable and unsolvable problems (solvable/unsolvable: Easy 4/5, Medium 5/4, Hard 6/6; 15/15 in total). A solvable (unsolvable) cell therefore aggregates 60 (75) runs on Easy, 75 (60) on Medium, and 90 (90) on Hard, so a single run moves a cell by roughly 1.1–1.7 percentage points. Of the 2,250 planned runs (5 models × 5 variants × 30 problems × 3 repetitions), 17 are missing (10 never started, 7 ended with an error before a final answer); 15 belong to gemma4-26b-thinking and 2 to llama-3.3-70b (S1). These runs are counted as failures in the tables below. All differences are descriptive unless a confidence interval is stated.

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

1. **External feedback is the most consistent source of improvement.** Relative to B1, all variants equipped with an external checker exhibit performance gains across all three difficulty levels, with the most pronounced margin observed on Hard problems (BTSR increases from 44.4% to 53.3%–66.1%; SSR increases from 27.8% to 40.0%–63.3%). In contrast, S1 without external signals fails to outperform B1, achieving lower SSR on both Medium and Hard tasks (45.3% vs. 56.0%; 18.9% vs. 27.8%). Trajectory tracking shows why: of the 139 solvable S1 runs in which some round produced a conforming solution, 46 (33%) ended with a non-conforming final answer (Hard 21/38, Medium 20/54, Easy 5/47). The effect concentrates in models that often answer correctly early (qwen3.8-27b-thinking 22/44, qwen3.8-flash-next 18/42), since S1 receives no signal telling it when to stop.

2. **Feedback informativeness matters most as task complexity increases.** On Hard solvable instances, the binary pass/fail signal in B1.5 yields an SSR of 40.0%, whereas violation-specific feedback in B2 and Ours achieves 63.3% and 55.6%, respectively. Pinpointing violated constraints becomes increasingly critical as complexity grows. On Easy tasks, B1.5 matches B2 on SSR (85.0% vs. 85.0%) and exceeds Ours (80.0%); its higher BTSR (82.5% vs. 75.2% and 73.3%) stems from UDR (80.0% vs. 65.3% and 66.7%). Because B1.5 also has a higher false-`UNSOLVABLE` rate on Easy solvable problems (5.0% vs. 0.0% for B2), part of this UDR advantage may reflect a tendency to give up (see Observation 5).

3. **Verbalization yields no consistent descriptive advantage over raw diagnostic feedback (B2).** While Ours scores slightly higher on Medium tasks (SSR: 82.7% vs. 78.7%, an absolute difference of ~3 trajectories; BTSR: 75.5% vs. 74.3%) and on Hard UDR (70.0% vs. 68.9%, a 1-trajectory difference), B2 performs better on Easy and Hard SSR, as well as Hard BTSR (Hard SSR: 63.3% vs. 55.6%, an absolute difference of ~7 trajectories). Pooled over all difficulties, a paired problem-level bootstrap gives an SSR difference of −3.4 pp (Ours − B2; 95% CI [−8.1, +0.9]) and a UDR difference of +0.3 pp (95% CI [−5.1, +5.6]), i.e., no significant difference. Existing data do not demonstrate a robust empirical advantage for verbalized feedback over raw validator output.

4. **The lower SSR of Ours on Hard solvable tasks is not explained by truncation or premature surrender.** Truncation is concentrated in qwen3.8-flash-next (50–61% of Hard trajectories in every variant, including B1), and Ours is not worse than B2 in this respect; the other four models are truncated in essentially no trajectories. FRR on Hard solvable tasks is lower for Ours than for B2 (1.1% vs. 2.3%). Instead, the gap consists of runs that never converge within five rounds (42.0% vs. 32.2% of Hard solvable runs), and B2 is at least as good as Ours in four of five models and in five of six Hard solvable problems (rates computed over runs with a final outcome). Why verbalized feedback converges less often on Hard tasks (e.g., loss of details present in the raw report) remains untested; inspecting failed Ours trajectories against B2 would address it. With only six Hard solvable problems, this pattern is suggestive rather than conclusive.

5. **UDR requires cautious interpretation.** Because emitting the strict `UNSOLVABLE` keyword triggers immediate loop termination, elevated UDR can reflect a propensity to give up rather than genuine conflict detection. For instance, B1.5 achieves higher UDR than Ours on Easy and Medium problems (80.0% and 76.7% vs. 66.7% and 68.3%), and it also has the highest false-`UNSOLVABLE` rate on solvable problems (FRR 6.3%, vs. 2.7% for B2 and 2.2% for Ours, pooled over difficulties). A higher UDR therefore does not inherently signify superior feedback quality. Reliable validation additionally requires UDR-R (correctness of the stated infeasibility reasons), which is not yet reported.

### Token Economy, Convergence Efficiency, and Cost-Benefit

To evaluate the operational cost and efficiency of different feedback mechanisms, we analyze token consumption, execution latency, and convergence speed across all five models.

#### Table: Efficiency and Resource Consumption Metrics (Macro Averages)

| Variant | BTSR | Mean Prompt Tokens | Mean Completion Tokens | Mean Total Tokens | Avg. Rounds to Success | Truncation Rate | Latency (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| B1 (Direct Open-Loop) | 54.5% | 2,379 | 2,742 | 5,121 | 1.00 | 4.2% | 19.9 |
| S1 (Self-Refinement) | 52.3% | 13,506 | 9,969 | 23,476 | N/A | 5.6% | 204.6 |
| B1.5 (Minimal Feedback) | 67.9% | 8,613 | 6,751 | 15,365 | 1.63 | 2.4% | 146.0 |
| B2 (Raw Diagnostic Feedback) | 71.8% | 11,097 | 5,107 | 16,204 | 1.80 | 4.0% | 97.5 |
| Ours (Detailed Feedback) | 70.0% | 8,536 | 5,248 | 13,784 | 1.76 | 4.0% | 115.9 |

*Note: "Avg. Rounds to Success" is computed strictly over successfully solved solvable tasks and is therefore conditional on success; it is N/A for S1, which has no checker signal and always runs all five rounds. "Truncation Rate" measures trajectories whose final round ended with finish reason `length`; counting a truncation in any round gives higher rates for the feedback variants (B1.5 5.8%, B2 6.0%, Ours 4.9%, S1 8.9%) with the same ordering between Ours and B2. "Latency" is wall-clock elapsed time per trajectory, including checker and evaluation overhead; LLM-only time is lower (pooled over runs: B1 19.7 s, B1.5 57.0 s, B2 41.2 s, Ours 48.5 s, S1 72.2 s).*

#### Key Observations and Analysis

1. **Verbalization compresses prompt context, mainly for non-thinking models.** 
   While B2 (Raw) achieves a slightly higher BTSR (71.8% vs. 70.0%), it does so with substantially longer prompts (11,097 prompt tokens vs. 8,536 for Ours, a 23.1% reduction). The reduction is not uniform across models. It is large for llama-3.3-70b (−27% prompt, −24% total tokens) and qwen3.6-36b (−33%, −31%), which run about four rounds in which raw validator and reasoner logs accumulate; small for qwen3.8-27b-thinking and qwen3.8-flash-next (about −5%); and reversed for gemma4-26b-thinking, where Ours uses about 17% more tokens than B2. Verbalization thus delivers diagnostic cues more concisely where raw logs are long, but this is not a general property.

2. **Total Token Economy and Latency.** 
   Ours requires 14.9% fewer total tokens per trajectory than B2 (13,784 vs. 16,204 tokens), at a statistically indistinguishable SSR (Observation 3 above). We do not compare convergence speed: the difference in rounds to success (1.76 vs. 1.80) is negligible and is computed over different sets of solved tasks. Ours is, however, slower than B2 in wall-clock time (115.9 s vs. 97.5 s, about +19%), so the token saving does not translate into a latency saving.

3. **Inefficiency of Unassisted Self-Refinement.** 
   S1 consumes the highest volume of resources (23,476 total tokens, 204.6 s elapsed) while yielding the lowest BTSR (52.3%). This is consistent with the trajectory evidence in Observation 1: without objective constraint verification, 33% of runs that had reached a conforming solution drifted away from it, so additional rounds degrade rather than refine the answer.
