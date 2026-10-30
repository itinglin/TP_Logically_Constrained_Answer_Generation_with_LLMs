"""One-time, offline snapshot for the 2026-10-30 14:00 discussion.

Does not modify original experiment files or send any API requests.
"""
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import csv
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
FROZEN = Path('/private/tmp/component-ablation-run-db151fd')
sys.path.insert(0, str(FROZEN))
from loop_pipeline.experiments.component_ablation_analysis import read_sessions, collect, metric_row

MODELS = ['qwen3.8-27b-thinking', 'qwen3.8-flash-next', 'qwen3.6-36b',
          'llama-3.3-70b', 'gemma4-26b-thinking']
VARIANTS = ['B1', 'S1', 'B1.5', 'B2', 'Ours']
now = datetime.now(ZoneInfo('Europe/Berlin'))
incoming = next((ROOT / 'component_ablation_results/incoming').glob('*/run.json')).parent
own = next((ROOT / 'component_ablation_results/liu-xi').glob('*/run.json')).parent
sessions = read_sessions([incoming, own])
cells = collect(sessions)


def write_json(name, value):
    with (OUT / name).open('x', encoding='utf-8') as f:
        json.dump(value, f, indent=2, ensure_ascii=False)
        f.write('\n')


def write_csv(name, rows):
    with (OUT / name).open('x', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False, sort_keys=True)
                             if isinstance(v, (dict, list)) else v for k, v in row.items()})


cohorts = {
    'four_models_three_repetitions': [c for c in cells if c['model'] != 'gemma4-26b-thinking'],
    'five_models_repetition_1': [c for c in cells if c['repetition'] == 1],
}
tables = {}
diagnostics = []
regressions = []
for cohort, subset in cohorts.items():
    if any(c['status'] == 'missing' for c in subset):
        raise RuntimeError(f'{cohort} has unattempted cells; do not report it as an attempted cohort')
    groups = defaultdict(list)
    for c in subset:
        groups[c['model'], c['variant']].append(c)
    metrics = []
    for model in MODELS:
        for variant in VARIANTS:
            group = groups.get((model, variant))
            if not group:
                continue
            m = metric_row(model, variant, 'all' if 'three' in cohort else '1', group)
            observed_s = [c for c in group if c['solvable'] and c['status'] == 'complete']
            observed_u = [c for c in group if not c['solvable'] and c['status'] == 'complete']
            m.update(
                SSR_returned_answers_only=sum(c['outcome'] == 'solved' for c in observed_s) / len(observed_s),
                FRR_returned_answers_only=sum(c['outcome'] == 'unsolvable_wrong' for c in observed_s) / len(observed_s),
                UDR_returned_answers_only=sum(c['outcome'] == 'unsolvable_correct' for c in observed_u) / len(observed_u),
                observed_solvable_n=len(observed_s), observed_unsolvable_n=len(observed_u),
                BTSR=0.5 * (m['SSR'] + m['UDR']),
            )
            metrics.append(m)
            first_s = sum(bool(c['rounds'] and c['rounds'][0].get('conforms'))
                          for c in group if c['solvable']) / m['solvable_n']
            regressed = [c for c in observed_s if c['rounds'][0].get('conforms') and c['outcome'] != 'solved']
            types = Counter('invalid_Turtle' if c['rounds'][-1].get('syntax_valid') == 0
                            else 'false_UNSOLVABLE' if c['outcome'] == 'unsolvable_wrong'
                            else 'parseable_but_invalid_graph' for c in regressed)
            diagnostics.append({'cohort': cohort, 'model': model, 'variant': variant,
                                'SSR_round1': first_s, 'SSR_final': m['SSR'],
                                'SSR_within_trajectory_change': m['SSR'] - first_s,
                                'initially_correct_but_final_incorrect': len(regressed),
                                'regression_types': dict(types)})
            if cohort == 'four_models_three_repetitions' and variant == 'S1':
                for c in regressed:
                    final = c['rounds'][-1]
                    session = own if model == 'llama-3.3-70b' else incoming
                    answer = session / 'models' / model / variant / f"repetition-{c['repetition']:02d}" / c['case_id'] / 'answers' / final['answer_file']
                    regressions.append({'model': model, 'case_id': c['case_id'], 'repetition': c['repetition'],
                                        'final_outcome': c['outcome'], 'final_syntax_valid': final['syntax_valid'],
                                        'final_rule_counts': final['by_rule'], 'answer_file': str(answer),
                                        'answer_excerpt': answer.read_text(encoding='utf-8')[:500]})
    tables[cohort] = metrics
    write_csv(cohort + '.csv', metrics)

