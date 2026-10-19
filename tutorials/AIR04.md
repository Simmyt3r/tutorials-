# AIR04: Evaluation, Ablations, Robustness, Fairness and Reproducibility

**Module ID:** AIR04  
**Field / stage:** AIR · AI Research, Model Development and MLOps  
**Prerequisites:** [AIR03](AIR03.md), [AIR01](AIR01.md) and statistical evaluation foundations  
**Outcome:** Compare two models using fixed splits, multiple metrics, an ablation and subgroup/robustness checks while documenting uncertainty and reproducibility.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Notebook/spreadsheet with supplied predictions or small trained models.  
**Safety/ethics:** Use synthetic/public data. Fairness checks are contextual evidence, not proof that a system is fair in all settings.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> One leaderboard number is an impressively efficient way to hide several kinds of failure at once.

## 1. Why this matters

Research evaluation needs more than a headline metric. Ablations test component contribution; robustness checks changed conditions; subgroup analysis can reveal uneven performance; reproducibility makes claims inspectable.

## 2. Learning objectives

1. Use multiple relevant metrics.
2. Compare against baseline.
3. Run an ablation.
4. Test robustness under a changed condition.
5. Inspect subgroup performance carefully.
6. Record seeds/configs and uncertainty.

## 3. Core model

~~~mermaid
flowchart LR
    A[Question or model] --> B[Method and data]
    B --> C[Run experiment]
    C --> D[Measure evidence]
    D --> E[Compare and decide]
    E --> F[Document and monitor]
~~~

**Text alternative:** Begin with a question or model, choose the method and data, run the experiment, measure evidence, compare results, then document and monitor the decision.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Ablation | Remove/change one component to estimate its contribution. |
| Robustness | Performance under reasonable changes/noise/conditions. |
| Subgroup analysis | Measure results for defined groups relevant to the task. |
| Confidence interval | Range expressing sampling uncertainty under assumptions. |
| Seed | Value controlling some pseudo-random operations. |
| Reproducibility | Ability to rerun a method and obtain consistent evidence. |

## 5. Core ideas

### 1. Metric fit

Accuracy can hide class imbalance; choose metrics based on task costs.

### 2. Baseline comparison

Report absolute and relative changes, not only the new model's score.

### 3. Ablation

Change one component while holding others fixed where possible.

### 4. Robustness

Test plausible shifts such as noise, image quality or slightly different phrasing.

### 5. Fairness/subgroups

Compare relevant subgroups, sample sizes and uncertainty; do not invent sensitive labels or overinterpret tiny groups.

### 6. Reproducibility

Record code/data versions, environment, seed, config and evaluation script.

## 6. Guided activity: evaluate two supplied classifiers

1. Load or inspect supplied predictions for baseline A and model B.
2. Compute two relevant metrics.
3. Compare error types.
4. Remove one feature/component in a supplied ablation result.
5. Test a noisy/shifted subset.
6. Compare two ethically supplied synthetic subgroups with sample counts.
7. Record seeds/configuration.
8. Write a conclusion including uncertainty and one limitation.

### Expected evidence

The learner avoids a universal best-model claim and identifies where evidence is strong or weak.

## 7. Repeat with a changed condition

Use a text-model output set with paraphrased robustness cases.

## 8. Independent task: evaluation notebook/report

Evaluate one model against a baseline using at least two metrics, one ablation, one robustness check and one subgroup or slice analysis.

### Deliverables
- Baseline comparison.
- Metrics/confusion or error analysis.
- Ablation.
- Robustness test.
- Subgroup/slice note.
- Reproducibility record.
- Conclusion/limitations.

## 9. Reproducibility and recovery flow

~~~mermaid
flowchart TD
    Run[Run experiment] --> Repro{Can another run reproduce it?}
    Repro -->|No| Trace[Check seed data code environment and config]
    Trace --> Fix[Fix documentation or source of nondeterminism]
    Fix --> Run
    Repro -->|Yes| Better{Improves relevant evidence?}
    Better -->|No| Reject[Reject or revise hypothesis]
    Better -->|Yes| Register[Record model evidence limits and version]
~~~

**Text alternative:** After an experiment, check reproducibility. If it fails, inspect seed, data, code, environment and configuration. If it reproduces, compare relevant evidence and either reject/revise the hypothesis or record the improved model with its limitations.

## 10. Model answer / checking guidance

A strong report can recommend the baseline if the new model's small gain is unstable, costly or uneven.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| One metric only | Use task-relevant set. |
| Ablation changes several things | Isolate component. |
| Tiny subgroup treated as definitive | State uncertainty. |
| Seed omitted | Record. |
| Best result cherry-picked | Report planned comparisons. |

## 12. Accessibility and low-resource alternatives

Provide prediction tables and precomputed outputs when hardware is limited. Explain charts with tables/text.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Metrics | 5 |
| Baseline/error analysis | 5 |
| Ablation | 5 |
| Robustness | 5 |
| Fairness/slices | 5 |
| Reproducibility | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if results are cherry-picked, subgroup labels are fabricated or the learner claims broad fairness from one narrow test.

## 14. Quick review
1. What is an ablation?
2. What is robustness?
3. Why use multiple metrics?
4. Why report subgroup sizes?
5. What does a seed help with?
6. What is reproducibility?

## 15. Current official references
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework

## 16. Next step

**Previous / related:** [AIR03: Training Loops and Fine-Tuning](AIR03.md)  
**Next:** [AIR05: Experiment Tracking, Registries, Monitoring and Rollback](AIR05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, reproducibility/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.