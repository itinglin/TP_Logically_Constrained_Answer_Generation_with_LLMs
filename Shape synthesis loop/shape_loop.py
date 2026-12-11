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

    Loop1_output/{model}/{difficulty}/  Ontology.ttl, SHACL.ttl, status.json: the latest final
                                        files, outside the experiment folders, as input for Loop 2
    Loop1_output/{model}/free-mapping/{difficulty}/
                                        the same for naming = "free", plus mapping.json
    Loop1_output_self/{model}/{naming}/{difficulty}/{experiment_id}_r{n}/
                                        gate = "self": one folder per run (repeats), with
                                        Ontology.ttl, SHACL.ttl, Tests.md, status.json
                                        (no mapping: call B writes it in Loop 2)
    Loop1_output_syntax/{model}/{naming}/{difficulty}/{experiment_id}_r{n}/
                                        gate = "syntax": the same layout, without Tests.md

Three gates ([run] gate or --gate), from weakest to strongest:
    syntax  check 1: the ontology and the SHACL are well-formed (Turtle, domain/range, own terms,
            SPARQL, meta-SHACL); nothing is said about the rules (self_gate.py, syntax_only)
    self    check 2: the syntax checks, one shape per rule, and the LLM's own valid/invalid examples
            (self_gate.py); no gold knowledge
    gold    check 3 (default): our random worlds, mutations and independent judge decide (run_gate.py)
The gold gate can still score a syntax or self result afterwards (evaluate_shapes.py).

Run from bookshelf_gate/, with MAKI_API_KEY set:
    python shape_loop.py                                  # configs/shape_loop.toml
    python shape_loop.py --tag first_try --difficulties Easy --max-rounds 3
    python shape_loop.py --models llama-3.3-70b --naming free --note "free naming test"
    python shape_loop.py --gate self --naming free --difficulties Hard --tag self_free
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

from feedback import build_feedback, format_feedback  # noqa: E402
from prompts import build_prompt, parse_reply  # noqa: E402
from render import Variant  # noqa: E402
from run_gate import gate  # noqa: E402
import self_gate  # noqa: E402

DEFAULT_CONFIG = BASE_DIR / "configs" / "shape_loop.toml"
DIFFICULTIES = ("Easy", "Medium", "Hard")
GATES = ("gold", "self", "syntax")


# ---------------------------------------------------------------- config

# One round cap for every Loop 1 run (all models, namings, gates, reruns), so results stay comparable.
# Set here, not per experiment: configs, the command line and run_pipeline.py cannot change it.
LOOP1_MAX_ROUNDS = 15
SHACL_SOURCES = ("llm", "owl")   # who writes the SHACL: the LLM, or owl2shacl.py from the ontology (+ SPARQL)


def load_config(path):
    """Read the TOML config. Paths in it are relative to bookshelf_gate/."""
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    llm, inp, run, g = cfg["llm"], cfg["input"], cfg["run"], cfg.setdefault("gate", {})
    inp["rules_files"] = {d: BASE_DIR / p for d, p in inp["rules_files"].items()}
    cfg.setdefault("output", {})["results_dir"] = BASE_DIR / cfg["output"].get("results_dir", "results")
    cfg["output"]["loop1_dir"] = BASE_DIR / cfg["output"].get("loop1_dir", "Loop1_output")
    cfg["output"]["loop1_self_dir"] = BASE_DIR / cfg["output"].get("loop1_self_dir", "Loop1_output_self")
    cfg["output"]["loop1_syntax_dir"] = BASE_DIR / cfg["output"].get("loop1_syntax_dir", "Loop1_output_syntax")
    run.setdefault("gate", "gold")
    if run.get("max_rounds", LOOP1_MAX_ROUNDS) != LOOP1_MAX_ROUNDS:
        raise ValueError(f"{path}: Loop 1 uses one round cap for every experiment (LOOP1_MAX_ROUNDS = "
                         f"{LOOP1_MAX_ROUNDS} in shape_loop.py); remove max_rounds from the config")
    run["max_rounds"] = LOOP1_MAX_ROUNDS
    run.setdefault("shacl_from", "llm")
    run.setdefault("repeats", 1)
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

    if isinstance(llm["model"], str):
        llm["model"] = [llm["model"]]
    unknown = set(run["difficulties"]) - set(DIFFICULTIES)
    if unknown:
        raise ValueError(f"{path}: unknown difficulties {sorted(unknown)} (use {DIFFICULTIES})")
    for d in run["difficulties"]:
        if d not in inp["rules_files"] or not inp["rules_files"][d].is_file():
            raise ValueError(f"{path}: no rules file for {d}: {inp['rules_files'].get(d)}")
    if run["repeats"] < 1:
        raise ValueError(f"{path}: repeats must be at least 1")
    if run["shacl_from"] not in SHACL_SOURCES:
        raise ValueError(f"{path}: shacl_from must be 'llm' or 'owl'")
    if run["naming"] not in ("fixed", "free"):
        raise ValueError(f"{path}: naming must be 'fixed' or 'free'")
    if run["history"] not in ("last", "full"):
        raise ValueError(f"{path}: history must be 'last' or 'full'")
    check_gate(run)
    return cfg


