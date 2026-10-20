# QAE05: Browser Regression, Continuous Integration, Test Data and Coverage

**Module ID:** QAE05  
**Track:** Software Quality Assurance and Testing · Level 4  
**Prerequisites:** [QAE04](QAE04.md), [DEV02](DEV02.md)  
**Outcome:** Produce a reproducible test or transparent QA plan against a small authorized application.  
**Time:** 3–5 hours  
**Status:** Authored Markdown; live suite/classroom execution not yet independently validated.  
**Safety:** Synthetic examples and authorized local test resources only. Do not send live payments or expose private users.

## 1. Why this skill matters

Software can look finished while silently losing data. Testing makes behavior observable and separates a developer's intention from a result a learner can independently reproduce.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Known critical flows]-->B[Prepare synthetic fixtures]
 B-->C[Repeat regression tests]
 C-->D[Run bounded CI checks]
 D-->E[Inspect failures and gaps]
 E-->F[Approve or block release]
~~~

**Text alternative:** Begin with a clear user task and expected behavior; create safe inputs; run bounded checks; report true observations; reproduce and correct defects; make a release decision grounded in evidence.

## 3. Beginner definitions

Regression means rechecking previously working behavior; CI runs repeatable checks on code changes; fixture is safe input state; flaky test varies without product change; code coverage counts exercised code not proven correctness; release gate blocks unacceptable risk.

## 4. Guided practical from zero

1. Write top five critical flows for the fictional checklist: load, toggle one task, save/reload, reset confirmation, keyboard access.
2. Create regression suite matrix with test ID, feature, stable synthetic input, expected output, environment, owner and reason it matters. Include a cross-browser/viewport plan but do not claim devices were tested.
3. Distinguish unit tests (function results), integration tests (storage boundary), end-to-end tests (browser task), security/privacy checks and accessibility manual checks.
4. Design no-real-user test data: A, B, C IDs and fake task text. Restore fixture before each test so case order does not change expected state.
5. Explain flaky example: check runs before asynchronous save finishes, so it sometimes reports failure. Prefer waiting for actual UI state over fixed arbitrary sleep.
6. Create CI plan on pull request: dependency install; formatting/static check; unit tests; browser tests where runner supports browsers; artifact/report upload; fail if essential checks fail. Workflows are proposed until truly executed.
7. Compare a green CI result against manual risks: mobile physical-device behavior, screen-reader use, real backup restore and third-party provider behavior may remain untested.
8. Plan coverage reporting with explicit denominator, e.g. five critical behaviors listed, four tested successfully → planned behavior coverage 4/5=80% (assuming tests actually executed). Do not call that percentage line/code coverage.
9. Create failure triage: confirm environment and reproduction, isolate product defect vs test issue, add regression case, fix in branch and rerun before merge.
10. Protect CI: no untrusted PR workflow with write-level production secrets, use least privilege, pinned trusted dependencies where feasible and no sensitive reports uploaded.
11. Finish release recommendation: NO-GO if persistence test is unexecuted or fails, regardless of other green checks.

## 5. Guided repeat

CI passes tests but a real Android keyboard has no visible focus. Explain uncovered acceptance and new manual/automated follow-up.

## 6. Independent exercise

Build 12-case regression plan for a fictional campus reading portal: 4 unit, 4 browser, 2 accessibility, 2 privacy, with a small proposed CI pipeline and no-unknowns release decision.

**Submit:** Case IDs, clear expected/observed values, source/test files if actually produced, environment, status PASS/FAIL/NOT RUN and an accessible defect description.

## 7. Worked answer

Four of five observed essential behavior checks give 80% behavior-test coverage, not 80% code line coverage. Missing essential device test remains a release risk.

## 8. Troubleshooting

Flaky fixed sleeps → event-based waits; fake coverage used as deployment proof → qualify; secrets in CI logs → redact/rotate; fixture modified by prior case → isolate.

## 9. Five questions and model answers

Regression means? Check old behavior again. Does CI equal complete QA? No. What is flaky test? Unstable without product change. 4/5=80% what? Example behavior coverage. Should CI share prod secrets to PR? No.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Define test concept and scope | 5 |
| Guided work or labelled simulation | 5 |
| Independent different-data case | 5 |
| Precise expected/observed results | 5 |
| Fault reporting and safe recovery | 5 |
| Evidence, ethics and accessibility | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. A proposed test suite earns design marks, not executed-testing marks.

## 11. Offline and accessibility alternative

Use an invented state table and hand-check assertions. Draw focus order and state messages on paper. Record physical device, screen-reader or automated CI operations as NOT RUN when tools are not available.

## 12. Continue learning

**Next:** [QAE-C](QAE-C.md)  
**Tutorial Graph:** [Curriculum](../tutorial%20graph.md)  
**Documentation:** https://docs.github.com/en/actions

**Quality boundary:** Tutorial authorship is not proof that the test was executed or that any live product is defect-free.
