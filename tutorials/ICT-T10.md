# ICT-T10: Google Sheets: Enter Data, Calculate Totals and Share Read-Only

**Module ID:** ICT-T10  
**Level and strand:** Essential everyday ICT · single-tool practical  
**Learning prerequisites:** [I07](I07.md), [I11](I11.md)  
**Time:** 4–6 hours, with guided lesson, independent work and review  
**Primary tool:** Google Sheets on an approved account  
**Outcome:** Create and independently check the named practice artifact, then repeat with new fictional information.  
**Access/cost:** Use authorized free/supported tools where available; account, OS, provider and access policies vary. Offline paper route is provided.  
**Editorial status:** Authored Markdown; NOT independently software-version-tested, classroom-validated or certified on live devices.

## 1. Why the skill is useful

A community workshop wants a simple sample stock-cost calculation that can be checked with another person. Google Sheets supports formulas and online sharing, but learners must prevent private data exposure and verify their calculations independently.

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
 A[Create private practice sheet]-->B[Enter rows and prices]
 B-->C[Calculate quantity times price]
 C-->D[SUM row costs]
 D-->E{Matches hand calculation?}
 E-->|No|F[Check cell references and value types]
 F-->C
 E-->|Yes|G[Restrict sharing and document]
~~~

**Text alternative:** Start with preparation, produce the practice artifact, check it through the verification step and either repair an error or record successful completion. The decision path is explained again in the numbered practical below. A diagram describes procedure rather than proving execution.

## 4. Tool vocabulary without jargon

| Term | Plain-English meaning |
| --- | --- |
| Workbook | Spreadsheet file containing sheets |
| Sheet/tab | One worksheet within a workbook |
| Cell | Single data location |
| Formula | Expression calculated by sheet |
| Auto-fill | Copy rule or value across cells |
| Viewer access | Permission to read without changing |

**Quick check:** Give a plain-language example of the first two terms and distinguish the original editable file from any exported copy.

## 5. Tools and a safe first-time setup

Use only a computer/account you own or an authorized class device. Prepare a folder named `ict-t10-practice` and keep fictional materials separate from school records and real confidential projects. Do not paste actual learner names, IDs, passwords, bank receipts or private correspondence into the exercise. Check the installed tool's current official instructions when menus or features differ.

The no-data/paper version builds conceptual skill but **does not verify tool competence**. Record actual tool version, device and observed outcome only if tested.

## 6. Full sample with specified expected output

**Synthetic paper/printing supply plan:**

| Row | A Item | B Qty | C Unit (₦) | D Total (₦) |
| --- | --- | ---: | ---: | --- |
| 2 | Sheets of paper | 20 | 40 | `=B2*C2` |
| 3 | Binding jobs | 2 | 300 | `=B3*C3` |
| 4 | Cover material | 1 | 5500 | `=B4*C4` |
| 5 | Overall | | | `=SUM(D2:D4)` |

**Expected:** 800 + 600 + 5500 = **₦6,900**. Figures are intentionally fictional and should not be quoted as current market prices.

**Prediction checkpoint:** Identify the input, what operation transforms it, the expected output and the evidence that would show a successful file save.

## 7. Detailed guided practical from zero

1. Open Google Sheets in a legitimate approved account with appropriate connectivity. Offline editing is not guaranteed unless configured in advance.

2. Create a Blank spreadsheet and name it `ICT Stock Practice - Fictional`. Keep sharing Restricted.

3. Identify the grid, formula bar, sheet tab, column letters and row numbers. Explain how cell D2 relates to columns and rows.

4. Enter exact heading text into A1:D1 and invented items, quantities and prices into rows 2–4.

5. Type `=B2*C2` into D2 and check expected 800, then fill or copy the formula into D3 and D4.

6. Inspect the formula in D3. It should refer to B3 and C3 rather than repeating B2 and C2.

7. In D5 type `=SUM(D2:D4)` and verify expected 6900 by manually adding 800, 600 and 5500.

8. Use reasonable numeric formatting in columns C and D and include `₦` in column headings so unit is explicit even if locale formatting differs.

9. Change B2 from 20 to 25. Predict D2=1000 and overall total 7100. Observe actual recalculation if online/offline sheet is functioning.

10. Test an input error in a separate practice cell by entering letters in the quantity column. Explain why mixing text with numbers makes formula checking necessary; restore the numeric quantity.

