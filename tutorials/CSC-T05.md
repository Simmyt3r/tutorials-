# CSC-T05: diagrams.net: Visualize a Queue, Linked Data and Program Architecture

**Module ID:** CSC-T05  
**Track:** Computer Science · practical software lesson  
**Audience:** Beginners who completed prerequisites; no unexplained tool navigation assumed  
**Prerequisites:** [CSC03](CSC03.md), [TWR-T02](TWR-T02.md)  
**Practical outcome:** Produce and verify a specific training artifact using diagrams.net or paper diagramming, or clearly mark unavailable software as NOT RUN.  
**Estimated lesson time:** 4–6 hours including demonstration, guided work and independent task  
**Primary tool:** diagrams.net or paper diagramming  
**Cost / access:** Free/local/paper alternative where possible; check current plan, supported OS and login eligibility before real use.  
**Written status:** Authored tutorial; named tool and novice classroom validation **NOT RUN**.  
**Safety:** No real customer names or queue records; architecture diagrams do not automatically prove a live system respects FIFO under concurrency.

## 1. First, understand the problem

A first-in-first-out library help queue receives Learner A, B, C and serves A first. Show enqueue, dequeue and invariants without writing complex code.

**Show the finished example:** After A,B,C enqueue, dequeue, then enqueue D, queue is [B,C,D]. peek() returns B. A stack would behave differently.

Learners should be able to point at the expected result before opening a program. A plausible picture, automatic success message or fluent explanation is not proof of a correct or safe outcome.

## 2. Learning goals

After the lesson, the learner can:

1. Explain what the named software is for using ordinary words.
2. Identify the practice input, requested result and permissions.
3. Follow the guided steps in the intended order.
4. Check the output against an independent hand calculation, input sheet or test table.
5. Reproduce the skill with a different example and document two ways it could fail.

**If stuck:** Review [CSC03](CSC03.md), [TWR-T02](TWR-T02.md) before repeating the guided task.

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

- Use a personal or instructor-owned folder named `practice-csc-t05`.
- Review the official source and actual installed version of **diagrams.net or paper diagramming**. Do not guess a menu, license, price or supported platform.
- Use the described fake people, requests, prices and filenames only. Do not leak identity documents, client records, employer data, tokens or authentication credentials.
- If the program is unavailable on a learner's device, do the diagram/arithmetic/worksheet route and record **NOT RUN** for the software. Concept learning and practical certification are separate.
- Follow the topic safeguard: No real customer names or queue records; architecture diagrams do not automatically prove a live system respects FIFO under concurrency.

## 6. Guided practical: watch, follow, then repeat

**Target result:** After A,B,C enqueue, dequeue, then enqueue D, queue is [B,C,D]. peek() returns B. A stack would behave differently.

### Step 1: Prepare the goal

Introduce queue as a line where first arrival is served first; contrast with stack last-in-first-out.

**Expected checkpoint:** Write down exactly what fictional outcome should be produced.

### Step 2: Check the practice data

Define operations enqueue(x) adds at rear and dequeue() removes front, plus peek() reads front.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 3: Locate tool or menu

Draw three boxes A,B,C left to right with FRONT label at A and REAR label at C; avoid misleading arrow directions.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 4: Create first result

Show dequeue removes A, resulting queue [B,C] and FRONT now B.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 5: Continue the calculation

Show enqueue D adds D at rear, resulting queue [B,C,D], preserving FIFO.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 6: Check the intermediate state

Write trace table for initial [], enqueue A, enqueue B, enqueue C, dequeue, enqueue D, peek. Expected peek B.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 7: Try an error case

Create a second architecture diagram where request form → validation → queue → staff desk → completed record; label input, output and error paths.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 8: Validate the output

Review arrow labels: arrows indicate data movement, not necessarily human authority; include a rejected invalid request branch.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 9: Save or inspect evidence

Using diagrams.net add labelled connectors and save editable .drawio; export to image/PDF and verify readability if tool available.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 10: Prepare handover

Write complete text equivalent of every queue state and all architecture relationships, and check contrast and sensible reading order.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 11: Repeat safely

Identify a wrong diagram where D appears at front and explain why it breaks FIFO, then correct it.

**Expected checkpoint:** Record whether this happened: PASS, FAIL, NOT RUN or SIMULATED.



## 7. Guided variation and model explanation

In pairs, change *one* numerical input, object name or procedure step and predict the new result **before** pressing Run or Save. The partner should compare your expected result with the original task. Repeat once with a deliberately invalid input and explain the safe response.

**Model solution for the main example:** After A,B,C enqueue, dequeue, then enqueue D, queue is [B,C,D]. peek() returns B. A stack would behave differently.

### Evidence table

| Check | Expected | Observed or simulated | State |
| --- | --- | --- | --- |
| Account/device authorization | Approved practice scope | Learner fills in | PASS / NOT RUN |
| Input/data accuracy | Matches example and allowed types | Learner fills in | PASS / FAIL |
| Output correctness | Agrees with model answer | Learner fills in | PASS / FAIL / SIMULATED |
| Recovery | Safe and reversible | Learner fills in | PASS / FAIL / NOT RUN |
| Independent task | Changed data completed without hints | Assessor fills in | PASS / FAIL / NOT RUN |

## 8. Independent task: prove transfer

**Your challenge:** Diagram fictional service queue starting [], enqueue X,Y,Z, dequeue twice, enqueue W. Provide final queue and peek value with text alternative.

**Expected answer/checking guide:** Final [Z,W], peek Z. Both removals occur from front in X,Y order. Diagram arrows and labels must agree.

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

**Additional safety reminder:** No real customer names or queue records; architecture diagrams do not automatically prove a live system respects FIFO under concurrency.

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

**Primary product documentation:** https://www.drawio.com/doc/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).

**Verification boundary:** This lesson is complete as written instructional content. No real novice participant, external software/account operation, production database, client interview or deployed platform is claimed to have been tested.
