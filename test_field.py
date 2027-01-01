import json
from pathlib import Path
import subprocess
import sys
import unittest

from field.routes import paths
from field.walk import walk

ROOT = Path(__file__).parent / 'field'


class FieldTests(unittest.TestCase):
    def test_routes(self):
        data = json.loads((ROOT / 'routes.json').read_text())
        for row in data['routes']:
            route = row['route']
            for src, dst in zip(route, route[1:]):
                self.assertIn(dst, data['links'][src])
            pages = route[:-1] + [route[-1].removesuffix('.md') + '.md']
            self.assertEqual(row['bytes'], sum(data['pages']['https://docs.temporal.io'+p]['bytes']
                                               for p in pages))
        for arm, total in [('HTML', 422677), ('Index', 93594)]:
            self.assertEqual(sum(r['bytes'] for r in data['routes'] if r['arm'] == arm), total)

    def test_replay(self):
        raw = subprocess.check_output([sys.executable, str(ROOT / 'walk.py')], text=True)
        self.assertEqual(raw, (ROOT / 'walk.json').read_text())
        rows = json.loads(raw)
        self.assertEqual(len(rows), 18)
        for arm, hits in [('HTML', 3), ('Index', 2), ('Local patch', 3)]:
            self.assertEqual(sum(r['found'] for r in rows if r['arm'] == arm), hits)

    def test_parser(self):
        self.assertEqual(paths('/', '<a href="/good">X</a><a href="https://other.com/">Y</a>'),
                         {'/good'})
        self.assertEqual(walk({'/': ['/cli']}, '/', 'unknown'), ['/'])

    def test_handoff(self):
        data = json.loads((ROOT / 'control.json').read_text())
        self.assertTrue(data['grpc'])
        self.assertEqual(data['ui']['namespace'], 'default')
        self.assertEqual(data['ui']['status'], 200)
        self.assertEqual(len({r['run_id'] for r in data['trials']}), 3)
        for r in data['trials']:
            self.assertEqual(r['paused_status'], 'RUNNING')
            self.assertIn('workflow_execution_signaled_event_attributes', r['paused_history'])
            self.assertEqual(r['history'][:len(r['paused_history'])], r['paused_history'])
            self.assertEqual(r['history'][-1], 'workflow_execution_completed_event_attributes')
            self.assertEqual(r['result'], 'approved:' + r['workflow_id'])
