# QAE03: Defect Reproduction, Severity, Debugging and Retesting

**Module ID:** QAE03  
**Track:** Software Quality Assurance and Testing · Level 4  
**Prerequisites:** [QAE02](QAE02.md), [NET04](NET04.md)  
**Outcome:** Produce a reproducible test or transparent QA plan against a small authorized application.  
**Time:** 3–5 hours  
**Status:** Authored Markdown; live suite/classroom execution not yet independently validated.  
**Safety:** Synthetic examples and authorized local test resources only. Do not send live payments or expose private users.

## 1. Why this skill matters

Software can look finished while silently losing data. Testing makes behavior observable and separates a developer's intention from a result a learner can independently reproduce.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Observe abnormal behavior]-->B[Reproduce safely]
 B-->C[Capture expected vs actual]
 C-->D[Classify impact]
 D-->E[Fix in controlled branch]
 E-->F[Retest and regression]
~~~

**Text alternative:** Begin with a clear user task and expected behavior; create safe inputs; run bounded checks; report true observations; reproduce and correct defects; make a release decision grounded in evidence.

## 3. Beginner definitions

Bug is unexpected behavior; reproduction steps enable others to observe it; severity is user/business impact; priority is scheduling decision; root cause is underlying defect; retest verifies specific fix; regression checks neighboring features.

## 4. Guided practical from zero

1. Imagine a **hypothetical** checkbox persistence defect: after selecting A, progress shows 1 of 3, but after reload returns 0 of 3. Do not imply this is a confirmed issue in a real app.
2. Write report fields: title, build version, browser/OS, test account dummy state, prerequisites, exact numbered steps, expected, actual, screenshot/log pointer, reproducibility and impact.
3. Example concise title: Checklist task A loses saved state after reload on practice build v0.1. Give numbered reproduction: clear test data, open page, check A, wait for Saved, reload, observe count.
4. Define local severity rubric: Blocker=data loss/security or essential flow impossible; Major=main task unreliable; Minor=recoverable confusion; Cosmetic=appearance. Distinguish severity from priority which depends on urgency/team capacity.
5. Make hypothesis list: storage write error, wrong key, save race, stale cache. Hypotheses are not proven until tested; observe console error, storage entry and controlled version changes.
6. Avoid collecting raw logs with student information or secrets. In a local test, inspect only safe sample values and redact before reporting.
7. Create minimal reproduction: reduce app to one checkbox and storage operation on a disposable origin; isolate browser version and whether private mode blocks persistence.
8. After developer changes storage handling, repeat exactly the reported steps in same conditions. A retest is PASS only if observed state persists.
9. Add regression around other tasks B/C, Reset, offline mode and invalid JSON, because fixing one case can break another.
10. Set outcome as Fixed/Not fixed/Cannot reproduce/Deferred, with reviewer and evidence; never close merely because someone wrote Fixed in a comment.

## 5. Guided repeat

A release manager calls a tiny icon alignment defect Critical while a lost learner draft is Minor. Correct severity based on consequence, then consider business priority separately.

## 6. Independent exercise

Write four complete fake defect reports (data loss, wrong error label, broken link, colour contrast), with severity, reproduction, owner and retest plan.

**Submit:** Case IDs, clear expected/observed values, source/test files if actually produced, environment, status PASS/FAIL/NOT RUN and an accessible defect description.

## 7. Worked answer

A repeatable report states exact steps and evidence. 'Fixed' without retest is unverified, even when code changed or a PR merged.

## 8. Troubleshooting

Cannot reproduce → collect environment/input; logs leak tokens → redact; severity inflated → calibrate impact; fix not retested → mark awaiting QA.

## 9. Five questions and model answers

Severity vs priority? Impact vs scheduling. What is minimal reproduction? Smallest fault case. What is retest? Specific fix validation. Does merge mean fixed? Not necessarily. Should secrets go into issue? No.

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

**Next:** [QAE04](QAE04.md)  
**Tutorial Graph:** [Curriculum](../tutorial%20graph.md)  
**Documentation:** https://docs.github.com/en/issues/tracking-your-work-with-issues/about-issues

**Quality boundary:** Tutorial authorship is not proof that the test was executed or that any live product is defect-free.
