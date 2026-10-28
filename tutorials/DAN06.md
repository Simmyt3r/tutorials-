# DAN06: Reproducible Reporting and Business Recommendations

**Module ID:** DAN06  
**Field / stage:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** [DAN05](DAN05.md), [DAN03](DAN03.md) and [F12](F12.md)  
**Outcome:** Package an analysis so another person can reproduce the key results and understand the evidence, recommendation, uncertainty and next measurement.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Spreadsheet/SQL files plus Markdown/document report; optional notebook.  
**Safety/ethics:** Use authorized data and remove unnecessary personal information from deliverables.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 28 October 2026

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

### Concrete reproduction route and decision brief

Use the four-row service CSV in [DAN03](DAN03.md) as `raw/service.csv`. Keep it unchanged. Create `queries`, `outputs` and `report` folders; save the program below as `queries/report.py`. Run from the package root with `python queries/report.py`. It uses only the standard library and writes a deterministic summary; do not manually edit generated output. The fixed fixture's expected totals are requests=360, completed=312, complaints=17.

```python
import csv
import hashlib
import io
from collections import defaultdict
from pathlib import Path

raw = Path('raw/service.csv').read_bytes()
reader = csv.DictReader(io.StringIO(raw.decode('utf-8')))
assert reader.fieldnames == ['week', 'service', 'requests', 'completed', 'complaints']
seen = set()
totals = defaultdict(lambda: [0, 0, 0])
for row in reader:
    key = (row['week'], row['service'])
    assert key not in seen, f'duplicate service-week: {key}'
    seen.add(key)
    assert row['week'] in {'2026-10-05', '2026-10-12'}
    assert row['service'] in {'Print', 'Scan'}
    values = [int(row[k]) for k in ('requests', 'completed', 'complaints')]
    requests, completed, complaints = values
    assert requests > 0 and 0 <= completed <= requests and 0 <= complaints <= requests
    for i, value in enumerate(values):
        totals[row['service']][i] += value
assert len(seen) == 4, 'expected complete two-service, two-week fixture'
assert [sum(v[i] for v in totals.values()) for i in range(3)] == [360, 312, 17]
Path('outputs').mkdir(exist_ok=True)
with Path('outputs/summary.csv').open('w', newline='', encoding='utf-8') as output:
    writer = csv.writer(output)
    writer.writerow(['service', 'requests', 'completed', 'complaints', 'completion_pct', 'complaint_pct'])
    for service, (requests, completed, complaints) in sorted(totals.items()):
        writer.writerow([service, requests, completed, complaints,
                         f'{100*completed/requests:.2f}', f'{100*complaints/requests:.2f}'])
Path('outputs/source.sha256').write_text(hashlib.sha256(raw).hexdigest() + '\n', encoding='utf-8')
```

Expected output rows: Print,300,260,13,86.67,4.33 and Scan,60,52,4,86.67,6.67. These assertions are teaching checks for this exact fixture, not a general data-validation library. Run without Python's `-O` option, which disables assertions. A failed run may leave outputs from an earlier run: do not publish them as fresh; resolve the failure and rerun successfully. Record the successful run and source hash in the README. The hash identifies bytes, not whether the source is true.

README recipe: source=DAN03 synthetic fixture; allowed use=practice; period=two stated cohorts; grain=service-week; transformations=validate, group by service, sum counts, divide summed numerators by summed requests; parameters=the two weeks and two services in code; environment=your Python version; run command=above; expected output=above; limitations=small aggregate sample and seven-day follow-up only. Chart instructions and text alternatives remain required alongside this numeric reproduction route.

Decision brief example: review Scan complaint categories next week because 4/60 (6.67%) exceeds Print's 13/300 (4.33%). Risk: small counts may shift sharply; one additional Scan complaint would give 5/60=8.33%. Measure the same seven-day complaint definition and denominator next week. Separately review the completion workflow because pooled completion fell 2.50 percentage points while requests doubled. That pattern supports investigation, not a claim that demand caused lower completion. A peer should rerun from a fresh output folder and compare byte-identical summary files, then deliberately duplicate a row and confirm the run fails.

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

### Review answer key

Reproducibility means rerunning the documented process on the same inputs to reconstruct results. Lineage traces output to source and transformations. Parameters make filters and scope explicit. An actionable recommendation names an action, supporting evidence, risk and next metric. Sensitivity asks how results change under alternative assumptions. Uncertainty prevents stronger claims than the evidence supports.

## 15. Next step

**Previous / related:** [DAN05: SQL Basics and Relational Data](DAN05.md)  
**Next:** [DAN-C: Data Analysis and BI Capstone](DAN-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.


**Verification record (28 October 2026):** Local checks reproduced the supplied attendance/café totals, queue statistics, all six SQLite query results and the two wrong-grain examples. The DAN06 Python route reproduced its summary on repeated runs, preserved input and rejected a duplicate service-week. Markdown fences were checked. These checks do not establish spreadsheet application behavior, chart accessibility or successful independent learner/stakeholder use; those remain pending.
