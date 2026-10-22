"""Regression tests for editorial prerequisite and worked-answer headings."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from review_editorial_flags import inspect


class EditorialFlagTests(unittest.TestCase):
    def make_repo(self, files):
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        (root / "tutorials").mkdir()
        for name, body in files.items():
            (root / "tutorials" / (name + ".md")).write_text(body, encoding="utf-8")
        self.addCleanup(tmp.cleanup)
        return root

    def test_required_prior_lessons_label_is_recognized(self):
        root = self.make_repo({
            "AIR-T01": "# AIR-T01: Tool lesson\n**Required prior lessons:** [AIR03](AIR03.md)\n## Worked answer\nExample\n## Assessment rubric\nScore",
            "AIR03": "# AIR03: Research methods\n**Prerequisites:** None\n## Worked answer\nExample\n## Assessment rubric\nScore",
        })
        result = inspect(root)
        self.assertNotIn("prerequisite-field-needs-review", [x["kind"] for x in result["flags"] if x["id"] == "AIR-T01"])

    def test_prerequisite_lessons_authored_label_is_recognized(self):
        root = self.make_repo({
            "WEB-T04": "# WEB-T04: GitHub practice\n**Prerequisite lessons (authored):** [WEB-T03](WEB-T03.md)\n## Worked answer\nExample\n## Assessment rubric\nScore",
            "WEB-T03": "# WEB-T03: Git basics\n**Prerequisites:** None\n## Worked answer\nExample\n## Assessment rubric\nScore",
        })
        result = inspect(root)
        self.assertNotIn("prerequisite-field-needs-review", [x["kind"] for x in result["flags"] if x["id"] == "WEB-T04"])

    def test_missing_worked_answer_heading_is_reported(self):
        root = self.make_repo({
            "Z01": "# Z01: Technology\n**Prerequisites:** None\n## Assessment rubric\nScore",
        })
        result = inspect(root)
        self.assertIn("no-explicit-model-answer-heading", [x["kind"] for x in result["flags"] if x["id"] == "Z01"])

    def test_sacred_lessons_are_included_in_editorial_scan(self):
        root = self.make_repo({
            "Z01": "# Z01: Start\n**Prerequisites:** None\n### Worked answer\nExample\n## Assessment rubric\nScore",
        })
        (root / "Sacred").mkdir()
        (root / "Sacred" / "SAC01.md").write_text(
            "# SAC01: Mini hosting lab\n**Prerequisites:** README.md\n## Worked answer\nExample\n## Assessment rubric\nScore",
            encoding="utf-8",
        )
        result = inspect(root)
        self.assertEqual(result["main_tutorial_count"], 1)
        self.assertEqual(result["sacred_lesson_count"], 1)
        self.assertEqual(result["lesson_count"], 2)
        self.assertEqual(result["flag_count"], 0)

    def test_worked_answer_heading_closes_answer_flag(self):
        root = self.make_repo({
            "Z01": "# Z01: Technology\n**Prerequisites:** None\n### Worked answer: sample\n## Assessment rubric\nScore",
        })
        result = inspect(root)
        self.assertNotIn("no-explicit-model-answer-heading", [x["kind"] for x in result["flags"] if x["id"] == "Z01"])


if __name__ == "__main__":
    unittest.main()
