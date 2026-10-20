# SFT-T07: LibreOffice Calc: Track an Honest Team Budget

**Module ID:** SFT-T07  
**Track:** Soft Skills practical software lessons · Stage C/D bridge  
**Prerequisites:** [SFT16](SFT16.md), [DAN01](DAN01.md)  
**Estimated time:** 4–6 hours including independent practice  
**Tool focus:** LibreOffice Calc spreadsheet  
**Access and cost:** Follow current official installation/account guidance. Paper/offline activity is permitted for conceptual skills but does not verify use of the named software.  
**Editorial status:** Authored Markdown on 2026-10-20. Real software execution, vendor-version UI confirmation and novice classroom validation pending.

## 1. A problem that happens in everyday work

A team can easily confuse amounts budgeted, amounts spent, and money still available. A small spreadsheet clarifies those differences when every number has a source and formulas are checked rather than guessed.

**Goal:** A beginner will create an inspectable fictional artifact, explain how the chosen tool works, test a changed scenario and report actual results honestly.

## 2. Measurable learning outcomes

Explain relevant vocabulary, perform a bounded tool workflow with permission, give accurate expected-versus-observed checks, recover safely from one mistake and communicate what another learner should do next.

## 3. Visual process diagram

~~~mermaid
flowchart TD
 A[Create fictional expense rows]-->B[Enter budget and actual columns]
 B-->C[Calculate variance]
 C-->D[Sum totals]
 D-->E{Formula results sensible?}
 E-->|No|F[Check references and number format]
 F-->C
 E-->|Yes|G[Save and share safe summary]
~~~

**Text alternative:** Begin with the fictional problem, carry out the clearly labelled stages, inspect the check or decision, follow its success or correction path, and close with an accessible handover. This describes task logic, not proof that the real tool was used.

## 4. Words to learn before starting

| Word | Meaning |
| --- | --- |
| Cell | One box at the intersection of row and column |
| Formula | Calculation starting with = |
| SUM | Function that adds a selected range |
| Budget | Planned spending ceiling |
| Actual | Amount recorded as spent |
| Variance | Difference between budget and actual |

**Checkpoint:** Explain two terms with an example from the next section.

## 5. Safe practice preparation

Use only authorized equipment and accounts. Do not collect real student records, passwords, medical information, client secrets, private photos or identifiable meeting participants. Make a folder `sft-t07-practice` for original source and an evidence note. Adapt the task for an Android-only or no-data learner using the paper route in section 14, and label unavailable software steps NOT RUN.

## 6. A fully specified worked example

**Enter this invented worksheet:**

| Row | A Category | B Budget (NGN) | C Actual (NGN) | D Variance (NGN) |
| --- | --- | ---: | ---: | ---: |
| 2 | Paper | 2000 | 1800 | `=B2-C2` |
| 3 | Internet | 3000 | 3200 | `=B3-C3` |
| 4 | Transport | 1500 | 1000 | `=B4-C4` |
| 5 | Total | `=SUM(B2:B4)` | `=SUM(C2:C4)` | `=B5-C5` |

**Expected:** budgets 6500, actuals 6000, net unspent 500; Internet variance = -200, meaning over budget for that category. These are **synthetic figures**, not real accounts.

**Question before doing:** What observable output would prove that the task is correct? Which printed values are examples rather than real measurements?

## 7. Follow this practical step by step

1. Open LibreOffice Calc on an approved computer. Check its installation is supported and select a new blank spreadsheet.

2. Create columns A:D titled Category, Budget (NGN), Actual (NGN), Variance (NGN). Keep units visible in headings.

3. Enter fictional rows for Paper, Internet and Transport exactly as shown, one expense category per row.

4. Click D2 and enter `=B2-C2`. Confirm 200 if the entry is accepted; copy the formula to D3 and D4.

5. Explain why negative variance on Internet means its actual amount exceeded the budget.

6. In B5 type `=SUM(B2:B4)`; in C5 type `=SUM(C2:C4)`; in D5 type `=B5-C5`.

7. Read the displayed results and manually add the numbers to check rather than trusting a screenshot of formula text.

8. Format B:D as numeric currency or numbers with NGN units in the column headings. Check that formatting does not alter values.

9. Change Paper actual from 1800 to 1950. Predict the new total actual 6150 and net variance 350 before editing.

