# QAE-T04: GitHub Issues and Projects: Report, Reproduce and Close a Defect

**Module ID:** QAE-T04  
**Track:** Software QA practical tool labs · Level 4  
**Prerequisites:** [QAE03](QAE03.md), [PM-T02](PM-T02.md)  
**Practical outcome:** Create an inspectable, privacy-safe QA artifact and demonstrate or plan a valid tool operation.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Live tool and novice classroom execution pending.  
**Tool policy:** Only self-owned or explicitly authorized practice accounts and test projects.

## 1. Familiar testing problem

A report that simply says 'it works' cannot be reproduced. The goal here is a small traceable test, whether in a spreadsheet, a local browser runner, Python or a defect tracker.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Authorized practice repo]-->B[Reproducible bug issue]
 B-->C[Severity and labels]
 C-->D[Assign review owner]
 D-->E[Link fix and retest]
 E-->F[Close with evidence]
~~~

**Text alternative:** Begin with a clear requirement, create or operate a small test safely, check actual outcome, record the environment, and report faults without leaking sensitive data.

## 3. New vocabulary

Issue records defect and state; label categorizes; assignee handles work; linked pull request proposes fix; milestone groups work; Project gives status/priority fields; close reason describes resolution but is not proof without evidence.

## 4. Step-by-step software lab

1. Use a GitHub repository you own or were explicitly invited to administer. Never paste security tokens, production environment files, student identity documents or screenshots revealing private URLs.
2. Prepare a fictional bug on a tiny checklist practice app: after user checks A, refresh returns 0 of 3. Label BUG EXAMPLE unless reproduced in an actual authorized app.
3. Draft issue title Checklist selection lost after reload in practice build v0.1. Include environment (browser/OS version if actually known), prerequisites, steps, expected 1 of 3, observed 0 of 3 only if genuinely witnessed.
4. Create or paper-draft a GitHub Issue. Use numbered reproduction steps and attach only authorized redacted logs/screenshots. Note severity Major for lost non-sensitive progress; priority depends on release impact.
5. Add labels bug and needs-reproduction when supported. Do not invent an organization-wide label taxonomy. Assign yourself or an authorized collaborator only if permitted.
6. Link issue to a practice Project status In progress or triage queue if your repo/workspace supports it. If Projects unavailable, a Markdown issue register is a valid alternate route.
7. Sketch a small PR diff fixing storage write behavior, with a targeted regression test name. A PR link is not evidence a fix passed until checks and manual retest occur.
8. Run or plan exact retest steps on controlled build and report PASS/FAIL/NOT RUN. Repeat other task toggles, Reset and denied storage as neighboring regression checks.
9. Only close as completed after evidence and assigned reviewer approval. If unresolved, label blocked or awaiting reproduction rather than forcing closure.
10. Create handover summary: issue link (only if real), release version, severity, fix owner, verification environment, known limitation and follow-up check.

## 5. Guided exercise with a change

PR has merged, but a local reload test was never run. Explain why issue should remain awaiting verification or carry an explicit unvalidated state.

## 6. Independent practice

Write two GitHub-style issues for a fictional library form: one missing required-field error and one keyboard focus loss; include severity, repro, test and closure gate.

**Submit:** Actual code/spreadsheet/issue reference if created, or explicitly labelled paper simulation; command and output record, test statuses PASS/FAIL/NOT RUN, and privacy/permissions checklist.

## 7. Model answer and expected check

Defect reports separate expected/observed and protect data. An issue closed via workflow rule alone does not establish behavior is fixed.

## 8. Troubleshooting

Private log publicly pasted -> remove and report; no steps -> reconstruct; unsupported severity -> use explained local rubric; wrong repository -> stop; no retest -> keep pending.

## 9. Five questions and worked answers

Issue purpose? Track work/bugs. What makes repro? Steps and environment. Is issue closure proof? Not always. Should real secrets be pasted? No. Why retest? Confirm observed repair.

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

**Next:** [RES01](RES01.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://docs.github.com/en/issues/tracking-your-work-with-issues/about-issues

**Author QA:** Tutorial directions are authored; any application-specific success must be observed by the learner or a supervised tester.
