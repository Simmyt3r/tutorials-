# DAN04: Descriptive Statistics, Sampling and Misleading Comparisons

**Module ID:** DAN04  
**Field / stage:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** [DAN03](DAN03.md), [F03](F03.md) and [DAN01](DAN01.md)  
**Outcome:** Summarize a small dataset using appropriate descriptive statistics, evaluate the sample and identify misleading comparisons before making a recommendation.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Spreadsheet, calculator or paper tables.  
**Safety/ethics:** Use synthetic or authorized data. Do not infer sensitive traits or causal claims from descriptive summaries.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 28 October 2026

> The average is wonderfully useful right up until five people earn ₦50,000 and one billionaire joins the room.

## 1. Why this matters

Means, medians, percentages and rates can summarize data, but each hides different details. Sampling and comparison choices determine whether the summary actually represents the population or decision context.

## 2. Learning objectives

1. Calculate and interpret mean, median, mode and range.
2. Choose appropriate denominators/rates.
3. Explain sample versus population.
4. Recognize selection and survivorship bias.
5. Compare groups using like-for-like definitions.
6. Identify misleading summaries and charts.

## 3. Core model

~~~mermaid
flowchart TD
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
| Mean | Sum divided by number of observations. |
| Median | Middle value after ordering. |
| Mode | Most frequent value/category. |
| Range | Maximum minus minimum. |
| Sample | Subset observed from a larger population. |
| Selection bias | Systematic distortion caused by who/what enters the sample. |

## 5. Core ideas

### 1. Center

Mean uses every value but is sensitive to extremes; median can better represent a skewed typical value.

### 2. Spread

Range is simple but depends only on extremes; variability matters when averages look similar.

### 3. Rates

Always state the denominator and time/unit basis.

### 4. Sampling

A large biased sample can still be misleading if it systematically excludes relevant groups.

### 5. Comparability

Groups must use consistent definitions, periods and exposure before comparison.

### 6. Misleading summaries

Choosing only a favorable period, hiding missing groups or averaging incompatible quantities can create deceptive conclusions.

## 6. Guided activity: compare two fictional service queues

1. Use the two eight-value waiting-time lists supplied below.
2. Calculate mean, median and range for each.
3. Identify an outlier and recalculate the median interpretation.
4. Compute completion rate using completed/requested counts.
5. Check whether both services use the same measurement period.
6. Read a biased survey sampled only from satisfied repeat customers.
7. Explain why its percentage should not represent all customers.
8. Write a cautious recommendation.

### Supplied queues, rates and sampling critique

Waiting times are minutes for eight observed completed requests in each fictional queue:

```text
A: 2, 3, 3, 4, 4, 5, 5, 30
B: 5, 5, 6, 6, 6, 7, 7, 8
```

| Queue | Sum | Mean | Median | Mode | Range |
| --- | ---: | ---: | ---: | --- | ---: |
| A | 56 | 7 | 4 | 3, 4, 5 | 28 |
| B | 50 | 6.25 | 6 | 6 | 3 |

A has lower typical waiting by median but a higher mean and extreme delay. Do not discard 30 just because it is inconvenient. As an explicitly labelled sensitivity check, removing it gives A mean 26/7≈3.71 and median 4; it does not replace the primary result. Multiple modes are possible.

For the same Monday, A completed 8 of 10 requests (80%) and B completed 8 of 16 (50%). Waiting times above describe only completed requests, so they omit potentially long waits among incomplete requests. Repeat the comparison if B's denominator is discovered to cover two days: withdraw the direct same-period conclusion until aligned data exists.

Survey card: staff invited 50 satisfied repeat customers; 45 answered and 42 rated service good. 42/45=93.33% of respondents and 45/50=90% response are different measures. Neither establishes satisfaction among all customers; first-time, dissatisfied and nonresponding customers may differ. Model recommendation: inspect A's extreme delay and outstanding requests before reallocating staff; collect consistently sampled waits and comparable daily volumes. For independent practice, combine three explicitly labelled synthetic days of eight observations each (24 rows); document invented values and supply your own sums and sorted lists.

### Expected evidence

The learner selects statistics based on the distribution and flags the biased sample/comparison limits.

## 7. Repeat with different data or assumptions

Use sales values with one extreme high-value order and compare mean versus median.

## 8. Independent task: descriptive-statistics decision note

Analyze a 20–30-row synthetic dataset using at least three descriptive statistics and one rate, then critique the sampling/comparison quality.

### Deliverables
- Question.
- Statistics table.
- Rate/denominator.
- Sample/population note.
- Bias/comparability check.
- Recommendation.
- Limitations.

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

A strong analysis explains why a chosen statistic is useful rather than simply listing every available measure.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Mean called typical despite extreme outlier | Compare median/distribution. |
| Percentage missing denominator | State it. |
| Large sample assumed representative | Check selection. |
| Different time periods compared directly | Normalize or disclose. |
| Descriptive pattern called cause | Avoid causal claim. |

## 12. Accessibility and low-resource alternatives

Use calculators, accessible spreadsheets or paper arithmetic. Assessment is interpretation-first, not mental-math speed.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Statistics | 5 |
| Interpretation | 5 |
| Rates/denominators | 5 |
| Sampling | 5 |
| Comparability/bias | 5 |
| Recommendation/limits | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner knowingly uses a misleading denominator or biased sample as if it represented the full population.

## 14. Quick review
1. Mean versus median?
2. What is range?
3. What is a sample?
4. What is selection bias?
5. Why state denominators?
6. Can descriptive statistics prove causation?

### Review answer key

Mean uses all values; median is the middle of the sorted values. Range is maximum minus minimum. A sample is the observed subset of a population. Selection bias arises when inclusion systematically favors particular observations. Denominators define what rates measure. Descriptive statistics alone do not prove causation.

## 15. Next step

**Previous / related:** [DAN03: Charts, Storytelling and Dashboards](DAN03.md)  
**Next:** [DAN05: SQL Basics and Relational Data](DAN05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.


**Verification record (28 October 2026):** Local checks reproduced the supplied attendance/café totals, queue statistics, all six SQLite query results and the two wrong-grain examples. The DAN06 Python route reproduced its summary on repeated runs, preserved input and rejected a duplicate service-week. Markdown fences were checked. These checks do not establish spreadsheet application behavior, chart accessibility or successful independent learner/stakeholder use; those remain pending.
