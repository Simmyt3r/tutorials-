# CSC-T01: Scratch: Make a Visual Algorithm for a Two-Question Quiz

**Module ID:** CSC-T01  
**Track:** Computer Science · practical software lesson  
**Audience:** Beginners who completed prerequisites; no unexplained tool navigation assumed  
**Prerequisites:** [CSC01](CSC01.md), [CSC02](CSC02.md), [F02](F02.md)  
**Practical outcome:** Produce and verify a specific training artifact using Scratch editor, desktop or supported browser; paper block flow alternative, or clearly mark unavailable software as NOT RUN.  
**Estimated lesson time:** 4–6 hours including demonstration, guided work and independent task  
**Primary tool:** Scratch editor, desktop or supported browser; paper block flow alternative  
**Cost / access:** Free/local/paper alternative where possible; check current plan, supported OS and login eligibility before real use.  
**Written status:** Authored tutorial; named tool and novice classroom validation **NOT RUN**.  
**Safety:** Do not publish children's identities, voice or photos. Unsupervised online sharing or comments are optional and should respect learner age.

## 1. First, understand the problem

A toy quiz asks '2+3?' and '4−1?', awards one point for each correct answer and displays a total from 0 to 2.

**Show the finished example:** Answer pair 5 and 3 gives 2 points. 5 and 9 gives 1. 0 and 9 gives 0; restarting must reset the score.

Learners should be able to point at the expected result before opening a program. A plausible picture, automatic success message or fluent explanation is not proof of a correct or safe outcome.

## 2. Learning goals

After the lesson, the learner can:

1. Explain what the named software is for using ordinary words.
2. Identify the practice input, requested result and permissions.
3. Follow the guided steps in the intended order.
4. Check the output against an independent hand calculation, input sheet or test table.
5. Reproduce the skill with a different example and document two ways it could fail.

**If stuck:** Review [CSC01](CSC01.md), [CSC02](CSC02.md), [F02](F02.md) before repeating the guided task.

## 3. Task flow and accessible process diagram

