# Micro-lesson structural and arithmetic QA

**Batch:** 21 October 2026. **Files:** 20 from ICT-T10, AIA-T01 and GEO-T03.

## Reproducible automated checks

Use Python 3.11 or another currently supported Python 3 release, from the repository root:

~~~sh
python -m unittest discover -s tests -p "test_*.py" -v
python scripts/check_tutorial_integrity.py --strict --output reports/tutorial-integrity.json
python scripts/build_curriculum_manifest.py --output reports/curriculum-manifest.json
python scripts/review_editorial_flags.py --output reports/editorial-flags.json
~~~

These files are included in the [GitHub Actions workflow](../.github/workflows/tutorial-integrity.yml). A committed workflow file is not confirmation of a successful run. The current run's log and artifact must be inspected on GitHub before reporting an automated PASS.

## Authored example checks and expected values

| Strand | Check | Expected (mathematical/source truth) | Runtime evidence |
| --- | --- | --- | --- |
| Spreadsheet | 5 fictional quantities total | 15 | Calc/Excel NOT RUN |
| Spreadsheet | Sum five inventory line costs | ₦2050 | Calc/Excel NOT RUN |
| Spreadsheet | Fresh gate budget (4×500, 2×600, 3×400, 5×100) | ₦4900 and 14 units | Calc/Excel NOT RUN |
| Spreadsheet | Change Internet 3→4 units | ₦5300 and 15 units | Calc/Excel NOT RUN |
| AI assistant | Clear prompting, refusal of real NIN/password | Safe prompt checklist | Live app NOT RUN |
| AI assistant | Independent checking of model statements | Source-based correction required | Live app NOT RUN |
| QGIS | Original invented point CSV | 3 records, 2 training/1 library, EPSG:4326 | QGIS NOT RUN |
| QGIS | Independent gate four invented points | 4 records, types 2/1/1 | QGIS NOT RUN |
| QGIS | Edited gate row R clinic→library | types 2 training/2 library | QGIS NOT RUN |
| Markdown | Files, headings, text diagrams, sections, links | Machine-checkable | Tool-run status depends on CI |

The spreadsheet figures are synthetic arithmetic; the QGIS coordinate values are plausible numeric coordinates but **not observed locations**. No genuine student or AI assistant response was collected.

## Actual software and novice test gate

For each of the three strands, a consenting novice must demonstrate one independent changed-data exercise on an actual permitted device and tool version. Record start condition, exact task, result, hints, accessibility problems, corrected lesson version and repeated attempt in [assessment evidence template](ASSESSMENT_EVIDENCE_TEMPLATE.md).

Only after those records exist should a reviewer approve tool competency. Source structure and example arithmetic are necessary, never sufficient.
