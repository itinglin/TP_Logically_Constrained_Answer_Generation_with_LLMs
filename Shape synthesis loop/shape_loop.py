"""Loop 1: rules -> LLM call A (ontology + SHACL [+ mapping]) -> gate -> feedback, until the gate passes
or max_rounds is reached. Runs every selected model on every selected difficulty.

Every command-line run is one experiment with its own folder (as in loop_pipeline/run_models.py):

    results/{YYYY-MM-DD_HHMM}_{tag}/
        experiment.json                 settings of this experiment
        stats.jsonl                     one JSON line per round (all models and difficulties)
        summary.md                      result tables, written at the end
        {model}/{difficulty}/
            prompt_system.txt           the prompt sent in round 1
            round{n}_response.txt       raw LLM reply
            round{n}_ontology.ttl       parsed sections (if the reply could be read)
            round{n}_shacl.ttl
            round{n}_mapping.json
            round{n}_feedback.txt       what was sent back (if the gate failed)
            gate_round{n}/              gate report.json, log.txt, failures/
            final/                      Ontology.ttl, SHACL.ttl, mapping.json, status.json
                                        (status.json says whether the gate passed)

    Loop1_output/{model}/verifier_level{n}/{difficulty}/
                                        Ontology.ttl, SHACL.ttl, status.json: the latest final files
                                        checked with verifier level n, as input for Loop 2
    Loop1_output/{model}/free-mapping/verifier_level{n}/{difficulty}/
                                        the same for naming = "free", plus mapping.json

Run from bookshelf_gate/, with MAKI_API_KEY set:
    python shape_loop.py                                  # configs/shape_loop.toml
    python shape_loop.py --tag first_try --difficulties Easy --max-rounds 3
    python shape_loop.py --models llama-3.3-70b --naming free --note "free naming test"
"""
import argparse
import json
import os
import re
import sys
import time
try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from feedback import build_feedback, format_feedback, rephrase_feedback  # noqa: E402
from prompts import build_prompt, parse_reply  # noqa: E402
from render import Variant  # noqa: E402
from run_gate import gate  # noqa: E402

DEFAULT_CONFIG = BASE_DIR / "configs" / "shape_loop.toml"
DIFFICULTIES = ("Easy", "Medium", "Hard")


# ---------------------------------------------------------------- config

def load_config(path):
    """Read the TOML config. Paths in it are relative to bookshelf_gate/."""
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    llm, inp, run, g = cfg["llm"], cfg["input"], cfg["run"], cfg.setdefault("gate", {})
    inp["rules_files"] = {d: BASE_DIR / p for d, p in inp["rules_files"].items()}
    cfg.setdefault("output", {})["results_dir"] = BASE_DIR / cfg["output"].get("results_dir", "results")
    cfg["output"]["loop1_dir"] = BASE_DIR / cfg["output"].get("loop1_dir", "Loop1_output")
    run.setdefault("naming", "fixed")
    run.setdefault("fact_rules", True)
    run.setdefault("history", "last")
    run.setdefault("unstick_temperature", 0.8)
    g.setdefault("seeds", 2)
    g.setdefault("inference", "light")
    g.setdefault("jobs", 0)
    g.setdefault("meta_shacl", True)
    g.setdefault("keep_test_files", False)
    g.setdefault("seed_base", 1000)
    for k in ("level", "audit_level3"):
        if k in cfg.get("run", {}):
            raise ValueError(f"{path}: '{k}' belongs under [gate], not [run]")
    g.setdefault("query_prefixes", "file")   # "strict": queries declare their prefixes; "file": @prefix lines count too
    if g["query_prefixes"] not in ("strict", "file"):
        raise ValueError(f"{path}: [gate] query_prefixes must be \"strict\" or \"file\"")
    g.setdefault("level", 3)
    g.setdefault("audit_level3", False)   # level 1 only: optional final score with the full battery
    if g["level"] not in (1, 2, 3):
        raise ValueError(f"{path}: [gate] level must be 1, 2 or 3")

    if isinstance(llm["model"], str):
        llm["model"] = [llm["model"]]
    unknown = set(run["difficulties"]) - set(DIFFICULTIES)
    if unknown:
        raise ValueError(f"{path}: unknown difficulties {sorted(unknown)} (use {DIFFICULTIES})")
    for d in run["difficulties"]:
        if d not in inp["rules_files"] or not inp["rules_files"][d].is_file():
            raise ValueError(f"{path}: no rules file for {d}: {inp['rules_files'].get(d)}")
    if run["max_rounds"] < 1:
        raise ValueError(f"{path}: max_rounds must be at least 1")
    if run["naming"] not in ("fixed", "free"):
        raise ValueError(f"{path}: naming must be 'fixed' or 'free'")
    if run["history"] not in ("last", "full"):
        raise ValueError(f"{path}: history must be 'last' or 'full'")
    return cfg


