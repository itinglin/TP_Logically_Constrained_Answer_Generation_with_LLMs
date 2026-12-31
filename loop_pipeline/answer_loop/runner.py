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
from .problems import DATASETS, PIPELINE, ROOT, VARIANTS, ProblemCase, resolve_dataset
from .revision import MAX_REQUESTS, RevisionChecker, contains_answer, revision_instructions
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

# Loop 2 prompt v3 (2026-12-13): the Loop 2 answer prompts change the shared OUTPUT_FORMAT / OWN_FORMAT text
# in these places only, so that the other pipelines (E4, run_batch) keep their prompts.
STEPS_V2 = """Work step by step before you answer:
1. Assign every book to a shelf.
2. Check your assignment, shelf by shelf, against every rule.
3. If a rule is broken, change the assignment and check again.
4. Only if no assignment can satisfy all rules, the problem is unsolvable.
"""
# Step 4 is new: all false accepts of the 2026-12-11 C / C+R run were miscopied facts of the problem.
# Step 5 asks for a reason before UNSOLVABLE: weaker models declared solvable problems UNSOLVABLE.
STEPS_V3 = """Work step by step before you answer:
1. Assign every book to a shelf.
2. Check your assignment, shelf by shelf, against every rule.
3. If a rule is broken, change the assignment and check again.
4. Compare your graph with the problem text, book by book and shelf by shelf, in the order of the problem:
   every ID and every stated value (topic, size, rarity, series, capacity, collection) must be exactly as
   given. Fix every value that differs.
5. Only if no assignment can satisfy all rules, the problem is unsolvable. A failed attempt is not enough:
   you must be able to show why no assignment can work.
"""
# Optional (--prompt-table): the problem is copied into a table before anything is assigned. Replies that
# declared a solvable problem UNSOLVABLE often misread one value (a book that is only Rare taken as Large).
TABLE_STEP = """Before you assign anything, copy the problem into a table, exactly as given: one row per book
(ID, topic, size, rare, series) and one row per shelf (ID, capacity, size, collection). A value that is not given
has its default (size Normal, not rare, no series, collection General). Use only the values of this table in
every step below.

"""
UNSOLVABLE_V2 = ("- If there is no solution (Rule 8): explain why, then end with a last line that contains only "
                 "the word UNSOLVABLE.")
UNSOLVABLE_V3 = ("- If there is no solution (Rule 8): give the reason with the numbers of the problem: name the rule "
                 "or rules, and show the count that cannot be met (for example: \"Rule 5: 5 books are Large, but "
                 "the Oversized shelves hold only 4 books in total\"). Then end with a last line that contains only "
                 "the word UNSOLVABLE.")
# Individual names: pv3b answers renamed B1 to :Book1 (free naming), which breaks every ID check.
ID_NAMES = ("Name every book and every shelf exactly by its ID in the problem, in the namespace above: :B1, :S1 "
            "and so on (not :Book1, :book_B1 or :Shelf1).\n")
SHELF_NAMES = ("Name every shelf exactly by its ID in the problem, in the namespace above: :S1, :S2 and so on "
               "(not :Shelf1).\n")
NO_ONTOLOGY = "Do not repeat the ontology"

# Feedback texts of the Loop 2 answer loops (replace verbalizer.FOOTER / CONFIRMATION there only).
# The old footer offered UNSOLVABLE as a way out after every failed answer.
LOOP2_FOOTER = ("Fix all problems. Check every rule again, shelf by shelf, and compare every value of your graph "
                "with the problem text before you answer. End your reply with the complete corrected graph in a "
                "```turtle block. Answer UNSOLVABLE only if you can show that no assignment satisfies all rules: "
                "name the rule or rules and the count from the numbers of the problem that cannot be met. The "
                "problems listed above are not such a reason.")
LOOP2_CONFIRMATION = ("Check your reason for UNSOLVABLE step by step against the numbers in the problem. If a step "
                      "is wrong, or if you find an assignment that satisfies all rules, end your reply with the "
                      "complete graph in a ```turtle block. If the reason holds, repeat it briefly and end your "
                      "reply with a last line containing only UNSOLVABLE.")
