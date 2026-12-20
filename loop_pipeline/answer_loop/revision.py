"""Variant C+R: the answer model decides itself when its Loop 1 SHACL should be revised.

C+R is variant C (the Loop 1 ontology and SHACL are in the prompt of call B and check every answer)
with one option and no extra call: in ANY reply the answering model may add a
### SHACL REVISION REQUEST that quotes the sentence of the rules text (or of the problem text) the
SHACL gets wrong and says what is wrong, together with its answer or without one. The prompt asks it
to judge the SHACL before every answer, so it can flag a SHACL that is too strict (it rejected a
correct answer) or too lenient (it would accept a wrong answer) in the same reply.

A request re-runs Loop 1 for this problem ("call A'"): the Loop 1 model gets its Loop 1 prompt, its
own files (ontology, SHACL, tests), the request, the answer graph the request refers to and every
violation its SHACL reports for it, and decides itself whether to change anything (C+R v2: the
disagreement becomes a test; an answer that satisfies the quoted rule goes into the tests as a valid
example, and a KEEP must name the sentence of the rules text the shape checks):

  KEEP            no change; its explanation is passed back to the answering model
  revised files   checked with the bundle's own Loop 1 gate: the self-test gate (self_gate.py) on the new
                  files and tests, or for a syntax-gate bundle (G1, G1.5) the syntax gate (and smoke run);
                  a failed gate is fed back to the Loop 1 model, up to max_gate_rounds replies.
                  Passed: the files replace the current ones for THIS problem only.
                  Never passed: the revision is rejected and the files stay as they were.

The answer of the reply (or, without one, the previous answer) is then checked with the current
files. Every call B reply is one Loop 2 round, as in C; the Loop 1 calls are extra calls whose tokens
and time are logged per revision.

Right choice, for every reply that refers to an answer graph: a request is right if the SHACL (before
the revision) disagrees with the gold score on that answer (a false alarm or a false accept); no
request is right if they agree.
"""

import json
import os
import re
import sys
import time
from dataclasses import replace
from pathlib import Path

from loop_pipeline.loop_checker import FENCE, claims_unsolvable, extract_turtle, violation

from .checking import AnswerChecker
from .problems import ROOT
from .vocabulary import Vocabulary, loop1_source_dir, ontology_namespace

# REVISION_STRICT_GATE: 0 = off (original behaviour), 1 = revised SHACL must run on the triggering answer,
# 2 = additionally it must accept that answer (the author may reply KEEP instead).
STRICT_GATE_LEVEL = int(os.environ.get("REVISION_STRICT_GATE", "0") or 0)

SHAPES_DIR = ROOT / "Shape synthesis loop"
TESTS_FILE = "Tests.md"
BASE_URL = "https://maki.uni-mannheim.de/v1"
MIN_QUOTE = 20   # characters a quote needs after normalisation, so that a single word does not count

_THINK = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)
_REQUEST_HEAD = re.compile(r"^#{2,4}[ \t]*(?:SHACL[ \t]+)?REVISION(?:[ \t]+REQUEST)?\b[^\n]*$",
                           re.IGNORECASE | re.MULTILINE)
_NEXT_HEAD = re.compile(r"^#{1,4}[ \t]*\S", re.MULTILINE)
_QUOTED = re.compile(r"[\"“„]([^\"“”„\n]+)[\"”“]")
_RULE_DESCRIPTION = re.compile(r"sh:description\s+\"[^\"]*?Rule\s*(\d+)", re.IGNORECASE)

REVISION_INSTRUCTIONS = """
## The SHACL can be revised
The SHACL above was written from the rules text and checks your answers. It is usually right: when it
reports a violation, first fix your answer. In rare cases it is wrong: too strict (it rejects a correct
answer) or too lenient (it does not check a rule and accepts a wrong answer).

Request a revision only when you have checked, triple by triple, that your answer graph in this reply
satisfies a sentence of the rules text and the SHACL still reports a violation for it (too strict), or
when your answer breaks a sentence of the rules text and the SHACL reports nothing (too lenient).
Then add this section to your reply, before your answer:

### SHACL REVISION REQUEST
> the exact sentence of the rules text (or of the problem text) that the SHACL gets wrong
What is wrong: the shape, the violation message, the triples of your answer that the quoted sentence
is about, and what the shape should check instead.

You can make at most MAX_REQUESTS revision requests for this problem; further requests are ignored.
If you cannot find any assignment that satisfies all rules, answer UNSOLVABLE; that is not a reason
to request a revision.
If the author keeps the SHACL, do not request again for the same rule; answer instead.

The author of the SHACL then decides whether to revise it; revised files must pass the author's own
tests. If they are revised, the ontology and SHACL above are replaced by the revised files, and your
answer is checked with them. Without an answer graph in the reply, your previous answer is checked.
The files hold for this problem only."""
MAX_REQUESTS = 2   # revision requests per problem that are sent to the Loop 1 model (call A')


