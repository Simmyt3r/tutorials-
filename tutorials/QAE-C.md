# QAE-C: Capstone: Test a Small Application and Deliver a Reproducible QA Report

**Module ID:** QAE-C  
**Track:** Software Quality Assurance and Testing · Level 4 capstone  
**Prerequisites:** [QAE01](QAE01.md), [QAE02](QAE02.md), [QAE03](QAE03.md), [QAE04](QAE04.md), [QAE05](QAE05.md)  
**Outcome:** Produce a reproducible test or transparent QA plan against a small authorized application.  
**Time:** 8–12 hours  
**Status:** Authored Markdown; live suite/classroom execution not yet independently validated.  
**Safety:** Synthetic examples and authorized local test resources only. Do not send live payments or expose private users.

## 1. Why this skill matters

Software can look finished while silently losing data. Testing makes behavior observable and separates a developer's intention from a result a learner can independently reproduce.

## 2. Workflow diagram

~~~mermaid
flowchart TD
 A[App scope and expectations]-->B[Test cases and safe data]
 B-->C[Unit and browser testing]
 C-->D[Defect report and repair]
 D-->E[Retest and accessibility]
 E-->F[Transparent release decision]
~~~

**Text alternative:** Begin with a clear user task and expected behavior; create safe inputs; run bounded checks; report true observations; reproduce and correct defects; make a release decision grounded in evidence.

## 3. Beginner definitions

A test plan defines scope, resources and risks; smoke verifies basic readiness; defect is recorded unexpected behavior; reproducibility allows another reviewer to repeat; evidence must match actual execution; residual risk remains when checks are unrun.

## 4. Guided practical from zero

1. Use an original **tiny fictional checklist application** or approved classroom sample. Do not inspect or alter production users' data.
2. Write six requirements: list tasks, select, persist, progress count, reset confirmation and keyboard focus; assign IDs R01–R06.
3. Create test cases for every requirement plus negative cases: empty tasks, storage denied, invalid local data, double tap, 320px width and an offline revisit.
4. Implement or inspect a minimal Python total/progress function and write at least 3 pytest unit tests with synthetic inputs (e.g. [true,false,false] → 1 of 3). Keep external services stubbed.
5. Make manual browser tests: first load, toggle, reopen, reset, narrow width and focus. Record test environment, exact steps, expected, observed and PASS/FAIL/NOT RUN.
6. Prepare a Playwright plan or actual local test for a simple practice page, avoiding external live services. If browsers not installed, do not invent screenshots.
7. Invent a **clearly simulated** persistence defect and show complete bug report with version, steps, actual, expected, severity, owner and evidence needed. Reproduce on a real sample only if permitted.
8. Use defect triage: prioritize essential data loss over cosmetic alignment; require retest and neighboring regression after fix.
9. Create traceability R01–R06 to tests and note coverage gaps. Separate requirements coverage from code lines and platform compatibility.
10. Include keyboard, 200% zoom, textual error labels and privacy/secret exposure manual checks; do not claim WCAG certification from one script.
11. Propose CI gate and results summary with exact count of executed, failed and unexecuted tests. Sample numbers must be marked simulated unless observed.
12. Package TEST_PLAN.md, CASES.md, BUGS.md, environment.md, unit tests if created, browser test file if created, results.md and release_decision.md. A paper design is not runnable tests.
13. Write honest NO-GO if essential persistence/security tests are unrun or failed, and document what must happen before retest.

## 5. Guided repeat

Suppose 12 cases are listed, 7 executed/pass, 1 executed/fail and 4 NOT RUN. Calculate run rate 8/12=66.7% and pass rate of executed 7/8=87.5%; neither establishes all requirements passed.

## 6. Independent exercise

Create another QA pack for fictional login-free library index with 15 tests, 2 detailed defects, 3 unit cases, one browser flow and a defensible go/no-go outcome.

**Submit:** Case IDs, clear expected/observed values, source/test files if actually produced, environment, status PASS/FAIL/NOT RUN and an accessible defect description.

## 7. Worked answer

A capstone qualifies as executed only with actual app/source and test results. Example 8 executed/12 planned is 66.7% execution; 7/8 is 87.5% of executed cases pass.

## 8. Troubleshooting

Test suite only contains expectations → NOT RUN; no reproduction → improve report; fabricated environment → remove; security checks skipped → block release.

## 9. Five questions and model answers

8/12 execution? 66.7%. 7/8 pass among executed? 87.5%. Do unrun tests count PASS? No. Do screenshots alone prove persistence? No. What decides release? Evidence-based gates.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Requirements and traceability | 15 |
| Functional/negative case design | 20 |
| Executed unit or browser evidence | 20 |
| Defects, triage and retesting | 20 |
| Accessibility, privacy and regression | 15 |
| Release recommendation and clarity | 10 |
| **Total** | **100** |

**Suggested mastery:** 80/100. A proposed test suite earns design marks, not executed-testing marks.

## 11. Offline and accessibility alternative

Use an invented state table and hand-check assertions. Draw focus order and state messages on paper. Record physical device, screen-reader or automated CI operations as NOT RUN when tools are not available.

## 12. Continue learning

**Next:** [QAE-T01](QAE-T01.md)  
**Tutorial Graph:** [Curriculum](../tutorial%20graph.md)  
**Documentation:** https://www.w3.org/WAI/test-evaluate/

**Quality boundary:** Tutorial authorship is not proof that the test was executed or that any live product is defect-free.