# Optional (--unsolvable-retry assumptions): the second look at an UNSOLVABLE answer asks for the choices the
# model made itself and for a different try, instead of only repeating the check. In the replies that declared a
# solvable problem UNSOLVABLE, most "must be on S" statements were choices, not consequences of the rules.
LOOP2_CONFIRMATION_ASSUMPTIONS = (
    "Before you keep UNSOLVABLE, list the choices you made yourself in your reasoning: every placement that you "
    "fixed because you tried it, not because a rule forces it. Then change at least one of these choices (put "
    "those books on other shelves) and try again to build a complete assignment. If you find an assignment that "
    "satisfies all rules, end your reply with the complete graph in a ```turtle block. If every choice you tried "
    "leads to a rule that cannot be met, repeat your reason briefly and end your reply with a last line "
    "containing only UNSOLVABLE.")
# Optional (--unsolvable-retry best-attempt): the loop works well on answers it can check and not at all on an
# UNSOLVABLE claim. The first claim is therefore answered with a request for the closest complete assignment, which
# the checker judges and reports on like any answer; a later UNSOLVABLE is confirmed in the usual way.
LOOP2_BEST_ATTEMPT = (
    "Do not give up yet. Even if you think the problem is impossible, end your reply with the complete assignment "
    "that comes closest to satisfying all rules, in the answer format (the ```turtle block). We will check it and "
    "tell you which rules it breaks, so that you can repair it. Answer UNSOLVABLE again only if your repairs fail "
    "and you can show why no assignment can work.")
PROMPT_VERSIONS = {"A": "sprint2_answer_v3_no_shacl", "C": "sprint2_answer_v3", "C+R": "sprint2_answer_v3_revision"}

# Mapping-first (2026-12-13, free naming with a mapping in the loop): the answer gives only its placements.
# The checker adds the facts of the problem itself, written in the model's names through its ### MAPPING,
# so a fact cannot be miscopied and the final score needs no separate check of restated facts.
# PV2c keeps the full graph: its books have no IDs and are told apart only by their restated attributes.
FULL_GRAPH_START = "Include every book and every shelf of the problem with exactly the IDs and values given:"
FULL_GRAPH_END = "Assign every book to a shelf with :storedOn.\n"
PLACEMENTS_ONLY = """Give only your placements: one :storedOn triple for every book of the problem, from the book ID to
the shelf ID (for example :B1 :storedOn :S2 .), written with the ontology's own term for :storedOn.
Do not restate the facts of the problem (topics, sizes, rarity, series, capacities, collections, the topic
hierarchy): the checker adds them from the problem itself, in the ontology's names given by your ### MAPPING.
"""
STEP4_V3 = """4. Compare your graph with the problem text, book by book and shelf by shelf, in the order of the problem:
   every ID and every stated value (topic, size, rarity, series, capacity, collection) must be exactly as
   given. Fix every value that differs.
"""
STEP4_PLACEMENTS = """4. Compare your placements with the problem text: every book ID of the problem appears exactly once,
   on a shelf ID of the problem.
"""
# Gold placements-only (2026-12-15): the gold arm with the answer contract of mapping-first. The names are the
# gold names, so there is no ### MAPPING; the checker adds the problem facts and the loop check is the final score.
GOLD_PLACEMENTS_ONLY = """Give only your placements: one :storedOn triple for every book of the problem, from the book ID to
the shelf ID (for example :B1 :storedOn :S2 .).
Do not restate the facts of the problem (topics, sizes, rarity, series, capacities, collections, the topic
hierarchy): the checker adds them from the problem itself.
"""
GOLD_PLACEMENTS_SUFFIX = "_placements_only"
GOLD_PLACEMENTS_FOOTER = ("Fix all problems. Check every rule again, shelf by shelf, with the values of the problem "
                          "text. End your reply with your corrected placements in a ```turtle block. Answer "
                          "UNSOLVABLE only if you can show that no assignment satisfies all rules: name the rule or "
                          "rules and the count from the numbers of the problem that cannot be met. The problems "
                          "listed above are not such a reason.")
