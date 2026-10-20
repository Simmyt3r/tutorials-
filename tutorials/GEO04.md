# GEO04: Spatial Buffers, Overlap, Clip and Area Units

**Module ID:** GEO04  
**Track:** GEO, Geographic Information Systems and Remote Sensing, L4  
**Prerequisites:** [GEO03](GEO03.md), [F03](F03.md)  
**Estimated time:** 3–5 hours  
**Tools:** Paper/Markdown first; QGIS desktop or public imagery only where expressly required.  
**Safety:** Synthetic data only; no unauthorized location collection or sensitive public pins.  
**Status:** Authored Markdown; actual beginner classroom, software-version and external dataset testing pending.

## 1. Purpose and finished result

A 100 m straight-line buffer does not guarantee access within a 100 m walking route. Furthermore overlapping buffers cannot be added as if they covered distinct land.

**You will produce:** An independently checkable explanation and safe practical output.

## 2. Workflow and diagram

~~~mermaid
flowchart LR
 A[Validate vector shapes and CRS] --> B[Reproject to appropriate metre CRS]
 B --> C[Buffer]
 C --> D[Dissolve overlapping regions]
 D --> E[Clip to study boundary]
 E --> F[Measure and check area]
~~~

**Text alternative:** Follow arrows through source definition, data handling, checks, and a final clearly qualified map or result. If checks fail, stop rather than invent missing observations.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Buffer | Region within chosen distance | 100 m around a point |
| Clip | Remove parts outside polygon | Boundary-constrained study |
| Dissolve | Merge boundaries into combined feature | Unique service coverage |
| Overlap | Area common to two shapes | Two intersecting circles |
| Hectare | Area equal to 10,000 square metres | 3 ha = 30,000 m² |

## 4. Guided learning exercise

1. In a wholly imaginary metre grid, plot Site A=(0,0) and Site B=(50,0), units metres. This is a paper geometry task, not Earth coordinates.
2. An ideal circle of radius 100 m has area pi × 100² = approximately 31,415.93 m², or 3.1416 ha. A GIS buffer approximates the curved boundary by segments; resolution/settings affect output area.
3. The sites are 50 m apart, less than combined radii 200 m, so buffers overlap. The sum of their full separate areas overcounts land covered by at least one.
4. For an **actual geolocated** QGIS task choose a fit-for-purpose projected metric CRS for the relevant region. Do not run a nominal 100-metre buffer directly on EPSG:4326 degrees. Document coordinate transformation and suitability.
5. Load or create authorized practice points; use Processing Toolbox → Buffer, distance 100 with verified metres as layer units. Save the output to GeoPackage rather than ephemeral memory when presenting evidence.
6. Dissolve overlapping buffers to calculate union coverage; use Clip with a separately permitted polygon to constrain analysis; calculate area in square metres and divide by 10,000 for hectares.
7. Compare independent feature count, geometry validity and area result. Explain why straight-line geometry says nothing about road network time or actual customers served.

## 5. Practise with the instructor

On an invented metre plane compare centres 300 m apart, each with a 100 m circle. Expected: no overlap because the separation exceeds the diameter of 200 m.

## 6. Try independently

Two fictional points 150 m apart each use ideal 100 m circular buffers. Explain whether they overlap, compute unadjusted sum of both full areas and state the proper unique-coverage GIS steps.

**Turn in:** Your own explanation in Markdown or an accessible paper route, the input values, checkable outcome, source/CRS metadata and truthful execution status.

## 7. Worked solution

The buffers overlap because 150<200. Unadjusted total ≈62,831.85 m² = 6.2832 ha; actual union is less. A verified projected CRS, buffer, dissolve, clip and area validation are required to compute unique covered area.

**Self-check:** Match units and source claims to input evidence. Distinguish simulated exercises from software execution or field verification.

## 8. Common problems and recovery

Buffer gives degrees → use suitable projected metric CRS. Additive coverage double-counts → dissolve. Invalid polygon → validate/repair a copy. Circle reach mislabelled as travel time → qualify as Euclidean distance.

## 9. Five review questions with answers

1. 1 ha in m²? 10,000. 2. Ideal radius 100 m area? ~31,416 m². 3. Distance 150 m and two 100 m buffers: overlap? Yes. 4. How prevent double count? Dissolve/union. 5. Can degree-based 100 distance mean metres? No.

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

**Previous:** [GEO03](GEO03.md), [F03](F03.md)  
**Next:** [GEO05](GEO05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guide:** QGIS projections: https://documentation.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html

**Verification boundary:** Independent beginner walkthrough and computer lab execution have not yet occurred. Examples explicitly identified as synthetic do not describe verified Nigerian facilities or measured environmental conditions.
