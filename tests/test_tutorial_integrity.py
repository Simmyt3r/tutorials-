"""Offline fixtures for the structural auditor. No provider APIs or private files."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_tutorial_integrity import audit_repository, extract_links


class AuditorTests(unittest.TestCase):
    def make_repo(self, root: Path):
        (root / "tutorials").mkdir()
        (root / "README.md").write_text("# Overview\n", encoding="utf-8")
        (root / "tutorial graph.md").write_text("# Route\n", encoding="utf-8")
        (root / "TODO.md").write_text("- [x] **ICT-T01** — A basic guide\n", encoding="utf-8")
        (root / "tutorials" / "ICT-T01.md").write_text(
            "# ICT-T01: Basics\n\n"
            "~~~mermaid\nflowchart LR\n A[Start]-->B[End]\n~~~\n"
            "## Answer\nAnswer is available.\n## Assessment\nRubric: 30 marks.\n"
            "[Graph](../tutorial%20graph.md)\n", encoding="utf-8"
        )

    def test_clean_minimal_repo(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_repo(root)
            result = audit_repository(root)
            self.assertEqual(result["errors"], 0)
            self.assertEqual(result["lesson_count"], 1)

    def test_missing_local_link(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_repo(root)
            f = root / "tutorials" / "ICT-T01.md"
            f.write_text(f.read_text(encoding="utf-8") + "[Missing](not-there.md)\n", encoding="utf-8")
            kinds = [x["kind"] for x in audit_repository(root)["issues"]]
            self.assertIn("broken-local-link", kinds)

    def test_missing_module_in_todo(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_repo(root)
            (root / "TODO.md").write_text(
                "- [x] **ICT-T01** — exists\n- [ ] **ICT-T02** — missing\n",
                encoding="utf-8",
            )
            result = audit_repository(root)
            self.assertEqual(result["missing_lesson_count"], 1)

    def test_inline_code_links_are_examples(self):
        tick = chr(96)
        source = "Example " + tick + "[Fake](missing.md)" + tick + " and [Real](exists.md)\\n"
        self.assertEqual(list(extract_links(source)), [(1, "exists.md")])

    def test_decimal_micro_module_id_is_indexed(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.make_repo(root)
            (root / "tutorials" / "ICT-T01.1.md").write_text(
                "# ICT-T01.1: First micro lesson\\n"
                "~~~mermaid\\nflowchart LR\\n A[Start]-->B[End]\\n~~~\\n"
                "## Answer\\nAnswer yes.\\n## Assessment\\nRubric 30.\\n",
                encoding="utf-8",
            )
            tracker = root / "TODO.md"
            tracker.write_text(
                tracker.read_text(encoding="utf-8") + "- [x] **ICT-T01.1** — micro lesson\\n",
                encoding="utf-8",
            )
            result = audit_repository(root)
            self.assertEqual(result["checklist_module_count"], 2)
            self.assertFalse(any(i["kind"] == "unlisted-module" and "ICT-T01.1" in i["path"]
                                 for i in result["issues"]))

    def test_code_fences_do_not_produce_links(self):
        source = "~~~md\n[Fake](absent.md)\n~~~\n[Real](present.md)\n"
        self.assertEqual(list(extract_links(source)), [(4, "present.md")])


if __name__ == "__main__":
    unittest.main()