MAPPING_FIRST_SUFFIX = "_mapping_first"
MAPPING_FIRST_FOOTER = ("Fix all problems. Check every rule again, shelf by shelf, with the values of the problem text, "
                        "and check that every term of your ### MAPPING has the meaning of its name. End your reply "
                        "with the ### MAPPING section and your corrected placements in a ```turtle block. Answer "
                        "UNSOLVABLE only if you can show that no assignment satisfies all rules: name the rule or "
                        "rules and the count from the numbers of the problem that cannot be met. The problems listed "
                        "above are not such a reason.")


def placements_only(answer_format, text=PLACEMENTS_ONLY):
    """Turn a v3 answer format (after loop2_format) into the placements-only format.

    text: PLACEMENTS_ONLY (mapping-first, names through the ### MAPPING) or GOLD_PLACEMENTS_ONLY (gold names).
    """
    for old in (FULL_GRAPH_START, FULL_GRAPH_END, STEP4_V3, "; the graph contains only the books, shelves, topics and series."):
        if old not in answer_format:
            raise ValueError(f"answer format changed, cannot apply the mapping-first text: {old[:40]!r}")
    start = answer_format.index(FULL_GRAPH_START)
    end = answer_format.index(FULL_GRAPH_END) + len(FULL_GRAPH_END)
    return (answer_format[:start] + text + answer_format[end:]).replace(STEP4_V3, STEP4_PLACEMENTS).replace(
        "; the graph contains only the books, shelves, topics and series.", ".")


def is_mapping_first(bundle, case):
    """Mapping in the loop written by call B, and a variant whose books have IDs."""
    return bundle.mapping_source == "call_b" and case.variant != "pv2c"


def is_gold_placements(bundle, case):
    """Gold names, placements-only answers (--gold-answer placements), and a variant whose books have IDs."""
    return bundle.placements_only and bundle.mapping_source == "none" and case.variant != "pv2c"


def loop2_format(answer_format, anonymous, table=False):
    """Apply the v3 changes (fact check step, ID names, reason for UNSOLVABLE) to an answer format text."""
    for old in (STEPS_V2, UNSOLVABLE_V2, NO_ONTOLOGY):
        if old not in answer_format:
            raise ValueError(f"answer format changed, cannot apply the Loop 2 v3 text: {old[:40]!r}")
    names = SHELF_NAMES if anonymous else ID_NAMES
    steps = TABLE_STEP + STEPS_V3 if table else STEPS_V3
    return (answer_format.replace(STEPS_V2, steps).replace(UNSOLVABLE_V2, UNSOLVABLE_V3)
            .replace(NO_ONTOLOGY, names + NO_ONTOLOGY, 1))


ANONYMOUS_IDS = """Include every book and shelf with the values given, and keep the given shelf IDs.
Give each anonymous book its own unique local ID, even when several have identical attributes.
For example, use :B1, :B2, and so on. Only the counts and attributes determine which books are expected."""


