# QAE-T01: Spreadsheet Test Case Register: Expected, Observed and Defect Evidence

**Module ID:** QAE-T01  
**Track:** Software QA practical tool labs · Level 4  
**Prerequisites:** [QAE01](QAE01.md), [OPS03](OPS03.md)  
**Practical outcome:** Create an inspectable, privacy-safe QA artifact and demonstrate or plan a valid tool operation.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Live tool and novice classroom execution pending.  
**Tool policy:** Only self-owned or explicitly authorized practice accounts and test projects.

## 1. Familiar testing problem

A report that simply says 'it works' cannot be reproduced. The goal here is a small traceable test, whether in a spreadsheet, a local browser runner, Python or a defect tracker.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Requirement IDs]-->B[Rows with steps]
 B-->C[Expected output]
 C-->D[Execute safe scenario]
 D-->E[Record observation]
 E-->F[Link defect and report]
~~~

**Text alternative:** Begin with a clear requirement, create or operate a small test safely, check actual outcome, record the environment, and report faults without leaking sensitive data.

## 3. New vocabulary

Test ID uniquely names a case; precondition sets starting state; status distinguishes PASS/FAIL/NOT RUN/BLOCKED; severity expresses impact; defect reference points to a detailed reproducible report; filter helps review a large table.

## 4. Step-by-step software lab

1. Use LibreOffice Calc, Google Sheets or paper grid. The teaching application is a fictional three-item checklist with tasks A, B and C, not a real campus database.
2. Create sheet Test Cases with headers ID, Requirement, Setup, Steps, Expected, Observed, Status, Environment, Evidence, Owner, Date.
3. Enter TC01: app fresh, check A, expected progress 1 of 3; TC02: check A then B, expected 2 of 3; TC03: save/reload, expected same selected tasks; TC04: storage blocked, expected explicit unsaved error.
4. Do not fill Observed or PASS merely by entering expected results. Until a real app/test exists, Status is NOT RUN and Observed should say Not observed.
5. Use Data Validation dropdown for status values PASS, FAIL, NOT RUN and BLOCKED if supported; maintain distinction between BLOCKED (cannot run due to external condition) and FAIL (ran and contradicted expected result).
6. Set conditional formatting for status if useful, but retain visible status text, not only red/green colours. Freeze header row and enable filtering.
7. Create summary using COUNTIF over status column, e.g. =COUNTIF(G2:G5,"PASS") when column G holds results; function argument separators differ by locale.
8. Use four invented statuses PASS, FAIL, NOT RUN, BLOCKED for arithmetic practice; executed cases are PASS+FAIL=2, execution rate=2/4=50%; pass rate among executed=1/2=50%. This is not actual software quality.
9. Add Defects sheet with BUG-01 linking to TC02, title, reproducible steps and review owner. A colour-coded cell without bug details is insufficient.
10. Export an accessible PDF or CSV if the chosen tool permits, reopen output, redact private environment data and record the exact version.

## 5. Guided exercise with a change

Ten cases show 6 PASS, 2 FAIL and 2 NOT RUN. Compute execution rate 8/10=80%, pass among executed 6/8=75%; never call these percentages defect-free coverage.

## 6. Independent practice

Create 12-case register for a fictional two-field workshop form, including 4 negative cases, status validation, summary formulas and one complete defect report.

**Submit:** Actual code/spreadsheet/issue reference if created, or explicitly labelled paper simulation; command and output record, test statuses PASS/FAIL/NOT RUN, and privacy/permissions checklist.

## 7. Model answer and expected check

The four-row teaching summary has 2 executed of 4=50%, and 1 PASS of 2 executed=50%. Actual execution must be observed, not inferred from worksheet entries.

## 8. Troubleshooting

Status column uses inconsistent words -> validation. Formulas count NOT RUN as failed -> fix denominators. Confidential screenshots -> redact. Excel separators mismatch -> inspect locale.

## 9. Five questions and worked answers

PASS vs NOT RUN? Observed success versus unexecuted. 8/10 executed? 80%. 6/8 pass? 75%. Does colour prove state? No. Why defect link? Traceability.

## 10. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Tool setup and ethical scope | 5 |
| Guided operations or clear simulation | 5 |
| Independent changed-data attempt | 5 |
| Measurable assertions and evidence | 5 |
| Troubleshooting and reproducibility | 5 |
| Data protection and clear explanation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; paper-only submissions do not certify proficiency with Playwright, pytest or GitHub.

## 11. Offline and accessibility route

Use manual expected/output tables with accessible labels and diagrams described in text. Do not require paid accounts; record unavailable command/browser execution as NOT RUN rather than inventing a screenshot.

## 12. Next tutorial and documentation

**Next:** [QAE-T02](QAE-T02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html

**Author QA:** Tutorial directions are authored; any application-specific success must be observed by the learner or a supervised tester.
