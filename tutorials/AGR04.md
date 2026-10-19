# AGR04: Image Collection, Labelling, Model Limitations and Extension-Officer Verification

**Module ID:** AGR04  
**Field / stage:** AGR · Agricultural Technology and Digital Extension  
**Prerequisites:** [AGR03](AGR03.md), [F10](F10.md) and basic camera/file skills  
**Outcome:** Create a small lawful crop/livestock image dataset with usable labels, quality notes and an expert-verification workflow for uncertain cases.  
**Estimated time:** 2–3 hours plus independent practice  
**Tools/access:** Phone/camera or tutor-provided images, folders/spreadsheet; no model training required.  
**Safety/ethics:** Use consented/tutor-provided media. Avoid identifiable people unless necessary and consented. Do not train or deploy diagnosis claims from the tiny practice dataset.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> A folder called disease_images_final2 is not yet a dataset, regrettably.

## 1. Why this matters

Agricultural image systems depend on image quality, representative labels and expert verification. Weak labels teach models weak patterns and can create unsafe confidence.

## 2. Learning objectives

1. Define an image-collection purpose.
2. Capture useful metadata.
3. Use consistent labels.
4. Record uncertain labels.
5. Recognize dataset bias/coverage gaps.
6. Create expert-review and correction steps.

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
| Label | Target category or annotation attached to data. |
| Ground truth | Best available verified reference label. |
| Metadata | Context about the image such as date/stage/device/location class. |
| Class imbalance | Some categories have much more data than others. |
| Data leakage | Information accidentally giving away labels or contaminating evaluation. |
| Expert review | Qualified human verification of uncertain/high-impact cases. |

## 5. Core ideas

### 1. Purpose

Collect images for a defined task, such as distinguishing five crops, not a vague AI dataset.

### 2. Image quality

Lighting, blur, scale and multiple objects affect interpretation.

### 3. Metadata

Growth stage, viewpoint and source can explain variation.

### 4. Labels

Use controlled categories plus unknown/needs-review rather than forcing every image into a class.

### 5. Bias

One farm, phone, season or background may not represent the deployment environment.

### 6. Expert verification

Extension/agronomy/veterinary experts should review ambiguous or high-impact labels before those examples become trusted training/evaluation data.

## 6. Guided activity: label a 12-image fictional crop set

1. Define the collection task.
2. Create an image ID scheme.
3. Review 12 tutor-provided images.
4. Record crop/category, quality and stage where visible.
5. Mark ambiguous images needs-review instead of guessing.
6. Check class counts.
7. Identify one background/source bias.
8. Create an expert-review queue.
9. Record label corrections without deleting the original audit trail.

### Expected evidence

The dataset contains explicit uncertainty and provenance/quality notes rather than forced labels.

## 7. Repeat with a different example

Use a livestock-category set and compare privacy/consent issues.

## 8. Independent task: image-dataset card

Design a collection/label scheme for 30 future fictional field images and label a 10-image supplied subset.

### Deliverables
- Purpose/classes.
- Collection guide.
- Metadata schema.
- Labelled subset.
- Bias/coverage note.
- Expert-review workflow.
- Correction log design.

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

A strong dataset card explains what the images do not cover and how uncertain labels are resolved.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Every image forced into a class | Allow unknown/review. |
| No consent/provenance | Record source/rights. |
| All images from one background | Recognize bias. |
| Expert label silently overwrites | Keep correction history. |
| Tiny dataset called production-ready | State limits. |

## 12. Accessibility, inclusion and offline alternatives

Field collection guidance should support offline use, local-language labels and alternative input. People appearing in media need consent and privacy protection.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Purpose/classes | 5 |
| Image/metadata quality | 5 |
| Label consistency | 5 |
| Uncertainty handling | 5 |
| Bias/coverage | 5 |
| Expert verification | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if labels are knowingly guessed, media rights/consent are ignored, or a tiny unverified set is represented as medically/agronomically reliable.

## 14. Quick review
1. What is a label?
2. What is ground truth?
3. Why allow needs-review?
4. What is class imbalance?
5. Why record provenance?
6. What does expert review add?

## 15. Current official references
- FAO Responsible GAI in Agricultural Extension research summary: https://www.fao.org/family-farming/detail/en/c/1756787/
- FAO Extension and Advisory Services: https://www.fao.org/research-extension-systems/extension-and-advisory-services/

## 16. Next step

**Previous / related:** [AGR03: GIS, Weather and Satellite Data Awareness](AGR03.md)  
**Next:** [AGR05: Offline-First Mobile Delivery and Farmer Feedback](AGR05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, model guidance, troubleshooting, accessibility/offline alternatives and a 30-point rubric. Live learner/user validation remains pending.