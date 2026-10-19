# DSC03: Sampling, Probability, Distributions and Statistical Uncertainty

**Module ID:** DSC03  
**Track / level:** DSC · Data Science · L4 specialization  
**Prerequisites:** [DSC02](DSC02.md), [F03](F03.md), [F04](F04.md)  
**Outcome:** Compute simple probabilities and sample proportions, distinguish sampling from random assignment and explain uncertainty without claiming unwarranted certainty.  
**Estimated time:** 3–5 hours including practical work  
**Access:** Free/open-source tools when locally installed; computer recommended; no cloud account necessary for the primary route.  
**Safety and ethics:** Synthetic or clearly licensed reusable data only; no actual learner/patient personal records.  
**Status:** Authored Markdown tutorial; technical and novice practical review pending  
**Last tested:** Full lesson not yet independently run with learners; software-version-dependent steps require local verification.

## 1. What you will be able to do

Compute simple probabilities and sample proportions, distinguish sampling from random assignment and explain uncertainty without claiming unwarranted certainty.

## 2. Workflow map

~~~mermaid
flowchart TD
    Question[Population question] --> Sample[Sampling plan and coverage]
    Sample --> Obs[Observed sample]
    Obs --> Estimate[Estimate plus uncertainty]
    Estimate --> Check{Selection bias or assumptions?}
    Check -->|Yes| Limit[State limits or redesign]
    Check -->|No| Report[Report estimate cautiously]
~~~

**Text alternative:** flowchart TD
    Question[Population question]  leads to  Sample[Sampling plan and coverage]
    Sample  leads to  Obs[Observed sample]
    Obs  leads to  Estimate[Estimate plus uncertainty]
    Estimate  leads to  Check{Selection bias or assumptions?}
    Check  leads to |Yes| Limit[State limits or redesign]
    Check  leads to |No| Report[Report estimate cautiously].

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Population | Entire group a question concerns | all learners in a school |
| Sample | Observed subset | 100 respondents |
| Random sample | Selection gives known inclusion chances | random IDs |
| Sampling bias | Some groups over/under-represented | only online volunteers |
| Standard error | Approximate sampling variability of an estimate | variability of p-hat |
| Confidence interval | Interval produced by a method with stated long-run coverage under assumptions | rough range |

## 4. Start with a bag, not a formula

Imagine a bag of 3 red and 2 blue identical tokens. If you mix thoroughly and pick one token randomly, probability of red is **3/5 = 0.60**. With replacement, five draws are not guaranteed to yield exactly three reds; probability describes chances, not a fixed schedule.

## 5. Guided sample-proportion calculation

A **hypothetical simple random sample** of 100 people contains 60 who prefer option A.

~~~text
sample proportion p-hat = 60 / 100 = 0.60
estimated SE = sqrt(0.60 × 0.40 / 100)
             ≈ 0.049
rough normal 95% interval ≈ 0.60 ± 1.96 × 0.049
                          ≈ [0.504, 0.696]
~~~

This is an **approximation** requiring suitable random sampling, sufficiently large counts and a context where dependence and finite-population effects do not invalidate it. It is not a statement that there is a 95% probability the fixed population value sits in this one interval. Sampling uncertainty also excludes systematic selection bias and bad measurements.

### Optional reproducible Python

~~~python
import math
n, yes = 100, 60
p = yes / n
se = math.sqrt(p * (1 - p) / n)
lo, hi = p - 1.96 * se, p + 1.96 * se
print(round(p, 3), round(se, 3), round(lo, 3), round(hi, 3))
~~~

**Expected:** `0.6 0.049 0.504 0.696` after rounding.

## 6. Guided bias discussion

A campus poll is posted only in a smartphone group chat. Why might the response be biased? Smartphone access, group membership and who chooses to reply affect representativeness. **Increasing sample size does not automatically remove this selection bias.**

Contrast:
- *Random sampling* selects whom to measure for population inference.
- *Random assignment* decides who receives an intervention in an experiment for causal comparison.

## 7. Independent task

A hypothetical random sample of 100 learners has **50** successful submissions. Compute p-hat, approximate standard error and normal 95% interval. Then suppose the 100 came only from volunteers at a technology club: explain whether the result reliably generalizes to the whole college.

## 8. Model answer

`p = 0.5`; `SE = sqrt(0.25 / 100) = 0.05`; rough interval `0.5 ± 0.098 = [0.402, 0.598]`. A convenience sample of club volunteers invalidates the claim of representative college-wide inference, regardless of that calculated interval.

## 9. Mistakes and recovery

| Common error | Better reasoning |
| --- | --- |
| Probability 0.6 means six of every ten draws | Random results vary |
| More volunteers remove bias | Sampling design matters |
| 95% confidence means 95% chance parameter is inside realized interval | Explain frequentist long-run coverage |
| Correlation implies cause | Check design/confounding |
| Treating identical answers as independent by default | Inspect clustering/dependence |

## 10. Mini-project

Propose a fair sample of learners for a fictional public library survey. List population, inclusion rules, response problems, anonymous data collection, and how you would report uncertainty.

## 11. Knowledge check (answers)

1. **What is a population?** Entire group of interest.
2. **How are 3 red and 2 blue token chances computed?** 3/5 red.
3. **Is a big biased sample representative?** Not necessarily.
4. **Random sampling versus assignment?** Selection versus treatment allocation.
5. **What does an interval omit?** Systematic bias and model errors unless explicitly addressed.

## 12. Offline route

Use drawings of colored tokens and arithmetic. If no calculator is available, approximate SE to two decimal places and state rounding.

## 14. Assessment: independent mastery

For each ordinary DSC01–DSC05 lesson, award 5 points each for (a) vocabulary and conceptual accuracy, (b) guided or honest simulated task, (c) independent different-data task, (d) checkable computations/evidence, (e) limitations and troubleshooting, and (f) privacy/accessibility/clear reporting. **Total = 30; suggested mastery = 24/30**, subject to critical ethics and evidence conditions. For **DSC-C**, use its dedicated 100-point rubric in Section 9 instead.

## 15. Recommended next step and further reading

**Prerequisites:** [DSC02](DSC02.md), [F03](F03.md), [F04](F04.md)  
**Next:** [DSC04](DSC04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Further reading:** [Project Jupyter installation](https://jupyter.org/install), [Python venv guide](https://docs.python.org/3/tutorial/venv.html), [pandas user guide](https://pandas.pydata.org/docs/user_guide/index.html), [Matplotlib documentation](https://matplotlib.org/stable/users/index.html).

**Author verification note:** Written exercises and expected results provided; independently observed novice success, accessibility review and environment-specific execution evidence have not yet been recorded.
