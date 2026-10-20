# GEO02: Responsible GPS Collection and Location Accuracy

**Module ID:** GEO02  
**Track:** GEO, Geographic Information Systems and Remote Sensing, L4  
**Prerequisites:** [GEO01](GEO01.md), [I10](I10.md)  
**Estimated time:** 3–5 hours  
**Tools:** Paper/Markdown first; QGIS desktop or public imagery only where expressly required.  
**Safety:** Synthetic data only; no unauthorized location collection or sensitive public pins.  
**Status:** Authored Markdown; actual beginner classroom, software-version and external dataset testing pending.

## 1. Purpose and finished result

A phone may display many decimals without providing survey-grade coordinates. Collecting places also creates privacy obligations. The lesson uses synthetic points only, not real people or households.

**You will produce:** An independently checkable explanation and safe practical output.

## 2. Workflow and diagram

~~~mermaid
flowchart LR
 A[Define purpose and permissions] --> B[Record point and metadata]
 B --> C[Validate coordinate ranges]
 C --> D[Review estimated uncertainty]
 D --> E[Check duplicates and independent evidence]
 E --> F[Release generalized safe map]
~~~

**Text alternative:** Follow arrows through source definition, data handling, checks, and a final clearly qualified map or result. If checks fail, stop rather than invent missing observations.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| GNSS | Position estimated from satellites | Phone fix |
| Accuracy estimate | Device-model estimate, not a guarantee | Reported 20 m |
| Metadata | How, when and why a point was observed | Date, method, CRS |
| Geocode | Coordinates derived from an address | Approximate street centroid |
| Generalization | Deliberately reduce disclosure precision | Ward-level summary |

## 4. Guided learning exercise

1. In a Markdown table set fields: point_id, latitude, longitude, CRS, source_method, observed_at, reported_accuracy_m, verification_status and public_release_level.
2. Enter three synthetic cases: A (lat 7.20, lon 8.50, uncertainty estimate 15 m); B (lat 7.21, lon 8.53, 80 m); C (lat 97.00, lon 8.50, 10 m). These are not actual sites.
3. Validate latitude -90 to +90, longitude -180 to +180. C must be rejected despite its seemingly good error radius.
4. Explain that a device estimate of 15 m is not proof of 15 m ground-truth accuracy. Even six decimal places cannot replace appropriate survey evidence.
5. Identify method limitations: GNSS can be affected by buildings/sky view; geocoding by ambiguous street addresses; manually drawn map pins by judgment.
6. Mark A plausible/unverified, B plausible/high uncertainty, C invalid. Do not fabricate a field verification.
7. For privacy-sensitive mapping, generalize or suppress exact homes and identify what policy or consent permits collection. Never upload raw personal coordinates to the public repository.
8. Design a volunteer consent script: purpose, access, retention, ability to decline or stop, and contact route. Real collection would require approvals.

## 5. Practise with the instructor

Choose between A with reported 15 m and B with reported 80 m for a verification follow-up. B is a natural priority by uncertainty alone, but both are still unverified.

## 6. Try independently

Design a hypothetical community water observation form with eight minimal fields, 3 validation rules, source and permission column, an example invalid record and a safe public aggregation plan.

**Turn in:** Your own explanation in Markdown or an accessible paper route, the input values, checkable outcome, source/CRS metadata and truthful execution status.

## 7. Worked solution

Correct answers reject lat=97, keep CRS metadata, distinguish reported device error from independent accuracy and avoid public household-level pins. Aggregate before releasing real sensitive data.

**Self-check:** Match units and source claims to input evidence. Distinguish simulated exercises from software execution or field verification.

## 8. Common problems and recovery

Out-of-range latitude → reject. Precision confused with accuracy → document method and uncertainty. Missing CRS → request metadata. Exact participant address released → remove and follow privacy-response protocol.

## 9. Five review questions with answers

1. Is 97° latitude valid? No. 2. Are 15 m reported accuracy and 15 m actual accuracy identical? No. 3. Why record CRS? Spatial interpretation. 4. Should patient/home coordinates be publicly shared? Not by default. 5. Does a precise geocode equal an observed entrance? No.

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

**Previous:** [GEO01](GEO01.md), [I10](I10.md)  
**Next:** [GEO03](GEO03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guide:** QGIS GPS guidance: https://documentation.qgis.org/3.44/en/docs/user_manual/

**Verification boundary:** Independent beginner walkthrough and computer lab execution have not yet occurred. Examples explicitly identified as synthetic do not describe verified Nigerian facilities or measured environmental conditions.
