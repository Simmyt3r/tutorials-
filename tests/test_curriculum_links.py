"""Tests for repository-wide local Markdown link checks."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_curriculum_links import audit


class CurriculumLinksTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name in ("tutorials", "docs", "Sacred"):
            (self.root / name).mkdir()
        (self.root / "README.md").write_text("[Guide](docs/guide.md)\n", encoding="utf-8")
        (self.root / "docs" / "guide.md").write_text("[Lesson](../tutorials/A.md)\n", encoding="utf-8")
        (self.root / "tutorials" / "A.md").write_text("# A\n", encoding="utf-8")

    def test_valid_links_across_directories(self):
        result = audit(self.root)
        self.assertEqual(result["issue_count"], 0)
        self.assertEqual(result["files_scanned"], 3)

    def test_broken_link_in_docs(self):
        (self.root / "docs" / "guide.md").write_text("[Missing](../tutorials/no.md)\n", encoding="utf-8")
        self.assertEqual(audit(self.root)["issues"][0]["kind"], "broken-local-link")

    def test_nested_sacred_content(self):
        nested = self.root / "Sacred" / "labs"
        nested.mkdir()
        (nested / "guide.md").write_text("[Missing](missing.md)\n", encoding="utf-8")
        self.assertTrue(any(x["path"] == "Sacred/labs/guide.md" for x in audit(self.root)["issues"]))

    def test_external_links_and_fenced_examples_ignored(self):
        (self.root / "docs" / "guide.md").write_text(
            "[External](https://example.org/missing)\n~~~md\n[Example](absent.md)\n~~~\n", encoding="utf-8"
        )
        self.assertEqual(audit(self.root)["issue_count"], 0)

    def test_escape_outside_repo_rejected(self):
        (self.root / "docs" / "guide.md").write_text("[Outside](../../secret.md)\n", encoding="utf-8")
        self.assertEqual(audit(self.root)["issues"][0]["kind"], "link-outside-repo")

    def test_missing_root_index_is_not_counted_as_link(self):
        (self.root / "README.md").unlink()
        self.assertEqual(audit(self.root)["issue_count"], 0)


if __name__ == "__main__":
    unittest.main()
