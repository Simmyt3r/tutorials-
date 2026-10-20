# GEO06: Accessible Map Storytelling, Consent and Uncertainty

**Module ID:** GEO06  
**Track:** GEO, Geographic Information Systems and Remote Sensing, L4  
**Prerequisites:** [GEO05](GEO05.md), [F12](F12.md)  
**Estimated time:** 3–5 hours  
**Tools:** Paper/Markdown first; QGIS desktop or public imagery only where expressly required.  
**Safety:** Synthetic data only; no unauthorized location collection or sensitive public pins.  
**Status:** Authored Markdown; actual beginner classroom, software-version and external dataset testing pending.

## 1. Purpose and finished result

An attractive map can still mislead. Percentages with tiny denominators, exact household points and unexplained blanks conceal uncertainty and can endanger real individuals.

**You will produce:** An independently checkable explanation and safe practical output.

## 2. Workflow and diagram

~~~mermaid
flowchart TD
 A[Specify question and audience] --> B[Verify source date and permission]
 B --> C[Select honest categories]
 C --> D[Show counts and denominators]
 D --> E[Check privacy and accessibility]
 E --> F[Publish qualified text and map]
~~~

**Text alternative:** Follow arrows through source definition, data handling, checks, and a final clearly qualified map or result. If checks fail, stop rather than invent missing observations.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Choropleth | Regions shaded by measure | Percent range by fictional ward |
| Denominator | Total underlying count | 12 of 40 |
| Data provenance | Where and when values came from | Collected source record |
| Aggregation | Combine observations by area | Ward-level summary |
| Alternative text | Written information equivalent | Description of rates per ward |

## 4. Guided learning exercise

1. Define a fictional question about access to a training centre. Invent two aggregate wards: A has 12 positive responses among 40; B has 9 among 20.
2. Calculate A = 12/40×100=30%; B = 9/20×100=45%. Yet ward A has more reported cases (12 vs 9). Explain that rate and absolute count answer different questions.
3. Choose bins with explicit limits, such as 0–25%, >25–40%, >40–60%, and label each bin in a legend. Choose distinguishable patterns/text, not colour alone.
4. State data provenance: entirely invented, 60 fictional returned questionnaires, no population sampling or valid inference. Do not call these official area-level indicators.
5. Display sample sizes (n=40, n=20) and separately mark missing or not-assessed areas; missing is not the same as zero.
6. Avoid posting exact household locations. Consider disclosure even from low-count regional data and apply suppression/generalization as required by project policy.
7. Write alternative text: Ward A 12/40=30%; Ward B 9/20=45%; observed made-up sample counts are not population-level estimates. Include date, legend, source and limits.
8. Have another person critique whether the map claims any unsupported trend or suggests that high percentage always means more affected individuals.

## 5. Practise with the instructor

Fictional Ward C 1 of 2 reports an issue (50%). Explain why n=2 makes the percentage fragile and why exposing respondents may be harmful.

## 6. Try independently

Create imaginary districts X=8/40, Y=18/60 and Z=4/10. Calculate rates, devise honest legend, add alt text, sampling caveat, confidentiality plan and next information-gathering recommendation.

**Turn in:** Your own explanation in Markdown or an accessible paper route, the input values, checkable outcome, source/CRS metadata and truthful execution status.

## 7. Worked solution

X=20%, Y=30%, Z=40%. Absolute counts are 8,18,4. A higher percentage does not imply more affected persons. Results are synthetic and cannot set public policy.

**Self-check:** Match units and source claims to input evidence. Distinguish simulated exercises from software execution or field verification.

## 8. Common problems and recovery

Map without denominators → include counts and n. Only red/green distinctions → add labels/shapes. Household pins exposed → aggregate or suppress. A missing ward shown as zero → use distinct missing category. Unknown source/date → withhold unsupported claim.

## 9. Five review questions with answers

1. 12/40? 30%. 2. 9/20? 45%. 3. More people in higher-rate ward? Not necessarily. 4. Why alternative text? Accessibility and clarity. 5. What limits inference? Invented, non-representative data.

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

**Previous:** [GEO05](GEO05.md), [F12](F12.md)  
**Next:** [GEO-C](GEO-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guide:** WCAG non-text content: https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html

**Verification boundary:** Independent beginner walkthrough and computer lab execution have not yet occurred. Examples explicitly identified as synthetic do not describe verified Nigerian facilities or measured environmental conditions.
