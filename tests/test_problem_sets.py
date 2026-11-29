"""Offline integrity checks for the committed problem text variants."""

import csv
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from Problem_instance_generator.generate_instances import load_csv, to_problem
from Problem_instance_generator.validate_problem_sets import SOURCE, VARIANTS, audit, validate_text


class ProblemSetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.problem_sets = ROOT / "Problem Sets"
        cls.expected = to_problem(next(row for row in load_csv(SOURCE) if row["case_id"] == "hard_001"))
        cls.texts = {
            variant: (cls.problem_sets / folder / f"problem_001_{variant}.txt").read_text(encoding="utf-8")
            for variant, folder in VARIANTS.items()
        }

    def test_all_committed_variants_and_solver_labels(self):
        report = audit()
        self.assertTrue(report["passed"], report)
        self.assertEqual((report["base_cases"], report["solvable"], report["unsolvable"]), (20, 10, 10))
        self.assertEqual(report["source_labels_checked"], 20)
        for variant, result in report["variants"].items():
            with self.subTest(variant=variant):
                self.assertEqual((result["expected"], result["checked"], result["passed"]), (20, 20, 20))
                self.assertEqual(result["errors"], [])

    def assert_changed_facts_rejected(self, transform):
        for variant, original in self.texts.items():
            with self.subTest(variant=variant):
                changed = transform(variant, original)
                self.assertNotEqual(changed, original)
                with self.assertRaises(ValueError):
                    validate_text(changed, variant, self.expected)

    def test_changed_topics_are_rejected_in_every_variant(self):
        self.assert_changed_facts_rejected(lambda variant, text: text.replace("Physics", "Chemistry", 1))

    def test_changed_capacities_are_rejected_in_every_variant(self):
        def change(variant, text):
            before = "capacity of 5" if variant == "pv3a" else "capacity 5"
            return text.replace(before, before[:-1] + "4", 1)
        self.assert_changed_facts_rejected(change)

    def test_removed_rare_flags_are_rejected_in_every_variant(self):
        replacements = {
            "pv1": (", rare true", ""),
            "pv2a": (", rare true", ""),
            "pv2b": ("[Large, rare]", "[Large]"),
            "pv2c": ("[Large, rare]", "[Large]"),
            "pv3a": ("is large, and is rare.", "is large, and is not rare."),
            "pv3b": ("large, rare MolecularBiology", "large MolecularBiology"),
        }
        self.assert_changed_facts_rejected(lambda variant, text: text.replace(*replacements[variant], 1))

    def test_changed_series_are_rejected_in_every_variant(self):
        self.assert_changed_facts_rejected(lambda variant, text: text.replace("Series1", "Series9", 1))

    def test_anonymous_counts_are_checked(self):
        changed = self.texts["pv2c"].replace("Biology: 2 books [Series1]", "Biology: 3 books [Series1]")
        self.assertNotEqual(changed, self.texts["pv2c"])
        with self.assertRaisesRegex(ValueError, "counts or attributes"):
            validate_text(changed, "pv2c", self.expected)

    def test_duplicate_book_ids_are_rejected(self):
        for variant in ("pv1", "pv2a", "pv2b", "pv3a", "pv3b"):
            with self.subTest(variant=variant), self.assertRaises(ValueError):
                validate_text(self.texts[variant].replace("B12", "B1"), variant, self.expected)

    def test_default_attributes_may_be_explicit_or_omitted(self):
        text = self.texts["pv2a"].replace("- B1: topic Physics", "- B1: topic Physics, size Normal, rare false")
        validate_text(text, "pv2a", self.expected)

    def test_unrecognized_text_is_rejected(self):
        for variant, text in self.texts.items():
            with self.subTest(variant=variant), self.assertRaises(ValueError):
                validate_text(text + "\nB99 is another book.\n", variant, self.expected)

    def test_missing_and_unexpected_files_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "Problem Sets"
            shutil.copytree(self.problem_sets, destination)
            folder = destination / VARIANTS["pv2a"]
            path = folder / "problem_020_pv2a.txt"
            path.rename(folder / "problem_999_pv2a.txt")
            report = audit(destination)
        self.assertFalse(report["passed"])
        self.assertEqual({entry["error"] for entry in report["variants"]["pv2a"]["errors"]},
                         {"Missing problem file", "Unexpected problem file"})

    def audit_changed_source(self, transform):
        with SOURCE.open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            fields, rows = reader.fieldnames, list(reader)
        transform(rows[0])
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "hard_instances.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            return audit(source=path)

    def test_wrong_ground_truth_label_is_reported(self):
        def change(row):
            row["solvable"] = "False"
            row["solution"] = "{}"
        report = self.audit_changed_source(change)
        self.assertFalse(report["passed"])
        self.assertIn("Solver disagrees", report["source_errors"][0]["error"])

    def test_invalid_stored_solution_is_reported(self):
        def change(row):
            solution = json.loads(row["solution"])
            solution.pop(next(iter(solution)))
            row["solution"] = json.dumps(solution)
        report = self.audit_changed_source(change)
        self.assertFalse(report["passed"])
        self.assertIn("assign exactly the given books", report["source_errors"][0]["error"])

    def test_original_shelf_typo_causes_a_nonzero_cli_exit(self):
        with tempfile.TemporaryDirectory() as temp:
            destination = Path(temp) / "Problem Sets"
            shutil.copytree(self.problem_sets, destination)
            path = destination / VARIANTS["pv1"] / "problem_013_pv1.txt"
            text = path.read_text(encoding="utf-8")
            changed = text.replace("- S4: capacity 3", "- S4: topic 3")
            self.assertNotEqual(changed, text)
            path.write_text(changed, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "Problem_instance_generator/validate_problem_sets.py"),
                 "--problem-sets", str(destination)], capture_output=True, text=True, check=False,
            )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("problem_013_pv1.txt", result.stdout)
        self.assertIn("Invalid or duplicate attribute: topic 3", result.stdout)


if __name__ == "__main__":
    unittest.main()
