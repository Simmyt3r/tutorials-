# SDE04: Git, Automated Tests, Documentation and Code Review

**Module ID:** SDE04  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE03](SDE03.md)  
**Practical outcome:** Record two versions of a calculator, run tests and document an inspectable review.  
**Estimated time:** 5–7 hours  
**Primary tool:** Git command-line client (tests may use unittest)  
**Cost / account / platform:** Free Git; local repo needs no GitHub account  
**Content status:** Authored manuscript with scoped local checks described below; independent learner validation pending.  
**Verification scope:** See the targeted verification record; record learner/device execution separately.  

## 1. Start with a familiar problem

Version control records the history of changes. A passing test gives evidence for specific expected behaviour, not proof that the entire product is correct.

**See the end product first:** Record two versions of a calculator, run tests and document an inspectable review. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to:

1. Run meaningful unittest cases from a reproducible project layout.
2. Inspect staged changes and record exact Git revisions.
3. Expose a staged validation regression with a failing test.
4. Write a review tied to an observed diff and retest.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE03](SDE03.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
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

Run code only in a local, personally owned or explicitly approved practice environment. Expected outputs are predictions. See the scoped verification record for author checks; record your own execution separately.


## 7. Worked result and checks

Expected if the SDE02 function is present: three unittest checks pass. The learning artifact includes real terminal output if run, otherwise NOT RUN.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Create a separate late-fee project from SDE02's exercise; initialize a Git repository, add three tests including an invalid day, commit and write a 100-word review.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

### Independent late-fee test module

Place late_fee.py from SDE02 beside this test_late_fee.py:

~~~python
import unittest
from late_fee import late_fee

class LateFeeTests(unittest.TestCase):
    def test_grace_boundaries(self):
        for days, expected in [(0, 0), (3, 0), (4, 25), (7, 100)]:
            with self.subTest(days=days):
                self.assertEqual(late_fee(days), expected)

    def test_rejects_invalid(self):
        for days in [-1, 1.5, True, "4"]:
            with self.subTest(days=days):
                with self.assertRaises(ValueError):
                    late_fee(days)

if __name__ == '__main__':
    unittest.main()
~~~

Run python -m unittest -v from this directory. This contains **two test methods**, with eight subtest inputs; do not report eight separate discovered test methods.

**Make the regression observable:** First record a passing baseline. In a disposable branch change the formula to days*25. The grace-boundary test must fail for days 3 and others. Inspect the diff, explain the omitted grace subtraction, restore the intended formula and rerun. Label this as a staged regression drill.

**Local Git commands:** In a fresh folder, run git init; configure a local practice author if needed; create .gitignore; inspect git status and git diff; explicitly add late_fee.py, test_late_fee.py, README.md and .gitignore; inspect git diff --cached; commit the tested baseline. Run git switch -c practice/grace-regression before the drill. A commit is history, not a deployment.

**Review record:** Requirement/grace rule; exact changed line; failing input and expected/actual value; repaired revision; test command/count/result; remaining untested cases. If no second reviewer is available, label self-review honestly instead of inventing sign-off.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Committing .env; forgetting to run tests; assuming a commit means deployment; force rewriting shared history; tests import wrong module.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **What is a regression test?** A check that exposes the loss of previously required behavior.
2. **Do eight subtest inputs equal eight discovered test methods?** No; the supplied late-fee suite has two methods with eight subtest inputs.
3. **Why inspect git diff --cached?** It shows what is actually staged for the next commit.
4. **What should a review say about a staged bug?** The requirement, changed line, failing input and verified correction.
5. **Does a commit or green test report prove deployment correctness?** No; each establishes only its specific history/check evidence.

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

### Targeted verification — 28 October 2026

Python 3.12.14 ran five test methods across quote/late-fee projects. Git 2.51.1 exercised a temporary baseline, intentional failing-regression branch and passing repair with three commits. No remote review or deployment was performed.

## 14. References and next step

- **Next learning step:** [SDE05](SDE05.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://git-scm.com/docs/gittutorial

**Publication note:** Verification covers only the recorded examples and environment. It does not establish independent novice success, deployed-service behavior or a real-world security review.
