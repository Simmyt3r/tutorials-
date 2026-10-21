"""Run stdlib regression tests for dependency manifest generation."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_curriculum_manifest import collect


class ManifestTests(unittest.TestCase):
    def setup_repo(self, root):
        (root / "tutorials").mkdir()
        def write(id, prereq=""):
            (root / "tutorials" / (id + ".md")).write_text(
                f"# {id}: Test module\n\n**Prerequisites:** {prereq}\n\n"
                "## Worked answer\nTest\n## Rubric\n30 marks\n", encoding="utf-8")
        return write

    def test_valid_dependencies(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write = self.setup_repo(root)
            write("TUT01")
            write("TUT02", "[TUT01](TUT01.md)")
            result = collect(root)
            self.assertEqual(result["lesson_count"], 2)
            self.assertEqual(result["errors"], [])
            self.assertEqual(result["modules"][1]["prerequisite_ids_declared"], ["TUT01"])

    def test_missing_prerequisite(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write = self.setup_repo(root)
            write("TUT01", "[TUT99](TUT99.md)")
            self.assertIn("missing-declared-prerequisite", [e["kind"] for e in collect(root)["errors"]])

    def test_direct_cycle(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write = self.setup_repo(root)
            write("TUT01", "[TUT02](TUT02.md)")
            write("TUT02", "[TUT01](TUT01.md)")
            self.assertIn("prerequisite-cycle", [e["kind"] for e in collect(root)["errors"]])

    def test_case_fold_collision(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write = self.setup_repo(root)
            write("TUT01")
            write("tut01")
            self.assertIn("duplicate-module-id-case-insensitive", [e["kind"] for e in collect(root)["errors"]])

    def test_self_dependency(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write = self.setup_repo(root)
            write("TUT01", "[TUT01](TUT01.md)")
            self.assertIn("self-prerequisite", [e["kind"] for e in collect(root)["errors"]])


if __name__ == "__main__":
    unittest.main()