def check_gate(run):
    """The self and syntax gates write rule shapes only: given facts are trusted data in Loop 2."""
    if run["gate"] not in GATES:
        raise ValueError(f"gate must be one of {', '.join(repr(g) for g in GATES)}")
    if run.get("shacl_from", "llm") == "owl" and run["gate"] == "gold":
        raise ValueError("shacl_from = 'owl' needs gate = 'self' or 'syntax'")
    if run["gate"] in ("self", "syntax") and run["fact_rules"]:
        print(f"gate = {run['gate']}: fact_rules is set to false (Loop 2 adds the given facts as trusted data)")
        run["fact_rules"] = False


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


# Gate stages in the order a reply passes them (self gate and gold gate); later = closer to passing.
STAGE_ORDER = ("ontology_syntax", "ontology", "shacl_syntax", "shacl_sparql_only", "owl2shacl", "shacl_terms", "sparql_syntax", "meta_shacl",
               "shacl_runtime", "rule_coverage", "self_tests", "behaviour")


def round_rank(report, round_no):
    """Sort key of a gate result: passed first, then the later failed stage, then more rules OK, then later round."""
    stage = report["failed_stage"]
    verdicts = report.get("verdicts") or {}
    rules_ok = sum((v if isinstance(v, str) else v.get("verdict")) == "OK" for v in verdicts.values())
    stage_rank = len(STAGE_ORDER) if stage is None else (STAGE_ORDER.index(stage) if stage in STAGE_ORDER else -1)
    return (bool(report["passed"]), stage_rank, rules_ok, round_no)


