# GEO-T03.3: Style Categories, Label Points and Build a QGIS Layout

**Module ID:** GEO-T03.3  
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
 A[Three synthetic points]-->B[Categorized symbology]
 B-->C[Names as labels]
 C-->D[Print Layout]
 D-->E[Legend and source note]
~~~

**Text alternative:** Begin with authorized synthetic data and a saved project, perform this step, inspect feature count/coordinates/output and preserve source and uncertainty.

## 3. Glossary

**Symbology** means drawn appearance; **categorized renderer** styles attributes; **legend** explains symbol meanings; **label** names a feature; **layout** arranges the final page.

## 4. Exact guided procedure

1. Open the three-feature CSV layer created in GEO-T03.2 and confirm attributes before styling.

2. Right-click layer → Properties → Symbology → Categorized; select kind and Classify. Apply distinct shapes for training vs library so colour is not the only cue.

3. Properties → Labels → Single Labels by name. Adjust size/placement to show Demo A, B and C legibly.

4. Choose Project → New Print Layout and name it Fictional Map; add Map frame with all three points.

5. Add title, legend, source CSV filename, EPSG:4326 note, and caption Synthetic coordinates for practice, not surveyed facilities.

6. Add scale bar only after checking map units/CRS and extent; invented inputs must never be reported as reliable distances.

7. Save project and examine 100% layout. Describe symbols in plain text for learners with accessibility needs.

## 5. Guided variation

Remove irrelevant legend entry if a default layer appears; make legend agree with map.

## 6. Different-data independent task

Make a layout from four invented points with three kinds; include title, category legend, labels and a truthful source note.

**Evidence:** Own files (if created), actual QGIS/OS version, source CRS, saved/reopened status, accessible labels and PASS/FAIL/NOT RUN for unexecuted actions.

## 7. Expected answer and verification

The original legend includes training and library; names Demo A, Demo B, Demo C are readable. No real-world facility claim.

## 8. Troubleshooting

Labels overlap: adjust placement/extent. Legend has extra items: edit legend. Colour-only distinction: add shape or labels.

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

**Next:** [GEO-T03.4](GEO-T03.4.md)  
**Parent:** [GEO-T03](GEO-T03.md)  
**QGIS manual:** https://documentation.qgis.org/3.44/en/docs/user_manual/  
**QGIS layout:** https://doc.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html  
**Curriculum graph:** [Tutorial Graph](../tutorial%20graph.md)

**Editor note:** These are authored steps, not proof of actual installation, QGIS GUI compatibility or classroom completion.