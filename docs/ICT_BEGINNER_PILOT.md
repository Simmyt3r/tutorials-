# ICT Beginner Pilot and Tutorial Quality Gate

**Scope:** ICT-T01 through ICT-T20 and the prerequisite zero-to-ICT learner pathway.
**Status (20 October 2026):** Pilot protocol authored. **No participant enrolled, no real beginner test run, and no tool-version sign-off claimed.**
**Source of truth:** [Tutorial graph](../tutorial%20graph.md) and [TODO](../TODO.md).

## 1. Why this gate exists

Having 20 Markdown files is *content coverage*, not evidence that a first-time Android or Windows learner can follow them. The pilot tests instructions, access, accessibility and actual outcomes. A facilitator must document facts rather than award success because a screen looks right.

## 2. Who to include and what permission is necessary

Recruit consenting adult first-time learners, ideally representing Android-only use, a shared Windows PC, low connectivity, and different accessibility needs. Do not infer ability from age, literacy background or disability. An appropriate small initial class can include two to four volunteers, but report actual sample size and do not present it as statistically representative.

Participation must be voluntary, and participants may stop at any time. Do not capture personal identity cards, passwords, phone numbers, screen recordings or identifiable logins. If minors take part in later sessions, follow safeguarding and guardian/institution consent requirements.

**Plain-language facilitator script:**

> We are checking how clear the teaching instructions are, not grading your intelligence. You can stop or ask for help at any time. The files and dates are imaginary. I will note which step works and which step is confusing, without recording your private information.

## 3. Prerequisite readiness

Before attempting tool lessons, confirm the learner can unlock their own device privately, locate a basic app, type a practice sentence, distinguish a file from a folder and explain that mobile data can cost money. Refer back to the Foundation and I-series modules if not yet ready.

Do not force every learner to complete every named desktop and cloud lab on unavailable hardware. Separate **concept demonstration**, **paper simulation**, **assisted tool use** and **independent tool use** in all records.

## 4. Practical ICT route and observable checks

These are **proposed test cases, not results**. Record the installed tool/version and actual device when each case is performed.

| Module | Independent observation required | Safety/accessibility gate |
| --- | --- | --- |
| ICT-T01 | Find Home, Settings and safe Quick Settings without changing paid network controls | No PIN collection; avoid private notifications |
| ICT-T02 | Copy, rename and reopen a harmless text file on Android | Verify actual exported/local format |
| ICT-T03 | Save, copy, move and reopen named Windows files | No changes outside the practice folder |
| ICT-T04 | Type, correct, save and reopen practice text | Confirm exact filename/format |
| ICT-T05 | Distinguish two legitimate URLs and tabs; check source | No unverified downloads |
| ICT-T06 | Save and reopen a correctly addressed practice email **draft** | No real send or exposed recipients |
| ICT-T07 | Upload/retrieve a dummy file with Restricted access | No public editing or real student data |
| ICT-T08 | Create a readable document with headings and restricted sharing | Check role permissions |
| ICT-T09 | Save, reopen and export a structured word-processing document | No real student identifiers |
| ICT-T10 | Calculate a fictional item total with two checked formulas | Manual cross-check of numeric results |
| ICT-T11 | Save and reopen an ODS workbook with corrected formulas | No actual accounts or sales implied |
| ICT-T12 | Build a four-slide deck and verify export | Readable slides; restricted share |
| ICT-T13 | Produce an editable slide deck with notes | Accessible heading/read order |
| ICT-T14 | Build a sample form and test required fields | No actual private responses |
| ICT-T15 | Print to a PDF file, reopen and inspect page count | Avoid physical/shared printer accident |
| ICT-T16 | Identify meeting controls and summarize decisions | No recording without consent |
| ICT-T17 | Create, review and reschedule a conflict-free calendar event | No external invitation; check timezone |
| ICT-T18 | Explain unique secrets and inspect authorized MFA options | Never disclose password, OTP or recovery code |
| ICT-T19 | Make a separate practice backup and restore one file | No device resets, no same-drive disaster-backup claim |
| ICT-T20 | Capture and crop an original object photo | No private people, documents or unwanted location data |

## 5. Run each observation

