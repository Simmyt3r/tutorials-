# FIN-T04: LibreOffice Calc: Reconcile Provider and Internal Payment Records

**Module ID:** FIN-T04  
**Track / level:** FIN · Financial technology tools · L4 laboratory  
**Prerequisites:** [FIN03](FIN03.md), [I07](I07.md)  
**Target skill:** Complete a safe, auditable exercise with LibreOffice Calc (free desktop). Also adaptable to Excel or another offline spreadsheet editor; formulas may differ.  
**Estimated time:** 3–4 hours  
**Status:** Authored lab instructions; independent learner/environment-specific validation is pending.  
**Safety:** Only fake identities, harmless fixtures, test mode, and authorized accounts. Never use live funds, genuine card details or credentials in tutorial repositories.

## 1. Tool and finished result

**Goal:** Import two fictional CSV files into separate sheets, calculate exact row-level discrepancies, and explain why a matching grand total does **not** prove each payment is correct.

No live transaction exports or customer information are required. All numbers are **kobo integers**. A provider **failed** entry must never count as successful funding, even if it contains the attempted amount.

**Result to produce:** working simulation or actual authorized local/sandbox exercise, traceable checklist, corrected answer and truthful status labels.

## 2. Flow diagram

~~~mermaid
flowchart LR
 A[Provider statement CSV] --> C[Match on reference]
 B[Internal ledger CSV] --> C
 C --> D[Filter provider success]
 D --> E[Compute each difference]
 E --> F{Any nonzero or missing?}
 F -->|Yes| G[Exception register]
 F -->|No| H[Batch balanced]
~~~

**Text equivalent:** The learner creates or imports fake transaction data, checks evidence against expected money/state values, handles rejected or duplicated outcomes, then reports discrepancies without fabricating execution.

## 3. Useful words

| Term | Meaning | Example |
| --- | --- | --- |
| CSV | Comma-separated rows | Synthetic provider statement |
| SUMIF | Add values matching a reference | All internal values for PAY-102 |
| COUNTIF | Count references | Detect duplicates |
| Exception | Unresolved mismatch | Provider 60000, ledger 0 |
| Reconciliation cutoff | Date/time that defines the comparison | Same accounting interval |
| Integer minor units | Exact amount representation | 90000 kobo = ₦900 |

## 4. Guided software practical

1. Open LibreOffice Calc and create a workbook named **fin_reconciliation_practice.ods**. Create two sheets: **Provider** and **Ledger**.
2. Enter this complete **Provider** CSV in columns A–C. When importing, choose comma delimiter and treat Reference as text:

~~~csv
Reference,AmountKobo,Status
PAY-100,200000,success
PAY-101,150000,success
PAY-102,60000,success
PAY-103,80000,failed
PAY-104,90000,success
~~~

3. Enter this **Ledger** CSV in its A–B columns on the second sheet:

~~~csv
Reference,CreditedKobo
PAY-100,200000
PAY-101,150000
PAY-103,80000
PAY-104,90000
~~~

4. Return to Provider. Add headers D = **ExpectedCreditKobo**, E = **InternalCreditKobo**, F = **DifferenceKobo**, G = **InternalRowCount**.
5. In D2 enter **=IF(C2="success";B2;0)** and copy through D6. This treats provider success as expected credit for the simple example, not as proof of settlement to a bank.
6. In E2 enter **=SUMIF(Ledger.$A$2:$A$5;A2;Ledger.$B$2:$B$5)** and copy through E6. Calc normally uses semicolon function separators. Adjust sheet references and argument separators if using another spreadsheet application.
7. In F2 enter **=D2-E2** and fill down. In G2 enter **=COUNTIF(Ledger.$A$2:$A$5;A2)** and fill down.
8. Check expected differences by reference: PAY-100 = 0; PAY-101 = 0; PAY-102 = **+60000**; PAY-103 = **−80000**; PAY-104 = 0. PAY-103 has a ledger credit even though provider says failed, which is a serious exception.
9. Under columns D, E and F calculate sums over rows 2–6: expected confirmed funding **500000 kobo (₦5000)**, internal credited **520000 kobo (₦5200)** and difference **−20000 kobo (−₦200)**.
10. **Do not net away** PAY-102 and PAY-103 as one issue. Create an exception log with separate rows, owner, provider evidence reference, actual state, action and resolved/unresolved flag.
11. To test duplicates, add a second Ledger line PAY-104,90000. Expand SUMIF and COUNTIF ranges from row 5 to row 6. This must change PAY-104's difference to −90000 and count to 2. Remove the test row and confirm original results.
12. Save the workbook. Reopen it and check formulas and text labels. Format money only after ensuring the underlying integers remain in kobo; do not display ₦ against the integer column without dividing by 100 in a separately labelled naira view.

