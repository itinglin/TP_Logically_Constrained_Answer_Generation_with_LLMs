

import json
import os
import re
import sys
import time
import tomllib
from collections import Counter
from datetime import datetime
from pathlib import Path

from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR.parent))  # repo root, for verbalizer.py

from loop_pipeline.verbalizer import verbalize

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

OUTPUT_FORMAT = """Return a complete RDF graph in Turtle syntax.
Use the namespace http://example.org/bookshelf# with the prefix ":", and only the classes and properties of the ontology.
Include every book and every shelf of the problem with exactly the IDs and values given:
- books: a :Book with :bookTopic, and :bookSize, :isRare and :series where given;
- shelves: a :Shelf with :capacity, and :shelfSize and :collection where given;
- topics: every topic as a :Topic, with its :ParentTopic from Rule 9;
- series: every series as a :Series.
Do not add properties that the problem does not give.
Assign every book to a shelf with :storedOn.
Do not explain your answer; return only Turtle RDF.
If there is no valid solution (Rule 8), start your reply with the word UNSOLVABLE instead and give the reason why."""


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
    if cfg["feedback"]["mode"] not in ("raw", "detailed"):
        raise ValueError(f"{path}: feedback mode must be 'raw' or 'detailed'")
    return cfg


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
    """Parse the topic list of Rule 9 in rules.txt ("- Genetics: parent Biology").

    topics : {topic: [parent topics]}  (empty list for a top-level topic)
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

    if not topics:
        raise ValueError("The rules file has no topic list (heading '### 9. Topics and their parent topics')")
    unknown = sorted({p for parents in topics.values() for p in parents} - topics.keys())
    if unknown:
        raise ValueError(f"Parent topics missing from the topic list in the rules file: {', '.join(unknown)}")
    return topics


def load_problem(inp):
    """Problem of a run config: books and shelves from problem_file, topics from Rule 9 in rules_file."""
    problem = parse_problem(inp["problem_file"].read_text(encoding="utf-8"))
    problem["topics"] = parse_topics(inp["rules_file"].read_text(encoding="utf-8"))
    unknown = sorted({b["topic"] for b in problem["books"].values()} - problem["topics"].keys())
    if unknown:
        raise ValueError(f"Book topics not listed in Rule 9 of the rules file: {', '.join(unknown)}")
    return problem


def is_solvable(problem):
    """False if the problem is certainly unsolvable (necessary conditions only).

    Checks capacity in total, for large books (Rule 5), rare books (Rule 6) and per series (Rule 7).
    Topic compatibility (Rule 3) is not checked, so True does not guarantee a solution.
    """
    books, shelves = problem["books"].values(), problem["shelves"].values()

    def capacity(shelf_ok):
        return sum(s["capacity"] for s in shelves if shelf_ok(s))

    def oversized(s): return s.get("size") == "Oversized"
    def special(s): return s.get("collection") == "Special"
    def large(b): return b.get("size") == "Large"
    def rare(b): return b.get("rare", False)

    if len(books) > capacity(lambda s: True):
        return False
    if sum(map(large, books)) > capacity(oversized):
        return False
    if sum(map(rare, books)) > capacity(special):
        return False
    if sum(large(b) and rare(b) for b in books) > capacity(lambda s: oversized(s) and special(s)):
        return False

    # every series needs one shelf that fits all its books and their size / collection needs
    for series in {b["series"] for b in books if "series" in b}:
        members = [b for b in books if b.get("series") == series]
        if not any(s["capacity"] >= len(members)
                   and (oversized(s) or not any(map(large, members)))
                   and (special(s) or not any(map(rare, members)))
                   for s in shelves):
            return False
    return True


def build_system_prompt(rules, ontology):
    return (
        "You are managing a library. Assign each book to exactly one shelf.\n\n"
        f"{rules.strip()}\n\n"
        "The solution must use this OWL ontology (Turtle):\n\n"
        f"{ontology.strip()}\n\n"
        f"{OUTPUT_FORMAT}"
    )


# ---------------------------------------------------------------- statistics

CHECK_FIELDS = ("conforms", "unsolvable", "n_violations", "by_rule", "by_source", "fixed", "persisting", "new")
LLM_FIELDS = ("prompt_tokens", "completion_tokens", "seconds", "finish_reason")


def violation_keys(result):
    """Identify a violation across rounds by (rule, focus), e.g. ("Rule 4", "S1")."""
    return {(v["rule"], v["focus"]) for v in result["violations"]}


def round_stats(result, previous_keys):
    """Check statistics of one round; fixed/persisting/new compare with the previous round.

    All fields are None if the answer was not checked (check = false).
    """
    stats = dict.fromkeys(CHECK_FIELDS)
    if result is None:
        return stats
    keys = violation_keys(result)
    stats.update(
        conforms=result["conforms"],
        unsolvable=result["unsolvable"],
        n_violations=len(result["violations"]),
        by_rule=dict(Counter(v["rule"] for v in result["violations"])),
        by_source=dict(Counter(v["source"] for v in result["violations"])),
    )
    if previous_keys is not None:
        stats.update(fixed=len(previous_keys - keys),
                     persisting=len(previous_keys & keys),
                     new=len(keys - previous_keys))
    return stats


def append_log(log_file, record):
    """Append one round as one JSON line; the file is created on first use."""
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- runtime

def main(config_path=DEFAULT_CONFIG):
    cfg = load_config(config_path)
    inp, run, llm = cfg["input"], cfg["run"], cfg["llm"]
    model, max_rounds = llm["model"], run["max_rounds"]
    output_dir = cfg["output"]["dir"]
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Config: {Path(config_path).name}  (answer from: {run['answer_file'] or model}, "
          f"check: {run['check']}, max rounds: {max_rounds})")

    problem_text = inp["problem_file"].read_text(encoding="utf-8")
    ontology = inp["ontology_file"].read_text(encoding="utf-8")
    rules = inp["rules_file"].read_text(encoding="utf-8")

    problem = load_problem(inp)

    if run["precheck"] and not is_solvable(problem):
        print("unsolvable (pre-check): the problem is not sent to the LLM")
        return "unsolvable"

    # imported here, not at the top: max_checker imports from this file
    from loop_pipeline.loop_checker import check, print_result

    messages = [
        {"role": "system", "content": build_system_prompt(rules, ontology)},
        {"role": "user", "content": problem_text},
    ]
    client = None  # created on the first LLM call, so checking a saved answer needs no API key

    # same for every round of this run; one log line = run_info + round statistics
    log_file = cfg["output"]["log_file"]
    run_info = {
        "run_id": f"{datetime.now().isoformat(timespec='seconds')}_{Path(config_path).stem}",
        "config": Path(config_path).name,
        "model": model,
        "temperature": llm["temperature"],
        "problem_file": inp["problem_file"].name,
        "feedback_mode": cfg["feedback"]["mode"],
        "max_rounds": max_rounds,
    }
    previous_keys = None

    for round_no in range(1, max_rounds + 1):
        llm_stats = dict.fromkeys(LLM_FIELDS)
        if round_no == 1 and run["answer_file"]:
            answer_source = "file"
            output_file = run["answer_file"]
            output = output_file.read_text(encoding="utf-8")
            print(f"\n=== Round 1/{max_rounds}: using saved answer {output_file}")
        else:
            answer_source = "llm"
            if client is None:
                client = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"])
            sending = inp["problem_file"].name if round_no == 1 else "feedback"
            print(f"\n=== Round {round_no}/{max_rounds}: sending {sending} to {model}...")
            start = time.perf_counter()
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=llm["temperature"],
            )
            output = response.choices[0].message.content or ""
            usage = response.usage
            llm_stats.update(
                prompt_tokens=usage.prompt_tokens if usage else None,
                completion_tokens=usage.completion_tokens if usage else None,
                seconds=round(time.perf_counter() - start, 2),
                finish_reason=response.choices[0].finish_reason,
            )

            # one file per round; {model}_raw.txt always holds the latest answer (default input of max_checker.py)
            output_file = output_dir / f"{model}_round{round_no}.txt"
            output_file.write_text(output, encoding="utf-8")
            (output_dir / f"{model}_raw.txt").write_text(output, encoding="utf-8")
            print(f"Response saved in {output_file}")

        result = check(output, problem, inp["shacl_file"], inp["ontology_file"]) if run["check"] else None
        if result:
            print()
            print_result(result, output_file.name)

        # Rule 8: an answer starting with UNSOLVABLE ends the run (no feedback is sent)
        unsolvable = result is not None and result["unsolvable"]
        final = result is None or result["conforms"] or unsolvable or round_no == max_rounds
        append_log(log_file, {
            **run_info,
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "round": round_no,
            "answer_source": answer_source,
            "answer_file": output_file.name,
            **round_stats(result, previous_keys),
            **llm_stats,
            "final": final,
        })
        if unsolvable:
            print(f"\nThe model answered UNSOLVABLE in round {round_no}:\n{output.strip()}")
        if final:
            break

        previous_keys = violation_keys(result)
        feedback = verbalize(result, cfg["feedback"]["mode"])
        print(f"\nFeedback for round {round_no + 1}:\n{feedback}")
        messages += [
            {"role": "assistant", "content": output},
            {"role": "user", "content": feedback},
        ]

    if result and not result["conforms"] and not result["unsolvable"]:
        print(f"\nNo valid solution after {max_rounds} round(s).")
    print(f"\nStatistics appended to {log_file}")
    return output


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CONFIG)