progress = []
for model in MODELS:
    group = [c for c in cells if c['model'] == model]
    count = Counter(c['status'] for c in group)
    progress.append({'model': model, 'planned': len(group), 'complete': count['complete'],
                     'execution_error': count['error'], 'not_yet_completed': count['missing']})

errors = []
for cell in cells:
    if cell['status'] != 'error':
        continue
    p = own / 'models' / cell['model'] / cell['variant'] / f"repetition-{cell['repetition']:02d}" / cell['case_id'] / 'result.json'
    r = json.loads(p.read_text())
    error_type = r['error'].split(':', 1)[0]
    errors.append({'model': cell['model'], 'variant': cell['variant'], 'repetition': cell['repetition'],
                   'case_id': cell['case_id'], 'solvable': cell['solvable'], 'error_type': error_type,
                   'classification': '32768-token context limit' if 'ContextWindowExceeded' in r['error'] else error_type,
                   'problem_seconds': r.get('problem_seconds'), 'result_file': str(p)})
write_csv('progress.csv', progress)
write_csv('execution_errors.csv', errors)
write_csv('round1_to_final.csv', diagnostics)
write_csv('self_refinement_regressions.csv', regressions)
write_json('snapshot_index.json', {
    'snapshot_time_Berlin': now.isoformat(),
    'contract_id': next(iter(sessions.values()))[1]['contract_id'],
    'source_sessions': [str(p) for p, _ in sessions.values()],
    'cells': [{k: c[k] for k in ('model', 'variant', 'repetition', 'case_id', 'difficulty', 'solvable', 'status', 'outcome')}
              for c in cells],
})
write_json('metrics.json', {'snapshot_time_Berlin': now.isoformat(), 'progress': progress,
                           'cohorts': tables, 'errors': errors,
                           'metric_policy': 'Executed API failures remain in planned denominators; pending cells are excluded by cohort selection. Returned-answer-only rates are sensitivity summaries, not the primary rates.',
                           'UDR-R': None, 'UDR-R_status': 'pending validated taxonomy and ground-truth reason scoring'})


def matrix(cohort, metric):
    metrics = tables[cohort]
    lookup = {(r['model'], r['variant']): r for r in metrics}
    lines = ['| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours |', '|---|---:|---:|---:|---:|---:|']
    for model in MODELS:
        if (model, 'B1') in lookup:
            lines.append('| ' + model + ' | ' + ' | '.join(f"{lookup[model, v][metric]*100:.1f}%" for v in VARIANTS) + ' |')
    return '\n'.join(lines)


