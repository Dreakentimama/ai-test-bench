import unittest
from bench import leaderboard, run, score

class BenchTest(unittest.TestCase):
    def test_checks(self):
        self.assertTrue(score({"check": "exact", "value": "42"}, " 42 "))
        self.assertFalse(score({"check": "exact", "value": "42"}, "It is 42"))
        self.assertFalse(score({"check": "not_contains", "value": "$"}, None))

    def test_leaderboard_order(self):
        cases = [{"id": "a", "check": "contains", "value": "yes"}]
        results = run(cases, {"bad": {"a": "no"}, "good": {"a": "yes"}})
        self.assertEqual(leaderboard(results)[0], ("good", 1, 1))
