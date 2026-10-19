# AIR01: Read Papers, Define Baselines and Formulate Measurable Hypotheses

**Module ID:** AIR01  
**Field / stage:** AIR · AI Research, Model Development and MLOps  
**Prerequisites:** MLE05 + [AIA05](AIA05.md) + MAT04 or equivalent statistics/ML preparation  
**Outcome:** Turn a research idea into a measurable hypothesis, a simple baseline and a paper-reading note that separates claims, method and evidence.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Research paper/preprint, spreadsheet/notebook or paper template.  
**Safety/ethics:** Use lawful/public literature. Do not infer that publication alone proves correctness; check evidence and limitations.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A research question that cannot lose is not a hypothesis. It is a press release.

## 1. Why this matters

Model research needs a baseline and falsifiable comparison. Reading papers critically prevents copying architecture names without understanding the evidence supporting them.

## 2. Learning objectives

1. Extract a paper's question and claim.
2. Identify dataset, metric and comparison.
3. Define a simple baseline.
4. Write a measurable hypothesis.
5. Predefine success/failure criteria.
6. Record limitations and replication questions.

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
| Hypothesis | Testable statement predicting a measurable outcome. |
| Baseline | Simple/reference method used for comparison. |
| Metric | Quantitative measure of performance. |
| Ablation | Experiment removing/changing one component to test its contribution. |
| Replication | Repeating a study/method to check results. |
| Effect size | Magnitude of a measured difference, not merely whether it exists. |

## 5. Core ideas

### 1. Claims versus evidence

Write what the paper claims, then the experiment that supposedly supports it.

### 2. Baseline matters

A sophisticated method is less meaningful if it barely beats a simple approach.

### 3. Metrics

Choose metrics aligned with the task and failure costs.

### 4. Hypotheses

Example: method A will reduce validation MAE by at least 5 percent relative to baseline B on fixed split S.

### 5. Success criteria

Predefine thresholds before inspecting results.

### 6. Replication questions

Record missing seeds, preprocessing, hardware, data exclusions or implementation details.

## 6. Guided activity: paper-to-experiment note

1. Read a supplied abstract/method/result excerpt.
2. Write the primary claim.
3. Identify dataset, split and metric.
4. Identify the strongest relevant baseline.
5. List one missing detail.
6. Write a simpler reproducible baseline.
7. Formulate one measurable hypothesis.
8. Define what result would fail to support it.
9. List one replication risk.

### Expected evidence

The learner writes a hypothesis that could be falsified and a baseline that is genuinely simpler than the proposed method.

## 7. Repeat with different data or assumptions

Use a different paper with an accuracy-heavy claim and discuss whether another metric matters.

## 8. Independent task: research proposal card

Select one lawful public ML paper or tutor-provided paper and write a two-page replication/probe plan.

### Deliverables
- Paper claim summary.
- Dataset/metric/baseline table.
- Measurable hypothesis.
- Success/failure criteria.
- Replication questions.
- Resource estimate.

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

A strong plan is modest enough to run, uses an honest baseline and does not turn the paper's conclusion into an assumption.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Hypothesis says model will be better | Specify metric/magnitude/context. |
| No baseline | Add one. |
| Paper accepted because prestigious | Inspect evidence. |
| Metric chosen after results | Predefine. |
| Replication scope too large | Reduce it. |

## 12. Accessibility and low-resource alternatives

Use text-to-speech, annotated paper excerpts or accessible HTML versions where available. Assess reasoning, not reading speed.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Claim extraction | 5 |
| Evidence/method reading | 5 |
| Baseline | 5 |
| Hypothesis | 5 |
| Criteria | 5 |
| Replication/resource plan | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner fabricates paper results or defines success only after seeing the experimental outcome.

## 14. Quick review
1. What is a baseline?
2. What makes a hypothesis falsifiable?
3. Why predefine metrics?
4. What is replication?
5. What is an ablation?
6. Why can publication status be insufficient evidence?

## 15. Current official references
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework

## 16. Next step

**Previous / related:** [AIA05: Evaluation, Failure Cases, Cost, Security and Monitoring](AIA05.md)  
**Next:** [AIR02: Curate Lawful Datasets, Split and Document Provenance](AIR02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, failure/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.