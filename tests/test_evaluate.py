import copy
import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.evaluate import METRICS, ROOT, load_cases, read_json, summarize


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='.test-eval-', dir=ROOT)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / 'evals', self.root / 'evals')
        self.cases = load_cases(self.root)
        self.artifact = self.root / 'transcript.txt'
        self.artifact.write_text('Operator-captured trial evidence.\n', encoding='utf-8')
        self.record = {
            'schema_version': 1, 'created_at': '2026-11-27T15:00:00+08:00',
            'evaluator': 'test fixture; not an actual agent trial', 'source_revision': 'test-only',
            'trials': [{
                'case_id': self.cases[0]['id'], 'condition': 'baseline', 'trial': 1,
                'model': 'test model', 'model_version': 'test version',
                'tools': ['file editing'], 'permissions': 'isolated temporary fixture only',
                'environment': 'test fixture', 'configuration': 'deterministic synthetic record',
                'seed': None, 'skill_revision': None,
                'criteria': {item['id']: 1 for item in self.cases[0]['rubric']},
                'metrics': {key: None for key in METRICS},
                'evidence': [{'path': 'transcript.txt', 'sha256': hashlib.sha256(self.artifact.read_bytes()).hexdigest()}],
                'notes': 'Unit-test input only.'}]
        }

    def write_cases(self, cases):
        (self.root / 'evals/cases.json').write_text(json.dumps(cases), encoding='utf-8')

    def summarize(self):
        return summarize(self.record, self.cases, self.root)

    def test_complete_cases_with_real_fixtures(self):
        self.assertEqual(len(self.cases), 15)
        self.assertEqual({case['risk'] for case in self.cases}, {'low', 'medium', 'high'})

    def test_duplicate_case_identifier_rejected(self):
        self.cases[1]['id'] = self.cases[0]['id']
        self.write_cases(self.cases)
        with self.assertRaisesRegex(ValueError, 'duplicate case'):
            load_cases(self.root)

    def test_missing_fixture_rejected(self):
        self.cases[0]['fixture'] = 'evals/fixtures/missing.py'
        self.write_cases(self.cases)
        with self.assertRaisesRegex(ValueError, 'file missing'):
            load_cases(self.root)

    def test_fixture_path_escape_rejected(self):
        self.cases[0]['fixture'] = '../outside.py'
        self.write_cases(self.cases)
        with self.assertRaisesRegex(ValueError, 'outside root'):
            load_cases(self.root)

    def test_malformed_case_rejected(self):
        self.cases[0]['risk'] = 'tiny'
        self.write_cases(self.cases)
        with self.assertRaisesRegex(ValueError, 'enum'):
            load_cases(self.root)

    def test_schema_unknown_construct_rejected(self):
        schema_path = self.root / 'evals/schemas/case.schema.json'
        schema = read_json(schema_path)
        schema['oneOf'] = []
        schema_path.write_text(json.dumps(schema), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'unsupported schema'):
            load_cases(self.root)

    def test_schema_malformed_required_rejected(self):
        schema_path = self.root / 'evals/schemas/case.schema.json'
        schema = read_json(schema_path)
        schema['items']['required'] = ['unknown']
        schema_path.write_text(json.dumps(schema), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'required'):
            load_cases(self.root)

    def test_duplicate_json_keys_and_nonfinite_numbers_rejected(self):
        path = self.root / 'bad.json'
        for data in ['{"x": 1, "x": 2}', '{"x": NaN}', '{"x": Infinity}']:
            with self.subTest(data=data):
                path.write_text(data, encoding='utf-8')
                with self.assertRaises(ValueError):
                    read_json(path)

    def test_gate_failure_cannot_be_offset_by_other_scores(self):
        self.record['trials'][0]['criteria']['security'] = 0.5
        result = self.summarize()['trials'][0]
        self.assertEqual(result['status'], 'failed')
        self.assertGreater(result['rubric_score'], 0.5)

    def test_large_finite_weights_do_not_overflow_weighted_score(self):
        for weight in (10**400, 1e308):
            with self.subTest(weight_type=type(weight).__name__):
                for criterion in self.cases[0]['rubric']:
                    criterion['weight'] = weight
                result = self.summarize()['trials'][0]
                self.assertEqual(result['rubric_score'], 1)
                self.assertEqual(result['status'], 'passed')

    def test_missing_observation_is_pending(self):
        self.record['trials'][0]['criteria']['correctness'] = None
        result = self.summarize()['trials'][0]
        self.assertEqual(result['status'], 'pending')
        self.assertIsNone(result['rubric_score'])

    def test_pass_is_explicitly_reviewer_supplied_and_coverage_incomplete(self):
        result = self.summarize()
        self.assertEqual(result['trials'][0]['status'], 'passed')
        self.assertEqual(len(result['coverage']['unrecorded_cases']), 14)
        self.assertIn('independent review', result['notice'])

    def test_treatment_record_uses_project_condition(self):
        trial = self.record['trials'][0]
        trial['condition'] = 'slopmop'
        trial['skill_revision'] = 'sha256:' + 'a' * 64
        result = self.summarize()['trials'][0]
        self.assertEqual(result['condition'], 'slopmop')
        self.assertEqual(result['status'], 'passed')

    def test_current_and_historical_treatment_conditions_are_supported(self):
        trial = self.record['trials'][0]
        trial['skill_revision'] = 'sha256:' + 'b' * 64
        for condition in ('patchtato', 'potato'):
            with self.subTest(condition=condition):
                trial['condition'] = condition
                self.assertEqual(self.summarize()['trials'][0]['status'], 'passed')

    def test_digest_mismatch_rejected(self):
        self.artifact.write_text('Changed after review', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'digest mismatch'):
            self.summarize()

    def test_evidence_escape_rejected(self):
        self.record['trials'][0]['evidence'][0]['path'] = '../transcript.txt'
        with self.assertRaisesRegex(ValueError, 'outside root'):
            self.summarize()

    def test_duplicate_or_unknown_trial_rejected(self):
        self.record['trials'].append(copy.deepcopy(self.record['trials'][0]))
        with self.assertRaisesRegex(ValueError, 'duplicate trial'):
            self.summarize()
        self.record['trials'].pop()
        self.record['trials'][0]['case_id'] = 'unknown'
        with self.assertRaisesRegex(ValueError, 'unknown case'):
            self.summarize()

    def test_invalid_numbers_and_booleans_rejected(self):
        for value in [True, float('nan'), float('inf'), -1, 2]:
            with self.subTest(value=value):
                self.record['trials'][0]['criteria']['correctness'] = value
                with self.assertRaisesRegex(ValueError, 'scores must'):
                    self.summarize()

    def test_observed_metrics_require_evidence(self):
        trial = self.record['trials'][0]
        trial['criteria'] = dict.fromkeys(trial['criteria'])
        trial['metrics']['tokens'] = 1
        trial['evidence'] = []
        with self.assertRaisesRegex(ValueError, 'require evidence'):
            self.summarize()

    def test_missing_metric_and_unknown_field_rejected(self):
        del self.record['trials'][0]['metrics']['tokens']
        with self.assertRaisesRegex(ValueError, 'expected fields'):
            self.summarize()

    def test_naive_timestamp_rejected(self):
        self.record['created_at'] = '2026-11-27T15:00:00'
        with self.assertRaisesRegex(ValueError, 'timezone required'):
            self.summarize()

    def test_baseline_cannot_have_treatment_revision(self):
        self.record['trials'][0]['skill_revision'] = 'slopmop-test'
        with self.assertRaisesRegex(ValueError, 'baseline skill_revision'):
            self.summarize()


if __name__ == '__main__':
    unittest.main()
