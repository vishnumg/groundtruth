from pathlib import Path
import unittest

from checker import check


EXAMPLES = Path(__file__).with_name("examples")


class CheckerTest(unittest.TestCase):
    def test_examples_with_minicheck(self):
        cases = {
            "supported": ("policy.txt", [
                ("supported", "Returns for unopened products"),
                ("supported", "Standard shipping"),
                ("supported", "Product warranty"),
            ]),
            "unsupported": ("membership-policy.txt", [
                ("unsupported", "Class credits"),
                ("unsupported", "Class pass expiration"),
                ("unsupported", "Scheduled workshops"),
            ]),
            "mixed": ("policy.txt", [
                ("supported", "Returns for unopened products"),
                ("unsupported", "Refund destinations"),
                ("supported", "Items damaged on arrival"),
                ("unsupported", "Purchased gift cards"),
                ("supported", "Return labels"),
            ]),
        }
        for name, (policy_file, expected) in cases.items():
            with self.subTest(example=name):
                policy = (EXAMPLES / policy_file).read_text(encoding="utf-8").strip()
                answer = (EXAMPLES / f"{name}.txt").read_text(encoding="utf-8").strip()
                passages = {part.splitlines()[0]: part for part in policy.split("\n\n")}
                results = check(policy, answer)
                self.assertEqual(
                    [(result.verdict, result.passage) for result in results],
                    [(verdict, passages[heading]) for verdict, heading in expected],
                )
                self.assertEqual(" ".join(result.sentence for result in results), answer)

    def test_overlong_passage_is_unverified(self):
        sentence = "Standard shipping is free for members."
        result, = check((sentence + " ") * 120, sentence)
        self.assertEqual(result.verdict, "unsupported")
        self.assertIsNone(result.passage)
        self.assertEqual(result.reason, "Passage and claim exceed 512 tokens.")