def revision_instructions(max_requests=MAX_REQUESTS):
    """The C+R part of the call B prompt, with the request limit filled in."""
    return REVISION_INSTRUCTIONS.replace("MAX_REQUESTS", str(max_requests))

# Kept for older imports only: no longer added to the feedback (it made weak models request revisions
# after every failed answer, 41 requests and 14 accepted for maki-chat in the 2026-12-11 run).
FAILED_HINT = "If you think the SHACL itself is wrong, add a ### SHACL REVISION REQUEST to your reply."
NO_ANSWER = "Your reply has no answer graph yet. Give your answer: the complete graph in a ```turtle block."

LOOP1_REQUEST = """The model that answers the problems with your files asks for a revision:

{critique}

{answer}

{context}

Decide yourself, based on the rules text, whether your files need a change.
- If the answer satisfies the quoted sentence of the rules text, your SHACL is too strict: reply with
  all three sections (### ONTOLOGY, ### SHACL, ### TESTS), complete and revised, and add this answer
  (or a reduced version of it) to the TESTS as a valid example for that rule. The revised SHACL must
  accept it.
- If your files need another change, reply with all three sections, complete and revised.
- In both cases keep every name that does not need to change, and keep (or write) a valid and an invalid example
  for every rule.
- If no change is needed, name the exact sentence of the rules text that your shape checks and say,
  with the triples of the answer, why your SHACL is right. End your reply with a last line containing
  only KEEP."""

# Syntax-gate bundles (G1, G1.5): the revision is checked with the same gate as the bundle, so no tests.
LOOP1_REQUEST_SYNTAX = """The model that answers the problems with your files asks for a revision:

{critique}

{answer}

{context}

Decide yourself, based on the rules text, whether your files need a change.
- If they need a change, reply with both sections (### ONTOLOGY, ### SHACL), complete and revised. Keep every
  name that does not need to change.
- If no change is needed, name the exact sentence of the rules text that your shape checks and say,
  with the triples of the answer, why your SHACL is right. End your reply with a last line containing
  only KEEP."""


def loop1_tests_file(directory, status):
    """The own examples C+R checks a revision with, or None.

    Self-gate bundle: its Tests.md. Gold-gate path at verifier level 2: the EXAMPLES section of the round
    the bundle was published from (round<from_round>_examples.md); it uses the same "#### Rule <n> valid"
    format as Tests.md. No gold knowledge either way: these are the Loop 1 model's own examples.
    """
    directory = Path(directory)
    if (directory / TESTS_FILE).is_file():
        return directory / TESTS_FILE
    if status.get("gate", "gold") == "gold" and status.get("verifier_level") == 2 and status.get("from_round"):
        source = loop1_source_dir(directory, status)
        examples = source / f"round{status['from_round']}_examples.md" if source else None
        if examples is not None and examples.is_file():
            return examples
    return None


def load_shape_modules():
    """Import self_gate.py and prompts.py from the Loop 1 folder (it is not a package)."""
    if str(SHAPES_DIR) not in sys.path:
        sys.path.append(str(SHAPES_DIR))
    import prompts
    import self_gate
    return self_gate, prompts


# ------------------------------------------------------------ reading call B replies

def parse_request(reply):
    """None if the reply has no revision request, else {"critique": text, "quotes": []}."""
    text = _THINK.sub("", reply or "")
    head = _REQUEST_HEAD.search(text)
    if head is None:
        return None
    body = text[head.end():]
    fence = body.find("```")
    following = _NEXT_HEAD.search(body)
    ends = [i for i in (fence, following.start() if following else -1) if i >= 0]
    critique = body[:min(ends)] if ends else body
    return {"critique": critique.strip()}


