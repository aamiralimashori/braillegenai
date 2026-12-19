import tempfile
import unittest
from pathlib import Path

from feedback_check import audit, choose, classify, read_cases


class TestFeedback(unittest.TestCase):
    def test_decision_is_independent_of_reference(self):
        read = choose("CAR", "CAR")
        self.assertEqual(classify("CAT", "CAT", read), "false rejection")
        self.assertEqual(classify("CAT", "CAR", read), "correct rejection")

    def test_unclear_frames_and_disagreement(self):
        for a, b in [("CAT", None), ("", "CAT"), ("CAT", "CAR"), ("", "")]:
            self.assertIsNone(choose(a, b))

    def test_coverage_and_wrong_feedback(self):
        first, paired = audit(read_cases())
        for counts, expected in [(first, (8, 3, 1, 2)), (paired, (8, 1, 0, 5))]:
            self.assertEqual((sum(counts.values()), counts["false rejection"],
                              counts["false acceptance"], counts["rescan"]), expected)

    def test_mathematical_symbols_are_literal(self):
        self.assertEqual(classify("2+1", "2+1", "3"), "false rejection")

    def test_invalid_cases(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "data.csv"
            for row in ["CAT,,CAT,CAT", "CAT,CAT", ",CAT,CAT,CAT"]:
                file.write_text("target,blocks,first,second\n" + row, encoding="utf-8")
                with self.assertRaises(ValueError):
                    list(read_cases(file))


if __name__ == "__main__":
    unittest.main()
