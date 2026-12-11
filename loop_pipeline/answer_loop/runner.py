"""Shared CLI and orchestration for the Sprint 2 answer loops.

check (the validator inside the loop):
    loop1   the SHACL of a saved Loop 1 run: variants C, A (--hide-shacl) and C+R (revisable)
    gold    the team's gold SHACL (loop_pipeline/shacl.ttl): V2, loop2_variant "B"
    python  the independent Python judge (solver.check_assignment), no SHACL: loop2_variant "P"
Every final answer gets the same gold score, whatever check ran in the loop.
"""

import argparse
from dataclasses import replace
import json
import os
import re
from datetime import datetime
from pathlib import Path
from tempfile import mkdtemp

from loop_pipeline.answer_generation import OUTPUT_FORMAT, build_system_prompt, check_max_tokens, outcome, run_loop

from .checking import AnswerChecker, gold_bundle, is_gold_bundle
from .mapping_call import load_concepts, mapping_instructions
from .problems import PIPELINE, ROOT, VARIANTS, ProblemCase
from .revision import REVISION_INSTRUCTIONS, RevisionChecker, contains_answer, loop1_tests_file
from .vocabulary import TRUSTED_SHACL, ShapeBundle, Vocabulary, find_bundles, load_mapping, ontology_namespace

LOOP1 = ROOT / "Shape synthesis loop" / "Loop1_output"            # Loop 1 with the gold-judge gate
LOOP1_SELF = ROOT / "Shape synthesis loop" / "Loop1_output_self"  # Loop 1 with the self-test gate
LOOP1_SYNTAX = ROOT / "Shape synthesis loop" / "Loop1_output_syntax"  # Loop 1 with the syntax gate (check 1)
CHECKS = ("loop1", "gold", "python")
DEFAULT_MODEL = "maki-chat"

GIVEN_IDS = "Include every book and every shelf of the problem with exactly the IDs and values given:"
OWN_FORMAT = """Return a complete RDF graph in Turtle syntax.
Use the namespace NAMESPACE with the prefix ":", and only the classes, properties and individuals of the
ontology above (its own names, not the names used in the rules text).
Include every book and every shelf of the problem with exactly the IDs and values given: each book with its
topic, and its size, rarity and series where given; each shelf with its capacity, and its size and collection
where given; every topic of the books (if the rules contain Rule 9, every topic of Rule 9 with its parent-topic
links); and every series of the problem (if any).
Do not add facts that the problem does not give.
Assign every book to a shelf.
Do not repeat the ontology; the graph contains only the books, shelves, topics and series.

Work step by step before you answer:
1. Assign every book to a shelf.
2. Check your assignment, shelf by shelf, against every rule.
3. If a rule is broken, change the assignment and check again.
4. Only if no assignment can satisfy all rules, the problem is unsolvable.

End your reply with your final answer, in exactly one of two forms:
- If there is a solution: the complete Turtle graph in one block that starts with a line ```turtle and ends with a line ```. Nothing may follow this block.
- If there is no solution (Rule 8): explain why, then end with a last line that contains only the word UNSOLVABLE.
Only the final answer is evaluated. Earlier drafts in your reply are ignored.
"""

ANONYMOUS_IDS = """Include every book and shelf with the values given, and keep the given shelf IDs.
Give each anonymous book its own unique local ID, even when several have identical attributes.
For example, use :B1, :B2, and so on. Only the counts and attributes determine which books are expected."""


