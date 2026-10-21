# GEO-T03.2: Load Three Invented GIS Points as a CSV

**Module ID:** GEO-T03.2  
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
 A[CSV table]-->B[Delimited text loader]
 B-->C[Select X/Y]
 C-->D[EPSG:4326]
 D-->E[Inspect 3 features]
~~~

**Text alternative:** Begin with authorized synthetic data and a saved project, perform this step, inspect feature count/coordinates/output and preserve source and uncertainty.

## 3. Glossary

**Longitude** is X/east-west degree; **latitude** is Y/north-south; **EPSG:4326** is the geographic WGS 84 reference; **attribute table** stores feature fields; a **source CRS** is not necessarily the displayed project CRS.

## 4. Exact guided procedure

1. In the QGIS_Practice folder create fake_points.csv using a text editor:


~~~csv
id,name,kind,longitude,latitude
A,Demo A,training,8.5000,7.2000
B,Demo B,library,8.5200,7.2200
C,Demo C,training,8.5400,7.2100
~~~

3. Open QGIS project and choose Layer → Add Layer → Add Delimited Text Layer (or equivalent Data Source Manager). Browse to fake_points.csv.

4. Set geometry from coordinates: X field longitude, Y field latitude; use source CRS EPSG:4326. Apply and Zoom to Layer.

5. Right-click the new layer → Open Attribute Table. Verify three rows and names A/B/C. These invented coordinates are never claimed to represent surveyed locations.

6. Save project. Reopen and note if source path is still valid. Record version and observed feature count, or NOT RUN if no QGIS.

## 5. Guided variation

Temporarily swap X/Y on a disposable copy; explain why the points move, then restore correct order.

## 6. Different-data independent task

Create a fourth invented row D with kind=clinic; reimport and check 4 records and 3 categories.

**Evidence:** Own files (if created), actual QGIS/OS version, source CRS, saved/reopened status, accessible labels and PASS/FAIL/NOT RUN for unexecuted actions.

## 7. Expected answer and verification

Original: 3 points, 2 training and 1 library; X longitude and Y latitude in degrees.

## 8. Troubleshooting

No points? Inspect delimiter/numeric parsing. Wrong location? Check X/Y and source CRS. Missing CSV on reopen? Package source with project.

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

**Next:** [GEO-T03.3](GEO-T03.3.md)  
**Parent:** [GEO-T03](GEO-T03.md)  
**QGIS manual:** https://documentation.qgis.org/3.44/en/docs/user_manual/  
**QGIS layout:** https://doc.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html  
**Curriculum graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editor note:** These are authored steps, not proof of actual installation, QGIS GUI compatibility or classroom completion.