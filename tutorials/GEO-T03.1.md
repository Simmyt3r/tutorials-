# GEO-T03.1: Open QGIS and Find Its Main Controls

**Module ID:** GEO-T03.1  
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
 A[Launch QGIS]-->B[Layers and Browser]
 B-->C[Canvas and CRS]
 C-->D[Save .qgz]
 D-->E[Reopen]
~~~

**Text alternative:** Begin with authorized synthetic data and a saved project, perform this step, inspect feature count/coordinates/output and preserve source and uncertainty.

## 3. Glossary

**Project** saves configuration; **map canvas** displays layers; **Layers panel** manages data; **Browser** locates inputs; **CRS indicator** reports map coordinate reference system.

## 4. Exact guided procedure

1. Obtain QGIS only from https://qgis.org or an authorized preinstalled lab PC; use a desktop OS QGIS supports.

2. Start new blank project. Locate menu bar, navigation toolbar, map canvas, Layers panel, Browser panel and CRS indicator, describing each in writing.

3. If Layers panel is hidden, try View → Panels → Layers. A blank canvas is expected with no datasets loaded.

4. Open Project → Save As, create your own QGIS_Practice folder and save practice_map.qgz. A .qgz does not contain all external source data.

5. Close QGIS and reopen your .qgz from File Manager or Project → Open. Record actual installed version, observed status and any warnings.

6. If unavailable, label an instructor-provided screenshot and mark software use NOT RUN; do not claim practical mastery.

## 5. Guided variation

Hide the Layers panel and restore it without help.

## 6. Different-data independent task

Create a second blank project, reopen it and explain the purpose of five UI regions.

**Evidence:** Own files (if created), actual QGIS/OS version, source CRS, saved/reopened status, accessible labels and PASS/FAIL/NOT RUN for unexecuted actions.

## 7. Expected answer and verification

The saved blank project can reopen without layer warnings, but real GIS features are absent.

## 8. Troubleshooting

Missing panels: View → Panels. Save permission denied: use owned directory. Blank map is not itself an error.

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

**Next:** [GEO-T03.2](GEO-T03.2.md)  
**Parent:** [GEO-T03](GEO-T03.md)  
**QGIS manual:** https://documentation.qgis.org/3.44/en/docs/user_manual/  
**QGIS layout:** https://doc.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html  
**Curriculum graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editor note:** These are authored steps, not proof of actual installation, QGIS GUI compatibility or classroom completion.