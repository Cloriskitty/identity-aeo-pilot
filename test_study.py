import unittest
from study.reader import base, graph, links, json, worker, cloud, queue
from field.walk import walk


class StudyTest(unittest.TestCase):
    def test_recordings(self):
        plan = json.loads((base/'plan.json').read_text())
        grades = json.loads((base/'grades.json').read_text())
        for sid, arm in plan['sessions'].items():
            g = {**graph, '/llms.txt': links(arm)}
            rows = [json.loads(line) for line in (base/'logs'/f'{sid}.jsonl').read_text().splitlines()]
            self.assertLessEqual(len(rows), plan['budget'])
            allowed = {'/llms.txt'}
            seen = set()
            for row in rows:
                path = row['path']
                self.assertIn(path, allowed)
                if path in g:
                    self.assertEqual(row['bytes'],len('\n'.join(sorted(g[path])).encode()))
                    allowed.update(g[path])
                if not row['miss']:
                    seen.add(path)
            for passed, sources in zip(grades[sid], [{worker},{cloud,'/serverless-workers/cloud-run.md'},{queue}]):
                if passed:
                    self.assertTrue(seen & sources)

    def test_route_regression(self):
        def destination(arm, query):
            return walk({**graph,'/llms.txt':links(arm)},'/llms.txt',query)[-1]
        question = 'Can my Python worker run on Cloud Run?'
        self.assertEqual(destination('base',question),'/serverless-workers/cloud-run.md')
        self.assertEqual(destination('shortcut',question),worker)
        self.assertEqual(destination('paired',question),worker)
        self.assertEqual(destination('paired','Python Cloud Run'),cloud)
