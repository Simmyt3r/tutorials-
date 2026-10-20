# GEO-T02: Google Earth Pro: Add Placemarks, Describe Views and Export KMZ

**Module ID:** GEO-T02  
**Track / level:** GEO software practice · L4  
**Prerequisites:** [GEO02](GEO02.md), [GEO01](GEO01.md)  
**Tool and access:** Google Earth Pro desktop installed from an official source; free software, computer and internet for imagery; imagery may be cached but full offline functionality is not guaranteed.  
**Estimated time:** 3–4 hours  
**Learner outcome:** Create, inspect and validate one tiny geospatial artefact in a permitted environment, without representing invented points as real observations.  
**Status:** Complete written tutorial; actual software installation, novice use and environment-specific execution pending.  
**Privacy and licensing:** Only hypothetical points for practice. Respect basemap licenses, provider terms and geolocation privacy.

## 1. Tool purpose and expected result

The instructor demonstrates just one tool per lab. The learner repeats it with different data and verifies the saved artefact. Avoid assuming that a visually convincing pin is accurate or approved for public use.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Open Google Earth Pro] --> B[Navigate to practice area]
 B --> C[Add fictional placemark]
 C --> D[Record coordinates and evidence status]
 D --> E[Save place within a folder]
 E --> F[Export and reopen KMZ]
~~~

**Text alternative:** Follow the steps from obtaining authorized data and navigating the software through output creation, quality inspection and a careful source/privacy explanation.

## 3. New terms

| Term | Simple explanation | Example |
| --- | --- | --- |
| Placemark | Pin with name/description | Synthetic training point |
| My Places | Stored personal project objects | Saved folder |
| KML | Geographic markup format | Tagged longitude/latitude geometry |
| KMZ | Compressed KML package | Exportable practice file |
| Imagery date | Date of photo acquisition/display | Not always the date of current conditions |
| Historical imagery | Older time-stamped views where available | Not continuous daily evidence |

## 4. First guided practical

1. Install **Google Earth Pro desktop** through the official Google Earth download page if permitted; launch it and verify that the left-side **Search**, **Places** and **Layers** panels are visible. Some installations require internet to load imagery.
2. Type the name of an ordinary broad public city in the Search box and click Search. Zoom carefully. The satellite/photo view is **not** a field survey or proof of current ground conditions.
3. In **Places → My Places**, create a practice folder using the right-click context menu **Add → Folder**, if available. Name it **Fictional GIS Practice**.
4. Choose **Add → Placemark** or its toolbar pin icon. Enter **Synthetic A - Not a Real Facility**. If the placemark dialog allows numeric coordinates, use invented latitude 7.2000° N and longitude 8.5000° E; leave it clear that the location is hypothetical and must not be interpreted as a real school, clinic or client.
5. In the description field write: "Tutorial fixture only; no field observation or verification." Choose an easily distinguished icon. Click **OK** to save the placemark.
6. Add another fictional point **Synthetic B** at latitude 7.2100° N and longitude 8.5300° E with the same disclaimer; place both under the practice folder.
7. In the Places panel right-click the practice folder and choose **Save Place As** where available. Save a local **.kmz** (or KML if required) under a predictable safe path. Some Windows and macOS labels vary; record the exact menu used.
8. For a reproducibility check, keep a backup, open/export the KMZ in an authorized viewer or another clean project profile, and confirm both names and descriptions are present. Merely creating a placemark without exporting does not prove file portability.
9. Check current source imagery date/attribution on the viewer before making any contextual claim. Some historical imagery controls are view-dependent; do not interpret a missing date as certainty about acquisition.
10. Do not email/share private precise site coordinates or expose real people in screenshots. For offline-only learners, draw the placemarks and KML hierarchy on paper, marking software use not completed.

## 5. Guided repeat with a small change

Create a third fictional placemark with a changed latitude and move it into the training folder. Check that the saved KMZ has three names when reopened.

## 6. Independent task

Set up a **synthetic educational route** of three sample public-training stops using fabricated coordinates, name each point, include a clear disclaimer, and export one KMZ. Submit a written source-quality note and an accessible text description of what the three points mean. No real travel distances are to be claimed.

**Deliver:** Actual safe project export or public broad-area URL if authorized and available, written source/accuracy disclaimer, answer key, and record of real versus simulated steps. No sensitive screenshots.

## 7. Worked answer / observable outcome

Correct work contains three clearly hypothetical, correctly ordered latitude/longitude points, a named folder and a portable KML/KMZ export verified after reopening. Any geographical claims are explicitly unsupported unless independently sourced.

## 8. Common issues and recovery

| Pin moves unexpectedly | Set numeric coordinates in placemark properties again |
| Folder not included in export | Save the folder rather than only one child pin |
| KMZ not found | Confirm save directory/file extension |
| Imagery described as real-time | Record acquisition date limits and avoid current claims |
| Account or imagery access unavailable | Use printable equivalent and label unexecuted |

## 9. Five knowledge questions and answers

1. What is a placemark? Saved geographic marker. 2. KMZ is? Compressed KML package. 3. Why add a disclaimer? Invented coordinates are not actual facility data. 4. Does imagery alone prove on-the-ground truth today? No. 5. What proves your export works? Reopen and inspect.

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

**Prerequisites:** [GEO02](GEO02.md), [GEO01](GEO01.md)  
**Next:** [GEO-T03](GEO-T03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reading:** [Google Earth Pro placemarks](https://support.google.com/earth/answer/148142?hl=en), [Saving and sharing places](https://support.google.com/earth/answer/148150?hl=en)

**Author QA:** The instructions are educational guidance for these interfaces. No claim of having interacted with a live OpenStreetMap session, Google Earth Pro desktop installation, QGIS run or novice learner is made. Menu names can differ across supported versions.
