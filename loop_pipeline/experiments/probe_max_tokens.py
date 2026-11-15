#!/usr/bin/env python3
"""Probe the output-token limit on MAKI before running E4-H.

Sends round 1 (the same system prompt and problem text as the real loop) of a few Hard hold-out problems to
each model, once with the server default (no max_tokens) and once with the config's [llm] max_tokens, and
prints finish_reason, completion tokens, response time and whether the reply was empty. Nothing is written
to results/.

What to look for:
  - the request with max_tokens is accepted (no 400 error such as "max_tokens is too large");
  - qwen3.8-flash-next: "length" / empty replies with the server default, "stop" with a non-empty reply
    with max_tokens. If it still ends with "length", raise max_tokens (within the model's context length).

Run from the repository root (MAKI_API_KEY must be set):
    python loop_pipeline/experiments/probe_max_tokens.py
    python loop_pipeline/experiments/probe_max_tokens.py --models qwen3.8-flash-next --cases hardh_002 hardh_005
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOOP_PIPELINE = HERE.parent
ROOT = LOOP_PIPELINE.parent
for path in (LOOP_PIPELINE, ROOT):
    if str(path) not in sys.path:
        sys.path.append(str(path))

from loop_pipeline import run_batch  # noqa: E402
from loop_pipeline.answer_generation import build_system_prompt  # noqa: E402

DEFAULT_CONFIG = LOOP_PIPELINE / "configs" / "e4_hard_holdout.toml"
DEFAULT_MODELS = ("qwen3.8-flash-next", "qwen3.5-122b-thinking")
DEFAULT_CASES = ("hardh_002", "hardh_005")   # two solvable Hard hold-out problems


def probe(client, model, messages, temperature, max_tokens, timeout):
    """One request; returns a result dict (or the error text)."""
    extra = {"max_tokens": max_tokens} if max_tokens else {}
    start = time.perf_counter()
    try:
        response = client.chat.completions.create(model=model, messages=messages, temperature=temperature,
                                                  timeout=timeout, **extra)
    except Exception as error:   # report and continue with the next request
        return {"error": f"{type(error).__name__}: {error}"[:300]}
    content = response.choices[0].message.content or ""
    usage = response.usage
    return {"finish_reason": response.choices[0].finish_reason,
            "completion_tokens": usage.completion_tokens if usage else None,
            "seconds": round(time.perf_counter() - start, 1), "empty": not content.strip()}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check the output-token limit on MAKI (no results are written).")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG))
    parser.add_argument("--models", nargs="+", default=list(DEFAULT_MODELS))
    parser.add_argument("--cases", nargs="+", default=list(DEFAULT_CASES))
    parser.add_argument("--max-tokens", type=int, default=None, help="override [llm] max_tokens of the config")
    parser.add_argument("--timeout", type=float, default=900.0, help="seconds per request")
    parser.add_argument("--skip-default", action="store_true", help="do not send the request without max_tokens")
    args = parser.parse_args(argv)
    if "MAKI_API_KEY" not in os.environ:
        raise SystemExit("Set the environment variable MAKI_API_KEY first.")

    cfg = run_batch.load_batch_config(args.config)
    max_tokens = args.max_tokens or cfg["llm"].get("max_tokens")
    if not max_tokens:
        raise SystemExit("No max_tokens: set [llm] max_tokens in the config or pass --max-tokens.")
    instances = {i["case_id"]: i for i in run_batch.select_instances(cfg)}
    unknown = [c for c in args.cases if c not in instances]
    if unknown:
        raise SystemExit(f"Unknown case ids in {Path(args.config).name}: {unknown}")
    ontology = cfg["input"]["ontology_file"].read_text(encoding="utf-8")

    from openai import OpenAI
    client = OpenAI(base_url=cfg["llm"]["base_url"], api_key=os.environ["MAKI_API_KEY"], max_retries=0)
    limits = ([None] if not args.skip_default else []) + [max_tokens]
    print(f"{'model':24} {'case':10} {'max_tokens':>10} {'finish':>8} {'tokens':>7} {'seconds':>8} empty")
    for case_id in args.cases:
        problem_text, _, rules = run_batch.prepare(instances[case_id], cfg)
        messages = [{"role": "system", "content": build_system_prompt(rules, ontology)},
                    {"role": "user", "content": problem_text}]
        for model in args.models:
            for limit in limits:
                r = probe(client, model, messages, cfg["llm"]["temperature"], limit, args.timeout)
                label = str(limit) if limit else "default"
                if "error" in r:
                    print(f"{model:24} {case_id:10} {label:>10} ERROR {r['error']}")
                else:
                    print(f"{model:24} {case_id:10} {label:>10} {r['finish_reason']!s:>8} "
                          f"{r['completion_tokens']!s:>7} {r['seconds']:>8} {'yes' if r['empty'] else 'no'}")


if __name__ == "__main__":
    main()
