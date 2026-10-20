# WEB-T01: Visual Studio Code: Create, Save and Open Your First Page

**Module ID:** WEB-T01  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [I04](I04.md), [I05](I05.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Use Visual Studio Code safely to produce, explain, troubleshoot and verify a tangible learning artifact.  
**Tool/version:** Follow the linked official documentation for the installed version; no local tool session was run by the author in this commit.  
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

If a student saves index.html.txt instead of index.html, the browser may show raw text. Editing and saving real files is the first web-development skill, not a minor technicality.

**Completed example:** After the guided exercise you should have a specific reproducible artifact, plus an evidence table showing what actually happened. Do not mistake expected output for an observed result.

## 2. Learning outcomes

After this lesson the learner should be able to:
1. Explain at least four key terms without reading definitions aloud.
2. Follow the supplied example on a permitted device or correctly trace it on paper.
3. Predict and assess a changed-data variation.
4. Document one failure, one recovery path and what has or has not been tested.
5. Present the work accessibly without exposing private information.

## 3. Visual workflow

~~~mermaid
flowchart LR
 A["Safe starting information"] --> B["Prepare Visual Studio Code"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| Code editor | App for editing programming text |
| Workspace | Opened project folder |
| Explorer | Panel listing files |
| File extension | Suffix such as .html |
| Save | Write edits to disk |
| Preview | Open saved HTML in a browser |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web-t01-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

~~~html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>My first page</title></head>
<body><main><h1>First Web Page</h1><p>I created this page.</p></main></body>
</html>
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. On a computer create a folder named my-first-page in Documents, using the normal file manager.
2. Open VS Code, select File → Open Folder and choose the new folder. Trust only your own safe new folder if the editor prompts for workspace trust.
3. Use the Explorer panel's New File control to create index.html. Check that the true filename does not end in .txt.
4. Type the entire HTML example, including doctype, head, body and closing tags. Identify the page title and visible heading.
5. Save using File → Save or Ctrl+S (Cmd+S on Mac). Check the editor no longer indicates unsaved changes.
6. Find index.html in your file manager, open in a browser and confirm the visible heading is First Web Page.
7. Return to the editor, change the paragraph to I can edit and save. Save, refresh browser and confirm the updated content.
8. Create NOTES.md in the same folder, add a heading and a sentence explaining HTML. Save both files, close and reopen the folder to prove persistence.
9. Write an honest observation record and describe how the activity differs if only an Android text editor is available. No extension marketplace download is required.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Add a second paragraph and verify it appears only after saving and refreshing the correct page.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Create community-notice with index.html and README.md. Use a real tab title, main heading, venue paragraph and fictional contact link. Submit the file listing and your actual save/reopen tests.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

The folder contains index.html and README.md. The .html file has a document doctype, lang, head/title and a main heading; saved text appears on reload. NOTES.md or README.md do not automatically render inside the page.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| HTML printed as text | Wrong extension or application | Verify true index.html extension and browser. |
| Old text appears | File unsaved or wrong tab | Save, locate active file and refresh. |
| Explorer empty | Wrong directory opened | Use File → Open Folder again. |
| Unexpected extension request | Marketplace suggestion | Basic HTML needs no third-party extension. |

**Prerequisite recovery:** Revisit [I04](I04.md), [I05](I05.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

## 12. Transfer to a realistic mini-project

A fictional community training centre asks you to perform the same type of task with new sample information. Identify a user goal, a measurable expected result, one error case, one accessibility adjustment and one privacy safeguard. Produce a short acceptance checklist. If the actual software is unavailable, mark the mini-project as conceptual rather than completed.

## 13. Assessment rubric: 30 points

| Observable criterion | Points |
| --- | ---: |
| Correctly explains tool and vocabulary | 5 |
| Follows safe setup and permission requirements | 5 |
| Completes guided example or labels simulation | 5 |
| Independently adapts to new data | 5 |
| Documents expected/observed tests and a repair | 5 |
| Submits readable, accessible, privacy-safe evidence | 5 |
| **Total** | **30** |

**Suggested written mastery:** 24/30. Essential privacy/authorization failures prevent clearance regardless of score. A paper-only learner can show conceptual readiness but cannot claim a verified application skills badge.

## 14. Five questions with model answers

1. **What does Ctrl+S do?** Saves changes.
2. **What is index.html?** A conventionally named HTML document.
3. **Can index.html.txt replace it?** No; the suffix differs.
4. **Does README.md appear inside the HTML page?** No.
5. **Must extensions be installed?** Not for this lesson.

## 15. Printable, low-data and accessibility adaptation

Draw a folder with index.html and README.md, with arrows from editor → save → browser → refresh.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [I04](I04.md), [I05](I05.md).  
**Next in reverse-authoring queue:** WEB-C (verify the relevant lesson exists before linking).  
**Official reading:** https://code.visualstudio.com/docs/getstarted/getting-started  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.
