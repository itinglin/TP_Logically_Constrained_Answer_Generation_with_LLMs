"""Replay the UNSOLVABLE claim check (answer_loop/unsolvable_claim.py) on saved answers; no LLM calls.

For every saved reply that ends with UNSOLVABLE, in every result folder under the given roots, the claim is
judged against the facts of the problem (taken from the problem sets, by case id). The label comes from result.json (expected_solvable). A "supported" claim on a solvable
problem would be a bug of the check: the count of those must be 0.

    python -m loop_pipeline.experiments.replay_claim_check loop_pipeline/results_bundle [more roots ...]
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from loop_pipeline.answer_loop.problems import ROOT, ProblemCase
from loop_pipeline.answer_loop.unsolvable_claim import check_claim, series_topic_clash

def load_facts():
    """{case_id: facts} of every problem set (the facts do not depend on the wording)."""
    rules = (ROOT / "Shape synthesis loop" / "rules" / "rules_hard.txt").read_text(encoding="utf-8")
    facts = {}
    for dataset in ("dev", "heldout", "pilot"):
        try:
            cases = ProblemCase.load("Hard", None, ("pv1",), rules, dataset)
        except Exception as error:  # a problem set that is not in this checkout
            print(f"{dataset}: not loaded ({error})")
            continue
        facts.update({case.case_id: case.facts for case in cases})
    return facts


def claims_unsolvable(reply):
    lines = [l.strip() for l in reply.strip().split("\n") if l.strip() and not re.fullmatch(r"`{3,}\w*", l.strip())]
    return bool(lines) and re.sub(r"[*_`.\s]", "", lines[-1]).upper() == "UNSOLVABLE"


def main(roots):
    all_facts = load_facts()
    first, every = defaultdict(Counter), defaultdict(Counter)
    skipped = Counter()
    for root in roots:
        for result in Path(root).rglob("result.json"):
            folder = result.parent
            info = json.loads(result.read_text(encoding="utf-8"))
            if info.get("expected_solvable") is None:
                continue
            facts = all_facts.get(info.get("case_id"))
            if facts is None:
                skipped["problem not found"] += 1
                continue
            label = "solvable" if info["expected_solvable"] else (
                "unsolvable, series topic clash" if series_topic_clash(facts) else "unsolvable, needs search")
            rounds = sorted(folder.glob("*_round[0-9].txt"), key=lambda p: int(re.search(r"_round(\d+)\.txt$", p.name).group(1)))
            seen_first = False
            for path in rounds:
                reply = path.read_text(encoding="utf-8", errors="ignore")
                if not claims_unsolvable(reply):
                    continue
                status = check_claim(reply, facts)["status"]
                every[label][status] += 1
                if not seen_first:
                    first[label][status] += 1
                    seen_first = True
    for title, table in (("first UNSOLVABLE reply of a run", first), ("every UNSOLVABLE reply", every)):
        print(f"\n{title}:")
        print(f"{'problem':32} {'supported':>10} {'unsupported':>12} {'unchecked':>10} {'total':>6}")
        for label in ("solvable", "unsolvable, series topic clash", "unsolvable, needs search"):
            c = table[label]
            print(f"{label:32} {c['supported']:>10} {c['unsupported']:>12} {c['unchecked']:>10} {sum(c.values()):>6}")
    print("\nskipped folders:", dict(skipped))
    bad = every["solvable"]["supported"]
    print("SOUNDNESS: supported claims on solvable problems =", bad, "(must be 0)")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:] or ["loop_pipeline/results_bundle"]) else 0)
