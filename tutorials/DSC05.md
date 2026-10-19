# DSC05: Experiments, Causal Cautions, Validation and Reporting

**Module ID:** DSC05  
**Track / level:** DSC · Data Science · L4 specialization  
**Prerequisites:** [DSC04](DSC04.md), [DSC03](DSC03.md), [F12](F12.md)  
**Outcome:** Specify a testable question, identify confounders and leakage, plan a low-risk experiment, and communicate findings with uncertainty.  
**Estimated time:** 3–5 hours including practical work  
**Access:** Free/open-source tools when locally installed; computer recommended; no cloud account necessary for the primary route.  
**Safety and ethics:** Synthetic or clearly licensed reusable data only; no actual learner/patient personal records.  
**Status:** Authored Markdown tutorial; technical and novice practical review pending  
**Last tested:** Full lesson not yet independently run with learners; software-version-dependent steps require local verification.

## 1. What you will be able to do

Specify a testable question, identify confounders and leakage, plan a low-risk experiment, and communicate findings with uncertainty.

## 2. Workflow map

~~~mermaid
flowchart TD
    Question[Define claim and outcomes] --> Design[Choose comparison and safeguards]
    Design --> Collect[Collect or simulate evidence]
    Collect --> Validate[Check balance missingness and assumptions]
    Validate --> Report[Report effect uncertainty and limits]
    Report --> Decide[Decision or next study]
~~~

**Text alternative:** flowchart TD
    Question[Define claim and outcomes]  leads to  Design[Choose comparison and safeguards]
    Design  leads to  Collect[Collect or simulate evidence]
    Collect  leads to  Validate[Check balance missingness and assumptions]
    Validate  leads to  Report[Report effect uncertainty and limits]
    Report  leads to  Decide[Decision or next study].

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Causality | Claim that changing X affects Y | reminder improves attendance |
| Confounder | Factor linked to treatment and outcome | prior motivation |
| Random assignment | Randomly allocate intervention groups | approved low-risk trial |
| Data leakage | Using future/answer information in evaluation | training on test labels |
| Validation | Independent check of process and predictions | held-out observations |
| Effect size | Magnitude of observed difference | one study hour |

## 4. An attractive claim is not evidence

A school introduces a reminder feature, and assignment completion rises afterward. That alone does **not** prove the reminder caused the increase. Term dates, tutor changes, student composition and extra support could also explain it.

## 5. Guided experiment design (paper or spreadsheet)

Use **invented group scores**:

~~~text
Group A (control): 4, 5, 3, 4
Group B (reminder): 5, 6, 4, 5
~~~

Calculate:
- A mean = (4+5+3+4)/4 = **4**.
- B mean = (5+6+4+5)/4 = **5**.
- Observed difference = **+1 unit**.

This tiny fictional difference does not establish statistical significance, generalization, or a causal result. In a real approved study, define eligibility, consent/permissions where relevant, **pre-specified outcome**, assignment mechanism, missing-data policy and a minimum practical effect. Avoid experimenting on high-stakes health, safety or essential access without appropriate oversight.

## 6. A simple review checklist

Write a plan with:
1. Question and primary outcome, including units.
2. Population, recruitment and inclusions/exclusions.
3. Assignment: randomized when justified, with practical safeguards.
4. Measurement schedule and data minimization.
5. Missing outcomes, noncompliance and attrition treatment.
6. Prespecified comparison and uncertainty calculation.
7. Known confounders, spillovers and ethical risks.
8. What decision follows different results.

## 7. Evaluation leakage exercise

A model forecasts next week's attendance. It uses "attendance next week" as a feature and scores almost perfectly. Explain why that evaluation is invalid: the model was given target information unavailable at prediction time. Use a **time-aware split** if the task forecasts the future and verify that every feature is available at the time of prediction.

## 8. Independent task

Propose an ethical, low-risk evaluation of an **optional** study-planner notification using invented data only. Specify a control, outcome, possible selection/confounding issue, stopping rule for harm, privacy plan and a limitation statement. Report the invented A/B difference without claiming effectiveness.

## 9. Worked answer / checks

A correct plan would say "completion of optional practice tasks after 14 days" rather than "student happiness improved" without a measure. It would avoid assigning reminders to users who declined contact, use aggregated synthetic examples in the lesson, and report that `+1` on four observations per group is descriptive only. Any genuine test would need a suitable sample size and analysis plan.

## 10. Common mistakes

| Mistake | Better response |
| --- | --- |
| Before/after change = cause | Consider confounding and a fair comparison |
| Significant-looking chart = significant evidence | Show effect, denominator and uncertainty |
| Repeatedly checking until p<0.05 | Prespecify analysis/stopping decisions |
| Test data used during training | Preserve independent evaluation |
| No consideration of harm | Add informed consent, privacy and escalation |

## 11. Mini-project

Write a two-page research memo for a fictional campus study-skills intervention: claim, design, inclusion rules, validation, possible confounders, table of invented outcomes, limitations and decision.

## 12. Knowledge check (answers)

1. **What makes causality harder than correlation?** Alternative explanations.
2. **Why randomize when ethical and feasible?** Reduce systematic differences on average.
3. **Does randomization guarantee perfectly balanced small groups?** No.
4. **What is leakage?** Information not legitimately available at prediction time enters training/evaluation.
5. **What should a report include?** Effect size, sample sizes, uncertainty, limitations and methods.

## 13. Offline option

Use a paper table for Group A/B; label all values as synthetic, and critique three plausible confounders.

## 14. Assessment: independent mastery

For each ordinary DSC01–DSC05 lesson, award 5 points each for (a) vocabulary and conceptual accuracy, (b) guided or honest simulated task, (c) independent different-data task, (d) checkable computations/evidence, (e) limitations and troubleshooting, and (f) privacy/accessibility/clear reporting. **Total = 30; suggested mastery = 24/30**, subject to critical ethics and evidence conditions. For **DSC-C**, use its dedicated 100-point rubric in Section 9 instead.

## 15. Recommended next step and further reading

**Prerequisites:** [DSC04](DSC04.md), [DSC03](DSC03.md), [F12](F12.md)  
**Next:** [DSC-C](DSC-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Further reading:** [Project Jupyter installation](https://jupyter.org/install), [Python venv guide](https://docs.python.org/3/tutorial/venv.html), [pandas user guide](https://pandas.pydata.org/docs/user_guide/index.html), [Matplotlib documentation](https://matplotlib.org/stable/users/index.html).

**Author verification note:** Written exercises and expected results provided; independently observed novice success, accessibility review and environment-specific execution evidence have not yet been recorded.
