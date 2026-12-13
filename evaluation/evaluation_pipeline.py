"""Connect saved Eden results, versioned Call C, CONSTRUCT and existing Gold checks."""

import argparse
import copy
import hashlib
import importlib
import io
import json
import os
import shutil
import subprocess
import tarfile
import tempfile
from collections import Counter, defaultdict
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

from rdflib import Graph, URIRef
from rdflib.compare import isomorphic

from evaluation.call_c import PROMPT, PROTOCOL, inventory, run as call_c, parse_response, write_json
from evaluation.mapping_generator import ROOT, load_llm_config
from evaluation.rdf_placements import STORED_ON, construct_placements
from evaluation.anonymous_books import construct_profile, reviewed_profile
from evaluation.scoring_mapping import scoring_projection
from evaluation.text_provenance import hash_matches, inputs_match, text_hash
from evaluation.fact_consistency import POLICY as FACT_POLICY, check_restated_facts
from evaluation.rule_violation_analysis import GoldAdapter, encode_rules, rule_ids, write_csv

DEFAULT_ROOTS = ("loop_pipeline/results_self", "loop_pipeline/results_self_free", "loop_pipeline/results_stress_free")
RUNTIME_PATHS = ("loop_pipeline/answer_loop", "loop_pipeline/loop_checker.py", "loop_pipeline/answer_generation.py",
                 "loop_pipeline/expected_graph.py", "loop_pipeline/instances.py", "loop_pipeline/verbalizer.py",
                 "loop_pipeline/shacl.ttl", "loop_pipeline/pipeline_input", "Problem_instance_generator", "Problem Sets",
                 "Problem Sets Heldout",
                 "Shape synthesis loop/Loop1_output_self", "Shape synthesis loop/Loop1_output",
                 "Shape synthesis loop/concepts_easy.json", "Shape synthesis loop/concepts_medium.json",
                 "Shape synthesis loop/concepts_hard.json")
PILOTS = ROOT / "evaluation/results/call_c_v2_eden_pilot_2026-12-08"
REVIEWS = ROOT / "evaluation/reviews/eden_pilot_2026-12-09"


def digest(value):
    return hashlib.sha256(value).hexdigest()


def local_path(root, value):
    """Normalize saved Windows separators without allowing a path outside the source."""
    path = (root / str(value).replace("\\", "/")).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("Saved path escapes the source tree")
    return path


@contextmanager
def source_tree(source_root, source_ref, result_roots):
    if source_root:
        yield Path(source_root).resolve(), None
        return
    commit = subprocess.check_output(["git", "rev-parse", source_ref], cwd=ROOT, text=True).strip()
    paths = list(dict.fromkeys((*RUNTIME_PATHS, *result_roots)))
    data = subprocess.check_output(["git", "archive", "--format=tar", commit, *paths], cwd=ROOT)
    with tempfile.TemporaryDirectory(prefix="evaluation-source-") as temporary:
        root = Path(temporary).resolve()
        with tarfile.open(fileobj=io.BytesIO(data)) as archive:
            for member in archive.getmembers():
                if member.issym() or member.islnk() or not (root / member.name).resolve().is_relative_to(root):
                    raise ValueError("Unsafe source archive member")
                if hasattr(tarfile, "data_filter"):
                    archive.extract(member, root, filter="data")
                else:
                    archive.extract(member, root)
        yield root, commit


def initial_bundle(root, meta):
    parent = "Loop1_output_self" if meta["shape_gate"] == "self" else "Loop1_output"
    parts = ["Shape synthesis loop", parent, meta["shape_model"]]
    if parent == "Loop1_output_self":
        parts += [meta["naming"], meta["difficulty"], meta["shape_run"]]
    else:
        parts += [meta["difficulty"]]
    return local_path(root, "/".join(parts))


def answer_timeline(root, folder, meta, contains_answer, claims_unsolvable):
    """Answer origin is before a same-reply revision; validation can use the new bundle."""
    records = [json.loads(s) for s in (folder / "stats.jsonl").read_text().splitlines() if s.strip()]
    if [r["round"] for r in records] != list(range(1, meta["rounds"] + 1)):
        raise ValueError("Incomplete or duplicate round history")
    active, last, origin, origin_round = initial_bundle(root, meta), None, None, None
    revisions = (meta.get("revision") or {}).get("revisions", [])
    timeline = {}
    for record in records:
        number = record["round"]
        raw = local_path(root, str((folder / record["answer_file"]).relative_to(root))).read_text(encoding="utf-8")
        before = active
        new_answer = meta["loop2_variant"] != "C+R" or contains_answer(raw)
        if new_answer:
            last, origin, origin_round = raw, before, number
        current = last if new_answer or (last is not None and not claims_unsolvable(last)) else None
        for revision in revisions:
            if revision["reply"] == number and revision["accepted"]:
                active = local_path(root, revision["files"])
                if not (active / "Ontology.ttl").is_file() or not (active / "SHACL.ttl").is_file():
                    raise ValueError("Accepted revision bundle is missing")
        timeline[number] = {"answer": current, "answer_bundle": origin, "answer_origin_round": origin_round,
                            "before_bundle": before, "validation_bundle": active,
                            "is_new_answer": new_answer, "record": record}
    if last != meta.get("answer"):
        raise ValueError("Final answer disagrees with the saved answer history")
    final = {**timeline[meta["rounds"]], "answer": last, "answer_bundle": origin,
             "answer_origin_round": origin_round}
    return timeline, final


