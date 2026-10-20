# GEO-C: Capstone: Reproducible and Ethical Spatial Investigation

**Module ID:** GEO-C  
**Track:** GEO, Geographic Information Systems and Remote Sensing, L4 capstone  
**Prerequisites:** [GEO01](GEO01.md), [GEO02](GEO02.md), [GEO03](GEO03.md), [GEO04](GEO04.md), [GEO05](GEO05.md), [GEO06](GEO06.md)  
**Estimated time:** 8–14 hours  
**Tools:** Paper/Markdown first; QGIS desktop or public imagery only where expressly required.  
**Safety:** Synthetic data only; no unauthorized location collection or sensitive public pins.  
**Status:** Authored Markdown; actual beginner classroom, software-version and external dataset testing pending.

## 1. Purpose and finished result

The culminating project must produce a reproducible GIS investigation, not a pretty map with invented evidence. Work on a fictional training-centre catchment and correctly disclose every uncertainty.

**You will produce:** An independently checkable explanation and safe practical output.

## 2. Workflow and diagram

~~~mermaid
flowchart LR
 A[Question and permitted data] --> B[Check coordinates and CRS]
 B --> C[Buffer and clip]
 C --> D[Validate unique coverage]
 D --> E[Map and textual findings]
 E --> F[Review and reproduce]
~~~

**Text alternative:** Follow arrows through source definition, data handling, checks, and a final clearly qualified map or result. If checks fail, stop rather than invent missing observations.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| AOI | Area of interest | Fictional polygon |
| Provenance | Origin, license, date and method | Synthetic CSV from this exercise |
| Quality gate | Explicit stopping criterion | Insufficient valid pixels |
| Reproducibility | Recreate work from documented inputs | Data, QGIS version, workflow |
| Sensitivity check | Compare reasonable assumptions | 100m vs 150m buffer |

## 4. Guided learning exercise

1. State fictional research question: Which of three imaginary learning centres have regions within 100 metres of their location inside a fictional administrative polygon? This is Euclidean geometry, **not** real travel accessibility.
2. Make three synthetic point features and a synthetic polygon on a deliberately documented **metre Cartesian exercise grid**. For any geographic data, instead adopt a fit-for-purpose real projected CRS and document it.
3. Write a data dictionary for IDs, coordinate units, source, acquisition date, boundary origin, license and whether valid-field observations exist (here they do not).
4. Check missing points, duplicate IDs, valid geometry and source coordinate units before processing. Never silently fill missing positions with (0,0).
5. Generate 100 m buffers, dissolve overlapping regions, clip to the study polygon and document the exact steps, options, input filenames and verified calculation method. The ideal isolated 100m-circle area is about 31,415.93 m².
6. Design a paper or QGIS map layout with title, legend, project CRS, source, scale treatment, date, clear SYNTHETIC DATA notice and explanatory alt text.
7. Perform sensitivity check with 150 m buffer. A full isolated ideal circle at 150 m has area 70,685.83 m², 2.25 times the area at 100 m. Clipping and overlap can reduce the unique area relative to naïve sums.
8. Optionally attach the GEO05 NDVI toy calculation, but do not pass this off as real satellite observations or evidence of vegetation change.
9. Provide reproduction instructions: sample data, file formats, QGIS version if used, processing settings, an independent numerical check, and list of checks actually executed versus planned.
10. Explain what remains impossible to infer (population served, journey times, confirmed facility existence, intervention impact) and what authorized data and validation would be needed for real decisions.
11. Suggested deliverables: README.md; synthetic data table; methods.md; QGIS project if actually executed; map PDF if actually exported; limitations.md; source/permission notes and QA sheet. Do not claim these files already exist in repository.

## 5. Practise with the instructor

Compute ideal buffer ratio from 100m to 150m: squared radius ratio (150/100)^2=2.25. State that unique coverage after unions and clipping cannot be determined from radii alone.

## 6. Try independently

Design a second imaginary four-centre project comparing 200m and 300m radius coverage. Produce an independent data dictionary, conceptual data-flow, quality gate, sensitivity ratio and accessible caption, then document any actual GIS run.

**Turn in:** Your own explanation in Markdown or an accessible paper route, the input values, checkable outcome, source/CRS metadata and truthful execution status.

## 7. Worked solution

300m circle/200m circle isolated area ratio=(300/200)^2=2.25. Without real geometry, no legitimate numerical union or clipped study area can be reported. A simulated map must be labelled simulated.

**Self-check:** Match units and source claims to input evidence. Distinguish simulated exercises from software execution or field verification.

## 8. Common problems and recovery

CRS lacks units → stop metric analysis. Sum of buffers double-counts → union. Missing source files → cannot reproduce. Real map claimed from invented sites → clearly label synthetic. Poor valid-image coverage → no defensible remote-sensing summary.

## 9. Five review questions with answers

1. 150m/100m area ratio? 2.25. 2. Does an exported map prove correct field data? No. 3. Is a point buffer walking-time isochrone? No. 4. What proves reproducibility? Data/method/versions plus a clean rerun. 5. If source unknown? Do not claim verified result.

## 10. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Problem, ethics and source verification | 15 |
| Geometry, CRS and reproducibility | 20 |
| Spatial processing and independent cross-check | 20 |
| Sensitivity/uncertainty and truthful claims | 15 |
| Map accessibility, legend and communication | 15 |
| Evidence records and limitations | 15 |
| **Total** | **100** |

**Suggested capstone threshold:** 80/100 with no critical safety or fabricated-verification failures.

## 11. Offline and accessibility option

Use a large-print paper map, labelled non-colour-dependent symbols, numeric worksheets and a screen-reader-friendly written interpretation. Conceptual success on paper is **not** proof of using QGIS, GNSS or satellite processing software.

## 12. Read next and references

**Previous:** [GEO01](GEO01.md), [GEO02](GEO02.md), [GEO03](GEO03.md), [GEO04](GEO04.md), [GEO05](GEO05.md), [GEO06](GEO06.md)  
**Next:** [GEO-T01](GEO-T01.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guide:** QGIS layouts: https://documentation.qgis.org/3.44/en/docs/user_manual/print_layout/create_output.html

**Verification boundary:** Independent beginner walkthrough and computer lab execution have not yet occurred. Examples explicitly identified as synthetic do not describe verified Nigerian facilities or measured environmental conditions.
