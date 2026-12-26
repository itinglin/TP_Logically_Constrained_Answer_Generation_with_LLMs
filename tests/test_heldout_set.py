"""Offline tests for the held-out problem set: generator, text renderer, audit and Loop 2 loader."""

import json

import pytest

import run_pipeline
from Problem_instance_generator import generate_heldout_set as gh
from Problem_instance_generator import add_harder_batch as hb
from Problem_instance_generator import generate_hardest as gx
from Problem_instance_generator import generate_final_set as gf
from Problem_instance_generator.generate_hard_holdout import content_key, known_instances
from Problem_instance_generator.generate_instances import generate_dataset, label, generate_instance, load_csv
from Problem_instance_generator.render_problem_texts import RENDERERS, render_all, text_path
from Problem_instance_generator.validate_problem_sets import DATASETS, ROOT, SOURCE, audit, validate_text
from Problem_instance_generator.generate_instances import to_problem
from loop_pipeline.answer_loop.problems import ProblemCase, resolve_dataset

HELDOUT = DATASETS["heldout"]
RULES = (ROOT / "loop_pipeline" / "pipeline_input" / "rules_hard.txt").read_text(encoding="utf-8")


def test_existing_datasets_are_reproduced_unchanged():
    """The Harder tier must not change the random stream of Easy / Medium / Hard."""
    for level in ("Easy", "Medium", "Hard"):
        old = load_csv(ROOT / "Problem_instance_generator" / "generated_data" / f"{level.lower()}_instances.csv")
        new = generate_dataset(level, len(old), seed=42)
        assert [(n["seed"], n["books"], n["shelves"]) for n in new] == \
               [(o["seed"], o["books"], o["shelves"]) for o in old]


def test_harder_tier_is_larger_and_uses_rule_9_several_times():
    for seed in range(30):
        instance = generate_instance("Harder", seed)
        assert 15 <= len(instance["books"]) <= 18 and 6 <= len(instance["shelves"]) <= 8
        assert sum(b["topic"] in instance["topic_hierarchy"] for b in instance["books"]) >= 2
        assert len({b["series"] for b in instance["books"] if b["series"]}) >= 1
        total = sum(s["capacity"] for s in instance["shelves"])
        assert len(instance["books"]) <= total <= len(instance["books"]) + 1


def test_committed_heldout_csv_is_balanced_and_disjoint_from_every_earlier_instance():
    rows = load_csv(HELDOUT["source"])
    assert [r["case_id"] for r in rows] == [f"ho_{i:03d}" for i in range(1, len(rows) + 1)]
    for tier, number in (("Hard", 26), ("Harder", 24 + 16), ("Hardest", 26)):  # + ho_051-066 Harder, ho_067-092 Hardest
        part = [r for r in rows if r["tier"] == tier]
        assert len(part) == number and sum(r["solvable"] for r in part) == number // 2
        assert all(r["passes_precheck"] for r in part)
    assert all(r["difficulty"] == "Hard" for r in rows)
    seeds, contents = known_instances(gh.KNOWN_FILES)
    assert not {r["seed"] for r in rows} & seeds
    assert not {content_key(r) for r in rows} & contents


def test_generation_is_reproducible(tmp_path):
    known = known_instances(gh.KNOWN_FILES, output=HELDOUT["source"])
    data = gh.generate_heldout({"Hard": 20, "Harder": 10}, 3001, known, pool=gh.POOL)
    data += gh.extend_with_rest_of_pool(data, 3001, known)  # ho_031 ... ho_050, added on 2026-12-14
    # ho_051 ... ho_066: a second random Harder batch, added on 2026-12-16 (none of the 50 instances above is reused)
    seeds = known[0] | {i["seed"] for i in data}
    contents = known[1] | {content_key(i) for i in data}
    data += hb.harder_batch(data, (seeds, contents))
    # ho_067 ... ho_092: the Hardest tier, drawn after the pilot problems (which are excluded)
    pilot_seeds, pilot_contents = known_instances([gx.PILOT_PATH])
    seeds = known[0] | pilot_seeds | {i["seed"] for i in data}
    contents = known[1] | pilot_contents | {content_key(i) for i in data}
    data += gx.draw(26, "ho", len(data) + 1, gx.HELDOUT_SEED, (seeds, contents))
    path = gh.save_heldout_csv(data, tmp_path / gh.OUTPUT_NAME)
    def lines(p):  # line endings may differ after a Windows checkout
        return p.read_text(encoding="utf-8").splitlines()
    assert lines(path) == lines(HELDOUT["source"])


@pytest.mark.parametrize("variant", ["pv1", "pv2a"])
def test_renderer_reproduces_the_committed_structured_dev_texts(variant):
    for row in load_csv(SOURCE):
        committed = text_path(ROOT / "Problem Sets", row["case_id"], variant).read_text(encoding="utf-8")
        assert RENDERERS[variant](row) == committed.replace("\r\n", "\n")


def test_rendered_dev_texts_pass_the_audit(tmp_path):
    render_all(SOURCE, tmp_path)
    report = audit(tmp_path, SOURCE, ("pv1", "pv2a", "pv3b"))
    assert report["passed"], report


def test_heldout_texts_are_committed_audited_and_up_to_date(tmp_path):
    report = audit(HELDOUT["problem_sets"], HELDOUT["source"], HELDOUT["variants"])
    assert report["passed"] and report["base_cases"] == 92, report
    render_all(HELDOUT["source"], tmp_path)
    for path in tmp_path.rglob("*.txt"):
        committed = HELDOUT["problem_sets"] / path.relative_to(tmp_path)
        assert committed.read_text(encoding="utf-8").splitlines() == path.read_text(encoding="utf-8").splitlines()


