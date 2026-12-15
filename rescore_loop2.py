#!/usr/bin/env python3
"""Gold score for Loop 2 runs after all answers are written (result.json: "gold_pending": true).

Runs started with --defer-gold (run_loop2_self.sh does this) compute no gold score while they run, so
nothing gold-derived exists before the last answer. Free naming without a mapping in the loop
(--loop-mapping none) also needs a mapping.json (standard term -> the model's term) written outside the
loop, e.g. by call C or by the evaluation team; fixed naming needs no mapping. This script adds:

  * the final answer: gold_result, gold_conforms, loop_vs_gold, outcome
  * C+R: every reply that referred to an answer graph (choices: gold_conforms, right_choice) and every
    revision request (answer_before / answer_after gold_conforms), then the revision summary

Usage (from the repo root):
    python rescore_loop2.py --results loop_pipeline/results_self/qwen3.8-27b-short          # fixed naming
    python rescore_loop2.py --results loop_pipeline/results_level2                          # bundle runs
                                    # (result.json "shape_dir": the Loop 1 folder is read from there)
    python rescore_loop2.py --results loop_pipeline/results_self_free/qwen3.8-27b-thinking \\
        --mapping "Shape synthesis loop/Loop1_output_self/qwen3.8-27b-thinking/free/Hard/<run>/mapping.json"
    --force   also rescore results that already have a gold score
The old values are kept in result.json under "gold_before_rescore".
"""
import argparse
import json
import re
import tempfile
from dataclasses import replace
from pathlib import Path

from loop_pipeline.answer_generation import outcome
from loop_pipeline.answer_loop.checking import AnswerChecker, gold_bundle
from loop_pipeline.answer_loop.problems import PIPELINE, ProblemCase
from loop_pipeline.answer_loop.revision import contains_answer, revision_summary
from loop_pipeline.answer_loop.runner import LOOP1, LOOP1_SELF, loop_vs_gold
from loop_pipeline.answer_loop.vocabulary import TRUSTED_SHACL, ShapeBundle, Vocabulary, load_mapping, ontology_namespace
from loop_pipeline.loop_checker import claims_unsolvable
from evaluation.saved_inputs import resolve_bundle


def shape_dir_of(result):
    """The Loop 1 folder recorded in result.json ("shape_dir"), also after the repository was moved, or None."""
    if not result.get("shape_dir"):
        return None
    recorded = Path(result["shape_dir"])
    candidates = [recorded]
    if "Shape synthesis loop" in recorded.parts:   # re-anchor the path at this checkout
        candidates.append(LOOP1.parent.joinpath(*recorded.parts[recorded.parts.index("Shape synthesis loop") + 1:]))
    return next((c for c in candidates if (c / "status.json").is_file()), None)


def bundle_of(result):
    shape_dir = shape_dir_of(result)   # the folder the run used (--bundle, LOOP1_BUNDLE, or any newer run)
    if shape_dir is not None:          # (the gold prompt folder has no status.json, so it is never one)
        bundle = ShapeBundle.load(shape_dir, result["difficulty"], require_verified=False, folder_mapping=False,
                                  use_trusted=result.get("shacl_file") == TRUSTED_SHACL)
    else:
        directory = resolve_bundle(PIPELINE.parent, result, result.get("_evaluation_episode"))
        if directory == PIPELINE / "pipeline_input":
            return gold_bundle(result["difficulty"])
        bundle = ShapeBundle.load(directory, result["difficulty"], require_verified=False, folder_mapping=False)
    if result.get("mapping_source") != "own":
        return bundle   # fixed naming (or old call_b runs, scored on the mapping in each answer)
    return replace(bundle, mapping_source="own", vocabulary=Vocabulary(ontology_namespace(bundle.ontology), {}))


