# FIN-C: Capstone: Audit a Sandbox Checkout and Ledger

**Module ID:** FIN-C  
**Track / level:** FIN · Financial technology and digital payments · L4 capstone  
**Prerequisites:** [FIN01](FIN01.md), [FIN02](FIN02.md), [FIN03](FIN03.md), [FIN04](FIN04.md), [FIN05](FIN05.md)  
**Outcome:** Produce an end-to-end, defensible fictional checkout with once-only fulfillment, ledger balance, reconciliation, privacy controls and support runbook.  
**Expected time:** 8–14 hours plus tool access time  
**Access:** Paper/Markdown simulation first; optional SQLite and approved sandbox provider later.  
**Financial safety:** Test mode and invented records only. No real customer funds, live transfers, card numbers, PINs or secrets in a tutorial repository.  
**Status:** Complete authored lesson; independent software, financial-control, accessibility and novice review pending.  
**Verification date:** 2026-10-19 (written examples; not tested against production providers).

## 1. Why this matters and finished outcome

The learner is asked to build a mock bookstore's checkout and credit system, **not** launch a financial service. A working prototype with inaccurate ledger math is worse than a narrow, correct sandbox demonstration.

**Finished deliverable:** Produce an end-to-end, defensible fictional checkout with once-only fulfillment, ledger balance, reconciliation, privacy controls and support runbook.

## 2. Map the process

~~~mermaid
flowchart LR
 A[Trusted cart and intent] --> B[Provider sandbox or mock]
 B --> C[Signed event or verify query]
 C --> D[Server verification]
 D --> E[Atomic ledger and one fulfillment]
 E --> F[Reconcile independent statement]
 F --> G[Audit evidence and dispute process]
~~~

**Text alternative:** The diagram follows a financial action from its original request or verified evidence through durable, checkable outcomes. A request alone never proves that money was received or disbursed.

## 3. Five-minute vocabulary

| Term | Plain meaning | Example |
| --- | --- | --- |
| Acceptance pack | Demonstrable requirements and evidence | Nine scenario outcomes |
| Conservation invariant | Journal debits equal credits | Event sum difference = 0 |
| Race test | Concurrent attempts for same reference | 10 identical events, one credit |
| Exception register | List of mismatches needing owner | Statement not equal ledger |
| Release gate | Tests and sign-offs required before use | Security and finance review |

## 4. Guided worked lesson

**Scenario:** Three fictional students pay for digital notes through a campus bookstore. Every payment is in sandbox mode or simulated with test fixtures. Data uses invented codes, not actual cards, phones or account numbers.

1. Draft one-page architecture showing Browser → Order API → Provider sandbox/local mock → Authenticated webhook/verification → Database transaction → Ledger/fulfillment → Reconciliation report.
2. Define data records: orders (id, expected_amount_minor, currency, state); payment_intents (unique provider/reference scope, status); webhook_events (unique event/fingerprint, receipt timestamp, status); ledger_entries (journal_id/account/debit/credit/source_ref); fulfillments (unique order_id); refunds/disputes (linked original reference, current evidence).
3. State invariants: all payment amounts integer minor units; every posted journal balances; one logical successful order has **at most one fulfillment**; no unmatched provider event becomes a credit; pending and failed are not paid; reversal is a new linked journal; refund-requested != refund-settled.
4. Build an exercise with three orders: O-A ₦1,000, O-B ₦600, O-C ₦800. In a synthetic provider statement, A and C are verified success; B is pending. Authorized correct fulfillment total is **₦1,800**, not ₦2,400. Two successful orders should have exactly two fulfillment records.
5. Prepare test matrix: valid success, failure, pending, duplicate, mismatched amount, mismatched currency, callback first, webhook first, later reversal, conflicting same-idempotency-key payload and concurrent replay.
6. Model ledger postings for A and C using a documented settlement/control account. If the platform instantly credits a user wallet from confirmed payments, debit settlement control 180000 kobo and credit wallet liability 180000 kobo across the two events. All entries balanced; no posting for B.
7. Simulate a **confirmed** refund of O-C under an appropriate reversible/unspent-value policy: append journal debiting wallet liability 80000, crediting settlement control 80000. End mock verified funded value = ₦1,000, not ₦1,800. If value was spent, record escalation rather than blindly reversing.
8. Reconcile by reference, amount, currency and final state. Explain clearing/settlement lag separately; do not treat internal successful verification as proof cash reached the bank.
9. Add a security table with authentication, order ownership, server-side trusted amounts, HMAC signature validation where provider appropriate, secret isolation, unique constraints, least privilege, audit logging and non-retention of sensitive card authentication data.
10. Write user support responses for **pending payment**, **wrong amount**, **duplicate click**, **refund requested**, **refund confirmed** and **dispute under review**. Every script distinguishes requested, verified and settled.
11. Deliver an accessible README, schema or SQL design, documented test output, sample CSV with invented transactions, a privacy statement, risk register and a list of tests **not executed**.
12. Final sign-off is a **sandbox learning milestone only**. Do not claim PCI assessment, regulator license, real-money readiness, penetration testing or independent security audit.

