"""TOML run configs: one loader with defaults and validation for both kinds of config.

    load_config(path)        one problem file   (answer_generation.py, loop_checker.py)
    load_batch_config(path)  instance CSV files (run_batch.py, run_models.py)

All paths in a config are relative to loop_pipeline/. Keys that are left out get the defaults below;
a missing required key or a wrong value raises ConfigError (a ValueError) that names the file and key.

Optional keys shared by both kinds:
    [input] consistency     "python" (default) or "shacl": who checks the given facts
    [llm]   max_tokens      output-token limit per request (default: not sent, the server decides)
    [llm]   seed            sampling seed (default: not sent)
    [llm]   timeout_s       seconds before one request is given up (default: the client's own default)
    [llm]   max_retries     automatic retries of a failed request (default: the client's own default)
    [llm]   api_key_env     environment variable that holds the API key (default MAKI_API_KEY)
    [run]   on_llm_error    "raise" (default): a failed request stops the run, as before;
                            "continue": the problem gets a final row with outcome "llm_error" and the
                            run goes on with the next problem
"""

import os
try:
    import tomllib
except ModuleNotFoundError:   # Python 3.10
    import tomli as tomllib
from pathlib import Path

from loop_pipeline.verbalizer import MODES

BASE_DIR = Path(__file__).resolve().parent
DIFFICULTIES = ("Easy", "Medium", "Hard")
CONSISTENCY_MODES = ("python", "shacl")
ON_LLM_ERROR = ("raise", "continue")
DEFAULT_BASE_URL = "https://maki.uni-mannheim.de/v1"
DEFAULT_API_KEY_ENV = "MAKI_API_KEY"

RUN_DEFAULTS = {"check": True, "max_rounds": 3, "precheck": False, "on_llm_error": "raise"}
BATCH_RUN_DEFAULTS = {"difficulties": [], "case_ids": [], "limit": 0}
LLM_DEFAULTS = {"temperature": 0.7, "base_url": DEFAULT_BASE_URL}


class ConfigError(ValueError):
    """A run config is incomplete or has a wrong value."""


def _read(path):
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    for section in ("input", "run", "llm"):
        if not isinstance(cfg.get(section), dict):
            raise ConfigError(f"{path}: section [{section}] is missing")
    cfg.setdefault("feedback", {}).setdefault("mode", "detailed")
    cfg.setdefault("output", {})
    for key, value in RUN_DEFAULTS.items():
        cfg["run"].setdefault(key, value)
    for key, value in LLM_DEFAULTS.items():
        cfg["llm"].setdefault(key, value)
    return cfg


def _require(cfg, section, keys, path):
    for key in keys:
        if key not in cfg[section]:
            raise ConfigError(f"{path}: [{section}] {key} is missing")


def _is_int(value, minimum):
    return isinstance(value, int) and not isinstance(value, bool) and value >= minimum


def check_max_tokens(llm, path):
    """[llm] max_tokens (optional): output-token limit sent with every request.

    Not set (default, as in all earlier experiments): no limit is sent and the server default applies
    (4096 completion tokens on MAKI), which reasoning models such as qwen3.8-flash-next often use up on
    Hard problems before they write the answer (empty reply, finish_reason = "length").
    """
    value = llm.get("max_tokens")
    if value is not None and not _is_int(value, 1):
        raise ConfigError(f"{path}: max_tokens must be a positive integer")


def check_consistency_mode(inp, path):
    """[input] consistency: "python" (default, as in all earlier experiments) or "shacl"."""
    inp.setdefault("consistency", "python")
    if inp["consistency"] not in CONSISTENCY_MODES:
        raise ConfigError(f"{path}: consistency must be \"python\" or \"shacl\"")


def _validate_common(cfg, path):
    """Checks that are the same for a single-problem config and a batch config."""
    run, llm = cfg["run"], cfg["llm"]
    if not isinstance(run["check"], bool):
        raise ConfigError(f"{path}: check must be true or false")
    if not isinstance(run["precheck"], bool):
        raise ConfigError(f"{path}: precheck must be true or false")
    if not _is_int(run["max_rounds"], 1):
        raise ConfigError(f"{path}: max_rounds must be at least 1")
    if run["on_llm_error"] not in ON_LLM_ERROR:
        raise ConfigError(f"{path}: on_llm_error must be one of {ON_LLM_ERROR}")
    if cfg["feedback"]["mode"] not in MODES:
        raise ConfigError(f"{path}: feedback mode must be one of {MODES}")
    check_consistency_mode(cfg["input"], path)
    check_max_tokens(llm, path)
    timeout = llm.get("timeout_s")
    if timeout is not None and (isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or timeout <= 0):
        raise ConfigError(f"{path}: timeout_s must be a positive number")
    if llm.get("max_retries") is not None and not _is_int(llm["max_retries"], 0):
        raise ConfigError(f"{path}: max_retries must be 0 or a positive integer")
    if not isinstance(llm.get("api_key_env", DEFAULT_API_KEY_ENV), str) or not llm.get("api_key_env", DEFAULT_API_KEY_ENV):
        raise ConfigError(f"{path}: api_key_env must be the name of an environment variable")