def make_prompt(rules, ontology, bundle, case, show_shacl=True, revisable=False):
    """Build the answer prompt shared by V1 and V2.

    Both versions show the Loop 1 ontology and the Loop 1 SHACL, so the prompt is
    identical and the versions differ only in the validator used in the loop.

    show_shacl=False is variant A: the model sees the ontology and the problem but not the SHACL.
    The SHACL is still used in the loop to check every answer.
    revisable=True is variant C+R: the prompt of C plus the instructions for a revision request.
    """
    extra = REVISION_INSTRUCTIONS if revisable else ""
    shacl_label = ("\n\nSHACL shapes for this ontology:\n\n" if is_gold_bundle(bundle)
                   else "\n\nGenerated SHACL for this ontology:\n\n")
    vocabulary = bundle.vocabulary
    answer_format = OUTPUT_FORMAT.replace("http://example.org/bookshelf#", str(vocabulary.namespace))
    if case.variant == "pv2c":
        answer_format = answer_format.replace(GIVEN_IDS, ANONYMOUS_IDS)
    if bundle.mapping_source == "own":
        # Free naming without a mapping in the loop: no list of standard names, only the model's own ontology.
        answer_format = OWN_FORMAT.replace("NAMESPACE", str(vocabulary.namespace))
        if case.variant == "pv2c":
            answer_format = answer_format.replace(
                "Include every book and every shelf of the problem with exactly the IDs and values given:",
                ANONYMOUS_IDS.replace("\n", " ") + " Include:")
        prompt = build_system_prompt(rules, ontology, output_format=answer_format)
        if show_shacl:
            prompt += shacl_label + bundle.shacl.read_text(encoding="utf-8")
        return prompt + extra
    if bundle.mapping_source == "call_b":
        # The model maps the standard names itself and reports the mapping in its answer.
        answer_format += "\n" + mapping_instructions(load_concepts(bundle.status["difficulty"]))
        prompt = build_system_prompt(rules, ontology, output_format=answer_format)
        if show_shacl:
            prompt += shacl_label + bundle.shacl.read_text(encoding="utf-8")
        return prompt + extra
    rules = vocabulary.model_terms(rules)
    answer_format = vocabulary.model_terms(answer_format)
    prompt = build_system_prompt(rules, ontology, output_format=answer_format)
    if vocabulary.terms:
        renamed = [f"{canonical} -> :{name}" for canonical, name in vocabulary.terms.items() if canonical != name]
        if renamed:
            prompt += "\n\nVocabulary used in this answer (standard label -> Turtle name):\n" + "\n".join(renamed)
    if show_shacl:
        prompt += shacl_label + bundle.shacl.read_text(encoding="utf-8")
    return prompt + extra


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


def resolve_check(check, gold_in_loop):
    """check wins; gold_in_loop (the older boolean) maps to "gold" / "loop1"."""
    check = check or ("gold" if gold_in_loop else "loop1")
    if check not in CHECKS:
        raise ValueError(f"check must be one of {CHECKS}, not {check!r}")
    return check


def shape_metadata(bundle):
    """Where the Loop 1 files of a run come from (result.json), so rescoring and summaries can find them."""
    if is_gold_bundle(bundle):
        return {"shape_dir": None, "shacl_file": bundle.shacl.name, "trusted_shacl": False}
    directory = bundle.ontology.parent.resolve()
    decision_file = directory / "decision.json"
    decision = json.loads(decision_file.read_text(encoding="utf-8")) if decision_file.is_file() else {}
    trusted = bundle.shacl.name == TRUSTED_SHACL
    parts = directory.parts
    experiment = bundle.status.get("experiment_id")
    if experiment is None and "results" in parts:   # results/<experiment>/<model>/<level>[/run<n>]/final
        experiment = parts[len(parts) - 1 - parts[::-1].index("results") + 1]
    return {
        "shape_dir": str(directory),
        "shape_experiment": experiment,
        "shape_verifier_level": bundle.status.get("verifier_level"),
        "shacl_file": bundle.shacl.name,
        "trusted_shacl": trusted,
        "loop1_decision": decision.get("decision"),
        "trusted_rules": decision.get("trusted_rules") if trusted else None,
    }


