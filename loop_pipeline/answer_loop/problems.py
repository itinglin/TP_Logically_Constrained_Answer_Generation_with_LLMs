"""Load the prompt and independent facts for each answer-loop case."""

from dataclasses import dataclass
from pathlib import Path

from Problem_instance_generator.solver import solve
from Problem_instance_generator.validate_problem_sets import DATASETS, VARIANTS, validate_text
from loop_pipeline.answer_generation import parse_topics
from loop_pipeline.instances import instance_to_problem_text, load_csv, to_problem

ROOT = Path(__file__).resolve().parents[2]
PIPELINE = ROOT / "loop_pipeline"
PREFIXES = {"ho": "heldout", "pi": "pilot", "fi": "final"}   # every other case id is a dev problem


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
    def load(cls, difficulty, case_ids, variants, rules, dataset=None):
        """dataset: "dev" (the 20 Hard problems / CSV levels), "heldout" (Problem Sets Heldout), "pilot"
        (Problem Sets Pilot) or "final" (Problem Sets Final, the pipeline test plan). None = from the case ids (resolve_dataset)."""
        dataset = dataset or resolve_dataset(case_ids)
        level = difficulty.lower()
        if dataset == "dev":
            source = ROOT / "Problem_instance_generator" / "generated_data" / f"{level}_instances.csv"
        else:
            if difficulty != "Hard":
                raise ValueError(f"The {dataset} problem set uses the Hard rules (difficulty Hard)")
            source = DATASETS[dataset]["source"]
            unavailable = set(variants) - set(DATASETS[dataset]["variants"])
            if unavailable:
                raise ValueError(f"The {dataset} problem set has no wording {', '.join(sorted(unavailable))} "
                                 f"(available: {', '.join(DATASETS[dataset]['variants'])})")
        problem_sets = DATASETS[dataset]["problem_sets"]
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
                    path = problem_sets / VARIANTS[variant] / f"problem_{case_number}_{variant}.txt"
                    text = path.read_text(encoding="utf-8")
                    facts = validate_text(text, variant, expected)
                    facts["topics"] = expected["topics"]
                cases.append(cls(case_id, variant, text, facts, solvable))
        return cases


def resolve_dataset(case_ids):
    """The prefix of a case id names its problem set; a mix of problem sets in one run is refused."""
    ids = list(case_ids or ())
    found = {PREFIXES.get(c.split("_", 1)[0], "dev") for c in ids}
    if len(found) > 1:
        raise ValueError("Do not mix dev, held-out, pilot and final case ids in one run")
    return found.pop() if found else "dev"
