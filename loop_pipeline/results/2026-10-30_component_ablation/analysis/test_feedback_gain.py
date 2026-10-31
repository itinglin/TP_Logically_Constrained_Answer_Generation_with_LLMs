"""Checks for percentage-point units, baseline selection, and model weighting."""
import unittest
from feedback_gain import compute_gains, VARIANTS


def model_rows(model, baseline, revised):
    rows = []
    for variant in VARIANTS:
        ssr, udr = baseline if variant == 'B1' else revised
        rows.append({'model': model, 'variant': variant, 'SSR': ssr, 'UDR': udr,
                     'BTSR': (ssr + udr) / 2, 'SSR_returned_answers_only': ssr,
                     'BTSR_returned_answers_only': (ssr + udr) / 2})
    return rows


class GainTests(unittest.TestCase):
    def test_absolute_percentage_points_and_overall_accuracy(self):
        gains = compute_gains(model_rows('a', (.2, .8), (.3, .6)))
        row = next(r for r in gains if r['model'] == 'a' and r['baseline'] == 'B1' and r['variant'] == 'B2')
        self.assertAlmostEqual(row['SSR_gain_pp'], 10)
        self.assertAlmostEqual(row['UDR_gain_pp'], -20)
        self.assertAlmostEqual(row['BTSR_gain_pp'], -5)

    def test_zero_baseline_and_negative_gain_are_retained(self):
        gains = compute_gains(model_rows('zero', (0, 1), (.2, .4)))
        row = next(r for r in gains if r['model'] == 'zero' and r['baseline'] == 'B1' and r['variant'] == 'S1')
        self.assertAlmostEqual(row['SSR_gain_pp'], 20)
        self.assertAlmostEqual(row['BTSR_gain_pp'], -20)

    def test_distinct_baselines_and_equal_model_average(self):
        rows = model_rows('a', (.2, .8), (.3, .6)) + model_rows('b', (.8, .2), (.6, .4))
        for r in rows:
            if r['model'] == 'a' and r['variant'] == 'S1':
                r.update(SSR=.1, UDR=.5, BTSR=.3, SSR_returned_answers_only=.1, BTSR_returned_answers_only=.3)
        gains = compute_gains(rows)
        get = lambda baseline: next(r for r in gains if r['aggregation'] == 'equal_model_macro'
                                   and r['baseline'] == baseline and r['variant'] == 'B2')
        self.assertAlmostEqual(get('B1')['SSR_gain_pp'], -5)
        self.assertAlmostEqual(get('S1')['SSR_gain_pp'], 10)
        self.assertAlmostEqual(get('B1.5')['SSR_gain_pp'], 0)
        self.assertEqual(get('B1')['model_count'], 2)

    def test_duplicate_or_missing_variant_is_rejected(self):
        rows = model_rows('a', (.2, .8), (.3, .6))
        with self.assertRaises(ValueError):
            compute_gains(rows[:-1])
        with self.assertRaises(ValueError):
            compute_gains(rows + [rows[0]])


if __name__ == '__main__':
    unittest.main()
