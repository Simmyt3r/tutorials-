# DAN06: Reproducible Reporting and Business Recommendations

**Module ID:** DAN06  
**Field / stage:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** [DAN05](DAN05.md), [DAN03](DAN03.md) and [F12](F12.md)  
**Outcome:** Package an analysis so another person can reproduce the key results and understand the evidence, recommendation, uncertainty and next measurement.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Spreadsheet/SQL files plus Markdown/document report; optional notebook.  
**Safety/ethics:** Use authorized data and remove unnecessary personal information from deliverables.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> If a result can only be reproduced by asking the original analyst which hidden filter they clicked, the analysis has acquired oral tradition.

## 1. Why this matters

Analysis becomes operational when data sources, transformations, queries, assumptions and outputs are documented well enough to rerun. Recommendations should state what evidence supports action and what should be measured next.

## 2. Learning objectives

1. Document source and scope.
2. Separate raw, cleaned and output files.
3. Record transformation/query steps.
4. Create a reproducible run order.
5. Write evidence-based recommendations.
6. State assumptions, uncertainty and next measurement.

## 3. Core model

~~~mermaid
flowchart LR
    Q[Question or requirement] --> E[Evidence and assumptions]
    E --> M[Method]
    M --> O[Output]
    O --> V[Verify]
    V --> C[Communicate result and limits]
~~~

**Text alternative:** Start with a clear question or requirement, identify evidence and assumptions, choose a method, produce an output, verify it, then communicate the result and its limitations.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Reproducibility | Ability to rerun the process and obtain the same result from the same inputs. |
| Lineage | Record of where data came from and how outputs were derived. |
| Parameter | Value controlling an analysis, such as date range. |
| Version | Identifiable state of data/code/report. |
| Recommendation | Proposed action based on evidence and constraints. |
| Sensitivity | How conclusions may change when assumptions/parameters change. |

## 5. Core ideas

### 1. Folder/asset discipline

Keep raw input, cleaned data, queries/formulas, figures and final report distinct.

### 2. Lineage

Every major number should be traceable back to a source and transformation.

### 3. Parameters

Record filters/date ranges rather than hiding them inside screenshots.

### 4. Verification

Re-run key totals and compare against prior expected values.

### 5. Recommendations

Link action → evidence → expected effect → risk → next metric.

### 6. Uncertainty

State what the analysis cannot establish and what new data would reduce uncertainty.

## 6. Guided activity: package a monthly service analysis

1. Create folders or sections for raw, cleaned, queries, figures and report.
2. Write a README describing source, period and unit of observation.
3. List cleaning rules in order.
4. Save three SQL queries/formulas used for key totals.
5. Record parameters such as date range/status definitions.
6. Re-run one key total from raw to final.
7. Write two recommendations with evidence and one risk each.
8. Define the next metric/data collection step.

### Expected evidence

Another learner can follow the documented sequence and reconstruct the key result without guessing hidden steps.

## 7. Repeat with different data or assumptions

Use a training-attendance or inventory analysis.

## 8. Independent task: reproducible analysis package

Package one completed analysis into a reproducible folder/report with instructions and a decision brief.

### Deliverables
- README/source note.
- Raw/clean separation.
- Transformation/query record.
- Reproduction steps.
- Verified key totals.
- Findings.
- Recommendations/risks.
- Next measurement.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Inspect result] --> Good{Evidence supports it?}
    Good -->|Yes| Limits[Check scope assumptions and limits]
    Good -->|No| Diagnose[Find data method logic or query problem]
    Diagnose --> Fix[Correct one justified issue]
    Fix --> Retry[Re-run and re-check]
    Retry --> Good
    Limits --> Record[Record result and next action]
~~~

**Text alternative:** Inspect the result. If evidence does not support it, locate the data, method, logic or query problem, correct one justified issue and rerun. If it is supported, still check assumptions and limits before recording the result.

## 10. Model answer / checking guidance

A strong recommendation names both supporting evidence and a metric that would reveal whether the action helped.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Only final spreadsheet shared | Include source/transformation evidence. |
| Filter/date range hidden | Document parameter. |
| Recommendation says improve marketing | Specify action/evidence/measure. |
| No version/date | Record it. |
| Uncertainty removed from executive summary | Keep material caveats. |

## 12. Accessibility and low-resource alternatives

Reports should use headings, accessible tables and text alternatives for visuals. Reproduction instructions should not depend on screenshots alone.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Documentation | 5 |
| Lineage | 5 |
| Reproduction steps | 5 |
| Verification | 5 |
| Recommendations | 5 |
| Uncertainty/next measurement | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if key results cannot be traced/reproduced or material limitations are deliberately hidden from the decision-maker.

## 14. Quick review
1. What is reproducibility?
2. What is lineage?
3. Why record parameters?
4. What makes a recommendation actionable?
5. What is sensitivity?
6. Why state uncertainty?

## 15. Next step

**Previous / related:** [DAN05: SQL Basics and Relational Data](DAN05.md)  
**Next:** [DAN-C: Data Analysis and BI Capstone](DAN-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.