counts = Counter(c['status'] for c in cells)
lines = [
    '# Component Ablation: Results for the 2 p.m. Discussion', '',
    f"Snapshot: {now:%Y-%m-%d %H:%M:%S} (Europe/Berlin). Experiment code: db151fd. We used three independent repetitions, not verified controlled API seeds.", '',
    '## Where we are', '',
    f"We have enough results to start putting the summary together. Of 2,250 planned trajectories, {counts['complete']} are complete, {counts['error']} have execution errors, and {counts['missing']} are unfinished. All three Qwen models are done. Llama has attempted all 450 trajectories, with two context-limit errors. Gemma is still running.", '',
    '| Model | Complete | Execution errors | Unfinished |', '|---|---:|---:|---:|',
    *[f"| {p['model']} | {p['complete']} | {p['execution_error']} | {p['not_yet_completed']} |" for p in progress], '',
    'This is a saved snapshot, not a live progress page. One trajectory is one model/problem/variant/repetition run and can contain several model calls.', '',
    'At around 12:58, Gemma had 219 trajectories left. Its overall average was about 129 seconds per trajectory, suggesting roughly another 7.9 hours. The latest 50 averaged about 209 seconds, so the estimate could move quite a bit. It will not finish all three repetitions by 2 p.m. We will let it continue with the frozen settings rather than change the rounds, temperature, prompts, or problems to meet the deadline.', '',
    '## What we can use at 2 p.m.', '',
    '1. **Four models with all three repetitions.** Use the three Qwen models and Llama on all 30 problems. Each model/variant has 90 planned trajectories: 45 solvable and 45 unsolvable. Keep Llama\'s two execution errors visible and in the planned denominators.',
    '2. **All five models using repetition 1 only.** Everyone has attempted the same 30 problems in this repetition. Each model/variant has 15 solvable and 15 unsolvable tasks. Gemma has two timeouts, which we list separately. This is a provisional comparison, not a replacement for the planned three-repetition analysis.', '',
    'We do not count unfinished Gemma jobs as wrong model answers, and we do not mix its partly completed second repetition into the main comparison because the difficulty mix would be uneven.', '',
    'SSR is the share of solvable tasks with a valid final solution. FRR is the share of solvable tasks falsely answered UNSOLVABLE. UDR is the share of unsolvable tasks correctly answered UNSOLVABLE. We score the last answer, not the best answer seen along the way.', '',
    '## Four models, three repetitions: SSR', '', matrix('four_models_three_repetitions', 'SSR'), '',
    '## Four models, three repetitions: UDR', '', matrix('four_models_three_repetitions', 'UDR'), '',
    '## Four models, three repetitions: FRR', '', matrix('four_models_three_repetitions', 'FRR'), '',
    '## All five models, repetition 1: SSR', '', matrix('five_models_repetition_1', 'SSR'), '',
    'For Gemma, Raw and Ours each solve 14/15 solvable tasks. B1 solves 6/15 and S1 solves 9/15. Minimal and Raw each have one timeout. A timeout is an execution failure; it does not prove that the model would have given a logically wrong answer.', '',
    '## What the results are telling us so far', '',
    '- **Feedback helps Llama solve more problems.** Its SSR rises from 20.0% with B1 to 64.4% with Raw and 66.7% with Ours. But Ours is only one successful task ahead of Raw: 30/45 versus 29/45. That is not enough to claim a stable verbalizer advantage. We also need to show UDR: Ours gets 8.9%, compared with 22.2% for Raw.',
    '- **The strong Qwen model is already near the ceiling.** B1 solves 44/45 solvable tasks. Raw and Ours both reach 100% SSR and UDR. That supports a ceiling-effect interpretation, but it does not separate the two feedback formats.',
    '- **Detailed feedback is not the winner for every model.** Qwen Flash gets 80.0% SSR with Minimal, above Raw at 68.9% and Ours at 66.7%. Qwen3.6 also does not show a general advantage for Ours. We should describe the effects as model-dependent.',
    '- **S1 has a serious output-format issue.** Qwen thinking has 21 solvable trajectories that start with a correct answer and end with an invalid one. All 21 final answers fail Turtle parsing; some give a written review or a table instead of a graph. Within S1, SSR falls from 95.6% on its own first answers to 48.9% on the final answers. That is evidence of format regression, not proof that self-review makes logical reasoning worse.',
    '- First answers are independently sampled across variants, not shared outputs. Some cross-variant differences therefore include sampling noise. round1_to_final.csv also shows how each variant changes relative to its own first answers. These are descriptive findings, not significance tests.', '',
    '## How we should handle errors and unfinished tasks', '',
    '- Keep the two Llama S1 context-limit failures and explain the 32K resource limit. Silently truncating history or shortening the prompt would create a different setup. Any revised S1 should be a separately labeled follow-up experiment.',
    '- Keep the two Gemma timeouts. If we retry them, agree on one retry policy, retain the original failures, and record the new attempts separately. Do not overwrite a failure or choose whichever answer looks better. No automatic retries were added to this snapshot.',
    '- The primary rates follow the existing planned-denominator policy: attempted execution failures stay in the denominators and are listed separately. The CSV files also include returned-answer-only rates as an error-sensitivity check, so API problems are not mistaken for logical model errors.',
    '- UDR-R stays pending/null. We do not yet have validated ground-truth reason categories and a reason scorer.',
    '- Original experiment code and outputs are unchanged. The snapshot selects attempted comparison sets instead of using --allow-incomplete to count the unfinished Gemma jobs as failures.', '',
    '## Files in this snapshot', '',
    '- four_models_three_repetitions.csv: four models with three repetitions, primary and returned-answer-only rates, tokens, latency, and stopping counts.',
    '- five_models_repetition_1.csv: all five models using the same first repetition, with metrics and error counts.',
    '- round1_to_final.csv: each variant\'s first-to-final changes and regression counts.',
    '- self_refinement_regressions.csv: S1 regression examples, source paths, and answer excerpts.',
    '- execution_errors.csv: the four execution errors and their source files.',
    '- progress.csv, metrics.json, and snapshot_index.json: saved progress, machine-readable metrics, and task-level snapshot statuses.',
    '- format_and_length_diagnostics.csv: output truncation and nonstandard infeasibility keywords.',
    '- keyword_normalization_sensitivity.csv: explicitly secondary keyword sensitivity results.',
    '- build_summary.py and check_output_format.py: offline analysis scripts, reusing the frozen metric implementation without model requests.', '',
    'For the 2 p.m. discussion, use the four-model, three-repetition tables and the separate five-model, first-repetition view. Once Gemma finishes, replace the provisional view with the full five-model analysis.',
]
with (OUT / 'summary.md').open('x', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')
print('REPORT', OUT / 'summary.md')
print('SNAPSHOT', now.isoformat(), dict(counts))
print('COHORTS', {name: len(rows) for name, rows in tables.items()})
