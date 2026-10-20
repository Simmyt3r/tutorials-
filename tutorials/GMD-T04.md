# GMD-T04: Scratch: Create a Three-Question Learning Game

**Module ID:** GMD-T04  
**Level/track:** GMD practical software laboratory · Level 4  
**Prerequisites:** [GMD04](GMD04.md), [Z04](Z04.md)  
**Tool:** Scratch browser editor or authorized offline desktop version  
**Outcome:** Create one reproducible, originally authored educational asset or game prototype with checkable result.  
**Estimated time:** 3–5 hours  
**Status:** Fully authored Markdown; actual tool execution and independent novice testing still pending.  
**Ethics/access:** No unlicensed media, real child data or invented claims of software tests; low-resource paper alternative below.

## 1. Why the tool matters

Start by showing the result: a small, readable and safely reusable digital artefact. Teach one program at a time. Introduce buttons and terminology before expecting learners to use them without prompts.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[New Scratch project]-->B[Sprites and variables]
 B-->C[Three answer checks]
 C-->D[Score update]
 D-->E[Restart test and save]
~~~

**Text description:** Set up a permitted project, construct the asset or controls, test feedback and export, then reopen output and record faults.

## 3. Concepts in plain language

**Input** is what the learner clicks/draws/types. **Project** is the editable source. **Preview/Play** shows a working view inside an editor. **Export** creates a separate deliverable that must be tested independently. **Evidence** is actually observed behavior, not an anticipated result.

## 4. Follow-along practical

1. Open the Scratch editor from scratch.mit.edu or a permitted offline installation. You do not need to share the project publicly to learn the blocks.
2. Create a practice project named SeedSorter. Display stage heading: "Classify the practice seeds". Create visible variable score. On green-flag block set score to **0** and round to **1**.
3. Ask a question using the Sensing ask-and-wait block: "Maize belongs to which classroom category?" Model expected answer "Cereal". Use if/else block to check the submitted answer; change score by +1 only if correct, then show feedback.
4. Create Round 2: Cowpea → Legume. Round 3: Rice → Cereal. Each is resolved once. Avoid multiple broadcast listeners that score the same submitted answer twice.
5. After three questions, show "Score X of 3". Test all correct gives 3; all incorrect gives 0; correct/wrong/correct gives 2. Clicking green flag again must reset score to 0.
6. Add readable text labels and optional speech, never sound-only or colour-only correct/incorrect output. Do not collect names of real minors, photos or chat.
7. Choose File → Save to your computer if offered; save .sb3. Reopen saved project in compatible editor and retest actual questions. Record platform and whether a signed-in account was needed.
8. Draw a paper block storyboard if Scratch is inaccessible; never report it as executed software work.

## 5. Repeat with changed details

Replace question 2 with an invented file-type question. What block guarantees the restarted game does not remember old score? set score to 0 when green flag clicked.

## 6. Independent practical assignment

Build a different three-question ICT quiz with 1-point scoring, explicit answer key, 4 correctness tests and save/reopen evidence if run.

**Deliver:** Editable source, exported file if produced, screenshot/text test log, expected outcomes, accessibility solution and rights note. Distinguish NOT RUN from PASS.

## 7. Expected output and answer key

Expected scores 0..3. Correct/correct/wrong=2. File created in Scratch editor must be reopened to prove it saved successfully.

## 8. Troubleshooting and recovery

Old score persists → initialize on green flag. Multiple handlers → centralize answer check. Project not found → inspect save directory. Unclear text → increase readable text.

## 9. Five questions and model answers

Scratch is? Block-programming tool. A variable holds? State. Three correct results? 3. What happens on green flag? Reset. Is online sharing required? No.

## 10. Assessment rubric

| Area | Points |
| --- | ---: |
| Tool purpose, prerequisites and rights | 5 |
| Guided task or honest simulation | 5 |
| Independent changed-data result | 5 |
| Verified output and correct solution | 5 |
| Troubleshooting/retest | 5 |
| Accessibility, ethical conduct, communication | 5 |
| **Total** | **30** |

Mastery suggestion 24/30 with essential evidence/rights conditions passed. Paper-only work cannot be labelled hands-on software proficiency.

## 11. Offline, accessibility and low-hardware alternative

Sketch the UI frames, animation sequence, hierarchy or block arrangement on paper. Provide numbered steps and an audible/visual-text alternative. This proves comprehension of the design but **not** actual use of the program.

## 12. Next lesson and official docs

**Next:** [GMD-T05](GMD-T05.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://scratch.mit.edu/help/

**Verification boundary:** Beginner success, device-specific installation and actual builds still require supervised practice and documented evidence.
