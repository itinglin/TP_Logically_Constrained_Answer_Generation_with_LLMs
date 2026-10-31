"""Build and verify the frozen component-ablation dataset; never calls an LLM."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from Problem_instance_generator.generate_instances import generate_instance, label, load_csv, save_to_csv
from loop_pipeline.instances import instance_to_problem_text

DATA_DIR = ROOT / "loop_pipeline" / "datasets" / "component_ablation_v1"
QUOTAS = {"Easy": {True: 4, False: 5}, "Medium": {True: 5, False: 4}, "Hard": {True: 6, False: 6}}
GENERATION_SEED = 20261029


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def content_id(instance):
    """Ignore CSV row order, generation seeds, labels, solutions and case IDs."""
    facts = {"difficulty": instance["difficulty"], "text": instance_to_problem_text(instance),
             "topics": instance["topic_hierarchy"]}
    return hashlib.sha256(json.dumps(facts, sort_keys=True).encode()).hexdigest()


def existing_instances():
    return [i for p in sorted((ROOT / "Problem_instance_generator" / "generated_data").glob("*.csv"))
            for i in load_csv(p)]


def generate_dataset(seed=GENERATION_SEED):
    excluded = {content_id(i) for i in existing_instances()}
    seen = set(excluded)
    rng = random.Random(seed)
    selected = []
    for difficulty, quotas in QUOTAS.items():
        counts = Counter()
        for _ in range(100_000):
            if all(counts[k] == quotas[k] for k in quotas):
                break
            instance = label(generate_instance(difficulty, rng.randrange(2**31)))
            key, fingerprint = instance["solvable"], content_id(instance)
            if counts[key] == quotas[key] or not instance["passes_precheck"] or fingerprint in seen:
                continue
            counts[key] += 1
            instance["case_id"] = f"ablation_v1_{difficulty.lower()}_{sum(counts.values()):03d}"
            selected.append(instance)
            seen.add(fingerprint)
        else:
            raise RuntimeError(f"Could not fill {difficulty} quotas")
    return selected, excluded


def write_dataset(output=DATA_DIR, seed=GENERATION_SEED):
    output = Path(output)
    # Exclusive directory creation protects the frozen dataset and all older data.
    output.mkdir(parents=True, exist_ok=False)
    selected, excluded = generate_dataset(seed)
    csv_path = save_to_csv(selected, "instances.csv", output)
    # The reused CSV writer emits CRLF; freeze LF bytes for cross-platform hashes.
    csv_path.write_bytes(csv_path.read_bytes().replace(b"\r\n", b"\n"))
    manifest = {
        "schema_version": 1, "dataset_id": "component_ablation_v1", "generation_seed": seed,
        "csv": csv_path.name, "csv_sha256": digest(csv_path),
        "quotas": {d: {"solvable": q[True], "unsolvable": q[False]} for d, q in QUOTAS.items()},
        "excluded_existing_content_ids": sorted(excluded),
        "baseline_case_ids": json.loads((ROOT / "defaults" / "problem_list.txt").read_text(encoding="utf-8")),
        "cases": [{"case_id": i["case_id"], "content_id": content_id(i),
                   "difficulty": i["difficulty"], "solvable": i["solvable"],
                   "generation_seed": i["seed"]} for i in selected],
        "udr_r_status": "pending: no validated ground-truth infeasibility taxonomy or reason scorer",
    }
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def load_dataset(manifest_path):
    manifest_path = Path(manifest_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    csv_path = manifest_path.parent / manifest["csv"]
    if digest(csv_path) != manifest["csv_sha256"]:
        raise ValueError("Frozen dataset checksum mismatch")
    instances = load_csv(csv_path)
    cases = [{"case_id": i["case_id"], "content_id": content_id(i),
              "difficulty": i["difficulty"], "solvable": i["solvable"],
              "generation_seed": i["seed"]} for i in instances]
    if cases != manifest["cases"] or len({i["content_id"] for i in cases}) != 30:
        raise ValueError("Dataset case manifest mismatch or duplicate problems")
    counts = Counter((i["difficulty"], i["solvable"]) for i in instances)
    if counts != Counter({(d, s): n for d, q in QUOTAS.items() for s, n in q.items()}):
        raise ValueError("Dataset must have the prescribed 30-problem composition")
    if set(i["content_id"] for i in cases) & set(manifest["excluded_existing_content_ids"]):
        raise ValueError("Dataset overlaps existing problems")
    if set(i["case_id"] for i in cases) & set(manifest["baseline_case_ids"]):
        raise ValueError("Dataset IDs overlap baseline")
    return manifest, instances


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DATA_DIR)
    parser.add_argument("--seed", type=int, default=GENERATION_SEED)
    args = parser.parse_args()
    manifest = write_dataset(args.out, args.seed)
    print(f"Created {manifest['dataset_id']} ({len(manifest['cases'])} problems): {args.out}")
