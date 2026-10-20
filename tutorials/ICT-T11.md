# ICT-T11: LibreOffice Calc: Make and Verify a Mini-Shop Sales Sheet

**Module ID:** ICT-T11  
**Level and strand:** Essential everyday ICT · single-tool practical  
**Learning prerequisites:** [I07](I07.md), [I01](I01.md)  
**Time:** 4–6 hours, with guided lesson, independent work and review  
**Primary tool:** LibreOffice Calc (Microsoft Excel alternative)  
**Outcome:** Create and independently check the named practice artifact, then repeat with new fictional information.  
**Access/cost:** Use authorized free/supported tools where available; account, OS, provider and access policies vary. Offline paper route is provided.  
**Editorial status:** Authored Markdown; NOT independently software-version-tested, classroom-validated or certified on live devices.

## 1. Why the skill is useful

A campus print shop wants to know the total expected sales from three fictional order lines. A spreadsheet can multiply quantity by unit price and add totals, but a wrong formula range quietly produces convincing wrong numbers.

**Your visible finished result:** The artifact described in section 6 plus test observations. The expected output is a prediction, not a claim that the named tool was run by the author.

## 2. Learning outcomes you can demonstrate

1. Explain at least five important tool terms to a beginner.
2. Identify the correct starting workspace and access permissions.
3. Perform the complete worked example or trace it accurately on paper.
4. Verify saved outputs by reopening or recalculating.
5. Independently change the source information and predict the new result.
6. Explain an error, safe correction and one accessibility or privacy safeguard.

## 3. Process diagram

~~~mermaid
flowchart TD
 A[Enter item and quantities]-->B[Type unit prices]
 B-->C[Compute row totals]
 C-->D[SUM all rows]
 D-->E{Matches manual arithmetic?}
 E-->|No|F[Inspect ranges, number formats and copies]
 F-->C
 E-->|Yes|G[Save ODS and reopen]
~~~

**Text alternative:** Start with preparation, produce the practice artifact, check it through the verification step and either repair an error or record successful completion. The decision path is explained again in the numbered practical below. A diagram describes procedure rather than proving execution.

## 4. Tool vocabulary without jargon

| Term | Plain-English meaning |
| --- | --- |
| Spreadsheet | Rows and columns containing data or formulas |
| Cell reference | Coordinate such as B2 |
| Formula | Calculation expression beginning with = |
| Fill handle | Control for copying a cell/formula |
| SUM | Function adding a range |
| Relative reference | Reference that changes when a formula is copied |

**Quick check:** Give a plain-language example of the first two terms and distinguish the original editable file from any exported copy.

## 5. Tools and a safe first-time setup

Use only a computer/account you own or an authorized class device. Prepare a folder named `ict-t11-practice` and keep fictional materials separate from school records and real confidential projects. Do not paste actual learner names, IDs, passwords, bank receipts or private correspondence into the exercise. Check the installed tool's current official instructions when menus or features differ.

The no-data/paper version builds conceptual skill but **does not verify tool competence**. Record actual tool version, device and observed outcome only if tested.

## 6. Full sample with specified expected output

**Use this invented workbook `mini-shop-practice.ods`:**

| Row | A Item | B Quantity | C Unit price (₦) | D Amount (₦) |
| --- | --- | ---: | ---: | --- |
| 2 | Photocopies | 10 | 40 | `=B2*C2` |
| 3 | Soft binding | 2 | 300 | `=B3*C3` |
| 4 | Hard cover | 1 | 5500 | `=B4*C4` |
| 5 | Total | | | `=SUM(D2:D4)` |

**Expected:** 400 + 600 + 5500 = **₦6,500**. This is a fictional exercise, not a verified business price list or a real transaction.

**Prediction checkpoint:** Identify the input, what operation transforms it, the expected output and the evidence that would show a successful file save.

## 7. Detailed guided practical from zero

1. Open LibreOffice Calc on an authorized computer. Read [I07](I07.md) if rows, columns and cells are unfamiliar.

2. Save a blank workbook as `mini-shop-practice.ods` in an isolated practice folder before entering calculations.

3. In row 1, create the exact headings Item, Quantity, Unit price (NGN), and Amount (NGN) across A1:D1.

4. Type Photocopies, Soft binding, Hard cover in A2:A4. Use invented quantities 10, 2 and 1 in B2:B4.

5. Enter invented unit prices 40, 300 and 5500 in C2:C4. Use numeric cells, not currency strings stored as text.

6. In D2 enter `=B2*C2` and verify expected 400. Explain why the `*` multiplies quantities and unit price.

7. Copy the formula from D2 to D3 and D4 using the supported fill/copy method; inspect each formula rather than assuming copied references shifted correctly.

8. Check D3 is 600 and D4 is 5500 with hand calculations.

9. In A5 type Total and in D5 enter `=SUM(D2:D4)`. Predict and verify 6500 using a calculator or paper addition.

10. Format C and D with suitable currency/number formatting and units. If currency symbol differs from NGN, retain the NGN heading instead of silently changing units.

