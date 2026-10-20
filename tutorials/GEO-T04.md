# GEO-T04: QGIS Processing: Buffer, Dissolve, Clip and Check Areas

**Module ID:** GEO-T04  
**Track/level:** GEO tool lab, L4  
**Prerequisites:** [GEO04](GEO04.md), [GEO-T03](GEO-T03.md)  
**Tool/access:** QGIS Desktop; install via qgis.org; use invented sites and projected metre coordinates only.  
**Time:** 3–5 hours including independent attempt  
**Outcome:** Create and check a defensible, synthetic spatial result.  
**Status:** Authored only; hands-on software and novice classroom validation pending.  
**Safety:** Use fictitious locations or authorized permitted data; no exposure of sensitive sites, production databases, passwords or unsubstantiated scientific claims.

## 1. Purpose and expected result

The learner will open a single named tool, execute or simulate a controlled task, verify the saved output, explain what it can and cannot prove, and record failures honestly.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Projected points]-->B[Validate metre CRS]
 B-->C[100m buffers]
 C-->D[Dissolve overlap]
 D-->E[Clip study boundary]
 E-->F[Check area and export]
~~~

**Text alternative:** Begin with authorized inputs and tool setup, process data, verify outcome and abstain if data or quality is inadequate.

## 3. Vocabulary

Buffer = area within distance; Dissolve = merge overlapping polygon boundaries; Clip = retain portion inside study polygon; CRS = coordinate system; GeoPackage = saved .gpkg file.

## 4. First guided practical

1. Open QGIS with the invented three-site CSV from GEO-T03. Its EPSG:4326 coordinates use degrees: NEVER type 100 and assume metres.
2. Using Reproject Layer or Save Features As, choose an appropriate local projected metre-based CRS. Record the actual EPSG code and confirm its map units are metres. A display CRS alone does not convert underlying geometry.
3. On a disposable new polygon layer using that same CRS, create one imaginary study boundary enclosing part of the sites. Save sources as GeoPackage.
4. Open Processing Toolbox and search Buffer. Input: reprojected points; distance: 100; units: metres; save separate_buffers.gpkg with Dissolve disabled. Record segments settings; polygonized circles approximate curves.
5. Check output feature count and IDs. Then run Dissolve on the buffer layer into dissolved_buffers.gpkg. Count the combined non-overlapping area only once.
6. Run Clip with dissolved buffers as input and the study polygon as overlay; save clipped_buffers.gpkg. Invalid geometries or misaligned CRSs must be fixed before a claim.
7. Calculate polygon areas using a documented planar/ellipsoidal method. Divide square metres by 10,000 to express hectares. Ideal area of a single 100m-radius circle = 31,415.93 square metres = 3.1416 hectares.
8. The clipped union cannot exceed the original unique buffer union under consistent valid geometry/area method. Save project (.qgz), GeoPackages, steps and actual figures only if software executed.
9. Describe why straight-line 100m coverage is not walking time, road access or population served.

## 5. Guided repeat

Two imagined circles radius 100m have centres 150m apart. They overlap because 150<200. The sum 6.2832ha overstates unique area.

## 6. Independent assignment

Using three other fictional points, create 75m buffers, dissolve, clip and document result area, units, input/output counts, source CRS and processing settings. Do not fabricate computed clipped union when only using a paper plan.

**Hand in:** Safe source files or code, method and output if actually executed. If not executed, a clearly labelled paper simulation and test plan.

## 7. Worked answer

Single 75m ideal circle = π×5625 ≈17,671.46m². No exact combined clipped area can be known without actual geometry.

## 8. Common issues and recovery

Buffer in degrees → reproject; double counting → dissolve; empty Clip → check projections and intersections; output lost → save GeoPackage; implausible units → inspect CRS.

## 9. Knowledge check with answers

Which units matter for buffer? Metres when claimed metres. What is dissolve? Merge overlaps. 2 ha in m²? 20,000. Is 100m radius circle 100m walking access? No. Why save CRS? Reproducibility.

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

**Next:** [GEO-T05](GEO-T05.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official source:** https://documentation.qgis.org/3.44/en/docs/user_manual/processing_algs/

**Editorial boundary:** Written content is not a claim of installation, live account verification, external image acquisition or real learner testing.
