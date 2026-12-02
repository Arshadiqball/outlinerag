import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import outlinerag

OUTLINE = [
    {"title": "Intro", "text": "welcome"},
    {"title": "Ports", "text": "the port is 443"},
    {"title": "Later", "text": "more"},
]

class OutlineRagTests(unittest.TestCase):
    def test_finds_inside_budget(self):
        result = outlinerag.walk(OUTLINE, 3, "443")
        self.assertEqual(result["status"], "found")
        self.assertEqual(result["node"], "Ports")
        self.assertEqual(result["trace"], ["Intro", "Ports"])

    def test_budget_stops_before_later_sections(self):
        result = outlinerag.walk(OUTLINE, 1, "443")
        self.assertEqual(result["status"], "budget exhausted")
        self.assertEqual(result["trace"], ["Intro"])

    def test_missing_target(self):
        result = outlinerag.walk(OUTLINE, 5, "absent")
        self.assertEqual(result["status"], "not found")
        self.assertEqual(len(result["trace"]), 3)

    def test_negative_budget_rejected(self):
        with self.assertRaises(ValueError):
            outlinerag.walk(OUTLINE, -1, "welcome")

if __name__ == "__main__":
    unittest.main()