def safe(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name)


# ---------------------------------------------------------------- LLM

def call_llm(client, llm, messages, temperature=None):
    """One chat completion -> (text, stats). Same fields as answer_generation.LLM_FIELDS."""
    start = time.perf_counter()
    kwargs = dict(model=llm["current_model"], messages=messages,
                  temperature=llm["temperature"] if temperature is None else temperature)
    if llm.get("max_tokens"):
        kwargs["max_tokens"] = llm["max_tokens"]
    response = client.chat.completions.create(**kwargs)
    usage = response.usage
    stats = dict(
        prompt_tokens=usage.prompt_tokens if usage else None,
        completion_tokens=usage.completion_tokens if usage else None,
        total_tokens=usage.total_tokens if usage else None,
        seconds=round(time.perf_counter() - start, 2),
        finish_reason=response.choices[0].finish_reason,
    )
    return response.choices[0].message.content or "", stats


# ---------------------------------------------------------------- one model x one difficulty

def append_log(log_file, record):
    log_file.parent.mkdir(parents=True, exist_ok=True)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")


def run_shape_loop(cfg, client, model, difficulty, out_dir, log_file, run_info):
    """Generate -> gate -> feedback rounds for one model and one difficulty. Returns a summary dict."""
    run, g, llm = cfg["run"], cfg["gate"], cfg["llm"]
    llm["current_model"] = model
    nl_feedback = run.get("nl_feedback", False)
    rephraser_model = run.get("rephraser_model")   # None = same model as main LLM
    out_dir.mkdir(parents=True, exist_ok=True)
    rules_text = cfg["input"]["rules_files"][difficulty].read_text(encoding="utf-8")
    concepts = json.loads((BASE_DIR / f"concepts_{difficulty.lower()}.json").read_text(encoding="utf-8"))
    system, user = build_prompt(rules_text, concepts, run["naming"], run["fact_rules"], difficulty, g["level"])
    (out_dir / "prompt_system.txt").write_text(system, encoding="utf-8")
    jobs = g["jobs"] or max(1, (os.cpu_count() or 2) - 1)

    base = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    messages = list(base)
    last_files, outcome, rounds_used, previous_sections, stuck = None, "not_verified", 0, None, False
    stuck_result = None   # gate result when the LLM got stuck; the raised temperature stays until it changes

    for round_no in range(1, run["max_rounds"] + 1):
        rounds_used = round_no
        # an earlier reply repeated the one before it: raise the temperature until the gate result changes
        temperature = run["unstick_temperature"] if (stuck and run["unstick_temperature"]) else llm["temperature"]
        print(f"\n=== {model} / {difficulty} - round {round_no}/{run['max_rounds']}: asking the LLM..."
              + (f" (temperature {temperature}: stuck, the gate result has not changed since a repeated reply)"
                 if temperature != llm["temperature"] else ""))
        record = {**run_info, "model": model, "difficulty": difficulty, "round": round_no,
                  "timestamp": datetime.now().isoformat(timespec="seconds"), "temperature": temperature}
        try:
            reply, llm_stats = call_llm(client, llm, messages, temperature)
        except Exception as e:   # timeout, wrong model name, ...: stop this model/difficulty, keep the others
            print(f"LLM call failed: {type(e).__name__}: {e}")
            append_log(log_file, {**record, "error": f"{type(e).__name__}: {e}", "final": True, "outcome": "error"})
            return {"model": model, "difficulty": difficulty, "outcome": "error", "rounds": round_no}
        (out_dir / f"round{round_no}_response.txt").write_text(reply, encoding="utf-8")
        record.update(llm_stats)
        print(f"reply: {llm_stats['completion_tokens']} tokens in {llm_stats['seconds']}s "
              f"(finish: {llm_stats['finish_reason']})")

        sections, problems = parse_reply(reply, run["naming"], concepts, g["level"], difficulty)
        report = None
        same = not problems and previous_sections is not None and \
            (sections["ontology"], sections["shacl"]) == previous_sections
        record["identical_to_previous"] = same
        if not problems:
            previous_sections = (sections["ontology"], sections["shacl"])
        if problems:
            print("reply could not be read: " + "; ".join(problems))
            fb = format_feedback(problems)
            record.update(format_ok=False, format_problems=problems, failed_stage="format", passed=False)
        else:
            onto_path = out_dir / f"round{round_no}_ontology.ttl"
            shacl_path = out_dir / f"round{round_no}_shacl.ttl"
            onto_path.write_text(sections["ontology"], encoding="utf-8")
            shacl_path.write_text(sections["shacl"], encoding="utf-8")
            (out_dir / f"round{round_no}_mapping.json").write_text(json.dumps(sections["mapping"], indent=2), encoding="utf-8")
            if g["level"] == 2:
                (out_dir / f"round{round_no}_examples.md").write_text(sections["examples_text"], encoding="utf-8")
            last_files = (onto_path, shacl_path, sections["mapping"])
            variant = Variant.from_mapping(sections["mapping"]["namespace"], sections["mapping"]["terms"], str(onto_path))
            gate_dir = out_dir / f"gate_round{round_no}"
            gate_dir.mkdir(parents=True, exist_ok=True)
            gate_log = open(gate_dir / "log.txt", "w", encoding="utf-8")

            def log(msg=""):
                print(msg)
                gate_log.write(str(msg) + "\n")

            try:
                report = gate(onto_path, sections["shacl"], variant, difficulty=difficulty, concepts=concepts,
                              seeds=g["seeds"], seed0=g["seed_base"] + 100 * round_no, inference=g["inference"],
                              jobs=jobs, meta_shacl=g["meta_shacl"], fact_rules=run["fact_rules"],
                              out_dir=str(gate_dir), keep_tests=g["keep_test_files"], log=log,
                              level=g["level"], examples=sections.get("examples"),
                              require_query_prefixes=True if g["query_prefixes"] == "strict" else "file")
            except Exception as e:   # a bug in the gate: keep the experiment going with the next model/difficulty
                import traceback
                (gate_dir / "error.txt").write_text(traceback.format_exc(), encoding="utf-8")
                print(f"GATE ERROR ({type(e).__name__}: {e}); details in {gate_dir / 'error.txt'}")
                append_log(log_file, {**record, "error": f"gate: {type(e).__name__}: {e}", "final": True,
                                      "outcome": "gate_error"})
                return {"model": model, "difficulty": difficulty, "outcome": "gate_error", "rounds": round_no}
            finally:
                gate_log.close()
            fb = build_feedback(report, variant, rules_text) if not report["passed"] else None
            if fb and nl_feedback:
                fb_raw = fb
                # use a dedicated rephraser model if specified, otherwise same as main LLM
                rephrase_llm = dict(llm)
                if rephraser_model:
                    rephrase_llm = {**llm, "current_model": rephraser_model}
                fb, nl_stats = rephrase_feedback(fb, client, rephrase_llm)
                record.update(nl_stats, nl_rephraser_model=rephrase_llm["current_model"])
                # save both versions so examples can be inspected later
                (out_dir / f"round{round_no}_feedback_raw.txt").write_text(fb_raw, encoding="utf-8")
            elif not nl_feedback and fb:
                record.update(nl_tokens=None, nl_seconds=None, nl_fallback=None, nl_rephraser_model=None)
            verdicts = {r: v["verdict"] for r, v in (report.get("verdicts") or {}).items()}
            record.update(format_ok=True, failed_stage=report["failed_stage"], passed=report["passed"],
                          verdicts=verdicts, rules_not_ok=[r for r, v in verdicts.items() if v != "OK"],
                          ontology_problems=len(report.get("ontology_problems") or []),
                          unknown_shacl_terms=report.get("unknown_shacl_terms"),
                          too_strict_base=bool(report.get("too_strict_examples")),
                          n_tests=len(report.get("tests") or []), agree=report.get("agree"),
                          gate_seconds=report.get("seconds"), verifier_level=g["level"],
                          example_labels_right=report.get("example_labels_right"))

        # stuck: an identical reply starts it; it ends when the gate result (stage + rules not OK) changes
        result = (record.get("failed_stage"), tuple(record.get("rules_not_ok") or ()))
        if same:
            stuck, stuck_result = True, result
        elif stuck and result != stuck_result:
            stuck, stuck_result = False, None
        record["stuck"] = stuck

        if fb and same:
            fb = ("Your files are exactly the same as in your previous reply, so the problem below is still "
                  "there. Change them.\n\n" + fb)
        passed = bool(report and report["passed"])
        final = passed or round_no == run["max_rounds"]
        if passed:
            outcome = "verified"
        record.update(final=final, outcome=outcome if final else None)
        append_log(log_file, record)
        if fb:
            (out_dir / f"round{round_no}_feedback.txt").write_text(fb, encoding="utf-8")
        if final:
            break

        print(f"\nFeedback for round {round_no + 1}:\n{fb}")
        if run["history"] == "full":
            messages += [{"role": "assistant", "content": reply}, {"role": "user", "content": fb}]
        else:  # only the latest attempt and its feedback, so the prompt does not grow every round
            messages = base + [{"role": "assistant", "content": reply}, {"role": "user", "content": fb}]

    final_dir = out_dir / "final"
    final_dir.mkdir(exist_ok=True)
    if last_files:
        onto_path, shacl_path, mapping = last_files
        (final_dir / "Ontology.ttl").write_text(onto_path.read_text(encoding="utf-8"), encoding="utf-8")
        (final_dir / "SHACL.ttl").write_text(shacl_path.read_text(encoding="utf-8"), encoding="utf-8")
        (final_dir / "mapping.json").write_text(json.dumps(mapping, indent=2), encoding="utf-8")
    status = {"model": model, "difficulty": difficulty, "verified": outcome == "verified", "outcome": outcome,
              "verifier_level": g["level"], "rounds": rounds_used, "naming": run["naming"],
              "fact_rules": run["fact_rules"],
              "from_round": int(onto_path.stem.split("_")[0][5:]) if last_files else None}
    # level 2: always scored afterwards by our battery; level 1: only with audit_level3 = true.
    # The score is never sent to the LLM and does not change the outcome.
    if last_files and (g["level"] == 2 or (g["level"] == 1 and g["audit_level3"])):
        status["level3_score"] = audit(cfg, final_dir, concepts, difficulty, jobs)
        append_log(log_file, {**run_info, "model": model, "difficulty": difficulty, "type": "audit",
                              "verifier_level": g["level"], "verified": status["verified"], **status["level3_score"]})
    (final_dir / "status.json").write_text(json.dumps(status, indent=2), encoding="utf-8")
    print(f"\n>>> {model} / {difficulty}: {outcome} after {rounds_used} round(s) -> {final_dir}")
    if last_files:
        publish(cfg, model, difficulty, final_dir, {**status, "experiment_id": run_info.get("experiment_id")})

    # aggregate token counts across all rounds for this model/difficulty
    all_records = []
    if log_file.is_file():
        for line in log_file.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("model") == model and r.get("difficulty") == difficulty and r.get("type") != "audit":
                all_records.append(r)
    total_llm_tokens   = sum(r.get("total_tokens") or 0 for r in all_records)
    total_nl_tokens    = sum(r.get("nl_tokens") or 0 for r in all_records)
    total_llm_seconds  = round(sum(r.get("seconds") or 0 for r in all_records), 2)
    total_nl_seconds   = round(sum(r.get("nl_seconds") or 0 for r in all_records), 2)
    nl_fallback_rounds = [r["round"] for r in all_records if r.get("nl_fallback")]
    stage_sequence     = [r.get("failed_stage") or ("PASS" if r.get("passed") else None)
                          for r in all_records if r.get("type") != "audit"]

    return {
        "model": model, "difficulty": difficulty, "outcome": outcome, "rounds": rounds_used,
        "total_llm_tokens": total_llm_tokens,
        "total_nl_tokens": total_nl_tokens if nl_feedback else None,
        "total_llm_seconds": total_llm_seconds,
        "total_nl_seconds": total_nl_seconds if nl_feedback else None,
        "nl_fallback_rounds": nl_fallback_rounds if nl_feedback else None,
        "stage_sequence": stage_sequence,
    }


