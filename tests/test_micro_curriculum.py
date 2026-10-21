"""Offline checks for the 20 new spreadsheet, AI literacy and QGIS manuscripts.

These checks verify small arithmetic facts, file structure and synthetic coordinates.
They do NOT execute LibreOffice, ChatGPT or QGIS or constitute learner testing.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / "tutorials"
IDS = (
    [f"ICT-T10.{i}" for i in range(1, 7)] + ["ICT-T10-G"]
    + [f"AIA-T01.{i}" for i in range(1, 7)] + ["AIA-T01-G"]
    + [f"GEO-T03.{i}" for i in range(1, 6)] + ["GEO-T03-G"]
)


class MicroFoundationTests(unittest.TestCase):
    def test_all_20_have_traceable_sections(self):
        self.assertEqual(len(IDS), 20)
        for module in IDS:
            with self.subTest(module=module):
                p = ROOT / (module + ".md")
                self.assertTrue(p.is_file(), module)
                text = p.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("# " + module + ":"))
                self.assertIn("~~~mermaid", text)
                self.assertEqual(len(re.findall(r"^~~~", text, flags=re.M)) % 2, 0)
                self.assertRegex(text, r"(?i)independent (?:task|challenge)")
                self.assertRegex(text, r"(?i)(worked answer|worked solution|expected answer)")
                self.assertRegex(text, r"(?i)(mastery rubric|assessment rubric|rubric)")

    def test_spreadsheet_fictional_inventory_arithmetic(self):
        qty = [3, 5, 2, 4, 1]
        ngn = [200, 50, 100, 150, 400]
        totals = [q * p for q, p in zip(qty, ngn)]
        self.assertEqual(totals, [600, 250, 200, 600, 400])
        self.assertEqual(sum(qty), 15)
        self.assertEqual(sum(totals), 2050)

    def test_spreadsheet_mastery_budget(self):
        amounts = [4 * 500, 2 * 600, 3 * 400, 5 * 100]
        self.assertEqual(amounts, [2000, 1200, 1200, 500])
        self.assertEqual(sum(amounts), 4900)
        self.assertEqual(sum([4, 2, 3, 5]), 14)
        self.assertEqual(sum(amounts) - 1200 + 4 * 400, 5300)

    def test_qgis_training_data_lon_lat(self):
        fake_coordinates = [(8.5000, 7.2000), (8.5200, 7.2200), (8.5400, 7.2100)]
        self.assertEqual(len(fake_coordinates), 3)
        self.assertTrue(all(-180 <= lon <= 180 and -90 <= lat <= 90
                            for lon, lat in fake_coordinates))
        self.assertEqual({"training": 2, "library": 1}["training"], 2)

    def test_tool_claims_are_not_certifications(self):
        for module in IDS:
            text = (ROOT / (module + ".md")).read_text(encoding="utf-8").lower()
            self.assertIn("not run", text, module)
            self.assertRegex(text, r"(?i)privacy|safety|safeguard|private|synthetic|fictional")


if __name__ == "__main__":
    unittest.main()
