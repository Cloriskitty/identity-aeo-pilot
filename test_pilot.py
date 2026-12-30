import csv
import tempfile
import unittest
from pathlib import Path
from pilot import FIELDS, generate, panel, summarize


class PilotTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'test.csv'
        self.rows = list(panel('Synthetic fixture'))
        self.rows[0].update(date='2026-01-01', model='mock', reviewer='test', status='ok',
                            mentioned=1, supported=1, correct=0, evidence='sample',
                            cited_url='https://example.org/test')
        self.rows[1]['status'] = 'failed'

    def report(self):
        with self.path.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(self.rows)
        return summarize(self.path)

    def test_counts(self):
        report = self.report()
        self.assertIn('Unbranded | 1 | 1 | 7 | 1/1 | 1/1 | 0/1', report)
        self.assertIn('Branded | 0 | 0 | 3 | —', report)

    def test_evidence(self):
        self.rows[0]['evidence'] = ''
        with self.assertRaises(ValueError):
            self.report()

    def test_changed_prompt(self):
        self.rows[2]['prompt'] = 'another question'
        with self.assertRaises(ValueError):
            self.report()

    def test_no_overwrite(self):
        generate(self.path, 'baseline')
        with self.assertRaises(FileExistsError):
            generate(self.path, 'next')
