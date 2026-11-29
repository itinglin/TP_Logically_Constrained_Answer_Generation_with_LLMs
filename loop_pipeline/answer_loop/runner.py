"""Shared CLI and orchestration for the two Sprint 2 answer loops."""

import argparse
import json
import os
import re
from datetime import datetime
from pathlib import Path
from tempfile import mkdtemp

from loop_pipeline.answer_generation import OUTPUT_FORMAT, build_system_prompt, check_max_tokens, outcome, run_loop

from .checking import AnswerChecker
from .problems import PIPELINE, ROOT, VARIANTS, ProblemCase
from .vocabulary import ShapeBundle

LOOP1 = ROOT / "Shape synthesis loop" / "Loop1_output"
DEFAULT_MODEL = "maki-chat"

GIVEN_IDS = "Include every book and every shelf of the problem with exactly the IDs and values given:"
ANONYMOUS_IDS = """Include every book and shelf with the values given, and keep the given shelf IDs.
Give each anonymous book its own unique local ID, even when several have identical attributes.
For example, use :B1, :B2, and so on. Only the counts and attributes determine which books are expected."""


def make_prompt(rules, ontology, bundle, case):
    """Build the answer prompt shared by V1 and V2.

    Both versions show the Loop 1 ontology and the Loop 1 SHACL, so the prompt is
    identical and the versions differ only in the validator used in the loop.
    """
    vocabulary = bundle.vocabulary
    answer_format = OUTPUT_FORMAT.replace("http://example.org/bookshelf#", str(vocabulary.namespace))
    if case.variant == "pv2c":
        answer_format = answer_format.replace(GIVEN_IDS, ANONYMOUS_IDS)
    rules = vocabulary.model_terms(rules)
    answer_format = vocabulary.model_terms(answer_format)
    prompt = build_system_prompt(rules, ontology, output_format=answer_format)
    if vocabulary.terms:
        renamed = [f"{canonical} -> :{name}" for canonical, name in vocabulary.terms.items() if canonical != name]
        if renamed:
            prompt += "\n\nVocabulary used in this answer (standard label -> Turtle name):\n" + "\n".join(renamed)
    prompt += "\n\nGenerated SHACL for this ontology:\n\n" + bundle.shacl.read_text(encoding="utf-8")
    return prompt


def run_case(case, bundle, rules, cfg, *, gold_in_loop, client=None):
    """Run the shared feedback loop and judge its final answer."""
    checker = AnswerChecker(bundle, case)
    ontology = bundle.ontology.read_text(encoding="utf-8")
    mode = "gold_shacl" if gold_in_loop else "generated_shacl"
    run_info = {
        "run_id": cfg["output"]["dir"].parent.name + "/" + case.label,
        "case_id": case.case_id,
        "variant": case.variant,
        "model": cfg["llm"]["model"],
        "temperature": cfg["llm"]["temperature"],
        "shape_model": bundle.status["model"],
        "shape_experiment": bundle.status.get("experiment_id"),
        "difficulty": bundle.status["difficulty"],
        "naming": bundle.status["naming"],
        "validator": mode,
        "expected_solvable": case.expected_solvable,
        "feedback_mode": cfg["feedback"]["mode"],
        "max_rounds": cfg["run"]["max_rounds"],
        "prompt_version": "sprint2_answer_v2",  # v2: Loop 1 SHACL shown in V1 and V2
    }
    loop = run_loop(
        cfg, case.text, case.facts, rules, ontology, run_info, client=client,
        system_prompt=make_prompt(rules, ontology, bundle, case),
        check_answer=checker.gold if gold_in_loop else checker.generated,
    )

    round_result = loop["result"]
    gold_result = None
    if not round_result["unsolvable"]:
        if gold_in_loop:
            gold_result = round_result
        elif round_result["conforms"]:
            gold_result = checker.gold(loop["output"])

    final_outcome = outcome(gold_result, case.expected_solvable) if gold_result else loop["outcome"]
    if not gold_in_loop and gold_result is not None and not gold_result["conforms"]:
        final_outcome = "gold_rejected"

    return {
        **run_info,
        "rounds": loop["rounds"],
        "answer": loop["output"],
        "round_validator_result": round_result,
        "gold_result": gold_result,
        "outcome": final_outcome,
        "llm_seconds": loop["llm_seconds"],
        "problem_seconds": loop["problem_seconds"],
    }