~~~mermaid
flowchart LR
    A["State safe outcome"]
    B["Open one named tool"]
    C["Enter synthetic practice data"]
    D["Perform guided task"]
    E["Compare to independent result"]
    F["Document error and handover"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
~~~

**Plain-text explanation:** 1. State safe outcome; 2. Open one named tool; 3. Enter synthetic practice data; 4. Perform guided task; 5. Compare to independent result; 6. Document error and handover. All important meaning appears in text as well as the chart.

**Everyday analogy:** A mechanic identifies a customer's actual problem before replacing a part. Similarly, a software learner defines the correct output and inspects the smallest safe test before assuming their result is valid.

## 4. Vocabulary

| Term | Beginner meaning | Example |
| --- | --- | --- |
| Tool | The program used to complete one task | One named application |
| Practice data | Invented example used in class | Fictional customer or values |
| Checkpoint | Observable outcome to verify | A saved file or formula |
| Evidence | What actually happened | PASS, FAIL, SIMULATED, NOT RUN |
| Variation | New data proving understanding | Changed quantities or names |
| Recovery | Safe response to an error | Undo, verify source, retry |

**Think first:** Explain why the sample data must be invented or explicitly authorized, and why an exercise completed on paper cannot be graded as real tool execution.

## 5. Prepare an honest workspace

- Use a personal or instructor-owned folder named `practice-csc-t01`.
- Review the official source and actual installed version of **Scratch editor, desktop or supported browser; paper block flow alternative**. Do not guess a menu, license, price or supported platform.
- Use the described fake people, requests, prices and filenames only. Do not leak identity documents, client records, employer data, tokens or authentication credentials.
- If the program is unavailable on a learner's device, do the diagram/arithmetic/worksheet route and record **NOT RUN** for the software. Concept learning and practical certification are separate.
- Follow the topic safeguard: Do not publish children's identities, voice or photos. Unsupervised online sharing or comments are optional and should respect learner age.

## 6. Guided practical: watch, follow, then repeat

**Target result:** Answer pair 5 and 3 gives 2 points. 5 and 9 gives 1. 0 and 9 gives 0; restarting must reset the score.

### Step 1: Prepare the goal

Write two questions, correct answers 5 and 3, and define score initially 0 before opening Scratch.

**Expected checkpoint:** Write down exactly what fictional outcome should be produced.

### Step 2: Check the practice data

Explain event blocks, variables, ask-and-wait, condition and loops using paper cards.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 3: Locate tool or menu

Open Scratch in official editor when supported and make a project named Fictional Math Quiz; choose an accessible sprite and avoid private account sharing.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 4: Create first result

Create variable score for all sprites and reset score=0 when green flag clicked; explain why resetting avoids a second run starting at 2.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 5: Continue the calculation

Use ask 'What is 2+3?' and wait; if answer equals '5', change score by 1; else do not add.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 6: Check the intermediate state

Ask 'What is 4-1?' and wait; if answer equals '3', increase score by 1; otherwise preserve old score.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 7: Try an error case

Say or show a final message 'Score: [score] out of 2', not a fake grade or shareable classroom record.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 8: Validate the output

Test four responses combinations: both correct→2, first only→1, second only→1, neither→0.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 9: Save or inspect evidence

Try restart the green flag to verify variable resets instead of accumulating points across attempts.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 10: Prepare handover

Document screenshots of actual blocks only if run; otherwise submit labelled block diagram, test table and error-recovery plan.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 11: Repeat safely

Change one question in a copy and verify expected score logic still works with the updated answer key.

**Expected checkpoint:** Record whether this happened: PASS, FAIL, NOT RUN or SIMULATED.



## 7. Guided variation and model explanation

In pairs, change *one* numerical input, object name or procedure step and predict the new result **before** pressing Run or Save. The partner should compare your expected result with the original task. Repeat once with a deliberately invalid input and explain the safe response.

**Model solution for the main example:** Answer pair 5 and 3 gives 2 points. 5 and 9 gives 1. 0 and 9 gives 0; restarting must reset the score.

### Evidence table

| Check | Expected | Observed or simulated | State |
| --- | --- | --- | --- |
| Account/device authorization | Approved practice scope | Learner fills in | PASS / NOT RUN |
| Input/data accuracy | Matches example and allowed types | Learner fills in | PASS / FAIL |
| Output correctness | Agrees with model answer | Learner fills in | PASS / FAIL / SIMULATED |
| Recovery | Safe and reversible | Learner fills in | PASS / FAIL / NOT RUN |
| Independent task | Changed data completed without hints | Assessor fills in | PASS / FAIL / NOT RUN |

## 8. Independent task: prove transfer

**Your challenge:** Build a quiz with questions '6/2?' expected 3 and '2×4?' expected 8. Provide truth/test table for four answer combinations and a restart test.

**Expected answer/checking guide:** Both correct=2; exactly one correct=1; neither=0; score resets each run. Acceptance does not require a public Scratch account.

**Submit:** Original and modified practice data, source file or paper alternative, labelled process diagram, evidence table, independent answer, short error note, and actual version only if observed. Use explicit **NOT RUN** for absent live operations.

## 9. Troubleshooting and ethics

| What went wrong | Check | How to recover |
| --- | --- | --- |
| Tool does not start or login not permitted | Supported OS/account/plan | Use paper equivalent; mark tool NOT RUN |
| Value or label is wrong | Input and formula/logic | Recalculate independently; correct safe copy |
| Unexpected interface / menu missing | Current official version guide | Record actual UI, do not invent button clicks |
| Lost practice work | Save path/versioned backup | Reopen saved source; restore disposable copy |
| Permission or privacy issue | Owner, data and sharing settings | Stop and obtain authorization |
| Missing evidence | Screenshots or logs never captured | Mark not observed, never fake success |

**Additional safety reminder:** Do not publish children's identities, voice or photos. Unsupervised online sharing or comments are optional and should respect learner age.

## 10. Knowledge questions and answers

1. **What is the practical outcome?** A small, independently checked artifact described at the beginning.
2. **Why use changed data?** It detects copying without understanding.
3. **What proves a software action occurred?** A truthful observation or artifact, not a planned set of instructions.
4. **What if the app is unavailable?** Use the paper route and keep tool proficiency unclaimed.
5. **What must not be shared?** Any confidential, unauthorized or personal information.

## 11. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Explains purpose and vocabulary | 5 |
| Uses correct input and labelled diagram | 5 |
| Guided workflow and check | 5 |
| Independent changed-data exercise | 5 |
| Error handling, permissions and privacy | 5 |
| Reproducible evidence and presentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no unsafe conduct. Classroom pilots, named-software tests and permissions should be assessed separately before publishing a validated course.

## 12. Accessibility, offline fallback and facilitator guidance

Use descriptive links, keyboard-friendly commands, readable large-print tables and explicit text descriptions of diagrams. For Android-only or low-bandwidth learners, provide a printed worksheet with exact practice inputs and the model-check table. Teach one short step at a time and include a demonstrated recovery from a mistake. A simulated exercise can teach the principle, but is not equivalent to hands-on competency with the named product.

## 13. References

**Primary product documentation:** https://scratch.mit.edu/ideas  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).

**Verification boundary:** This lesson is complete as written instructional content. No real novice participant, external software/account operation, production database, client interview or deployed platform is claimed to have been tested.
