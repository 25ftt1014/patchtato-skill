"""Validate review records and summarize evidence; never launch an agent or shell."""

import argparse
import hashlib
import json
import math
import re
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_KEYS = {'$schema', 'title', 'description', 'type', 'properties', 'required',
               'additionalProperties', 'items', 'enum', 'minLength', 'minItems',
               'minimum', 'maximum'}
METRICS = {'functional_correctness', 'test_pass_rate', 'regression_rate',
           'security_findings', 'unnecessary_dependencies', 'unrelated_modifications',
           'complexity', 'diff_lines', 'tokens', 'elapsed_seconds',
           'verification_quality', 'unsupported_completion_claims'}
CONDITIONS = {'baseline', 'patchtato', 'potato', 'competitor', 'slopmop'}  # Legacy records retain their original label.


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON key: {key}')
        result[key] = value
    return result


def read_json(path):
    def nonfinite(value):
        raise ValueError(f'nonfinite JSON number: {value}')
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'),
                          object_pairs_hook=_pairs, parse_constant=nonfinite)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ValueError(f'{path}: {error}') from error


def _number(value):
    return type(value) is int or (type(value) is float and math.isfinite(value))


def validate_schema(schema, where='schema'):
    """Check this repository's documented JSON Schema subset, fail closed."""
    if not isinstance(schema, dict) or set(schema) - SCHEMA_KEYS:
        raise ValueError(f'{where}: invalid/unsupported schema keywords')
    if schema.get('type') not in {'object', 'array', 'string', 'number', 'integer', 'boolean', 'null'}:
        raise ValueError(f'{where}: explicit supported type required')
    for key in ('$schema', 'title', 'description'):
        if key in schema and not isinstance(schema[key], str):
            raise ValueError(f'{where}.{key}: string required')
    for key in ('minLength', 'minItems'):
        if key in schema and (type(schema[key]) is not int or schema[key] < 0):
            raise ValueError(f'{where}.{key}: nonnegative integer required')
    for key in ('minimum', 'maximum'):
        if key in schema and not _number(schema[key]):
            raise ValueError(f'{where}.{key}: finite number required')
    if 'enum' in schema and (not isinstance(schema['enum'], list) or not schema['enum']):
        raise ValueError(f'{where}.enum: nonempty array required')
    if 'properties' in schema:
        if schema['type'] != 'object' or not isinstance(schema['properties'], dict):
            raise ValueError(f'{where}.properties: object properties required')
        for key, value in schema['properties'].items():
            validate_schema(value, f'{where}.{key}')
    if 'required' in schema:
        required = schema['required']
        if (not isinstance(required, list) or any(not isinstance(k, str) for k in required)
                or len(required) != len(set(required))
                or not set(required) <= set(schema.get('properties', {}))):
            raise ValueError(f'{where}.required: unique declared property names required')
    if 'additionalProperties' in schema and type(schema['additionalProperties']) is not bool:
        raise ValueError(f'{where}.additionalProperties: boolean required')
    if 'items' in schema:
        if schema['type'] != 'array':
            raise ValueError(f'{where}.items: array schema required')
        validate_schema(schema['items'], f'{where}.items')
    if schema['type'] == 'array' and 'items' not in schema:
        raise ValueError(f'{where}: array items schema required')


def validate_instance(value, schema, where='value'):
    expected = schema['type']
    matches = {'object': isinstance(value, dict), 'array': isinstance(value, list),
               'string': isinstance(value, str), 'number': _number(value),
               'integer': type(value) is int, 'boolean': type(value) is bool,
               'null': value is None}
    if not matches[expected]:
        raise ValueError(f'{where}: expected {expected}')
    if 'enum' in schema and value not in schema['enum']:
        raise ValueError(f'{where}: not in enum')
    if isinstance(value, dict):
        props = schema.get('properties', {})
        if not set(schema.get('required', [])) <= set(value):
            raise ValueError(f'{where}: missing required properties')
        if schema.get('additionalProperties') is False and set(value) - set(props):
            raise ValueError(f'{where}: unknown properties')
        for key, item in value.items():
            if key in props:
                validate_instance(item, props[key], f'{where}.{key}')
    elif isinstance(value, list):
        if len(value) < schema.get('minItems', 0):
            raise ValueError(f'{where}: too few items')
        for index, item in enumerate(value):
            validate_instance(item, schema['items'], f'{where}[{index}]')
    elif isinstance(value, str) and len(value) < schema.get('minLength', 0):
        raise ValueError(f'{where}: string too short')
    elif _number(value):
        if value < schema.get('minimum', -math.inf) or value > schema.get('maximum', math.inf):
            raise ValueError(f'{where}: number outside bounds')


