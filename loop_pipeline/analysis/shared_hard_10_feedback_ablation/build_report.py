"""Combine explicit Xi/Guotao Hard-10 batches using the existing report format; no API calls."""
from collections import Counter, defaultdict
import csv
import hashlib
import json
import math
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'loop_pipeline'))
from summarize import summarize, round_llm_seconds, table
from results_table import HEADER, experiment_rows, formatted


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_csv(path, rows, fields=None, delimiter=','):
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields or list(rows[0]), delimiter=delimiter)
        writer.writeheader()
        writer.writerows(rows)


def build():
    inputs = json.loads((HERE / 'inputs.json').read_text())
    models = inputs['models']
    modes = ['minimal', 'raw', 'detailed']
    truth, phases = {}, {}
    source_hashes, text_hashes = {}, {}
    for phase, name in inputs['datasets'].items():
        manifest = json.loads((ROOT / name / 'manifest.json').read_text())
        assert sha(ROOT / name / 'instances.csv') == manifest['csv_sha256']
        phases[phase] = manifest['case_ids']
        for case in manifest['cases']:
            assert case['case_id'] not in truth
            truth[case['case_id']] = case['solvable']
        for file in (ROOT / name).iterdir():
            if file.is_file():
                source_hashes[str(file.relative_to(ROOT))] = sha(file)
    assert Counter(truth.values()) == {True: 6, False: 4}
    runs, by_mode, metas = {}, defaultdict(list), defaultdict(list)
    provenance, source_map = [], {}
    for source in inputs['sources']:
        folder = ROOT / source['folder']
        meta = json.loads((folder / 'experiment.json').read_text())
        mode, phase = source['feedback'], source['dataset']
        assert meta['feedback_mode'] == mode
        assert meta['max_rounds'] == 3 and meta['temperature'] == .7
        assert meta['consistency'] == 'shacl' and meta['precheck'] is False
        assert meta['prompt_version'] == 'final_answer_v1'
        assert set(meta['models']) == set(inputs['owners'][source['owner']])
        assert meta['case_ids'] == phases[phase]
        assert meta['finished'] and not meta.get('errors')
        rows = [json.loads(line) for line in (folder / 'stats.jsonl').read_text().splitlines() if line.strip()]
        groups = defaultdict(list)
        for row in rows:
            model, case = row['model'], row['case_id']
            assert model in meta['models'] and case in phases[phase]
            assert row['expected_solvable'] == truth[case] and row['difficulty'] == 'Hard'
            assert row['feedback_mode'] == mode and row['max_rounds'] == 3
            assert row['temperature'] == .7 and row['consistency'] == 'shacl'
            assert not row.get('precheck') and row.get('time_budget_s') is None
            assert row['prompt_version'] == 'final_answer_v1'
            assert (folder / 'answers' / row['answer_file']).is_file()
            groups[model, case].append(row)
        expected = {(model, case) for model in meta['models'] for case in phases[phase]}
        assert set(groups) == expected
        for (model, case), rows in groups.items():
            rows.sort(key=lambda row: row['round'])
            assert len({row['run_id'] for row in rows}) == 1, 'Duplicate attempts require an explicit decision'
            assert [row['round'] for row in rows] == list(range(1, len(rows) + 1)) and len(rows) <= 3
            assert sum(bool(row['final']) for row in rows) == 1 and rows[-1]['final']
            last = rows[-1]
            if last['outcome'] == 'solved':
                assert truth[case] and last['conforms']
            elif last['outcome'] == 'unsolvable_correct':
                assert not truth[case] and last['unsolvable']
            elif last['outcome'] == 'unsolvable_wrong':
                assert truth[case] and last['unsolvable']
            else:
                assert last['outcome'] == 'failed', (model, case, last['outcome'])
            key = (mode, model, case)
            assert key not in runs, 'Overlapping input sources; no automatic latest-run selection'
            runs[key] = rows
            source_map[key] = source
            by_mode[mode].extend(rows)
        for file in (folder / 'problems').glob('*.txt'):
            normalized_hash = hashlib.sha256(file.read_text().encode()).hexdigest()
            assert file.stem not in text_hashes or text_hashes[file.stem] == normalized_hash
            text_hashes[file.stem] = normalized_hash
        for file in folder.rglob('*'):
            if file.is_file():
                source_hashes[str(file.relative_to(ROOT))] = sha(file)
        metas[mode].append(meta)
        provenance.append({**source, 'experiment_id': meta['experiment_id'],
                           'models': meta['models'], 'complete_trajectories': len(groups),
                           'round_records': len([r for rs in groups.values() for r in rs]),
                           'started': meta['started'], 'finished': meta['finished']})
    expected = {(mode, model, case) for mode in modes for model in models for case in truth}
    assert set(runs) == expected and len(runs) == 150
    assert set(text_hashes) == set(truth)
    metrics, trajectories, standard_rows = [], [], []
    for mode in modes:
        ordered_rows = [row for model in models for case in sorted(truth) for row in runs[mode, model, case]]
        model_times = {}
        for model in models:
            values = [meta['model_times'][model] for meta in metas[mode] if model in meta['models']]
            assert len(values) == 2
            model_times[model] = {'batch_seconds': math.fsum(v.get('batch_seconds', v['seconds']) for v in values)}
        derived = {'experiment_id': f'shared_hard10_{mode}_rep1',
                   'note': 'Offline aggregation of two disjoint five-problem batches on two computers, not a new inference run. Model batch e2e s sums the two source batch durations; no common wall-clock duration is reported.',
                   'max_rounds': 3, 'temperature': .7, 'feedback_mode': mode, 'precheck': False,
                   'prompt_version': 'final_answer_v1', 'case_ids': sorted(truth), 'models': models,
                   'model_times': model_times}
        with tempfile.TemporaryDirectory(prefix='shared-hard10-report-') as temporary:
            temp = Path(temporary)
            (temp / 'stats.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in ordered_rows))
            (temp / 'experiment.json').write_text(json.dumps(derived))
            report = summarize(temp)
            standard = experiment_rows(temp, derived)
        report = report.replace('# Experiment ', '# Combined experiment report: ', 1)
        (HERE / f'{mode}_summary.md').write_text(report + '\n')
        standard_rows.extend(standard)
        for model in models:
            records = [runs[mode, model, case] for case in truth]
            sol = [rs for rs in records if rs[0]['expected_solvable']]
            uns = [rs for rs in records if not rs[0]['expected_solvable']]
            solved = sum(rs[-1]['outcome'] == 'solved' for rs in sol)
            detected = sum(rs[-1]['outcome'] == 'unsolvable_correct' for rs in uns)
            rejected = sum(rs[-1]['outcome'] == 'unsolvable_wrong' for rs in sol)
            rounds = [row for rs in records for row in rs]
            metrics.append({'model': model, 'feedback': mode, 'repetition': 1,
                            'complete': 10, 'planned': 10, 'solvable_n': 6, 'unsolvable_n': 4,
                            'solved': solved, 'unsolvable_correct': detected, 'unsolvable_wrong': rejected,
                            'SSR': solved / 6, 'UDR': detected / 4, 'FRR': rejected / 6,
                            'task_accuracy': (solved + detected) / 10, 'UDR_R': 'pending',
                            'recorded_rounds': len(rounds),
                            'prompt_tokens': sum(row.get('prompt_tokens') or 0 for row in rounds),
                            'completion_tokens': sum(row.get('completion_tokens') or 0 for row in rounds),
                            'model_LLM_seconds': round(math.fsum(round_llm_seconds(row) or 0 for row in rounds), 2)})
            for case in sorted(truth):
                rs = runs[mode, model, case]
                last = rs[-1]
                source = source_map[mode, model, case]
                trajectories.append({'owner': source['owner'], 'dataset': source['dataset'],
                                     'model': model, 'feedback': mode, 'repetition': 1, 'case_id': case,
                                     'solvable': truth[case], 'outcome': last['outcome'], 'rounds': len(rs),
                                     'stop_reason': last.get('stop_reason'), 'run_id': last['run_id'],
                                     'source_folder': source['folder'], 'final_answer_file': last['answer_file']})
    overview = []
    for mode in modes:
        group = [row for row in metrics if row['feedback'] == mode]
        solved = sum(row['solved'] for row in group)
        detected = sum(row['unsolvable_correct'] for row in group)
        rejected = sum(row['unsolvable_wrong'] for row in group)
        overview.append({'feedback': mode, 'solved': solved, 'solvable_n': 30,
                         'unsolvable_correct': detected, 'unsolvable_n': 20,
                         'SSR': solved / 30, 'UDR': detected / 20, 'FRR': rejected / 30,
                         'correct': solved + detected, 'planned': 50,
                         'task_accuracy': (solved + detected) / 50})
    write_csv(HERE / 'overall_metrics.csv', overview)
    source_lines = ['# Source experiments', '',
                    'Exact complete source folders used by the shared Hard-10 report. Xi execution commits come from archived plans; Guotao publication commits do not establish the exact execution commit.', '',
                    '| Owner | Dataset | Feedback | Original summary | Execution commit | Publication commit |',
                    '|---|---|---|---|---|---|']
    for source in inputs['sources']:
        relative = '../../' + source['folder'].removeprefix('loop_pipeline/') + '/summary.md'
        source_lines.append(f"| {source['owner']} | {source['dataset']} | {source['feedback']} | [{Path(source['folder']).name}]({relative}) | {source.get('execution_commit', 'not logged')} | {source.get('publication_commit', '-')} |")
    (HERE / 'sources.md').write_text('\n'.join(source_lines) + '\n')
    write_csv(HERE / 'metrics.csv', metrics)
    write_csv(HERE / 'trajectories.csv', trajectories)
    # Match the existing repository table: same headers, rounding, tab separator and decimal commas.
    standard_rows.sort(key=lambda row: models.index(row[0]))
    with (HERE / 'results_table.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(HEADER)
        writer.writerows(formatted(row) for row in standard_rows)
    sections = ['# Shared Hard-10 feedback ablation: Guotao and Xi', '',
                '**150/150 complete trajectories, 0 execution errors.** Five models, ten identical Hard problems per model/feedback (6 solvable, 4 unsolvable), three feedback types, one repetition, at most three rounds including the first answer. Temperature 0.7, SHACL consistency, precheck off, prompt `final_answer_v1`.', '',
                'The three linked summaries use the same five-section renderer as Guotao\'s source reports: case outcomes, per-model metrics and answer format, violation trends, per-round records, and problem timing. Original raw results and source summaries are unchanged.', '',
                '| Model | Feedback | Solvable solved (SSR) | Unsolvable identified (UDR) | False rejection (FRR) | Correct overall | Recorded rounds |',
                '|---|---|---:|---:|---:|---:|---:|']
    for model in models:
        for row in [r for r in metrics if r['model'] == model]:
            sections.append(f"| {model} | {row['feedback']} | {row['solved']}/6 ({row['SSR']:.1%}) | {row['unsolvable_correct']}/4 ({row['UDR']:.1%}) | {row['unsolvable_wrong']}/6 ({row['FRR']:.1%}) | {row['solved']+row['unsolvable_correct']}/10 | {row['recorded_rounds']} |")
    sections += ['', '## Reports in the existing format', '',
                 '- [Minimal baseline](minimal_summary.md)', '- [Raw SHACL](raw_summary.md)', '- [Detailed](detailed_summary.md)', '',
                 'The identical columns, rounding, and tab-delimited decimal-comma CSV format from `loop_pipeline/results_table.py` are also available in [results_table.csv](results_table.csv). Machine-readable rates use standard decimal points in [metrics.csv](metrics.csv); [trajectories.csv](trajectories.csv) links every outcome to its original source folder and final answer.', '',
                 '## Interpretation and timing', '',
                 'Complete means a terminal answer was saved, not necessarily a correct answer. `failed` is a normal model failure after the allowed rounds, not an API failure. SSR counts solved solvable problems; UDR counts correct UNSOLVABLE detection on unsolvable problems; FRR counts false UNSOLVABLE on solvable problems. Failed solvable answers do not automatically count as false rejection. UDR-R remains pending because there is no validated reason taxonomy.', '',
                 'In each detailed report, `model batch e2e s` is the sum of that model\'s two recorded source-batch durations. It is not the elapsed duration of one combined experiment. `model LLM s` sums recorded response latency, including network/server queue time. These runs occurred on separate computers at different times with different concurrency; latency differences should not be interpreted as controlled model-speed effects.', '',
                 'This is one repetition per condition on ten cases. The additional batch was selected after observing the original five; cases were selected by fixed ID/quota rules, without using individual model outcomes. The data support descriptive findings, not a universal-best-feedback claim. The interrupted first Xi attempt is excluded entirely. Different conditions have independently sampled initial answers, so final-score differences do not isolate feedback effects for paired identical first answers.', '',
                 '## Reproduce without inference', '',
                 'From the repository root:', '',
                 '```bash', 'python loop_pipeline/analysis/shared_hard_10_feedback_ablation/build_report.py', '```', '',
                 'The script uses only the twelve source folders listed in `inputs.json`, checks full coverage, unique attempts, matching ground truth and problem text, settings, answer files, and round sequences, then invokes the existing formatter. It does not select the newest run or call any API. Source files are read-only; only the generated files in this report directory are rewritten.', '',
                 'Exact execution commits are recorded in Xi\'s archived plans. Guotao\'s raw logs do not record the execution Git commit or controlled seed, so those details are **not verifiable** from his logs; publication commits are listed separately in `inputs.json`. The logged model IDs, settings, prompts\' version and identical problem texts are verifiable.', '']
    pooled = ['', '## All five models pooled', '',
              '| Feedback | Solvable solved | Unsolvable identified | Correct overall |',
              '|---|---:|---:|---:|']
    for row in overview:
        pooled.append(f"| {row['feedback']} | {row['solved']}/30 ({row['SSR']:.1%}) | {row['unsolvable_correct']}/20 ({row['UDR']:.1%}) | {row['correct']}/50 ({row['task_accuracy']:.1%}) |")
    pooled += ['', 'The two richer-feedback conditions differ by one correct answer out of 50 (Detailed 44, Raw 43). This small descriptive difference does not establish a statistically significant or universal ranking.', '', '## Per model', '']
    sections[6:6] = pooled
    sections += ['[Source experiments and original reports](sources.md).', '']
    (HERE / 'summary.md').write_text('\n'.join(sections))
    verification = {'status': 'passed', 'source_batches': 12, 'models': models, 'problems': sorted(truth),
                    'planned_trajectories': 150, 'complete_trajectories': len(runs), 'execution_errors': 0,
                    'round_records': sum(len(rs) for rs in runs.values()),
                    'duplicate_model_case_feedback_pairs': 0, 'matching_problem_texts': True,
                    'matching_logged_settings': True, 'one_run_id_per_cell': True,
                    'interrupted_attempt_excluded': True, 'inference_calls': 0,
                    'source_hashes': source_hashes, 'provenance': provenance,
                    'renderer_sha256': sha(ROOT / 'loop_pipeline/summarize.py'),
                    'table_formatter_sha256': sha(ROOT / 'loop_pipeline/results_table.py')}
    # Cross-check every Xi total against the independently generated previous combined report.
    xi_file = HERE / inputs['xi_reference']['file']
    with xi_file.open(encoding='utf-8-sig', newline='') as stream:
        for old in csv.DictReader(stream):
            row = next(r for r in metrics if (r['model'], r['feedback']) == (old['model'], old['feedback']))
            for key in ('solved', 'unsolvable_correct', 'unsolvable_wrong', 'recorded_rounds'):
                assert row[key] == int(old[key]), (row['model'], row['feedback'], key)
    verification['xi_totals_match_previous_independent_report'] = True
    (HERE / 'verification.json').write_text(json.dumps(verification, indent=2) + '\n')
    (HERE / 'source_hashes.json').write_text(json.dumps(source_hashes, indent=2) + '\n')
    checksums = {file.name: sha(file) for file in sorted(HERE.iterdir()) if file.is_file() and file.name != 'artifact_checksums.json'}
    (HERE / 'artifact_checksums.json').write_text(json.dumps(checksums, indent=2) + '\n')
    print(json.dumps({k: verification[k] for k in ('status','source_batches','planned_trajectories','complete_trajectories','round_records','execution_errors','inference_calls')}, indent=2))


if __name__ == '__main__':
    build()
