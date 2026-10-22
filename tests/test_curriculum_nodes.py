"""Regression tests for curriculum graph/file coverage and stale pointers."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_curriculum_nodes import audit


class CurriculumNodeAuditTests(unittest.TestCase):
    def make_repo(self, graph, lesson_files):
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        (root / "tutorials").mkdir()
        (root / "tutorial graph.md").write_text(graph, encoding="utf-8")
        for name, body in lesson_files.items():
            (root / "tutorials" / (name + ".md")).write_text(body, encoding="utf-8")
        self.addCleanup(tmp.cleanup)
        return root

    def test_existing_graph_modules_are_resolved(self):
        root = self.make_repo(
            "**Z01** -> **Z02**",
            {"Z01": "# Z01: Start\n**Next:** [Z02](Z02.md)", "Z02": "# Z02: Next"},
        )
        result = audit(root)
        self.assertEqual(result["missing_count"], 0)
        self.assertEqual(result["stale_reference_count"], 0)

    def test_missing_graph_module_is_reported(self):
        root = self.make_repo("**F01** is the next node.", {"Z01": "# Z01: Start"})
        result = audit(root)
        self.assertEqual(result["missing_count"], 1)
        self.assertEqual(result["missing_graph_modules"][0]["id"], "F01")

    def test_existing_module_called_unwritten_is_reported(self):
        root = self.make_repo(
            "**Z01** -> **Z02**",
            {
                "Z01": "# Z01: Start\n**Next:** Z02 (planned, not yet authored)",
                "Z02": "# Z02: Next",
            },
        )
        result = audit(root)
        self.assertEqual(result["stale_reference_count"], 1)
        self.assertEqual(
            result["stale_existing_module_references"][0]["existing_module_ids"],
            ["Z02"],
        )

    def test_linked_module_called_planned_is_reported(self):
        root = self.make_repo(
            "**AIA-T07**",
            {
                "AIA-T06": "# AIA-T06: Earlier lesson\n**Next:** [AIA-T07](AIA-T07.md) (planned)",
                "AIA-T07": "# AIA-T07: Next lesson",
            },
        )
        result = audit(root)
        self.assertEqual(result["stale_reference_count"], 1)

    def test_normal_planning_language_is_not_a_stale_pointer(self):
        root = self.make_repo(
            "**Z01** -> **Z02**",
            {
                "Z01": "# Z01: Start\nA planned task helps practise [Z02](Z02.md).",
                "Z02": "# Z02: Next",
            },
        )
        result = audit(root)
        self.assertEqual(result["stale_reference_count"], 0)


if __name__ == "__main__":
    unittest.main()
