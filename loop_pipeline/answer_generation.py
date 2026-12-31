

import json
import os
import re
import sys
import threading
import time
try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib
from collections import Counter
from datetime import datetime
from pathlib import Path

from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR.parent))  # repo root, for verbalizer.py

from loop_pipeline.verbalizer import CONFIRMATION, DEFERRED_MODES, FOOTER, MODES, verbalize
from Problem_instance_generator.solver import passes_precheck, solve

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


# ---------------------------------------------------------------- config

def load_config(path):
    """Read a TOML run config. Paths in it are relative to max_pipeline/."""
    with open(path, "rb") as f:
        cfg = tomllib.load(f)

    for key in ("problem_file", "ontology_file", "rules_file", "shacl_file"):
        cfg["input"][key] = BASE_DIR / cfg["input"][key]
    cfg["output"]["dir"] = BASE_DIR / cfg["output"]["dir"]
    cfg["output"]["log_file"] = BASE_DIR / cfg["output"]["log_file"]
    run = cfg["run"]
    run["answer_file"] = BASE_DIR / run["answer_file"] if run["answer_file"] else None

    if not isinstance(run["precheck"], bool):
        raise ValueError(f"{path}: precheck must be true or false")
    if run["max_rounds"] < 1:
        raise ValueError(f"{path}: max_rounds must be at least 1")
    if not run["check"] and (run["answer_file"] or run["max_rounds"] > 1):
        raise ValueError(f"{path}: answer_file and max_rounds > 1 need check = true")
    if run["answer_file"] and not run["answer_file"].is_file():
        raise ValueError(f"{path}: answer_file not found: {run['answer_file']}")
    if cfg["feedback"]["mode"] not in MODES:
        raise ValueError(f"{path}: feedback mode must be one of {MODES}")
    check_consistency_mode(cfg["input"], path)
    check_max_tokens(cfg["llm"], path)
    return cfg


def check_max_tokens(llm, path):
    """[llm] max_tokens (optional): output-token limit sent with every request.

    Not set (default, as in all earlier experiments): no limit is sent and the server default applies
    (4096 completion tokens on MAKI), which reasoning models such as qwen3.8-flash-next often use up on
    Hard problems before they write the answer (empty reply, finish_reason = "length").
    """
    value = llm.get("max_tokens")
    if value is not None and (isinstance(value, bool) or not isinstance(value, int) or value < 1):
        raise ValueError(f"{path}: max_tokens must be a positive integer")


def check_consistency_mode(inp, path):
    """[input] consistency: "python" (default, as in all earlier experiments) or "shacl"."""
    inp.setdefault("consistency", "python")
    if inp["consistency"] not in ("python", "shacl"):
        raise ValueError(f"{path}: consistency must be \"python\" or \"shacl\"")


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


def is_solvable(problem):
    """False if the problem is certainly unsolvable (necessary conditions only, used by `precheck`).

    Checks capacity in total, for large books (Rule 5), rare books (Rule 6) and per series (Rule 7).
    Topic compatibility (Rule 3) is not checked, so True does not guarantee a solution;
    the exact answer comes from Problem_instance_generator/solver.py (logged as expected_solvable).
    """
    return passes_precheck(problem)


def build_system_prompt(rules, ontology, output_format=OUTPUT_FORMAT):
    return (
        "You are managing a library. Assign each book to exactly one shelf.\n\n"
        f"{rules.strip()}\n\n"
        "The solution must use this OWL ontology (Turtle):\n\n"
        f"{ontology.strip()}\n\n"
        f"{output_format}"
    )


# ---------------------------------------------------------------- statistics

CHECK_FIELDS = ("conforms", "syntax_valid", "unsolvable", "format_followed", "graded_block", "n_violations",
                "by_rule", "by_source", "fixed", "persisting", "new", "fixed_violations", "new_violations")
LLM_FIELDS = ("prompt_tokens", "completion_tokens", "total_tokens", "seconds", "llm_seconds", "finish_reason")
FINAL_FIELDS = ("total_rounds", "unsolvable_identified", "unsolved")


