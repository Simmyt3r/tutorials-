# RES-T02: JupyterLab: A Reproducible Synthetic Research Notebook

**Module ID:** RES-T02  
**Track / level:** Research Methods and Academic Computing · Level 4 practical tool lab  
**Prerequisites:** [RES03](RES03.md), [RES04](RES04.md), [SDE02](SDE02.md)  
**Practical outcome:** Create, restart and rerun a short notebook using only invented observations.  
**Estimated time:** 4–6 hours  
**Primary tool:** JupyterLab with Python (JupyterLab is the main tool in this lab)  
**Cost / account / platform:** Locally installed Python/JupyterLab; setup may require internet and sufficient RAM; offline table fallback  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A notebook shows calculations and their inputs, but hidden execution state can make results impossible for another learner to reproduce.

**See the end product first:** Create, restart and rerun a short notebook using only invented observations. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [RES03](RES03.md), [RES04](RES04.md), [SDE02](SDE02.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Open local workspace"]
  B["Create notebook"]
  C["Enter synthetic data"]
  D["Compute checked summaries"]
  E["Restart and rerun"]
  F["Export with provenance"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Open local workspace; 2. Create notebook; 3. Enter synthetic data; 4. Compute checked summaries; 5. Restart and rerun; 6. Export with provenance. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Cell | Editable code or explanatory unit | Code cell printing a mean |
| Kernel | Process running notebook code | Python interpreter |
| Restart and run all | Check clean execution | No hidden state |
| Provenance | Where data came from | Synthetic generator note |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: JupyterLab with Python (JupyterLab is the main tool in this lab). Locally installed Python/JupyterLab; setup may require internet and sufficient RAM; offline table fallback. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Create, restart and rerun a short notebook using only invented observations.

1. After authorized Python/JupyterLab installation, create an empty folder res-notebook; in a terminal opened there run python -m jupyterlab (on some setups: jupyter lab). Record actual installed versions rather than asserting one.

2. Create Python notebook synthetic-times.ipynb and a Markdown introduction saying the five observations are invented.

3. Enter code: times = [30, 40, 50, 60, 120]; import statistics; print(sum(times), len(times), statistics.mean(times), statistics.median(times)).

4. Run the cell; expected tuple-like printed values: 300 5 60 50 (format may display 60 or 60.0). If an import fails, check that the notebook kernel matches your Python environment.

5. Add a Markdown cell explaining time unit 'seconds', sample size five and the 120-second value; do not imply sampled population.

6. Add separate code to compute range: max(times)-min(times); expected 90.

7. Create success_a=3, n_a=5, success_b=4, n_b=5 and calculate 100*success_a/n_a and 100*success_b/n_b; expected 60.0 and 80.0.

8. Write interpretation: 20 percentage points difference in a fictional illustration, no evidence of causality or statistical significance.

9. Save notebook; use Kernel → Restart Kernel and Run All (menu names may differ by version), then inspect every output and note whether execution actually succeeded.

10. Export the notebook to an appropriate accessible format only if your installation supports it; always submit the .ipynb plus README with environment/version and execution status.

11. With no Jupyter-capable computer, reproduce all arithmetic on a paper worksheet or spreadsheet and explicitly mark notebook execution NOT RUN.


### Executable or inspectable practice fragment

~~~python
import statistics

times = [30, 40, 50, 60, 120]
assert len(times) == 5
assert sum(times) == 300
assert statistics.mean(times) == 60
assert statistics.median(times) == 50
print('Mean:', statistics.mean(times))
print('Median:', statistics.median(times))
print('Range:', max(times) - min(times))
~~~

Run code only in a local, personally owned or explicitly approved practice environment. The expected outputs below are reasoned checks; no runtime execution is claimed in this lesson.


## 7. Worked result and checks

Expected calculation: mean=60, median=50, range=90. Notebook is reproducible only if cells run from a clean kernel without hidden state.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Replace values with [10,20,20,30,70], restart and rerun, export outputs and explain why mean/median differ.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Total 150, mean 30, median 20, range 60. Mark execution PASS only if observed on own machine; otherwise NOT RUN.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Cells run out of order; missing kernel; packages installed in wrong environment; private data embedded; export silently fails.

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

**Safety boundary:** Never upload participant data into hosted notebooks or share tokens/secrets. Local execution is recommended for this synthetic exercise.

## 14. References and next step

- **Next in this writing batch:** [SDE01](SDE01.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://jupyterlab.readthedocs.io/en/stable/

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
