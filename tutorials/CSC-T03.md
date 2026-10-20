# CSC-T03: VS Code Debugger: Breakpoints, Step Over and Inspect State

**Module ID:** CSC-T03  
**Track:** Computer Science · practical software lesson  
**Audience:** Beginners who completed prerequisites; no unexplained tool navigation assumed  
**Prerequisites:** [CSC03](CSC03.md), [SDE-T01](SDE-T01.md)  
**Practical outcome:** Produce and verify a specific training artifact using Visual Studio Code with approved Python extension and interpreter, or clearly mark unavailable software as NOT RUN.  
**Estimated lesson time:** 4–6 hours including demonstration, guided work and independent task  
**Primary tool:** Visual Studio Code with approved Python extension and interpreter  
**Cost / access:** Free/local/paper alternative where possible; check current plan, supported OS and login eligibility before real use.  
**Written status:** Authored tutorial; named tool and novice classroom validation **NOT RUN**.  
**Safety:** Debuggers can expose memory, environment variables and secrets. Use only synthetic local code with safe sample data.

## 1. First, understand the problem

A safe Python script calculates a basket total for prices [20,30,50]. At each loop iteration running total should become 20,50,100.

**Show the finished example:** With prices [20,30,50] total evolves 0→20→50→100. A breakpoint pauses execution but is not an exception.

Learners should be able to point at the expected result before opening a program. A plausible picture, automatic success message or fluent explanation is not proof of a correct or safe outcome.

## 2. Learning goals

After the lesson, the learner can:

1. Explain what the named software is for using ordinary words.
2. Identify the practice input, requested result and permissions.
3. Follow the guided steps in the intended order.
4. Check the output against an independent hand calculation, input sheet or test table.
5. Reproduce the skill with a different example and document two ways it could fail.

**If stuck:** Review [CSC03](CSC03.md), [SDE-T01](SDE-T01.md) before repeating the guided task.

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

- Use a personal or instructor-owned folder named `practice-csc-t03`.
- Review the official source and actual installed version of **Visual Studio Code with approved Python extension and interpreter**. Do not guess a menu, license, price or supported platform.
- Use the described fake people, requests, prices and filenames only. Do not leak identity documents, client records, employer data, tokens or authentication credentials.
- If the program is unavailable on a learner's device, do the diagram/arithmetic/worksheet route and record **NOT RUN** for the software. Concept learning and practical certification are separate.
- Follow the topic safeguard: Debuggers can expose memory, environment variables and secrets. Use only synthetic local code with safe sample data.

## 6. Guided practical: watch, follow, then repeat

**Target result:** With prices [20,30,50] total evolves 0→20→50→100. A breakpoint pauses execution but is not an exception.

### Step 1: Prepare the goal

Calculate intended total by hand 20+30+50=100 before opening debugger.

**Expected checkpoint:** Write down exactly what fictional outcome should be produced.

### Step 2: Check the practice data

Install/open official VS Code, choose owned demo folder and select supported Python interpreter; write actual installed version or NOT RUN.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 3: Locate tool or menu

Save calculate.py with Python list and for-loop. Execute it in terminal to verify expected final result.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 4: Create first result

Open Run and Debug, select supported Python debugger configuration and place breakpoint inside for-loop on the total update line.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 5: Continue the calculation

Start debugging and inspect Variables pane: before first update total should be 0, first price 20.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 6: Check the intermediate state

Use Step Over to process one iteration, track totals 20,50,100 after the addition statements.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 7: Try an error case

Watch Locals/Watch as supported; avoid copying private values if testing on different project.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 8: Validate the output

Set conditional breakpoint for price == 50 if UI supports it; note difference between breakpoint and print debugging.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 9: Save or inspect evidence

Intentionally replace addition with multiplication in disposable copy, detect wrong outcome and restore correct statement.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 10: Prepare handover

Explain debugger call stack, program counter and how to terminate a stuck session safely.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 11: Repeat safely

Submit a trace table with each price, total before and after and actual screenshot/NOT RUN status.

**Expected checkpoint:** Record whether this happened: PASS, FAIL, NOT RUN or SIMULATED.

### Supporting code exercise

~~~python
prices = [20, 30, 50]
total = 0
for price in prices:
    total += price
print('Total:', total)
~~~

This sample is provided as source to inspect and run only on an authorized practice computer. No claim is made that an installed framework, editor, wallet or external service was executed by writing it.


## 7. Guided variation and model explanation

In pairs, change *one* numerical input, object name or procedure step and predict the new result **before** pressing Run or Save. The partner should compare your expected result with the original task. Repeat once with a deliberately invalid input and explain the safe response.

**Model solution for the main example:** With prices [20,30,50] total evolves 0→20→50→100. A breakpoint pauses execution but is not an exception.

### Evidence table

| Check | Expected | Observed or simulated | State |
| --- | --- | --- | --- |
| Account/device authorization | Approved practice scope | Learner fills in | PASS / NOT RUN |
| Input/data accuracy | Matches example and allowed types | Learner fills in | PASS / FAIL |
| Output correctness | Agrees with model answer | Learner fills in | PASS / FAIL / SIMULATED |
| Recovery | Safe and reversible | Learner fills in | PASS / FAIL / NOT RUN |
| Independent task | Changed data completed without hints | Assessor fills in | PASS / FAIL / NOT RUN |

## 8. Independent task: prove transfer

**Your challenge:** Use prices [10,15,25,50], trace total before/after each iteration and predict final value before running.

**Expected answer/checking guide:** Totals after operations: 10,25,50,100; initial 0. Debugging evidence must correspond to actual installed version if claimed.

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

**Additional safety reminder:** Debuggers can expose memory, environment variables and secrets. Use only synthetic local code with safe sample data.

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

**Primary product documentation:** https://code.visualstudio.com/docs/python/debugging  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).

**Verification boundary:** This lesson is complete as written instructional content. No real novice participant, external software/account operation, production database, client interview or deployed platform is claimed to have been tested.
