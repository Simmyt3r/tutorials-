# AGR03: GIS, Weather and Satellite Data Awareness — Use Location Evidence Without Pretending It Is Ground Truth

**Module ID:** AGR03  
**Field / stage:** AGR · Agricultural Technology and Digital Extension  
**Prerequisites:** [AGR02](AGR02.md), [E10](E10.md) and [F04](F04.md)  
**Outcome:** Interpret a simple farm map, weather summary and vegetation-index observation while stating spatial, cloud and ground-validation limitations.  
**Estimated time:** 2–3 hours plus independent practice  
**Tools/access:** Tutor-provided map/weather/satellite cards; optional public map or Copernicus examples.  
**Safety/ethics:** Use fictional or public/authorized coordinates. Do not expose vulnerable households or exact sensitive farm assets unnecessarily.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> Satellite imagery is impressive, but orbiting hundreds of kilometres above the field has not granted it permission to know why one leaf is yellow.

## 1. Why this matters

Geospatial, weather and satellite data can support agricultural decisions, but resolution, cloud, timing and local ground conditions limit what remote evidence alone can establish.

## 2. Learning objectives

1. Read a simple farm/plot map.
2. Distinguish weather observation from forecast.
3. Explain satellite revisit/resolution conceptually.
4. Explain NDVI conceptually.
5. Recognize cloud/clear-pixel problems.
6. Require local validation before high-impact conclusions.

## 3. Core model

~~~mermaid
flowchart LR
    Need[Need or question] --> Evidence[Gather evidence]
    Evidence --> Action[Choose a safe action]
    Action --> Check[Check result]
    Check --> Improve[Improve or escalate]
~~~

**Text alternative:** Start with a real need or question, gather relevant evidence, choose a safe action, check the result, then improve the approach or escalate when expert support is needed.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| GIS | System for working with location-linked information. |
| Forecast | Prediction of future weather, with uncertainty. |
| Remote sensing | Observing Earth from sensors at a distance. |
| Resolution | Level of spatial/temporal detail represented. |
| NDVI | Vegetation index using red and near-infrared reflectance; a proxy, not a diagnosis. |
| Cloud mask | Method indicating/removing cloud-contaminated pixels. |

## 5. Core ideas

### 1. Location

Maps organize fields, roads, water and services, but coordinate precision/source should be stated.

### 2. Weather

A forecast informs planning but can be wrong; update near the decision time.

### 3. Satellite imagery

Different satellites have different revisit intervals and spatial resolution.

### 4. NDVI

Higher/lower vegetation index can reflect vegetation vigor/cover differences, but many causes are possible.

### 5. Clouds

Scene-level cloud metadata can be misleading for a small field; cloud conditions over the actual AOI matter.

### 6. Ground truth

Farm visits, farmer observations and extension expertise remain essential for interpreting remote patterns.

## 6. Guided activity: interpret a fictional field observation

1. Inspect a fictional field polygon and nearby water/road layers.
2. Read a 3-day weather forecast with stated uncertainty.
3. Compare two synthetic NDVI values across dates.
4. Check the supplied clear-pixel/cloud note.
5. State only the observable pattern.
6. List four possible explanations.
7. Choose what local observation would help distinguish them.
8. Write a cautious advisory note.

### Expected evidence

The learner says vegetation index changed rather than diagnosing drought/disease from NDVI alone.

## 7. Repeat with a different example

Use a second field with a cloud-contaminated comparison and decide whether the analysis should be withheld.

## 8. Independent task: farm evidence brief

Create a one-page interpretation of a tutor-provided map, forecast and satellite summary for a fictional farm.

### Deliverables
- Map observation.
- Weather interpretation.
- Satellite/NDVI observation.
- Cloud/quality note.
- Ground-validation plan.
- Cautious conclusion.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Attempt or recommendation] --> Verify{Evidence sufficient?}
    Verify -->|No| More[Gather better data, source or expert input]
    More --> Verify
    Verify -->|Yes| Do[Proceed within scope]
    Do --> Result{Result acceptable?}
    Result -->|No| Escalate[Correct, document or escalate]
    Result -->|Yes| Record[Record evidence and limitations]
~~~

**Text alternative:** Do not proceed on weak evidence. Gather better data or expert input, act within scope, then correct or escalate when the result is unacceptable and document limitations even when it succeeds.

## 10. Model answer / checking guidance

A strong conclusion clearly separates remote observation from agricultural cause and rejects poor-quality imagery rather than treating missing evidence as zero change.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| NDVI = crop health diagnosis | Treat as proxy. |
| Forecast = certainty | State uncertainty. |
| Scene cloud percentage assumed field-clear | Check AOI/clear pixels. |
| Exact coordinate shared unnecessarily | Generalize where needed. |
| No field verification | Plan it. |

## 12. Accessibility, inclusion and offline alternatives

Provide map text descriptions, data tables and local-language explanations. Visual map interpretation can be demonstrated through structured verbal/spatial descriptions.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Map reasoning | 5 |
| Weather uncertainty | 5 |
| Satellite/NDVI concepts | 5 |
| Quality/cloud handling | 5 |
| Ground validation | 5 |
| Independent brief | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner turns NDVI or forecast data into a certain disease/yield/treatment claim without local evidence.

## 14. Quick review
1. What is GIS?
2. Forecast versus observation?
3. What is NDVI?
4. Why do clouds matter?
5. What is ground validation?
6. Why can exact coordinates be sensitive?

## 15. Current official references
- Copernicus Data Space documentation/FAQ: https://documentation.dataspace.copernicus.eu/FAQ.html
- FAO Agro-informatics: https://www.fao.org/agroinformatics/en
- FAO Digital Services Portfolio publications: https://www.fao.org/digital-services/resources/publications/

## 16. Next step

**Previous / related:** [AGR02: Digital Farm Records](AGR02.md)  
**Next:** [AGR04: Image Collection, Labelling and Expert Verification](AGR04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, model guidance, troubleshooting, accessibility/offline alternatives and a 30-point rubric. Live learner/user validation remains pending.