# ICT-T10.5: Sort, Filter and Make One Honest Chart

**Module ID:** ICT-T10.5  
**Path:** Basic ICT → Spreadsheets · micro-lesson 5  
**Prerequisite:** [ICT-T10 foundation](ICT-T10.md), [previous micro-lesson](ICT-T10.4.md)  
**Duration:** 75 minutes  
**Finished outcome:** Explore five dummy item values without scrambling rows or misleading readers.  
**Required software:** LibreOffice Calc (free) or approved equivalent; offline paper alternative.  
**Status:** Authored; no real novice/device tool execution certified.  
**Ethics:** Entirely invented financial figures; never assume actual orders or payments.

## 1. The problem to solve

A new learner must do one small spreadsheet task before moving to the next. Work from a clear expected result, repeat with different data, then demonstrate independently. No purchased subscription or sharing of real student/business records is necessary.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Validated data table]-->B[Select entire table]
 B-->C[Sort with headers]
 C-->D[Filter category or amount]
 D-->E[Create small chart]
 E-->F[Explain axes and units]
~~~

**Text alternative:** Start with an original practice workbook, perform the stated action, verify the cells/output, safely save it and describe the result without relying on chart colours.

## 3. Words to learn

**Sort** reorders rows by one field. **Filter** temporarily shows a subset without deleting the other records. **Header row** must be excluded from data order. **Bar chart** compares amounts by category. **Axis** gives unit/scale. **Source note** describes data origins.

## 4. Guided exercise: exact steps

1. Open a **copy** of the five-row completed inventory with columns Item, Quantity, Unit price NGN and Line total NGN.
2. Select the **whole contiguous table**, A1:D6. Do not sort only column A: that would detach names from their quantities/prices.
3. Use Data → Sort (or filter/sort control) by `Item` ascending, confirming that headers are recognized. Cross-check Notebook still has quantity 3 and line total 600 after reorder.
4. Turn on filter (Data → AutoFilter or equivalent). Filter to show rows where Quantity greater than or equal to 3; expected Notebook(3), Pencil(5), Folder(4): three visible rows before any change.
5. Restore showing all five records. Verify total remains 2050; filter visibility must not be confused with deletion.
6. Select Item and Line total columns. Insert one bar/column chart, labelling title `Fictional stationery costs` and currency unit `NGN`. If discontiguous selection is difficult, make a separate two-column helper table in the same workbook.
7. Inspect chart: amounts Notebook 600, Pencil 250, Eraser 200, Folder 600, Staple 400. A bar chart can compare amounts but does not explain payment receipts, profit or demand.
8. Describe chart in words and add synthetic-data source note. Check colour/labels and axis baseline where appropriate.
9. Save and reopen the workbook and chart. Provide a plain-text table alternative for accessibility.

## 5. Instructor-guided repeat

A learner selects only Item column before sorting. Explain row-corruption risk and how to undo, restore a backed-up version, and sort whole table.

## 6. Different-data independent challenge

Make a chart of the alternate four-item inventory and explain in three sentences the highest and lowest amount, visible filter state and data limitations.

**Evidence to submit:** Actual file name, editor/OS/version if observed, screenshot or text result with no private data, source/calculation, error or correction and a PASS/FAIL/NOT RUN status. For unavailable software, use paper but mark live actions NOT RUN.

## 7. Worked answer and verification

Quantity ≥3 yields three items; amount sums stay 2050 in complete data. Two categories tie at 600. Filtered view is not proof records were deleted.

## 8. When the result goes wrong

Missing chart labels: use data range or helper table. Sorted names mismatch prices: restore original data and sort entire rows. Chart y-axis truncated without disclosure: correct the scale and caption.

## 9. Five self-check questions and answers

1. What is the intended finished product? **Explore five dummy item values without scrambling rows or misleading readers.**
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

**Next:** [ICT-T10.6](ICT-T10.6.md)  
**Parent practical:** [ICT-T10](ICT-T10.md)  
**Official tool reference:** https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial verification:** Worked values were checked arithmetically during authoring; exact GUI steps and actual learner outcomes require supervised validation on the installed version.