def contains_answer(reply):
    """True if the reply has an answer: a ```turtle block or a final UNSOLVABLE line."""
    text = _THINK.sub("", reply or "")
    return bool(re.search(r"```(?:turtle|ttl)\b", text, re.IGNORECASE)) or claims_unsolvable(text)


def ends_with_keep(reply):
    lines = [line.strip("*_`> \t.") for line in _THINK.sub("", reply or "").splitlines() if line.strip()]
    return bool(lines) and lines[-1].upper() == "KEEP"


def _normalize(text):
    """Lower case, Markdown marks removed, white space collapsed, outer punctuation stripped."""
    text = re.sub(r"[`*_>]", " ", text).lower()
    return " ".join(text.split()).strip(" .,;:!?")


def quoted_sources(reason, sources):
    """Quotes in the reason (> lines or text in quotation marks) found word for word in a source text."""
    candidates, block = [], []
    for line in reason.splitlines() + [""]:
        if line.lstrip().startswith(">"):
            block.append(line.lstrip()[1:].strip())
        elif block:
            candidates += [" ".join(block), *block]
            block = []
    candidates += _QUOTED.findall(reason)
    haystacks = [_normalize(source) for source in sources if source]
    found = []
    for candidate in candidates:
        needle = _normalize(candidate)
        if len(needle) >= MIN_QUOTE and any(needle in haystack for haystack in haystacks):
            found.append(candidate.strip())
    return list(dict.fromkeys(found))


def described_rules(shacl_text):
    """Rule numbers named in sh:description "Rule N" of a SHACL text."""
    return {int(n) for n in _RULE_DESCRIPTION.findall(shacl_text or "")}


NO_TESTS = "(No examples were written for these files yet.)"


def loop1_files_reply(ontology, shacl, tests_markdown, with_tests=True):
    """The Loop 1 files in the Loop 1 reply format (used as the assistant turn of call A').

    with_tests=False: a syntax-gate bundle (G1, G1.5) has no TESTS section.
    """
    files = f"### ONTOLOGY\n```turtle\n{ontology.strip()}\n```\n### SHACL\n```turtle\n{shacl.strip()}\n```\n"
    return files + (f"### TESTS\n{tests_markdown.strip() or NO_TESTS}\n" if with_tests else "")


def answer_turtle(answer, graded_block):
    """The Turtle block of an answer the checker graded ("3/4" = third of four fenced blocks)."""
    text = _THINK.sub("", answer or "")
    blocks = [b.strip() for b in FENCE.findall(text)]
    if graded_block and "/" in graded_block and blocks:
        index = int(graded_block.split("/")[0]) - 1
        if 0 <= index < len(blocks):
            return blocks[index]
    return blocks[-1] if blocks else extract_turtle(text)


def tests_markdown(tests):
    if not tests:
        return ""
    return "\n\n".join(f"#### Rule {t['rule']} {'valid' if t['valid'] else 'invalid'}\n```turtle\n{t['turtle']}\n```"
                       for t in tests) + "\n"


# ------------------------------------------------------------ the checker used by run_loop

