# GEO01: Maps, Coordinates, Scale and Coordinate Systems

**Module ID:** GEO01  
**Track:** GEO, Geographic Information Systems and Remote Sensing, L4  
**Prerequisites:** [E10](E10.md), [F04](F04.md)  
**Estimated time:** 3–5 hours  
**Tools:** Paper/Markdown first; QGIS desktop or public imagery only where expressly required.  
**Safety:** Synthetic data only; no unauthorized location collection or sensitive public pins.  
**Status:** Authored Markdown; actual beginner classroom, software-version and external dataset testing pending.

## 1. Purpose and finished result

Maps compress space into readable symbols. A map should always identify what a symbol means, which source it came from and which coordinate system defines its position. A point at latitude 7.20, longitude 8.50 is only an invented exercise position, not a confirmed facility.

**You will produce:** An independently checkable explanation and safe practical output.

## 2. Workflow and diagram

~~~mermaid
flowchart LR
 A[Real-world question] --> B[Select spatial reference]
 B --> C[Latitude and longitude]
 B --> D[Suitable projected coordinates]
 C --> E[Locate positions]
 D --> F[Measure length or area]
 E --> G[Map with source and uncertainty]
 F --> G
~~~

**Text alternative:** Follow arrows through source definition, data handling, checks, and a final clearly qualified map or result. If checks fail, stop rather than invent missing observations.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Latitude | Angular north/south position | 7.20° N |
| Longitude | Angular east/west position | 8.50° E |
| EPSG:4326 | WGS 84 geographic CRS | Degrees, not metres |
| Projected CRS | Planar spatial coordinates | Local metric grid |
| Scale | Map-to-ground ratio | 1:50,000 |
| Legend | Decodes symbols | Blue line = river |

## 4. Guided learning exercise

1. Draw a map of an invented district with a school, river, market and health-training site. Add a title, north arrow and legend using labels as well as colours.
2. Mark a fictional point with latitude 7.20° N and longitude 8.50° E, identified as WGS84/EPSG:4326. Explicitly label latitude and longitude. GeoJSON coordinate order is longitude then latitude: [8.50, 7.20].
3. Write a scale 1:50,000. Every 1 cm on an accurately sized print represents 50,000 cm = 500 m on the ground. Therefore 3 cm = 1,500 m = 1.5 km.
4. Differentiate geographic coordinates in degrees from projected local metric coordinates. For a 100 m buffer, choose and verify a suitable projected CRS rather than interpreting 100 degrees as metres.
5. Compare EPSG:4326 with EPSG:3857. The latter is common for web visualization but distorts areas and distances; its convenient map display does not establish survey-grade measurements.
6. Answer five map-audit questions: what is being mapped, where is the legend, what are the units, when is the source valid, and which uncertainty remains? Label all example features as fictional.
7. Ask a peer to find the point using the numeric coordinate and legend without your help.

## 5. Practise with the instructor

Change scale to 1:25,000. If a paper path measures 2 cm, represented length is 500 m only if the printed scale is faithful.

## 6. Try independently

Create another fictional village map with four feature symbols, source note, EPSG:4326 practice coordinates and a 1:20,000 scale. A straight segment is 4 cm on paper: calculate represented distance and explain why road-travel length differs.

**Turn in:** Your own explanation in Markdown or an accessible paper route, the input values, checkable outcome, source/CRS metadata and truthful execution status.

## 7. Worked solution

At 1:20,000, 1 cm = 200 m and 4 cm = 800 m. GeoJSON coordinate arrays are longitude, latitude. Road routes may be longer than straight-line segments.

**Self-check:** Match units and source claims to input evidence. Distinguish simulated exercises from software execution or field verification.

## 8. Common problems and recovery

Coordinate order swapped → label latitude/longitude and x/y. Metres calculated directly from degrees → reproject to suitable metric CRS. Imaginary features presented as confirmed sites → label synthetic. Printed map resized → recalculate/check scale.

## 9. Five review questions with answers

1. CRS? Coordinate reference system. 2. GeoJSON coordinate order? Longitude then latitude. 3. 3 cm at 1:50,000? 1,500 m. 4. EPSG:4326 unit? Angular degrees. 5. Does a map prove an invented facility exists? No.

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

**Previous:** [E10](E10.md), [F04](F04.md)  
**Next:** [GEO02](GEO02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guide:** QGIS projections: https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html

**Verification boundary:** Independent beginner walkthrough and computer lab execution have not yet occurred. Examples explicitly identified as synthetic do not describe verified Nigerian facilities or measured environmental conditions.
