"""Load the prompt and independent facts for each answer-loop case."""

from dataclasses import dataclass
from pathlib import Path

from Problem_instance_generator.solver import solve
from Problem_instance_generator.validate_problem_sets import VARIANTS, validate_text
from loop_pipeline.answer_generation import parse_topics
from loop_pipeline.instances import instance_to_problem_text, load_csv, to_problem

ROOT = Path(__file__).resolve().parents[2]
PIPELINE = ROOT / "loop_pipeline"


@dataclass(frozen=True)
class ProblemCase:
    case_id: str
    variant: str
    text: str
    facts: dict
    expected_solvable: bool

    @property
    def label(self):
        return f"{self.case_id}_{self.variant}"

    @classmethod
    def load(cls, difficulty, case_ids, variants, rules):
        level = difficulty.lower()
        source = ROOT / "Problem_instance_generator" / "generated_data" / f"{level}_instances.csv"
        instances = {row["case_id"]: row for row in load_csv(source)}
        unknown = set(case_ids or ()) - instances.keys()
        if unknown:
            raise ValueError(f"Unknown {difficulty} cases: {', '.join(sorted(unknown))}")

        cases = []
        for case_id in dict.fromkeys(case_ids or instances):
            instance = instances[case_id]
            expected = to_problem(instance)
            expected["topics"] = parse_topics(rules) or {
                book["topic"]: [] for book in expected["books"].values()
            }
            solvable = solve(expected) is not None
            if solvable != instance["solvable"]:
                raise ValueError(f"{case_id}: the stored solvability label disagrees with the exact solver")
            for variant in variants:
                if variant == "csv":
                    text, facts = instance_to_problem_text(instance), expected
                else:
                    case_number = case_id.split("_", 1)[1]
                    path = ROOT / "Problem Sets" / VARIANTS[variant] / f"problem_{case_number}_{variant}.txt"
                    text = path.read_text(encoding="utf-8")
                    facts = validate_text(text, variant, expected)
                    facts["topics"] = expected["topics"]
                cases.append(cls(case_id, variant, text, facts, solvable))
        return cases