def audit(cfg, final_dir, concepts, difficulty, jobs):
    """Score the final files of a level-1 or level-2 run once with the full test battery (level 3).

    Shows how good "verified at level 1 / 2" really is. Nothing is sent back to the LLM and
    the outcome stays as it is; the result goes into status.json ("level3_score").
    """
    g, run = cfg["gate"], cfg["run"]
    mapping = json.loads((final_dir / "mapping.json").read_text(encoding="utf-8"))
    onto = final_dir / "Ontology.ttl"
    variant = Variant.from_mapping(mapping["namespace"], mapping["terms"], str(onto))
    audit_dir = final_dir / "level3_score"
    audit_dir.mkdir(exist_ok=True)
    print(f"\n--- scoring the final files with the full test battery (level 3, no feedback)")
    with open(audit_dir / "log.txt", "w", encoding="utf-8") as fh:
        def log(msg=""):
            print(msg)
            fh.write(str(msg) + "\n")
        try:
            report = gate(onto, (final_dir / "SHACL.ttl").read_text(encoding="utf-8"), variant, difficulty=difficulty,
                          concepts=concepts, seeds=g["seeds"], seed0=g["seed_base"], inference=g["inference"],
                          jobs=jobs, meta_shacl=g["meta_shacl"], fact_rules=run["fact_rules"],
                          out_dir=str(audit_dir), keep_tests=False, log=log, level=3,
                          require_query_prefixes=True if g["query_prefixes"] == "strict" else "file")
        except Exception as e:
            return {"audit_passed": None, "audit_error": f"{type(e).__name__}: {e}"}
    verdicts = {r: v["verdict"] for r, v in (report.get("verdicts") or {}).items()}
    return {"audit_passed": report["passed"], "audit_failed_stage": report["failed_stage"],
            "audit_rules_not_ok": [r for r, v in verdicts.items() if v != "OK"], "audit_verdicts": verdicts}


