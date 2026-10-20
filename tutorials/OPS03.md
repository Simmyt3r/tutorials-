# OPS03: Spreadsheets, Reconciliation and Transparent Office Reports

**Module ID:** OPS03  
**Track:** Office Productivity and Digital Administration · Level 4  
**Prerequisites:** [OPS02](OPS02.md), [F04](F04.md)  
**Outcome:** Complete a small accurate office workflow and document safe, repeatable results.  
**Time:** 3–5 hours  
**Status:** Authored Markdown, live office-software and novice-user tests pending.  
**Privacy:** Fictional accounts/clients and transactions only. No unapproved email, calendar actions or confidential finance data.

## 1. Everyday reason

Digital office work succeeds when another person can understand and verify a file, message, payment reconciliation or decision. Do not confuse a beautiful template with a checked outcome.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Make data dictionary]-->B[Enter fictional transactions]
 B-->C[Calculate totals]
 C-->D[Reconcile independent source]
 D-->E[Resolve mismatch]
 E-->F[Produce clear report]
~~~

**Text alternative:** Establish the communication or record's purpose, produce an accessible document or calculation, verify important facts and permissions, then hand over and follow up.

## 3. Everyday vocabulary

**Row** is a record; **column** is one field; **formula** computes value; **reconciliation** compares independent records; **variance** is a difference; **audit trail** records why a value changed; **SUMIF** sums matching categories.

## 4. Guided first-time practical

1. Open LibreOffice Calc, Excel if authorized, or a paper grid. Use **invented** office printing transactions; never copy a real client's financial information into shared training material.
2. Make columns Ref, Service, Units, Price NGN, Expected Total, Status. Create sample rows:
   - A101 Print, 3 units, ₦40, completed
   - A102 Bind, 2 units, ₦300, completed
   - A103 Print, 5 units, ₦40, completed
   - A104 Print, 1 unit, ₦40, cancelled
3. Explain that Total for each row should be Units×Price, but cancelled order needs explicit exclusion from collected/fulfilled revenue rather than deleting record.
4. In Calc/Excel, put Units in C, Price in D, Expected Total in E. In E2 enter formula =C2*D2, fill down to E5, inspect references/format. Expected raw row totals: ₦120, ₦600, ₦200, ₦40.
5. Compute **completed total** as ₦120+₦600+₦200=**₦920**; raw including cancelled = ₦960. If Status is F and totals E, a possible conditional total formula is =SUMIF(F2:F5,"completed",E2:E5). Locale/function separators may differ; use actual installed program syntax.
6. Create a separate fictional payment record with amounts A101 ₦120, A102 ₦600, A103 ₦180 (underpayment ₦20), and no paid record for cancelled A104. Sum payments = **₦900**.
7. Reconcile expected completed ₦920 versus received ₦900, variance **₦20**. Record issue: A103 expected ₦200, paid ₦180. Never simply change the expected value to match payment without supporting correction/approval.
8. Mark each row Matched/Needs Review/Cancelled, and create separate exception log with reference, expected, received, difference, reviewer role, timestamp and next action.
9. Build concise summary: three completed orders, one cancelled, expected completed ₦920, recorded received ₦900, unresolved shortfall ₦20. These are fictional training sums, not actual platform earnings.
10. Check formula fill, number formatting, duplicate references, negative/zero values and a mismatch scenario. Preserve independent originals and a dated revision instead of overwriting both records.
11. Create a single small chart only if helpful; the report must remain understandable without chart colours. Export a PDF/CSV if authorized and inspect actual output.
12. Explain financial control: separation of entry, approval and reconciliation is important; sensitive real finance workflows need proper authorization, audit and bank/provider statements.

## 5. Instructor-assisted change

Change A103 payment from ₦180 to ₦200 based on a fictional verified receipt. New payment total ₦920, variance zero. Why must the evidence and reviewer still be recorded?

## 6. Do it independently

Create another fictional five-line stock/restocking ledger with one cancellation and one underpayment, formula totals, reconciliation table and 30-point self-evaluation. Do not invent a live payment confirmation.

**Hand in:** Editable source or labelled paper version, completed result with arithmetic/wording, actual output if produced, permissions and evidence log. Do not claim email/calendar sending without actual authorized action.

## 7. Worked answer

E2=₦120, E3=₦600, E4=₦200, E5=₦40. Completed = ₦920, payments = ₦900, shortfall = ₦20. Cancelled A104 remains in ledger but not completed revenue.

## 8. Common mistakes and recovery

SUM includes cancelled → filter status; negative results hidden → show sign; duplicates → unique IDs; paper evidence replaced by typing → preserve originals; public workbook contains names → anonymize.

## 9. Five questions with answers

What is reconciliation? Independent comparison. Raw sum? ₦960. Completed sum? ₦920. Paid sum? ₦900. Variance? ₦20.

## 10. Assessment rubric

| Category | Points |
| --- | ---: |
| Understand terms and purpose | 5 |
| Guided attempt or transparent simulation | 5 |
| Independent changed task | 5 |
| Correct inspectable output | 5 |
| Error recovery and record integrity | 5 |
| Permissions, accessibility and professionalism | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Actual software operations require evidence beyond a paper worksheet.

## 11. Offline and accessible route

Use a printable form, clear headings, calculator, paper timeline or handwritten draft. Prefer readable tables and non-colour status labels. No paid subscription is mandatory for the conceptual pathway.

## 12. Next lesson and documentation

**Next:** [OPS04](OPS04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html

**Verification boundary:** This written lesson has not sent real emails, created events or reconciled actual customer funds.