class MappingRegistry:
    """Exact-input cache. Missing mappings cause an explicit pending result unless enabled."""

    def __init__(self, source, cache, llm, generate=False, reuse_equivalent_ontology=False):
        self.source, self.cache, self.generate = source, cache, generate
        self.reuse_equivalent_ontology = reuse_equivalent_ontology
        self.llm = {k: v for k, v in llm.items() if k in ("model", "base_url", "temperature", "max_tokens", "timeout")}
        self.reference = source / "loop_pipeline/pipeline_input/Ontology.ttl"
        self.reference_inventory = inventory(self.reference)
        self.records, self.resolved, self.new_calls = {}, {}, 0
        cache.mkdir(parents=True, exist_ok=True)

    def resolve(self, bundle, scope="placements"):
        resolved_key = (bundle, scope)
        if resolved_key in self.resolved:
            return self.resolved[resolved_key]
        source, shacl = bundle / "Ontology.ttl", bundle / "SHACL.ttl"
        paths = {"source": source, "shacl": shacl, "reference": self.reference, "prompt": PROMPT}
        hashes = {k: text_hash(path) for k, path in paths.items()}
        signature = {"protocol": PROTOCOL, "hashes": hashes, "llm": self.llm}
        key = digest(json.dumps(signature, sort_keys=True).encode())
        target = self.cache / key
        record = self.records.get(key, {"key": key, "bundle": bundle.relative_to(self.source).as_posix(), **signature,
                  "status": "mapping_missing", "placement_reviewed": False, "scoring_scopes": {},
                  "hash_policy": "LF_CRLF_equivalent_only"})
        if not (target / "assessment.json").exists():
            # Legacy CRLF keys are reusable only with identical input text and settings.
            for assessment_path in sorted(self.cache.glob("*/assessment.json")):
                saved = json.loads(assessment_path.read_text())
                if saved.get("protocol", PROTOCOL) == PROTOCOL and saved.get("llm") == self.llm and inputs_match(saved, paths):
                    target = assessment_path.parent
                    record["legacy_cache_directory"] = target.name
                    break
        if not (target / "assessment.json").exists():
            for name in ("thinking", "maki"):
                saved = json.loads((PILOTS / name / "assessment.json").read_text())
                if saved["llm"] == self.llm and inputs_match(saved, paths):
                    target.mkdir(exist_ok=True)
                    for filename in ("mapping.json", "assessment.json", "messages.json", "llm_response.txt", "stats.json"):
                        shutil.copyfile(PILOTS / name / filename, target / filename)
                    shutil.copyfile(REVIEWS / f"{name}.json", target / "placement_review.json")
                    break
        if not (target / "assessment.json").exists() and self.generate:
            if not os.getenv("MAKI_API_KEY"):
                record["status"] = "mapping_missing_credentials"
            else:
                try:
                    call_c(source, self.reference, target, shacl_path=shacl, llm=self.llm)
                except Exception:
                    pass  # Raw response/assessment survive; no implicit repair request.
                if (target / "assessment.json").exists():
                    sent = json.loads((target / "assessment.json").read_text())
                    self.new_calls += sent.get("attempted_calls", 0)
        result = None
        if (target / "assessment.json").exists():
            assessment = json.loads((target / "assessment.json").read_text())
            record.update(status="mapping_generation_failed", llm_mapping_valid=assessment.get("mapping_valid", False))
            if assessment.get("error"):
                record["llm_error"] = assessment["error"]
            if assessment.get("llm") != self.llm or not inputs_match(assessment, paths):
                record.update(status="mapping_input_mismatch", error="Input text or LLM settings differ from the cache")
            else:
                try:
                    stats_path = target / "stats.json"
                    stats = (json.loads(stats_path.read_text()) or {}) if stats_path.exists() else {}
                    if stats.get("finish_reason") not in (None, "stop"):
                        raise ValueError("Incomplete completion cannot be used for scoring")
                    override = (target / "reviewed_mapping.json").exists()
                    selected = target / ("reviewed_mapping.json" if override else "mapping.json")
                    raw_response = target / "llm_response.txt"
                    record["has_reviewed_override"] = override
                    if scope == "profiles" and override and raw_response.exists():
                        reviewed = parse_response(selected.read_text())[0]
                        try:
                            candidate, _, _ = scoring_projection(raw_response.read_text(), inventory(source), self.reference_inventory, scope)
                            def placement_claim(entries):
                                return [{k: e.get(k) for k in ("source_uri", "target_uri", "status", "direction")}
                                        for e in entries if e.get("target_uri") == str(STORED_ON)]
                            if (placement_claim(reviewed["property_mappings"]) == placement_claim(candidate["property_mappings"])
                                    and reviewed_profile(reviewed, source, self.reference) is None):
                                # A placement-only override must not erase raw profile evidence.
                                selected, override = raw_response, False
                                record["placement_override_not_applied_to_profiles"] = True
                        except (ValueError, KeyError, TypeError):
                            pass
                    if not override and not assessment.get("mapping_valid") and raw_response.exists():
                        selected = raw_response
                    if not selected.exists():
                        selected = raw_response
                    raw = selected.read_bytes()
                    mapping, audit, full_mapping = scoring_projection(raw.decode(), inventory(source), self.reference_inventory, scope)
                    if not override and selected.name == "mapping.json" and (target / "llm_response.txt").exists():
                        if full_mapping != parse_response((target / "llm_response.txt").read_text())[0]:
                            raise ValueError("mapping.json differs semantically from the raw LLM response")
                    placement = next(e for e in mapping["property_mappings"] if e["target_uri"] == str(STORED_ON))
                    record.update(status="mapping_valid" if audit["full_mapping_valid"] else "mapping_usable_with_diagnostics", mapping_sha256=digest(raw),
                                  mapping_origin="reviewed_override" if override else "llm_validated" if audit["full_mapping_valid"] else "automatic_scoring_projection")
                    audit["mapping_origin"] = record["mapping_origin"]
                    audit["selected_input_file"] = selected.name
                    record["scoring_scopes"][scope] = audit
                    review_path = target / "placement_review.json"
                    if review_path.exists():
                        review = json.loads(review_path.read_text())
                        record["placement_reviewed"] = (review.get("scope") == "placement_conversion_only"
                            and review.get("decision") == "supported_for_scope" and hash_matches(review.get("mapping_sha256"), selected)
                            and hash_matches(review.get("source_ontology_sha256"), source)
                            and hash_matches(review.get("source_shacl_sha256"), shacl)
                            and hash_matches(review.get("reference_ontology_sha256"), self.reference)
                            and review.get("placement_correspondence") == {k: placement[k] for k in ("source_uri", "target_uri", "direction")})
                    if override and not record["placement_reviewed"]:
                        raise ValueError("Reviewed override requires a matching scoped review")
                    result = {"mapping": mapping, "full_mapping": full_mapping, "record": record, "path": target}
                except (ValueError, KeyError, TypeError, OSError) as exc:
                    record.update(status="mapping_invalid", error=str(exc))
                    record["scoring_scopes"][scope] = {"scoring_usable": False, "error": str(exc)}
        if result is None and record["status"] == "mapping_missing" and self.reuse_equivalent_ontology:
            # Only ontology correspondences transfer. Shape-to-rule claims never do.
            current_graph = Graph().parse(source, format="turtle")
            for (donor_bundle, donor_scope), (donor, donor_record) in self.resolved.items():
                if (donor is None or donor_scope != scope or donor_record.get("borrowed_mapping_key")
                        or not isomorphic(current_graph, Graph().parse(donor_bundle / "Ontology.ttl", format="turtle"))):
                    continue
                record.update(status="mapping_reused_for_equivalent_ontology", mapping_origin="ontology_equivalent_scoring_reuse",
                              borrowed_mapping_key=donor_record["key"], donor_bundle=donor_record["bundle"],
                              ontology_graph_isomorphic=True, shape_correspondences_transferred=False,
                              placement_reviewed=False, llm_mapping_valid=None)
                record["scoring_scopes"][scope] = {"scoring_usable": True, "donor_scope": scope,
                    "note": "Identical ontology RDF graph; changed SHACL is not mapped or certified."}
                result = {**donor, "record": record}
                break
        self.records[key] = record
        self.resolved[resolved_key] = (result, record)
        return result, record



