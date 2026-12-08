import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parents[2]

class ContractTests(unittest.TestCase):
    def setUp(self):
        schema=json.loads((ROOT/'schemas/v0.1/observation.schema.json').read_text())
        Draft202012Validator.check_schema(schema)
        self.validator=Draft202012Validator(schema,format_checker=FormatChecker())
        self.example=json.loads((ROOT/'examples/observation.json').read_text())
    def test_example(self):
        self.validator.validate(self.example)
    def test_requires_provenance(self):
        del self.example['provenance']['source_record_id']
        self.assertTrue(list(self.validator.iter_errors(self.example)))
    def test_requires_timezone(self):
        self.example['interval']['start']='2026-11-01T08:00:00'
        self.assertTrue(list(self.validator.iter_errors(self.example)))
    def test_rejects_text_measurement(self):
        self.example['value']='feels better'
        self.assertTrue(list(self.validator.iter_errors(self.example)))
