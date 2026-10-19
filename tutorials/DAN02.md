# DAN02: Spreadsheet Formulas, Cleaning, Filtering and Pivots

**Module ID:** DAN02  
**Field / stage:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** [DAN01](DAN01.md), [I07](I07.md) and [F04](F04.md)  
**Outcome:** Clean a small table, use formulas safely, filter records and build a pivot-style summary while keeping a change log and preserving the raw data.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Any spreadsheet program or paper/table simulation; formulas shown generically.  
**Safety/ethics:** Use synthetic data. Preserve the raw copy and do not overwrite evidence silently.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

> Cleaning data by manually changing cells until the totals look reasonable is not a method. It is an origin story for future confusion.

## 1. Why this matters

Spreadsheet analysis becomes reliable when raw data is preserved, cleaning decisions are documented, formulas are auditable and summaries can be reproduced.

## 2. Learning objectives

1. Preserve raw data.
2. Normalize text/date/number fields.
3. Use relative/absolute references conceptually.
4. Use IF/SUM/COUNT-style formulas.
5. Filter/sort without losing records.
6. Build and verify a pivot-style summary.

## 3. Core model

~~~mermaid
flowchart LR
    Q[Question or requirement] --> D[Data or design evidence]
    D --> M[Method]
    M --> O[Output]
    O --> V[Verify]
    V --> C[Communicate limits and next action]
~~~

**Text alternative:** Start from a clear question or requirement, gather data or design evidence, choose a method, produce an output, verify it, then communicate the limitations and next action.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Formula | Expression calculating a value from cells/data. |
| Relative reference | Reference that changes when copied. |
| Absolute reference | Reference intentionally fixed when copied. |
| Filter | Show records meeting conditions without deleting others. |
| Pivot table | Tool summarizing values by categories/dimensions. |
| Change log | Record of cleaning transformations and reasons. |

## 5. Core ideas

### 1. Raw versus cleaned

Keep an untouched raw sheet/file and create a working copy.

### 2. Types

Numbers stored as text, inconsistent dates and hidden spaces cause subtle errors.

### 3. Formula audit

A copied formula should reference the intended row/range; spot-check first/middle/last rows.

### 4. Cleaning

Normalize case/spaces/categories systematically and document every rule.

### 5. Filtering

Filtering changes what is visible, not what exists; totals must be clear about filtered scope.

### 6. Pivots

Pivots answer grouped questions quickly, but should be checked against known simple totals.

## 6. Guided activity: clean and summarize a 12-row café dataset

1. Duplicate the supplied raw table into a working sheet.
2. Add stable Row_ID if absent.
3. Normalize service names such as Print, print and PRINT.
4. Trim accidental spaces.
5. Convert quantity/price fields to numeric values without inventing missing values.
6. Create Amount = Quantity × Unit_Price only where both values are valid.
7. Filter one service category and count rows.
8. Create a pivot-style summary of Amount by Service.
9. Manually verify one category total.
10. Write every transformation in a change log.

### Expected evidence

The cleaned table is reproducible from the raw data, missing values remain explicit and at least one pivot total is independently verified.

## 7. Repeat with different data or assumptions

Use an attendance or inventory dataset with different cleaning rules.

## 8. Independent task: spreadsheet cleaning and summary

Clean a 15–25-row synthetic dataset, calculate at least two derived fields, filter it and create two grouped summaries.

### Deliverables
- Raw copy.
- Cleaned table.
- Change log.
- Formulas.
- Filter evidence.
- Two pivot/group summaries.
- Independent total checks.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Inspect result] --> Good{Accurate, ethical and useful?}
    Good -->|Yes| Record[Record evidence and limitations]
    Good -->|No| Diagnose[Identify data, method or communication problem]
    Diagnose --> Fix[Correct one justified issue]
    Fix --> Retry[Re-run and re-check]
    Retry --> Good
~~~

**Text alternative:** Inspect the result. If it is inaccurate, unethical or not useful, identify whether the problem comes from the data, method or communication, correct one justified issue and re-check.

## 10. Model answer / checking guidance

A strong workbook makes it possible to understand what changed and why without asking the analyst to remember.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Raw data overwritten | Preserve it. |
| Blank cell replaced with zero by habit | Keep unknown unless justified. |
| Formula copied with wrong reference | Audit. |
| Filter then delete hidden rows accidentally | Use safe copy/workflow. |
| Pivot accepted without check | Verify simple totals. |

## 12. Accessibility and low-resource alternatives

Use keyboard-friendly spreadsheet workflows, accessible tables or paper formulas where software access is limited. Do not assess mouse speed.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Raw preservation | 5 |
| Cleaning | 5 |
| Formula correctness | 5 |
| Filtering | 5 |
| Pivot summaries | 5 |
| Change log/verification | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if missing values are fabricated, raw evidence is destroyed, or formula errors remain after a basic verification check.

## 14. Quick review
1. Why keep raw data?
2. What is a relative reference?
3. What is filtering?
4. What is a pivot table?
5. Why keep a change log?
6. Why verify a pivot total manually?

## 15. Next step

**Previous / related:** [DAN01: Good Questions, Data Collection, Quality and Ethics](DAN01.md)  
**Next:** [DAN03: Charts, Storytelling and Dashboards](DAN03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.