class Evaluator:
    def __init__(self, source, registry, artifacts):
        self.source, self.registry, self.artifacts = source, registry, artifacts
        self.gold = GoldAdapter(source)
        self.revision = importlib.import_module("loop_pipeline.answer_loop.revision")
        self.gold_cache = {}

    def reuse_gold(self, connected):
        """Reuse saved trusted-graph checks only for exactly equal RDF graphs."""
        reused = 0
        for line in (connected / "gold_details.jsonl").read_text().splitlines():
            row = json.loads(line)
            detail = row.get("details") or {}
            if type(row.get("gold_conforms")) is not bool or not {"violations", "raw_report"} <= detail.keys():
                continue
            data = local_path(connected, row["artifact_path"]) / "gold_data.ttl"
            key = frozenset(Graph().parse(data, format="turtle"))
            if bool(detail["violations"]) == row["gold_conforms"]:
                raise ValueError("Saved Gold verdict and report disagree")
            value = (detail["violations"], detail["raw_report"])
            if key in self.gold_cache and bool(self.gold_cache[key][0]) != bool(value[0]):
                raise ValueError("Conflicting saved Gold verdicts for the same graph")
            self.gold_cache[key] = value
            reused += 1
        return reused

    def score(self, meta, case, answer, bundle, artifact_id, applicable=None):
        result = self._score_assignment(meta, case, answer, bundle, artifact_id, applicable)
        assignment = result["task_correct"]
        status = result.get("fact_consistency", {}).get("status", "not_checked")
        if result["validation_status"].startswith("unsolvable_"):
            status = "not_applicable"
        strict = (False if assignment is False or status == "fail" else
                  True if assignment is True and status in ("pass", "not_applicable") else None)
        result.update(assignment_correct=assignment, strict_task_correct=strict,
                      fact_consistency_status=status, fact_consistency_policy=FACT_POLICY,
                      fact_error_types=";".join(sorted({i["error_type"] for i in
                                                       result.get("fact_consistency", {}).get("issues", [])})))
        return result

    def _score_assignment(self, meta, case, answer, bundle, artifact_id, applicable=None):
        """Keep the original assignment-only score and add a separate raw-answer audit."""
        result = {"validation_status": "missing_answer", "gold_conforms": None, "task_correct": False,
                  "violated_rule_ids": "", "checked_rule_ids": "", "mapping_key": "",
                  "mapping_reviewed": None, "placement_count": None, "rule8_error": None}
        if not answer or not answer.strip():
            return result
        if self.gold.lc.claims_unsolvable(answer):
            result.update(validation_status="unsolvable_incorrect" if case.expected_solvable else "unsolvable_correct",
                          task_correct=not case.expected_solvable, rule8_error=case.expected_solvable)
            return result
        result["rule8_error"] = not case.expected_solvable
        if bundle is None:
            raise ValueError("RDF answer has no known originating bundle")
        namespace = self.gold.vocabulary.ontology_namespace(bundle / "Ontology.ttl")
        vocabulary = self.gold.vocabulary.Vocabulary(namespace, {})
        checker = self.gold.checking.AnswerChecker(SimpleNamespace(mapping_source="own", vocabulary=vocabulary), case)
        graph, parsed, _ = checker._parse(answer)
        result["graded_block"] = parsed.get("graded_block")
        if graph is None:
            result["validation_status"] = ("parse_failure" if any(v.get("source") == "parse" for v in parsed["violations"])
                                            else "input_guard_failure")
            result["details"] = parsed
            return result
        source_inventory = inventory(bundle / "Ontology.ttl")
        declared = {t["uri"] for t in source_inventory["properties"]}
        unknown = {str(p) for p in graph.predicates() if not str(p).startswith("http://www.w3.org/") and str(p) not in declared}
        if unknown:
            result.update(validation_status="vocabulary_mismatch", unknown_predicates=sorted(unknown))
            return result
        if meta["naming"] == "fixed":
            if str(STORED_ON) not in declared:
                result.update(validation_status="fixed_vocabulary_mismatch", task_correct=None)
                return result
            mapping = {"property_mappings": [{"source_uri": str(STORED_ON), "target_uri": str(STORED_ON),
                                              "direction": "same", "status": "mapped"}]}
            result["mapping_reviewed"] = True
        elif meta.get("mapping_source") == "own":
            entry, record = (self.registry.resolve(bundle, scope="profiles") if meta["variant"] == "pv2c"
                             else self.registry.resolve(bundle))
            result.update(mapping_key=record["key"], mapping_reviewed=record["placement_reviewed"])
            if entry is None:
                result.update(validation_status=record["status"], task_correct=None if case.expected_solvable else False)
                return result
            mapping = entry["mapping"]
        else:
            result.update(validation_status="unsupported_mapping_condition", task_correct=None)
            return result
        facts = case.facts
        if meta["variant"] == "pv2c":
            review = None
            if meta["naming"] != "fixed":
                review = reviewed_profile(entry.get("full_mapping", mapping), bundle / "Ontology.ttl", self.registry.reference)
                record["anonymous_profile_review"] = review
                result["profile_mapping_reviewed"] = review is not None
            try:
                profile = construct_profile(graph, mapping, namespace, facts, fixed=meta["naming"] == "fixed")
            except ValueError as exc:
                result.update(validation_status="anonymous_profile_mapping_pending", task_correct=None, error=str(exc))
                return result
            facts, issues = self.gold.checking.anonymous_book_facts(profile, facts)
            folder = self.artifacts / artifact_id
            folder.mkdir(parents=True, exist_ok=True)
            profile.serialize(destination=folder / "identity_profile.ttl", format="turtle")
            write_json(folder / "identity_alignment.json", {
                    "method": "existing_anonymous_book_facts", "profile_review": review,
                "matched_books": facts["books"], "issues": issues,
                "note": "Attributes identify anonymous books; trusted values still come from the problem."})
            result["artifact_path"] = folder.relative_to(self.artifacts.parent).as_posix()
            if issues:
                result.update(validation_status="identity_failure", details={"identity_stage": "anonymous_profile", "issues": issues})
                return result
        fact_mapping = mapping if meta["naming"] == "fixed" else entry.get("full_mapping", mapping)
        audit, normalized = check_restated_facts(
            graph, facts, namespace, fact_mapping, source_inventory, fixed=meta["naming"] == "fixed",
            book_fields=getattr(self.gold.lc, "BOOK_FACTS", None),
            shelf_fields=getattr(self.gold.lc, "SHELF_FACTS", None),
            to_rdf=getattr(self.gold.checking, "to_rdf_value", None),
            ancestors=getattr(self.gold.lc, "ancestors", None))
        audit["mapping_origin"] = "fixed_identity" if meta["naming"] == "fixed" else record.get("mapping_origin", "selected_mapping")
        folder = self.artifacts / artifact_id
        folder.mkdir(parents=True, exist_ok=True)
        graph.serialize(destination=folder / "raw_answer.ttl", format="turtle")
        normalized.serialize(destination=folder / "restated_facts.ttl", format="turtle")
        write_json(folder / "fact_consistency.json", audit)
        result["fact_consistency"] = audit
        result["artifact_path"] = folder.relative_to(self.artifacts.parent).as_posix()
        books = {namespace[b]: self.gold.lc.EX[b] for b in facts["books"]}
        shelves = {namespace[s]: self.gold.lc.EX[s] for s in case.facts["shelves"]}
        try:
            placements = construct_placements(graph, mapping, books, shelves)
        except ValueError as exc:
            result.update(validation_status="identity_failure", error=str(exc))
            return result
        decisions = [(str(b)[len(self.gold.lc.EX):], str(s)[len(self.gold.lc.EX):]) for b, _, s in placements]
        trusted = self.gold.checking.trusted_graph(facts, decisions)
        data = trusted + self.gold.checking.build_expected_graph(facts)
        cache_key = frozenset(data)
        if cache_key not in self.gold_cache:
            try:
                self.gold_cache[cache_key] = self.gold.lc.shacl_check(data, self.gold.checking.GOLD_SHACL,
                                                                   self.gold.checking.GOLD_ONTOLOGY, consistency="shacl")
            except Exception as exc:
                result.update(validation_status="gold_validator_error", task_correct=None,
                              error=f"{type(exc).__name__}: {exc}")
                return result
        violations, report = copy.deepcopy(self.gold_cache[cache_key])
        conforms = not violations
        checked_rules = set(range(2, 8)) & (set(applicable) if applicable is not None else set(range(1, 10)))
        folder = self.artifacts / artifact_id
        folder.mkdir(parents=True, exist_ok=True)
        placements.serialize(destination=folder / "placements.ttl", format="turtle")
        data.serialize(destination=folder / "gold_data.ttl", format="turtle")
        result.update(validation_status="gold_pass" if conforms else "gold_violations", gold_conforms=conforms,
                      task_correct=conforms and case.expected_solvable, placement_count=len(placements),
                      checked_rule_ids=encode_rules(checked_rules), violated_rule_ids=encode_rules(rule_ids(violations) & checked_rules),
                      details={"violations": violations, "raw_report": report}, artifact_path=folder.relative_to(self.artifacts.parent).as_posix())
        return result


