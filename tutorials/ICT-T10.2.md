# ICT-T10.2: Enter Fictional Names, Quantities and Prices Correctly

**Module ID:** ICT-T10.2  
**Path:** Basic ICT → Spreadsheets · micro-lesson 2  
**Prerequisite:** [ICT-T10 foundation](ICT-T10.md), [previous micro-lesson](ICT-T10.1.md)  
**Duration:** 60 minutes  
**Finished outcome:** Build a five-item inventory with correct text and numeric columns.  
**Required software:** LibreOffice Calc (free) or approved equivalent; offline paper alternative.  
**Status:** Authored; no real novice/device tool execution certified.  
**Ethics:** Entirely invented financial figures; never assume actual orders or payments.

## 1. The problem to solve

A new learner must do one small spreadsheet task before moving to the next. Work from a clear expected result, repeat with different data, then demonstrate independently. No purchased subscription or sharing of real student/business records is necessary.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Name field]-->B[Enter headers]
 B-->C[Enter five products]
 C-->D[Check quantity types]
 D-->E[Format NGN prices]
 E-->F[Verify rows]
~~~

**Text alternative:** Start with an original practice workbook, perform the stated action, verify the cells/output, safely save it and describe the result without relying on chart colours.

## 3. Words to learn

**Header** labels a column. **Record/row** is one fictional item. **Quantity** is a count. **Unit price** is per item, not the total. **Numeric value** can be calculated; a string that looks like `₦300` may be interpreted as text depending on editor/locale.

## 4. Guided exercise: exact steps

1. Open a new spreadsheet and save editable file `fictional_shop_inventory.ods`. The table uses invented shop items, not actual orders.
2. In row 1 type headers: A1 `Item`, B1 `Quantity`, C1 `Unit price NGN`. Keep spelling consistent.
3. Enter rows 2–6 exactly: Notebook | 3 | 200; Pencil | 5 | 50; Eraser | 2 | 100; Folder | 4 | 150; Staple | 1 | 400.
4. Enter numeric unit prices without typing decorative symbols into the value unless your editor parses them correctly. Use **Format Cells → Currency** or custom NGN formatting to display currency while preserving numeric data.
5. Check B2=3 and C2=200, B6=1 and C6=400. Click a numeric cell and inspect formula bar to confirm it is not a sentence.
6. Widen column A if labels are truncated. Bold row 1 and freeze headings if feasible; these are presentation changes, not data correctness.
7. Save, close and reopen. Inspect all five rows and calculate total quantity by hand: 3+5+2+4+1=15. Save evidence without actual client identifiers.

## 5. Instructor-guided repeat

The price for Pencil was entered as the literal text `fifty`. Fix it to number 50, and explain why a numeric type matters for formulas.

## 6. Different-data independent challenge

Make a different 4-row fictional stationery inventory, with two unit-price values changed; submit edited sheet and a separate handwritten quantity check.

**Evidence to submit:** Actual file name, editor/OS/version if observed, screenshot or text result with no private data, source/calculation, error or correction and a PASS/FAIL/NOT RUN status. For unavailable software, use paper but mark live actions NOT RUN.

## 7. Worked answer and verification

Five rows, quantity total 15. C2 is numeric 200 and C6 numeric 400. A successful import does not prove payment was collected.

## 8. When the result goes wrong

Formula shows #VALUE! later: price may be text. Wrong decimal locale: inspect settings rather than deleting separators blindly. No currency NGN option: keep numeric values, name header `NGN`, and document formatting limitation.

## 9. Five self-check questions and answers

1. What is the intended finished product? **Build a five-item inventory with correct text and numeric columns.**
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

**Next:** [ICT-T10.3](ICT-T10.3.md)  
**Parent practical:** [ICT-T10](ICT-T10.md)  
**Official tool reference:** https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial verification:** Worked values were checked arithmetically during authoring; exact GUI steps and actual learner outcomes require supervised validation on the installed version.