def main(*, gold_in_loop, argv=None):
    description = ("Gold SHACL feedback on every answer round." if gold_in_loop else
                   "Generated SHACL feedback with a final independent Gold check.")
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--difficulty", choices=("Easy", "Medium", "Hard"), default="Hard")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--case", action="append", dest="case_ids", help="Case ID, repeatable")
    selection.add_argument("--all-cases", action="store_true", help="Run every case for the difficulty")
    parser.add_argument("--variant", choices=(*VARIANTS, "all", "csv"),
                        help="Hard prompt variant (default: pv1 for Hard, csv otherwise)")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Model that generates the answers")
    parser.add_argument("--shape-model", default=DEFAULT_MODEL, help="Model that generated the Loop 1 shapes")
    parser.add_argument("--naming", choices=("fixed", "free"), default="fixed", help="Loop 1 naming mode")
    parser.add_argument("--bundle", type=Path, help="Explicit Loop 1 output directory")
    parser.add_argument("--max-rounds", type=int, help="Default: 3, or 1 when checking a saved answer")
    parser.add_argument("--max-tokens", type=int, help="Optional completion token limit per round")
    parser.add_argument("--temperature", type=float, default=0.7)
    parser.add_argument("--answer-file", type=Path, help="Use a saved response for round 1 of one case")
    parser.add_argument("--output-dir", type=Path, default=PIPELINE / "results", help="Parent of the new run directory")
    args = parser.parse_args(argv)

    level = args.difficulty
    variant = args.variant or ("pv1" if level == "Hard" else "csv")
    if level != "Hard" and variant != "csv":
        parser.error("The six Problem Sets variants are only available for Hard.")
    variants = tuple(VARIANTS) if variant == "all" else (variant,)
    case_ids = None if args.all_cases else args.case_ids or [f"{level.lower()}_001"]
    rounds = args.max_rounds if args.max_rounds is not None else (1 if args.answer_file else 3)
    if rounds < 1:
        parser.error("--max-rounds must be at least 1.")
    if args.answer_file and (case_ids is None or len(case_ids) != 1 or len(variants) != 1):
        parser.error("--answer-file requires a single case and variant.")
    if args.answer_file and not args.answer_file.is_file():
        parser.error(f"Saved answer not found: {args.answer_file}")
    if (not args.answer_file or rounds > 1) and not os.getenv("MAKI_API_KEY"):
        parser.error("Set MAKI_API_KEY for a model run, or use --answer-file to check a saved response.")

    bundle_dir = LOOP1 / args.shape_model
    if args.naming == "free":
        bundle_dir /= "free-mapping"
    try:
        bundle = ShapeBundle.load(args.bundle or bundle_dir / level, level)
        rules = (PIPELINE / "pipeline_input" / f"rules_{level.lower()}.txt").read_text(encoding="utf-8")
        cases = ProblemCase.load(level, case_ids, variants, rules)
        llm = {
            "model": args.model,
            "file_label": re.sub(r"[^A-Za-z0-9._-]", "_", args.model),
            "base_url": "https://maki.uni-mannheim.de/v1",
            "temperature": args.temperature,
            "max_tokens": args.max_tokens,
        }
        check_max_tokens(llm, "answer loop")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    mode = "gold_shacl" if gold_in_loop else "generated_shacl"
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    output = Path(mkdtemp(prefix=f"{stamp}_{mode}_", dir=args.output_dir))
    for case in cases:
        case_dir = output / case.label
        case_dir.mkdir()
        (case_dir / "problem.txt").write_text(case.text, encoding="utf-8")
        cfg = {
            "llm": llm,
            "run": {"max_rounds": rounds, "check": True, "answer_file": args.answer_file},
            "feedback": {"mode": "detailed"},
            "output": {"dir": case_dir, "log_file": case_dir / "stats.jsonl"},
        }
        result = run_case(case, bundle, rules, cfg, gold_in_loop=gold_in_loop)
        (case_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{case.label}: {result['outcome']} ({result['rounds']} round(s))")
    print(f"Results: {output}")
