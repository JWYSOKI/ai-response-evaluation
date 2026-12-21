import csv
import unittest
from pathlib import Path
from evaluate import summarize

with Path(__file__).with_name("cases.csv").open(encoding="utf-8", newline="") as f:
    cases = list(csv.DictReader(f))

class ReportTests(unittest.TestCase):
    def test_report_matches_readme(self):
        self.assertEqual(len(cases), 25)
        self.assertIn(summarize(cases), Path(__file__).with_name("README.md").read_text())

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            summarize(cases + cases[:1])

    def test_invalid_fields(self):
        for change in ({"reason": " "}, {"verdict": "Maybe"}):
            with self.assertRaises(ValueError):
                summarize([dict(cases[0], **change)])

    def test_leading_zero_loss(self):
        row = next(r for r in cases if r["id"] == "22")
        with self.assertRaises(ValueError):
            summarize([dict(row, candidate="42")])

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([])
