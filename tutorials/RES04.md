# RES04: Describe Data, Express Uncertainty and Interpret Limits

**Module ID:** RES04  
**Track / level:** Research Methods and Academic Computing · Level 4  
**Prerequisites:** [RES03](RES03.md), [F03](F03.md), [DAN04](DAN04.md)  
**Practical outcome:** Calculate and explain a small dataset honestly without unsupported significance or causal claims.  
**Estimated time:** 5–7 hours  
**Primary tool:** Calculator, spreadsheet or a short Python notebook  
**Cost / account / platform:** Offline arithmetic supported; all data explicitly synthetic  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A higher average can arise from chance, outliers, unfair comparisons or differences in who was measured. A number needs its denominator, measurement rules and uncertainty.

**See the end product first:** Calculate and explain a small dataset honestly without unsupported significance or causal claims. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [RES03](RES03.md), [F03](F03.md), [DAN04](DAN04.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Inspect data and denominators"]
  B["Separate missing and aided cases"]
  C["Compute summary"]
  D["Check outliers and uncertainty"]
  E["Choose honest chart"]
  F["State limitations"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Inspect data and denominators; 2. Separate missing and aided cases; 3. Compute summary; 4. Check outliers and uncertainty; 5. Choose honest chart; 6. State limitations. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Mean | Sum divided by count | (2+4+6)/3=4 |
| Median | Middle ordered observation | 2,4,9 -> 4 |
| Percentage point | Difference between two percentages | 60%-40%=20 points |
| Variation | How spread out results are | Range 2 to 9 |
| Uncertainty | What available evidence cannot pin down | Small sample and missing records |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Calculator, spreadsheet or a short Python notebook. Offline arithmetic supported; all data explicitly synthetic. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Calculate and explain a small dataset honestly without unsupported significance or causal claims.

1. Use invented unaided completion times in seconds: 30, 40, 50, 60 and 120. State that these are not actual trainees.

2. Sort values; total=300, n=5, mean=60 seconds, median=50 seconds and range=120-30=90 seconds. Verify with a calculator.

3. Explain why 120 matters: unusually long but do not erase it merely because it moves the mean. Record an exclusion rule only for verifiable invalid measurements.

4. Compare a separate synthetic completion count: group A 3/5=60%, group B 4/5=80%; observed difference is 20 percentage points, not '20 percent more learners'.

5. Compute proportion difference without claiming it is significant. With tiny sample sizes, uncertainty is substantial; do not apply a statistical test without checking assumptions/design.

6. Produce a table with explicit group labels, success numerator, eligible denominator, rate and missing count.

7. Sketch a bar chart with common zero baseline, title 'Synthetic task successes', y-axis 'Completion rate (%)', and two bars at 60 and 80. Avoid a misleading truncated axis.

8. Distinguish descriptive claims ('B was 80% in this toy table') from causal claims ('B's guide caused improvement'), which the data do not prove.

9. Compare a per-person paired design and unrelated groups. Warn that those use different estimators; never run paired tests on unrelated cases.

10. Write a reproducibility note explaining formulas, inclusion criteria, units, data provenance and what would be needed before a real report.



## 7. Worked result and checks

30+40+50+60+120=300 seconds. Mean 60, median 50, range 90. 3/5=60%; 4/5=80%; 80%-60%=20 percentage points. All synthetic.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

A different invented kiosk set has durations 10,20,20,30,70 seconds, and success A=2/8, B=6/10. Compute mean, median, range, rates, difference and two major limitations.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Durations total 150, mean 30 seconds, median 20, range 60. A=25%, B=60%, difference 35 percentage points. Small samples and selection differences prevent causal conclusion.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Silently dropping 120; converting blank into 0; saying correlation proves effectiveness; misleading bar axis; dividing by wrong eligible population.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why begin with a clear outcome?** It lets you detect whether the exercise actually worked.
2. **Why separate sample evidence from real evidence?** Fictional data cannot support claims about people or an actual deployed system.
3. **How should an unperformed software action be recorded?** As **NOT RUN**, not PASS.
4. **What makes a claim reproducible?** Inputs, assumptions, steps, environment and expected checks are available.
5. **What must a good conclusion contain?** The specific result, correct scope, at least one limitation and an appropriately cautious claim.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains terms and states a measurable target | 5 |
| Follows a logical, labelled process with diagram | 5 |
| Completes guided calculations/actions correctly | 5 |
| Solves changed-data independent task | 5 |
| Checks errors, limitations, data ethics and authorization | 5 |
| Preserves reproducible evidence and communicates clearly | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** Synthetic datasets only; descriptive statistics are not medical or policy evidence and cannot justify high-stakes decisions alone.

## 14. References and next step

- **Next in this writing batch:** [RES05](RES05.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.itl.nist.gov/div898/handbook/

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
