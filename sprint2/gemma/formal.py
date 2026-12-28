"""Run the Gemma 12B A–J sweep. Each method uses one serial stream of three repeats."""

import argparse
import hashlib
import json
import time
from pathlib import Path
from unittest.mock import patch

from openai import APIStatusError

from . import gemma


def run_method(out, method):
    target = out / "loop1" / method
    ledger = out / "calls" / method
    ledger.mkdir(parents=True, exist_ok=True)
    if target.exists():
        previous = list(target.glob("results_dir/*/experiment.json"))
        if previous:
            rows = json.loads(previous[0].read_text())["results"]
            if len(rows) == 3 and all(r["outcome"] in ("verified", "not_verified") for r in rows):
                print(f"{method} already completed")
                return
        raise FileExistsError(f"Inspect interrupted run before moving it aside: {target}")

    live = gemma.shape_loop.call_llm
    index = 0

    def checked_call(client, llm, messages, temperature):
        nonlocal index
        index += 1
        if llm["current_model"] != gemma.MODEL:
            raise ValueError("Unexpected Loop 1 model")
        request = [method, llm["current_model"], messages, temperature, llm.get("max_tokens")]
        key = hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest()
        file = ledger / f"{index:03d}.json"
        if file.exists():
            saved = json.loads(file.read_text())
            if saved["key"] != key:
                raise ValueError("Prior request differs at the same position. Stop replay.")
            print("Replaying", file)
            return saved["reply"], saved["usage"]
        for retry in range(5):
            try:
                reply, usage = live(client, llm, messages, temperature)
                break
            except APIStatusError as exc:
                if retry == 4 or (exc.status_code != 429 and "queue_timeout" not in str(exc)):
                    raise
                print(f"Waiting for MAKI capacity. HTTP {exc.status_code}, retry {retry+1}")
                time.sleep(30 * (retry + 1))
        with file.open("x") as f:
            json.dump(dict(key=key, usage=usage, reply=reply), f, ensure_ascii=False)
        return reply, usage

    with patch.object(gemma.shape_loop, "call_llm", checked_call):
        gemma.loop1(out, method, False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--methods", nargs="+", required=True, choices=list(gemma.METHODS))
    args = parser.parse_args()
    out = args.out.resolve().relative_to(gemma.ROOT)
    if Path.cwd() != gemma.ROOT or gemma.MODEL not in out.parts or "pilot" in out.name:
        parser.error("Use a separate formal Gemma4-12B output directory from the project root")
    for method in args.methods:
        log = out / "logs" / f"{method}.txt"
        log.parent.mkdir(parents=True, exist_ok=True)
        from contextlib import redirect_stdout
        print("Starting", method, time.ctime(), flush=True)
        with log.open("a", buffering=1) as stream, redirect_stdout(stream):
            run_method(out, method)
        print("Finished", method, time.ctime(), flush=True)


if __name__ == "__main__":
    main()