def summary_rows(finals):
    groups = defaultdict(list)
    keys = ("dataset", "model", "variant", "wording", "difficulty", "condition", "shape_model", "shape_run")
    for row in finals:
        groups[tuple(row[k] for k in keys)].append(row)
    rows = []
    for key, cases in sorted(groups.items()):
        checked = [r for r in cases if r["task_correct"] is not None]
        solvable = [r for r in checked if r["expected_solvable"]]
        unsolvable = [r for r in checked if not r["expected_solvable"]]
        s = sum(r["task_correct"] for r in solvable)/len(solvable) if solvable else None
        u = sum(r["task_correct"] for r in unsolvable)/len(unsolvable) if unsolvable else None
        rows.append({**dict(zip(keys, key)), "attempts": len(cases), "task_checked": len(checked),
                     "task_correct": sum(r["task_correct"] for r in checked), "coverage": len(checked)/len(cases),
                     "success_rate_checked": sum(r["task_correct"] for r in checked)/len(checked) if checked else None,
                     "S_denominator": len(solvable), "S": s, "U_denominator": len(unsolvable), "U": u,
                     "H": (2*s*u/(s+u) if s+u else 0) if s is not None and u is not None else None,
                     "gold_rdf_checked": sum(r["gold_conforms"] is not None for r in cases),
                     "pending": len(cases)-len(checked)})
    return rows