10. Save as `fictional-budget.ods`, close and reopen in Calc; confirm formulas and numeric results persist.

11. Create a text summary: total budget, actual, overspent categories and limitations. Do not use actual employee salaries or financial records.

**Evidence table, fill after attempting:**

| Check | Expected | Observed | Status |
| --- | --- | --- | --- |
| Setup | Correct authorized workspace | Blank until attempted | PASS / FAIL / NOT RUN |
| Main exercise | Worked result achieved | Blank until attempted | PASS / FAIL / NOT RUN |
| One error/recovery | Safe correction completed | Blank until attempted | PASS / FAIL / NOT RUN |
| Final artifact | Saved and independently inspectable | Blank until attempted | PASS / FAIL / NOT RUN |

## 8. Guided changed-data exercise

Add a fictional `Ink` row with budget 800, actual 950; adjust the formula ranges to include it. New total budget should be 7300 and new actual 7100 if Paper is still 1950; net variance 200.

Write the expected output before performing this variation. Do not replace it with a claim of actual results until observed.

## 9. Your independent assignment

Build a four-category fictional community workshop expense tracker using new invented figures. Include budget, actual, variance, totals, two negative-case checks, unit labels and an explanation of how figures were verified.

**Deliver:** Original document/file or explicitly simulated paper version, at least five task tests, explanation of an error, any safe redacted screenshots that really exist, and a truthful tool execution status.

## 10. Model answer and marking checks

With original sample values D2=200, D3=-200, D4=500, B5=6500, C5=6000, D5=500. After Paper change to 1950 and adding Ink 950 with budget 800, total budget=7300 and actual=7100, leaving 200 unspent. Sum formulas must include every item.

Written understanding may pass the concept exercise without establishing practical tool certification.

## 11. Troubleshooting and recovering safely

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| Formula displayed as literal text | Cell text format or leading apostrophe | Set suitable format and re-enter formula. |
| Total excludes new row | SUM range unchanged | Expand to include inserted row. |
| Negative amount looks wrong | Variance meaning unclear | Explain Budget minus Actual consistently. |
| Sharing reveals real finance | Wrong dataset | Keep sample fictional and restrict actual ledgers. |

**Return to foundations:** [SFT16](SFT16.md), [DAN01](DAN01.md). Do not bypass permissions or invent confirmation screens.

## 12. Five review questions and model answers

1. **What does a cell do?** Stores one value or formula.

2. **What does SUM do?** Adds a range.

3. **What does -200 variance mean here?** 200 over budget.

4. **Why manually check totals?** Catch wrong ranges/formulas.

5. **Is a screenshot proof of actual spending?** No.

## 13. Independent team mini-project

For a fictional training centre with six participants and unreliable internet, produce a revised workflow using different sample tasks. Explain one risk, an accessibility accommodation, who can approve changes and how another person will verify the result. Only use synthetic records.

## 14. Low-bandwidth and printed alternative

Draw the process as labelled boxes on paper, reproduce the example using a table/checklist, then describe the boundary or error scenario and response in plain language. A role-play may demonstrate communication skills but **not** actual software proficiency unless real observed use is recorded.

## 15. Assessment rubric: 30 marks

| Criterion | Marks |
| --- | ---: |
| Accurately explains purpose and vocabulary | 5 |
| Safe permission and privacy checks | 5 |
| Guided example followed or simulation labelled | 5 |
| Changed-data independent task | 5 |
| Reproducible evidence, errors and repair | 5 |
| Accessible, clear and responsible handover | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30 plus essential safety gates. Do not award software competence based only on written instructions or screenshots from another learner.

## 16. Source, progression and editorial check

**Prerequisites:** [SFT16](SFT16.md), [DAN01](DAN01.md).  
**Official reference:** https://books.libreoffice.org/en/CG75/CG7501-IntroductionToCalc.html  
**[Curriculum graph](../tutorial%20graph.md)** · **[TODO](../TODO.md)**.

- [x] Written example, detailed walkthrough, valid Mermaid structure, text explanation, changed-data task, answer, trouble notes and rubric authored.
- [ ] Actual named software test on the stated version.
- [ ] Observed first-time user test and accessibility review.
- [ ] Independent specialist sign-off.

**Current status:** Authored content, not independently tested or certified.
