# GEO-T06: QGIS Raster Calculator: NDVI and Missing-Value Safety

**Module ID:** GEO-T06  
**Track/level:** GEO tool lab, L4  
**Prerequisites:** [GEO05](GEO05.md), [GEO-T03](GEO-T03.md)  
**Tool/access:** QGIS desktop and synthetic red/NIR GeoTIFF rasters on identical grids. Printed cell-table route available.  
**Time:** 3–5 hours including independent attempt  
**Outcome:** Create and check a defensible, synthetic spatial result.  
**Status:** Authored only; hands-on software and novice classroom validation pending.  
**Safety:** Use fictitious locations or authorized permitted data; no exposure of sensitive sites, production databases, passwords or unsubstantiated scientific claims.

## 1. Purpose and expected result

The learner will open a single named tool, execute or simulate a controlled task, verify the saved output, explain what it can and cannot prove, and record failures honestly.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Two matching red and NIR grids]-->B[Check CRS extent and NoData]
 B-->C[NDVI calculation]
 C-->D[Mask denominator zero]
 D-->E[Identify cells]
 E-->F[Export labelled result]
~~~

**Text alternative:** Begin with authorized inputs and tool setup, process data, verify outcome and abstain if data or quality is inadequate.

## 3. Vocabulary

Raster = numerical pixel grid; Band = a measured channel; NDVI = (NIR−red)/(NIR+red); NoData = invalid pixels; resampling = placing values on a new pixel grid.

## 4. First guided practical

1. Write invented 4-cell inputs: A red=.20 NIR=.60, B red=.30 NIR=.30, C red=.70 NIR=.10, D red=0 NIR=0.
2. Compute manually A=.50, B=0, C=−.75 and D=undefined. Never label 0/0 as vegetation index 0.
3. Obtain or create two instructor-approved synthetic raster bands red.tif and nir.tif. Load with Layer → Add Raster Layer. Verify common CRS, pixel size, extent and alignment, plus any NoData rules. If they differ, align using a documented process, not a silent overlay.
4. Open Raster Calculator (Raster menu or Processing Toolbox varies by QGIS version). Choose the exact band labels listed; use the expression ("nir@1" - "red@1") / ("nir@1" + "red@1") with your actual layer names. The quotes here are formula syntax, not proof it ran.
5. Avoid divide-by-zero: use an appropriate expression mask or prebuilt validity mask; exact syntax differs by QGIS raster-calculator implementation. Also exclude NoData before calculating ratios.
6. Save float GeoTIFF with intended CRS and grid. Inspect numeric pixel values using Identify. The three valid example cells must match .50, 0, −.75; the fourth must be masked.
7. Style with a numeric legend. A vivid green colour is not necessarily vegetation and is not an assurance of correct input scaling.
8. Real Sentinel-2 products require band scaling/offset and cloud treatment from product metadata. Synthetic floats are already reflectance for this exercise.
9. Save test output only if actually generated; do not invent map screenshots.

## 5. Guided repeat

Change red=.10 and NIR=.50. Compute NDVI (.50−.10)/(.60)=.6667. Explain why NoData is different from zero.

## 6. Independent assignment

Compute four independent pixels: P1 .10/.50, P2 .40/.20, P3 .20/.20, P4 0/0 (listed red/NIR). Report values and demonstrate exclusion of undefined if actual raster tools accessible.

**Hand in:** Safe source files or code, method and output if actually executed. If not executed, a clearly labelled paper simulation and test plan.

## 7. Worked answer

P1=.6667, P2=−.3333, P3=0, P4 undefined/NoData. Raster must show those numeric cells and correct spatial alignment, not only colour.

## 8. Common issues and recovery

Calculator cannot find band → use selected layer names; shape mismatch → align grid; divide by zero → mask; extreme nonsense → inspect scaling and input band order.

## 9. Knowledge check with answers

NDVI formula? (NIR−red)/(NIR+red). A result? .5. 0/0 means? Undefined. Cloud as zero? Incorrect. Should identical grid be confirmed? Yes.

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

**Next:** [GEO-T07](GEO-T07.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official source:** https://documentation.qgis.org/testing/en/docs/training_manual/processing/no_data.html

**Editorial boundary:** Written content is not a claim of installation, live account verification, external image acquisition or real learner testing.