def run_shape_loop(cfg, client, model, difficulty, out_dir, log_file, run_info):
    """Generate -> gate -> feedback rounds for one model and one difficulty. Returns a summary dict."""
    run, g, llm = cfg["run"], cfg["gate"], cfg["llm"]
    llm["current_model"] = model
    out_dir.mkdir(parents=True, exist_ok=True)
    rules_text = cfg["input"]["rules_files"][difficulty].read_text(encoding="utf-8")
    concepts = json.loads((BASE_DIR / f"concepts_{difficulty.lower()}.json").read_text(encoding="utf-8"))
    self_mode = run["gate"] == "self"
    syntax_mode = run["gate"] == "syntax"
    shacl_from = run.get("shacl_from", "llm")
    if self_mode:   # no mapping from call A; the LLM also writes its own tests
        system, user = build_prompt(rules_text, concepts, run["naming"], False, difficulty, with_mapping=False,
                                    extra=self_gate.instructions(difficulty),
                                    output=self_gate.output_format(difficulty), shacl_from=shacl_from)
    elif syntax_mode:   # no mapping from call A and no tests: only ### ONTOLOGY and ### SHACL
        system, user = build_prompt(rules_text, concepts, run["naming"], False, difficulty, with_mapping=False,
                                    shacl_from=shacl_from)
    else:
        system, user = build_prompt(rules_text, concepts, run["naming"], run["fact_rules"], difficulty)
    (out_dir / "prompt_system.txt").write_text(system, encoding="utf-8")
    jobs = g["jobs"] or max(1, (os.cpu_count() or 2) - 1)

    base = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    messages = list(base)
    last_files, outcome, rounds_used, previous_sections, stuck = None, "not_verified", 0, None, False
    # The published result is the BEST round, not the last one: a later round can be worse than an earlier one.
    best_files, best_rank, round_files = None, None, None

    for round_no in range(1, run["max_rounds"] + 1):
        rounds_used = round_no
        round_files = None
        # the previous reply repeated the one before it: raise the temperature for this round only
        temperature = run["unstick_temperature"] if (stuck and run["unstick_temperature"]) else llm["temperature"]
        print(f"\n=== {model} / {difficulty} - round {round_no}/{run['max_rounds']}: asking the LLM..."
              + (f" (temperature {temperature}: the last reply repeated the one before)" if temperature != llm["temperature"] else ""))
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

        sections, problems = parse_reply(reply, run["naming"], concepts, need_mapping=not (self_mode or syntax_mode))
        tests = None
        if self_mode or syntax_mode:
            sections["mapping"] = None   # call B writes the mapping in Loop 2, not call A
        if self_mode:
            if not problems:
                tests, problems = self_gate.parse_tests(reply, difficulty)
        report = None
        same = not problems and previous_sections is not None and \
            (sections["ontology"], sections["shacl"]) == previous_sections
        record["identical_to_previous"] = same
        stuck = same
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
            sparql_path = None
            if shacl_from == "owl":   # the reply's SHACL section is the hand-written SPARQL part
                sparql_path = out_dir / f"round{round_no}_shacl_sparql.ttl"
                sparql_path.write_text(sections["shacl"], encoding="utf-8")
            if sections["mapping"] is not None:
                (out_dir / f"round{round_no}_mapping.json").write_text(json.dumps(sections["mapping"], indent=2), encoding="utf-8")
            tests_text = tests_markdown(tests) if self_mode else None
            if tests_text:
                (out_dir / f"round{round_no}_tests.md").write_text(tests_text, encoding="utf-8")
            last_files = round_files = (onto_path, shacl_path, sections["mapping"], tests_text, sparql_path)
            gate_dir = out_dir / f"gate_round{round_no}"
            gate_dir.mkdir(parents=True, exist_ok=True)
            gate_log = open(gate_dir / "log.txt", "w", encoding="utf-8")

            def log(msg=""):
                print(msg)
                gate_log.write(str(msg) + "\n")

            try:
                if self_mode or syntax_mode:
                    report = self_gate.self_gate(onto_path, sections["shacl"], tests, difficulty,
                                                 meta_shacl=g["meta_shacl"], inference=g["inference"], log=log,
                                                 syntax_only=syntax_mode, shacl_from=shacl_from)
                    (gate_dir / "report.json").write_text(json.dumps(report, indent=2, default=str), encoding="utf-8")
                    if shacl_from == "owl":   # SHACL of this round = owl2shacl output + the SPARQL part
                        shacl_path.write_text(report["shacl"], encoding="utf-8")
                else:
                    variant = Variant.from_mapping(sections["mapping"]["namespace"], sections["mapping"]["terms"],
                                                   str(onto_path))
                    report = gate(onto_path, sections["shacl"], variant, difficulty=difficulty, concepts=concepts,
                                  seeds=g["seeds"], seed0=g["seed_base"] + 100 * round_no, inference=g["inference"],
                                  jobs=jobs, meta_shacl=g["meta_shacl"], fact_rules=run["fact_rules"],
                                  out_dir=str(gate_dir), keep_tests=g["keep_test_files"], log=log)
            except Exception as e:   # a bug in the gate: keep the experiment going with the next model/difficulty
                import traceback
                (gate_dir / "error.txt").write_text(traceback.format_exc(), encoding="utf-8")
                print(f"GATE ERROR ({type(e).__name__}: {e}); details in {gate_dir / 'error.txt'}")
                append_log(log_file, {**record, "error": f"gate: {type(e).__name__}: {e}", "final": True,
                                      "outcome": "gate_error"})
                return {"model": model, "difficulty": difficulty, "outcome": "gate_error", "rounds": round_no}
            finally:
                gate_log.close()
            if report["passed"]:
                fb = None
            elif self_mode or syntax_mode:
                fb = report["feedback"]
            else:
                fb = build_feedback(report, variant, rules_text)
            verdicts = {r: v if isinstance(v, str) else v["verdict"] for r, v in (report.get("verdicts") or {}).items()}
            record.update(format_ok=True, failed_stage=report["failed_stage"], passed=report["passed"],
                          verdicts=verdicts, rules_not_ok=[r for r, v in verdicts.items() if v != "OK"],
                          ontology_problems=len(report.get("ontology_problems") or []),
                          unknown_shacl_terms=report.get("unknown_shacl_terms"),
                          too_strict_base=bool(report.get("too_strict_examples")),
                          n_tests=len(report.get("tests") or report.get("details") or []), agree=report.get("agree"),
                          gate_seconds=report.get("seconds"))

        if fb and same:
            fb = ("Your files are exactly the same as in your previous reply, so the problem below is still "
                  "there. Change them.\n\n" + fb)
        passed = bool(report and report["passed"])
        if report is not None and round_files is not None:
            rank = round_rank(report, round_no)
            record["rank"] = list(rank)
            if best_rank is None or rank >= best_rank:
                best_files, best_rank = round_files, rank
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
    last_files = best_files or last_files   # publish the best round (the last one if no round was gated)
    if last_files:
        onto_path, shacl_path, mapping, tests_text, sparql_path = last_files
        (final_dir / "Ontology.ttl").write_text(onto_path.read_text(encoding="utf-8"), encoding="utf-8")
        (final_dir / "SHACL.ttl").write_text(shacl_path.read_text(encoding="utf-8"), encoding="utf-8")
        if mapping is not None:
            (final_dir / "mapping.json").write_text(json.dumps(mapping, indent=2), encoding="utf-8")
        if tests_text:
            (final_dir / "Tests.md").write_text(tests_text, encoding="utf-8")
        if sparql_path is not None:
            (final_dir / "SHACL_sparql.ttl").write_text(sparql_path.read_text(encoding="utf-8"), encoding="utf-8")
    status = {"model": model, "difficulty": difficulty, "verified": outcome == "verified", "outcome": outcome,
              "rounds": rounds_used, "max_rounds": run["max_rounds"], "naming": run["naming"],
              "fact_rules": run["fact_rules"], "gate": run["gate"], "shacl_from": shacl_from,
              "from_round": int(onto_path.stem.split("_")[0][5:]) if last_files else None,
              "published": "best round" if best_files else "last round"}
    (final_dir / "status.json").write_text(json.dumps(status, indent=2), encoding="utf-8")
    print(f"\n>>> {model} / {difficulty}: {outcome} after {rounds_used} round(s) -> {final_dir}")
    published = None
    if last_files:
        published = publish(cfg, model, difficulty, final_dir, {**status, "experiment_id": run_info.get("experiment_id"),
                                                                "repeat": run_info.get("repeat", 1)})
    return {"model": model, "difficulty": difficulty, "outcome": outcome, "rounds": rounds_used,
            "verified": outcome == "verified", "published_dir": str(published) if published else None}