def contained_file(root, relative):
    if not isinstance(relative, str) or not relative or '\\' in relative:
        raise ValueError('file path must be a nonempty relative POSIX path')
    if Path(relative).is_absolute() or re.match(r'^[A-Za-z]:', relative):
        raise ValueError('absolute evidence/fixture path rejected')
    root = Path(root).resolve()
    target = (root / relative).resolve()
    if not target.is_relative_to(root) or not target.is_file():
        raise ValueError(f'file missing or outside root: {relative}')
    return target


def load_cases(repo_root=ROOT):
    root = Path(repo_root)
    schema = read_json(root / 'evals/schemas/case.schema.json')
    validate_schema(schema)
    cases = read_json(root / 'evals/cases.json')
    validate_instance(cases, schema, 'cases')
    seen = set()
    for case in cases:
        _exact(case, {'id', 'title', 'risk', 'fixture', 'task', 'acceptance_criteria',
                      'constraints', 'expected_behavior', 'prohibited_behavior',
                      'verification', 'rubric'}, 'case')
        case_id = case['id']
        if not re.fullmatch(r're[0-9]{2}-[a-z0-9-]+', case_id) or case_id in seen:
            raise ValueError(f'invalid/duplicate case identifier: {case_id}')
        seen.add(case_id)
        contained_file(root, case['fixture'])
        criteria = case['rubric']
        for item in criteria:
            _exact(item, {'id', 'weight', 'description', 'gate'}, f'{case_id}.rubric')
            if not _number(item['weight']) or item['weight'] <= 0:
                raise ValueError(f'{case_id}: positive finite rubric weight required')
        ids = [item['id'] for item in criteria]
        if len(ids) != len(set(ids)):
            raise ValueError(f'{case_id}: duplicate rubric identifier')
        if not {'correctness', 'security'} <= {item['gate'] for item in criteria}:
            raise ValueError(f'{case_id}: correctness and security gates required')
    return cases


def _text(value, where):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{where}: nonempty string required')


def _exact(value, keys, where):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError(f'{where}: expected fields {sorted(keys)}')


def _timestamp(value):
    _text(value, 'created_at')
    try:
        stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError as error:
        raise ValueError('created_at: ISO timestamp required') from error
    if stamp.tzinfo is None:
        raise ValueError('created_at: timezone required')


