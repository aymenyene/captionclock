import json
import subprocess
import sys
import unittest
from pathlib import Path


class CommandLineTests(unittest.TestCase):
    def invoke(self, filename):
        return subprocess.run(
            [sys.executable, "captionclock.py", filename, "--json"],
            cwd=Path(__file__).parent, capture_output=True, text=True
        )

    def test_clean(self):
        result = self.invoke("clean.txt")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), [])

    def test_findings(self):
        result = self.invoke("example.txt")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout), ['Cue 2 - overlap or out of order'])

    def test_missing_input(self):
        result = self.invoke("missing-file-for-test.txt")
        self.assertEqual(result.returncode, 2)
        self.assertTrue(result.stderr)
