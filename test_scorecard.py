import io
import unittest
from scorecard import score


def evaluate(rows):
    return score(io.StringIO("id,forecast,observed\n" + rows))


class ScorecardTest(unittest.TestCase):
    def test_example(self):
        with open("example.csv", encoding="utf8") as stream:
            result = score(stream)
        self.assertEqual(result["matches"], 3)
        self.assertEqual(result["accuracy"], .5)
        self.assertEqual(result["variant_precision"], .5)
        self.assertEqual(result["variant_recall"], 1 / 3)
        self.assertEqual(result["missed_variant_wins"], 2)
        self.assertEqual(result["forecast_by_observed"]["variant"]["inconclusive"], 1)

    def test_undefined(self):
        result = evaluate("a,original,original")
        self.assertIsNone(result["variant_precision"])
        self.assertIsNone(result["variant_recall"])

    def test_bad_input(self):
        for rows in ("", "a,original", "a,x,y", "a,original,variant\na,variant,variant",
                     ",variant,original", "a,variant,original,x"):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                evaluate(rows)