def tests_markdown(tests):
    """The self-tests of one reply as Markdown (kept with the result for later inspection)."""
    blocks = [f"#### Rule {t['rule']} {'valid' if t['valid'] else 'invalid'}\n```turtle\n{t['turtle']}\n```"
              for t in tests or []]
    return "\n\n".join(blocks) + "\n" if blocks else None


def publish(cfg, model, difficulty, final_dir, status):
    """Copy the final ontology + SHACL to Loop1_output/{model}/{difficulty}/ (the input of Loop 2),
    or to Loop1_output/{model}/free-mapping/{difficulty}/ with naming = "free".

    Loop1_output keeps the latest result per model and difficulty, except that a verified
    result is never replaced by one that did not pass the gate. Self- and syntax-gate results are
    kept one folder per run in Loop1_output_self/ and Loop1_output_syntax/.

    Returns the target folder, or None when an earlier verified result is kept.
    """
    if status.get("gate") in ("self", "syntax"):   # kept apart from the gold-gate results, one folder per run
        root = cfg["output"]["loop1_self_dir" if status["gate"] == "self" else "loop1_syntax_dir"]
        target = (root / safe(model) / status["naming"] / difficulty
                  / f"{status.get('experiment_id')}_r{status.get('repeat', 1)}")
    else:
        target = cfg["output"]["loop1_dir"] / safe(model)
        if status["naming"] == "free":   # own names + mapping: kept apart from the fixed-name results
            target = target / "free-mapping"
        target = target / difficulty
    old_status = target / "status.json"
    if status.get("gate") not in ("self", "syntax") and old_status.is_file() and not status["verified"]:
        if json.loads(old_status.read_text(encoding="utf-8")).get("verified"):
            print(f"    {target} keeps its verified files (this run did not pass the gate)")
            return None
    target.mkdir(parents=True, exist_ok=True)
    names = ["Ontology.ttl", "SHACL.ttl"] + [n for n in ("mapping.json", "Tests.md", "SHACL_sparql.ttl")
                                             if (final_dir / n).is_file()]
    for name in names:
        (target / name).write_text((final_dir / name).read_text(encoding="utf-8"), encoding="utf-8")
    (target / "status.json").write_text(json.dumps(status, indent=2), encoding="utf-8")
    print(f"    copied to {target}{'' if status['verified'] else '  (NOT verified)'}")
    return target


