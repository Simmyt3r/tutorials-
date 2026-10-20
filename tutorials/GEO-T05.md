# GEO-T05: Copernicus Browser: Sentinel-2 Imagery, Cloud Quality and NDVI

**Module ID:** GEO-T05  
**Track/level:** GEO tool lab, L4  
**Prerequisites:** [GEO05](GEO05.md), [GEO01](GEO01.md)  
**Tool/access:** Browser at browser.dataspace.copernicus.eu; Internet and eligible sign-in if required; not offline.  
**Time:** 3–5 hours including independent attempt  
**Outcome:** Create and check a defensible, synthetic spatial result.  
**Status:** Authored only; hands-on software and novice classroom validation pending.  
**Safety:** Use fictitious locations or authorized permitted data; no exposure of sensitive sites, production databases, passwords or unsubstantiated scientific claims.

## 1. Purpose and expected result

The learner will open a single named tool, execute or simulate a controlled task, verify the saved output, explain what it can and cannot prove, and record failures honestly.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Define public AOI]-->B[Search Sentinel-2 L2A]
 B-->C[Choose dates and cloud filter]
 C-->D[Inspect true colour and NDVI]
 D-->E{Enough clear pixels?}
 E-->|No|F[Insufficient observation]
 E-->|Yes|G[Qualified comparison]
~~~

**Text alternative:** Begin with authorized inputs and tool setup, process data, verify outcome and abstain if data or quality is inadequate.

## 3. Vocabulary

AOI = area of interest; L2A = surface reflectance product; B04 = red; B08 = near infrared; NDVI = (B08−B04)/(B08+B04); NoData = missing/invalid.

## 4. First guided practical

1. Open the official Copernicus Browser from the provider site in a permitted account. Search within a small non-sensitive public area, not anyone's home or confidential site.
2. Select Sentinel-2 L2A if available. Pick a narrow date window and scene cloud-cover filter. Write down exact dataset, date window, processing level and location extent.
3. Execute Search/Visualize and inspect returned acquisition dates and scene IDs. Absence of scenes does not imply vegetation loss; it means you cannot perform this comparison.
4. View True Color and identify possible clouds and shadows. Then select a built-in NDVI visualization where supported. Record colour legend and range. Colours are a display transformation, not an independent result.
5. Compare imagery from two appropriately matched seasonal windows. Do not use one wet-season image and one dry-season image as automatic evidence of land clearing.
6. Cloud percentage for a whole scene is not the fraction of valid pixels inside your tiny AOI. Record quality for the AOI, mask cloud/shadow/NoData and require usable paired pixels before a change statistic.
7. Paper worked data: invented date A has red=.20, NIR=.60, NDVI=.50. Invented date B has red=.25, NIR=.55, NDVI=.375. ΔNDVI=−.125, but no cause can be inferred from these made-up values.
8. If 45 of 100 pixels are clear under a declared minimum 60%, report INSUFFICIENT OBSERVATION. Do not replace the remaining 55 with zeros.
9. Save only permitted share links, dates and citations. Avoid claims of real satellite analysis if access or image processing was not actually completed.

## 5. Guided repeat

Why can whole-scene cloud cover be 10% while a tiny selected AOI is covered by cloud? Clouds may cluster over the AOI.

## 6. Independent assignment

Write a two-date Sentinel-2 investigation protocol including area, product, date filters, acquisition metadata, cloud masks and a stop rule. If a permitted account is available, record actual scene IDs; otherwise label simulation only.

**Hand in:** Safe source files or code, method and output if actually executed. If not executed, a clearly labelled paper simulation and test plan.

## 7. Worked answer

NDVI change example −.125 is a fabricated calculation, not an environmental finding. With valid 45% below required 60%, no definitive change summary.

## 8. Common issues and recovery

No scenes → broaden search transparently; cloud filter passed but AOI clouded → local mask; stretched legend inconsistent → use common range; missing results → abstain, never invent.

## 9. Knowledge check with answers

Red band? B04. NIR? B08. NDVI of .6/.2? .5. Does image cloud % equal AOI clear %? No. Failure of quality threshold? Withhold summary.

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

**Next:** [GEO-T06](GEO-T06.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official source:** https://documentation.dataspace.copernicus.eu/Applications/Browser.html

**Editorial boundary:** Written content is not a claim of installation, live account verification, external image acquisition or real learner testing.
