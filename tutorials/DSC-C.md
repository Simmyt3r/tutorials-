# DSC-C: Data Science Capstone: A Reproducible Investigation

**Module ID:** DSC-C  
**Track / level:** DSC · Data Science · L4 specialization  
**Prerequisites:** [DSC01](DSC01.md), [DSC02](DSC02.md), [DSC03](DSC03.md), [DSC04](DSC04.md), [DSC05](DSC05.md)  
**Outcome:** Complete an evidence-backed, reproducible investigation with a documented dataset, quality checks, analysis, honest visualization, uncertainties and a clear decision.  
**Estimated time:** 8–14 hours including practical work  
**Access:** Free/open-source tools when locally installed; computer recommended; no cloud account necessary for the primary route.  
**Safety and ethics:** Synthetic or clearly licensed reusable data only; no actual learner/patient personal records.  
**Status:** Authored Markdown tutorial; technical and novice practical review pending  
**Last tested:** Full lesson not yet independently run with learners; software-version-dependent steps require local verification.

## 1. What you will be able to do

Complete an evidence-backed, reproducible investigation with a documented dataset, quality checks, analysis, honest visualization, uncertainties and a clear decision.

## 2. Workflow map

~~~mermaid
flowchart LR
    Question[Focused research question] --> Source[Licensed public or synthetic data]
    Source --> Clean[Versioned cleaning decisions]
    Clean --> Explore[Explore and summarize]
    Explore --> Infer[Justified inference and caveats]
    Infer --> Reproduce[Clean run and quality review]
    Reproduce --> Report[Accessible report with limitations]
~~~

**Text alternative:** Use permitted synthetic or licensed data to answer a focused question through cleaning, exploration, cautious inference, rerunnable analysis and an accessible report.

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Dataset provenance | Where data came from and permission to use it | source and license |
| Analysis notebook | Executable explanation and calculations | .ipynb |
| Data dictionary | Meaning, unit and allowed values of columns | study_minutes |
| Sensitivity check | See whether justified analytic choices change conclusions | raw vs imputed |
| Reproduction record | Actual steps, versions and verified output | environment + Run All |

## 4. Scenario and data rule

Act as a junior data scientist helping a fictional learning centre make a **non-high-stakes** decision about how to improve practice resources. Use a dataset that is clearly licensed for reuse, or choose the **fully synthetic six-row practice.csv** from [DSC02](DSC02.md). Do not use identifiable student, patient, employer or customer records.

If using an external dataset, record its **exact source URL, retrieval date, license/permission, field definitions, unit of observation, geography and collection limitations**. If using the lesson's invented dataset, explicitly state that it is too small and artificial to support population inference.

## 5. Required project workflow

1. **Question:** e.g., "What differences in recorded study minutes appear between the two synthetic centres?"
2. **Data:** include source snapshot/checksum, data dictionary and permitted uses.
3. **Reproducibility:** record Python/package versions, entry-point notebook/script, and steps to start from a fresh kernel.
4. **Quality:** count original rows, duplicate IDs, missing values and type/range issues.
5. **Cleaning:** preserve originals, justify each rule, and record excluded/modified rows.
6. **EDA:** give descriptive statistics and at least two correctly labelled, accessible figures/tables.
7. **Reasoning:** discuss uncertainty, sample design, selection bias, confounding and why causality cannot be claimed from an observational file.
8. **Sensitivity:** compare at least one sensible alternative handling of missing data, with explanation.
9. **Review:** restart and rerun; verify expected counts/totals independently; produce a plain-language report.
10. **Communication:** recommend an appropriately modest next action, never manufacture certainty.

## 6. Architecture of the submission

~~~text
capstone/
  README.md                 how to reproduce, limitations
  data/                     authorized/synthetic source and dictionary
  notebooks/analysis.ipynb  annotated, runnable narrative
  results/                  summary tables and charts
  report.md                 findings, caveats, recommended next step
~~~

Only include actual files that the learner created; this text is a **suggested layout**, not a claim the repository contains these folders.

## 7. Guided checkpoint on practice.csv

Expected verified checkpoint from the shared file: six original rows, five unique learner IDs, one missing `minutes` among unique learners, and one missing `fee_naira`. A source-row duplicate of L4 must be accounted for. West has three unique learners and East has two. Both centres' **observed** average minutes equal 35; **nothing here establishes relative program effectiveness**.