## 5. Repeat the work together

A new reference PAY-105 has a verified successful amount ₦500 and ledger ₦500. Add row and update ranges. Both gross totals increase by ₦500, but previous mismatches remain unchanged.

## 6. Independent task with different numbers

Create a new invented batch with A ₦700 success/internal ₦700; B ₦450 pending/internal ₦0; C ₦900 success/internal ₦0; D ₦300 failed/internal ₦300; E ₦200 success/internal ₦200. Calculate expected successful funding, internal credit and per-reference exceptions. Explain why the pending attempt is not posted.

**Deliverable:** The actual local source/workbook or redacted sandbox documentation if executed, plus test output and limitations. A paper-only route is valid for concepts but not certified software use.

## 7. Check your answer

Expected confirmed funding = ₦700 + ₦900 + ₦200 = **₦1800**. Internal = ₦700 + ₦300 + ₦200 = **₦1200**. Provider minus internal = **+₦600**. Two exceptions: C +₦900 missing internal; D −₦300 unsupported credit. B remains pending and must not be credited.

## 8. Troubleshooting table

| Symptom | Recovery |
| --- | --- |
| All rows imported into one cell | Reimport with comma separator |
| References autoformatted | Import Reference as text |
| SUMIF finds no matches | Check spaces and text case/format; inspect IDs before coercion |
| Duplicate row unnoticed | Add COUNTIF and review any count > 1 |
| Aggregate difference looks small | Inspect every reference-level exception |

## 9. Knowledge check and answers

1. What is 60000 kobo in naira? **₦600.** 2. Which row has provider success not internally credited? **PAY-102.** 3. Which row is unsupported internal credit? **PAY-103.** 4. Can grand-total equality prove perfect matching? **No.** 5. Why separate pending from success? **Pending does not establish a final successful payment.**

## 10. Marking rubric

| Criterion | Points |
| --- | ---: |
| Correct purpose and concepts | 5 |
| Guided lab done or labelled simulation | 5 |
| Independent changed-data exercise | 5 |
| Verified expected outcomes | 5 |
| Safe recovery from common faults | 5 |
| Responsible data and accessibility handling | 5 |
| **Total** | **30** |

**Suggested threshold:** 24/30, and mandatory success for data confidentiality, no false success assertions, exact minor-unit accounting and once-only behavior where the skill calls for it.

## 11. Offline and inclusive option

Copy the synthetic inputs to paper, mark every request, event and decision clearly, calculate outputs with a basic calculator and provide a text description of each arrow in the diagram. Readable screenshots, high-contrast worksheets and keyboard alternatives should be offered where practical. **Never certify a paper exercise as execution of the named program.**

## 12. Links and author-verification record

**Prerequisites:** [FIN03](FIN03.md), [I07](I07.md)  
**Next:** [FIN-C](FIN-C.md) for the FIN pathway, or start the authored [GEO01](GEO01.md) foundation for a GIS pathway.  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official references:** [LibreOffice Calc documentation](https://documentation.libreoffice.org/en/english-documentation/calc/), [LibreOffice Help SUMIF](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060181.html)

**Author verification:** Financial math and step descriptions were reviewed while writing; third-party sandbox credentials, desktop installs, learner assistive technology and independent end-to-end exercises have **not been executed or certified** by this authoring step.