11. Add a second sheet/tab named `Readme` and write `Synthetic figures; no actual orders, no customer information`. Check that the workbook has two tabs.

12. Inspect the Share control and verify that it does not offer public Editor access. If collaborating with an approved peer, grant Viewer unless editing is required and approved.

13. Ask the approved Viewer to check totals only if a real collaborator consents. Otherwise describe the planned review and mark SHARE NOT RUN.

14. Verify the workbook's actual save/sync state. Reopen it and confirm original formulas and explanation tab remain; a visible value before sync is not evidence of cloud persistence.

15. Make a five-test log for base total, changed quantity, text input, restricted access and reload, with PASS/FAIL/NOT RUN.

**Your verification register:**

| Check | Expected result | Real observation | Status |
| --- | --- | --- | --- |
| Authorized start | Own or permitted workspace | Record only if run | PASS / FAIL / NOT RUN |
| Basic operation | Output from section 6 | Record only if run | PASS / FAIL / NOT RUN |
| Independent calculation/format | Consistent result | Record only if run | PASS / FAIL / NOT RUN |
| Changed example | Updated outcome | Record only if run | PASS / FAIL / NOT RUN |
| Reopen/export/access | Original preserved and correct copy | Record only if run | PASS / FAIL / NOT RUN |

## 8. Practice with changed information

Add a row for two fictional printing folders at ₦250 each, and extend the SUM range. With quantity B2 restored to 20, expected new total is **₦7,400**.

Before changing the project, write what you expect to see. Afterwards, record what actually happened. If using paper instead of the named tool, retain expected values but mark the tool test NOT RUN.

## 9. Independent assignment

Create a fictional five-item class-materials cost sheet in Google Sheets. Use independently chosen synthetic figures, auto-filled formulas, two named tabs, view-only sharing plan, data-quality check and observed/not-run reload test.

**Deliverable:** Editable source or labelled paper equivalent, an independent modified example, test notes separating expected from observed, a short diagram description and a privacy/accessibility check.

## 10. Worked answer and self-marking notes

Base total is 6900; changing paper quantity to 25 makes total 7100; returning to 20 and adding two folders costing 250 each makes 7400. The sheet may be accurate as arithmetic while still representing no real purchase.

**Evidence rule:** Correct arithmetic and valid source formatting are necessary, but a saved application artifact must also be opened and verified before tool proficiency can be signed off.

## 11. Frequent mistakes and recovery

| Problem | Why it happens | Safer next action |
| --- | --- | --- |
| Sheet cannot load | Account/network limitations | Switch to offline paper or permitted Calc; do not claim Google Sheets use. |
| Computed value wrong | Text number or wrong reference | Inspect B/C values and formula bar. |
| Collaborator can edit unexpectedly | Sharing role too broad | Set Restricted/Viewer and audit access. |
| New row excluded from total | SUM not expanded | Update range, recheck arithmetic. |

**Prerequisite bridge:** [I07](I07.md), [I11](I11.md). Repeat earlier lessons for files, saving, rows/columns, documents or safe sharing as needed.

## 12. Review questions with model answers

1. **What is a cell?** A row/column intersection.

2. **What is the original total?** ₦6900.

3. **Why restrict sharing?** Protect content against unintended viewers/editors.

4. **Can sheets work offline for everyone automatically?** No.

5. **Does a total show revenue received?** No; it's a fictional calculation.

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

Draw the small workbook grid and a separate Readme tab label. Manually compute totals and create a role access matrix without cloud sharing.

Learners may give oral, signed, enlarged-print or other accessible explanations. Real tool use must never be implied for someone who only reviewed a paper flowchart.

## 16. Official reference and course status

**Prerequisites:** [I07](I07.md), [I11](I11.md)  
**Official help:** https://support.google.com/docs/  
**[Curriculum graph](../tutorial%20graph.md)** · **[TODO tracker](../TODO.md)**.

- [x] Full fictional worked example and expected output.
- [x] Labelled Mermaid diagram and text alternative.
- [x] Detailed software actions, independent practice, worked answers and error recovery.
- [ ] Independently verified against actual named-software versions.
- [ ] Beginner classroom validation and accessibility/technical review.

**Status note:** Written lessons are not evidence of successful applications, real learner completions or software-specific tests.
