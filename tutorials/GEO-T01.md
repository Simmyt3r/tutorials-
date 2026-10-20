# GEO-T01: OpenStreetMap: Read a Map, Inspect Coordinates and Record Sources

**Module ID:** GEO-T01  
**Track / level:** GEO software practice · L4  
**Prerequisites:** [GEO01](GEO01.md), [GEO02](GEO02.md)  
**Tool and access:** OpenStreetMap at https://www.openstreetmap.org, browser and internet; anonymous read-only exploration needs no editing account.  
**Estimated time:** 2–3 hours  
**Learner outcome:** Create, inspect and validate one tiny geospatial artefact in a permitted environment, without representing invented points as real observations.  
**Status:** Complete written tutorial; actual software installation, novice use and environment-specific execution pending.  
**Privacy and licensing:** Only hypothetical points for practice. Respect basemap licenses, provider terms and geolocation privacy.

## 1. Tool purpose and expected result

The instructor demonstrates just one tool per lab. The learner repeats it with different data and verifies the saved artefact. Avoid assuming that a visually convincing pin is accurate or approved for public use.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Open a public map] --> B[Find an ordinary public area]
 B --> C[Read legend and zoom]
 C --> D[Inspect a public map feature]
 D --> E[Copy a permitted share link]
 E --> F[Document uncertainty and attribution]
~~~

**Text alternative:** Follow the steps from obtaining authorized data and navigating the software through output creation, quality inspection and a careful source/privacy explanation.

## 3. New terms

| Term | Simple explanation | Example |
| --- | --- | --- |
| Basemap | Background geographic content | Streets, land, water |
| Map feature | Recorded geographic object | Road or shop icon |
| Zoom | Display scale in interactive map | Closer street view |
| Permalink | URL that returns to a selected view | Shareable map view |
| Community map data | Geographic edits by contributors | May be incomplete or out of date |
| Attribution | Credit required by data license | © OpenStreetMap contributors |

## 4. First guided practical

1. In a desktop/mobile browser visit **https://www.openstreetmap.org**. You may explore without creating an account. Do **not** select Edit, upload GPX traces, or enter invented features in the live shared database.
2. Use the **Search** field to find a broad real place such as a city or publicly known landmark. Search results may be ambiguous, so inspect the display rather than guessing exact coordinates.
3. Use + and − zoom controls. Distinguish mapped street lines, built-up polygons, symbols and labels. If optional background layers are changed, record which base-map view was selected; legends depend on style.
4. Choose a public feature like a main-road intersection. Right-click and use **Show address** or **Query features** if supported on your device/browser, then inspect the information shown. OpenStreetMap objects can be incomplete, user-entered or displaced, so **do not treat an address tag as field verification**.
5. From the map, use the **Share** control if available. Copy a permitted view URL containing map location/zoom. When sharing another person's home or a sensitive service location could cause harm, use broad-area view instead.
6. Make a table: map title, place searched, visible feature type, date accessed, OSM link, what you can infer, what you **cannot** verify, license attribution and confidence note.
7. Examine a street visibly absent from the map in the exercise only if you already have an independently authorized reference; absence of a mapped feature does **not** prove the real feature does not exist.
8. Prepare a one-page screenshot with proper **© OpenStreetMap contributors** attribution only if allowed by the map tile and data reuse conditions. An ordinary text URL may be enough and saves data usage.
9. Keep fictitious examples in your private coursework, not in OSM live map contributions.

## 5. Guided repeat with a small change

Explain the difference between a search result, a tagged map object and a ground-surveyed location. Prepare a caption for a broad city map without naming people's addresses.

## 6. Independent task

Using any publicly mapped urban area, identify a public roadway and a public open-space feature, record a broad-area map view URL, give two source limitations, and write a correctly attributed 60-word description. Do not edit the public map.

**Deliver:** Actual safe project export or public broad-area URL if authorized and available, written source/accuracy disclaimer, answer key, and record of real versus simulated steps. No sensitive screenshots.

## 7. Worked answer / observable outcome

Acceptable response has a credible public map link, recognizable symbol/feature types, visit date, correct attribution, and a statement that crowdsourced geometry can be stale or incomplete. A map screenshot without citation or a purported new feature based on guesswork is insufficient.

## 8. Common issues and recovery

| Edit button accidentally selected | Leave without saving anything; avoid modifying real public map |
| Search result treated as survey-quality point | Record approximate source and verify separately |
| Map screenshot omits attribution | Add required licensing credit or share link instead |
| Learner exposes sensitive home coordinates | Use a broad anonymized map extent |
| Poor network stops loading | Print conceptual map/legend exercise; mark live tool not executed |

## 9. Five knowledge questions and answers

1. What is OSM? Collaborative openly licensed geographic database. 2. Does a mapped label prove a site exists now? No. 3. Is invented data suitable for live OSM editing? No. 4. Why copy a view URL? To communicate map extent. 5. What credit is expected? OpenStreetMap contributors and applicable license attribution.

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

**Prerequisites:** [GEO01](GEO01.md), [GEO02](GEO02.md)  
**Next:** [GEO-T02](GEO-T02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reading:** [OpenStreetMap copyright and attribution](https://www.openstreetmap.org/copyright), [OSM beginner information](https://wiki.openstreetmap.org/wiki/Beginners%27_guide)

**Author QA:** The instructions are educational guidance for these interfaces. No claim of having interacted with a live OpenStreetMap session, Google Earth Pro desktop installation, QGIS run or novice learner is made. Menu names can differ across supported versions.
