"""The generate -> check -> feedback loop for one problem (run_loop), and a single-problem runner.

    run_loop()        used by run_batch.py and the experiment runners
    call_llm()        one chat completion with its usage and latency
    stop_decision()   when a problem loop ends and why (the only place that decides this)
    main()            python loop_pipeline/answer_generation.py [config.toml]: one problem file

Also here: the output-format part of the system prompt (OUTPUT_FORMAT), the problem-text parser
(parse_problem, parse_topics) and the per-round statistics (round_stats, outcome, final_stats).
"""

import json
import re
import sys
import threading
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

from openai import OpenAI

if not __package__:   # run as a script (python loop_pipeline/answer_generation.py): make the repo root importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from Problem_instance_generator.solver import passes_precheck, solve  # noqa: E402
from loop_pipeline.config import (BASE_DIR, check_consistency_mode, check_max_tokens, client_options,  # noqa: E402, F401
                                  load_config)
from loop_pipeline import loop_checker  # noqa: E402  (check is called as loop_checker.check, so tests can replace it)
from loop_pipeline.loop_checker import CHECKER_VERSION, claims_unsolvable, print_result  # noqa: E402
from loop_pipeline.verbalizer import CONFIRMATION, DEFERRED_MODES, verbalize  # noqa: E402

# Run settings (model, files, rounds, ...) come from a TOML file in configs/
DEFAULT_CONFIG = BASE_DIR / "configs" / "full_loop.toml"

# "- B1: topic Biology, size Normal, rare false" / "- S1: capacity 4, size Oversized, collection Special"
ITEM_LINE = re.compile(r"-\s*([BS]\d+)\s*:\s*(.+)")
ATTRIBUTE = re.compile(r"(\w+)\s+(\w+)")
# Rule 9 in rules.txt: "### 9. Topics and their parent topics", then "- Genetics: parent Biology"
TOPIC_HEADING = re.compile(r"#+\s*(\d+\.)?\s*Topics and their parent topics", flags=re.IGNORECASE)
TOPIC_LINE = re.compile(r"-\s*(\w+)\s*(?::\s*parents?\s+(\w+(?:\s*,\s*\w+)*))?", flags=re.IGNORECASE)
# allowed attributes per section; "topic" and "capacity" are required
BOOK_KEYS = ("topic", "size", "rare", "series")
SHELF_KEYS = ("capacity", "size", "collection")

# Version of OUTPUT_FORMAT + Rule 8 of the rules files, logged in stats.jsonl and experiment.json.
# Increase it whenever one of them changes. The previous format ("return only Turtle", UNSOLVABLE
# first) is the git tag turtle-only-format.
PROMPT_VERSION = "final_answer_v1"