def evaluate(source, result_roots, output, registry, reuse_gold=None):
    evaluator = Evaluator(source, registry, output / "answers")
    if reuse_gold is not None:
        evaluator.reuse_gold(reuse_gold)
    rows, choices, revisions, final_rows, source_hashes = [], [], [], [], {}
    paths = sorted({p for directory in result_roots for p in local_path(source, directory).rglob("result.json")
                    if "revisions" not in p.relative_to(source).parts})
    if not paths:
        raise ValueError("No saved result.json files were found")
    details = (output / "gold_details.jsonl").open("w", encoding="utf-8")
    try:
        for index, path in enumerate(paths):
            meta = json.loads(path.read_text())
            source_hashes[path.relative_to(source).as_posix()] = digest(path.read_bytes())
            episode = path.parent.relative_to(source).as_posix()
            shared = {"episode_id": episode, "dataset": episode.split("/")[1], "model": meta["model"],
                      "run_id": meta["run_id"], "problem_id": meta["case_id"], "difficulty": meta["difficulty"],
                      "variant": meta["loop2_variant"], "wording": meta["variant"], "shape_model": meta["shape_model"],
                      "shape_run": meta["shape_run"], "expected_solvable": meta["expected_solvable"],
                      "condition": f"gate={meta['shape_gate']}|naming={meta['naming']}|verified={meta['shape_verified']}|mapping={meta['mapping_source']}|validator={meta['validator']}|prompt={meta['prompt_version']}|checker={meta['checker_version']}"}
            try:
                case, applicable = evaluator.gold.case(meta, (path.parent / "problem.txt").read_text())
                history, final = answer_timeline(source, path.parent, meta, evaluator.revision.contains_answer,
                                                 evaluator.gold.lc.claims_unsolvable)
                scores = {}
                for label, item in [*[(str(n), t) for n, t in history.items()], ("final", final)]:
                    scored = evaluator.score(meta, case, item["answer"], item["answer_bundle"], f"{index:04d}/{label}", applicable)
                    row = {**shared, "event": "final" if label == "final" else "reply", "round_id": meta["rounds"] if label == "final" else int(label),
                           "answer_origin_round": item["answer_origin_round"], "is_new_answer": item["is_new_answer"],
                           "answer_bundle": item["answer_bundle"].relative_to(source).as_posix() if item["answer_bundle"] else "",
                           "validation_bundle": item["validation_bundle"].relative_to(source).as_posix(),
                           **{k: scored.get(k) for k in ("validation_status", "gold_conforms", "task_correct", "assignment_correct",
                              "strict_task_correct", "fact_consistency_status", "fact_consistency_policy", "fact_error_types", "rule8_error", "violated_rule_ids",
                              "checked_rule_ids", "mapping_key", "mapping_reviewed", "profile_mapping_reviewed", "placement_count", "graded_block", "artifact_path")}}
                    rows.append(row)
                    details.write(json.dumps({**row, "details": scored.get("details"), "fact_consistency": scored.get("fact_consistency"),
                                              "error": scored.get("error")}) + "\n")
                    if label == "final":
                        final_rows.append(row)
                    else:
                        scores[int(label)] = scored
                for choice in (meta.get("revision") or {}).get("choices", []):
                    score = scores[choice["reply"]]
                    gold = score["gold_conforms"]
                    disagree = None if gold is None else choice["loop_conforms"] != gold
                    choices.append({**shared, "reply": choice["reply"], "choice": choice["choice"],
                                    "comparison_scope": "pipeline_verdict_vs_trusted_decisions",
                                    "loop_conforms": choice["loop_conforms"], "gold_conforms": gold,
                                    "right_choice": None if gold is None else (choice["choice"] == "request") == disagree,
                                    "judgement": "uncheckable" if gold is None else "right_request" if disagree and choice["choice"] == "request"
                                                  else "unneeded_request" if choice["choice"] == "request" else "missed_request" if disagree else "right_no_request"})
                for revision in (meta.get("revision") or {}).get("revisions", []):
                    gold = scores[revision["reply"]]["gold_conforms"] if revision.get("answer_before") is not None else None
                    before, after = revision.get("answer_before") or {}, revision.get("answer_after") or {}
                    revisions.append({**shared, "reply": revision["reply"], "revision": revision["revision"],
                                      "decision": revision["decision"], "accepted": revision["accepted"], "gold_conforms": gold,
                                      "loop_before": before.get("loop_conforms"), "loop_after": after.get("loop_conforms"),
                                      "trigger_verdict_aligned": None if gold is None or "loop_conforms" not in after else before["loop_conforms"] != gold and after["loop_conforms"] == gold})
            except Exception as exc:
                row = {**shared, "event": "final", "validation_status": "input_error", "gold_conforms": None,
                       "task_correct": None, "assignment_correct": None, "strict_task_correct": None,
                       "fact_consistency_status": "not_checked", "fact_consistency_policy": FACT_POLICY,
                       "fact_error_types": "", "error": f"{type(exc).__name__}: {exc}"}
                rows.append(row)
                final_rows.append(row)
                details.write(json.dumps(row) + "\n")
            if (index+1) % 20 == 0:
                print(f"Scored {index+1}/{len(paths)} saved problem-runs", flush=True)
    finally:
        details.close()
    # CSV columns include failure-only fields as well.
    for name, records in (("per_answer_results.csv", rows), ("per_final_results.csv", final_rows),
                          ("choice_results.csv", choices), ("revision_results.csv", revisions)):
        fields = dict.fromkeys(k for r in records for k in r)
        write_csv(output / name, [{k: r.get(k) for k in fields} for r in records])
    summaries = summary_rows(final_rows)
    write_csv(output / "summary.csv", summaries)
    strict = summary_rows([{**r, "task_correct": r.get("strict_task_correct")} for r in final_rows])
    write_csv(output / "strict_summary.csv", [{**r, "score_policy": FACT_POLICY} for r in strict])
    for relative, old_hash in source_hashes.items():
        if digest((source / relative).read_bytes()) != old_hash:
            raise ValueError("Original result was modified")
    write_json(output / "mapping_registry.json", list(registry.records.values()))
    return final_rows, summaries, choices, revisions


