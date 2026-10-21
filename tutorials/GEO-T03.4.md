# GEO-T03.4: Save a QGIS Project and Restore Missing Source Layers

**Module ID:** GEO-T03.4  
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
 A[.qgz project]-->B[Keep CSV/GPKG beside it]
 B-->C[Use relative paths]
 C-->D[Copy folder]
 D-->E[Reopen copied project]
~~~

**Text alternative:** Begin with authorized synthetic data and a saved project, perform this step, inspect feature count/coordinates/output and preserve source and uncertainty.

## 3. Glossary

**Project file .qgz** stores display/layout and data references; **CSV** is input data; **GeoPackage .gpkg** packages GIS features; **relative path** is relative to project location; **broken source** is a missing dataset.

## 4. Exact guided procedure

1. Inspect your saved practice_map.qgz and fake_points.csv. Make a backup folder before moving any source.

2. Save the project after ensuring three features remain visible; inspect relative path preferences in Project Properties where current QGIS supports them.

3. Optional: right-click CSV layer → Export → Save Features As → GeoPackage; save practice_sites.gpkg in the same directory, load it and verify feature count.

4. Copy the ENTIRE practice folder into a new owned directory QGIS_Practice_Copy. Never cut/delete the only input file.

5. Open copied .qgz, inspect whether layer opens without missing-source prompt and retains labels, symbols and three rows.

6. If broken, reconnect to the copied CSV/GeoPackage using QGIS source repair dialog, then save and retest.

7. Produce README listing project, data, CRS, invented nature, and observed/NOT RUN portability checks.

## 5. Guided variation

Teacher sends only .qgz; explain why CSV data may be missing and what files must accompany project.

## 6. Different-data independent task

Move a four-point fictional map folder and demonstrate or paper-plan a clean reopening with identical feature count.

**Evidence:** Own files (if created), actual QGIS/OS version, source CRS, saved/reopened status, accessible labels and PASS/FAIL/NOT RUN for unexecuted actions.

## 7. Expected answer and verification

Reopening a portable folder should preserve features and labels when relative sources are valid; requires actual observed QGIS test.

## 8. Troubleshooting

Missing layer: reconnect. Data mismatch: check actual file path. .qgz is not an automatically embedded copy of every input.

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

**Next:** [GEO-T03.5](GEO-T03.5.md)  
**Parent:** [GEO-T03](GEO-T03.md)  
**QGIS manual:** https://documentation.qgis.org/3.44/en/docs/user_manual/  
**QGIS layout:** https://doc.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html  
**Curriculum graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editor note:** These are authored steps, not proof of actual installation, QGIS GUI compatibility or classroom completion.