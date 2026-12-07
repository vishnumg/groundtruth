from pathlib import Path
import unittest

from checker import check


EXAMPLES = Path(__file__).with_name("examples")


class CheckerTest(unittest.TestCase):
    def test_examples_with_minicheck(self):
        policy = (EXAMPLES / "policy.txt").read_text(encoding="utf-8").strip()
        return_rule, refund_rule = policy.split("\n\n")
        cases = {
            "supported": [("supported", return_rule)],
            "unsupported": [("unsupported", refund_rule)],
            "mixed": [("supported", return_rule), ("unsupported", refund_rule)],
        }
        for name, expected in cases.items():
            with self.subTest(example=name):
                answer = (EXAMPLES / f"{name}.txt").read_text(encoding="utf-8").strip()
                results = check(policy, answer)
                self.assertEqual([(result.verdict, result.passage) for result in results], expected)
                self.assertEqual(" ".join(result.sentence for result in results), answer)