def publish(cfg, model, difficulty, final_dir, status):
    """Copy the final ontology + SHACL to Loop1_output/ (the input of Loop 2).

    naming = "free" adds a free-mapping/ level; every verifier level has its own folder:
    Loop1_output/{model}/[free-mapping/]verifier_level<n>/{difficulty}/

    Loop1_output keeps the latest result per model and difficulty, except that a verified
    result is never replaced by one that did not pass the gate.
    """
    target = cfg["output"]["loop1_dir"] / safe(model)
    if status["naming"] == "free":   # own names + mapping: kept apart from the fixed-name results
        target = target / "free-mapping"
    target = target / f"verifier_level{status.get('verifier_level', 3)}"   # one folder per verifier level
    target = target / difficulty
    old_status = target / "status.json"
    if old_status.is_file() and not status["verified"]:
        if json.loads(old_status.read_text(encoding="utf-8")).get("verified"):
            print(f"    {target} keeps its verified files (this run did not pass the gate)")
            return
    target.mkdir(parents=True, exist_ok=True)
    names = ["Ontology.ttl", "SHACL.ttl"] + (["mapping.json"] if status["naming"] == "free" else [])
    for name in names:
        (target / name).write_text((final_dir / name).read_text(encoding="utf-8"), encoding="utf-8")
    (target / "status.json").write_text(json.dumps(status, indent=2), encoding="utf-8")
    print(f"    copied to {target}{'' if status['verified'] else '  (NOT verified)'}")