### Worked answer: a six-row synthetic quality checkpoint

A reproducible correct example reports **six source rows**, **five unique IDs**, and explicitly documents duplicate L4 rather than silently deleting it. After appropriate deduplication there are three West learners and two East learners. One unique record has unknown minutes and one has unknown fee; neither missing value may be entered as zero without a justified rule. The observed average recorded minutes in each centre is **35**, calculated from available observations as described in [DSC02](DSC02.md). This cannot establish a causal effect or population difference. A proper workbook/notebook should document the source, filter rules, count denominators, code/library versions, sensitivity choices and an actual clean rerun if performed.

**Grading decision:** Award conceptual marks for this worked example, but do not award the runnable-notebook portion of the 100-point rubric without an actual independent execution record. This section explains the expected result; it does not claim anyone ran the student's notebook.

## 8. Independent capstone variation

Either use a properly reusable public file or create an original invented dataset containing at least **20 records**, two groups, at least two measured numeric columns and a deliberately documented missing-data case. Provide two research questions and defend why the dataset **can or cannot** support each one.

## 9. Assessment rubric (100 points)

| Area | Max points |
| --- | ---: |
| Research question and ethics | 10 |
| Provenance, license and dictionary | 10 |
| Reproducible environment and execution | 15 |
| Quality audits and defensible cleaning | 15 |
| Descriptive analysis and chart accuracy | 15 |
| Sampling/uncertainty/causal cautions | 15 |
| Sensitivity checks and verification | 10 |
| Clear accessible reporting and decisions | 10 |
| **Total** | **100** |

**Suggested mastery:** 75/100, with all critical conditions passed. **Do not pass** if data lacks reuse permission, the work is non-reproducible but claims otherwise, results are fabricated, missing/duplicates are hidden, or descriptive associations are reported as proven causes.

## 10. Common failure patterns

| Failure | Required correction |
| --- | --- |
| Notebook runs only with cached variables | Restart kernel, Run All; document missing dependencies |
| Unknown reuse rights | Replace with synthetic or clearly licensed data |
| Dramatic chart without denominator | Show n, units, scale and source |
| Missing values silently set to zero | Restore unknown marker; justify any replacements |
| Experimental/causal language from observational data | State association and possible confounders |

## 11. Deliverables and evidence

Submit the actual input snapshot, source/license statement, data dictionary, reproducible notebook/script, environment instructions, checks, figures, report and an assessor checklist. Where software could not run, document **simulation only** and do not claim hands-on execution mastery.

## 12. Reflection questions with model guidance

1. **Why record the source and license?** To establish lawful reuse and provenance.
2. **Does a notebook prove reproducibility by existing?** No; it must run from a clean state.
3. **What changes between raw and cleaned data?** Every change must be explained and counted.
4. **How do you avoid overclaiming?** State sample/design limits and uncertainty.
5. **What next?** A better-collected dataset or a properly designed follow-up study.

## 13. Offline route

Produce a paper data dictionary, hand-clean a small synthetic dataset, calculate summaries, draw labelled charts and explain the limits. A paper solution tests reasoning but not execution of a reproducible software notebook.

## 14. Assessment: independent mastery

For each ordinary DSC01–DSC05 lesson, award 5 points each for (a) vocabulary and conceptual accuracy, (b) guided or honest simulated task, (c) independent different-data task, (d) checkable computations/evidence, (e) limitations and troubleshooting, and (f) privacy/accessibility/clear reporting. **Total = 30; suggested mastery = 24/30**, subject to critical ethics and evidence conditions. For **DSC-C**, use its dedicated 100-point rubric in Section 9 instead.

## 15. Recommended next step and further reading

**Prerequisites:** [DSC01](DSC01.md), [DSC02](DSC02.md), [DSC03](DSC03.md), [DSC04](DSC04.md), [DSC05](DSC05.md)  
**Next:** A further supervised research or machine-learning pathway  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Further reading:** [Project Jupyter installation](https://jupyter.org/install), [Python venv guide](https://docs.python.org/3/tutorial/venv.html), [pandas user guide](https://pandas.pydata.org/docs/user_guide/index.html), [Matplotlib documentation](https://matplotlib.org/stable/users/index.html).

**Author verification note:** Written exercises and expected results provided; independently observed novice success, accessibility review and environment-specific execution evidence have not yet been recorded.
