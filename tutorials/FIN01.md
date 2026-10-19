# FIN01: Payments, Wallets, Transfers and Ledger Fundamentals

**Module ID:** FIN01  
**Track / level:** FIN · Financial technology and digital payments · L4  
**Prerequisites:** [BUS04](BUS04.md), [DBE01](DBE01.md), [I07](I07.md)  
**Outcome:** Trace where money and obligations go and produce a balanced, append-only ledger for a fictional campus-service checkout.  
**Expected time:** 3–4 hours  
**Access:** Paper/Markdown simulation first; optional SQLite and approved sandbox provider later.  
**Financial safety:** Test mode and invented records only. No real customer funds, live transfers, card numbers, PINs or secrets in a tutorial repository.  
**Status:** Complete authored lesson; independent software, financial-control, accessibility and novice review pending.  
**Verification date:** 2026-10-19 (written examples; not tested against production providers).

## 1. Why this matters and finished outcome

A student puts ₦2,500 into a practice wallet, pays ₦800 for printed material, and the marketplace retains a contractual ₦100 fee. An interface saying "wallet balance ₦1,700" is not enough: who owes whom and what evidence backs that number?

**Business assumptions for this fictional exercise:** settlement has already been verified; the merchant receives ₦700; platform fee is ₦100; ignore taxes, provider processing fees, holds and refunds until later lessons. These are **example values**, not real fees or Nigerian payment rules.

**Finished deliverable:** Trace where money and obligations go and produce a balanced, append-only ledger for a fictional campus-service checkout.

## 2. Map the process

~~~mermaid
flowchart LR
 A[Customer pays 2500] --> B[Verified settlement asset]
 B --> C[Wallet obligation 2500]
 C --> D[Spend 800]
 D --> E[Merchant payable 700]
 D --> F[Platform earned fee 100]
~~~

**Text alternative:** The diagram follows a financial action from its original request or verified evidence through durable, checkable outcomes. A request alone never proves that money was received or disbursed.

## 3. Five-minute vocabulary

| Term | Plain meaning | Example |
| --- | --- | --- |
| Asset | Resource controlled, such as settled cash | Cash/control balance |
| Liability | Amount owed to someone | Customer wallet or merchant payable |
| Ledger | Durable record of all balance changes | Journal with a unique posting ID |
| Available balance | Amount spendable under business rules | Wallet balance minus holds |
| Reconciliation | Compare internal records with outside evidence | Payment provider settlement against ledger |
| Minor units | Integers representing small currency subdivisions | 2500 naira = 250000 kobo |

## 4. Guided worked lesson

1. Set the wallet to zero and label all amounts in **kobo**, not floating-point naira. Initial liability = 0.
2. After confirmed ₦2,500 funding, record **debit settlement cash/control 250000 kobo, credit customer wallet liability 250000 kobo**.
3. Record the ₦800 purchase: **debit customer wallet liability 80000**, **credit merchant payable 70000** and **credit platform earned-fee revenue 10000**. The transaction is balanced: 80000 = 70000 + 10000.
4. When an authorized, confirmed ₦700 merchant payout actually settles, **debit merchant payable 70000, credit settlement cash 70000**. Do not call a payout settled because a request was submitted.
5. Read ending positions: settlement asset = ₦1,800; wallet owed = ₦1,700; merchant payable = ₦0; recorded earned fee = ₦100. Accounting identity: ₦1,800 = ₦1,700 + ₦100 (ignoring other accounts by exercise design).
6. Maintain an append-only journal with columns: posting_id, business_event_id, journal_date, account, debit_kobo, credit_kobo, source_ref. Each event must have equal total debits and credits; corrections are **new compensating entries**, not deleting history.
7. Explain why a raw payment intent is not cash: it is a requested operation. A provider-verified successful charge may create a funding posting under the agreement's settlement/control-account accounting policy, but it does not mean the provider has already paid out funds to the bank.

## 5. Practice with support

**Together:** With new example numbers, funding ₦1,000; student buys a service for ₦300, the merchant share is ₦270 and fee ₦30. Make the journals and compute the wallet liability before the merchant payout. Check 300 = 270 + 30.

## 6. Independent task

**Independent challenge:** Using only invented users, post funding of ₦4,000, a purchase of ₦1,250 (merchant earns ₦1,100 and platform ₦150) and a **settled** merchant payout of ₦1,100. Provide three balanced journal entries, final wallet liability, remaining settlement asset, total earned fees, and an explanation of why the payout request must not clear a payable before confirmation.

**Submission:** One Markdown file, paper worksheet or authorized local sandbox artefact showing the work, money/state checks and evidence status. Explicitly mark simulated versus executed steps.

## 7. Worked solution and verification

Initial funding: debit settlement control 400000, credit wallet liability 400000. Purchase: debit wallet liability 125000; credit merchant payable 110000; credit fee revenue 15000. Paid settlement: debit merchant payable 110000; credit settlement control 110000. Ending wallet liability ₦2,750, settlement asset ₦2,900, payable ₦0, revenue ₦150. ₦2,900 = ₦2,750 + ₦150. A pending payout leaves the merchant payable outstanding.

**Required check:** No money is credited, paid out or unlocked solely because a browser says success. Verify the independent evidence and preserve an immutable audit trail.

## 8. Typical errors and safe recovery

| Error | Recovery |
| --- | --- |
| A debit or credit is missing | Recalculate totals for the event; do not post unbalanced journal |
| Balance stored as binary float | Store exact integer minor units or a fixed-precision decimal |
| UI says wallet funded without provider evidence | Keep pending until server-side confirmation and policy-specific posting |
| Failed payout removes merchant payable | Restore liability and wait for actual provider settlement evidence |
| Ledger record edited after a dispute | Post a linked compensating journal with reason and approver |

## 9. Self-assessment with correct answers

1. What does wallet liability represent? **Money or value the platform owes the wallet holder.**
2. Is a successful browser redirect proof of settlement? **No.**
3. Why use kobo integers? **To avoid binary-floating-point money errors.**
4. Why must each event balance? **To preserve accounting equality and expose missing postings.**
5. What remains after the model ₦800 purchase? **₦1,700 wallet liability.**

## 10. Marking rubric

| Category | Points |
| --- | ---: |
| Defines concepts and correct boundary | 5 |
| Guided example (or honestly marked simulation) | 5 |
| Independent changed-data task | 5 |
| Numerical/state verification | 5 |
| Failure detection and recovery | 5 |
| Safety, privacy and accessible explanation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with every critical money-integrity requirement passed; simulations do not establish tool operation.

## 11. Accessible / offline alternative

Create a paper journal or provider statement from the synthetic numbers above, trace each event with colour-independent labels and draw an arrow for every money obligation. Calculations can be performed with a basic calculator, and explanations may be written or spoken. Such a task checks concepts but **cannot prove that webhooks, APIs, concurrent database transactions or real provider integration work**.

## 12. Related modules and references

**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Previous:** [BUS04](BUS04.md), [DBE01](DBE01.md), [I07](I07.md)  
**Next:** [FIN02](FIN02.md)  
**Further reading:** [SQLite transactions](https://www.sqlite.org/lang_transaction.html), [Paystack payment verification](https://paystack.com/docs/payments/verify-payments/)

**Documentation caution:** Provider API behavior and legal duties can change. Follow current official docs and obtain specialist review before a real-money implementation. Authorship is not certification or provider-side execution evidence.