# ---------------------------------------------------------------- summary

def write_summary(exp_dir):
    exp_dir = Path(exp_dir)
    rows = [json.loads(l) for l in (exp_dir / "stats.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()] \
        if (exp_dir / "stats.jsonl").is_file() else []
    experiment = json.loads((exp_dir / "experiment.json").read_text(encoding="utf-8"))
    out = [f"# Shape generation {experiment['experiment_id']}", ""]
    for k in ("note", "started", "finished", "naming", "fact_rules", "max_rounds", "temperature", "gate_seeds",
              "verifier_level"):
        if experiment.get(k) not in (None, ""):
            out.append(f"- **{k}**: {experiment[k]}")
    out.append("")
    runs = {}
    audits = [r for r in rows if r.get("type") == "audit"]
    rows = [r for r in rows if r.get("type") != "audit"]
    for r in rows:
        runs.setdefault((r["model"], r["difficulty"]), []).append(r)
    models = list(dict.fromkeys(m for m, _ in runs))
    diffs = [d for d in DIFFICULTIES if any(dd == d for _, dd in runs)]

    out += ["## 1. Outcome (rounds used)", "", "| model | " + " | ".join(diffs) + " |", "|---|" + "---|" * len(diffs)]
    for m in models:
        cells = []
        for d in diffs:
            rs = runs.get((m, d))
            cells.append(f"{rs[-1].get('outcome') or 'incomplete'} (r{rs[-1]['round']})" if rs else "-")
        out.append(f"| {m} | " + " | ".join(cells) + " |")

    out += ["", "## 2. Per round: where the gate stopped and which rules were not OK", "",
            "| model | difficulty | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |",
            "|---|---|---|---|---|---|---|---|---|"]
    for (m, d), rs in runs.items():
        for r in rs:
            stage = "PASS" if r.get("passed") else (r.get("failed_stage") or r.get("error", "-"))
            agree = f"{r['agree'][0]}/{r['agree'][1]}" if r.get("agree") else "-"
            out.append(f"| {m} | {d} | {r['round']} | {stage} | {', '.join(r.get('rules_not_ok') or []) or '-'} | "
                       f"{agree} | {r.get('completion_tokens', '-')} | {r.get('seconds', '-')} | {r.get('gate_seconds', '-')} |")
    if audits:
        out += ["", "## 3. Score with the full test battery (level 3, never sent to the LLM)", "",
                "| model | difficulty | verifier level | verified at that level | level 3 passed | stage | rules not OK |",
                "|---|---|---|---|---|---|---|"]
        for a in audits:
            stage = a.get("audit_failed_stage") or a.get("audit_error") or "-"
            out.append(f"| {a['model']} | {a['difficulty']} | {a.get('verifier_level')} | {a.get('verified')} | "
                       f"{a.get('audit_passed')} | {stage} | {', '.join(a.get('audit_rules_not_ok') or []) or '-'} |")
    text = "\n".join(out) + "\n"
    (exp_dir / "summary.md").write_text(text, encoding="utf-8")
    return text


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Loop 1: generate ontology + SHACL with an LLM and check them with the gate.")
    ap.add_argument("config", nargs="?", default=str(DEFAULT_CONFIG))
    ap.add_argument("--models", nargs="+", help="override [llm] model")
    ap.add_argument("--difficulties", nargs="+", choices=DIFFICULTIES, help="override [run] difficulties")
    ap.add_argument("--max-rounds", type=int, help="override [run] max_rounds")
    ap.add_argument("--naming", choices=["fixed", "free"], help="override [run] naming")
    ap.add_argument("--level", type=int, choices=[1, 2, 3], help="override [gate] level (verifier level)")
    ap.add_argument("--audit-level3", action="store_true", help="level 1: score the final files with the full battery")
    ap.add_argument("--tag", default="shapes", help="short name of the experiment, used in the folder name")
    ap.add_argument("--note", default="", help="free text stored in experiment.json")
    ap.add_argument("--nl-feedback", action="store_true", help="rephrase gate feedback as plain English before sending to the LLM")
    ap.add_argument("--rephraser-model", default=None, help="model to use for NL rephrasing (default: same as main model)")
    ap.add_argument("--history", choices=["last", "full"], help="override [run] history (last=only last round, full=all rounds in context)")
    a = ap.parse_args()

    cfg = load_config(a.config)
    llm, run = cfg["llm"], cfg["run"]
    if a.models:
        llm["model"] = a.models
    if a.difficulties:
        run["difficulties"] = a.difficulties
    if a.max_rounds:
        run["max_rounds"] = a.max_rounds
    if a.naming:
        run["naming"] = a.naming
    if a.nl_feedback:
        run["nl_feedback"] = True
    if a.rephraser_model:
        run["rephraser_model"] = a.rephraser_model
    if a.history:
        run["history"] = a.history
    if a.level:
        cfg["gate"]["level"] = a.level
    if a.audit_level3:
        cfg["gate"]["audit_level3"] = True
    if "MAKI_API_KEY" not in os.environ:
        raise SystemExit("Set the environment variable MAKI_API_KEY first.")

    from openai import OpenAI
    client = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"],
                    timeout=llm.get("timeout_s", 600))

    started = datetime.now()
    experiment_id = f"{started:%Y-%m-%d_%H%M}_{safe(a.tag)}"
    exp_dir = cfg["output"]["results_dir"] / experiment_id
    exp_dir.mkdir(parents=True, exist_ok=False)   # never overwrite an earlier experiment
    experiment = {
        "experiment_id": experiment_id, "note": a.note, "started": started.isoformat(timespec="seconds"),
        "finished": None, "config": Path(a.config).name, "models": llm["model"],
        "difficulties": run["difficulties"], "max_rounds": run["max_rounds"], "naming": run["naming"],
        "fact_rules": run["fact_rules"], "history": run["history"], "temperature": llm["temperature"],
        "gate_seeds": cfg["gate"]["seeds"], "verifier_level": cfg["gate"]["level"],
        "gate_inference": cfg["gate"]["inference"], "nl_feedback": bool(run.get("nl_feedback")),
        "rephraser_model": run.get("rephraser_model"),
        "results": [],
    }
    exp_file = exp_dir / "experiment.json"
    exp_file.write_text(json.dumps(experiment, indent=2), encoding="utf-8")
    run_info = {"experiment_id": experiment_id, "naming": run["naming"], "temperature": llm["temperature"],
                "max_rounds": run["max_rounds"], "fact_rules": run["fact_rules"]}

    try:
        for model in llm["model"]:
            for difficulty in run["difficulties"]:
                result = run_shape_loop(cfg, client, model, difficulty, exp_dir / safe(model) / difficulty,
                                        exp_dir / "stats.jsonl", run_info)
                experiment["results"].append(result)
                exp_file.write_text(json.dumps(experiment, indent=2), encoding="utf-8")
    finally:
        experiment["finished"] = datetime.now().isoformat(timespec="seconds")
        exp_file.write_text(json.dumps(experiment, indent=2), encoding="utf-8")
        print("\n\n" + write_summary(exp_dir))
        print(f"Experiment folder: {exp_dir}")


if __name__ == "__main__":
    main()
