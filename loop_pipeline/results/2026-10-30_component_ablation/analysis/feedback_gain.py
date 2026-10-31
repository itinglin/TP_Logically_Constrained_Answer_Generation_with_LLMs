"""Descriptive accuracy differences from saved study metrics; no inference or rescoring."""
import argparse
from collections import defaultdict
import csv
import json
import math
from pathlib import Path

VARIANTS = ('B1', 'S1', 'B1.5', 'B2', 'Ours')
LABELS = {'S1': 'S1 Self-review', 'B1.5': 'B1.5 Minimal', 'B2': 'B2 Raw', 'Ours': 'Ours Detailed'}
COMPARISONS = [('B1', VARIANTS[1:]), ('S1', VARIANTS[2:]), ('B1.5', VARIANTS[3:])]
METRICS = ('SSR', 'UDR', 'BTSR', 'SSR_returned_answers_only', 'BTSR_returned_answers_only')


def compute_gains(metrics):
    groups = defaultdict(dict)
    for row in metrics:
        if row['variant'] in groups[row['model']]:
            raise ValueError('Expected one pooled metric row per model and variant')
        groups[row['model']][row['variant']] = row
    if not groups or any(set(group) != set(VARIANTS) for group in groups.values()):
        raise ValueError('All five variants are required for every model')
    result = []
    for model, group in groups.items():
        for baseline, variants in COMPARISONS:
            for variant in variants:
                row = {'aggregation': 'model', 'model': model, 'variant': variant, 'baseline': baseline,
                       'model_count': 1, 'unit': 'percentage_points'}
                for key in METRICS:
                    row[key] = group[variant][key]
                    row[f'baseline_{key}'] = group[baseline][key]
                    row[f'{key}_gain_pp'] = 100 * (row[key] - row[f'baseline_{key}'])
                result.append(row)
    for baseline, variants in COMPARISONS:
        for variant in variants:
            members = [r for r in result if r['aggregation'] == 'model'
                       and r['baseline'] == baseline and r['variant'] == variant]
            row = {'aggregation': 'equal_model_macro', 'model': 'all_models', 'variant': variant,
                   'baseline': baseline, 'model_count': len(groups), 'unit': 'percentage_points'}
            for key in METRICS:
                row[key] = math.fsum(r[key] for r in members) / len(members)
                row[f'baseline_{key}'] = math.fsum(r[f'baseline_{key}'] for r in members) / len(members)
                row[f'{key}_gain_pp'] = math.fsum(r[f'{key}_gain_pp'] for r in members) / len(members)
            result.append(row)
    return result


