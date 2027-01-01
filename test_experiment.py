import unittest
import experiment as e


class DeveloperStudy(unittest.TestCase):
    def test_paired_results(self):
        for edits, expected in [({}, [2, 5, 4]), (e.DATA['headings'], [2, 8, 7])]:
            rows = [e.grade(e.retrieve(q, edits), key)
                    for _, q, key in e.DATA['questions']]
            self.assertEqual([sum(x[0] for x in rows[:3]),
                              sum(x[1] for x in rows), sum(x[2] for x in rows)], expected)

    def test_citation_independent_of_relevance(self):
        card = e.retrieve('Which platform supports retries?', {})
        self.assertEqual(e.grade(card, None), (True, True, False))
        self.assertEqual(e.grade(card[:3] + ['cli'], 'resume'), (True, False, True))
        self.assertEqual(e.grade(None, None), (False, False, True))

    def test_attribution_and_order(self):
        events = [('a', 'visit', 'https://chatgpt.com/'), ('a', 'complete'),
                  ('a', 'evaluate'), ('a', 'evaluate'), ('a', 'intent'),
                  ('b', 'visit', 'https://chatgpt.com.example.org')]
        self.assertEqual(e.funnel(events), [1, 1, 1, 0])
        self.assertEqual(e.funnel([]), [0]*4)

    def test_snapshot(self):
        self.assertEqual(e.chart(), (e.ROOT / "stages.svg").read_text())
        self.assertEqual(e.report(), (e.ROOT / 'report.md').read_text())
        self.assertIn('**3** visit → **2** evaluate → **2** intent → **1** complete', e.report())