def load_config(path):
    """Read a single-problem config ([input] problem_file / rules_file, [run] answer_file)."""
    cfg = _read(path)
    inp, run, out = cfg["input"], cfg["run"], cfg["output"]
    _require(cfg, "input", ("problem_file", "ontology_file", "rules_file", "shacl_file"), path)
    _require(cfg, "llm", ("model",), path)

    for key in ("problem_file", "ontology_file", "rules_file", "shacl_file"):
        inp[key] = BASE_DIR / inp[key]
    out["dir"] = BASE_DIR / out.get("dir", ".")
    out["log_file"] = BASE_DIR / out.get("log_file", "stats.jsonl")
    run["answer_file"] = BASE_DIR / run["answer_file"] if run.get("answer_file") else None

    _validate_common(cfg, path)
    if not isinstance(cfg["llm"]["model"], str) or not cfg["llm"]["model"]:
        raise ConfigError(f"{path}: [llm] model must be one model name")
    if not run["check"] and (run["answer_file"] or run["max_rounds"] > 1):
        raise ConfigError(f"{path}: answer_file and max_rounds > 1 need check = true")
    if run["answer_file"] and not run["answer_file"].is_file():
        raise ConfigError(f"{path}: answer_file not found: {run['answer_file']}")
    return cfg


def load_batch_config(path):
    """Read a batch config ([input] instances_files / rules_files, [llm] model as a name or a list)."""
    cfg = _read(path)
    inp, run, out = cfg["input"], cfg["run"], cfg["output"]
    _require(cfg, "input", ("instances_files", "rules_files", "ontology_file", "shacl_file"), path)
    _require(cfg, "llm", ("model",), path)
    for key, value in BATCH_RUN_DEFAULTS.items():
        run.setdefault(key, value)

    inp["instances_files"] = [BASE_DIR / p for p in inp["instances_files"]]
    inp["rules_files"] = {d: BASE_DIR / p for d, p in inp["rules_files"].items()}
    for key in ("ontology_file", "shacl_file"):
        inp[key] = BASE_DIR / inp[key]
    # [output] is optional: command-line runs write to results/{date_time}_{tag}/ instead
    out["dir"] = BASE_DIR / out.get("dir", "runs/batch")
    out["log_file"] = BASE_DIR / out.get("log_file", "stats.jsonl")
    out["problem_dir"] = BASE_DIR / out["problem_dir"] if out.get("problem_dir") else None
    run["answer_file"] = None   # a batch always starts with an LLM answer

    for file in [*inp["instances_files"], *inp["rules_files"].values(), inp["ontology_file"], inp["shacl_file"]]:
        if not file.is_file():
            raise ConfigError(f"{path}: file not found: {file}")
    unknown = set(run["difficulties"]) - set(DIFFICULTIES)
    if unknown:
        raise ConfigError(f"{path}: unknown difficulties {sorted(unknown)} (use {DIFFICULTIES})")
    if not _is_int(run["limit"], 0):
        raise ConfigError(f"{path}: limit must be 0 (all) or a positive integer")
    _validate_common(cfg, path)
    if not run["check"] and run["max_rounds"] > 1:
        raise ConfigError(f"{path}: max_rounds > 1 needs check = true")
    models = cfg["llm"]["model"]
    if not models or not all(isinstance(m, str) and m for m in ([models] if isinstance(models, str) else models)):
        raise ConfigError(f'{path}: [llm] model must be a model name or a list of names, '
                          f'e.g. ["qwen3.5-122b", "llama-3.3-70b"]')
    return cfg


def api_key_env(llm):
    return llm.get("api_key_env") or DEFAULT_API_KEY_ENV


def client_options(llm):
    """Keyword arguments for OpenAI(...). timeout / max_retries are only passed when configured."""
    name = api_key_env(llm)
    if name not in os.environ:
        raise SystemExit(f"Set the environment variable {name}.")
    options = {"base_url": llm.get("base_url", DEFAULT_BASE_URL), "api_key": os.environ[name]}
    if llm.get("timeout_s") is not None:
        options["timeout"] = llm["timeout_s"]
    if llm.get("max_retries") is not None:
        options["max_retries"] = llm["max_retries"]
    return options
