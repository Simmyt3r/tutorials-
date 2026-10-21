# ICT-T10.3: Correct Two Wrong Entries and Format Money Safely

**Module ID:** ICT-T10.3  
**Path:** Basic ICT → Spreadsheets · micro-lesson 3  
**Prerequisite:** [ICT-T10 foundation](ICT-T10.md), [previous micro-lesson](ICT-T10.2.md)  
**Duration:** 60–75 minutes  
**Finished outcome:** Identify incorrect values using source evidence, correct them and retain a visible change record.  
**Required software:** LibreOffice Calc (free) or approved equivalent; offline paper alternative.  
**Status:** Authored; no real novice/device tool execution certified.  
**Ethics:** Entirely invented financial figures; never assume actual orders or payments.

## 1. The problem to solve

A new learner must do one small spreadsheet task before moving to the next. Work from a clear expected result, repeat with different data, then demonstrate independently. No purchased subscription or sharing of real student/business records is necessary.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Open fictional inventory]-->B[Compare source note]
 B-->C[Flag discrepancies]
 C-->D[Correct values]
 D-->E[Format currency]
 E-->F[Save corrected version]
~~~

**Text alternative:** Start with an original practice workbook, perform the stated action, verify the cells/output, safely save it and describe the result without relying on chart colours.

## 3. Words to learn

**Validation** checks whether a value fits a rule. **Correction** modifies an incorrect record based on evidence. **Version history** tracks changes. **Currency formatting** changes display, not the underlying number. **Audit note** explains why change was made.

## 4. Guided exercise: exact steps

1. Copy the prior fictional inventory to `fictional_shop_inventory_v2.ods`, preserving a clean version v1.
2. In the copy **deliberately introduce errors**: change Notebook quantity B2 from 3 to 30; change Folder unit price C5 from 150 to 1500. Record that these are planted mistakes.
3. Write the reference note in a separate cell range or accompanying file: `Notebook quantity must be 3; Folder unit price must be 150`. This represents synthetic source evidence.
4. Compare against note. Highlight B2 and C5 (with text note, not colour alone) and add labels `Needs correction` in a separate note column if helpful.
5. Restore B2=3 and C5=150; save a change log with cell, old value, new value, reason and fictional reviewer role. Do not erase history of an actual financial record.
6. Format unit prices as NGN currency consistently. If the program displays `₦200.00`, explain that the underlying numerical amount is still 200.
7. Recalculate quantity: 15, not 42. Save, reopen and verify corrections, numeric types, table headings and source note.

## 5. Instructor-guided repeat

If an underpayment exists in an actual system, it is NOT a data-entry typo to conceal. Compare a toy expected 200 and received 180, report 20 variance rather than rewriting expected 180.

## 6. Different-data independent challenge

Prepare four dummy rows containing three deliberate errors and supply a clear correction register with old/new values and evidence, including one field you leave unchanged pending confirmation.

**Evidence to submit:** Actual file name, editor/OS/version if observed, screenshot or text result with no private data, source/calculation, error or correction and a PASS/FAIL/NOT RUN status. For unavailable software, use paper but mark live actions NOT RUN.

## 7. Worked answer and verification

Notebook B2=3, Folder C5=150, quantity total =15. Changes require traceability; corrected numbers do not establish real sales.

## 8. When the result goes wrong

A cell looks changed but formula input remains text: inspect data type. Ctrl+Z unexpectedly reverts multiple actions: keep backup. Wrong formatting changes arithmetic: ensure value isn't pasted as currency string.

## 9. Five self-check questions and answers

1. What is the intended finished product? **Identify incorrect values using source evidence, correct them and retain a visible change record.**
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

**Next:** [ICT-T10.4](ICT-T10.4.md)  
**Parent practical:** [ICT-T10](ICT-T10.md)  
**Official tool reference:** https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial verification:** Worked values were checked arithmetically during authoring; exact GUI steps and actual learner outcomes require supervised validation on the installed version.