def violation_keys(result):
    """Identify a violation across rounds by (rule, focus), e.g. ("Rule 4", "S1")."""
    return {(v["rule"], v["focus"]) for v in result["violations"]}


def key_names(keys):
    """{("Rule 4", "S1"), ("Given facts", None)} -> ["Given facts @ -", "Rule 4 @ S1"]."""
    return sorted(f"{rule} @ {focus or '-'}" for rule, focus in keys)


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

def run_loop(cfg, problem_text, problem, rules, ontology, run_info, file_prefix="", client=None,
             *, system_prompt=None, check_answer=None, refresh_system_prompt=None):
    """Generate -> check -> feedback loop for one problem. Used by main() and run_batch.py.

    cfg          run config (load_config / run_batch.load_batch_config); uses run, llm, feedback, output
    problem_text user message (problem.txt format); problem: the same problem as a dict (problem_from_text)
    run_info     fields written to every log line (run_id, model, case_id, difficulty, expected_solvable, ...)
    file_prefix  prefix of the answer files, e.g. "easy_001_" in a batch run
    client       OpenAI-compatible client; None = create the MAKI client on the first LLM call
    system_prompt, check_answer: optional replacement prompt and callable taking the model reply
    refresh_system_prompt: optional callable, called after every check; a returned text replaces the
                 system prompt from the next round on (C+R: the revised Loop 1 files), None keeps it
    Returns {"result": last check result, "output": last answer, "outcome": ..., "rounds": n,
             "llm_seconds": LLM response time of all rounds,
             "problem_seconds": end-to-end time of this problem loop}.

    Optional keys in cfg["run"] (used by experiments/e4_time_budget.py; absent = old behaviour):
    time_budget_s       no new round is started once this many seconds of the problem are used up
    time_budget_basis   "problem" (default): end-to-end time since the problem started (LLM calls,
                        checks, feedback); "llm": only the LLM response time of this problem
    Every round logs elapsed_seconds (end-to-end time so far) and llm_seconds_total (LLM time so
    far), so the time at which a round finished can be compared with a budget afterwards.

    UNSOLVABLE (Rule 8) must be confirmed: when the final answer of round r < max_rounds is
    UNSOLVABLE, the loop sends verbalizer.CONFIRMATION instead of the feedback. Two consecutive
    UNSOLVABLE answers end the run as UNSOLVABLE; so does an UNSOLVABLE in the last round
    (max_rounds, also max_rounds = 1) or one that is final because the time budget is used up.

    Optional keys in cfg["feedback"] (absent = old behaviour):
    history       "full" (default): every earlier answer and feedback stays in the conversation;
                  "last": each round sends only the system prompt, the problem, the latest answer and
                  the latest feedback
    footer        replaces verbalizer.FOOTER in the external-feedback modes
    confirmation  replaces verbalizer.CONFIRMATION after an unconfirmed UNSOLVABLE answer
    verbalizer    {"model": name}: a second LLM rewrites the feedback of every failed round in plain English
                  (answer_loop/nl_feedback.py); the footer is added unchanged; each call is logged to
                  <log_file stem>_verbalizer.jsonl

    feedback.mode = "self" or "blind": do not invoke the checker until all generations finish.
    Only a confirmed UNSOLVABLE (claims_unsolvable), max_rounds or (blind only) the time budget
    can stop the loop; every round receives the same neutral instruction (or the neutral
    confirmation after an UNSOLVABLE), and the LAST answer is the run's outcome. Intermediate generation records are retained separately if a later request fails.
    "self" (component ablation) refuses a time budget; "blind" (E4 no-checker control) accepts one.
    """
    problem_start = time.perf_counter()
    run, llm = cfg["run"], cfg["llm"]
    model, max_rounds = llm["model"], run["max_rounds"]
    output_dir, log_file = cfg["output"]["dir"], cfg["output"]["log_file"]
    output_dir.mkdir(parents=True, exist_ok=True)
    expected_solvable = run_info.get("expected_solvable")

    # imported here, not at the top: loop_checker imports from this file
    from loop_pipeline.loop_checker import check, claims_unsolvable, print_result

    if system_prompt is None:
        system_prompt = build_system_prompt(rules, ontology)
    if check_answer is None and run["check"]:
        inp = cfg["input"]
        def check_answer(answer):
            return check(answer, problem, inp["shacl_file"], inp["ontology_file"],
                         inp.get("consistency", "python"))
    file_label = llm.get("file_label", model)
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": problem_text},
    ]
    previous_keys = None
    previous_unsolvable = False   # the previous round's final answer was UNSOLVABLE (for the confirmation)
    result = None
    self_review = cfg["feedback"]["mode"] in DEFERRED_MODES
    deferred_rounds = []
    llm_seconds = 0.0
    time_budget = run.get("time_budget_s")
    if self_review and not run["check"]:
        raise ValueError("self/blind mode requires deferred evaluation (check=true)")
    if cfg["feedback"]["mode"] == "self" and time_budget is not None:
        raise ValueError("self mode allows no time budget (use blind for the time-matched E4 control)")
    history = cfg["feedback"].get("history", "full")
    if history not in ("full", "last"):
        raise ValueError(f"feedback history must be 'full' or 'last', not {history!r}")
    confirmation = cfg["feedback"].get("confirmation") or CONFIRMATION
    claim_check = cfg["feedback"].get("claim_check")   # None (default), "fallback" or "facts", see unsolvable_claim.py
    if claim_check not in (None, "fallback", "facts"):
        raise ValueError(f"claim_check must be 'fallback', 'facts' or absent, not {claim_check!r}")
    claim = None
    reviewer = cfg["feedback"].get("second_opinion")   # None (default) or {"model": ...}, see second_opinion.py
    reviews = 0
    needed = int(cfg["feedback"].get("unsolvable_confirmations", 2))   # UNSOLVABLE answers in a row that settle it
    if needed < 1:
        raise ValueError("unsolvable_confirmations must be 1 or more")
    best_attempt = cfg["feedback"].get("best_attempt")   # text asked once, before the first confirmation
    attempt_asked = False
    streak = 0   # UNSOLVABLE answers in a row before this round
    if reviewer and (self_review or not run["check"]):
        raise ValueError("a second opinion needs the checker in the loop (no self/blind review modes)")
    footer = cfg["feedback"].get("footer")
    verbalizer = cfg["feedback"].get("verbalizer")
    budget_basis = run.get("time_budget_basis") or "problem"
    if budget_basis not in ("problem", "llm"):
        raise ValueError(f"time_budget_basis must be 'problem' or 'llm', not {budget_basis!r}")

    proved = False   # the last UNSOLVABLE answer was proved by its own counts (claim check)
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
                client = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"])
            sending = run_info.get("problem_file", "problem") if round_no == 1 else "feedback"
            print(f"\n=== Round {round_no}/{max_rounds}: sending {sending} to {model}...")
            start = time.perf_counter()
            sampling = {"seed": llm["seed"]} if llm.get("seed") is not None else {}
            if llm.get("max_tokens") is not None:   # only sent when configured: older configs keep the server default
                sampling["max_tokens"] = llm["max_tokens"]
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=llm["temperature"],
                **sampling,
            )
            output = response.choices[0].message.content or ""
            usage = response.usage
            response_seconds = round(time.perf_counter() - start, 2)
            llm_stats.update(
                prompt_tokens=usage.prompt_tokens if usage else None,
                completion_tokens=usage.completion_tokens if usage else None,
                total_tokens=usage.total_tokens if usage else None,
                seconds=response_seconds,       # legacy name: per-round LLM response time
                llm_seconds=response_seconds,   # explicit name for new logs
                finish_reason=response.choices[0].finish_reason,
                response_id=getattr(response, "id", None),
                served_model=getattr(response, "model", None),
                system_fingerprint=getattr(response, "system_fingerprint", None),
            )
            llm_seconds += response_seconds

            # one file per round; {prefix}{model}_raw.txt always holds the latest answer (default input of loop_checker.py)
            output_file = output_dir / f"{file_prefix}{file_label}_round{round_no}.txt"
            output_file.write_text(output, encoding="utf-8")
            (output_dir / f"{file_prefix}{file_label}_raw.txt").write_text(output, encoding="utf-8")
            print(f"Response saved in {output_file}")

        result = check_answer(output) if run["check"] and not self_review else None
        if refresh_system_prompt is not None:
            refreshed = refresh_system_prompt()
            if refreshed is not None:
                messages[0] = {"role": "system", "content": refreshed}
        if result:
            print()
            print_result(result, output_file.name)

        # Rule 8: the final answer is UNSOLVABLE. Self-review modes never check inside the loop, so
        # there the same predicate as in check() decides. An UNSOLVABLE counts once it is confirmed
        # (two consecutive rounds) or when no round is left to confirm it.
        unsolvable = result["unsolvable"] if result is not None else claims_unsolvable(output)
        # claim_check "fallback": a reason whose counts prove the problem unsolvable ends the run at once;
        # any other UNSOLVABLE keeps the confirmation (two rounds in a row, or the last round).
        claim = None
        if claim_check and unsolvable:
            from loop_pipeline.answer_loop.unsolvable_claim import check_claim
            claim = check_claim(output, problem, facts=claim_check == "facts")
        verified = claim is not None and claim["status"] == "supported"
        proved = verified
        # second opinion: a stronger model answers the same problem once, before the confirmation round
        opinion = None
        if (reviewer and unsolvable and not verified and not previous_unsolvable
                and round_no < max_rounds and reviews < reviewer.get("max_calls", 2)):
            from loop_pipeline.answer_loop.second_opinion import second_opinion
            if client is None:
                client = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"])
            print(f"\nAsking {reviewer['model']} for a second opinion on the UNSOLVABLE answer...")
            opinion = second_opinion(client, reviewer["model"], messages, check_answer,
                                     temperature=reviewer.get("temperature", llm["temperature"]),
                                     max_tokens=reviewer.get("max_tokens"))
            reviews += 1
            (output_dir / f"{file_prefix}{file_label}_round{round_no}_review.txt").write_text(
                opinion["reply"], encoding="utf-8")
            print(f"Second opinion: {opinion['verdict']} ({opinion['seconds']} s)")
        reviewed_unsolvable = opinion is not None and opinion["verdict"] == "unsolvable"
        confirmed = unsolvable and (streak + 1 >= needed or round_no == max_rounds or verified or reviewed_unsolvable)
        elapsed = time.perf_counter() - problem_start   # compared unrounded, logged rounded
        elapsed_seconds = round(elapsed, 2)
        used = elapsed if budget_basis == "problem" else llm_seconds
        over_budget = time_budget is not None and used >= time_budget
        stopped_regularly = (confirmed or round_no == max_rounds
                             or (not self_review and (result is None or result["conforms"])))
        final = stopped_regularly or over_budget
        run_outcome = outcome(result, expected_solvable) if final else None
        # Per-problem end-to-end time through final validation. This includes all LLM calls,
        # checks, feedback construction and answer-file writes, but not batch preparation.
        problem_seconds = round(time.perf_counter() - problem_start, 2) if final else None
        record = {
            **run_info,
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "round": round_no,
            "answer_source": answer_source,
            "answer_file": output_file.name,
            **round_stats(result, previous_keys),
            **llm_stats,
            "final": final,
            "outcome": run_outcome,
            **final_stats(run_outcome, expected_solvable, round_no, final),
            "problem_seconds": problem_seconds,
            "elapsed_seconds": elapsed_seconds,              # end-to-end time at the end of this round
            "llm_seconds_total": round(llm_seconds, 2),     # LLM time of this problem so far
            "time_budget_s": time_budget,
            "time_budget_basis": budget_basis if time_budget is not None else None,
            "stopped_by_budget": bool(final and over_budget and not stopped_regularly),
            "prompt_version": run_info.get("prompt_version", PROMPT_VERSION),
            "confirmation_requested": unsolvable and not final,   # this UNSOLVABLE gets the confirmation
            "unsolvable_confirmed": confirmed and previous_unsolvable,
            **({"claim_check": claim["status"] if claim else None,
                "claim_rules": claim["rules"] if claim else None,
                "claim_fact_errors": claim["fact_errors"] if claim else None} if claim_check else {}),
            **({"second_opinion": ({k: v for k, v in opinion.items() if k != "reply"} if opinion else None)}
               if reviewer else {}),
            "stop_reason": ("unsolvable_verified" if verified else
                            "unsolvable_second_opinion" if reviewed_unsolvable else
                            "unsolvable_confirmed" if confirmed and previous_unsolvable else
                            "unsolvable_accepted" if confirmed and needed == 1 and round_no < max_rounds else
                            "unsolvable_last_round" if confirmed else
                            "conforms" if result and result["conforms"] else
                            "max_rounds" if round_no == max_rounds else
                            "time_budget" if over_budget else
                            "unchecked" if final else None),
            "round_outcome": outcome(result, expected_solvable),
            "feedback_received": messages[-1]["content"] if round_no > 1 else None,
            "evaluation_deferred": self_review,
            "violations": result["violations"] if result else None,
        }
        if self_review:
            deferred_rounds.append((output, record))
            # Preserve usage/latency even if a subsequent request fails. These are
            # generation records, not evaluation records; the runner archives them.
            append_log(log_file.with_name(log_file.stem + "_generation.jsonl"), record)
        else:
            append_log(log_file, record)
        if unsolvable:
            status = ("verified by its counts" if verified else
                      "confirmed by a second opinion" if reviewed_unsolvable else
                      "confirmed" if confirmed and previous_unsolvable else "last round" if confirmed else
                      "time budget used up" if final else "asking for confirmation")
            print(f"\nThe model answered UNSOLVABLE in round {round_no} ({status}):\n{output.strip()}")
        if final:
            break

        previous_keys = violation_keys(result) if result is not None else None
        streak = streak + 1 if unsolvable else 0
        previous_unsolvable = unsolvable
        if unsolvable:
            feedback = confirmation
            if best_attempt and not attempt_asked and streak == 1:   # first claim: ask for an attempt to check
                feedback, attempt_asked = best_attempt, True
            if opinion is not None and opinion["verdict"] == "solvable":
                from loop_pipeline.answer_loop.second_opinion import SOLVABLE_NOTICE
                feedback = SOLVABLE_NOTICE
            if claim is not None and claim["message"]:   # the numbers / facts of the problem first
                feedback = f"{claim['message']}\n{feedback}"
        elif verbalizer and result is not None and not result["conforms"]:
            from loop_pipeline.answer_loop.nl_feedback import rephrase
            if client is None:
                client = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"])
            report = verbalize(result, cfg["feedback"]["mode"], footer="").strip()
            plain, nl_stats = rephrase(report, client, verbalizer["model"], max_tokens=verbalizer.get("max_tokens"))
            feedback = f"{plain}\n{footer if footer is not None else FOOTER}"
            append_log(log_file.with_name(log_file.stem + "_verbalizer.jsonl"),
                       {**run_info, "round": round_no, **nl_stats, "report": report, "plain": plain})
        elif footer is not None:
            feedback = verbalize(result, cfg["feedback"]["mode"], footer=footer)
        else:
            feedback = verbalize(result, cfg["feedback"]["mode"])
        print(f"\nFeedback for round {round_no + 1}:\n{feedback}")
        if history == "last":   # drop the earlier answers and feedback; keep system prompt and problem
            del messages[2:]
        messages += [
            {"role": "assistant", "content": output},
            {"role": "user", "content": feedback},
        ]

    # No checker invocation occurs in the S1 generation loop. Score every saved
    # answer only after generation has stopped, and use the LAST answer for SSR.
    if self_review:
        previous_keys = None
        for answer, record in deferred_rounds:
            result = check_answer(answer)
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

    if result and not result["conforms"] and not result["unsolvable"]:
        print(f"\nNo valid solution after {round_no} round(s).")
    if run_outcome:
        print(f"Outcome: {run_outcome} (expected solvable: {expected_solvable})")
    return {"result": result, "output": output, "outcome": run_outcome, "rounds": round_no,
            "proved_unsolvable": proved,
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

    if run["precheck"] and not is_solvable(problem):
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