## 5. Practice with support

**Guided checkpoint:** A ₦600 order remains PENDING, but browser says thank you. The correct ledger remains unchanged. A verified success event for order A arrives twice: fulfillment count stays 1 and credited amount stays ₦1,000.

## 6. Independent task

**Independent capstone variation:** Invent four orders with amounts ₦700, ₦900, ₦400 and ₦1,200. Define a provider fixture with first/last success, second failed, third pending. Design all data records, produce fully reconciled once-only ledger entries and at least eight test cases; add a simulated refund of the first order after it is verified and unspent.

**Submission:** One Markdown file, paper worksheet or authorized local sandbox artefact showing the work, money/state checks and evidence status. Explicitly mark simulated versus executed steps.

## 7. Worked solution and verification

Successful total is ₦700 + ₦1,200 = **₦1,900**. Failed and pending orders yield no postings or fulfillment. Confirmed full refund of first reduces outstanding wallet funding to **₦1,200**, assuming no usage. Each successful reference posts once regardless of duplicate webhooks. Any mismatch remains open until explained and evidenced.

**Required check:** No money is credited, paid out or unlocked solely because a browser says success. Verify the independent evidence and preserve an immutable audit trail.

## 8. Typical errors and safe recovery

| Error | Recovery |
| --- | --- |
| Checkout UI tests only | Add independent provider verification and database constraints |
| Ledger math does not balance | Stop release, find missing debit/credit |
| Refund silently overwrites original | Require compensating journal and linked evidence |
| Security test uses actual secrets | Switch to harmless local fixtures and rotate exposed credentials |
| Claims 'tested with provider' from paper simulation | Mark simulated or not run explicitly |

## 9. Self-assessment with correct answers

1. Capstone key invariant? **Each verified order fulfills once, every journal balances.**
2. Total successful funding for example O-A/O-C? **₦1,800.**
3. Total after confirmed refund of O-C? **₦1,000.**
4. Is verified payment identical to final bank settlement? **No.**
5. Can this course certify real-money deployment? **No.**

## 10. Marking rubric

| Category | Points |
| --- | ---: |
| System architecture and trusted pricing | 10 |
| Payment verification and callback/Webhook handling | 15 |
| Exactly-once DB postings and balanced ledger | 20 |
| Reconciliation, exception and refund/dispute evidence | 20 |
| Security, authorization and privacy | 15 |
| Failure tests and reproducibility | 10 |
| Clear accessible customer and operator guidance | 10 |
| **Total** | **100** |

**Suggested capstone target:** 80/100, with **mandatory** correctness for no double credit, no unauthenticated value delivery, balanced journals and honest test evidence. A fully paper design cannot claim successful sandbox integration.

## 11. Accessible / offline alternative

Create a paper journal or provider statement from the synthetic numbers above, trace each event with colour-independent labels and draw an arrow for every money obligation. Calculations can be performed with a basic calculator, and explanations may be written or spoken. Such a task checks concepts but **cannot prove that webhooks, APIs, concurrent database transactions or real provider integration work**.

## 12. Related modules and references

**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Previous:** [FIN01](FIN01.md), [FIN02](FIN02.md), [FIN03](FIN03.md), [FIN04](FIN04.md), [FIN05](FIN05.md)  
**Next:** [FIN-T01](FIN-T01.md) to begin vendor test-mode practice  
**Further reading:** [Paystack integration guide](https://paystack.com/docs/payments/), [SQLite transaction documentation](https://www.sqlite.org/lang_transaction.html), [PCI Security Standards Council](https://www.pcisecuritystandards.org/)

**Documentation caution:** Provider API behavior and legal duties can change. Follow current official docs and obtain specialist review before a real-money implementation. Authorship is not certification or provider-side execution evidence.