def run_case(case, bundle, rules, cfg, *, gold_in_loop=False, check=None, client=None, show_shacl=True,
             revisable=False, score_vocabulary=None, defer_gold=False):
    """Run the shared feedback loop and judge its final answer.

    check: "loop1" (Loop 1 SHACL), "gold" (gold SHACL) or "python" (Python judge) in the loop;
    gold_in_loop=True is the older spelling of check="gold".

    defer_gold: no gold score at all while the run is going on, not even for logging; the final answer and
    every C+R choice are scored after the run with rescore_loop2.py (result.json: gold_pending).

    revisable (C+R): the Loop 1 SHACL checks the answers as in C, and the answering model may ask
    for a revision of the Loop 1 files at any time; the request re-runs Loop 1 (see revision.py).
    The run is scored on its last answer, which is not the last reply when that reply had none.
    """
    check = resolve_check(check, gold_in_loop)
    if revisable and (check != "loop1" or not show_shacl):
        raise ValueError("SHACL revision (C+R) needs the generated SHACL in the loop and in the prompt")
    if not show_shacl and check != "loop1":
        raise ValueError("hiding the SHACL (variant A) applies to the Loop 1 SHACL check only")
    checker = AnswerChecker(bundle, case, score_vocabulary=score_vocabulary, defer_gold=defer_gold)
    ontology = bundle.ontology.read_text(encoding="utf-8")
    mode = {"gold": "gold_shacl", "python": "python_check"}.get(
        check, "revision_shacl" if revisable else "generated_shacl")
    revision = (RevisionChecker(bundle, case, rules, cfg["output"]["dir"] / "revisions", client=client,
                                score_vocabulary=score_vocabulary, defer_gold=defer_gold) if revisable else None)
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
        "shape_verified": bundle.status.get("verified"),   # False: partially verified, allowed by --allow-unverified
        "mapping_source": bundle.mapping_source,
        "difficulty": bundle.status["difficulty"],
        "naming": bundle.status["naming"],
        "validator": mode,
        "loop2_variant": {"gold": "B", "python": "P"}.get(check) or ("C+R" if revisable else ("C" if show_shacl else "A")),
        "check": check,
        "prompt_ontology": "gold" if is_gold_bundle(bundle) else "loop1",
        "shacl_in_prompt": show_shacl,
        "expected_solvable": case.expected_solvable,
        "feedback_mode": cfg["feedback"]["mode"],
        "max_rounds": cfg["run"]["max_rounds"],
        "prompt_version": ("sprint2_answer_v2_revision" if revisable else
                           "sprint2_answer_v2" if show_shacl else "sprint2_answer_v2_no_shacl"),  # v2: Loop 1 SHACL shown in V1 and V2
        "checker_version": "trusted_facts_v1",   # V1 and the final score use decisions + trusted facts
        "mapping_file": str(bundle.mapping_file) if bundle.mapping_file else None,
    }
    run_info.update(shape_metadata(bundle))
    loop = run_loop(
        cfg, case.text, case.facts, rules, ontology, run_info, client=client,
        system_prompt=make_prompt(rules, ontology, bundle, case, show_shacl, revisable),
        check_answer={"gold": checker.gold, "python": checker.python}.get(check) or revision or checker.generated,
    )

    # C+R: the last reply may be a revision; the run is scored on the last answer.
    answer = loop["output"]
    if revision is not None and revision.last_answer is not None:
        answer = revision.last_answer
        checker = revision.checker   # current shapes and ontology (call B mapping is checked against it)

    # Every final answer gets the same gold score, whichever validator ran in the loop.
    round_result = loop["result"]
    if round_result["unsolvable"]:
        gold_result = None
        final_outcome = loop["outcome"]          # graded against the exact solver
    else:
        gold_result = checker.score(answer)   # None: no mapping yet (own vocabulary), scored later
        final_outcome = outcome(gold_result, case.expected_solvable)

    return {
        **run_info,
        "rounds": loop["rounds"],
        "answer": answer,
        "last_reply_was_revision": revision is not None and not contains_answer(loop["output"]),
        "revision": revision.summary() if revision is not None else None,
        "round_validator_result": round_result,
        "loop_conforms": None if round_result["unsolvable"] else round_result["conforms"],
        "gold_result": gold_result,
        "gold_conforms": gold_result["conforms"] if gold_result else None,
        "loop_vs_gold": loop_vs_gold(round_result, gold_result),
        "answer_mapping": (gold_result or round_result).get("mapping"),   # call B: the mapping of the final answer
        "outcome": final_outcome,
        "loop_outcome": loop["outcome"],   # by the loop validator (the run's outcome when no gold score exists)
        "gold_pending": gold_result is None and not round_result["unsolvable"],
        "gold_deferred": defer_gold,
        "llm_seconds": loop["llm_seconds"],
        "problem_seconds": loop["problem_seconds"],
    }


DESCRIPTIONS = {
    "gold": "Gold SHACL feedback on every answer round.",
    "python": "Python rule-check feedback (no SHACL) on every answer round, final Gold check.",
    "loop1": "Generated SHACL feedback with a final independent Gold check.",
}


