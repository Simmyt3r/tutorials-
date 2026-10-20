# BUS-T02: LibreOffice Calc: Model Sales, Costs and Break-Even in a Small Shop

**Module ID:** BUS-T02  
**Track:** Business Development · practical software lesson  
**Audience:** Beginners who completed prerequisites; no unexplained tool navigation assumed  
**Prerequisites:** [BUS03](BUS03.md), [BUS04](BUS04.md), [DAN02](DAN02.md)  
**Practical outcome:** Produce and verify a specific training artifact using LibreOffice Calc (offline) or approved spreadsheet equivalent, or clearly mark unavailable software as NOT RUN.  
**Estimated lesson time:** 4–6 hours including demonstration, guided work and independent task  
**Primary tool:** LibreOffice Calc (offline) or approved spreadsheet equivalent  
**Cost / access:** Free/local/paper alternative where possible; check current plan, supported OS and login eligibility before real use.  
**Written status:** Authored tutorial; named tool and novice classroom validation **NOT RUN**.  
**Safety:** These are illustrative figures, not market quotations or accounts. Do not overwrite actual shop records; always preserve a source copy.

## 1. First, understand the problem

A fictional copy shop prints 10 copies at ₦40 each, spends ₦20 per copy and has ₦100 fixed cost. Sales ₦400, variable cost ₦200 and profit ₦100.

**Show the finished example:** Quantity=10; unit price ₦40; unit variable cost ₦20; fixed overhead ₦100 → profit =10(40−20)−100=₦100. Break-even volume =5 copies.

Learners should be able to point at the expected result before opening a program. A plausible picture, automatic success message or fluent explanation is not proof of a correct or safe outcome.

## 2. Learning goals

After the lesson, the learner can:

1. Explain what the named software is for using ordinary words.
2. Identify the practice input, requested result and permissions.
3. Follow the guided steps in the intended order.
4. Check the output against an independent hand calculation, input sheet or test table.
5. Reproduce the skill with a different example and document two ways it could fail.

**If stuck:** Review [BUS03](BUS03.md), [BUS04](BUS04.md), [DAN02](DAN02.md) before repeating the guided task.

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

- Use a personal or instructor-owned folder named `practice-bus-t02`.
- Review the official source and actual installed version of **LibreOffice Calc (offline) or approved spreadsheet equivalent**. Do not guess a menu, license, price or supported platform.
- Use the described fake people, requests, prices and filenames only. Do not leak identity documents, client records, employer data, tokens or authentication credentials.
- If the program is unavailable on a learner's device, do the diagram/arithmetic/worksheet route and record **NOT RUN** for the software. Concept learning and practical certification are separate.
- Follow the topic safeguard: These are illustrative figures, not market quotations or accounts. Do not overwrite actual shop records; always preserve a source copy.

## 6. Guided practical: watch, follow, then repeat

**Target result:** Quantity=10; unit price ₦40; unit variable cost ₦20; fixed overhead ₦100 → profit =10(40−20)−100=₦100. Break-even volume =5 copies.

### Step 1: Prepare the goal

Create new workbook CopyShop_Practice.ods and explain sheet tab, row, column, cell and formula bar before editing.

**Expected checkpoint:** Write down exactly what fictional outcome should be produced.

### Step 2: Check the practice data

Enter headers A1:Item, B1:Quantity, C1:Price, D1:Unit Cost, E1:Revenue, F1:Variable Cost, G1:Contribution.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 3: Locate tool or menu

In row 2 enter Copies, 10, 40, 20; write E2 = B2*C2, F2 = B2*D2 and G2 = E2-F2.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 4: Create first result

Compare formulas with hand arithmetic: E2=₦400, F2=₦200, G2=₦200. Correct formula references if number differs.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 5: Continue the calculation

Enter fixed overhead 100 in a clearly named summary cell, then define profit = contribution − fixed cost, expecting ₦100.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 6: Check the intermediate state

Calculate contribution per copy 40-20=₦20; calculate break-even volume as fixed cost / contribution = 100/20=5 copies, assuming whole units.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 7: Try an error case

Create a separate row for 8 copies and confirm revenue=320, variable=160, contribution=160, net profit=60.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 8: Validate the output

Insert a simple bar chart of revenue versus variable cost and add title, units and text summary; show zero baseline.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 9: Save or inspect evidence

Protect formulas from inadvertent overwriting through a duplicate practice file or documented undo, not an unreviewed lockout.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 10: Prepare handover

Format Nigerian naira symbol only in display cells, not as embedded text in numeric values. Check how Calc parses regional numbers.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 11: Repeat safely

Save .ods then reopen and verify formulas still calculate. Export CSV only for values when the learner understands loss of formulas.

**Expected checkpoint:** Record whether this happened: PASS, FAIL, NOT RUN or SIMULATED.



## 7. Guided variation and model explanation

In pairs, change *one* numerical input, object name or procedure step and predict the new result **before** pressing Run or Save. The partner should compare your expected result with the original task. Repeat once with a deliberately invalid input and explain the safe response.

**Model solution for the main example:** Quantity=10; unit price ₦40; unit variable cost ₦20; fixed overhead ₦100 → profit =10(40−20)−100=₦100. Break-even volume =5 copies.

### Evidence table

| Check | Expected | Observed or simulated | State |
| --- | --- | --- | --- |
| Account/device authorization | Approved practice scope | Learner fills in | PASS / NOT RUN |
| Input/data accuracy | Matches example and allowed types | Learner fills in | PASS / FAIL |
| Output correctness | Agrees with model answer | Learner fills in | PASS / FAIL / SIMULATED |
| Recovery | Safe and reversible | Learner fills in | PASS / FAIL / NOT RUN |
| Independent task | Changed data completed without hints | Assessor fills in | PASS / FAIL / NOT RUN |

## 8. Independent task: prove transfer

**Your challenge:** Change quantity to 8, selling price to ₦50, unit variable cost ₦30 and fixed to ₦100. Compute profit and break-even volume, then show formulas.

**Expected answer/checking guide:** Profit=8×(50−30)−100=₦60. Break-even 100/20=5 copies. Revenue=₦400, variable cost=₦240, contribution=₦160.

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

**Additional safety reminder:** These are illustrative figures, not market quotations or accounts. Do not overwrite actual shop records; always preserve a source copy.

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

**Primary product documentation:** https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).

**Verification boundary:** This lesson is complete as written instructional content. No real novice participant, external software/account operation, production database, client interview or deployed platform is claimed to have been tested.