def run_loop2_hook(source_root, model):
    """Explicit opt-in: run Eden unchanged, then let this entry point score saved answers."""
    script = Path(source_root).resolve() / "run_loop2_self.sh"
    if not script.is_file():
        raise ValueError("The source checkout must contain run_loop2_self.sh")
    environment = {**os.environ, "MAPPING_MODEL": ""}
    # Disable only the legacy mapping call. Own-vocabulary generation is unchanged.
    subprocess.run(["bash", str(script), model], cwd=script.parent, env=environment, check=True)


def write_report(output, finals, summaries, choices, revisions, registry):
    counts = Counter(r["validation_status"] for r in finals)
    fmt = lambda value: f"{100*value:.2f}%" if value is not None else "not checked"
    lines = ["# Connected mapping and Gold evaluation pipeline", "",
             f"Analyzed {len(finals)} saved problem-runs across {len({r['model'] for r in finals})} models. "
             f"New Call C requests: {registry.new_calls}. Loop 1/2 were not rerun by saved-data evaluation. "
             "Original results are unchanged; all outputs are separate derived files.", "",
             "## End-to-end path", "",
             "Exact answer-origin bundle -> cached or single-call mapping -> existing parser -> "
             "RDFLib/SPARQL CONSTRUCT -> trusted problem facts and Rule 9 hierarchy -> existing Gold SHACL. "
             "UNSOLVABLE uses the original exact solver through ProblemCase.load.", "",
             "## Final-answer coverage", "", "| Status | Count |", "|---|---:|"]
    lines += [f"| {status} | {n} |" for status, n in sorted(counts.items())]
    lines += ["", "## Mapping audit", "",
              "| Bundle | Raw full mapping valid | Selected origin | Placement reviewed |",
              "|---|---|---|---|"]
    lines += [f"| {r['bundle']} | {r.get('llm_mapping_valid')} | {r.get('mapping_origin', r['status'])} | "
              f"{r['placement_reviewed']} |" for r in registry.records.values()]
    if any(r.get("mapping_origin") == "reviewed_override" for r in registry.records.values()):
        lines += ["", "One selected mapping is a separate reviewed override of a rejected full LLM response. "
                  "It removes an unsupported bookSize object/datatype equivalence; the LLM-proposed storedOn correspondence "
                  "is unchanged. The original response and failed assessment are retained alongside review_adjustments.json. "
                  "Affected assignment scores use this reviewed artifact and are not an unaided automatic-mapping success."]
    if (output / "mapping_generation_run.json").exists():
        generation = json.loads((output / "mapping_generation_run.json").read_text())
        lines += ["", f"The separate mapping-generation run made {generation['new_requests']} requests; "
                  f"{generation['raw_full_valid']} raw full response passed. The final validation run reused the cache. "
                  "See mapping_generation_run.json for measured tokens/runtime and preserved failures."]
    lines += ["", "## Results by experimental condition", "",
              "S/U use checked solvable/unsolvable finals. H = 2SU/(S+U). Pending mappings are not "
              "silently scored as wrong answers. Parse/identity/missing-answer failures are unsuccessful "
              "responses, not ordinary Gold RDF rule violations. Read coverage alongside success.", "",
              "| Dataset | Model | Variant | Wording | Shape run | Attempts | Checked | S | U | H (checked) | RDF Gold checked |",
              "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|"]
    lines += [f"| {r['dataset']} | {r['model']} | {r['variant']} | {r['wording']} | {r['shape_run']} | {r['attempts']} | {r['task_checked']} | "
              f"{fmt(r['S'])} | {fmt(r['U'])} | {fmt(r['H'])} | {r['gold_rdf_checked']} |" for r in summaries]
    if any("strict_task_correct" in r for r in finals):
        facts = Counter(r.get("fact_consistency_status", "not_checked") for r in finals)
        changes = sum(r.get("assignment_correct") is True and r.get("strict_task_correct") is False for r in finals)
        lines += ["", "## Strict restated-fact scoring", "",
                  "The assignment columns above are preserved. strict_summary.csv uses strict_task_correct: "
                  "assignment correctness AND the restated-fact audit. Correct solver-backed UNSOLVABLE "
                  "decisions need no RDF fact audit. Missing restatements are allowed; asserted facts use "
                  "the original checker defaults. Only permitted Rule 9 ancestor links are allowed. "
                  "Invented books, shelves or topics and multiple values on single-valued attributes fail. "
                  "An unresolved consumed mapping is uncheckable, unless a confirmed contradiction "
                  "already establishes failure. These diagnostic errors are not invented Gold Rule IDs.", "",
                  f"Final fact-audit statuses: {dict(sorted(facts.items()))}. "
                  f"Assignment successes rejected by the strict audit: {changes}. "
                  "Read strict scores with their own checked denominators and coverage. "
                  "answers/ preserves raw_answer.ttl, restated_facts.ttl and fact_consistency.json. "
                  "The selected cached mappings are reused; a placement-only review does not certify "
                  "other fact or value correspondences. No mapping claims are repaired by this check."]
    choice_counts = Counter(c["judgement"] for c in choices)
    decisions = Counter(r["decision"] for r in revisions)
    lines += ["", "## C+R records", "",
              f"Recorded choices: {dict(choice_counts)}. All revision requests: {dict(decisions)}. "
              "Uncheckable requests/choices remain in the output, including requests without an associated RDF answer. "
              "The comparison is operational loop verdict versus trusted-decision Gold, not proof of an isolated SHACL defect. "
              "A trigger verdict becoming aligned does not establish held-out repair quality or a causal benefit.", "",
              "## Version selection and mapping limits", "",
              "A reply's RDF uses the bundle available before a same-reply revision. Its generated validation can use "
              "the accepted new bundle. Final answer selection follows the existing RevisionChecker's last-answer semantics. "
              "Answer-origin and validation bundles are saved separately. A renamed revision never silently reuses an "
              "initial mapping. The cache key includes ontology, SHACL, reference, prompt and requested LLM settings.", "",
              "Only the placement correspondence is used for assignment scoring. Parent-topic and generic Size alignment "
              "issues do not rewrite trusted facts. Full ontology/shape equivalence is not certified. Generated mappings "
              "without a scoped review are explicitly marked unreviewed: their Gold scores remain conditional on mapping correctness.", "",
              "## Scope and outputs", "",
              "Verified fixed naming, verified free naming and unverified stress results remain separate by dataset/condition. "
              f"Repeated runs are retained. Difficulties: {', '.join(sorted({r['difficulty'] for r in finals}))}; "
              f"wordings: {', '.join(sorted({r['wording'] for r in finals}))}; "
              f"underlying problems: {len({r['problem_id'] for r in finals})}. Model comparisons "
              "also differ in the generated shapes and are descriptive. PV2c uses the existing anonymous-book "
              "profile/count matcher; free naming requires a separate scoped profile review. Missing "
              "correspondences remain pending. The older call-B mapping condition remains unsupported.", "",
              "per_answer_results.csv includes replies and final selections; use per_final_results.csv for final metrics. "
              "gold_details.jsonl preserves reports/failures. summary.csv, choice_results.csv, revision_results.csv and "
              "mapping_registry.json preserve denominators, decisions and exact cache provenance. answers/ contains placements.ttl "
              "and complete gold_data.ttl for checked RDF. Missing mappings do not produce a Gold pass/fail.", "",
              "This connects assignment scoring, restated-fact diagnostics and operational request grading. "
              "It does not implement CQA or establish full ontology equivalence.", ""]
    (output / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--source-root", type=Path)
    source.add_argument("--source-ref", default="03384098")
    parser.add_argument("--results", nargs="+", default=list(DEFAULT_ROOTS), help="Source-root-relative result directories")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mapping-cache", type=Path)
    parser.add_argument("--reuse-gold-from", type=Path,
                        help="Reuse saved trusted-graph checks for the same pinned source revision and identical graphs")
    parser.add_argument("--reuse-equivalent-ontology-mappings", action="store_true",
                        help="Reuse resolved scoring correspondences for isomorphic ontology graphs; never transfer shape mappings")
    parser.add_argument("--config", type=Path, default=ROOT / "evaluation/configs/mapping.toml")
    parser.add_argument("--generate-missing", action="store_true", help="Authorize one Call C per missing exact-input cache entry")
    parser.add_argument("--run-loop2-model", help="Opt-in: run Eden's script for this model before automatic evaluation (new experiment calls)")
    args = parser.parse_args(argv)
    previous = None
    if args.reuse_gold_from:
        if args.source_root:
            parser.error("--reuse-gold-from requires a pinned --source-ref")
        previous = json.loads((args.reuse_gold_from / "run.json").read_text())
        commit = subprocess.check_output(["git", "rev-parse", args.source_ref], cwd=ROOT, text=True).strip()
        if previous.get("source_commit") != commit:
            parser.error("Saved Gold checks require the same pinned source_commit")
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("Output must be new or empty")
    if args.run_loop2_model:
        if not args.source_root:
            parser.error("--run-loop2-model requires --source-root pointing to an Eden checkout")
        run_loop2_hook(args.source_root, args.run_loop2_model)
    args.output.mkdir(parents=True, exist_ok=True)
    with source_tree(args.source_root, args.source_ref, args.results) as (root, commit):
        extra = {"reuse_equivalent_ontology": True} if args.reuse_equivalent_ontology_mappings else {}
        registry = MappingRegistry(root, args.mapping_cache or args.output / "mapping_cache",
                                   load_llm_config(args.config), args.generate_missing, **extra)
        reuse = {"reuse_gold": args.reuse_gold_from} if args.reuse_gold_from else {}
        finals, summaries, choices, revisions = evaluate(root, args.results, args.output, registry, **reuse)
        write_report(args.output, finals, summaries, choices, revisions, registry)
        counts = Counter(r["validation_status"] for r in finals)
        write_json(args.output / "run.json", {"source_commit": commit, "result_roots": args.results,
                   "final_answers": len(finals), "new_mapping_calls": registry.new_calls,
                   "statuses": dict(counts), "gold_rdf_checked": sum(r["gold_conforms"] is not None for r in finals),
                   "original_results_unchanged": True, "loop_experiments_rerun": args.run_loop2_model is not None,
                   "started_loop2_model": args.run_loop2_model, "strict_fact_policy": FACT_POLICY,
                   "equivalent_ontology_mapping_reuse_enabled": args.reuse_equivalent_ontology_mappings,
                   "reused_gold_from": str(args.reuse_gold_from) if args.reuse_gold_from else None,
                   "reused_gold_details_sha256": digest((args.reuse_gold_from / "gold_details.jsonl").read_bytes())
                       if args.reuse_gold_from else None})
        print(json.dumps({"final_answers": len(finals), "new_mapping_calls": registry.new_calls, "statuses": dict(counts)}, indent=2))


if __name__ == "__main__":
    main()
