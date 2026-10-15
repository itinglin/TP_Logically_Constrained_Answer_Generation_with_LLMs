"""
TODO: 
15.10 Thursday:
review repo
reformat folder
push to github
create a detailed readme (manually!)
change for
1) (LATER) Generator!!!! 
    Generate shacl file from the ontology and rules.
2) fit the parser to the problem generator. 
    2.1) add the new capacity and topic rules to the ontology.
    2.2) update the shacl file to include the new rules.
3) test with different problems.
4) Implement the checker and the case of correctly solved problems. 
    4.1) print message directly
    4.2) (optional) print via another llm call, convert answer to human readable text.
5) Test the implementation of test_checker.py file.
6) Implement the case of checker returning an invalid solution.
    loop logic
7) could tools be relevant? https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls

    If the checker returns invalid solution, call the verbalizer to verbalize the error. Return this verbalized error back to the LLM as part of the system prompt.
    Should the second LLM call be made via answer_generation.py or via a new file? What are the pros and cons of each approach?

    The loop should continue either until the checker returns a valid solution or until a maximum number of iterations is reached. The maximum number of iterations should be set to 3. 
    .

Toml file config:
Scenarios:
1) Generate only the result 
2) result + first checker call
3) full loop
4) provide the path to a ttl result, run checker only
5) provide the path to a ttl result, run checker and start the loop. 
6) Do you have any recommendations?

variables to change in the toml file:
- MAX_ROUNDS: maximum number of iterations in the loop.
- what other variables should be changable from the toml file?




Inputs: 
1) reads problem.txt, which introduces the problem. 
2) reads ontology_owl.ttl for the ontology. 
3) reads rules.txt for the rules to apply.

Runtime
copy the capabilities from the problems.py function. Generate PROBLEMS = {} from the inputs. 
check if the problem is solvable. If not, return "unsolvable".

Call the LLM, send the prompt, 
    -> system prompt is rules + ontology
    -> User prompt is the promblem.txt file.
    -> to do later: do not upload the whole KG, but only the relevant part or give tools to extract only required info. 

-> LLM returns a ttl solution. 


Checker

populate the max_checker.py file in the same fashion as the checker.py file. 
The checker file should be used to check if the solution is valid against the schacl.ttl file.
the max_checker.py file should do the same as the checker.py file, but use the variables and functions from the max_pipeline/answer_generation.py file.
first plan the changes and let me approve. 

"""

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

BOOK_LINE = re.compile(r"-\s*(B\d+)\s*:\s*(\w+)")
SHELF_LINE = re.compile(r"-\s*(S\d+)\s*:\s*(\w+)\s*,\s*capacity\s+(\d+)", flags=re.IGNORECASE)

OUTPUT_FORMAT = """Return a complete RDF graph in Turtle syntax.
Use the namespace http://example.org/bookshelf#.
Use :bookTopic for book topics, :shelfTopic for shelf
topics, :storedOn for assignments, and :capacity for capacity.
Do not explain your answer; return only Turtle RDF."""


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
    """Parse problem.txt into the same dict format as problems.py.

    books   : {book_id: topic}
    shelves : {shelf_id: (topic, capacity)}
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
        match = (BOOK_LINE if section == "books" else SHELF_LINE).fullmatch(line) if section else None
        if not match:
            raise ValueError(f"Cannot parse line in the problem file: {line!r}")
        if section == "books":
            book, topic = match.groups()
            problem["books"][book] = topic
        else:
            shelf, topic, capacity = match.groups()
            problem["shelves"][shelf] = (topic, int(capacity))
    return problem


def is_solvable(problem):
    """True if every topic has enough shelf capacity for its books (copied from problems.py).

    Only valid for rules 1-5 (fixed shelf topics + capacity). New rules need a real solver.
    """
    for topic in set(problem["books"].values()):
        books = sum(1 for t in problem["books"].values() if t == topic)
        capacity = sum(cap for t, cap in problem["shelves"].values() if t == topic)
        if books > capacity:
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

    PROBLEMS = {inp["problem_file"].stem: parse_problem(problem_text)}
    problem = PROBLEMS[inp["problem_file"].stem]

    if not is_solvable(problem):
        print("unsolvable")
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

        final = result is None or result["conforms"] or round_no == max_rounds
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
        if final:
            break

        previous_keys = violation_keys(result)
        if result["unsolvable"]:
            feedback = ("The problem is solvable. "
                        "Assign every book and return the complete Turtle graph.")
        else:
            feedback = verbalize(result, cfg["feedback"]["mode"])
        print(f"\nFeedback for round {round_no + 1}:\n{feedback}")
        messages += [
            {"role": "assistant", "content": output},
            {"role": "user", "content": feedback},
        ]

    if result and not result["conforms"]:
        print(f"\nNo valid solution after {max_rounds} round(s).")
    print(f"\nStatistics appended to {log_file}")
    return output


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CONFIG)
