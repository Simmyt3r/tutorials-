# EDU-T02: Moodle: Sections, Resource Pages, Quizzes and Gradebook

**Module ID:** EDU-T02  
**Track:** EDU · Practical software labs · L4  
**Prerequisites:** EDU04, EDU03  
**Learning outcome:** Make one checkable learner-facing educational artefact using the stated tool.  
**Expected time:** 2–4 hours (internet or installation time extra).  
**Software / cost / access:** Moodle in an approved local, test or institutional teacher course. Hosting/admin setup is a separate task; interface labels vary by Moodle version and theme.  
**Status:** Authored Markdown; hands-on account, software-version, accessibility and beginner checks not independently executed.  
**Safety:** Fictional educational scenarios and synthetic names only; no real students or private submissions.

## 1. Starting point and goal

The purpose of this tool lab is to convert an observable learning objective into a small teaching artefact, learner task, feedback and a checkable result. Do not confuse an edited draft with real learner performance.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Approved teacher course] --> B[Edit section and page]
 B --> C[Add quiz]
 C --> D[Add 2 questions]
 D --> E[Preview answers]
 E --> F[Inspect gradebook without fake claims]
~~~

**Text alternative:** Follow the arrow sequence to create the learning material, check the response and record only evidence actually observed. Where the diagram includes a decision, repeat a failed step after correction.

## 3. First-time guided practical

1. Ask the Moodle administrator for an **approved sandbox course** with a teacher role, or use an authorized disposable local demonstration. Use invented tasks and no real student accounts.
2. Sign in and open the authorized course. Find **Edit mode** or **Turn editing on**. If no edit control is available, confirm role permissions rather than attempting to access administration.
3. Rename a section **Lesson 1: Save and Reopen**. Under it select **Add activity or resource → Page** (or the equivalent in your theme). Enter the title **Saving a Practice Note**.
4. Fill the resource page with a measurable objective and steps: create folder Practice; type "Library at 2 PM"; save a text file in Practice; close the editor; reopen; explain the result. Structure with headings and an alternative for any diagram.
5. Add a **Quiz** activity. Name it **File Retrieval Check**, mark it as a practice activity, review availability and attempts, and keep it in the sandbox.
6. Within **Questions / Edit quiz** (labels depend on version), add two multiple-choice questions. Q1: What is a folder? **A way to organize files**. Q2: What confirms successful saving? **Reopening the saved file**. Give each 2 points and add explanation feedback.
7. Choose **Preview quiz** if available. With both correct, the configured example should score **4/4**. Try one wrong choice and verify feedback. Preview is not a student attempt and should not be entered as such.
8. Open **Grades / Gradebook** (where permitted) and identify the quiz assessment. Explain how actual permitted student attempts, not teacher previews, would populate grades.
9. Check that course navigation, resource headings, question wording, keyboard path and privacy settings are appropriate. Document Moodle version if known and any differences in menus.

## 4. Guided repeat

Make a third question that tests the difference between copying and moving a file. Add meaningful feedback for incorrect choices; do not assume an automatically recorded grade means competence.

## 5. Independent practice

Build an authorized second section called **Draft Email Safely** with one Page, a three-question quiz, explicit answers, a six-point scoring rubric and a check for no learner-data disclosure.

**Submission:** Saved permitted artefacts, the correct answer, short report of controls used, validation status and one accessibility/low-connectivity alternative. If a tool was inaccessible, submit a clearly marked paper simulation rather than claiming completion.

## 6. Model answer and verification

Expected two-question preview has four possible points: 2 + 2 = 4. Teacher preview proves the question can be displayed, not that any student mastered file saving. Observe a task to prove practical skill.

## 7. Troubleshooting

No editing control → role limitation. Empty quiz → add questions, not only quiz shell. Incorrect grade total → check question weights. Demo resets → record only permitted anonymized evidence. Missing learner rows → previews do not create student results.

## 8. Knowledge questions with answers

1. Resource page holds what? Instructions. 2. What is a quiz? An activity with questions. 3. Is teacher preview a student score? No. 4. What is gradebook? Organized grade results. 5. Missing Edit button? Ask admin.

## 9. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Concept and tool configuration | 5 |
| Guided task executed (or honestly labelled simulation) | 5 |
| Independent different-task attempt | 5 |
| Answer and real evidence verification | 5 |
| Troubleshooting and recovery | 5 |
| Privacy, accessibility and communication | 5 |
| **Total** | **30** |

**Suggested passing:** 24/30, subject to privacy, permission and evidence integrity. Paper simulation checks **planning**, not actual tool-operation mastery.

## 10. Offline and accessibility path

On paper or in a Markdown file, outline menu choices, write a sample teaching prompt, provide the correct answer and explain the feedback. Provide text alternatives for diagrams and images; do not rely on colour, sound or high-speed internet alone. Return to the actual tool for hands-on assessment when authorized access becomes available.

## 11. Helpful references and next module

**Prior lessons:** [EDU03 assessment](EDU03.md), [EDU04 accessible delivery](EDU04.md)  
**Next:** [EDU-T03](EDU-T03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guidance:** [Moodle official documentation](https://docs.moodle.org/), [Moodle Quiz activity](https://docs.moodle.org/en/Quiz_activity)

**Author verification:** Menu guidance was checked against official resources where available in October 2026, but no tool installation, account access or novice usage was executed during writing.
