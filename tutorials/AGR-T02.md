# AGR-T02: QGIS: Import Fictional Crop Coordinates and Design a Map

**Module ID:** AGR-T02  
**Track / level:** Agricultural Technology and Digital Extension · Level 4 tool lab  
**Prerequisites:** [AGR01](AGR01.md), [GEO01](GEO01.md), [GEO03](GEO03.md)  
**Expected achievement:** Perform a controlled task on fictional material and produce a checkable outcome, or label it a paper simulation if unable to operate tool.  
**Estimated time:** 4–6 hours including independent project  
**Primary tool:** QGIS desktop and synthetic CSV  
**Access:** Named product may require a capable device, permission or supported app build; use described offline/paper route if unavailable.  
**Last verified tool run:** Not run in this authoring session.  
**Quality stage:** Authored Markdown awaiting technical and novice classroom review.

## 1. Start with a result anyone can understand

Expected three fake point records near coordinates 7.10–7.15 longitude and 9.20–9.25 latitude in an EPSG:4326 layer; no actual farms verified.

A tool is valuable only if a beginner can explain why they used it, safely complete the task and inspect the result. This exercise is not a claim that the current vendor interface was tested.

## 2. Objectives

- Explain when this particular tool is helpful and what problems it cannot solve.
- Prepare a safe training input, operate or logically simulate the tool step by step.
- Identify the right result, a common error and a safe recovery.
- Repeat on a changed example without relying on the teacher's output.

**Prerequisite recovery:** [AGR01](AGR01.md), [GEO01](GEO01.md), [GEO03](GEO03.md).

## 3. Process diagram

~~~mermaid
flowchart LR
  A["Confirm owner approval"]
  B["Prepare synthetic practice material"]
  C["Open specified tool"]
  D["Run guided task"]
  E["Inspect failure and result"]
  F["Document, revise, and assess"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text alternative:** 1. Confirm owner approval; 2. Prepare synthetic practice material; 3. Open specified tool; 4. Run guided task; 5. Inspect failure and result; 6. Document, revise, and assess. For offline assessment draw these six boxes and annotate what the learner should actually see at each point.

## 4. Words worth learning

| Term | Meaning for a novice | Example |
| --- | --- | --- |
| Practice record | Invented item to avoid exposing personal data | P01 |
| Input | Information a tool receives | Sample document, image or field |
| Output | Result shown or stored | Map, speech, response or model prediction |
| Validation | A check for mistakes | Required field has a name |
| Permission | Approved right to take action | Own device or instructor account |
| Evidence | What was really seen or produced | A saved file and dated status |
| Limitation | Boundary of what result proves | Toy data does not generalize |

## 5. Guided activity: exact beginner actions

**Use:** QGIS desktop and synthetic CSV. Verify that the user owns or may operate the device/account, and protect personal information before beginning.

1. Create CSV code longitude latitude crop with P01 7.10 9.20 maize, P02 7.12 9.22 rice, P03 7.15 9.25 cowpea.

2. Start blank QGIS project and save in owned practice folder.

3. Add Delimited Text layer from CSV.

4. Assign X=longitude Y=latitude and geographic layer CRS EPSG:4326.

5. Zoom to layer and check all three code labels present.

6. If features off-map check comma delimiter field order data type and CRS before proceeding.

7. Style crop symbols and labels with accessible legend.

8. Create print layout with title 'Synthetic Practice Points' and provenance note.

9. Reopen PDF/image export if generated and verify no clipping.

10. Explain why degrees cannot be used directly as metres for area/distance analysis. **Checkpoint:** Record PASS, FAIL, SIMULATED or NOT RUN honestly.

## 6. Guided answer and result inspection

Expected three fake point records near coordinates 7.10–7.15 longitude and 9.20–9.25 latitude in an EPSG:4326 layer; no actual farms verified.

| Stage | Expected check | Evidence |
| --- | --- | --- |
| Prerequisites | Tool and owner permissions known | Recorded version / NOT RUN |
| Input | Fictional, correctly formatted, permitted | Validated rows / files |
| Process | Expected sequence and branches | PASS / FAIL / SIMULATED |
| Output | Matches worked expectation | Observed or NOT RUN |
| Recovery | Issue diagnosed without exposing information | Explain correction |

A generated screenshot, badge or warning cannot replace observation and independent human assessment of accessibility, location data or machine learning quality.

## 7. Independent exercise

Create second map of three invented stations S01–S03 with different coordinates, data source note and accessible legend.

**Deliver:** Original input (if permitted), result or paper-equivalent diagram, actual tool/version record if observed, independent changed-data output, one intentional wrong case, recovery, and clear conclusion. Be explicit when you did not have access to named software.

## 8. Model answer and common mistakes

**Checking guide:** Expected three fake point records near coordinates 7.10–7.15 longitude and 9.20–9.25 latitude in an EPSG:4326 layer; no actual farms verified. For the independent work, identify the right field/label/condition, verify the actual resulting data and document any uncertainty before claiming success.

**Frequent mistakes:** assuming a suggested workflow is an observed software test; confusing missing and zero data; ignoring device permissions; using private records; and failing to retest after a change. **Recovery:** Preserve original inputs, narrow the failing step, compare official help for actual version, retry only with sample data and mark unsupported action NOT RUN.

**Privacy, safety and data rights:** Locations are fictional, not field-verified. Protect real farm identifiers and use appropriate projected CRS for metric analysis.

## 9. Five knowledge checks with answers

1. **What is the main result?** A small verifiable practice artifact described above.
2. **May you use another person's device without authorization?** No.
3. **Is a tool's success notice always enough evidence?** No; verify actual data/output and relevant limitations.
4. **What if a menu option does not exist?** Check official version-specific instructions and note not performed rather than inventing the action.
5. **Why a different independent example?** It demonstrates transfer beyond copying sample steps.

## 10. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Can explain tool and target output | 5 |
| Appropriately prepares and safeguards input | 5 |
| Follows clear steps and verifies output | 5 |
| Solves independent variation | 5 |
| Troubleshoots and respects permissions | 5 |
| Preserves correct, reproducible evidence | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 without unsafe access. Paper-only performance can receive concept credit but not verified software-operation credit.

## 11. Accessibility, offline and alternative route

Provide large-font screenshots only when permitted and necessary, short instructions, labels rather than color alone, text descriptions for visuals and a printable dataset. Software may be inaccessible on phone-only hardware or blocked by account policy. The learner can work through the input-output model on paper, then return for a supervised actual-device skills check later.

## 12. Reference, next lesson and verification boundary

**Official documentation:** https://docs.qgis.org/latest/en/docs/user_manual/working_with_vector/supported_data.html  
**Next:** [AGR-T03](AGR-T03.md)  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) and [TODO](../TODO.md).

**Release note:** Written teaching material exists; no third-party account, device or actual accessibility/field/AI model tool was operated or certified here.