def render_section(gains):
    macro = {(r['baseline'], r['variant']): r for r in gains if r['aggregation'] == 'equal_model_macro'}
    lines = ['## Accuracy gain by feedback type', '',
             'This supplementary indicator describes improvement over an explicit baseline. For solvable tasks, accuracy means SSR; for the combined solvable/unsolvable evaluation, use BTSR = (SSR + UDR) / 2. These measures include answer-format compliance and execution reliability, as well as reasoning.', '',
             '**Gain (percentage points) = 100 × (variant rate − baseline rate).** Rates in the formula are fractions from 0 to 1. This is an absolute percentage-point difference, not a relative percent increase. For example, 20% to 30% is +10 pp. Negative values are retained.', '',
             'The table gives each of the five models equal weight and uses all three repetitions with the primary planned denominators. S1 is a self-review control, not an external-feedback type.', '',
             '| Variant | SSR gain vs B1 (pp) | BTSR gain vs B1 (pp) | SSR gain vs S1 (pp) | BTSR gain vs S1 (pp) |',
             '|---|---:|---:|---:|---:|']
    for variant in VARIANTS[1:]:
        b1 = macro['B1', variant]
        s1 = macro.get(('S1', variant))
        lines.append(f"| {LABELS[variant]} | {b1['SSR_gain_pp']:+.1f} | {b1['BTSR_gain_pp']:+.1f} | "
                     + (f"{s1['SSR_gain_pp']:+.1f} | {s1['BTSR_gain_pp']:+.1f}" if s1 else '— | —') + ' |')
    lines += ['', 'SSR gain vs B1 for each model:', '',
              '| Model | S1 (pp) | Minimal (pp) | Raw (pp) | Detailed (pp) |',
              '|---|---:|---:|---:|---:|']
    model_rows = [r for r in gains if r['aggregation'] == 'model' and r['baseline'] == 'B1']
    for model in dict.fromkeys(r['model'] for r in model_rows):
        lookup = {r['variant']: r for r in model_rows if r['model'] == model}
        lines.append('| ' + model + ' | ' + ' | '.join(f"{lookup[v]['SSR_gain_pp']:+.1f}" for v in VARIANTS[1:]) + ' |')
    raw, detailed = macro['B1.5', 'B2'], macro['B1.5', 'Ours']
    lines += ['',
              f"Compared with Minimal, Raw adds {raw['SSR_gain_pp']:+.1f} pp SSR and {raw['BTSR_gain_pp']:+.1f} pp BTSR; Detailed adds {detailed['SSR_gain_pp']:+.1f} pp SSR and {detailed['BTSR_gain_pp']:+.1f} pp BTSR. These comparisons share the external-feedback stopping rules and maximum rounds, so they are useful for discussing the extra diagnostic information.", '',
              '**Interpretation limits:** Compared with B1, the gain includes both the feedback strategy and extra opportunities to generate an answer. Compared with S1, the contrast also includes checker-based early stopping and differences in the format reminder. Initial answers were sampled independently across variants. These are descriptive differences between complete protocols, not an isolated causal effect of feedback, proof of statistical significance, or an improvement per token. Models near 100% also have little room to gain.', '',
              'accuracy_gain.csv / accuracy_gain.json include the model-level and equal-model contrasts against B1, S1, and Minimal, together with returned-answer-only sensitivity gains. Original scores, denominators, and the strict checker are unchanged.', '']
    return '\n'.join(lines)


def gain_payload(gains):
    return {'unit': 'percentage_points', 'definition': '100 * (variant_rate - baseline_rate)',
            'primary_solvable_accuracy': 'SSR', 'supplementary_overall_accuracy': 'BTSR = (SSR + UDR) / 2',
            'aggregation': 'Each model has equal weight; all three repetitions are pooled within each model.',
            'error_policy': 'Primary gains retain execution errors in planned denominators; returned-answer-only gains are sensitivity checks.',
            'interpretation': 'Descriptive protocol differences; B1 contrasts include additional rounds, S1 contrasts include different stopping and format reminders. Not a causal or significance claim.',
            'comparisons': gains}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report-dir', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    folder = args.report_dir
    gains = compute_gains(json.loads((folder / 'metrics.json').read_text())['metrics'])
    for name in ('accuracy_gain.csv', 'accuracy_gain.json'):
        if (folder / name).exists():
            raise FileExistsError(f'{name} already exists; inspect existing derived output before replacing it')
    with (folder / 'accuracy_gain.csv').open('x', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(gains[0]))
        writer.writeheader()
        writer.writerows(gains)
    with (folder / 'accuracy_gain.json').open('x', encoding='utf-8') as stream:
        json.dump(gain_payload(gains), stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    summary = folder / 'summary.md'
    text = summary.read_text(encoding='utf-8')
    if '## Accuracy gain by feedback type' in text:
        raise ValueError('Summary already contains a gain section; inspect it before replacing user edits')
    anchor = '## Model-level findings'
    if text.count(anchor) != 1:
        raise ValueError('Expected exactly one insertion point in summary.md')
    summary.write_text(text.replace(anchor, render_section(gains) + '\n' + anchor, 1), encoding='utf-8')
    print(f'Added {len(gains)} descriptive comparisons to {folder}')


if __name__ == '__main__':
    main()