1. Note the module ID, starting skill, device family, tool version (only if observed), assistive needs volunteered and whether internet is available.
2. Give the learner the lesson and task, using their permitted language or an accessible mode.
3. Ask the learner to predict what should happen and begin without being shown the next button.
4. Observe each action and record independent, assisted, blocked or NOT RUN.
5. If the learner needs a hint, provide appropriate help but **do not** count the assisted step as independent.
6. Record time spent only where actually measured. Do not pressure a learner to rush.
7. Ask what sentence or image was confusing without blaming the participant.
8. Update the smallest relevant instruction and record before/after wording.
9. Re-test with a fresh willing beginner where possible; otherwise mark retest NOT RUN.
10. Sign off only after an authorized reviewer inspects both the practice artifact and the actual evidence.

## 6. Reusable results sheet

Copy this table into a separate session record. Use fictional case codes rather than participant identities.

| Field | Example blank/default |
| --- | --- |
| Case ID | DEMO-ICT-001 |
| Module | ICT-T01 |
| Device/tool/version | NOT YET OBSERVED |
| Task | Locate Quick Settings without changing paid data |
| Expected outcome | Correct control identified |
| Actual observation | NOT RUN |
| Help given | NOT RUN |
| Independent outcome | NOT RUN |
| Accessibility barrier | NOT OBSERVED |
| Privacy issue | NOT OBSERVED |
| Wording to improve | Pending actual observation |
| Retest status | NOT RUN |
| Reviewer sign-off | PENDING |

## 7. Marking and release gates

Each lesson has a 30-point rubric. Use 24/30 as a *proposed* mastery threshold only when the named tool is demonstrably used where required and all essential safety and privacy checks pass. Paper learning may satisfy conceptual criteria but cannot establish skill with an unavailable Google/Windows/Android application.

A lesson is not ready for a verified practical badge until the required source file, saved result, independent attempt, documented reviewer decision, accessibility route and genuine observed evidence are present. Claims such as 100% success, fully tested, or accessibility compliant require appropriate evidence.

## 8. Technical and content review

The script [check_tutorial_integrity.py](../scripts/check_tutorial_integrity.py) performs read-only structural checks: module presence, relative links, code fences and selected documentation clues. It does not verify mathematical answers, software interfaces, hardware safety, FHIR security, tutorial pedagogy or live student competence.

A GitHub Actions [report workflow](../.github/workflows/tutorial-integrity.yml) can run the script in diagnostic mode and upload findings. Do not interpret a green action as proof that Microsoft, Android, Google, GitHub or an IoT simulator was tested. After structural findings are triaged and corrected, switch to strict mode to enforce the structural gate.

## 9. Pilot exit checklist

- [ ] Actual consent and participant access documented without intrusive identity collection.
- [ ] Tool-version and device environments genuinely observed.
- [ ] Critical file/permission/privacy steps completed independently.
- [ ] Every observed instruction blocker has a specific correction or documented exception.
- [ ] At least one revised instruction has an evidence-based retest where feasible.
- [ ] Diagram meaning and alternative routes checked by a reviewer.
- [ ] Rubric result distinguished from conceptual or assisted completion.
- [ ] Instructor/reviewer authorizes course release based on actual evidence.

**Until these boxes are earned, the materials remain authored instructional drafts, even if all Markdown files are present.**


## 10. Extra micro-lesson checkpoint for first-time Android users

The course also contains six finer-grained Android lessons, [ICT-T01.1](../tutorials/ICT-T01.1.md) through [ICT-T01.6](../tutorials/ICT-T01.6.md). Record progress separately for recognizing Home/status bar, Back/Home/Recents, read-only Quick Settings, reversible brightness adjustment, notification privacy and independent device navigation. Conceptual practice is valid but no hands-on proficiency should be claimed until observed with consent.

**Structural audit note:** Initial 2026-10-20 diagnostic report found three relative links that were **intentional Markdown syntax examples**, not repository file links. Those examples have been explicitly marked as inline source snippets, and the auditor has been taught not to mistake inline code for a real link. Remaining content-level warnings (such as capstones without clearly identified worked answers) require human editorial review rather than automatic claims of a pass.
