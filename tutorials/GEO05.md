# GEO05: Sentinel-2, NDVI, Clouds and Reliable Change Analysis

**Module ID:** GEO05  
**Track:** GEO, Geographic Information Systems and Remote Sensing, L4  
**Prerequisites:** [GEO04](GEO04.md), [F04](F04.md)  
**Estimated time:** 3–5 hours  
**Tools:** Paper/Markdown first; QGIS desktop or public imagery only where expressly required.  
**Safety:** Synthetic data only; no unauthorized location collection or sensitive public pins.  
**Status:** Authored Markdown; actual beginner classroom, software-version and external dataset testing pending.

## 1. Purpose and finished result

Different seasons, clouds, data gaps and different viewing conditions can make satellite images look different without proving a particular land-cover transition. This lesson requires quality checks before releasing change claims.

**You will produce:** An independently checkable explanation and safe practical output.

## 2. Workflow and diagram

~~~mermaid
flowchart TD
 A[Choose comparable dates and area] --> B[Check spectral bands and reflectance]
 B --> C[Mask cloud shadow and NoData]
 C --> D[Align valid pixels]
 D --> E[Compute NDVI baseline and comparison]
 E --> F{Quality threshold met}
 F -->|No| G[Report insufficient usable observations]
 F -->|Yes| H[Report delta with uncertainty]
~~~

**Text alternative:** Follow arrows through source definition, data handling, checks, and a final clearly qualified map or result. If checks fail, stop rather than invent missing observations.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Red | Visible red reflectance | Sentinel-2 B04 |
| NIR | Near-infrared reflectance | Sentinel-2 B08 |
| NDVI | Normalized difference vegetation index | (NIR-Red)/(NIR+Red) |
| L2A | Atmospheric-corrected surface-reflectance product | Sentinel-2 processing level |
| NoData | Missing or unusable pixel | Mask out rather than zero |
| Valid fraction | Share meeting data-quality rules | 30/100 = 30% |

## 4. Guided learning exercise

1. Start with entirely **synthetic unitless reflectance numbers**; these are not downloaded pixels. Pixel A: Red=0.20, NIR=0.60. NDVI=(0.60−0.20)/(0.60+0.20)=0.50.
2. Pixel B: Red=0.30, NIR=0.30 gives 0. Pixel C: Red=0.70, NIR=0.10 gives −0.75. NDVI alone does not uniquely identify crop, forest, settlement or cause.
3. For actual Sentinel-2 data, confirm product level, reflectance scaling and any product offsets before calculation. Red commonly B04 and NIR B08. Optical band pixel scaling and scene treatment cannot be invented or guessed.
4. Before comparing dates, record imagery IDs, acquisition timestamps, geographic grid, resolution, atmospheric product, season, AOI and boundary source. Use consistent pixel masks/cloud definitions, including shadows and NoData.
5. A synthetic baseline NDVI 0.50 and comparison 0.35 has difference 0.35−0.50=−0.15. This indicates lower index in the invented comparison only. It does not establish drought, cutting or expansion.
6. Quality gate: of 100 pixels, 30 valid pairs remain after cloud/shadow masking. If a documented minimum valid coverage rule is 60%, **do not publish a definitive change figure**. Mark insufficient observation.
7. If NIR+Red=0, mark NDVI undefined. Do not convert missing/undefined values to NDVI=0.
8. Describe independent field checks needed before interpreting apparent change and why true-colour visual changes are not a substitute for co-registered quantitative comparisons.

## 5. Practise with the instructor

For made-up pixel Red 0.10 NIR 0.50, NDVI=0.40/0.60≈0.6667. Show the fraction and units.

## 6. Try independently

Compute three fictional pixels: P1 red 0.10 NIR 0.50; P2 red 0.40 NIR 0.20; P3 red 0.20 NIR 0.20. Only 55% of valid paired pixels remain against a preregistered 60% gate. State release decision and limitations.

**Turn in:** Your own explanation in Markdown or an accessible paper route, the input values, checkable outcome, source/CRS metadata and truthful execution status.

## 7. Worked solution

P1≈0.6667; P2≈−0.3333; P3=0. With 55% valid vs 60% required the correct decision is insufficient observation; no unsupported definitive change claim.

**Self-check:** Match units and source claims to input evidence. Distinguish simulated exercises from software execution or field verification.

## 8. Common problems and recovery

Band inversion → B08 NIR minus B04 Red. Cloud and shadow included → mask and document. NoData treated as 0 → exclude. Different seasons claimed as permanent change → qualify conclusions. NDVI asserted as land-cover truth → require independent evidence.

## 9. Five review questions with answers

1. Sentinel-2 red band? B04. 2. NIR band? B08. 3. NDVI for NIR 0.60 Red 0.20? 0.50. 4. If 30% valid under 60% minimum? No usable summary. 5. Can NDVI alone prove land clearing? No.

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

**Previous:** [GEO04](GEO04.md), [F04](F04.md)  
**Next:** [GEO06](GEO06.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guide:** Copernicus Data Space documentation: https://documentation.dataspace.copernicus.eu/

**Verification boundary:** Independent beginner walkthrough and computer lab execution have not yet occurred. Examples explicitly identified as synthetic do not describe verified Nigerian facilities or measured environmental conditions.
