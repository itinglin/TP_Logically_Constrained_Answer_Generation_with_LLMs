"""Build the completed study report offline; never calls a model or changes source data."""
import argparse
from collections import Counter, defaultdict
import copy
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
from zoneinfo import ZoneInfo
from feedback_gain import compute_gains, gain_payload, render_section

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'loop_pipeline' / 'answer_generation.py').is_file())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', nargs='+', type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--code-root', type=Path, default=ROOT)
    args = parser.parse_args()
    sys.path.insert(0, str(args.code_root.resolve()))
    from loop_pipeline.experiments.component_ablation import MODELS, VARIANTS, cell_path
    from loop_pipeline.experiments.component_ablation_analysis import collect, metric_row, read_sessions, report
    from keyword_sensitivity import rescore_rounds, unsolvable_variant

    sessions = read_sessions(args.inputs)
    cells = collect(sessions)
    counts = Counter(c['status'] for c in cells)
    if len(cells) != 2250 or counts['missing'] or {c['model'] for c in cells} != set(MODELS):
        raise ValueError('The final report requires all 2,250 attempted trajectories and all five models')
    for folder, run in sessions.values():
        finished = json.loads((folder / 'finished.json').read_text())
        if finished['status'] not in ('complete', 'complete_with_errors'):
            raise ValueError(f'Session has not finished: {folder}')
        errors = sum(c['status'] == 'error' for c in cells if c['model'] in run['models'])
        if errors != finished['failed_trajectories']:
            raise ValueError(f'Completion marker error count differs: {folder}')

    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    # The script may already be here; every generated file uses exclusive creation.
    if any(p.name != Path(__file__).name for p in out.iterdir()):
        raise FileExistsError('Choose a new output folder, or one containing only build_report.py')
    generated = datetime.now(ZoneInfo('Europe/Berlin')).isoformat()
    contract = next(iter(sessions.values()))[1]['contract']
    owners = {model: (folder, run) for folder, run in sessions.values() for model in run['models']}

    def relative(path):
        try:
            return str(path.resolve().relative_to(ROOT))
        except ValueError:
            return str(path.resolve())

    def directory(c):
        return cell_path(owners[c['model']][0], c['model'], c['variant'], c['repetition'], c['case_id'])

    def write_json(name, value):
        with (out / name).open('x', encoding='utf-8') as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write('\n')

    def write_csv(name, rows):
        with (out / name).open('x', encoding='utf-8-sig', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows({k: json.dumps(v, sort_keys=True, ensure_ascii=False)
                             if isinstance(v, (dict, list)) else v for k, v in row.items()} for row in rows)

    official = report(args.inputs, out / 'standard_report', allow_incomplete=True)
    metrics = []
    diagnostics = []
    regressions = []
    format_rows = []
    secondary = []
    for model in MODELS:
        for variant in VARIANTS:
            group = [c for c in cells if (c['model'], c['variant']) == (model, variant)]
            m = metric_row(model, variant, 'all', group)
            returned_s = [c for c in group if c['solvable'] and c['status'] == 'complete']
            returned_u = [c for c in group if not c['solvable'] and c['status'] == 'complete']
            m.update(
                observed_solvable_n=len(returned_s), observed_unsolvable_n=len(returned_u),
                SSR_returned_answers_only=sum(c['outcome'] == 'solved' for c in returned_s) / len(returned_s),
                FRR_returned_answers_only=sum(c['outcome'] == 'unsolvable_wrong' for c in returned_s) / len(returned_s),
                UDR_returned_answers_only=sum(c['outcome'] == 'unsolvable_correct' for c in returned_u) / len(returned_u),
                BTSR=(m['SSR'] + m['UDR']) / 2,
                errors_solvable=sum(c['status'] == 'error' and c['solvable'] for c in group),
                errors_unsolvable=sum(c['status'] == 'error' and not c['solvable'] for c in group),
            )
            m['BTSR_returned_answers_only'] = (m['SSR_returned_answers_only'] + m['UDR_returned_answers_only']) / 2
            metrics.append(m)
            # Deferred, unvalidated S1 records from failed trajectories cannot establish round-1 correctness.
            first_s = sum(c['status'] == 'complete' and bool(c['rounds'][0].get('conforms'))
                          for c in group if c['solvable']) / m['solvable_n']
            regressed = [c for c in returned_s if c['rounds'][0].get('conforms') and c['outcome'] != 'solved']
            types = Counter('invalid_Turtle' if c['rounds'][-1].get('syntax_valid') == 0
                            else 'false_UNSOLVABLE' if c['outcome'] == 'unsolvable_wrong'
                            else 'parseable_but_invalid_graph' for c in regressed)
            diagnostics.append({'model': model, 'variant': variant, 'SSR_round1': first_s,
                                'SSR_final': m['SSR'], 'SSR_within_trajectory_change': m['SSR'] - first_s,
                                'initially_correct_but_final_incorrect': len(regressed), 'regression_types': dict(types)})
            if variant == 'S1':
                for c in regressed:
                    final = c['rounds'][-1]
                    answer = directory(c) / 'answers' / final['answer_file']
                    regressions.append({'model': model, 'case_id': c['case_id'], 'repetition': c['repetition'],
                                        'final_outcome': c['outcome'], 'final_syntax_valid': final.get('syntax_valid'),
                                        'final_rule_counts': final.get('by_rule'), 'answer_file': relative(answer),
                                        'answer_excerpt': answer.read_text(encoding='utf-8')[:500]})
            words, length = Counter(), Counter()
            normalized = []
            cut_count = 0
            for c in group:
                clone = copy.copy(c)
                if c['status'] == 'complete':
                    final = c['rounds'][-1]
                    answers = directory(c) / 'answers'
                    if final.get('finish_reason') == 'length':
                        length[f"{'solvable' if c['solvable'] else 'unsolvable'}_{final.get('completion_tokens')}_tokens"] += 1
                    if not c['solvable'] and not final.get('unsolvable'):
                        word = unsolvable_variant((answers / final['answer_file']).read_text(encoding='utf-8'))
                        if word:
                            words[word] += 1
                    rounds, word = rescore_rounds(c['rounds'], answers)
                    if word:
                        cut_count += 1
                        clone.update(rounds=rounds, outcome=rounds[-1]['outcome'], problem_seconds=rounds[-1]['problem_seconds'])
                normalized.append(clone)
            sensitivity = metric_row(model, variant, 'all', normalized)
            format_rows.append({'model': model, 'variant': variant, 'final_length_finish_count': sum(length.values()),
                                'length_details': dict(length), 'unsolvable_cases_with_unrecognized_final_prefix': sum(words.values()),
                                'unrecognized_words': dict(words)})
            secondary.append({'model': model, 'variant': variant, 'counterfactual_cut_trajectories': cut_count,
                              **{f'{prefix}_{key}': source[key] for key in ('SSR', 'FRR', 'UDR')
                                 for prefix, source in [('strict', m), ('normalized', sensitivity)]},
                              'role': 'post_hoc_keyword_sensitivity_only_not_primary_not_reason_validation'})

    progress, errors, trajectories, round_rows, violations = [], [], [], [], []
    for model in MODELS:
        status = Counter(c['status'] for c in cells if c['model'] == model)
        progress.append({'model': model, 'planned': 450, 'complete': status['complete'],
                         'execution_error': status['error'], 'not_yet_completed': status['missing']})
    for c in cells:
        identity = {key: c[key] for key in ('model', 'variant', 'repetition', 'seed', 'seed_label', 'case_id', 'difficulty', 'solvable')}
        source = directory(c)
        result = json.loads((source / 'result.json').read_text())
        trajectories.append({**identity, 'status': c['status'], 'outcome': c['outcome'],
                             'recorded_rounds': len(c['rounds']), 'problem_seconds': c['problem_seconds'],
                             'stop_reason': c['rounds'][-1]['stop_reason'] if c['status'] == 'complete' else 'execution_error',
                             'result_file': relative(source / 'result.json')})
        if c['status'] == 'error':
            error = result['error']
            category = ('context_limit' if 'ContextWindowExceeded' in error else 'queue_timeout' if 'queue timeout' in error
                        else 'request_timeout' if 'APITimeout' in error else error.split(':', 1)[0])
            errors.append({**identity, 'error_type': error.split(':', 1)[0], 'classification': category,
                           'problem_seconds': c['problem_seconds'], 'result_file': relative(source / 'result.json')})
        for r in c['rounds']:
            fields = ('round', 'round_outcome', 'outcome', 'conforms', 'syntax_valid', 'unsolvable', 'final',
                      'n_violations', 'by_rule', 'by_source', 'prompt_tokens', 'completion_tokens',
                      'total_tokens', 'llm_seconds', 'elapsed_seconds', 'finish_reason', 'stop_reason',
                      'evaluation_deferred', 'response_id', 'served_model', 'system_fingerprint')
            round_rows.append({**identity, 'trajectory_status': c['status'], **{k: r.get(k) for k in fields},
                               'answer_file': relative(source / 'answers' / r['answer_file'])})
            violation_counts = Counter((v.get('source'), v.get('rule')) for v in r.get('violations') or [])
            for (violation_source, rule), n in violation_counts.items():
                violations.append({**identity, 'round': r['round'], 'trajectory_status': c['status'],
                                   'source': violation_source, 'rule': rule, 'violation_count': n})

    macro = []
    for variant in VARIANTS:
        group = [r for r in metrics if r['variant'] == variant]
        macro.append({'variant': variant, 'model_count': len(group),
                      **{key: sum(r[key] for r in group) / len(group) for key in
                         ('SSR', 'FRR', 'UDR', 'BTSR', 'SSR_returned_answers_only', 'FRR_returned_answers_only',
                          'UDR_returned_answers_only', 'BTSR_returned_answers_only')},
                      'execution_errors': sum(r['errors'] for r in group)})
    gains = compute_gains(metrics)
    write_json('accuracy_gain.json', gain_payload(gains))
    for name, rows in [('five_models_three_repetitions.csv', metrics), ('macro_averages.csv', macro),
                       ('accuracy_gain.csv', gains),
                       ('progress.csv', progress), ('execution_errors.csv', errors), ('trajectories.csv', trajectories),
                       ('round_outcomes.csv', round_rows), ('violations.csv', violations),
                       ('round1_to_final.csv', diagnostics), ('self_refinement_regressions.csv', regressions),
                       ('format_and_length_diagnostics.csv', format_rows), ('keyword_normalization_sensitivity.csv', secondary)]:
        write_csv(name, rows)
    sources = [{'session_id': run['session_id'], 'path': relative(folder), 'models': run['models'],
                'finished': json.loads((folder / 'finished.json').read_text())} for folder, run in sessions.values()]
    write_json('snapshot_index.json', {'generated_at_Berlin': generated, 'contract_id': next(iter(sessions.values()))[1]['contract_id'],
                                      'source_sessions': sources, 'cells': trajectories})
    write_json('metrics.json', {'generated_at_Berlin': generated, 'contract': contract, 'progress': progress,
                               'metrics': metrics, 'macro_averages': macro, 'errors': errors,
                               'metric_policy': 'All planned denominators; execution errors receive no success credit and remain separately labeled. No missing jobs, retries, or best-of-round selection.',
                               'UDR-R': None, 'UDR-R_status': 'pending validated taxonomy and ground-truth reason scoring'})

    def matrix(metric):
        lookup = {(r['model'], r['variant']): r for r in metrics}
        return '\n'.join(['| Model | B1 | S1 | B1.5 Minimal | B2 Raw | Ours Detailed |',
                          '|---|---:|---:|---:|---:|---:|'] +
                         ['| ' + model + ' | ' + ' | '.join(f"{lookup[model,v][metric]*100:.1f}%" for v in VARIANTS) + ' |' for model in MODELS])

    best = max(macro, key=lambda r: r['BTSR'])
    best_returned = max(macro, key=lambda r: r['BTSR_returned_answers_only'])
    lines = ['# Component Ablation: Full Results', '', f'Updated: {generated}.', '',
             '## Run status', '',
             f"All 2,250 planned trajectories have been attempted: {counts['complete']:,} completed normally, {counts['error']} ended with execution errors, and none are pending. The final session finished on 30 October 2026 at 22:37 Europe/Berlin. No failed tasks have been rerun.", '',
             '| Model | Complete | Execution errors | Pending |', '|---|---:|---:|---:|',
             *[f"| {r['model']} | {r['complete']} | {r['execution_error']} | 0 |" for r in progress], '',
             '## Comparison setup', '',
             'The main tables now include all five models and all three independent repetitions on the same 30 held-out problems. Each model/variant has 90 planned trajectories: 45 solvable and 45 unsolvable. Repetition labels 17/29/43 are not verified controlled API seeds; submitted seeds were null.', '',
             'B1 generates once without feedback. S1 uses self-review for up to five generations, with no checker signals or checker-based early stopping. B1.5, B2, and Ours use minimal, raw, and detailed external feedback, respectively, for up to five generations. All variants stop immediately on the strict UNSOLVABLE keyword; external-feedback variants also stop on checker success. The last answer is scored.', '',
             'SSR measures valid final solutions on solvable tasks; FRR measures false UNSOLVABLE answers on solvable tasks; UDR measures strict UNSOLVABLE recognition on unsolvable tasks. Attempted execution failures stay in planned denominators, receive no success credit, and are reported separately. They are not evidence of logical mistakes. UDR-R remains pending/null because no validated ground-truth reason taxonomy and scorer are available.', '',
             '## All five models, three repetitions: SSR', '', matrix('SSR'), '',
             '## All five models, three repetitions: UDR', '', matrix('UDR'), '',
             '## All five models, three repetitions: FRR', '', matrix('FRR'), '',
             '## Is one feedback type best overall?', '',
             'For a descriptive overall score, we report balanced task success (BTSR) = (SSR + UDR) / 2, then give each model equal weight. This is a supplementary summary; it does not replace the planned separate SSR, FRR, and UDR measures. FRR is shown separately rather than counted twice in the overall score.', '',
             '| Variant | Mean SSR | Mean UDR | Mean FRR | Mean BTSR | BTSR, returned answers only | Execution errors |',
             '|---|---:|---:|---:|---:|---:|---:|',
             *[f"| {r['variant']} | {r['SSR']*100:.1f}% | {r['UDR']*100:.1f}% | {r['FRR']*100:.1f}% | {r['BTSR']*100:.1f}% | {r['BTSR_returned_answers_only']*100:.1f}% | {r['execution_errors']} |" for r in macro], '',
             f"**{best['variant']} has the highest average BTSR in the full five-model results ({best['BTSR']*100:.1f}%).** The returned-answer-only check ranks {best_returned['variant']} highest ({best_returned['BTSR_returned_answers_only']*100:.1f}%). These are descriptive rankings, not evidence of a statistically significant or universal advantage. The earlier four-model snapshot should not be presented as the final five-model ranking.", '',
             render_section(gains), '',
             '## Model-level findings', '',
             '- **Llama benefits from external feedback.** SSR rises from 20.0% with B1 to 64.4% with Raw and 66.7% with Ours. Ours is only one successful task ahead of Raw (30/45 versus 29/45), while its UDR is lower (8.9% versus 22.2%).',
             '- **Qwen thinking is near the ceiling with external feedback.** Raw and Ours both reach 100% SSR and UDR, so these results do not distinguish their feedback formats.',
             '- **Gemma strongly favors informative external feedback.** Raw solves 42/45 planned solvable tasks (93.3% SSR), compared with 38/45 for Ours (84.4%), 25/45 for S1 (55.6%), 20/45 for Minimal (44.4%), and 19/45 for B1 (42.2%). Raw has three execution errors on solvable tasks; all 42 returned solvable answers pass. The overall ranking changes when these full Gemma results are included.',
             '- **The best feedback depends on the model and the metric.** Qwen Flash has its highest SSR with Minimal (80.0%); Qwen3.6 also has its highest SSR with Minimal (46.7%). Use the full tables when discussing Gemma, rather than its provisional first repetition.',
             '- **Self-review can lose the required answer format.** Qwen thinking has 21 solvable trajectories that begin with a correct graph and end in a Turtle parse failure. Its S1 SSR drops from 95.6% on its own first answers to 48.9% on its final answers. This does not establish that self-review worsens logical reasoning.', '',
             '## Execution errors and sensitivity checks', '',
             *[f"- {model}: " + ', '.join(f'{n} {category}' for category, n in sorted(Counter(e['classification'] for e in errors if e['model'] == model).items())) + '.' for model in MODELS if any(e['model'] == model for e in errors)], '',
             'The CSV tables include returned-answer-only rates alongside the primary planned-denominator rates. Excluding errors changes denominators and can introduce selection bias, so that view is a sensitivity check, not a replacement primary analysis. Context limits, queue failures, and timeouts stay distinct from model-answer failures. Request usage without a server response is unknown; recorded tokens and latency include available partial rounds.', '',
             '## Output-format and interpretation limits', '',
             '- Qwen Flash often reaches the 4,096-token output limit: final length stops occur in 19/90 B1, 23/90 S1, 11/90 Minimal, 18/90 Raw, and 18/90 Ours trajectories. Truncation is part of what the end-to-end scores measure.',
             '- Qwen3.6 S1 has 26 unsolvable trajectories whose final answers start with an unrecognized prefix such as UNSATISFIABLE or a misspelling. These are repeated trajectories, not 26 distinct problems. Strict UDR includes keyword compliance as well as recognizing infeasibility.',
             '- keyword_normalization_sensitivity.csv applies Eden\'s broad E4 prefix rule only as a post-hoc counterfactual: it cuts each complete trajectory at its first recognized nonstandard prefix. Original answers, stopping history, and primary metrics are unchanged. It does not validate reasons or provide UDR-R.',
             '- S1\'s self-review prompt does not repeat the explicit full-Turtle reminder used in external-feedback templates. A standardized format reminder would be a separate follow-up experiment.',
             '- Initial answers are independently sampled across variants. Round-one differences include sampling noise; round1_to_final.csv tracks changes within each trajectory. No significance tests have been performed. Three repetitions of the same 30 problems are not 90 independent problems.', '',
             '## Files and provenance', '',
             '- five_models_three_repetitions.csv and metrics.json: full primary metrics plus error-sensitivity rates, recorded tokens, latency, and stopping counts.',
             '- macro_averages.csv: equal-model averages and balanced task success.',
             '- accuracy_gain.csv and accuracy_gain.json: descriptive percentage-point gains against B1, S1, and Minimal; computed by feedback_gain.py.',
             '- standard_report/: output from the existing frozen report function, including per-repetition metrics.',
             '- progress.csv, execution_errors.csv, trajectories.csv, and snapshot_index.json: completion status, errors, and source references.',
             '- round_outcomes.csv and violations.csv: recorded round outcomes, token/latency fields, and violation counts by source/rule. Full violation messages remain in the original stats.jsonl files. Unevaluated partial S1 generations retain null evaluation fields.',
             '- round1_to_final.csv, self_refinement_regressions.csv, format_and_length_diagnostics.csv, and keyword_normalization_sensitivity.csv: diagnostic evidence.',
             '- build_report.py, reproduce.md, analysis_provenance.json, and artifact_checksums.json: offline reproduction instructions and integrity checks.', '',
             f"Frozen experiment commit: `{contract['git_commit']}`. Dataset: `{contract['dataset_id']}`. Dataset SHA-256: `{contract['dataset_sha256']}`. Both source sessions passed the existing provenance, identity, prompt-consistency, and round-log checksum checks.", '',
             'The earlier deadline snapshot remains unchanged on experiment/component-ablation at component_ablation_results/0261030_1400/. This folder is the full-study publication. No inference calls, prompt changes, retries, or raw-output edits were made to produce it.', '']
    (out / 'summary.md').open('x', encoding='utf-8').write('\n'.join(lines))
    inputs = ' '.join(relative(Path(p)) for p in args.inputs)
    script = relative(Path(__file__))
    (out / 'reproduce.md').open('x', encoding='utf-8').write(
        '# Reproduce the analysis offline\n\nFrom the repository root with Python 3.11+ and requirements installed:\n\n```bash\n'
        'python loop_pipeline/results/2026-10-30_component_ablation/analysis/prepare_sessions.py\n'
        f'python {script} {inputs} --out loop_pipeline/results/2026-10-30_component_ablation/.rebuilt\n'
        '```\n\nDestinations must be new. Restored working sessions are ignored by Git. '
        'Original source archives are in `../raw/xi/` and `../raw/zheng/`; restoration verifies their hashes. '
        'The report verifies original contract identities and stats checksums. No API key or inference is needed.\n\n'
        'The current publishing checkout is sufficient for analysis. For exact historical code, add '
        '`--code-root /path/to/a/checkout/of/db151fd`. The recorded inference commit remains db151fd. '
        'The local keyword-sensitivity helper copies Eden\'s E4 functions unchanged, without requiring unrelated baseline results.\n\n'
        'To merge the two restored sessions and run only the standard report:\n\n```bash\n'
        'python loop_pipeline/experiments/component_ablation_analysis.py merge '
        'loop_pipeline/results/2026-10-30_component_ablation/.sessions/xi '
        'loop_pipeline/results/2026-10-30_component_ablation/.sessions/zheng '
        '--out component_ablation_results/merged_publication\n'
        'python loop_pipeline/experiments/component_ablation_analysis.py report '
        'component_ablation_results/merged_publication --out component_ablation_results/standard_rebuilt --allow-incomplete\n'
        '```\n\n`--allow-incomplete` explicitly permits the 17 recorded execution errors; there are zero missing jobs. '
        'Errors stay in planned denominators. Full source messages remain in the restored stats logs; the CSV contains violation counts.\n\n'
        'Focused offline checks:\n\n```bash\n'
        'python -m pytest -q tests/test_component_ablation.py tests/test_tiered_pipeline.py\n'
        'python -m unittest discover -s loop_pipeline/results/2026-10-30_component_ablation/analysis -p test_feedback_gain.py\n'
        '```\n')
    write_json('analysis_provenance.json', {
        'code_root_used': str(args.code_root.resolve()),
        'analysis_source_sha256': {name: hashlib.sha256((args.code_root / name).read_bytes()).hexdigest()
                                  for name in ('loop_pipeline/experiments/component_ablation_analysis.py',
                                               'loop_pipeline/experiments/component_ablation.py')},
        'report_builder_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'keyword_sensitivity_sha256': hashlib.sha256((Path(__file__).parent / 'keyword_sensitivity.py').read_bytes()).hexdigest(),
        'feedback_gain_sha256': hashlib.sha256((Path(__file__).parent / 'feedback_gain.py').read_bytes()).hexdigest(),
        'experiment_commit': contract['git_commit'], 'inference_calls': 0,
    })
    write_json('artifact_checksums.json', {
        str(p.relative_to(out)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(out.rglob('*')) if p.is_file()
    })
    print(json.dumps({'counts': dict(counts), 'macro': macro, 'output': str(out)}, indent=2))


if __name__ == '__main__':
    main()
