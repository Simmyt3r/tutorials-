# GEO-T03-G: Independent QGIS Mastery Gate: Create a New Practice Map

**Module ID:** GEO-T03-G  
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
 A[New invented CSV]-->B[Import EPSG:4326]
 B-->C[Style 3 categories]
 C-->D[Save source and project]
 D-->E[Reopen elsewhere]
 E-->F[Export and check PDF]
~~~

**Text alternative:** Begin with authorized synthetic data and a saved project, perform this step, inspect feature count/coordinates/output and preserve source and uncertainty.

## 3. Glossary

**Mastery gate** checks transfer to different data without step-by-step hints; **synthetic points** are not observed facilities; **source CRS** controls coordinate interpretation; **evidence** must be generated on the actual app.

## 4. Exact guided procedure

1. Write new CSV exactly:


~~~csv
id,name,kind,longitude,latitude
P,Practice North,training,8.40,7.10
Q,Practice South,library,8.41,7.11
R,Practice East,clinic,8.42,7.12
S,Practice West,training,8.43,7.13
~~~

3. Open QGIS independently and load CSV as X longitude/Y latitude, EPSG:4326. Check exactly four rows.

4. Categorize by kind: training 2, library 1, clinic 1. Use distinguishable symbols and readable feature-name labels.

5. Create a print layout with title Four invented locations, accurate category legend, source data and a clear synthetic-data disclaimer.

6. Save .qgz plus original CSV/GPKG in portable folder. Copy and reopen from a different owned folder.

7. Export PDF and inspect independently. Record 8 checks: row count, CRS, categories, labels, legend, source, reopening and PDF readability.

8. Make changed-data version: switch R from clinic to library; expected training=2/library=2. Do not imply this is a new real-world site.

9. Document independence: no hints/assisted/paper/NOT RUN, QGIS version observed, errors repaired, reviewer sign-off pending until real review.

## 5. Guided variation

New invented 5-row CSV as instructor challenge: learner must identify category counts independently.

## 6. Different-data independent task

Produce another fictional map with 2+ categories and actual project/source/PDF; provide evidence or plainly mark tasks NOT RUN.

**Evidence:** Own files (if created), actual QGIS/OS version, source CRS, saved/reopened status, accessible labels and PASS/FAIL/NOT RUN for unexecuted actions.

## 7. Expected answer and verification

Four synthetic rows, first 3 categories with counts 2/1/1; after changed R, two categories each count 2.

## 8. Troubleshooting

Desktop unavailable: theory only, not certification. Wrong CRS/coordinates: correct source. Source missing after move: package/reopen again.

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

**Next:** [GEO-T04](GEO-T04.md)  
**Parent:** [GEO-T03](GEO-T03.md)  
**QGIS manual:** https://documentation.qgis.org/3.44/en/docs/user_manual/  
**QGIS layout:** https://doc.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html  
**Curriculum graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editor note:** These are authored steps, not proof of actual installation, QGIS GUI compatibility or classroom completion.