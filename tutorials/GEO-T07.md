# GEO-T07: Google Earth Engine Code Editor: A Safe First NDVI Script

**Module ID:** GEO-T07  
**Track/level:** GEO tool lab, L4  
**Prerequisites:** [GEO05](GEO05.md), [F07](F07.md)  
**Tool/access:** Eligible Earth Engine account and registered Cloud project; noncommercial and commercial terms differ; Code Editor requires internet.  
**Time:** 3–5 hours including independent attempt  
**Outcome:** Create and check a defensible, synthetic spatial result.  
**Status:** Authored only; hands-on software and novice classroom validation pending.  
**Safety:** Use fictitious locations or authorized permitted data; no exposure of sensitive sites, production databases, passwords or unsubstantiated scientific claims.

## 1. Purpose and expected result

The learner will open a single named tool, execute or simulate a controlled task, verify the saved output, explain what it can and cannot prove, and record failures honestly.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Authorized account and project]-->B[Define small area]
 B-->C[Search Sentinel-2 collection]
 C-->D[Inspect count and scene metadata]
 D-->E[Check masks and quality]
 E-->F{Valid observation?}
 F-->|No|G[No result]
 F-->|Yes|H[Calculate NDVI and document]
~~~

**Text alternative:** Begin with authorized inputs and tool setup, process data, verify outcome and abstain if data or quality is inadequate.

## 3. Vocabulary

Code Editor = browser IDE; ImageCollection = dated images; AOI = area of interest; cloud project = authorization/billing/resource scope; NDVI = normalized difference B08/B04.

## 4. First guided practical

1. Review the official Earth Engine Code Editor quickstart. A Google Cloud project registered for the relevant Earth Engine use and authorization are required; noncommercial eligibility does not automatically cover business projects.
2. If eligible visit code.earthengine.google.com, select your approved Cloud project in the UI and locate Script, Console, Inspector and Map. Never insert secret keys in shared source.
3. Paste this practice script with **fictional AOI**, not field measurements:

~~~javascript
var aoi = ee.Geometry.Rectangle([8.50, 7.20, 8.52, 7.22]);
var scenes = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
  .filterBounds(aoi)
  .filterDate('2025-01-01', '2025-02-01')
  .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 30));
print('Scene count, not clear-pixel count', scenes.size());
Map.centerObject(aoi, 12);
Map.addLayer(aoi, {color:'yellow'}, 'Practice rectangle');
~~~

4. Click Run. Check scene count. If zero, do not run a follow-on first-image workflow; adjust search dates with a logged reason. The rectangle is synthetic and no actual data outcome is guaranteed.
5. Inspect acquisition date, chosen scene and source band descriptions. Where valid imagery exists, normalizedDifference(['B8','B4']) computes an illustrative index, but this does not automatically mask clouds and shadows or validate geographic change.
6. Add quality masking using product-appropriate guidance; compute local valid-pixel fraction before releasing any AOI average. The scene metadata CLOUDY_PIXEL_PERCENTAGE is not itself that local fraction.
7. Label an NDVI layer with explicit limits and note processing level, scale/offset issues, scene date and caveats. Do not assert field-verified vegetation or settlement change from one image.
8. Save script within permitted project and record actual Code Editor run evidence separately from the provided sample. Never publish account tokens or a private project identifier.
9. Without approved access, analyse code line-by-line on paper and mark execution pending.

## 5. Guided repeat

Suppose scene count prints 0. Correct action: document no matched scenes and choose another permitted date or study design. Never claim a median NDVI was returned.

## 6. Independent assignment

Design an Earth Engine script for another tiny invented AOI that prints number of Sentinel-2 scenes, requires at least one real scene to continue, and records why B08/B04 alone is not cloud-corrected vegetation change.

**Hand in:** Safe source files or code, method and output if actually executed. If not executed, a clearly labelled paper simulation and test plan.

## 7. Worked answer

Passing conceptual response checks project/eligibility, nonempty collection, local mask, recorded scene date and honest limits. An unexecuted script is authored, not a verified analysis.

## 8. Common issues and recovery

No permission → check account/project registration; 0 scenes → review date/coverage; result distorted → inspect masks and scaling; runtime/quota issue → simplify permitted lab or stop.

## 9. Knowledge check with answers

Does Code Editor need authorized project? Yes. What is B8? NIR. B4? Red. Does scene cloud metadata equal local validity? No. Zero images? Stop.

## 10. Assessment (30 points)

| Criterion | Points |
| --- | ---: |
| Correct starting conditions and definitions | 5 |
| Guided steps or honest simulation | 5 |
| Independent new-data task | 5 |
| Output and numerical checks | 5 |
| Error recovery and limitations | 5 |
| Privacy, accessibility and communication | 5 |
| **Total** | **30** |

Suggested mastery 24/30. A paper-only exercise cannot establish operational fluency with the named software.

## 11. Offline/accessible route

Print the code/steps and calculate example values manually. Include this diagram's text alternative, distinguish figures with text rather than colour alone, and allow adapted input methods. Label offline work simulated; return to supervised tools later.

## 12. Further learning

**Next:** [GEO-T08](GEO-T08.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official source:** https://developers.google.com/earth-engine/guides/quickstart_javascript

**Editorial boundary:** Written content is not a claim of installation, live account verification, external image acquisition or real learner testing.
