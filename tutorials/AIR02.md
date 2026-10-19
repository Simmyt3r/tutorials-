# AIR02: Curate Lawful Datasets, De-Duplicate, Split and Document Provenance

**Module ID:** AIR02  
**Field / stage:** AIR · AI Research, Model Development and MLOps  
**Prerequisites:** [AIR01](AIR01.md) and data-analysis foundations  
**Outcome:** Prepare a small lawful dataset with provenance, duplicates removed, leakage-aware splits and a dataset card describing gaps and permitted use.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Spreadsheet/Python optional; tutor-provided synthetic/public dataset.  
**Safety/ethics:** Respect licenses, consent, privacy and deletion obligations. Do not scrape or republish restricted/private data for practice.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> Train/test leakage is a remarkably efficient way to build a model that has already seen the exam and then act surprised at its intelligence.

## 1. Why this matters

Dataset quality and provenance shape model behavior. Duplicate examples, overlapping subjects and unclear rights can invalidate evaluation before training begins.

## 2. Learning objectives

1. Record source/license/provenance.
2. Remove or flag duplicates.
3. Define unit of independence.
4. Create leakage-aware train/validation/test splits.
5. Describe representation gaps.
6. Write a dataset card.

## 3. Core model

~~~mermaid
flowchart LR
    Q[Question or objective] --> E[Evidence and assumptions]
    E --> M[Method or system]
    M --> T[Test]
    T --> D[Decision]
    D --> R[Record limits and next action]
~~~

**Text alternative:** Begin with a measurable objective, identify evidence and assumptions, choose a method or system, test it, make a decision, and record limitations and the next action.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Provenance | Where data came from and its history. |
| Deduplication | Finding/removing repeated or near-repeated records. |
| Data leakage | Information from evaluation data improperly influencing training. |
| Split | Partition such as training, validation and test. |
| Unit of independence | Entity that must not appear across splits, e.g. patient, user or document family. |
| Dataset card | Documentation of origin, composition, intended use and limitations. |

## 5. Core ideas

### 1. Lawful source

Document license/permission and purpose compatibility.

### 2. Duplicates

Exact or near duplicates can inflate evaluation if copied across splits.

### 3. Group-aware splitting

If several rows belong to one user/farm/document, split by that group where independence requires it.

### 4. Test isolation

Do not tune on the final test set.

### 5. Representation

Count key categories and identify under-covered settings.

### 6. Documentation

Record transformations, exclusions and known limitations so another researcher can reconstruct the dataset.

## 6. Guided activity: prepare a 100-row synthetic classification dataset

1. Record dataset source and allowed use.
2. Create a record ID and optional group ID.
3. Find exact duplicate rows.
4. Flag near-duplicate text examples.
5. Choose the unit that must stay in one split.
6. Create train/validation/test partitions.
7. Check class distribution by split.
8. Write three representation limitations.
9. Draft a dataset card.

### Expected evidence

The test set is isolated, grouped entities are not leaking across splits and provenance/transformations are documented.

## 7. Repeat with different data or assumptions

Use a synthetic image manifest with duplicate filenames/content hashes and source groups.

## 8. Independent task: dataset curation package

Curate a small public or synthetic dataset and produce reproducible cleaning/splitting documentation.

### Deliverables
- Source/license record.
- Deduplication report.
- Split method.
- Leakage check.
- Distribution table.
- Dataset card.
- Limitations.

## 9. Failure and recovery flow

~~~mermaid
flowchart TD
    Start[Run or review] --> Good{Evidence supports the claim?}
    Good -->|Yes| Scope[Check scope cost safety and limits]
    Good -->|No| Diagnose[Find data method or evaluation problem]
    Diagnose --> Revise[Change one justified component]
    Revise --> Retest[Retest against the same criterion]
    Retest --> Good
    Scope --> Record[Record result version and limitations]
~~~

**Text alternative:** Review the evidence. If it does not support the claim, identify the data, method or evaluation problem, change one justified component and retest. If it does, still check scope, cost, safety and limitations before recording the result.

## 10. Model answer / checking guidance

A strong package explains why the split reflects the real prediction scenario rather than using random splitting by habit.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Random split despite same user in many rows | Group split. |
| Duplicates ignored | Detect them. |
| Test used repeatedly for tuning | Protect it. |
| License unknown | Do not assume reuse rights. |
| Missing transformations | Document. |

## 12. Accessibility and low-resource alternatives

Provide tabular manifests and plain-language dataset cards. Large compute is unnecessary for this lesson.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Provenance/rights | 5 |
| Deduplication | 5 |
| Split design | 5 |
| Leakage control | 5 |
| Coverage analysis | 5 |
| Dataset card | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if restricted/private data is used without authorization or leakage knowingly contaminates the reported evaluation.

## 14. Quick review
1. What is provenance?
2. What is leakage?
3. Why deduplicate?
4. What is unit of independence?
5. Why protect the test set?
6. What belongs in a dataset card?

## 15. Current official references
- Hugging Face dataset cards guidance: https://huggingface.co/docs/hub/datasets-cards

## 16. Next step

**Previous / related:** [AIR01: Papers, Baselines and Hypotheses](AIR01.md)  
**Next:** [AIR03: Frameworks, Tensors, Training Loops and Fine-Tuning](AIR03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, failure/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.