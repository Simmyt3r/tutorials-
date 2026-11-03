"""Regression tests for Level 1 practice links and gate references."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_ict_assessment_references import audit


class ICTAssessmentReferenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()
        (self.root / "tutorials").mkdir()
        (self.root / "docs" / "ICT_INDEPENDENT_TRANSFER_I01_I04.md").write_text("# First pack\n", encoding="utf-8")
        (self.root / "docs" / "ICT_INDEPENDENT_TRANSFER_I05_I11.md").write_text("# Second pack\n", encoding="utf-8")
        refs = "[First](../docs/ICT_INDEPENDENT_TRANSFER_I01_I04.md) [Second](../docs/ICT_INDEPENDENT_TRANSFER_I05_I11.md)"
        (self.root / "tutorials" / "IG.md").write_text(refs + "\n" + " ".join(f"I{i:02d}" for i in range(1, 12)), encoding="utf-8")
        (self.root / "docs" / "LEARNING_GUIDE.md").write_text(
            "[First](ICT_INDEPENDENT_TRANSFER_I01_I04.md) [Second](ICT_INDEPENDENT_TRANSFER_I05_I11.md)", encoding="utf-8"
        )

    def test_valid_references(self):
        self.assertEqual(audit(self.root), [])

    def test_missing_document(self):
        (self.root / "docs" / "ICT_INDEPENDENT_TRANSFER_I05_I11.md").unlink()
        self.assertIn("missing-required-document", [x["kind"] for x in audit(self.root)])

    def test_missing_gate_reference(self):
        (self.root / "tutorials" / "IG.md").write_text(" ".join(f"I{i:02d}" for i in range(1, 12)), encoding="utf-8")
        self.assertIn("missing-practice-reference", [x["kind"] for x in audit(self.root)])

    def test_broken_link(self):
        with (self.root / "docs" / "LEARNING_GUIDE.md").open("a", encoding="utf-8") as f:
            f.write("\n[Broken](not-here.md)\n")
        self.assertIn("broken-local-link", [x["kind"] for x in audit(self.root)])

    def test_missing_module(self):
        gate = self.root / "tutorials" / "IG.md"
        gate.write_text(gate.read_text(encoding="utf-8").replace("I11", ""), encoding="utf-8")
        self.assertIn("missing-gate-module", [x["kind"] for x in audit(self.root)])


if __name__ == "__main__":
    unittest.main()