def build_parser(check, revisable=False):
    description = ("Generated SHACL feedback; the model may revise its own SHACL (C+R), final Gold check."
                   if revisable else DESCRIPTIONS[check])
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
    parser.add_argument("--shape-gate", choices=("gold", "self", "syntax"), default="self",
                        help="Which Loop 1 results to load: self-test gate (Loop1_output_self, default), "
                             "syntax gate (Loop1_output_syntax) or gold-judge gate (Loop1_output, upper bound)")
    parser.add_argument("--shape-run", default="all",
                        help="Self / syntax gate: 'all' verified Loop 1 runs (default) or the name of one run folder")
    parser.add_argument("--bundle", type=Path, help="Explicit Loop 1 output directory (one run)")
    parser.add_argument("--prompt-ontology", choices=("gold", "loop1"),
                        default="gold" if check == "python" else "loop1",
                        help="Gold or Python check only: show the gold ontology (no Loop 1 run needed) or the "
                             "ontology and SHACL of a saved Loop 1 run in the prompt (default: "
                             + ("gold" if check == "python" else "loop1") + ")")
    parser.add_argument("--mapping", type=Path,
                        help="mapping.json from call C (variant); without it, free naming lets call B "
                             "write the mapping in every answer")
    parser.add_argument("--max-rounds", type=int, help="Default: 3, or 1 when checking a saved answer")
    parser.add_argument("--max-tokens", type=int, help="Optional completion token limit per round")
    parser.add_argument("--temperature", type=float, default=0.7)
    parser.add_argument("--loop-mapping", choices=("call_b", "none"), default="call_b",
                        help="Free naming: call_b = every answer carries a ### MAPPING to the standard names (the "
                             "standard names are in the prompt); none = no mapping in the loop, the model only "
                             "sees its own ontology, and --mapping (if given) is used for the gold score only")
    parser.add_argument("--allow-unverified", action="store_true",
                        help="Accept a Loop 1 run that did not pass its gate (use with --shape-run; the decision "
                             "which runs may go to Loop 2 is made before, see loop1_decision.py)")
    parser.add_argument("--use-trusted", action="store_true",
                        help="use SHACL_trusted.ttl of the Loop 1 run (a 'partial' run without the shapes of its "
                             "failed rules, written by loop1_decision.py) instead of SHACL.ttl, if it has one")
    parser.add_argument("--defer-gold", action="store_true",
                        help="no gold score while the run is going on; score afterwards with rescore_loop2.py")
    parser.add_argument("--hide-shacl", action="store_true",
                        help="Variant A: do not show the Loop 1 SHACL in the answer prompt "
                             "(it still checks every answer in the loop)")
    parser.add_argument("--answer-file", type=Path, help="Use a saved response for round 1 of one case")
    parser.add_argument("--output-dir", type=Path, default=PIPELINE / "results", help="Parent of the new run directory")
    return parser


