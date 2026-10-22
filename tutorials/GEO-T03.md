# GEO-T03: QGIS Desktop: Import Synthetic CSV, Categorize Points and Export a Map

**Module ID:** GEO-T03  
**Track / level:** GEO software practice · L4  
**Prerequisites:** [GEO03](GEO03.md), [GEO01](GEO01.md)  
**Tool and access:** QGIS 3.x desktop, free open-source application on supported operating systems; an installation or supervised computer lab is needed for real execution.  
**Estimated time:** 4–5 hours  
**Learner outcome:** Create, inspect and validate one tiny geospatial artefact in a permitted environment, without representing invented points as real observations.  
**Status:** Complete written tutorial; actual software installation, novice use and environment-specific execution pending.  
**Privacy and licensing:** Only hypothetical points for practice. Respect basemap licenses, provider terms and geolocation privacy.

## 1. Tool purpose and expected result

The instructor demonstrates just one tool per lab. The learner repeats it with different data and verifies the saved artefact. Avoid assuming that a visually convincing pin is accurate or approved for public use.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Create local synthetic CSV] --> B[Delimited Text Layer]
 B --> C[EPSG 4326 and field check]
 C --> D[Style and label three points]
 D --> E[New Print Layout]
 E --> F[Export PDF and verify]
~~~

**Text alternative:** Follow the steps from obtaining authorized data and navigating the software through output creation, quality inspection and a careful source/privacy explanation.

## 3. New terms

| Term | Simple explanation | Example |
| --- | --- | --- |
| Delimited Text Layer | CSV loaded as geospatial features | Points from lon and lat |
| Source CRS | CRS of original input geometry | EPSG:4326 |
| Categorized renderer | Symbol class by attribute | Kind=training/library |
| Project | Saved map setup file | .qgz |
| Print Layout | Page containing cartographic elements | Map PDF |
| GeoPackage | Portable database-based GIS data file | .gpkg |

## 4. First guided practical

**Finished example:** A fictional three-point learning-centre map exported to PDF, with an explicitly invented source statement. Work on test data only.

1. Obtain the installer from **https://qgis.org** and follow trusted QGIS desktop installation instructions for your OS. In a writable practice folder create **demo_points.csv** in UTF-8 using a text editor:
   
   ~~~csv
   id,name,kind,longitude,latitude
   A,Demo A,training,8.5000,7.2000
   B,Demo B,library,8.5200,7.2200
   C,Demo C,training,8.5400,7.2100
   ~~~

2. Start QGIS and create a blank project. Immediately use **Project → Save As** to save **demo_map.qgz** in the same practice folder.
3. Select **Layer → Add Layer → Add Delimited Text Layer**; choose demo_points.csv. For point geometry set X=longitude and Y=latitude. Explicitly set geometry CRS **EPSG:4326**; do not confuse the source CRS with the map project's display CRS.
4. Add the layer. Right-click it and **Open Attribute Table**. You should see exactly **three features**, IDs A, B, C. If not, check CSV delimiters, numeric columns and whether a header row was recognized.
5. Right-click layer → **Properties → Symbology**. Choose **Categorized**, set Value/Column to **kind**, click **Classify** and apply. The legend should have two categories, training and library. Configure labelled shapes or visually distinct symbols without relying solely on colour.
6. Under **Properties → Labels**, enable Single Labels and select name. Inspect overlap at normal zoom; avoid tiny or illegible labels.
7. Optional: right-click layer → **Export → Save Features As** and select **GeoPackage**. Give it a distinct local filename and verify output geometry and source CRS. This makes it easier to preserve actual data and project.
8. Choose **Project → New Print Layout**. Name it Fictional Places. From the Layout tools **Add Map**, draw a map frame; add **Legend**, a scale bar appropriate to the map configuration, title, and caption **Synthetic training points, not surveyed locations**. State data source, date and CRS.
9. In layout choose **Export as PDF**. Save **demo_map.pdf** and open it in a PDF viewer. Confirm all three points appear, the correct category legend is present, title and captions readable, and no unsupported claim about real facilities is made.
10. Save the project again. Close and reopen the QGIS project and check that it finds data from the saved local practice folder. If source path breaks, repair by pointing QGIS to your saved CSV/GPKG.
11. Record software version, local steps actually tested, issues and fixes. This lesson is not a field GIS validation and the points are **invented**.

## 5. Guided repeat with a small change

Change one CSV record from training to library; refresh/reload the data and reclassify. Expected: still three points, now two library points and one training point. Re-export and check its legend.

## 6. Independent task

Prepare a second four-row CSV with invented labels and numeric longitude/latitude within valid ranges, categorize by three fictional types, label every feature, create a printable map and deliver actual project/source/PDF files if software is available. Include a short report stating checks actually performed.

**Deliver:** Actual safe project export or public broad-area URL if authorized and available, written source/accuracy disclaimer, answer key, and record of real versus simulated steps. No sensitive screenshots.

## 7. Worked answer / observable outcome

For original data, three points, two training and one library. Coordinates in geographic degrees EPSG:4326, X=longitude, Y=latitude. Successful PDF must have text disclaimer, source and readable legend. A project without its original data may not reopen correctly.

## 8. Common issues and recovery

| Blank map after import | Inspect delimiter, geometry X/Y and zoom to layer |
| Features at unrelated location | Check coordinate order and correct source CRS; do not arbitrarily relabel data CRS |
| Project shows missing layer after move | Save relative paths/GeoPackage as appropriate and reconnect data |
| PDF legend lists unnecessary layers | Edit layout legend categories |
| Scale treated as fixed after resizing PDF | Verify scale after export and avoid unsupported distances |

## 9. Five knowledge questions and answers

1. CSV X field for EPSG4326? Longitude. 2. Y field? Latitude. 3. Feature count? Three. 4. Unique kind values? Training and library. 5. How validate PDF? Reopen and inspect.

## 10. Marking rubric

| Criterion | Points |
| --- | ---: |
| Understand tool and safe input | 5 |
| Follow guided workflow, or mark simulation correctly | 5 |
| Do changed-data independent exercise | 5 |
| Inspect saved result and documented evidence | 5 |
| Identify failures and correct responsibly | 5 |
| Privacy, source attribution and accessibility | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with essential integrity conditions met. A paper-only simulation cannot establish software operational competence.

## 11. Offline, low-data and accessible alternative

Provide numbered text rather than an image-only guide; describe all diagrams and controls for screen-reader users. If the named application or account is unavailable, learners may demonstrate the planning and numeric work on paper, labelled **simulation only**, and return for observed tool operation later.

## 12. Follow-up and official documentation

**Prerequisites:** [GEO03](GEO03.md), [GEO01](GEO01.md)  
**Next:** [GEO-C](GEO-C.md), then the authored [GEO-T04](GEO-T04.md)–[GEO-T08](GEO-T08.md) tool labs in the [Tutorial Graph](../tutorial%20graph.md). Live GIS, imagery and coordinate validation remain pending.  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reading:** [QGIS official user manual](https://documentation.qgis.org/3.44/en/docs/user_manual/), [QGIS print layout](https://documentation.qgis.org/3.44/en/docs/user_manual/print_layout/overview_layout.html)

**Author QA:** The instructions are educational guidance for these interfaces. No claim of having interacted with a live OpenStreetMap session, Google Earth Pro desktop installation, QGIS run or novice learner is made. Menu names can differ across supported versions.
