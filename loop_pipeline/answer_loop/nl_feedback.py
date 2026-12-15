"""LLM verbalizer for Loop 2: a second LLM rewrites the check report in plain English.

Same idea as Ozlem's natural-language gate feedback in Loop 1 (branch loop1-nl-gate-feedback,
rephrase_feedback, after SHACL-in-the-Loop, Jensen et al., ETFA 2026): the report of the check
(e.g. the raw pySHACL report) goes to another model (e.g. qwen3.8-27b-thinking), which returns short
repair instructions. The answering model then gets these instructions instead of the report; the
answer-format footer is added unchanged afterwards. The verbalizer sees only the report, never the
problem's gold answer.
"""

import re
import time

NL_SYSTEM = (
    "You are a concise teaching assistant. You will receive a validation report about a proposed "
    "assignment of books to shelves that failed its checks. "
    "Rewrite it as short, plain English repair instructions (3-6 bullet points). "
    "Name the books, shelves and rule numbers the report mentions. "
    "Do not include any RDF, Turtle, SHACL or SPARQL syntax. "
    "Do not propose a complete assignment and do not add problems that are not in the report."
)

_THINK = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)


def rephrase(report, client, model, temperature=0.2, max_tokens=None):
    """Plain-English version of `report` from `model`.

    Returns (text, stats); stats: verbalizer_model, tokens, seconds, fallback (True: the call failed or
    returned nothing, and the report is returned unchanged).
    """
    start = time.perf_counter()
    extra = {"max_tokens": max_tokens} if max_tokens else {}
    stats = {"verbalizer_model": model, "tokens": None, "seconds": None, "fallback": True}
    try:
        response = client.chat.completions.create(
            model=model, temperature=temperature, **extra,
            messages=[{"role": "system", "content": NL_SYSTEM}, {"role": "user", "content": report}])
        text = _THINK.sub("", response.choices[0].message.content or "").strip()
        usage = response.usage
        stats["tokens"] = usage.total_tokens if usage else None
        if text:
            stats["fallback"] = False
            return text, {**stats, "seconds": round(time.perf_counter() - start, 2)}
    except Exception as error:   # the loop goes on with the unchanged report
        stats["error"] = f"{type(error).__name__}: {error}"[:300]
    return report, {**stats, "seconds": round(time.perf_counter() - start, 2)}