def prepare(args, parser, check, revisable=False):
    """Validate the parsed arguments and load everything a run needs. Errors go to parser.error."""
    level = args.difficulty
    variant = args.variant or ("pv1" if level == "Hard" else "csv")
    if level != "Hard" and variant != "csv":
        parser.error("The six Problem Sets variants are only available for Hard.")
    variants = tuple(VARIANTS) if variant == "all" else (variant,)
    case_ids = None if args.all_cases else args.case_ids or [f"{level.lower()}_001"]
    rounds = args.max_rounds if args.max_rounds is not None else (1 if args.answer_file else 3)
    if rounds < 1:
        parser.error("--max-rounds must be at least 1.")
    if args.hide_shacl and (check != "loop1" or revisable):
        parser.error("--hide-shacl applies to the generated-SHACL loop only (variant A, not B, P or C+R).")
    if args.answer_file and (case_ids is None or len(case_ids) != 1 or len(variants) != 1):
        parser.error("--answer-file requires a single case and variant.")
    if args.answer_file and not args.answer_file.is_file():
        parser.error(f"Saved answer not found: {args.answer_file}")
    if (not args.answer_file or rounds > 1) and not os.getenv("MAKI_API_KEY"):
        parser.error("Set MAKI_API_KEY for a model run, or use --answer-file to check a saved response.")

    gold_prompt = check != "loop1" and args.prompt_ontology == "gold"
    if gold_prompt:
        bundle_dirs = []
    elif args.bundle:
        bundle_dirs = [args.bundle]
    elif args.shape_gate in ("self", "syntax"):
        root = LOOP1_SELF if args.shape_gate == "self" else LOOP1_SYNTAX
        level_dir = root / args.shape_model / args.naming / level
        bundle_dirs = find_bundles(level_dir) if args.shape_run == "all" else [level_dir / args.shape_run]
        if not bundle_dirs:
            parser.error(f"No verified Loop 1 run in {level_dir}. Run Loop 1 first: "
                         "python shape_loop.py configs/self_gate.toml")
    else:
        bundle_dir = LOOP1 / args.shape_model
        if args.naming == "free":
            bundle_dir /= "free-mapping"
        bundle_dirs = [bundle_dir / level]
    def tests_of(directory):
        status_file = Path(directory) / "status.json"
        status = json.loads(status_file.read_text(encoding="utf-8")) if status_file.is_file() else {}
        return loop1_tests_file(directory, status)
    if revisable and not all(tests_of(d) for d in bundle_dirs):
        parser.error("C+R checks a revision with the Loop 1 model's own examples: use --shape-gate self "
                     "(Loop 1 results with Tests.md) or --bundle with a verifier-level-2 final/ folder.")
    if args.mapping and not args.mapping.is_file():
        parser.error(f"Mapping not found: {args.mapping}")
    if args.mapping and len(bundle_dirs) > 1:
        parser.error("--mapping belongs to one Loop 1 run: add --shape-run NAME or --bundle.")
    try:
        if args.allow_unverified and args.shape_run == "all" and not args.bundle and not gold_prompt:
            parser.error("--allow-unverified needs one Loop 1 run: add --shape-run NAME or --bundle.")
        own = args.loop_mapping == "none"
        if own and check != "loop1":
            parser.error("--loop-mapping none applies to the Loop 1 SHACL check only: the gold and Python "
                         "checks need the answer in the standard names.")
        if gold_prompt:
            bundles = [gold_bundle(level)]
        else:
            bundles = [ShapeBundle.load(d, level, mapping=None if own else args.mapping,
                                        require_verified=not args.allow_unverified,
                                        use_trusted=args.use_trusted) for d in bundle_dirs]
        score_vocabulary = None
        if own:
            if any(b.status["naming"] != "free" for b in bundles):
                parser.error("--loop-mapping none applies to free naming only.")
            bundles = [replace(b, mapping_source="own", vocabulary=Vocabulary(ontology_namespace(b.ontology), {}))
                       for b in bundles]
            score_vocabulary = load_mapping(args.mapping) if args.mapping else None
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
    return {"bundles": bundles, "cases": cases, "rules": rules, "llm": llm, "rounds": rounds,
            "score_vocabulary": score_vocabulary}


def run(args, prepared, check, revisable=False):
    """Run every case with every bundle; returns the new output folder."""
    args.output_dir.mkdir(parents=True, exist_ok=True)
    mode = {"gold": "gold_shacl", "python": "python_check"}.get(check) or (
        "revision_shacl" if revisable else "generated_shacl_hidden" if args.hide_shacl else "generated_shacl")
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    output = Path(mkdtemp(prefix=f"{stamp}_{mode}_", dir=args.output_dir))
    bundles = prepared["bundles"]
    for bundle in bundles:
        print(f"Prompt ontology and shapes: {bundle.ontology.parent} (mapping: {bundle.mapping_source})")
        bundle_output = output / bundle.name if len(bundles) > 1 else output
        bundle_output.mkdir(exist_ok=True)
        run_bundle(bundle, prepared["cases"], prepared["rules"], prepared["llm"], prepared["rounds"],
                   args.answer_file, bundle_output, check=check, show_shacl=not args.hide_shacl,
                   revisable=revisable, score_vocabulary=prepared["score_vocabulary"], defer_gold=args.defer_gold)
    print(f"Results: {output}")
    return output


def main(*, gold_in_loop=False, check=None, revisable=False, argv=None):
    """Command line of the answer loops. Returns the output folder."""
    check = resolve_check(check, gold_in_loop)
    parser = build_parser(check, revisable)
    args = parser.parse_args(argv)
    prepared = prepare(args, parser, check, revisable)
    return run(args, prepared, check, revisable)


def run_bundle(bundle, cases, rules, llm, rounds, answer_file, output, gold_in_loop=False, show_shacl=True,
               revisable=False, score_vocabulary=None, defer_gold=False, check=None):
    """Run every case with one Loop 1 result and write one folder per case."""
    check = resolve_check(check, gold_in_loop)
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
        result = run_case(case, bundle, rules, cfg, check=check, show_shacl=show_shacl,
                          revisable=revisable, score_vocabulary=score_vocabulary, defer_gold=defer_gold)
        (case_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        shown = result["outcome"] if not result["gold_pending"] else f"gold pending, loop: {result['loop_outcome']}"
        print(f"{case.label}: {shown} ({result['rounds']} round(s))")
