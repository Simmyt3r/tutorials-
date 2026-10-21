# ICT-T10.4: Write SUM and Multiplication Formulas and Check the Result

**Module ID:** ICT-T10.4  
**Path:** Basic ICT → Spreadsheets · micro-lesson 4  
**Prerequisite:** [ICT-T10 foundation](ICT-T10.md), [previous micro-lesson](ICT-T10.3.md)  
**Duration:** 70–90 minutes  
**Finished outcome:** Calculate five row amounts, quantity sum, and an independently checked overall value.  
**Required software:** LibreOffice Calc (free) or approved equivalent; offline paper alternative.  
**Status:** Authored; no real novice/device tool execution certified.  
**Ethics:** Entirely invented financial figures; never assume actual orders or payments.

## 1. The problem to solve

A new learner must do one small spreadsheet task before moving to the next. Work from a clear expected result, repeat with different data, then demonstrate independently. No purchased subscription or sharing of real student/business records is necessary.

## 2. Workflow diagram

~~~mermaid
flowchart TD
 A[Quantities B and prices C]-->B[Type =B2*C2 in D2]
 B-->C[Fill formula to D6]
 C-->D[Compute =SUM in D7]
 D-->E[Hand-check arithmetic]
 E-->F[Change one input and recalc]
~~~

**Text alternative:** Start with an original practice workbook, perform the stated action, verify the cells/output, safely save it and describe the result without relying on chart colours.

## 3. Words to learn

**Formula** begins with `=`. **Multiplication operator** is `*`. **Cell reference** points to value in another cell. **Fill handle** repeats a formula, adjusting relative row references. **SUM** adds a range; **recalculation** updates results after changes.

## 4. Guided exercise: exact steps

1. Open the corrected practice inventory. In D1 type `Line total NGN`; keep unit prices in C and quantities in B.
2. Select D2 and enter `=B2*C2`. With B2=3 and C2=200, result should be 600 (not 3×200 written as text).
3. Copy/fill D2 formula down through D6. Check D3 uses `=B3*C3`, not `=B2*C2`, to understand relative references.
4. Expected row totals D2=600; D3=250; D4=200; D5=600; D6=400. Write expected values before trusting the display.
5. In B7 enter `=SUM(B2:B6)`; result 15. In D7 enter `=SUM(D2:D6)`; result 2050.
6. Calculate by hand: 600+250+200+600+400=2050. Spreadsheet results and arithmetic must agree; if not, inspect input/data types.
7. Change Pencil quantity from 5 to 6 in a **copy**. D3 becomes 300; new quantity total 16 and overall total 2100. Undo/recover baseline if your saved assignment requires it.
8. Save the revised file and reopen. Record actual observed formula results, not just expected outputs.

## 5. Instructor-guided repeat

Teacher makes D3 a fixed `=5*50` and changes the quantity to 6. Explain why hard-coded numbers fail to update and replace with `=B3*C3`.

## 6. Different-data independent challenge

Use different invented 4-item list: quantities [2,1,4,3], unit prices [100,500,50,200]. Fill formulas and compute total, quantity, then change one price and explain re-calculation.

**Evidence to submit:** Actual file name, editor/OS/version if observed, screenshot or text result with no private data, source/calculation, error or correction and a PASS/FAIL/NOT RUN status. For unavailable software, use paper but mark live actions NOT RUN.

## 7. Worked answer and verification

Original totals 15 units and ₦2050; pencil quantity 6 produces ₦2100 and 16 units. Independent item totals 200+500+200+600=₦1500, 10 units.

## 8. When the result goes wrong

Formula prints as literal string: remove text-format setting and re-enter. #VALUE!: identify nonnumeric input. Autofill points at wrong row: inspect D3 formula. Some editors use locale-specific separators; SUM range `B2:B6` remains conceptually same.

## 9. Five self-check questions and answers

1. What is the intended finished product? **Calculate five row amounts, quantity sum, and an independently checked overall value.**
2. Does seeing a file name prove it reopened correctly? **No; reopen and inspect.**
3. Is a formatted number always valid numeric input? **No; check the underlying cell value.**
4. Can a paper calculation prove actual spreadsheet proficiency? **No; it proves the concept only.**
5. May the fictional figures be presented as real business income? **No.**

## 10. Rubric (30 marks)

| Assessment | Marks |
| --- | ---: |
| Understand labels, terms and purpose | 5 |
| Perform guided action or label simulated route | 5 |
| Independently redo with different values | 5 |
| Reopen and check actual output/arithmetic | 5 |
| Diagnose a failure and preserve data | 5 |
| Accessible, privacy-safe evidence and explanation | 5 |
| **Total** | **30** |

**Proposed mastery:** 24/30 and required independent use of the named software before claiming a software-operation credential.

## 11. Offline/phone access

Draw or print a cell grid, perform arithmetic with a calculator, label all rows/columns and inspect a peer's paper exercise. Mobile spreadsheet apps can work when an approved device permits, but menus, currency settings and offline capability vary. No cloud upload or paid account is required for theoretical work.

## 12. Follow-up and sources

**Next:** [ICT-T10.5](ICT-T10.5.md)  
**Parent practical:** [ICT-T10](ICT-T10.md)  
**Official tool reference:** https://help.libreoffice.org/latest/en-US/text/scalc/guide/formulas.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial verification:** Worked values were checked arithmetically during authoring; exact GUI steps and actual learner outcomes require supervised validation on the installed version.
