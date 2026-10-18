"""Mock LLM with the same interface as the OpenAI client, for testing the pipeline without an API key.

It reads the problem from the messages, solves it with Problem_instance_generator/solver.py and answers:
    "fix_on_feedback"    round 1: a wrong answer (one book left without a shelf), round 2+: the correct answer;
                         UNSOLVABLE for unsolvable problems. Exercises check -> feedback -> next round.
    "perfect"            the correct answer (or UNSOLVABLE) in round 1
    "always_unsolvable"  always UNSOLVABLE (tests the unsolvable_wrong outcome)

    client = MockClient("fix_on_feedback")
    client.chat.completions.create(model=..., messages=..., temperature=...)
"""

from types import SimpleNamespace

from loop_pipeline.answer_generation import problem_from_text
from loop_pipeline.instances import solution_to_turtle
from Problem_instance_generator.solver import solve

ONTOLOGY_MARKER = "\n\nThe solution must use this OWL ontology"


class MockClient:
    def __init__(self, behaviour="fix_on_feedback"):
        if behaviour not in ("fix_on_feedback", "perfect", "always_unsolvable"):
            raise ValueError(f"Unknown mock behaviour: {behaviour!r}")
        self.behaviour = behaviour
        self.calls = 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _answer(self, messages):
        rules = messages[0]["content"].split(ONTOLOGY_MARKER)[0]   # system prompt = intro + rules + ontology + format
        problem = problem_from_text(messages[1]["content"], rules)
        round_no = 1 + sum(m["role"] == "assistant" for m in messages)
        assignment = solve(problem)

        if self.behaviour == "always_unsolvable" or assignment is None:
            return "UNSOLVABLE: no assignment satisfies all rules at the same time (mock answer)."
        if self.behaviour == "fix_on_feedback" and round_no == 1:
            assignment = dict(assignment)
            assignment.pop(next(iter(assignment)))   # one book without a shelf -> Rule 2 violation
        return "```turtle\n" + solution_to_turtle(problem, assignment) + "```"

    def _create(self, model, messages, temperature=None, **kwargs):
        self.calls += 1
        content = self._answer(messages)
        prompt_chars = sum(len(m["content"]) for m in messages)
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=content), finish_reason="stop")],
            usage=SimpleNamespace(prompt_tokens=prompt_chars // 4, completion_tokens=len(content) // 4),
        )