def test_texts_contain_facts_only():
    """The gold label and solution are never written into a problem text."""
    for path in HELDOUT["problem_sets"].rglob("*.txt"):
        text = path.read_text(encoding="utf-8").lower()
        assert "solvable" not in text and "solution" not in text and "unsolvable" not in text


def test_new_pv3b_templates_are_audited_and_changes_are_detected():
    row = {"books": [{"id": "B1", "topic": "Optics", "size": None, "isRare": None, "series": "Series1"},
                     {"id": "B2", "topic": "Optics", "size": None, "isRare": True, "series": "Series1"},
                     {"id": "B3", "topic": "Physics", "size": None, "isRare": True, "series": None},
                     {"id": "B4", "topic": "Physics", "size": None, "isRare": True, "series": None},
                     {"id": "B5", "topic": "Physics", "size": None, "isRare": True, "series": None},
                     {"id": "B6", "topic": "Mechanics", "size": "Normal", "isRare": False, "series": None}],
           "shelves": [{"id": "S1", "capacity": 6, "size": "Normal", "collection": "Special"}]}
    text = RENDERERS["pv3b"](row)
    assert "B1 is an Optics book in Series1." in text
    assert "B3, B4, and B5 are rare — B3 covers Physics, B4 covers Physics, and B5 covers Physics." in text
    assert "The remaining book — B6 (Mechanics) — is standard." in text
    validate_text(text, "pv3b", to_problem(row))
    with pytest.raises(ValueError):
        validate_text(text.replace("B6 (Mechanics)", "B6 (Optics)"), "pv3b", to_problem(row))


def test_loader_reads_the_heldout_set_and_infers_it_from_case_ids():
    cases = ProblemCase.load("Hard", ["ho_001", "ho_030"], ("pv1", "pv2a", "pv3b"), RULES)
    assert [c.label for c in cases][:3] == ["ho_001_pv1", "ho_001_pv2a", "ho_001_pv3b"]
    rows = {r["case_id"]: r for r in load_csv(HELDOUT["source"])}
    assert all(c.expected_solvable == rows[c.case_id]["solvable"] for c in cases)
    assert len(ProblemCase.load("Hard", None, ("pv3b",), RULES, "heldout")) == 92
    assert resolve_dataset(["hard_001"]) == "dev" and resolve_dataset(None) == "dev"
    with pytest.raises(ValueError, match="no wording pv2b"):
        ProblemCase.load("Hard", ["ho_001"], ("pv2b",), RULES)
    with pytest.raises(ValueError, match="Do not mix"):
        resolve_dataset(["hard_001", "ho_001"])


def test_pipeline_config_passes_the_dataset_to_the_runner(tmp_path):
    path = tmp_path / "pipeline.toml"
    path.write_text('[pipeline]\nrun = "loop2"\n[loop2]\nmodel = "m"\ndataset = "heldout"\ncases = []\n'
                    'variants = ["pv1", "pv2a", "pv3b"]\ncheck = "python"\n', encoding="utf-8")
    (name, argv), = run_pipeline.loop2_jobs(run_pipeline.load(path))[0]
    assert argv[argv.index("--dataset") + 1] == "heldout" and "--all-cases" in argv
    path.write_text(path.read_text(encoding="utf-8").replace('"heldout"', '"test"'), encoding="utf-8")
    with pytest.raises(run_pipeline.ConfigError, match="dataset must be"):
        run_pipeline.load(path)


def test_runner_rejects_wordings_outside_the_heldout_set():
    from loop_pipeline.answer_loop import runner
    parser = runner.build_parser("python")
    args = parser.parse_args(["--dataset", "heldout", "--variant", "csv", "--all-cases"])
    with pytest.raises(SystemExit):
        runner.prepare(args, parser, "python")


# ---------------------------------------------------------------- final set (pipeline test plan, 2026-12-26)

FINAL = DATASETS["final"]


def test_final_set_is_two_thirds_solvable_and_disjoint_from_every_earlier_instance():
    rows = load_csv(FINAL["source"])
    assert [r["case_id"] for r in rows] == [f"fi_{i:03d}" for i in range(1, 43)]
    for tier, number, solvable in (("Hard", 15, 10), ("Hardest", 27, 18)):
        part = [r for r in rows if r["tier"] == tier]
        assert len(part) == number and sum(r["solvable"] for r in part) == solvable
        assert all(r["passes_precheck"] and r["difficulty"] == "Hard" for r in part)
    seeds, contents = known_instances(gf.EARLIER_FILES)
    assert not {r["seed"] for r in rows} & seeds
    assert not {content_key(r) for r in rows} & contents


def test_final_texts_are_committed_audited_and_contain_facts_only(tmp_path):
    report = audit(FINAL["problem_sets"], FINAL["source"], FINAL["variants"])
    assert report["passed"] and report["base_cases"] == 42 and report["solvable"] == 28, report
    render_all(FINAL["source"], tmp_path, FINAL["variants"])
    written = sorted(tmp_path.rglob("*.txt"))
    assert len(written) == 84
    for path in written:
        text = (FINAL["problem_sets"] / path.relative_to(tmp_path)).read_text(encoding="utf-8")
        assert text.splitlines() == path.read_text(encoding="utf-8").splitlines()
        assert "solvable" not in text.lower() and "solution" not in text.lower()


def test_loader_reads_the_final_set():
    assert resolve_dataset(["fi_001"]) == "final"
    cases = ProblemCase.load("Hard", ["fi_001", "fi_042"], ("pv1", "pv3b"), RULES)
    assert [c.label for c in cases] == ["fi_001_pv1", "fi_001_pv3b", "fi_042_pv1", "fi_042_pv3b"]
    with pytest.raises(ValueError, match="Do not mix"):
        resolve_dataset(["ho_001", "fi_001"])