def rescore(result_file, vocabulary, mapping_file, force=False):
    result = json.loads(result_file.read_text(encoding="utf-8"))
    if not force and not result.get("gold_pending"):
        return None
    if result.get("mapping_source") == "own" and vocabulary is None:
        print(f"{result_file.parent.name}: own vocabulary, needs --mapping; skipped")
        return None
    rules = (PIPELINE / "pipeline_input" / f"rules_{result['difficulty'].lower()}.txt").read_text(encoding="utf-8")
    case, = ProblemCase.load(result["difficulty"], [result["case_id"]], (result["variant"],), rules)
    episode = result_file.parent.resolve().relative_to(PIPELINE.parent).as_posix() if result_file.parent.resolve().is_relative_to(PIPELINE.parent) else None
    bundle = bundle_of({**result, "_evaluation_episode": episode})
    checker = AnswerChecker(bundle, case, score_vocabulary=vocabulary)
    independent = None
    if result.get("naming") == "free" or result.get("mapping_source") in ("call_b", "own"):
        # Reuse the evaluation adapter; Gold never reads the answer's own mapping.
        from evaluation.evaluation_pipeline import Evaluator, MappingRegistry, answer_timeline
        from evaluation.mapping_generator import load_llm_config
        temporary = tempfile.TemporaryDirectory(prefix="rescore-independent-")
        try:
            registry = MappingRegistry(PIPELINE.parent, Path(temporary.name) / "cache",
                                       load_llm_config(Path(__file__).resolve().parent / "evaluation/configs/mapping.toml"),
                                       reuse_equivalent_ontology=True,
                                       external_mapping=Path(mapping_file).resolve() if mapping_file else None,
                                       external_bundle=bundle.ontology.parent)
            evaluator = Evaluator(PIPELINE.parent, registry, Path(temporary.name) / "answers")
            history, final = answer_timeline(PIPELINE.parent, result_file.parent.resolve(), result,
                                            contains_answer, claims_unsolvable, bundle_override=bundle.ontology.parent)
            scores = {str(n): evaluator.score(result, case, item["answer"], item["answer_bundle"], str(n))
                      for n, item in history.items()}
            scores["final"] = evaluator.score(result, case, final["answer"], final["answer_bundle"], "final")
            independent = scores
            result["evaluation_mapping_registry"] = list(registry.records.values())
        finally:
            temporary.cleanup()

    def independent_gold(score):
        if score["task_correct"] is None:
            return None
        details = score.get("details") or {}
        return {"conforms": score["gold_conforms"] if score["gold_conforms"] is not None else False,
                "unsolvable": False, "violations": details.get("violations", []),
                "raw_report": details.get("raw_report", ""), "format_followed": True,
                "graded_block": score.get("graded_block"), "evaluation_status": score["validation_status"],
                "error": score.get("error"), "diagnostics": details if "violations" not in details else None}

    def gold_of(answer, reply=None):
        if answer is None or claims_unsolvable(answer):
            return None
        if independent is not None:
            gold = independent_gold(independent[str(reply)])
            return gold["conforms"] if gold else None
        return bool(checker.score(answer)["conforms"])

    old = {k: result.get(k) for k in ("gold_result", "gold_conforms", "loop_vs_gold", "outcome")}
    round_result = result["round_validator_result"]
    final_unsolvable = claims_unsolvable(result.get("answer") or "")
    if not final_unsolvable:
        gold = independent_gold(independent["final"]) if independent is not None else checker.score(result["answer"])
        result.update(gold_result=gold, gold_conforms=gold["conforms"] if gold else None,
                      loop_vs_gold=loop_vs_gold(round_result, gold), outcome=outcome(gold, case.expected_solvable) if gold else None)
    else:
        result.update(gold_result=None, gold_conforms=None, loop_vs_gold=None,
                      outcome="unsolvable_wrong" if case.expected_solvable else "unsolvable_correct")
    selected_file = str(mapping_file) if mapping_file else next((r.get("mapping_file") for r in result.get("evaluation_mapping_registry", []) if r.get("mapping_file")), None)
    result.update(gold_pending=not final_unsolvable and result.get("gold_result") is None,
                  gold_mapping_file=selected_file,
                  gold_before_rescore=old)

    summary = result.get("revision")
    if summary:   # C+R: one call B reply per round, so reply n is <model>_round<n>.txt
        label = re.sub(r"[^A-Za-z0-9._-]", "_", result["model"])
        replies, last_answer = {}, None
        for n in range(1, result["rounds"] + 1):
            file = result_file.parent / f"{label}_round{n}.txt"
            reply = file.read_text(encoding="utf-8") if file.is_file() else ""
            if contains_answer(reply):
                last_answer = reply
            replies[n] = last_answer if not claims_unsolvable(last_answer or "UNSOLVABLE") else None
        for choice in summary["choices"]:
            gold = gold_of(replies.get(choice["reply"]), choice["reply"])
            choice["gold_conforms"] = gold
            choice["right_choice"] = (None if gold is None else
                                      (choice["choice"] == "request") == (choice["loop_conforms"] != gold))
        for revision in summary["revisions"]:
            gold = gold_of(replies.get(revision["reply"]), revision["reply"])
            for key in ("answer_before", "answer_after"):
                if revision.get(key):
                    revision[key]["gold_conforms"] = gold
        result["revision"] = revision_summary(summary["choices"], summary["revisions"], summary.get("final_shapes"))
    result_file.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", type=Path, required=True, help="a run folder, or a folder above run folders")
    ap.add_argument("--mapping", type=Path, help="Independent Call C namespace/terms mapping; never the answer's mapping. "
                    "Committed J artifacts may instead be resolved through the evaluation manifest.")
    ap.add_argument("--force", action="store_true", help="also rescore results that already have a gold score")
    args = ap.parse_args()
    vocabulary = load_mapping(args.mapping) if args.mapping else None
    done = 0
    for file in sorted(args.results.rglob("result.json")):
        if "revisions" in file.parts:
            continue
        result = rescore(file, vocabulary, args.mapping, args.force)
        if result is not None:
            done += 1
            print(f"{file.parent.name}: {result['outcome']} (loop vs gold: {result['loop_vs_gold']})")
    print(f"Rescored {done} result(s)" + (f" with {args.mapping}" if args.mapping else ""))


if __name__ == "__main__":
    main()