def make_prompt(rules, ontology, bundle, case, show_shacl=True, revisable=False, max_requests=MAX_REQUESTS,
                table=False):
    """Build the answer prompt shared by V1 and V2.

    Both versions show the Loop 1 ontology and the Loop 1 SHACL, so the prompt is
    identical and the versions differ only in the validator used in the loop.

    show_shacl=False is variant A: the model sees the ontology and the problem but not the SHACL.
    The SHACL is still used in the loop to check every answer.
    revisable=True is variant C+R: the prompt of C plus the instructions for a revision request.
    table=True: the answer starts with a table of the problem (TABLE_STEP).
    """
    extra = revision_instructions(max_requests) if revisable else ""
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
        answer_format = loop2_format(answer_format, case.variant == "pv2c", table)
        prompt = build_system_prompt(rules, ontology, output_format=answer_format)
        if show_shacl:
            prompt += shacl_label + bundle.shacl.read_text(encoding="utf-8")
        return prompt + extra
    if bundle.mapping_source == "call_b":
        # The model maps the standard names itself and reports the mapping in its answer.
        answer_format = loop2_format(answer_format, case.variant == "pv2c", table)
        if is_mapping_first(bundle, case):
            answer_format = placements_only(answer_format)
        answer_format += "\n" + mapping_instructions(load_concepts(bundle.status["difficulty"]))
        prompt = build_system_prompt(rules, ontology, output_format=answer_format)
        if show_shacl:
            prompt += shacl_label + bundle.shacl.read_text(encoding="utf-8")
        return prompt + extra
    rules = vocabulary.model_terms(rules)
    answer_format = vocabulary.model_terms(loop2_format(answer_format, case.variant == "pv2c", table))
    if is_gold_placements(bundle, case):
        answer_format = placements_only(answer_format, GOLD_PLACEMENTS_ONLY)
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
             revisable=False, score_vocabulary=None, defer_gold=False, max_requests=MAX_REQUESTS):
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
    if is_mapping_first(bundle, case) and cfg["feedback"].get("footer") == LOOP2_FOOTER:
        # The v3 footer asks for the complete graph; a mapping-first answer gives its mapping and placements.
        cfg = {**cfg, "feedback": {**cfg["feedback"], "footer": MAPPING_FIRST_FOOTER}}
    gold_placements = is_gold_placements(bundle, case)
    if gold_placements and check != "gold":
        raise ValueError("placements-only answers with the gold names need the gold SHACL check (--gold-answer)")
    if gold_placements and cfg["feedback"].get("footer") == LOOP2_FOOTER:
        cfg = {**cfg, "feedback": {**cfg["feedback"], "footer": GOLD_PLACEMENTS_FOOTER}}
    mode = {"gold": "gold_shacl_placements" if is_gold_placements(bundle, case) else "gold_shacl",
            "python": "python_check"}.get(check, "revision_shacl" if revisable else "generated_shacl")
    table = bool(cfg.get("prompt", {}).get("table"))
    digest = bool(cfg.get("prompt", {}).get("digest"))
    strategy = bool(cfg.get("prompt", {}).get("strategy"))
    restarts = int(cfg["run"].get("restarts", 0))
    if restarts < 0:
        raise ValueError("restarts must be 0 or more")
    if restarts and (revisable or cfg["run"].get("answer_file")):
        raise ValueError("restarts start new conversations: not with C+R or a saved answer")
    if revisable and cfg["feedback"].get("second_opinion"):
        raise ValueError("a second opinion is not available with C+R (the checker would see the reviewer's reply)")
    revision = (RevisionChecker(bundle, case, rules, cfg["output"]["dir"] / "revisions", client=client,
                                score_vocabulary=score_vocabulary, defer_gold=defer_gold,
                                max_requests=max_requests) if revisable else None)
    variant = {"gold": "B", "python": "P"}.get(check) or ("C+R" if revisable else ("C" if show_shacl else "A"))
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
        "consistency_check": bundle.consistency_check,   # own vocabulary: problem-text check (consistency.py)
        "difficulty": bundle.status["difficulty"],
        "naming": bundle.status["naming"],
        "validator": mode,
        "loop2_variant": variant,
        "check": check,
        "prompt_ontology": "gold" if is_gold_bundle(bundle) else "loop1",
        "shacl_in_prompt": show_shacl,
        "expected_solvable": case.expected_solvable,
        "feedback_mode": cfg["feedback"]["mode"],
        "feedback_history": cfg["feedback"].get("history", "full"),
        "verbalizer_model": (cfg["feedback"].get("verbalizer") or {}).get("model"),
        "max_rounds": cfg["run"]["max_rounds"],
        "max_revision_requests": max_requests if revisable else None,
        # v3 (2026-12-13): fact check step, ID names, reason for UNSOLVABLE, request limit, revised files in
        # the prompt; v2: Loop 1 SHACL shown in V1 and V2
        "prompt_version": PROMPT_VERSIONS.get(variant, "sprint2_answer_v3")
                          + (MAPPING_FIRST_SUFFIX if is_mapping_first(bundle, case) else "")
                          + (GOLD_PLACEMENTS_SUFFIX if gold_placements else "")
                          + ("_table" if table else "") + ("_digest" if digest else "")
                          + ("_strategy" if strategy else ""),
        "prompt_table": table,
        "prompt_digest": digest,
        "prompt_strategy": strategy,
        "unsolvable_confirmations": int(cfg["feedback"].get("unsolvable_confirmations", 2)),
        "restarts": restarts,
        "confirmation_style": ("assumptions" if cfg["feedback"].get("confirmation") == LOOP2_CONFIRMATION_ASSUMPTIONS
                               else "best_attempt" if cfg["feedback"].get("best_attempt") else "default"),
        # placements_only: mapping-first answer (### MAPPING + :storedOn triples) or gold placements-only
        # (:storedOn triples in the gold names); full_graph: the answer restates the facts of the problem
        # (own vocabulary, fixed naming, the Sprint 1 gold loop, PV2c)
        "answer_content": "placements_only" if is_mapping_first(bundle, case) or gold_placements else "full_graph",
        "checker_version": "trusted_facts_v1",   # V1 and the final score use decisions + trusted facts
        "mapping_file": str(bundle.mapping_file) if bundle.mapping_file else None,
    }
    run_info.update(shape_metadata(bundle))
    refresh = None
    if revision is not None:
        # After an accepted revision the answering model gets the revised ontology and SHACL.
        def refresh():
            return revision.system_prompt_update(lambda new: make_prompt(
                rules, new.ontology.read_text(encoding="utf-8"), new, case, True, True, max_requests, table))
    problem_text = case.text
    if digest or strategy:
        problem_text = f"{case.text.rstrip()}\n"
        if digest:
            from loop_pipeline.answer_loop.digest import digest_text
            problem_text += f"\n{digest_text(case.facts)}\n"
        if strategy:
            from loop_pipeline.answer_loop.strategy import STRATEGY_TEXT
            problem_text += f"\n{STRATEGY_TEXT}\n"
    prompt = make_prompt(rules, ontology, bundle, case, show_shacl, revisable, max_requests, table)
    answer_checker = ({"gold": checker.gold_placements if gold_placements else checker.gold,
                       "python": checker.python}.get(check) or revision or checker.generated)
    attempts = []   # restarts: a settled UNSOLVABLE is followed by a new conversation (at most `restarts` times)
    for attempt in range(restarts + 1):
        attempt_cfg, attempt_info, prefix = cfg, run_info, ""
        if attempt:
            log_file = cfg["output"]["log_file"]
            attempt_cfg = {**cfg, "output": {**cfg["output"], "log_file": log_file.with_name(f"stats_restart{attempt}.jsonl")}}
            prefix = f"restart{attempt}_"
        if restarts:
            attempt_info = {**run_info, "restart_attempt": attempt}
        loop = run_loop(
            attempt_cfg, problem_text, case.facts, rules, ontology, attempt_info, file_prefix=prefix, client=client,
            system_prompt=prompt, check_answer=answer_checker, refresh_system_prompt=refresh,
        )
        attempts.append(loop)
        # a valid answer or a failed search ends it; so does an UNSOLVABLE proved by its own counts
        if not loop["result"]["unsolvable"] or loop["proved_unsolvable"]:
            break
    final_attempt = len(attempts) - 1
    if final_attempt and not attempts[-1]["result"]["unsolvable"] and not attempts[-1]["result"]["conforms"]:
        final_attempt -= 1   # the new conversation found nothing valid: the settled UNSOLVABLE stands
    loop = attempts[final_attempt]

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
        **({"attempts": len(attempts), "final_attempt": final_attempt + 1,
            "attempt_outcomes": [a["outcome"] for a in attempts],
            "rounds_all_attempts": sum(a["rounds"] for a in attempts)} if restarts else {}),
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
        "llm_seconds": round(sum(a["llm_seconds"] for a in attempts), 2),
        "problem_seconds": round(sum(a["problem_seconds"] for a in attempts), 2),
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
    parser.add_argument("--dataset", choices=tuple(DATASETS),
                        help="Problem set: dev (the 20 Hard problems / CSV levels) or heldout (Problem Sets Heldout, "
                             "cases ho_NNN, wordings pv1 pv2a pv3b), pilot (pi_NNN) or final (Problem Sets Final, "
                             "fi_NNN, wordings pv1 pv3b). Default: from the case ids, else dev")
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
    parser.add_argument("--gold-answer", choices=("full_graph", "placements"), default="full_graph",
                        help="Gold check with --prompt-ontology gold only. full_graph (default, Sprint 1 contract): "
                             "the answer restates every fact and the loop compares them with the given facts; "
                             "placements: the answer gives only its :storedOn placements, the checker adds the "
                             "problem facts, and the loop check is the final score (gold placements-only arm)")
    parser.add_argument("--max-rounds", type=int, help="Default: 3, or 1 when checking a saved answer")
    parser.add_argument("--max-tokens", type=int, help="Optional completion token limit per round")
    parser.add_argument("--temperature", type=float, default=0.7)
    parser.add_argument("--loop-mapping", choices=("call_b", "none"), default="call_b",
                        help="Free naming: call_b (default, mapping-first) = every answer carries a ### MAPPING "
                             "from the names of the rules text to its own ontology terms and gives only its "
                             ":storedOn placements; the checker adds the problem facts through that mapping. "
                             "none = no mapping in the loop, the model restates every fact in its own "
                             "vocabulary, and --mapping (if given) is used for the gold score only")
    parser.add_argument("--consistency-check", choices=("auto", "on", "off"), default="auto",
                        help="Own vocabulary (--loop-mapping none): also compare every answer graph with the "
                             "problem text (book and shelf IDs, numbers, true/false and stated values; no gold "
                             "schema). Its findings are fed back like SHACL violations. auto (default) = on with "
                             "--loop-mapping none; on is only valid there; off = SHACL only (runs before 2026-12-11)")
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
    parser.add_argument("--history", choices=("last", "full"), default="last",
                        help="last (default, v3): each round sends only the problem, the latest answer and the "
                             "latest feedback; full: every earlier round stays in the conversation (runs before "
                             "2026-12-13)")
    parser.add_argument("--max-requests", type=int, default=MAX_REQUESTS,
                        help=f"C+R: revision requests per problem sent to the Loop 1 model (default {MAX_REQUESTS})")
    parser.add_argument("--feedback-mode", choices=("detailed", "raw"), default="detailed",
                        help="detailed (default): one numbered sentence per violation; raw: the pySHACL report")
    parser.add_argument("--verbalizer-model",
                        help="a second LLM (e.g. qwen3.8-27b-thinking) rewrites the feedback of every failed round "
                             "in plain English before it goes back (Ozlem's method; use with --feedback-mode raw)")
    parser.add_argument("--second-opinion", metavar="MODEL",
                        help="when the answering model says UNSOLVABLE, this model (e.g. qwen3.8-27b-thinking) "
                             "answers the same problem once; the loop's checker judges its reply "
                             "(answer_loop/second_opinion.py). Not with C+R")
    parser.add_argument("--unsolvable-retry", choices=("off", "assumptions", "best-attempt"), default="off",
                        help="off (default): the second look at an UNSOLVABLE answer repeats the check; assumptions: "
                             "it asks for the choices the model made itself and for a different try; best-attempt: "
                             "the first UNSOLVABLE gets the request for the closest complete assignment, which is "
                             "checked like any answer")
    parser.add_argument("--unsolvable-confirmations", type=int, default=2, metavar="N",
                        help="UNSOLVABLE answers in a row that settle the problem (default 2: the answer and one "
                             "confirmation; 1: the first UNSOLVABLE answer stands, best with --restarts). Any valid assignment in between wins, so a higher N cuts false UNSOLVABLE "
                             "at the cost of more rounds on unsolvable problems (at most --max-rounds)")
    parser.add_argument("--restarts", type=int, default=0, metavar="N",
                        help="after an UNSOLVABLE answer is settled, start up to N new conversations from the "
                             "beginning (default 0 = off). The first valid assignment wins; if none is found the "
                             "UNSOLVABLE answer stands. Costs up to N+1 times the rounds on unsolvable problems. "
                             "Not with C+R or --answer-file")
    parser.add_argument("--prompt-digest", action="store_true",
                        help="add the totals of the problem (books, capacities, Large / Rare, topics, series) after "
                             "the problem text; counted from the facts, no placement and no verdict")
    parser.add_argument("--prompt-strategy", action="store_true",
                        help="add a working method after the problem text (series as blocks, the most restricted "
                             "books first, fix a shelf early only when a rule forces it); no placement and no verdict "
                             "(answer_loop/strategy.py)")
    parser.add_argument("--prompt-table", action="store_true",
                        help="the answer prompt starts with a table of every book and shelf copied from the problem")
    parser.add_argument("--claim-check", choices=("off", "fallback", "facts"), default="off",
                        help="off (default): an UNSOLVABLE answer needs the confirmation round; fallback: a reason "
                             "whose counts prove the problem unsolvable ends the run at once, and a reason whose "
                             "counts do not hold gets those numbers back before the confirmation; facts: "
                             "fallback, and statements about single books and shelves that differ from the problem "
                             "are listed too (answer_loop/unsolvable_claim.py)")
    parser.add_argument("--answer-file", type=Path, help="Use a saved response for round 1 of one case")
    parser.add_argument("--output-dir", type=Path, default=PIPELINE / "results", help="Parent of the new run directory")
    return parser