# ---------------------------------------------------------------- summary

def write_summary(exp_dir):
    exp_dir = Path(exp_dir)
    rows = [json.loads(l) for l in (exp_dir / "stats.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()] \
        if (exp_dir / "stats.jsonl").is_file() else []
    experiment = json.loads((exp_dir / "experiment.json").read_text(encoding="utf-8"))
    out = [f"# Shape generation {experiment['experiment_id']}", ""]
    for k in ("note", "started", "finished", "gate", "naming", "fact_rules", "max_rounds", "temperature", "gate_seeds"):
        if experiment.get(k) not in (None, ""):
            out.append(f"- **{k}**: {experiment[k]}")
    out.append("")
    runs = {}
    for r in rows:
        runs.setdefault((r["model"], r["difficulty"], r.get("repeat", 1)), []).append(r)
    models = list(dict.fromkeys(m for m, _, _ in runs))
    diffs = [d for d in DIFFICULTIES if any(dd == d for _, dd, _ in runs)]
    repeats = sorted({n for _, _, n in runs})

    out += ["## 1. Outcome (rounds used)", "", "| model | " + " | ".join(diffs) + " |", "|---|" + "---|" * len(diffs)]
    for m in models:
        for n in repeats:
            cells = []
            for d in diffs:
                rs = runs.get((m, d, n))
                cells.append(f"{rs[-1].get('outcome') or 'incomplete'} (r{rs[-1]['round']})" if rs else "-")
            out.append(f"| {m}{f' run {n}' if len(repeats) > 1 else ''} | " + " | ".join(cells) + " |")

    out += ["", "## 2. Per round: where the gate stopped and which rules were not OK", "",
            "| model | difficulty | run | round | stage | rules not OK | tests agree | tokens | LLM s | gate s |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for (m, d, n), rs in runs.items():
        for r in rs:
            stage = "PASS" if r.get("passed") else (r.get("failed_stage") or r.get("error", "-"))
            agree = f"{r['agree'][0]}/{r['agree'][1]}" if r.get("agree") else "-"
            out.append(f"| {m} | {d} | {n} | {r['round']} | {stage} | {', '.join(r.get('rules_not_ok') or []) or '-'} | "
                       f"{agree} | {r.get('completion_tokens', '-')} | {r.get('seconds', '-')} | {r.get('gate_seconds', '-')} |")
    text = "\n".join(out) + "\n"
    (exp_dir / "summary.md").write_text(text, encoding="utf-8")
    return text


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Loop 1: generate ontology + SHACL with an LLM and check them with the gate.")
    ap.add_argument("config", nargs="?", default=str(DEFAULT_CONFIG))
    ap.add_argument("--models", nargs="+", help="override [llm] model")
    ap.add_argument("--difficulties", nargs="+", choices=DIFFICULTIES, help="override [run] difficulties")
    ap.add_argument("--shacl-from", choices=SHACL_SOURCES,
                    help="override [run] shacl_from: 'owl' = OWL axioms -> owl2shacl + SPARQL constraints")
    ap.add_argument("--naming", choices=["fixed", "free"], help="override [run] naming")
    ap.add_argument("--gate", choices=list(GATES),
                    help="override [run] gate: gold judge, self-tests, or syntax only (check 1)")
    ap.add_argument("--repeats", type=int, help="override [run] repeats: independent runs per model and difficulty")
    ap.add_argument("--tag", default="shapes", help="short name of the experiment, used in the folder name")
    ap.add_argument("--note", default="", help="free text stored in experiment.json")
    a = ap.parse_args()

    cfg = load_config(a.config)
    llm, run = cfg["llm"], cfg["run"]
    if a.models:
        llm["model"] = a.models
    if a.difficulties:
        run["difficulties"] = a.difficulties
    if a.shacl_from:
        run["shacl_from"] = a.shacl_from
    if a.naming:
        run["naming"] = a.naming
    if a.gate:
        run["gate"] = a.gate
    check_gate(run)
    if a.repeats:
        run["repeats"] = a.repeats
    run_experiment(cfg, a.tag, a.note, config_name=Path(a.config).name)


def run_experiment(cfg, tag="shapes", note="", config_name="", client=None):
    """Run every model x difficulty x repeat of a loaded config as one experiment. Returns experiment.json
    as a dict; its "results" list has one entry per run with "verified" and "published_dir" (the Loop 1
    folder Loop 2 reads), so run_pipeline.py can hand each run to Loop 2."""
    llm, run = cfg["llm"], cfg["run"]
    check_gate(run)
    if client is None:
        if "MAKI_API_KEY" not in os.environ:
            raise SystemExit("Set the environment variable MAKI_API_KEY first.")
        from openai import OpenAI
        client = OpenAI(base_url=llm["base_url"], api_key=os.environ["MAKI_API_KEY"],
                        timeout=llm.get("timeout_s", 600))

    started = datetime.now()
    experiment_id = f"{started:%Y-%m-%d_%H%M}_{safe(tag)}"
    exp_dir = cfg["output"]["results_dir"] / experiment_id
    exp_dir.mkdir(parents=True, exist_ok=False)   # never overwrite an earlier experiment
    experiment = {
        "experiment_id": experiment_id, "note": note, "started": started.isoformat(timespec="seconds"),
        "finished": None, "config": config_name, "models": llm["model"],
        "difficulties": run["difficulties"], "max_rounds": run["max_rounds"], "naming": run["naming"], "gate": run["gate"],
        "shacl_from": run.get("shacl_from", "llm"),
        "repeats": run["repeats"],
        "fact_rules": run["fact_rules"], "history": run["history"], "temperature": llm["temperature"],
        "gate_seeds": cfg["gate"]["seeds"], "gate_inference": cfg["gate"]["inference"], "results": [],
    }
    exp_file = exp_dir / "experiment.json"
    exp_file.write_text(json.dumps(experiment, indent=2), encoding="utf-8")
    run_info = {"experiment_id": experiment_id, "naming": run["naming"], "gate": run["gate"],
        "repeats": run["repeats"], "temperature": llm["temperature"],
                "max_rounds": run["max_rounds"], "fact_rules": run["fact_rules"]}

    try:
        for model in llm["model"]:
            for difficulty in run["difficulties"]:
                for repeat in range(1, run["repeats"] + 1):
                    out_dir = exp_dir / safe(model) / difficulty
                    if run["repeats"] > 1:
                        out_dir = out_dir / f"run{repeat}"
                    result = run_shape_loop(cfg, client, model, difficulty, out_dir, exp_dir / "stats.jsonl",
                                            {**run_info, "repeat": repeat})
                    experiment["results"].append({**result, "repeat": repeat})
                    exp_file.write_text(json.dumps(experiment, indent=2), encoding="utf-8")
    finally:
        experiment["finished"] = datetime.now().isoformat(timespec="seconds")
        exp_file.write_text(json.dumps(experiment, indent=2), encoding="utf-8")
        print("\n\n" + write_summary(exp_dir))
        print(f"Experiment folder: {exp_dir}")
    return experiment


if __name__ == "__main__":
    main()
