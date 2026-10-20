# GEO03: QGIS Layers, Tables, Symbology and Print Layouts

**Module ID:** GEO03  
**Track:** GEO, Geographic Information Systems and Remote Sensing, L4  
**Prerequisites:** [GEO02](GEO02.md), [I06](I06.md)  
**Estimated time:** 3–5 hours  
**Tools:** Paper/Markdown first; QGIS desktop or public imagery only where expressly required.  
**Safety:** Synthetic data only; no unauthorized location collection or sensitive public pins.  
**Status:** Authored Markdown; actual beginner classroom, software-version and external dataset testing pending.

## 1. Purpose and finished result

GIS combines locations with descriptive attributes. The goal is to turn a tiny fictional CSV into a clear map rather than to publish unverified points as facilities.

**You will produce:** An independently checkable explanation and safe practical output.

## 2. Workflow and diagram

~~~mermaid
flowchart TD
 A[Fictional CSV] --> B[Choose longitude X and latitude Y]
 B --> C[Set EPSG:4326]
 C --> D[Inspect features and attributes]
 D --> E[Style and label]
 E --> F[Print layout with caveats]
 F --> G[Export and reopen PDF]
~~~

**Text alternative:** Follow arrows through source definition, data handling, checks, and a final clearly qualified map or result. If checks fail, stop rather than invent missing observations.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Vector | Points, lines or polygons | Training-point features |
| Raster | Gridded values | Satellite imagery pixels |
| Attribute table | Properties per feature | Category field |
| Symbology | Symbols used on map | Point shapes by category |
| GeoPackage | GIS data container | Locally saved vector layer |
| Print layout | Page design with legends and map | Map PDF |

## 4. Guided learning exercise

1. With permission install QGIS from the official site, open a new project and save it as imaginary-centres.qgz.
2. Create centres.csv with the exact fictional content below:

~~~csv
id,label,category,longitude,latitude
A,Point A,training,8.5000,7.2000
B,Point B,library-demo,8.5200,7.2200
C,Point C,clinic-demo,8.5400,7.2100
~~~

3. Choose Layer → Add Layer → Add Delimited Text Layer. Select this CSV, X=longitude, Y=latitude, source CRS EPSG:4326. Add it.
4. Use Open Attribute Table to confirm exactly three rows. Check the layer source CRS. Do not change its assigned CRS just to make points appear in a desired place.
5. In Layer Properties → Symbology choose Categorized on category and classify; use shape/text alongside colour. In Labels choose label. Zoom to Layer and save project.
6. Open Project → New Print Layout, choose a descriptive title, and add Map, Legend, Scale Bar when suitable, date, projection information, source and prominent text SYNTHETIC TRAINING POINTS, NOT VERIFIED REAL FACILITIES.
7. Export to PDF and reopen to inspect visibility and missing/clipped text. Keep the original CSV with the saved QGIS project. Record QGIS version actually used.
8. If unable to install QGIS, sketch expected controls and source table on paper. This demonstrates design reasoning only, not software execution.

## 5. Practise with the instructor

Change Point C category to training. Re-import/refresh and reclassify. The attribute table should remain three features, with two distinct category values.

## 6. Try independently

Create a four-row synthetic CSV, import as points, categorize labels and export one landscape A4 practice map PDF with title, source and uncertainty statement. State which tool steps were actually performed.

**Turn in:** Your own explanation in Markdown or an accessible paper route, the input values, checkable outcome, source/CRS metadata and truthful execution status.

## 7. Worked solution

Three original records should appear, all geographic EPSG:4326. Every category is visibly different or explicitly labelled. The map legend and synthetic warning remain readable after PDF export.

**Self-check:** Match units and source claims to input evidence. Distinguish simulated exercises from software execution or field verification.

## 8. Common problems and recovery

Blank layer → check delimiter and X/Y selection. Data appears displaced → inspect CRS and coordinate order. Map exports without point data → verify layout map item/layer visibility. Missing CSV later → package source beside project.

## 9. Five review questions with answers

1. Source CRS? EPSG:4326. 2. Number of original features? Three. 3. What is raster? Pixel grid. 4. Can a qgz alone always reproduce map? No, also need source files. 5. Why reopen PDF? Verify actual output.

## 10. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Accurate terminology and prerequisite use | 5 |
| Guided exercise or honest simulation | 5 |
| Independent varied-data solution | 5 |
| Correct values, units and evidence | 5 |
| Troubleshooting, limits and uncertainty | 5 |
| Accessibility, privacy and communication | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no critical errors.

## 11. Offline and accessibility option

Use a large-print paper map, labelled non-colour-dependent symbols, numeric worksheets and a screen-reader-friendly written interpretation. Conceptual success on paper is **not** proof of using QGIS, GNSS or satellite processing software.

## 12. Read next and references

**Previous:** [GEO02](GEO02.md), [I06](I06.md)  
**Next:** [GEO04](GEO04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guide:** QGIS layout guidance: https://documentation.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html

**Verification boundary:** Independent beginner walkthrough and computer lab execution have not yet occurred. Examples explicitly identified as synthetic do not describe verified Nigerian facilities or measured environmental conditions.