def prepare(args, parser, check, revisable=False):
    """Validate the parsed arguments and load everything a run needs. Errors go to parser.error."""
    level = args.difficulty
    variant = args.variant or ("pv1" if level == "Hard" else "csv")
    if level != "Hard" and variant != "csv":
        parser.error("The six Problem Sets variants are only available for Hard.")
    try:
        dataset = args.dataset or resolve_dataset(args.case_ids)
    except ValueError as exc:
        parser.error(str(exc))
    if dataset != "dev" and (level != "Hard" or variant == "csv"):
        parser.error("The held-out problem set uses Hard and the wordings pv1, pv2a, pv3b.")
    variants = DATASETS[dataset]["variants"] if variant == "all" else (variant,)
    default_case = {"heldout": "ho_001", "pilot": "pi_001", "final": "fi_001"}.get(dataset, f"{level.lower()}_001")
    case_ids = None if args.all_cases else args.case_ids or [default_case]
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
    if args.mapping and not args.mapping.is_file():
        parser.error(f"Mapping not found: {args.mapping}")
    if args.mapping and len(bundle_dirs) > 1:
        parser.error("--mapping belongs to one Loop 1 run: add --shape-run NAME or --bundle.")
    try:
        if args.allow_unverified and args.shape_run == "all" and not args.bundle and not gold_prompt:
            parser.error("--allow-unverified needs one Loop 1 run: add --shape-run NAME or --bundle.")
        own = args.loop_mapping == "none"
        if args.consistency_check == "on" and not own:
            parser.error("--consistency-check on applies to --loop-mapping none only: with a mapping the loop "
                         "already checks the decisions against the trusted facts of the problem.")
        if own and check != "loop1":
            parser.error("--loop-mapping none applies to the Loop 1 SHACL check only: the gold and Python "
                         "checks need the answer in the standard names.")
        if args.gold_answer == "placements" and not (check == "gold" and gold_prompt):
            parser.error("--gold-answer placements needs the gold SHACL check with --prompt-ontology gold.")
        if gold_prompt:
            bundles = [replace(gold_bundle(level), placements_only=args.gold_answer == "placements")]
        else:
            # Mapping-first (call_b): a mapping.json in the Loop 1 folder is ignored, call B writes the mapping.
            bundles = [ShapeBundle.load(d, level, mapping=None if own else args.mapping,
                                        require_verified=not args.allow_unverified,
                                        use_trusted=args.use_trusted,
                                        folder_mapping=args.loop_mapping != "call_b") for d in bundle_dirs]
        score_vocabulary = None
        if own:
            if any(b.status["naming"] != "free" for b in bundles):
                parser.error("--loop-mapping none applies to free naming only.")
            bundles = [replace(b, mapping_source="own", vocabulary=Vocabulary(ontology_namespace(b.ontology), {}),
                               consistency_check=args.consistency_check != "off")
                       for b in bundles]
            score_vocabulary = load_mapping(args.mapping) if args.mapping else None
        rules = (PIPELINE / "pipeline_input" / f"rules_{level.lower()}.txt").read_text(encoding="utf-8")
        try:
            cases = ProblemCase.load(level, case_ids, variants, rules, dataset)
        except ValueError as exc:
            parser.error(str(exc))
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
    if args.max_requests < 0:
        parser.error("--max-requests must be 0 or more.")
    if args.restarts < 0:
        parser.error("--restarts must be 0 or more.")
    if args.unsolvable_confirmations < 1:
        parser.error("--unsolvable-confirmations must be 1 or more.")
    if args.restarts and (revisable or args.answer_file):
        parser.error("--restarts needs new conversations: not with C+R or --answer-file.")
    return {"bundles": bundles, "cases": cases, "rules": rules, "llm": llm, "rounds": rounds,
            "score_vocabulary": score_vocabulary, "history": args.history, "max_requests": args.max_requests,
            "feedback_mode": args.feedback_mode, "verbalizer_model": args.verbalizer_model,
            "claim_check": args.claim_check, "unsolvable_retry": args.unsolvable_retry,
            "prompt_table": args.prompt_table, "second_opinion": args.second_opinion,
            "unsolvable_confirmations": args.unsolvable_confirmations, "prompt_digest": args.prompt_digest,
            "restarts": args.restarts, "prompt_strategy": args.prompt_strategy}