11. Change B4 from 1 to 2. Predict new D4=11000 and D5=12000, then recalculate and inspect the displayed values.

12. Temporarily replace D4 with a harmless wrong reference `=B4*C3`; identify how an incorrect but valid formula changes the total. Restore the correct formula.

13. Save the workbook, close, reopen and check that row totals and currency values remain numeric and formulas are intact.

14. Provide a 5-row manual test matrix including original result, changed hardcover quantity, wrong-reference case, save/reopen and missing-cell input. Mark actual software actions NOT RUN when applicable.

**Your verification register:**

| Check | Expected result | Real observation | Status |
| --- | --- | --- | --- |
| Authorized start | Own or permitted workspace | Record only if run | PASS / FAIL / NOT RUN |
| Basic operation | Output from section 6 | Record only if run | PASS / FAIL / NOT RUN |
| Independent calculation/format | Consistent result | Record only if run | PASS / FAIL / NOT RUN |
| Changed example | Updated outcome | Record only if run | PASS / FAIL / NOT RUN |
| Reopen/export/access | Original preserved and correct copy | Record only if run | PASS / FAIL / NOT RUN |

## 8. Practice with changed information

Add a fictional `Laminating` row with quantity 3 and unit price ₦200. With hardcover quantity reset to 1, recalculate the total **₦7,100** and update SUM range to include the new row.

Before changing the project, write what you expect to see. Afterwards, record what actually happened. If using paper instead of the named tool, retain expected values but mark the tool test NOT RUN.

## 9. Independent assignment

Build an original four-item student stationery budget using different fictional prices and quantities. Provide per-line formulas, a checked grand total, a changed-quantity calculation, a safe failure case and saved ODS evidence if software was used.

**Deliverable:** Editable source or labelled paper equivalent, an independent modified example, test notes separating expected from observed, a short diagram description and a privacy/accessibility check.

## 10. Worked answer and self-marking notes

Base row results: 400, 600, 5500 and total 6500. Increasing hardcover quantity from 1 to 2 changes it to 11000 and total to 12000. Adding 3 × 200 lamination to the original three rows yields total 7100 when the SUM range includes it.

**Evidence rule:** Correct arithmetic and valid source formatting are necessary, but a saved application artifact must also be opened and verified before tool proficiency can be signed off.

## 11. Frequent mistakes and recovery

| Problem | Why it happens | Safer next action |
| --- | --- | --- |
| Formula displayed literally | Cell formatted as text/leading quote | Use numeric/formula input and re-enter. |
| SUM ignores new row | Range excludes added item | Expand D2:D5 after inserting an item; move total below. |
| Cells display wrong currency | Number format locale different | Record NGN units in headings and format consistently. |
| Incorrect total still looks plausible | Wrong cell reference copied | Independently calculate and inspect formulas. |

**Prerequisite bridge:** [I07](I07.md), [I01](I01.md). Repeat earlier lessons for files, saving, rows/columns, documents or safe sharing as needed.

## 12. Review questions with model answers

1. **What does =B2*C2 mean?** Multiply quantity B2 by price C2.

2. **What is the original total?** ₦6500.

3. **Why use SUM?** Add a defined range of cells.

4. **What happens if a row is excluded?** Total becomes inaccurate.

5. **Does a formula prove a sale took place?** No.

## 13. Different-audience transfer project

Prepare a fresh version of the task for a fictional community training centre where some learners use Android phones and others share a desktop computer. Explain an accessible alternative, avoid real participant data, propose three observable success checks and identify what would remain untested on the other platform.

## 14. Rubric: 30 marks

| Assessment evidence | Points |
| --- | ---: |
| Explains purpose and vocabulary | 5 |
| Safe setup and appropriate permission | 5 |
| Guided tool workflow or correctly labelled simulation | 5 |
| Changed-data independent task | 5 |
| Checks, corrections and truthful evidence | 5 |
| Accessible and organized artifact handover | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30, provided all safety/permission requirements are met. Paper-only outcomes demonstrate learning, not certified platform operation.

## 15. Low-bandwidth or printed route

Draw A1:D5 and calculate every multiplication and sum manually. Label Calc operation NOT RUN if unavailable.

Learners may give oral, signed, enlarged-print or other accessible explanations. Real tool use must never be implied for someone who only reviewed a paper flowchart.

## 16. Official reference and course status

**Prerequisites:** [I07](I07.md), [I01](I01.md)  
**Official help:** https://books.libreoffice.org/en/CG75/CG75.html  
**[Curriculum graph](../tutorial%20graph.md)** · **[TODO tracker](../TODO.md)**.

- [x] Full fictional worked example and expected output.
- [x] Labelled Mermaid diagram and text alternative.
- [x] Detailed software actions, independent practice, worked answers and error recovery.
- [ ] Independently verified against actual named-software versions.
- [ ] Beginner classroom validation and accessibility/technical review.

**Status note:** Written lessons are not evidence of successful applications, real learner completions or software-specific tests.