OUTPUT_FORMAT = """Return a complete RDF graph in Turtle syntax.
Use the namespace http://example.org/bookshelf# with the prefix ":", and only the classes and properties of the ontology.
Include every book and every shelf of the problem with exactly the IDs and values given:
- books: a :Book with :bookTopic, and :bookSize, :isRare and :series where given;
- shelves: a :Shelf with :capacity, and :shelfSize and :collection where given;
- topics: every topic of the books as a :Topic; if the rules contain Rule 9, every topic of Rule 9 with its :ParentTopic links;
- series: every series of the problem (if any) as a :Series.
Do not add properties that the problem does not give.
Assign every book to a shelf with :storedOn.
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


# ---------------------------------------------------------------- inputs

def parse_problem(text):
    """Parse problem.txt into dicts of the given attributes (attributes not given are left out).

    books   : {book_id: {"topic": str, "size": str, "rare": bool, "series": str}}
    shelves : {shelf_id: {"capacity": int, "size": str, "collection": str}}
    """
    problem = {"books": {}, "shelves": {}}
    section = None
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.lower().rstrip(":") in ("books", "shelves"):
            section = line.lower().rstrip(":")
            continue
        match = ITEM_LINE.fullmatch(line) if section else None
        if not match or match.group(1)[0] != section[0].upper():
            raise ValueError(f"Cannot parse line in the problem file: {line!r}")
        item, attribute_text = match.groups()
        keys = BOOK_KEYS if section == "books" else SHELF_KEYS

        attributes = {}
        for part in attribute_text.split(","):
            attribute = ATTRIBUTE.fullmatch(part.strip())
            if not attribute or attribute.group(1).lower() not in keys:
                raise ValueError(f"Cannot parse {part.strip()!r} in line {line!r} (allowed: {', '.join(keys)})")
            key, value = attribute.group(1).lower(), attribute.group(2)
            if key == "rare":
                if value.lower() not in ("true", "false"):
                    raise ValueError(f"rare must be true or false in line {line!r}")
                value = value.lower() == "true"
            elif key == "capacity":
                value = int(value)
            attributes[key] = value

        if keys[0] not in attributes:
            raise ValueError(f"Missing {keys[0]} in line {line!r}")
        problem[section][item] = attributes
    return problem


def parse_topics(rules_text):
    """Parse the topic list of Rule 9 in the rules file ("- Genetics: parent Biology").

    topics : {topic: [parent topics]}  (empty list for a top-level topic)
    Returns {} if the rules have no Rule 9 (difficulty Easy / Medium).
    """
    topics = {}
    in_section = False
    for line in rules_text.splitlines():
        line = line.strip()
        if line.startswith("#"):
            in_section = TOPIC_HEADING.match(line) is not None
            continue
        if not in_section or not line:
            continue
        match = TOPIC_LINE.fullmatch(line)
        if not match:
            raise ValueError(f"Cannot parse topic line in the rules file: {line!r}")
        topic, parents = match.groups()
        topics[topic] = [p.strip() for p in parents.split(",")] if parents else []

    unknown = sorted({p for parents in topics.values() for p in parents} - topics.keys())
    if unknown:
        raise ValueError(f"Parent topics missing from the topic list in the rules file: {', '.join(unknown)}")
    return topics


def problem_from_text(problem_text, rules_text):
    """Problem dict from a problem text and the rules of its difficulty level.

    Books and shelves come from the problem text, the topic hierarchy from Rule 9 of the rules.
    Without Rule 9 (Easy / Medium) every topic of the books is a top-level topic.
    """
    problem = parse_problem(problem_text)
    topics = parse_topics(rules_text)
    book_topics = {b["topic"] for b in problem["books"].values()}
    if topics:
        unknown = sorted(book_topics - topics.keys())
        if unknown:
            raise ValueError(f"Book topics not listed in Rule 9 of the rules file: {', '.join(unknown)}")
    else:
        topics = {t: [] for t in sorted(book_topics)}
    problem["topics"] = topics
    return problem


def load_problem(inp):
    """Problem of a run config: books and shelves from problem_file, topics from Rule 9 in rules_file."""
    return problem_from_text(inp["problem_file"].read_text(encoding="utf-8"),
                             inp["rules_file"].read_text(encoding="utf-8"))


def build_system_prompt(rules, ontology):
    return (
        "You are managing a library. Assign each book to exactly one shelf.\n\n"
        f"{rules.strip()}\n\n"
        "The solution must use this OWL ontology (Turtle):\n\n"
        f"{ontology.strip()}\n\n"
        f"{OUTPUT_FORMAT}"
    )


# ---------------------------------------------------------------- statistics

CHECK_FIELDS = ("conforms", "syntax_valid", "unsolvable", "format_followed", "graded_block", "n_violations",
                "by_rule", "by_source", "fixed", "persisting", "new", "fixed_violations", "new_violations")
LLM_FIELDS = ("prompt_tokens", "completion_tokens", "total_tokens", "seconds", "llm_seconds", "finish_reason")
# also logged per LLM round: response_id, served_model, system_fingerprint (call_llm)
FINAL_FIELDS = ("total_rounds", "unsolvable_identified", "unsolved")


def violation_keys(result):
    """Identify a violation across rounds, e.g. ("Rule 4", "S1", None).

    The key is (rule, focus, kind). kind is only used for compare violations: several of them share
    rule and focus ("Given facts" without a focus: missing books, invented books, wrong namespace;
    or two changed attributes of one book) and would otherwise count as one. SHACL violations keep
    (rule, focus), so a shelf that stays over capacity persists although its message changes.
    """
    return {(v["rule"], v["focus"], v.get("kind") if v["source"] == "compare" else None)
            for v in result["violations"]}


def key_names(keys):
    """{("Rule 4", "S1", None), ("Given facts", None, "missing_books")} -> ["Given facts @ -", "Rule 4 @ S1"]."""
    return sorted({f"{rule} @ {focus or '-'}" for rule, focus, *_ in keys})


def round_stats(result, previous_keys):
    """Check statistics of one round; fixed/persisting/new compare with the previous round.

    syntax_valid      1 if the answer is valid Turtle (or UNSOLVABLE), 0 if it could not be parsed
    fixed_violations  violations of the previous round that are gone (new_violations: the reverse)
    All fields are None if the answer was not checked (check = false).
    """
    stats = dict.fromkeys(CHECK_FIELDS)
    if result is None:
        return stats
    keys = violation_keys(result)
    stats.update(
        conforms=result["conforms"],
        syntax_valid=int(not any(v["source"] == "parse" for v in result["violations"])),
        unsolvable=result["unsolvable"],
        format_followed=result.get("format_followed"),
        graded_block=result.get("graded_block"),
        n_violations=len(result["violations"]),
        by_rule=dict(Counter(v["rule"] for v in result["violations"])),
        by_source=dict(Counter(v["source"] for v in result["violations"])),
    )
    if previous_keys is not None:
        stats.update(fixed=len(previous_keys - keys),
                     persisting=len(previous_keys & keys),
                     new=len(keys - previous_keys),
                     fixed_violations=key_names(previous_keys - keys),
                     new_violations=key_names(keys - previous_keys))
    return stats


def outcome(result, expected_solvable):
    """Result of a whole run, compared with the solver's ground truth (logged on the final round).

    solved               valid solution
    unsolvable_correct   the model answered UNSOLVABLE and the problem is unsolvable
    unsolvable_wrong     the model answered UNSOLVABLE, but the problem is solvable
    failed               no valid solution and no correct UNSOLVABLE after the last round
    checker_mismatch     the checker accepted a solution for a problem the solver calls unsolvable (a bug)
    """
    if result is None:
        return None
    if result["unsolvable"]:
        return "unsolvable_correct" if expected_solvable is False else "unsolvable_wrong"
    if result["conforms"]:
        return "checker_mismatch" if expected_solvable is False else "solved"
    return "failed"


def final_stats(run_outcome, expected_solvable, round_no, final):
    """Per-problem statistics, logged on the final round only (None on the other rounds).

    total_rounds           rounds the loop ran before stopping
    unsolvable_identified  unsolvable problems only: 1 if the model answered UNSOLVABLE, else 0
    unsolved               solvable problems only: 1 if the model did not find a valid solution, else 0
    """
    stats = dict.fromkeys(FINAL_FIELDS)
    if not final:
        return stats
    stats["total_rounds"] = round_no
    if run_outcome is not None and expected_solvable is False:
        stats["unsolvable_identified"] = int(run_outcome == "unsolvable_correct")
    if run_outcome is not None and expected_solvable is True:
        stats["unsolved"] = int(run_outcome != "solved")
    return stats


LOG_LOCK = threading.Lock()   # run_batch --parallel: several models append to the same stats.jsonl


def append_log(log_file, record):
    """Append one round as one JSON line; the file is created on first use."""
    line = json.dumps(record, ensure_ascii=False) + "\n"
    with LOG_LOCK:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(line)


# ---------------------------------------------------------------- runtime

def safe_name(model):
    """Model name as part of a file name: "org/model:tag" -> "org_model_tag" (usual names stay unchanged)."""
    return re.sub(r'[\\/:*?"<>|\s]+', "_", model)


def call_llm(client, llm, messages):
    """One chat completion. Returns (reply text, LLM statistics of this request)."""
    options = {"seed": llm["seed"]} if llm.get("seed") is not None else {}
    if llm.get("max_tokens") is not None:   # only sent when configured: older configs keep the server default
        options["max_tokens"] = llm["max_tokens"]
    start = time.perf_counter()
    response = client.chat.completions.create(
        model=llm["model"],
        messages=messages,
        temperature=llm["temperature"],
        **options,
    )
    seconds = round(time.perf_counter() - start, 2)
    usage = response.usage
    stats = dict.fromkeys(LLM_FIELDS)
    stats.update(
        prompt_tokens=usage.prompt_tokens if usage else None,
        completion_tokens=usage.completion_tokens if usage else None,
        total_tokens=usage.total_tokens if usage else None,
        seconds=seconds,       # legacy name: per-round LLM response time
        llm_seconds=seconds,   # explicit name for new logs
        finish_reason=response.choices[0].finish_reason,
        response_id=getattr(response, "id", None),
        served_model=getattr(response, "model", None),
        system_fingerprint=getattr(response, "system_fingerprint", None),
    )
    return response.choices[0].message.content or "", stats


def stop_decision(*, round_no, max_rounds, unsolvable, previous_unsolvable, checked, conforms, deferred,
                  over_budget):
    """Does the problem loop end after this round, and why?

    unsolvable           this round's final answer is UNSOLVABLE
    previous_unsolvable  so was the previous round's (then this one confirms it)
    checked / conforms   the answer was checked inside the loop / and is a valid solution
    deferred             self/blind mode: the checker is not asked inside the loop
    over_budget          the time budget of the problem is used up

    Returns {"final", "stop_reason", "confirmed", "stopped_by_budget"}. stop_reason is None while
    the loop goes on, otherwise the first that applies of:
        unsolvable_confirmed   second UNSOLVABLE in a row
        unsolvable_last_round  UNSOLVABLE in the last round (nothing is left to confirm it)
        conforms               valid solution
        max_rounds             last round, no valid solution
        time_budget            budget used up (also for an unconfirmed UNSOLVABLE)
        unchecked              check = false: one answer, not graded
    """
    last_round = round_no == max_rounds
    confirmed = unsolvable and (previous_unsolvable or last_round)
    stopped_regularly = confirmed or last_round or (not deferred and (not checked or conforms))
    final = stopped_regularly or over_budget
    stop_reason = ("unsolvable_confirmed" if confirmed and previous_unsolvable else
                   "unsolvable_last_round" if confirmed else
                   "conforms" if checked and conforms else
                   "max_rounds" if last_round else
                   "time_budget" if over_budget else
                   "unchecked" if final else None)
    return {"final": final, "stop_reason": stop_reason, "confirmed": confirmed,
            "stopped_by_budget": bool(final and over_budget and not stopped_regularly)}


def evaluate_deferred(deferred_rounds, problem, inp, expected_solvable, log_file, problem_start):
    """self/blind mode: check every saved answer after generation has stopped and log the rounds.

    Returns (check result of the last answer, outcome of the run or None if no round is final).
    """
    previous_keys, result, run_outcome = None, None, None
    for answer, record in deferred_rounds:
        result = loop_checker.check(answer, problem, inp["shacl_file"], inp["ontology_file"], inp.get("consistency", "python"))
        evaluated_outcome = outcome(result, expected_solvable)
        record.update(round_stats(result, previous_keys),
                      round_outcome=evaluated_outcome, violations=result["violations"],
                      outcome=evaluated_outcome if record["final"] else None,
                      **final_stats(evaluated_outcome, expected_solvable, record["round"], record["final"]))
        if record["final"]:
            record["problem_seconds"] = round(time.perf_counter() - problem_start, 2)
            run_outcome = evaluated_outcome
        append_log(log_file, record)
        previous_keys = violation_keys(result)
    return result, run_outcome


def run_loop(cfg, problem_text, problem, rules, ontology, run_info, file_prefix="", client=None):
    """Generate -> check -> feedback loop for one problem. Used by main() and run_batch.py.

    cfg          run config (config.load_config / load_batch_config); uses run, llm, feedback, input, output
    problem_text user message (problem.txt format); problem: the same problem as a dict (problem_from_text)
    run_info     fields written to every log line (run_id, model, case_id, difficulty, expected_solvable, ...)
    file_prefix  prefix of the answer files, e.g. "easy_001_" in a batch run
    client       OpenAI-compatible client; None = create the client on the first LLM call
    Returns {"result": last check result, "output": last answer, "outcome": ..., "rounds": n,
             "llm_seconds": LLM response time of all rounds,
             "problem_seconds": end-to-end time of this problem loop}.

    Optional keys in cfg["run"] (absent = old behaviour):
    time_budget_s       no new round is started once this many seconds of the problem are used up
    time_budget_basis   "problem" (default): end-to-end time since the problem started (LLM calls,
                        checks, feedback); "llm": only the LLM response time of this problem
    on_llm_error        "raise" (default): a failed LLM request propagates to the caller;
                        "continue": the problem ends with one final row, outcome "llm_error" (counted
                        as a failure), and the summary is returned, so a batch goes on
    Every round logs elapsed_seconds (end-to-end time so far) and llm_seconds_total (LLM time so
    far), so the time at which a round finished can be compared with a budget afterwards.

    UNSOLVABLE (Rule 8) must be confirmed: when the final answer of round r < max_rounds is
    UNSOLVABLE, the loop sends verbalizer.CONFIRMATION instead of the feedback. Two consecutive
    UNSOLVABLE answers end the run as UNSOLVABLE; so does an UNSOLVABLE in the last round
    (max_rounds, also max_rounds = 1) or one that is final because the time budget is used up.

    feedback.mode = "self" or "blind": the checker is not asked until all generations finish
    (evaluate_deferred). Only a confirmed UNSOLVABLE, max_rounds or (blind only) the time budget can
    stop the loop; every round receives the same neutral instruction (or the neutral confirmation
    after an UNSOLVABLE), and the LAST answer is the run's outcome. The generation records are also
    written to {log}_generation.jsonl right away, so usage and latency survive a failed request.
    "self" (component ablation) refuses a time budget; "blind" (E4 no-checker control) accepts one.
    """
    problem_start = time.perf_counter()
    run, llm, inp = cfg["run"], cfg["llm"], cfg["input"]
    model, max_rounds, mode = llm["model"], run["max_rounds"], cfg["feedback"]["mode"]
    output_dir, log_file = cfg["output"]["dir"], cfg["output"]["log_file"]
    output_dir.mkdir(parents=True, exist_ok=True)
    expected_solvable = run_info.get("expected_solvable")
    deferred = mode in DEFERRED_MODES
    time_budget = run.get("time_budget_s")
    budget_basis = run.get("time_budget_basis") or "problem"
    on_llm_error = run.get("on_llm_error") or "raise"
    if deferred and not run["check"]:
        raise ValueError("self/blind mode requires deferred evaluation (check=true)")
    if mode == "self" and time_budget is not None:
        raise ValueError("self mode allows no time budget (use blind for the time-matched E4 control)")
    if budget_basis not in ("problem", "llm"):
        raise ValueError(f"time_budget_basis must be 'problem' or 'llm', not {budget_basis!r}")
    if on_llm_error not in ("raise", "continue"):
        raise ValueError(f"on_llm_error must be 'raise' or 'continue', not {on_llm_error!r}")

    messages = [
        {"role": "system", "content": build_system_prompt(rules, ontology)},
        {"role": "user", "content": problem_text},
    ]
    previous_keys = None
    previous_unsolvable = False   # the previous round's final answer was UNSOLVABLE (for the confirmation)
    result, output, run_outcome = None, "", None
    deferred_rounds = []
    llm_seconds = 0.0
    generation_log = log_file.with_name(log_file.stem + "_generation.jsonl")

    def common_fields(round_no):
        return {
            **run_info,
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "round": round_no,
            "llm_seconds_total": round(llm_seconds, 2),     # LLM time of this problem so far
            "time_budget_s": time_budget,
            "time_budget_basis": budget_basis if time_budget is not None else None,
            "prompt_version": PROMPT_VERSION,
            "checker_version": CHECKER_VERSION,
            "feedback_received": messages[-1]["content"] if round_no > 1 else None,
            "evaluation_deferred": deferred,
        }

    for round_no in range(1, max_rounds + 1):
        llm_stats = dict.fromkeys(LLM_FIELDS)
        if round_no == 1 and run.get("answer_file"):
            answer_source = "file"
            output_file = run["answer_file"]
            output = output_file.read_text(encoding="utf-8")
            print(f"\n=== Round 1/{max_rounds}: using saved answer {output_file}")
        else:
            answer_source = "llm"
            if client is None:  # created on the first LLM call, so checking a saved answer needs no API key
                client = OpenAI(**client_options(llm))
            sending = run_info.get("problem_file", "problem") if round_no == 1 else "feedback"
            print(f"\n=== Round {round_no}/{max_rounds}: sending {sending} to {model}...")
            request_start = time.perf_counter()
            try:
                output, llm_stats = call_llm(client, llm, messages)
            except Exception as error:   # timeout, connection, unknown model, ...
                if on_llm_error == "raise":
                    raise
                llm_seconds += time.perf_counter() - request_start
                if deferred:   # grade what was generated before the request failed
                    result, _ = evaluate_deferred(deferred_rounds, problem, inp, expected_solvable, log_file,
                                                  problem_start)
                run_outcome = "llm_error"
                elapsed_seconds = round(time.perf_counter() - problem_start, 2)
                append_log(log_file, {
                    **common_fields(round_no),
                    "answer_source": answer_source,
                    "answer_file": None,
                    **dict.fromkeys(CHECK_FIELDS),
                    **llm_stats,
                    "final": True,
                    "outcome": run_outcome,
                    **final_stats(run_outcome, expected_solvable, round_no, True),
                    "problem_seconds": elapsed_seconds,
                    "elapsed_seconds": elapsed_seconds,
                    "stopped_by_budget": False,
                    "confirmation_requested": False,
                    "unsolvable_confirmed": False,
                    "stop_reason": "llm_error",
                    "round_outcome": None,
                    "truncated": None,
                    "violations": None,
                    "error": f"{type(error).__name__}: {' '.join(str(error).split())[:500]}",
                })
                print(f"\nLLM request failed in round {round_no} ({type(error).__name__}: {error}); "
                      f"the problem is recorded as llm_error.")
                break
            llm_seconds += llm_stats["llm_seconds"]

            # one file per round; {prefix}{model}_raw.txt always holds the latest answer (default input of loop_checker.py)
            output_file = output_dir / f"{file_prefix}{safe_name(model)}_round{round_no}.txt"
            output_file.write_text(output, encoding="utf-8")
            (output_dir / f"{file_prefix}{safe_name(model)}_raw.txt").write_text(output, encoding="utf-8")
            print(f"Response saved in {output_file}")

        truncated = llm_stats["finish_reason"] == "length"   # cut off at the output-token limit
        result = (loop_checker.check(output, problem, inp["shacl_file"], inp["ontology_file"], inp.get("consistency", "python"))
                  if run["check"] and not deferred else None)
        if result:
            print()
            print_result(result, output_file.name)

        # Rule 8: the final answer is UNSOLVABLE. Self-review modes never check inside the loop, so
        # there the same predicate as in check() decides.
        unsolvable = result["unsolvable"] if result is not None else claims_unsolvable(output)
        elapsed = time.perf_counter() - problem_start   # compared unrounded, logged rounded
        used = elapsed if budget_basis == "problem" else llm_seconds
        stop = stop_decision(round_no=round_no, max_rounds=max_rounds, unsolvable=unsolvable,
                             previous_unsolvable=previous_unsolvable, checked=result is not None,
                             conforms=bool(result and result["conforms"]), deferred=deferred,
                             over_budget=time_budget is not None and used >= time_budget)
        final = stop["final"]
        run_outcome = outcome(result, expected_solvable) if final else None
        record = {
            **common_fields(round_no),
            "answer_source": answer_source,
            "answer_file": output_file.name,
            **round_stats(result, previous_keys),
            **llm_stats,
            "final": final,
            "outcome": run_outcome,
            **final_stats(run_outcome, expected_solvable, round_no, final),
            # Per-problem end-to-end time through final validation. This includes all LLM calls,
            # checks, feedback construction and answer-file writes, but not batch preparation.
            "problem_seconds": round(time.perf_counter() - problem_start, 2) if final else None,
            "elapsed_seconds": round(elapsed, 2),               # end-to-end time at the end of this round
            "stopped_by_budget": stop["stopped_by_budget"],
            "confirmation_requested": unsolvable and not final,   # this UNSOLVABLE gets the confirmation
            "unsolvable_confirmed": unsolvable and previous_unsolvable,
            "stop_reason": stop["stop_reason"],
            "round_outcome": outcome(result, expected_solvable),
            "truncated": truncated if answer_source == "llm" else None,
            "violations": result["violations"] if result else None,
        }
        if deferred:
            deferred_rounds.append((output, record))
            # Preserve usage/latency even if a subsequent request fails. These are
            # generation records, not evaluation records; the runner archives them.
            append_log(generation_log, record)
        else:
            append_log(log_file, record)
        if truncated:
            print(f"\nThe reply of round {round_no} was cut off at the output-token limit (finish_reason = length).")
        if unsolvable:
            status = ("confirmed" if previous_unsolvable else "last round" if stop["confirmed"] else
                      "time budget used up" if final else "asking for confirmation")
            print(f"\nThe model answered UNSOLVABLE in round {round_no} ({status}):\n{output.strip()}")
        if final:
            break

        previous_keys = violation_keys(result) if result is not None else None
        previous_unsolvable = unsolvable
        feedback = CONFIRMATION if unsolvable else verbalize(result, mode, truncated=truncated)
        print(f"\nFeedback for round {round_no + 1}:\n{feedback}")
        messages += [
            {"role": "assistant", "content": output},
            {"role": "user", "content": feedback},
        ]

    # No checker invocation occurs in the self/blind generation loop. Score every saved
    # answer only after generation has stopped, and use the LAST answer for the outcome.
    if deferred and run_outcome != "llm_error":
        result, run_outcome = evaluate_deferred(deferred_rounds, problem, inp, expected_solvable, log_file,
                                                problem_start)

    if result and not result["conforms"] and not result["unsolvable"]:
        print(f"\nNo valid solution after {round_no} round(s).")
    if run_outcome:
        print(f"Outcome: {run_outcome} (expected solvable: {expected_solvable})")
    return {"result": result, "output": output, "outcome": run_outcome, "rounds": round_no,
            "llm_seconds": round(llm_seconds, 2),
            "problem_seconds": round(time.perf_counter() - problem_start, 2)}


def main(config_path=DEFAULT_CONFIG, client=None):
    cfg = load_config(config_path)
    inp, run, llm = cfg["input"], cfg["run"], cfg["llm"]
    print(f"Config: {Path(config_path).name}  (answer from: {run['answer_file'] or llm['model']}, "
          f"check: {run['check']}, max rounds: {run['max_rounds']})")

    problem_text = inp["problem_file"].read_text(encoding="utf-8")
    ontology = inp["ontology_file"].read_text(encoding="utf-8")
    rules = inp["rules_file"].read_text(encoding="utf-8")
    problem = load_problem(inp)

    if run["precheck"] and not passes_precheck(problem):
        print("unsolvable (pre-check): the problem is not sent to the LLM")
        return "unsolvable"

    # same for every round of this run; one log line = run_info + round statistics
    run_info = {
        "run_id": f"{datetime.now().astimezone().isoformat(timespec='seconds')}_{Path(config_path).stem}",
        "config": Path(config_path).name,
        "model": llm["model"],
        "temperature": llm["temperature"],
        "problem_file": inp["problem_file"].name,
        "rules_file": inp["rules_file"].name,
        "case_id": None,
        "difficulty": None,
        "expected_solvable": solve(problem) is not None,   # ground truth from the exact solver
        "precheck": run["precheck"],
        "feedback_mode": cfg["feedback"]["mode"],
        "max_rounds": run["max_rounds"],
    }
    summary = run_loop(cfg, problem_text, problem, rules, ontology, run_info, client=client)
    print(f"\nStatistics appended to {cfg['output']['log_file']}")
    return summary["output"]


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CONFIG)
