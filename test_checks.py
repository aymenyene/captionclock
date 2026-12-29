import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from captionclock import check


class Tests(unittest.TestCase):

    def test_overlap(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('1\n00:00:00,000 --> 00:00:02,000\nHi\n\n2\n00:00:01,500 --> 00:00:03,000\nHello', encoding="utf8")
            self.assertEqual(len(list(check(path))), 1)

    def test_valid(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('1\n00:00:01,000 --> 00:00:02,000\nHello', encoding="utf8")
            self.assertEqual(len(list(check(path))), 0)

    def test_invalid(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('1\nbad', encoding="utf8")
            self.assertEqual(len(list(check(path))), 1)

    def test_reversed(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('1\n00:00:02,000 --> 00:00:01,000', encoding="utf8")
            self.assertEqual(len(list(check(path))), 2)

    def test_touching_cues(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_text('1\n00:00:00,000 --> 00:00:02,000\nHi\n\n2\n00:00:02,000 --> 00:00:03,000\nHello', encoding="utf8")
            findings = list(check(path))
            self.assertEqual(len(findings), 0)
