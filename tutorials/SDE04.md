# SDE04: Git, Automated Tests, Documentation and Code Review

**Module ID:** SDE04  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE03](SDE03.md)  
**Practical outcome:** Record two versions of a calculator, run tests and document an inspectable review.  
**Estimated time:** 5–7 hours  
**Primary tool:** Git command-line client (tests may use unittest)  
**Cost / account / platform:** Free Git; local repo needs no GitHub account  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Version control records the history of changes. A passing test gives evidence for specific expected behaviour, not proof that the entire product is correct.

**See the end product first:** Record two versions of a calculator, run tests and document an inspectable review. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE03](SDE03.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Define expected behaviour"]
  B["Initialize repo"]
  C["Add test"]
  D["Commit baseline"]
  E["Make isolated change"]
  F["Retest and review"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Define expected behaviour; 2. Initialize repo; 3. Add test; 4. Commit baseline; 5. Make isolated change; 6. Retest and review. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Commit | Saved revision in project history | Fix invalid-count handling |
| Diff | Changes between versions | One conditional added |
| Branch | Separate line of development | fix/negative-count |
| Regression test | Protects a previously working rule | Zero-copy input |
| Review | Independent check of change | Diff plus test evidence |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Git command-line client (tests may use unittest). Free Git; local repo needs no GitHub account. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Record two versions of a calculator, run tests and document an inspectable review.

1. Copy SDE02's synthetic quote function to a local practice folder; use git --version to check Git exists on your machine.

2. Run git init, then git status. Create .gitignore with __pycache__/ and .venv/ so generated files and virtual environments are not committed.

3. Create test_quote.py with unittest cases for quote(3,True)=420, quote(0,False)=0 and negative copies raising ValueError.

4. Run python -m unittest -v; record number of tests and real PASS/FAIL status. If Python environment unavailable, mark NOT RUN.

5. Inspect git diff and git status; stage only known project files, never personal config, tokens or environment secrets.

6. Commit baseline with a meaningful message such as tests: cover pricing boundaries. Git may ask for a local author identity.

7. Create a branch (git switch -c fix/validation) and deliberately change or fix validation in a copy. Run tests, inspect diff and record observed results.

8. Write a review checklist covering readability, boundaries, error messages, backwards compatibility, sensitive-data exposure and evidence.

9. Write README with how to run tests, expected behaviour, supported Python version as actually observed, and current limitations.

10. Explain merge conflicts conceptually; never force-push or rewrite a shared team's main history as a beginner exercise.


### Executable or inspectable practice fragment

~~~python
import unittest
from printing import quote

class QuoteTests(unittest.TestCase):
    def test_bound_order(self):
        self.assertEqual(quote(3, True), 420)
    def test_free_order(self):
        self.assertEqual(quote(0, False), 0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            quote(-1, False)

if __name__ == '__main__':
    unittest.main()
~~~

Run code only in a local, personally owned or explicitly approved practice environment. The expected outputs below are reasoned checks; no runtime execution is claimed in this lesson.


## 7. Worked result and checks

Expected if the SDE02 function is present: three unittest checks pass. The learning artifact includes real terminal output if run, otherwise NOT RUN.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Create a separate late-fee project from SDE02's exercise; initialize a Git repository, add three tests including an invalid day, commit and write a 100-word review.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

A defensible submission contains source, test file, Git history screenshot or log only if real, reviewed diff, and failed/untested states rather than fictitious evidence.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Committing .env; forgetting to run tests; assuming a commit means deployment; force rewriting shared history; tests import wrong module.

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

**Safety boundary:** Run locally in a private fictional repo unless explicitly authorized; never upload live secrets.

## 14. References and next step

- **Next in this writing batch:** [SDE05](SDE05.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://git-scm.com/docs/gittutorial

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
