"""Verify the shared Hard-5 inputs and configuration locally; no LLM calls."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
for path in (ROOT, ROOT / 'loop_pipeline'):
    sys.path.insert(0, str(path))

from Problem_instance_generator.generate_instances import generate_instance, load_csv, to_problem
from Problem_instance_generator.solver import check_assignment, passes_precheck, solve
from loop_pipeline.instances import solution_to_turtle
from loop_pipeline.loop_checker import check
from loop_pipeline.run_batch import load_selection, prepare

HERE = Path(__file__).resolve().parent
DEFAULT_CONFIG = ROOT / 'loop_pipeline/configs/shared_hard_5_v2.toml'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def verify(config=DEFAULT_CONFIG):
    manifest = json.loads((HERE / 'manifest.json').read_text())
    ids = json.loads((HERE / 'case_ids.json').read_text())
    frozen = HERE / 'instances.csv'
    assert digest(frozen) == manifest['csv_sha256'], 'Frozen CSV checksum mismatch'
    assert ids == manifest['case_ids'], 'Shared ID list differs from manifest'
    assert len(ids) == len(set(ids)) == 5
    assert not set(ids) & set(manifest['excluded_case_ids'])
    previous = HERE.parent / manifest['previous_dataset'] / 'instances.csv'
    assert digest(previous) == manifest['previous_dataset_csv_sha256'], 'Previous dataset changed'
    previous_cases = load_csv(previous)
    assert not set(ids) & {i['case_id'] for i in previous_cases}
    def facts(i):
        return json.dumps({k: i[k] for k in ('books', 'shelves', 'topic_hierarchy')}, sort_keys=True)
    assert not {facts(i) for i in load_csv(frozen)} & {facts(i) for i in previous_cases}
    source = ROOT / manifest['source_csv']
    assert digest(source) == manifest['source_csv_sha256'], 'Source CSV changed'
    source_cases = {i['case_id']: i for i in load_csv(source)}
    assert all(i == source_cases[i['case_id']] for i in load_csv(frozen))
    assert all(int(case.rsplit('_', 1)[1]) > 4 for case in ids)
    for name, expected in manifest['verification_source_sha256'].items():
        assert digest(ROOT / name) == expected, f'Verification code/input changed: {name}'

    cfg, selected = load_selection(config)
    assert [i['case_id'] for i in selected] == ids, 'Batch does not select the five shared IDs in order'
    assert [i['case_id'] for i in load_csv(frozen)] == ids
    assert [Path(p).resolve() for p in cfg['input']['instances_files']] == [frozen.resolve()]
    assert cfg['run']['difficulties'] == ['Hard']
    assert cfg['run']['max_rounds'] == 3 and cfg['run']['limit'] == 0
    assert cfg['run']['check'] is True and cfg['run']['precheck'] is False
    assert cfg['llm']['temperature'] == .7 and cfg['input']['consistency'] == 'shacl'
    assert Counter(i['solvable'] for i in selected) == {True: 3, False: 2}
    ontology = cfg['input']['ontology_file']
    output = []
    for instance in selected:
        assert instance['difficulty'] == 'Hard'
        regenerated = generate_instance('Hard', instance['seed'])
        assert all(regenerated[k] == instance[k] for k in ('books', 'shelves', 'topic_hierarchy'))
        _, parsed, _ = prepare(instance, cfg)
        assignment = solve(parsed)
        assert (assignment is not None) == instance['solvable'], instance['case_id']
        assert (solve(to_problem(instance)) is not None) == instance['solvable']
        assert passes_precheck(parsed) and instance['passes_precheck']
        if assignment is not None:
            assert not check_assignment(parsed, assignment)
            assert not check_assignment(parsed, instance['solution'])
            graph = solution_to_turtle(parsed, assignment)
            result = check(f'```turtle\n{graph}\n```', parsed, cfg['input']['shacl_file'],
                           ontology, consistency=cfg['input']['consistency'])
            assert result['conforms'], (instance['case_id'], result['violations'])
        output.append({'case_id': instance['case_id'], 'solvable': instance['solvable'],
                       'generation_seed': instance['seed']})
    print(json.dumps({'verified': output, 'max_rounds': 3, 'csv_sha256': digest(frozen),
                      'inference_calls': 0}, indent=2))
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=DEFAULT_CONFIG)
    verify(parser.parse_args().config)