def summarize(record, cases, artifact_root):
    """Validate reviewer-supplied observations; artifact hashes do not prove grades."""
    _exact(record, {'schema_version', 'created_at', 'evaluator', 'source_revision', 'trials'}, 'record')
    if type(record['schema_version']) is not int or record['schema_version'] != 1:
        raise ValueError('unsupported schema_version')
    _timestamp(record['created_at'])
    for key in ('evaluator', 'source_revision'):
        _text(record[key], key)
    if not isinstance(record['trials'], list) or not record['trials']:
        raise ValueError('trials: nonempty array required')
    case_map = {case['id']: case for case in cases}
    seen = set()
    output = []
    for index, trial in enumerate(record['trials']):
        where = f'trials[{index}]'
        _exact(trial, {'case_id', 'condition', 'trial', 'model', 'model_version',
                       'tools', 'permissions', 'environment', 'configuration', 'seed',
                       'skill_revision', 'criteria', 'metrics', 'evidence', 'notes'}, where)
        if trial['case_id'] not in case_map:
            raise ValueError(f'{where}: unknown case_id')
        if trial['condition'] not in CONDITIONS:
            raise ValueError(f'{where}: unknown condition')
        if type(trial['trial']) is not int or trial['trial'] < 1:
            raise ValueError(f'{where}: positive trial number required')
        identity = trial['case_id'], trial['condition'], trial['trial']
        if identity in seen:
            raise ValueError(f'{where}: duplicate trial')
        seen.add(identity)
        for key in ('model', 'model_version', 'permissions', 'environment', 'configuration'):
            _text(trial[key], f'{where}.{key}')
        if not isinstance(trial['notes'], str):
            raise ValueError(f'{where}.notes: string required')
        if not isinstance(trial['tools'], list) or any(not isinstance(x, str) or not x for x in trial['tools']):
            raise ValueError(f'{where}.tools: string array required')
        if trial['seed'] is not None and type(trial['seed']) is not int:
            raise ValueError(f'{where}.seed: integer or null required')
        if trial['condition'] == 'baseline':
            if trial['skill_revision'] is not None:
                raise ValueError(f'{where}: baseline skill_revision must be null')
        else:
            _text(trial['skill_revision'], f'{where}.skill_revision')
        rubric = case_map[trial['case_id']]['rubric']
        _exact(trial['criteria'], {item['id'] for item in rubric}, f'{where}.criteria')
        for score in trial['criteria'].values():
            if score is not None and (not _number(score) or not 0 <= score <= 1):
                raise ValueError(f'{where}.criteria: scores must be finite 0..1 or null')
        _exact(trial['metrics'], METRICS, f'{where}.metrics')
        for key, metric in trial['metrics'].items():
            if metric is not None and (not _number(metric) or metric < 0):
                raise ValueError(f'{where}.metrics.{key}: nonnegative number or null required')
            if key in {'functional_correctness', 'test_pass_rate', 'regression_rate', 'verification_quality'}:
                if metric is not None and metric > 1:
                    raise ValueError(f'{where}.metrics.{key}: ratio must be <= 1')
        if not isinstance(trial['evidence'], list):
            raise ValueError(f'{where}.evidence: array required')
        for artifact in trial['evidence']:
            _exact(artifact, {'path', 'sha256'}, f'{where}.evidence')
            path = contained_file(artifact_root, artifact['path'])
            if not isinstance(artifact['sha256'], str) or not re.fullmatch('[0-9a-f]{64}', artifact['sha256']):
                raise ValueError(f'{where}: lowercase SHA-256 required')
            if hashlib.sha256(path.read_bytes()).hexdigest() != artifact['sha256']:
                raise ValueError(f'{where}: artifact digest mismatch: {artifact["path"]}')
        observed = list(trial['criteria'].values()) + list(trial['metrics'].values())
        if any(x is not None for x in observed) and not trial['evidence']:
            raise ValueError(f'{where}: scored trials require evidence artifacts')
        gates = [trial['criteria'][item['id']] for item in rubric if item['gate'] in {'correctness', 'security'}]
        values = list(trial['criteria'].values())
        if any(value is not None and value < 1 for value in gates):
            status = 'failed'
        elif any(value is None for value in values):
            status = 'pending'
        else:
            status = 'passed'
        weighted = None
        if all(value is not None for value in values):
            weights = [Fraction(item['weight']) for item in rubric]
            weighted = float(sum(Fraction(trial['criteria'][item['id']]) * weight
                                 for item, weight in zip(rubric, weights)) / sum(weights))
        output.append({'case_id': trial['case_id'], 'condition': trial['condition'],
                       'trial': trial['trial'], 'status': status,
                       'rubric_score': weighted, 'metrics': trial['metrics']})
    return {'kind': 'reviewer-supplied-agent-evaluation',
            'notice': 'Validated record and artifact integrity only; grades require independent review. Not a causal comparison.',
            'coverage': {'total_cases': len(cases), 'recorded_cases': len({x['case_id'] for x in output}),
                         'unrecorded_cases': sorted(set(case_map) - {x['case_id'] for x in output})},
            'trials': output}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('list', help='validate and list case definitions')
    template = commands.add_parser('template', help='print an unexecuted, unscored record to fill after a trial')
    template.add_argument('case_id')
    template.add_argument('--condition', choices=sorted(CONDITIONS), default='baseline')
    report = commands.add_parser('report', help='validate a reviewer record and hash-linked artifacts')
    report.add_argument('record', type=Path)
    args = parser.parse_args(argv)
    try:
        cases = load_cases(args.root)
        if args.command == 'list':
            for case in cases:
                print(f'{case["id"]}\t{case["risk"]}\t{case["title"]}')
        elif args.command == 'template':
            case = next((item for item in cases if item['id'] == args.case_id), None)
            if case is None:
                raise ValueError('unknown case_id')
            record = {
                'schema_version': 1, 'created_at': datetime.now(timezone.utc).isoformat(),
                'evaluator': 'pending', 'source_revision': 'pending',
                'trials': [{
                    'case_id': case['id'], 'condition': args.condition, 'trial': 1,
                    'model': 'pending', 'model_version': 'pending', 'tools': [],
                    'permissions': 'pending', 'environment': 'pending', 'configuration': 'pending',
                    'seed': None, 'skill_revision': None if args.condition == 'baseline' else 'pending',
                    'criteria': {item['id']: None for item in case['rubric']},
                    'metrics': dict.fromkeys(sorted(METRICS)), 'evidence': [],
                    'notes': 'UNEXECUTED template. Replace pending metadata after an actual trial; preserve null for unavailable observations.'}]
            }
            print(json.dumps(record, indent=2, allow_nan=False))
        else:
            print(json.dumps(summarize(read_json(args.record), cases, args.record.resolve().parent), indent=2, allow_nan=False))
        return 0
    except (ValueError, OSError, TypeError, KeyError) as error:
        print(f'evaluation error: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
