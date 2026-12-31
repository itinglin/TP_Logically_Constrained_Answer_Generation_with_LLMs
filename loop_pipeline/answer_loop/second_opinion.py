"""Second opinion on an UNSOLVABLE answer: a stronger model solves the same problem once.

The answering model says UNSOLVABLE. Before the run asks "Are you sure?", a second model (for example
qwen3.8-27b-thinking, which says UNSOLVABLE on a solvable problem far less often) gets the same system prompt and
the same problem and answers it like a normal round. The loop's own checker judges that reply, so no gold check
is needed and the arm's validator decides:

    solvable      the reply is a valid assignment (conforms): the problem certainly has a solution
    unsolvable    the reply is UNSOLVABLE: two models agree, the claim counts as confirmed
    inconclusive  anything else (invalid assignment, no answer, call failed): the usual confirmation applies

The assignment itself is never shown to the answering model; it only hears that a valid assignment exists.
"""

import re
import time

_THINK = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)

SOLVABLE_NOTICE = (
    "A second solver found a valid assignment for this problem, so the problem has a solution and your reason "
    "for UNSOLVABLE contains a mistake. Look for the choices you fixed yourself because you tried them, not "
    "because a rule forces them, and try other placements. End your reply with the complete graph in a "
    "```turtle block.")


def second_opinion(client, model, messages, check_answer, temperature=0.7, max_tokens=None):
    """Ask `model` to answer the problem of `messages` (system prompt and problem, the first two messages).

    Returns {"verdict", "model", "tokens", "seconds", "reply"}; the reply text is for the log files."""
    start = time.perf_counter()
    info = {"verdict": "inconclusive", "model": model, "tokens": None, "seconds": None, "reply": ""}
    extra = {"max_tokens": max_tokens} if max_tokens else {}
    try:
        response = client.chat.completions.create(model=model, messages=list(messages[:2]),
                                                  temperature=temperature, **extra)
        reply = _THINK.sub("", response.choices[0].message.content or "").strip()
        usage = response.usage
        info.update(reply=reply, tokens=usage.total_tokens if usage else None)
        result = check_answer(reply)
        if result is not None and result["unsolvable"]:
            info["verdict"] = "unsolvable"
        elif result is not None and result["conforms"]:
            info["verdict"] = "solvable"
    except Exception as error:   # the loop goes on with the usual confirmation
        info["error"] = f"{type(error).__name__}: {error}"[:300]
    info["seconds"] = round(time.perf_counter() - start, 2)
    return info
