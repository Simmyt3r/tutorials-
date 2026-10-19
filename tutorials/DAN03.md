# DAN03: Charts, Storytelling and Dashboards

**Module ID:** DAN03  
**Field / stage:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** [DAN02](DAN02.md), [F08](F08.md) and [DCL06](DCL06.md)  
**Outcome:** Choose honest charts for a business question and assemble a small dashboard/story that states findings, comparison bases and limitations clearly.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Spreadsheet charting or paper chart mock-up; optional dashboard tool.  
**Safety/ethics:** Use synthetic/authorized data. Do not manipulate axes, categories or color to exaggerate findings.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

> A dashboard with twelve charts and no decision is just a cockpit built for nobody in particular.

## 1. Why this matters

Visual analysis should help a specific audience notice patterns and make decisions. Chart type, scale, denominator, ordering and annotation affect interpretation and can mislead even when numbers are technically correct.

## 2. Learning objectives

1. Match chart type to question.
2. Use clear titles/labels/units.
3. Choose honest scales and denominators.
4. Use color and emphasis accessibly.
5. Build a small decision-focused dashboard.
6. Write findings and limitations without causal overclaiming.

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
| Bar chart | Compares magnitudes across categories. |
| Line chart | Shows change over an ordered time axis. |
| Distribution | How values are spread across observations. |
| Denominator | Base used in a rate/percentage. |
| Dashboard | Organized view of indicators supporting monitoring/decisions. |
| Annotation | Text or marker explaining a notable feature. |

## 5. Core ideas

### 1. Chart follows question

Category comparison suggests bars; time trend suggests lines; relationship/distribution require other choices.

### 2. Scales

Bar charts generally need a meaningful zero baseline; truncated axes can exaggerate differences.

### 3. Rates and denominators

10 complaints means something different among 20 orders versus 10,000.

### 4. Color

Use color sparingly and never as the only cue; maintain readable contrast.

### 5. Dashboard hierarchy

Lead with the decision and a small number of relevant indicators.

### 6. Story without fiction

State observation, interpretation and limitation separately; association is not automatically causation.

## 6. Guided activity: build a three-chart campus-service dashboard

1. Use a cleaned synthetic table with service, date, requests, completed and complaints.
2. Write the audience and decision question.
3. Create a bar chart comparing requests by service.
4. Create a line chart of weekly completion rate with the denominator stated.
5. Create one complaint-rate comparison rather than raw complaints alone.
6. Check axes and labels.
7. Use text labels as well as color.
8. Write three findings and one limitation.
9. Arrange only the useful indicators in a one-page dashboard.

### Expected evidence

Every chart answers a stated question, rates identify denominators and findings avoid causal claims not supported by the data.

## 7. Repeat with different data or assumptions

Redesign a deliberately misleading chart by correcting its axis/denominator/category choices.

## 8. Independent task: decision dashboard

Build a three-to-five-chart dashboard from a cleaned synthetic dataset for one specific audience and decision.

### Deliverables
- Audience/question.
- Chart-selection rationale.
- Dashboard.
- Accessible labels/text summary.
- Three findings.
- One caveat per major conclusion.
- Misleading-chart check.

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

A strong dashboard can be understood without the analyst present and does not hide inconvenient categories or manipulate scale to make the story dramatic.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Pie/bar/line chosen by habit | Match question. |
| Raw counts compared across very different exposure | Use denominator/rate. |
| Truncated bar axis exaggerates difference | Use honest baseline. |
| Color alone means pass/fail | Add text/icon/pattern. |
| Correlation described as cause | Use cautious wording. |

## 12. Accessibility and low-resource alternatives

Provide tables and text summaries for every chart. Use sufficient contrast and avoid color-only encoding.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Question/chart fit | 5 |
| Scale/denominators | 5 |
| Labels/accessibility | 5 |
| Dashboard hierarchy | 5 |
| Findings | 5 |
| Limitations/honesty | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner knowingly manipulates a chart to mislead, hides the comparison denominator, or states causation unsupported by the analysis.

## 14. Quick review
1. When use a bar chart?
2. When use a line chart?
3. What is a denominator?
4. Why can truncated axes mislead?
5. Why avoid color-only meaning?
6. What makes a dashboard decision-focused?

## 15. Next step

**Previous / related:** [DAN02: Spreadsheet Formulas, Cleaning, Filtering and Pivots](DAN02.md)  
**Next:** [DAN04: Descriptive Statistics, Sampling and Misleading Comparisons](DAN04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.