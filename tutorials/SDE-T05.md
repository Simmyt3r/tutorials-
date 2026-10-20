# SDE-T05: GitHub Actions: Automate an Authorized Python Test

**Module ID:** SDE-T05  
**Track / level:** Software Engineering · Level 4 practical tool lab  
**Prerequisites:** [SDE04](SDE04.md), [SDE-T04](SDE-T04.md)  
**Practical outcome:** Write a safe CI workflow that installs verified requirements and runs unit tests on a practice pull request.  
**Estimated time:** 4–6 hours  
**Primary tool:** GitHub Actions  
**Cost / account / platform:** GitHub account and own/authorized test repository; hosted runners, allowances and UI can change  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A CI check proves only that specified commands ran in a specific environment. Workflow permissions and dependency pinning matter because CI has access to repository context.

**See the end product first:** Write a safe CI workflow that installs verified requirements and runs unit tests on a practice pull request. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE04](SDE04.md), [SDE-T04](SDE-T04.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Authorize repo"]
  B["Prepare local tests"]
  C["Create workflow YAML"]
  D["Review permissions"]
  E["Run on practice PR"]
  F["Inspect logs and failures"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Authorize repo; 2. Prepare local tests; 3. Create workflow YAML; 4. Review permissions; 5. Run on practice PR; 6. Inspect logs and failures. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| CI | Continuous integration automation | Run tests on pull request |
| Runner | Machine that executes workflow | Ubuntu runner |
| Workflow | YAML automation definition | ci.yml |
| Least privilege | Give only needed rights | contents: read |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: GitHub Actions. GitHub account and own/authorized test repository; hosted runners, allowances and UI can change. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Write a safe CI workflow that installs verified requirements and runs unit tests on a practice pull request.

1. Use a private or public practice repository you own; never activate new workflows on organizational production repos without review.

2. Verify local project structure: printing.py, test_printing.py and reviewed requirements.txt with a real, pinned pytest version if required.

3. Create .github/workflows/tests.yml. Configure trigger push and pull_request, permission contents: read and a single test job.

4. Choose a supported Python 3.x version actually compatible with your project. Avoid specifying non-existent action or Python versions.

5. Add actions/checkout and actions/setup-python from their official repositories, with reviewed pinned commit SHAs for production use; example tags require security review before actual use.

6. Set up installation and test steps: python -m pip install -r requirements.txt then python -m pytest -q. Ensure requirements.txt contains only verified packages/versions.

7. Review workflow for injection: do not interpolate untrusted issue/PR titles into shell, do not expose repository secrets, and avoid pull_request_target for untrusted build code.

8. Commit on a practice branch and open an authorized test PR; observe Checks/Actions tab and classify result PASS/FAIL/NOT RUN.

9. Deliberately alter an assertion inside branch to trigger a harmless failing check, inspect the logs, then revert and verify rerun.

10. Record workflow YAML, job URL only if actually created, OS/Python versions, test outcome, and any limitations. No workflow success is claimed merely because YAML was written.


### Executable or inspectable practice fragment

~~~yaml
name: practice-tests
on: [push, pull_request]
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt
      - run: python -m pytest -q
~~~

**Security note:** This YAML is an educational illustration, not a current verified pinning recommendation. Check supported action releases and replace tag refs with reviewed commit SHAs before real use.

Run code only in a local, personally owned or explicitly approved practice environment. The expected outputs below are reasoned checks; no runtime execution is claimed in this lesson.


## 7. Worked result and checks

Expected conceptual flow: PR -> hosted test run -> visible PASS/FAIL. Without an actual permitted repository run the artifact is WORKFLOW DRAFT, not a passed build.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Draft a workflow for the late-fee sample that runs on PR and reports a failing boundary test; explain what minimal token permissions prevent.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Actions should run only reviewed commands, have read-only contents by default and never print tokens. An observed failed test blocks acceptance until repaired.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Indentation in YAML; missing requirements.txt; secret exposure; untrusted pull_request_target execution; marking draft as passing CI.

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

**Safety boundary:** Treat workflows as executable code with possible credential reach; use authorized repo and least privilege.

## 14. References and next step

- **Next in this writing batch:** [SEC01](SEC01.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.github.com/en/actions

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
