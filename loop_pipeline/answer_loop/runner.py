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
from .mapping_call import load_concepts, mapping_instructions
from .problems import PIPELINE, ROOT, VARIANTS, ProblemCase
from .vocabulary import ShapeBundle, find_bundles

LOOP1 = ROOT / "Shape synthesis loop" / "Loop1_output"            # Loop 1 with the gold-judge gate
LOOP1_SELF = ROOT / "Shape synthesis loop" / "Loop1_output_self"  # Loop 1 with the self-test gate
DEFAULT_MODEL = "maki-chat"

GIVEN_IDS = "Include every book and every shelf of the problem with exactly the IDs and values given:"
ANONYMOUS_IDS = """Include every book and shelf with the values given, and keep the given shelf IDs.
Give each anonymous book its own unique local ID, even when several have identical attributes.
For example, use :B1, :B2, and so on. Only the counts and attributes determine which books are expected."""


def make_prompt(rules, ontology, bundle, case, show_shacl=True):
    """Build the answer prompt shared by V1 and V2.

    Both versions show the Loop 1 ontology and the Loop 1 SHACL, so the prompt is
    identical and the versions differ only in the validator used in the loop.

    show_shacl=False is variant A: the model sees the ontology and the problem but not the SHACL.
    The SHACL is still used in the loop to check every answer.
    """
    vocabulary = bundle.vocabulary
    answer_format = OUTPUT_FORMAT.replace("http://example.org/bookshelf#", str(vocabulary.namespace))
    if case.variant == "pv2c":
        answer_format = answer_format.replace(GIVEN_IDS, ANONYMOUS_IDS)
    if bundle.mapping_source == "call_b":
        # The model maps the standard names itself and reports the mapping in its answer.
        answer_format += "\n" + mapping_instructions(load_concepts(bundle.status["difficulty"]))
        prompt = build_system_prompt(rules, ontology, output_format=answer_format)
        if show_shacl:
            prompt += "\n\nGenerated SHACL for this ontology:\n\n" + bundle.shacl.read_text(encoding="utf-8")
        return prompt
    rules = vocabulary.model_terms(rules)
    answer_format = vocabulary.model_terms(answer_format)
    prompt = build_system_prompt(rules, ontology, output_format=answer_format)
    if vocabulary.terms:
        renamed = [f"{canonical} -> :{name}" for canonical, name in vocabulary.terms.items() if canonical != name]
        if renamed:
            prompt += "\n\nVocabulary used in this answer (standard label -> Turtle name):\n" + "\n".join(renamed)
    if show_shacl:
        prompt += "\n\nGenerated SHACL for this ontology:\n\n" + bundle.shacl.read_text(encoding="utf-8")
    return prompt


def loop_vs_gold(round_result, gold_result):
    """Compare the loop validator's last verdict with the gold score (the 2 x 2 table).

    both_pass     the loop validator and gold accept the answer
    false_accept  the loop validator accepts an answer gold rejects
    false_alarm   the loop validator rejects an answer gold accepts
    both_fail     both reject the answer
    None          the final answer is UNSOLVABLE (graded against the solver instead)
    """
    if gold_result is None or round_result["unsolvable"]:
        return None
    return {(True, True): "both_pass", (True, False): "false_accept",
            (False, True): "false_alarm", (False, False): "both_fail"}[
        (bool(round_result["conforms"]), bool(gold_result["conforms"]))]


