"""Read-only secondary diagnostics; strict primary scores are never replaced."""
from collections import Counter, defaultdict
from pathlib import Path
import copy
import csv
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, '/private/tmp/component-ablation-run-db151fd')
from loop_pipeline.experiments.component_ablation_analysis import read_sessions, collect, metric_row
from loop_pipeline.experiments.e4_analysis import rescore_rounds, unsolvable_variant

incoming = next((ROOT / 'component_ablation_results/incoming').glob('*/run.json')).parent
own = next((ROOT / 'component_ablation_results/liu-xi').glob('*/run.json')).parent
cells = [c for c in collect(read_sessions([incoming, own])) if c['model'] != 'gemma4-26b-thinking']
groups = defaultdict(list)
diagnostics = []
for c in cells:
    groups[c['model'], c['variant']].append(c)

secondary = []
for (model, variant), group in sorted(groups.items()):
    primary = metric_row(model, variant, 'all', group)
    normalized = []
    words = Counter()
    final_length = Counter()
    normalized_count = 0
    for c in group:
        clone = copy.copy(c)
        if c['status'] == 'complete':
            final = c['rounds'][-1]
            if final.get('finish_reason') == 'length':
                final_length[f"{'solvable' if c['solvable'] else 'unsolvable'}_{final.get('completion_tokens')}_tokens"] += 1
            base = own if model == 'llama-3.3-70b' else incoming
            answers = base / 'models' / model / variant / f"repetition-{c['repetition']:02d}" / c['case_id'] / 'answers'
            if not c['solvable'] and not final.get('unsolvable'):
                word = unsolvable_variant((answers / final['answer_file']).read_text(encoding='utf-8'))
                if word:
                    words[word] += 1
            rounds, word = rescore_rounds(c['rounds'], answers)
            if word:
                normalized_count += 1
                clone.update(rounds=rounds, outcome=rounds[-1]['outcome'], problem_seconds=rounds[-1]['problem_seconds'])
        normalized.append(clone)
    sensitivity = metric_row(model, variant, 'all', normalized)
    diagnostics.append({'model': model, 'variant': variant,
                        'final_length_finish_count': sum(final_length.values()),
                        'length_details': json.dumps(dict(final_length), ensure_ascii=False),
                        'unsolvable_cases_with_unrecognized_final_prefix': sum(words.values()),
                        'unrecognized_words': json.dumps(dict(words), ensure_ascii=False)})
    secondary.append({'model': model, 'variant': variant, 'counterfactual_cut_trajectories': normalized_count,
                      'strict_SSR': primary['SSR'], 'normalized_SSR': sensitivity['SSR'],
                      'strict_FRR': primary['FRR'], 'normalized_FRR': sensitivity['FRR'],
                      'strict_UDR': primary['UDR'], 'normalized_UDR': sensitivity['UDR'],
                      'role': 'post_hoc_keyword_sensitivity_only_not_primary_not_reason_validation'})

for name, rows in [('format_and_length_diagnostics.csv', diagnostics),
                   ('keyword_normalization_sensitivity.csv', secondary)]:
    with (OUT / name).open('x', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)

lines = ['', '## Extra checks: output format and length limits', '',
         'These are diagnostics and post-hoc sensitivity checks. The original answers, stopping history, and strict primary scores have not been changed.', '',
         '- **Qwen Flash has many truncated final answers.** finish_reason=length occurs in 19/90 B1 trajectories, 23/90 S1, 11/90 Minimal, 18/90 Raw, and 18/90 Ours. All of these responses report 4,096 completion tokens. For solvable tasks alone, the counts are 16, 20, 8, 14, and 15. We should not call every failure a logical-reasoning failure.',
         '- **Keyword compliance affects Qwen3.6.** It often starts with UNSATISFIABLE or a misspelling instead of the required UNSOLVABLE. The frozen strict checker does not count those as UNSOLVABLE. S1 has 26 unsolvable tasks with such unrecognized final prefixes. Low strict UDR therefore includes a response-protocol problem, not just failure to recognize infeasibility.',
         '- keyword_normalization_sensitivity.csv reuses Eden\'s E4 prefix rule. For complete trajectories only, it cuts the trajectory at the first recognized nonstandard infeasibility prefix and recomputes the outcome. This is a post-hoc counterfactual, not another model run or a validated reason classifier. Execution errors stay unchanged. It does not replace the strict primary scores or provide UDR-R.',
         '- The S1 self-review prompt does not repeat the explicit full-Turtle reminder used by the external-feedback templates. We keep the frozen prompt for this batch. A future control could standardize that format reminder without adding checker information, but it should be a separately labeled prompt version.', '',
         '| Qwen3.6 variant | Strict UDR | Keyword-normalized sensitivity UDR |', '|---|---:|---:|']
for row in secondary:
    if row['model'] == 'qwen3.6-36b':
        lines.append(f"| {row['variant']} | {row['strict_UDR']*100:.1f}% | {row['normalized_UDR']*100:.1f}% |")
lines += ['', 'For the discussion, start with the strict end-to-end results, then use the format, truncation, keyword, API, and context-limit diagnostics to explain what the scores contain. Do not change the scoring rules just to get a better ranking.']
with (OUT / 'summary.md').open('a', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')
print('Saved format diagnostics and explicitly secondary keyword sensitivity.')
for row in secondary:
    if row['model'] == 'qwen3.6-36b':
        print(row['variant'], 'UDR', round(row['strict_UDR'], 3), '->', round(row['normalized_UDR'], 3),
              'SSR', round(row['strict_SSR'], 3), '->', round(row['normalized_SSR'], 3))
