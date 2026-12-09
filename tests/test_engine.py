import unittest
from engine import review

class TestAnalysis(unittest.TestCase):
    def test_sample_has_results(self):
        import json
        from pathlib import Path
        data=json.loads((Path(__file__).parents[1]/'sample.json').read_text(encoding='utf-8'))
        columns, rows=review(data)
        self.assertTrue(columns)
        self.assertTrue(rows)

    def test_invalid_input_is_rejected(self):
        with self.assertRaises(ValueError):
            review([{}])

    def test_rule_results_and_boundaries(self):
        import json
        from pathlib import Path
        columns, rows=review(json.loads((Path(__file__).parents[1]/'sample.json').read_text(encoding='utf-8')))
        statuses={row[0]:row[2] for row in rows}
        self.assertEqual(statuses['X-Content-Type-Options'], 'Pass')
        self.assertEqual(statuses['Strict-Transport-Security'], 'Pass')
        self.assertEqual(statuses['Cookie: preferences'], 'Review')
        with self.assertRaises(ValueError): review({'X-Test': 1})

if __name__ == '__main__':
    unittest.main()