def run_case(case, bundle, rules, cfg, *, gold_in_loop, client=None, show_shacl=True):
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
        "shape_run": bundle.name,
        "shape_gate": bundle.status.get("gate", "gold"),
        "mapping_source": bundle.mapping_source,
        "difficulty": bundle.status["difficulty"],
        "naming": bundle.status["naming"],
        "validator": mode,
        "loop2_variant": "B" if gold_in_loop else ("C" if show_shacl else "A"),
        "shacl_in_prompt": show_shacl,
        "expected_solvable": case.expected_solvable,
        "feedback_mode": cfg["feedback"]["mode"],
        "max_rounds": cfg["run"]["max_rounds"],
        "prompt_version": "sprint2_answer_v2" if show_shacl else "sprint2_answer_v2_no_shacl",  # v2: Loop 1 SHACL shown in V1 and V2
        "checker_version": "trusted_facts_v1",   # V1 and the final score use decisions + trusted facts
        "mapping_file": str(bundle.mapping_file) if bundle.mapping_file else None,
    }
    loop = run_loop(
        cfg, case.text, case.facts, rules, ontology, run_info, client=client,
        system_prompt=make_prompt(rules, ontology, bundle, case, show_shacl),
        check_answer=checker.gold if gold_in_loop else checker.generated,
    )

    # Every final answer gets the same gold score, whichever validator ran in the loop.
    round_result = loop["result"]
    if round_result["unsolvable"]:
        gold_result = None
        final_outcome = loop["outcome"]          # graded against the exact solver
    else:
        gold_result = checker.score(loop["output"])
        final_outcome = outcome(gold_result, case.expected_solvable)

    return {
        **run_info,
        "rounds": loop["rounds"],
        "answer": loop["output"],
        "round_validator_result": round_result,
        "loop_conforms": None if round_result["unsolvable"] else round_result["conforms"],
        "gold_result": gold_result,
        "gold_conforms": gold_result["conforms"] if gold_result else None,
        "loop_vs_gold": loop_vs_gold(round_result, gold_result),
        "answer_mapping": (gold_result or round_result).get("mapping"),   # call B: the mapping of the final answer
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
    # Defaults = main pipeline (P3): self-gate shapes, free naming, mapping written by call B,
    # every verified Loop 1 run. Upper bound (P1 / P2): --shape-gate gold --naming fixed.
    parser.add_argument("--naming", choices=("fixed", "free"), default="free", help="Loop 1 naming mode")
    parser.add_argument("--shape-gate", choices=("gold", "self"), default="self",
                        help="Which Loop 1 results to load: self-test gate (Loop1_output_self, default) "
                             "or gold-judge gate (Loop1_output, upper bound)")
    parser.add_argument("--shape-run", default="all",
                        help="Self gate: 'all' verified Loop 1 runs (default) or the name of one run folder")
    parser.add_argument("--bundle", type=Path, help="Explicit Loop 1 output directory (one run)")
    parser.add_argument("--mapping", type=Path,
                        help="mapping.json from call C (variant); without it, free naming lets call B "
                             "write the mapping in every answer")
    parser.add_argument("--max-rounds", type=int, help="Default: 3, or 1 when checking a saved answer")
    parser.add_argument("--max-tokens", type=int, help="Optional completion token limit per round")
    parser.add_argument("--temperature", type=float, default=0.7)
    parser.add_argument("--hide-shacl", action="store_true",
                        help="Variant A: do not show the Loop 1 SHACL in the answer prompt "
                             "(it still checks every answer in the loop)")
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
    if args.hide_shacl and gold_in_loop:
        parser.error("--hide-shacl applies to the generated-SHACL loop only (variant A).")
    if args.answer_file and (case_ids is None or len(case_ids) != 1 or len(variants) != 1):
        parser.error("--answer-file requires a single case and variant.")
    if args.answer_file and not args.answer_file.is_file():
        parser.error(f"Saved answer not found: {args.answer_file}")
    if (not args.answer_file or rounds > 1) and not os.getenv("MAKI_API_KEY"):
        parser.error("Set MAKI_API_KEY for a model run, or use --answer-file to check a saved response.")

    if args.bundle:
        bundle_dirs = [args.bundle]
    elif args.shape_gate == "self":
        level_dir = LOOP1_SELF / args.shape_model / args.naming / level
        bundle_dirs = find_bundles(level_dir) if args.shape_run == "all" else [level_dir / args.shape_run]
        if not bundle_dirs:
            parser.error(f"No verified Loop 1 run in {level_dir}. Run Loop 1 first: "
                         "python shape_loop.py configs/self_gate.toml")
    else:
        bundle_dir = LOOP1 / args.shape_model
        if args.naming == "free":
            bundle_dir /= "free-mapping"
        bundle_dirs = [bundle_dir / level]
    if args.mapping and not args.mapping.is_file():
        parser.error(f"Mapping not found: {args.mapping}")
    if args.mapping and len(bundle_dirs) > 1:
        parser.error("--mapping belongs to one Loop 1 run: add --shape-run NAME or --bundle.")
    try:
        bundles = [ShapeBundle.load(d, level, mapping=args.mapping) for d in bundle_dirs]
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
    mode = "gold_shacl" if gold_in_loop else ("generated_shacl_hidden" if args.hide_shacl else "generated_shacl")
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    output = Path(mkdtemp(prefix=f"{stamp}_{mode}_", dir=args.output_dir))
    for bundle in bundles:
        print(f"Loop 1 shapes: {bundle.ontology.parent} (mapping: {bundle.mapping_source})")
        bundle_output = output / bundle.name if len(bundles) > 1 else output
        bundle_output.mkdir(exist_ok=True)
        run_bundle(bundle, cases, rules, llm, rounds, args.answer_file, bundle_output, gold_in_loop,
                   show_shacl=not args.hide_shacl)
    print(f"Results: {output}")


def run_bundle(bundle, cases, rules, llm, rounds, answer_file, output, gold_in_loop, show_shacl=True):
    """Run every case with one Loop 1 result and write one folder per case."""
    for case in cases:
        case_dir = output / case.label
        case_dir.mkdir()
        (case_dir / "problem.txt").write_text(case.text, encoding="utf-8")
        cfg = {
            "llm": llm,
            "run": {"max_rounds": rounds, "check": True, "answer_file": answer_file},
            "feedback": {"mode": "detailed"},
            "output": {"dir": case_dir, "log_file": case_dir / "stats.jsonl"},
        }
        result = run_case(case, bundle, rules, cfg, gold_in_loop=gold_in_loop, show_shacl=show_shacl)
        (case_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{case.label}: {result['outcome']} ({result['rounds']} round(s))")
