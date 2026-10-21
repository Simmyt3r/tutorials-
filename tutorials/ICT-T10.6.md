# ICT-T10.6: Save, Reopen, Export and Share Spreadsheet Safely

**Module ID:** ICT-T10.6  
**Path:** Basic ICT → Spreadsheets · micro-lesson 6  
**Prerequisite:** [ICT-T10 foundation](ICT-T10.md), [previous micro-lesson](ICT-T10.5.md)  
**Duration:** 60–75 minutes  
**Finished outcome:** Deliver both a usable source workbook and a checked read-only PDF, with no private records.  
**Required software:** LibreOffice Calc (free) or approved equivalent; offline paper alternative.  
**Status:** Authored; no real novice/device tool execution certified.  
**Ethics:** Entirely invented financial figures; never assume actual orders or payments.

## 1. The problem to solve

A new learner must do one small spreadsheet task before moving to the next. Work from a clear expected result, repeat with different data, then demonstrate independently. No purchased subscription or sharing of real student/business records is necessary.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Review formulas]-->B[Save editable ODS]
 B-->C[Close and reopen]
 C-->D[Set print area/layout]
 D-->E[Export PDF]
 E-->F[Reopen and inspect PDF]
~~~

**Text alternative:** Start with an original practice workbook, perform the stated action, verify the cells/output, safely save it and describe the result without relying on chart colours.

## 3. Words to learn

**Editable source** contains working cells/formulas. **PDF export** is a separate output rendering. **Print area** controls what appears on paper. **Page preview** helps catch clipping. **Share permission** controls who can see or edit a cloud file.

## 4. Guided exercise: exact steps

1. Open your completed five-row inventory workbook. Check headers, row amounts and D7=2050 in the *complete* data view. Ensure no active filter accidentally hides critical rows.
2. Save source as `fictional_inventory_v1.ods` in an owned folder. ODS preserves spreadsheet formulas; a PDF is not a substitute editable source.
3. Close editor completely, reopen the ODS file, select D2 and verify formula bar displays `=B2*C2` (or equivalent valid relative formula). Confirm D7 total 2050.
4. Choose File → Print Preview (or print settings), set readable paper size/orientation/margins, keep headers/total visible, and avoid charts or text overflowing pages.
5. Export using File → Export as PDF, name `fictional_inventory_v1.pdf`. **Do not** just rename the .ods extension to .pdf.
6. Open resulting PDF in an independent reader, verify page count, all five rows, ₦/NGN labels, visible total, title and synthetic-data disclaimer.
7. Create handoff manifest containing names of both files, purpose, version, author-role, source data note, checksums if measured, recipient and share permissions.
8. If using cloud storage, set restricted view-only access to approved recipients. Check the link actually opens with correct rights using an authorized test account; never publish an invented customer's details.
9. Record each operation as PASS/FAIL/NOT RUN. If no spreadsheet software, prepare paper version but mark PDF and reopening NOT RUN.

## 5. Instructor-guided repeat

An export PDF clips columns C and D. Correct print scaling/orientation and re-export; do not call it complete because the file exists.

## 6. Different-data independent challenge

Package your alternate 4-item data as editable workbook plus PDF with a version note, source disclaimer and 8 acceptance checks.

**Evidence to submit:** Actual file name, editor/OS/version if observed, screenshot or text result with no private data, source/calculation, error or correction and a PASS/FAIL/NOT RUN status. For unavailable software, use paper but mark live actions NOT RUN.

## 7. Worked answer and verification

A valid handoff has two actually existing readable files, correct underlying formulas and complete PDF; mere filenames cannot prove export.

## 8. When the result goes wrong

PDF empty: set correct sheet/print area. Protected folder prevents save: choose authorized path. Source overwritten by PDF: recover backup. Sharing publicly by default: restrict and audit.

## 9. Five self-check questions and answers

1. What is the intended finished product? **Deliver both a usable source workbook and a checked read-only PDF, with no private records.**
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

**Next:** [ICT-T10-G](ICT-T10-G.md)  
**Parent practical:** [ICT-T10](ICT-T10.md)  
**Official tool reference:** https://documentation.libreoffice.org/en/english-documentation/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Editorial verification:** Worked values were checked arithmetically during authoring; exact GUI steps and actual learner outcomes require supervised validation on the installed version.
