# GEO-T03.5: Export a QGIS Print Layout to PDF and Verify the Result

**Module ID:** GEO-T03.5  
**Track:** GIS/QGIS Desktop · Beginner micro lesson  
**Prerequisites:** [GEO-T03](GEO-T03.md), [GEO03](GEO03.md)  
**Outcome:** Complete a small QGIS task using invented location data, explain the result, and verify it.  
**Time:** 60–100 minutes  
**Status:** Authored Markdown; live QGIS run and independent novice validation pending.  
**Safety:** Coordinates and facilities are fictional. No actual field-survey or personal location evidence.

## 1. Starting point

This micro lesson breaks the larger QGIS tutorial into a task a complete beginner can learn, repeat and test. QGIS requires a supported desktop PC; a printed demonstration is a theory fallback, not proof of tool fluency.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Saved layout]-->B[Page settings]
 B-->C[Check map and legend]
 C-->D[Export PDF]
 D-->E[Open in independent viewer]
~~~

**Text alternative:** Begin with authorized synthetic data and a saved project, perform this step, inspect feature count/coordinates/output and preserve source and uncertainty.

## 3. Glossary

**PDF** presents a page; **print layout** holds map and labels; **map extent** sets geographic area visible; **DPI** affects raster export resolution; **source attribution** explains where data came from.

## 4. Exact guided procedure

1. Open the saved print layout from GEO-T03.3/4. Verify all three invented points and accurate symbols, legend and caption.

2. Choose readable A4 landscape or portrait page and inspect that nothing is cropped. Compare map canvas with Layout map frame extent.

3. Use Layout → Export as PDF (or toolbar) and save fake_points_map.pdf into the practice folder. Do not rename .qgz as .pdf.

4. Open the new PDF in a DIFFERENT reader. Count pages and inspect all point names, legend, scale if present, and disclaimer.

5. Check text for invented-data/source statement and EPSG:4326; never claim surveyed accuracy.

6. When needed change layout, save project and re-export a NEW PDF version, then reopen it rather than trusting the previous PDF.

7. Deliver editable project, input CSV/GPKG, actual PDF if created and quality checklist with expected, observed and status.

## 5. Guided variation

PDF cropped legend: resize page/frame and re-export; verify actual corrected PDF.

## 6. Different-data independent task

Export your own four-point synthetic practice map as PDF with six quality checks and source file manifest.

**Evidence:** Own files (if created), actual QGIS/OS version, source CRS, saved/reopened status, accessible labels and PASS/FAIL/NOT RUN for unexecuted actions.

## 7. Expected answer and verification

An actually opened PDF with all labels and categories is evidence of a successful export. A filename alone is not.

## 8. Troubleshooting

PDF missing/blank: inspect print extent and target folder. Old PDF: export again. Blurry text: inspect resolution/vector settings.

## 9. Five checks with answers

1. X in EPSG:4326 is **longitude**. 2. Y is **latitude**. 3. A .qgz is a **project**, not PDF. 4. Invented coordinates are **not** surveyed. 5. Real software mastery requires **observed operation**.

## 10. Mastery rubric

| Criterion | Points |
| --- | ---: |
| Correct terms/CRS and input | 5 |
| Guided real task or simulation labelled correctly | 5 |
| Independent changed-data task | 5 |
| Output, reopening and feature checks | 5 |
| Error recovery | 5 |
| Readable map, accuracy disclaimer and evidence | 5 |
| **Total** | **30** |

**Threshold:** 24/30 plus actual independent tool evidence to claim practical QGIS mastery.

## 11. Accessible, offline and low-resource route

Provide printed attributes, a text-described screen and diagram and a labelled map layout exercise without colour-only meaning. Schedule real desktop operation separately. No field trip, paid imagery or third-party identity collection.

## 12. Follow-on lesson and official reference

**Next:** [GEO-T03-G](GEO-T03-G.md)  
**Parent:** [GEO-T03](GEO-T03.md)  
**QGIS manual:** https://documentation.qgis.org/3.44/en/docs/user_manual/  
**QGIS layout:** https://doc.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html  
**Curriculum graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editor note:** These are authored steps, not proof of actual installation, QGIS GUI compatibility or classroom completion.