class RevisionChecker:
    """check_answer for run_loop in C+R. Holds the current files of one problem.

    last_answer  the latest reply that contained an answer; the run is scored on it
    choices      one entry per reply that refers to an answer graph: request or not, and whether right
    revisions    one entry per revision request; files and Loop 1 log in work_dir/rev<n>/
    """

    def __init__(self, bundle, case, rules, work_dir, *, client=None, max_gate_rounds=3,
                 temperature=0.2, meta_shacl=True, inference="light", score_vocabulary=None,
                 defer_gold=False, max_requests=MAX_REQUESTS):
        # The Loop 1 model's own examples: Tests.md of a self-test gate result, or the round<n>_examples.md
        # of a verifier-level-2 result (None: e.g. setting J; the author writes examples with the first revision)
        tests_file = loop1_tests_file(bundle.ontology.parent, bundle.status)
        self.tests_file = tests_file
        self.self_gate, self.prompts = load_shape_modules()
        self.difficulty = bundle.status["difficulty"]
        self.naming = bundle.status["naming"]
        # a verifier-level-2 bundle has no Rule 9 shape or examples (Rule 3's shapes use the hierarchy)
        level2 = bundle.status.get("verifier_level") == 2 or (tests_file is not None
                                                              and tests_file.name.endswith("_examples.md"))
        self.rules = ([n for n in self.self_gate.RULE_NUMBERS[self.difficulty] if n != 9] if level2 else None)
        if tests_file is not None:
            self.tests, problems = self.self_gate.parse_tests(tests_file.read_text(encoding="utf-8"),
                                                              self.difficulty, rules=self.rules)
            if problems:
                raise ValueError(f"{tests_file}: " + " ".join(problems))
        else:
            # A Loop 1 result without own examples (e.g. setting J): the author writes its own examples with the
            # first revision, and the revised files must pass them (no gold knowledge either way).
            self.tests = []
        self.loop1_rules = (SHAPES_DIR / "rules" / f"rules_{self.difficulty.lower()}.txt").read_text(encoding="utf-8")
        self.concepts = json.loads((SHAPES_DIR / f"concepts_{self.difficulty.lower()}.json").read_text(encoding="utf-8"))
        self.original = bundle
        self.bundle = bundle
        self.case = case
        self.sources = (rules, self.loop1_rules, case.text)
        self.work_dir = Path(work_dir)
        self.client = client
        self.shape_model = bundle.status["model"]
        self.max_gate_rounds, self.temperature = max_gate_rounds, temperature
        self.meta_shacl, self.inference = meta_shacl, inference
        self.score_vocabulary = score_vocabulary
        self.defer_gold = defer_gold   # True: right choices are filled in after the run (rescore_loop2.py)
        self.checker = AnswerChecker(bundle, case, score_vocabulary=score_vocabulary, defer_gold=defer_gold)
        self.max_requests = max_requests
        # The revision is checked with the bundle's own Loop 1 gate: the syntax gate (G1, with smoke_run G1.5)
        # for a syntax-gate bundle, else the self-test gate with the author's own examples.
        self.revision_gate = "syntax" if bundle.status.get("gate") == "syntax" else "self"
        self.smoke_run = int(bundle.status.get("smoke_run") or 0)
        self.prompt_stale = False   # True after an accepted revision until the runner rebuilds the prompt
        self.last_answer = None
        self.reply_no = 0
        self.revisions = []
        self.choices = []

    # ---------------------------------------------------------------- one call B reply

    def __call__(self, reply):
        self.reply_no += 1
        request = parse_request(reply)
        if contains_answer(reply):
            answer = reply
        elif self.last_answer is not None and not claims_unsolvable(self.last_answer):
            answer = self.last_answer
        else:
            answer = None

        before = gold = None
        if answer is not None and not claims_unsolvable(answer):
            # The verdict of the current files and of gold on the answer the reply refers to.
            before = self.checker.generated(answer)
            score = self.checker.score(answer)   # None: no mapping for a gold score yet (own vocabulary)
            gold = None if score is None else bool(score["conforms"])
            right = None if gold is None else (request is not None) == (bool(before["conforms"]) != gold)
            self.choices.append({"reply": self.reply_no, "choice": "request" if request else "no_request",
                                 "with_answer": answer is reply, "loop_conforms": bool(before["conforms"]),
                                 "gold_conforms": gold, "right_choice": right})

        notes = []
        if request is not None:
            if sum(r["decision"] != "ignored" for r in self.revisions) >= self.max_requests:
                notes.append(self._ignore(request))
            else:
                notes.append(self._revise(request, answer, before, gold))
        if answer is None:
            return {"conforms": False, "unsolvable": False, "raw_report": "", "format_followed": True,
                    "graded_block": None, "violations": [violation("revision", "Answer", None, NO_ANSWER)],
                    "feedback_note": "\n".join(notes) or None}
        result = before if request is None and before is not None else self.checker.generated(answer)
        self.last_answer = answer
        result["feedback_note"] = "\n".join(notes) or None
        return result

    def _ignore(self, request):
        """A request over the limit: logged, not sent to the Loop 1 model."""
        self.revisions.append({"reply": self.reply_no, "revision": None, "critique": request["critique"][:3000],
                               "decision": "ignored", "accepted": False, "loop1_rounds": 0,
                               "loop1_tokens": 0, "loop1_seconds": 0.0})
        return (f"You have used all {self.max_requests} revision requests for this problem, so this request "
                "was not sent to the SHACL author. Your answer is checked with the current files.")

    def system_prompt_update(self, build):
        """New call B system prompt after an accepted revision, else None. build(bundle) -> prompt text."""
        if not self.prompt_stale:
            return None
        self.prompt_stale = False
        return build(self.bundle)

    # ---------------------------------------------------------------- re-running Loop 1 (call A')

    def _strict_check(self, directory, answer, has_answer):
        """Extra gate for a revision that passed the bundle's own Loop 1 gate (env REVISION_STRICT_GATE).

        Level 1: the revised SHACL must run on the answer that triggered the request (no pySHACL crash).
        Level 2: additionally the revised SHACL must accept it (the requester holds the answer to be correct;
        the author may still reply KEEP if the violations are genuine).
        Only the loop's own check is used - no gold. Returns (ok, feedback, info)."""
        level = STRICT_GATE_LEVEL
        if level <= 0 or not has_answer:
            return True, "", {"level": level, "skipped": True}
        vocabulary = (Vocabulary(ontology_namespace(directory / "Ontology.ttl"), {})
                      if self.bundle.mapping_source in ("call_b", "own") else self.bundle.vocabulary)
        candidate = replace(self.bundle, ontology=directory / "Ontology.ttl", shacl=directory / "SHACL.ttl",
                            vocabulary=vocabulary)
        try:
            result = AnswerChecker(candidate, self.case, score_vocabulary=self.score_vocabulary,
                                   defer_gold=self.defer_gold).generated(answer)
        except Exception as exc:   # cannot even be applied: counts as not running
            msg = f"The revised SHACL could not be applied to the answer ({type(exc).__name__}: {str(exc)[:400]})."
            return False, msg + " Fix the SHACL so that it runs, or reply KEEP.", {"level": level, "runs": False}
        violations = result.get("violations") or []
        crashed = [v for v in violations if v.get("rule") == "SHACL runtime error"]
        info = {"level": level, "runs": not crashed, "conforms": bool(result.get("conforms")),
                "n_violations": len(violations)}
        if crashed:
            return False, ("Your revised SHACL does not run: " + str(crashed[0].get("message", ""))[:600] +
                           "\nFix the SHACL so that it runs, then reply again with both files.") , info
        if level >= 2 and not result.get("conforms"):
            lines = [f"- {v.get('rule')}: {str(v.get('message', ''))[:200]}" for v in violations[:10]]
            return False, ("Your revised SHACL runs, but it still REJECTS the answer that the model asking for the revision holds to be correct. "
                           "Its violations:\n" + "\n".join(lines) +
                           "\nIf these violations are genuine breaches of the rules as written, reply KEEP "
                           "(the answer is wrong). Otherwise fix the SHACL so that a correct answer is accepted, "
                           "and reply with both files."), info
        return True, "", info

    def _revise(self, request, answer, before, gold):
        number = sum(r["decision"] != "ignored" for r in self.revisions) + 1
        directory = self.work_dir / f"rev{number}"
        directory.mkdir(parents=True, exist_ok=True)
        current = {"ontology": self.bundle.ontology.read_text(encoding="utf-8"),
                   "shacl": self.bundle.shacl.read_text(encoding="utf-8")}
        answer_state = None if before is None else {"loop_conforms": bool(before["conforms"]), "gold_conforms": gold}
        entry = {"reply": self.reply_no, "revision": number, "critique": request["critique"][:3000],
                 "quotes": quoted_sources(request["critique"], self.sources), "decision": None,
                 "accepted": False, "loop1_rounds": 0, "loop1_tokens": 0, "loop1_seconds": 0.0,
                 "failed_stages": [], "verdicts": {}, "rules_dropped": [], "answer_before": answer_state,
                 "files": str(directory)}

        syntax_gate = self.revision_gate == "syntax"
        if syntax_gate:   # as the syntax-gate Loop 1 prompt: only ### ONTOLOGY and ### SHACL, no tests
            system, user = self.prompts.build_prompt(
                self.loop1_rules, self.concepts, self.naming, False, self.difficulty, with_mapping=False,
                rule9_shape=True, prompt_version=self.original.status.get("prompt_version", "v1"))
        else:
            system, user = self.prompts.build_prompt(
                self.loop1_rules, self.concepts, self.naming, False, self.difficulty, with_mapping=False,
                extra=self.self_gate.instructions(self.difficulty, rules=self.rules),
                output=self.self_gate.output_format(self.difficulty, rules=self.rules),
                rule9_shape=self.rules is None)
        if before is None:
            answer_text = "There is no answer graph to check yet."
            context = ""
        else:
            answer_text = ("The answer graph the request refers to:\n```turtle\n"
                           + answer_turtle(answer, before.get("graded_block")) + "\n```")
            if before["conforms"]:
                context = "Your SHACL accepts this answer."
            else:   # every violation, with its focus node, so the author can check the claim
                lines = list(dict.fromkeys(
                    f"- [{v['rule']}]" + (f" {v['focus']}:" if v.get("focus") else "") + f" {v['message']}"
                    for v in before["violations"]))
                context = "Your SHACL reports for this answer:\n" + "\n".join(lines[:50])
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user},
                    {"role": "assistant", "content": loop1_files_reply(current["ontology"], current["shacl"],
                                                                       tests_markdown(self.tests),
                                                                       with_tests=not syntax_gate)},
                    {"role": "user", "content": (LOOP1_REQUEST_SYNTAX if syntax_gate else LOOP1_REQUEST).format(
                        critique=request["critique"], answer=answer_text, context=context)}]

        accepted = None
        for gate_round in range(1, self.max_gate_rounds + 1):
            reply, usage = self._call_loop1(messages)
            entry["loop1_rounds"] = gate_round
            entry["loop1_tokens"] += usage["total_tokens"] or 0
            entry["loop1_seconds"] = round(entry["loop1_seconds"] + usage["seconds"], 2)
            (directory / f"loop1_round{gate_round}.txt").write_text(reply, encoding="utf-8")
            if ends_with_keep(reply) and "### SHACL" not in reply.upper():
                entry["decision"] = "keep"
                entry["explanation"] = _THINK.sub("", reply).strip()[-800:]
                break
            sections, problems = self.prompts.parse_reply(reply, self.naming, self.concepts, need_mapping=False)
            tests = None
            if not problems and not syntax_gate:
                tests, problems = self.self_gate.parse_tests(reply, self.difficulty, rules=self.rules)
            if problems:
                feedback = "Your reply could not be read:\n" + "\n".join(f"- {p}" for p in problems)
                entry["failed_stages"].append("format")
            else:
                (directory / "Ontology.ttl").write_text(sections["ontology"] + "\n", encoding="utf-8")
                (directory / "SHACL.ttl").write_text(sections["shacl"] + "\n", encoding="utf-8")
                if not syntax_gate:
                    (directory / TESTS_FILE).write_text(tests_markdown(tests), encoding="utf-8")
                report = self.self_gate.self_gate(directory / "Ontology.ttl", sections["shacl"], tests,
                                                  self.difficulty, meta_shacl=self.meta_shacl,
                                                  inference=self.inference, log=lambda *_: None,
                                                  rules=self.rules, syntax_only=syntax_gate,
                                                  smoke_run=self.smoke_run if syntax_gate else 0,
                                                  smoke_seed=7000 + 100 * number)
                (directory / f"gate_round{gate_round}.json").write_text(
                    json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")
                entry["verdicts"] = report["verdicts"]
                if report["passed"]:
                    ok, strict_feedback, info = self._strict_check(directory, answer, before is not None)
                    entry["strict_gate"] = info
                    if ok:
                        accepted = (sections, tests)
                        break
                    entry["failed_stages"].append("strict_gate")
                    feedback = strict_feedback
                else:
                    entry["failed_stages"].append(report["failed_stage"])
                    feedback = report["feedback"]
            messages += [{"role": "assistant", "content": reply}, {"role": "user", "content": feedback}]

        if accepted is not None:
            sections, tests = accepted
            unchanged = (sections["ontology"].strip(), sections["shacl"].strip()) == (
                current["ontology"].strip(), current["shacl"].strip())
            entry["decision"] = "keep" if unchanged else "revised"
            entry["accepted"] = not unchanged
            entry["rules_dropped"] = sorted(described_rules(current["shacl"]) - described_rules(sections["shacl"]))
        elif entry["decision"] is None:
            entry["decision"] = "rejected"

        status = {**{k: v for k, v in self.original.status.items() if k != "level3_score"},
                  "verified": entry["accepted"], "outcome": f"revision_{entry['decision']}",
                  "revision_of": self.original.name, "revision": number, "case": self.case.label,
                  "revision_gate": self.revision_gate}   # the bundle's own Loop 1 gate
        (directory / "status.json").write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
        if entry["accepted"]:
            self.tests = accepted[1] or []
            vocabulary = (Vocabulary(ontology_namespace(directory / "Ontology.ttl"), {})
                          if self.bundle.mapping_source in ("call_b", "own") else self.bundle.vocabulary)
            self.bundle = replace(self.bundle, ontology=directory / "Ontology.ttl", shacl=directory / "SHACL.ttl",
                                  vocabulary=vocabulary)
            self.checker = AnswerChecker(self.bundle, self.case, score_vocabulary=self.score_vocabulary,
                                         defer_gold=self.defer_gold)
            self.prompt_stale = True   # the answering model must see the revised files from the next round
            if before is not None:
                after = self.checker.generated(answer)
                entry["answer_after"] = {"loop_conforms": bool(after["conforms"]), "gold_conforms": gold}
        self.revisions.append(entry)

        if entry["decision"] == "revised":
            return (f"The SHACL author revised the files (revision {number}); they passed its "
                    f"{'check' if self.revision_gate == 'syntax' else 'tests'}. The "
                    "ontology and SHACL in your instructions are now the revised files: use the revised "
                    "ontology's names in your next answer. Your answer is checked with the revised files.")
        if entry["decision"] == "keep":
            explanation = " ".join(entry.get("explanation", "").split())[-400:]
            return f"The SHACL author kept the files unchanged: {explanation}"
        return (f"The SHACL author's revised files did not pass its own "
                f"{'check' if self.revision_gate == 'syntax' else 'tests'} in {self.max_gate_rounds} attempts, "
                "so the files stay as they were.")

    def _call_loop1(self, messages):
        if self.client is None:
            from openai import OpenAI
            self.client = OpenAI(base_url=BASE_URL, api_key=os.environ["MAKI_API_KEY"])
        start = time.perf_counter()
        response = self.client.chat.completions.create(model=self.shape_model, messages=messages,
                                                       temperature=self.temperature)
        usage = response.usage
        return (response.choices[0].message.content or "",
                {"total_tokens": usage.total_tokens if usage else None,
                 "seconds": round(time.perf_counter() - start, 2)})

    # ---------------------------------------------------------------- summary for result.json

    def summary(self):
        final = str(self.bundle.ontology.parent) if self.bundle is not self.original else None
        return revision_summary(self.choices, self.revisions, final)


def revision_summary(choices, revisions, final_shapes=None):
    """The "revision" field of result.json (also recomputed by rescore_loop2.py after a later gold score)."""
    judged = [c for c in choices if c["right_choice"] is not None]   # needs a gold score
    requests = [c for c in judged if c["choice"] == "request"]
    disagreements = [c for c in judged if c["loop_conforms"] != c["gold_conforms"]]
    return {
        "n_replies_judged": len(judged),
        "n_requests": sum(r["decision"] != "ignored" for r in revisions),
        "n_requests_ignored": sum(r["decision"] == "ignored" for r in revisions),   # over the limit
        "n_requests_right": sum(c["right_choice"] for c in requests),
        "n_requests_unneeded": sum(not c["right_choice"] for c in requests),
        "n_missed": sum(c["choice"] == "no_request" for c in disagreements),
        "right_choice_rate": round(sum(c["right_choice"] for c in judged) / len(judged), 3) if judged else None,
        "n_revised": sum(r["decision"] == "revised" for r in revisions),
        "n_kept_by_author": sum(r["decision"] == "keep" for r in revisions),
        "n_rejected": sum(r["decision"] == "rejected" for r in revisions),
        "loop1_tokens": sum(r["loop1_tokens"] for r in revisions),
        "loop1_seconds": round(sum(r["loop1_seconds"] for r in revisions), 2),
        "final_shapes": final_shapes,
        "choices": choices,
        "revisions": revisions,
    }