def run(args, prepared, check, revisable=False):
    """Run every case with every bundle; returns the new output folder."""
    args.output_dir.mkdir(parents=True, exist_ok=True)
    mode = {"gold": "gold_shacl_placements" if args.gold_answer == "placements" else "gold_shacl",
            "python": "python_check"}.get(check) or (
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
                   revisable=revisable, score_vocabulary=prepared["score_vocabulary"], defer_gold=args.defer_gold,
                   history=prepared["history"], max_requests=prepared["max_requests"],
                   feedback_mode=prepared.get("feedback_mode", "detailed"),
                   verbalizer_model=prepared.get("verbalizer_model"),
                   claim_check=prepared.get("claim_check", "off"),
                   unsolvable_retry=prepared.get("unsolvable_retry", "off"),
                   prompt_table=prepared.get("prompt_table", False),
                   second_opinion=prepared.get("second_opinion"),
                   unsolvable_confirmations=prepared.get("unsolvable_confirmations", 2),
                   prompt_digest=prepared.get("prompt_digest", False),
                   restarts=prepared.get("restarts", 0),
                   prompt_strategy=prepared.get("prompt_strategy", False))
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
               revisable=False, score_vocabulary=None, defer_gold=False, check=None, history="last",
               max_requests=MAX_REQUESTS, feedback_mode="detailed", verbalizer_model=None, claim_check="off",
               unsolvable_retry="off", prompt_table=False, second_opinion=None,
               unsolvable_confirmations=2, prompt_digest=False, restarts=0, prompt_strategy=False):
    """Run every case with one Loop 1 result and write one folder per case."""
    check = resolve_check(check, gold_in_loop)
    for case in cases:
        case_dir = output / case.label
        case_dir.mkdir()
        (case_dir / "problem.txt").write_text(case.text, encoding="utf-8")
        if verbalizer_model:   # the LLM verbalizer rewrites the feedback of every failed round
            feedback_extra = {"verbalizer": {"model": verbalizer_model}}
        else:
            feedback_extra = {}
        if claim_check != "off":
            feedback_extra["claim_check"] = claim_check
        if second_opinion:
            feedback_extra["second_opinion"] = {"model": second_opinion}
        if unsolvable_confirmations != 2:
            feedback_extra["unsolvable_confirmations"] = unsolvable_confirmations
        if unsolvable_retry == "best-attempt":
            feedback_extra["best_attempt"] = LOOP2_BEST_ATTEMPT
        cfg = {
            "llm": llm,
            "run": {"max_rounds": rounds, "check": True, "answer_file": answer_file, "restarts": restarts},
            "feedback": {"mode": feedback_mode, "history": history, "footer": LOOP2_FOOTER,
                         "confirmation": (LOOP2_CONFIRMATION_ASSUMPTIONS if unsolvable_retry == "assumptions"
                                          else LOOP2_CONFIRMATION), **feedback_extra},
            "prompt": {"table": prompt_table, "digest": prompt_digest, "strategy": prompt_strategy},
            "output": {"dir": case_dir, "log_file": case_dir / "stats.jsonl"},
        }
        result = run_case(case, bundle, rules, cfg, check=check, show_shacl=show_shacl,
                          revisable=revisable, score_vocabulary=score_vocabulary, defer_gold=defer_gold,
                          max_requests=max_requests)
        (case_dir / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        shown = result["outcome"] if not result["gold_pending"] else f"gold pending, loop: {result['loop_outcome']}"
        print(f"{case.label}: {shown} ({result['rounds']} round(s))")
