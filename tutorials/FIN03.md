# FIN03: Idempotency, Reconciliation, Disputes and Refunds

**Module ID:** FIN03  
**Track / level:** FIN · Financial technology and digital payments · L4  
**Prerequisites:** [FIN02](FIN02.md), [DBE03](DBE03.md)  
**Outcome:** Handle retries and disputes without double crediting and reconcile internal claims with an external provider statement.  
**Expected time:** 4–5 hours  
**Access:** Paper/Markdown simulation first; optional SQLite and approved sandbox provider later.  
**Financial safety:** Test mode and invented records only. No real customer funds, live transfers, card numbers, PINs or secrets in a tutorial repository.  
**Status:** Complete authored lesson; independent software, financial-control, accessibility and novice review pending.  
**Verification date:** 2026-10-19 (written examples; not tested against production providers).

## 1. Why this matters and finished outcome

A ₦2,000 payment triggers three identical success notifications. The wrong design credits ₦6,000; the right design delivers ₦2,000 once and records duplicate notifications separately. Later the provider statement may reveal a reversal, which needs an **additional** traceable accounting event.

**Finished deliverable:** Handle retries and disputes without double crediting and reconcile internal claims with an external provider statement.

## 2. Map the process

~~~mermaid
flowchart TD
 A[Payment event] --> B{Reference already posted}
 B -->|Yes| C[Return prior result]
 B -->|No| D[Validate provider state]
 D --> E{Valid amount and success}
 E -->|No| F[Hold and review]
 E -->|Yes| G[Transactional once-only posting]
 G --> H[Compare provider statement]
 H --> I{Mismatch}
 I -->|Yes| J[Open case and preserve evidence]
 I -->|No| K[Close reconciliation batch]
~~~

**Text alternative:** The diagram follows a financial action from its original request or verified evidence through durable, checkable outcomes. A request alone never proves that money was received or disbursed.

## 3. Five-minute vocabulary

| Term | Plain meaning | Example |
| --- | --- | --- |
| Idempotency | Repeat a request without repeating the side effect | Second webhook adds zero credit |
| Reconciliation | Compare records from independent sources | Ledger versus provider CSV |
| Chargeback | Payment reversal through card/payment network | Disputed card payment |
| Refund | Approved return of payment or value | Customer receives authorised reimbursement |
| Clearing account | Temporary account while settlement timing differs | Provider clearing balance |
| Exception queue | Unmatched or inconsistent records needing review | Missing ₦600 transaction |

## 4. Guided worked lesson

1. Draw a state table for reference PAY-100: initial PENDING; verified success → PAID; duplicate verified success → PAID (unchanged); reversal/dispute → UNDER_REVIEW or REVERSED according to approved process.
2. Place a UNIQUE constraint on provider and reference **within the appropriate merchant/account scope**. A second request with the same idempotency key but a different payload must be rejected, not silently interpreted as the earlier transaction.
3. Use a database transaction for the order state, ledger posting and unique fulfillment record. A pre-check **outside** the transaction is not enough under concurrency.
4. Build a synthetic statement:

   | Reference | Provider success (₦) | Internal credited (₦) |
   | --- | ---: | ---: |
   | PAY-100 | 2000 | 2000 |
   | PAY-101 | 1500 | 1500 |
   | PAY-102 | 600 | 0 |
   | PAY-103 | 0 | 800 |

5. Compare by **provider + reference + currency + amount + status**. PAY-102 is an external success missing internal posting (investigate, verify, then post **once**); PAY-103 is internal credit with no matched confirmed provider success (investigate and control the risk; **do not** invent a provider success).
6. Total successful provider amount = ₦4,100. Total internal credited = ₦4,300. Aggregate difference (provider minus internal) = **−₦200**, but individual exceptions total more: PAY-102 is +₦600 and PAY-103 is −₦800. **Never net away mismatches and call the batch clean.**
7. For a permitted refund, create a case record linking original transaction, requested amount, reason, approval, provider refund identifier, payout/settlement status and compensating ledger journal. Requesting a refund is not proof funds returned.
8. Build a dispute workflow with state RECEIVED → EVIDENCE_GATHERING → SUBMITTED → DECIDED and a timer owned by an actual operator. Preserve purchase proof lawfully, avoid logging card secrets, respect provider deadlines and available appeals.

## 5. Practice with support

**Together:** Reference PAY-101 arrives twice with success amount ₦1,500. The first has posting_id J-1; second must return the existing result, no new journal. Simulate a third retry with the same reference but amount ₦1,600; reject mismatch for investigation.

## 6. Independent task

**Independent:** Add fictional provider success PAY-104 ₦900 and matching internal ₦900 to the statement. Compute new totals, enumerate every unmatched reference, design an exception table with owner, evidence, state and resolution, and write the accounting treatment for a full approved reversal of a previously credited but **unspent** wallet top-up.

**Submission:** One Markdown file, paper worksheet or authorized local sandbox artefact showing the work, money/state checks and evidence status. Explicitly mark simulated versus executed steps.

## 7. Worked solution and verification

After adding PAY-104 totals are provider ₦5,000, internal ₦5,200; net difference still −₦200. PAY-102 and PAY-103 remain **two separate unresolved exceptions**. Full reversal of an unspent top-up requires a **new** compensating journal that reduces wallet liability and the relevant settlement asset/receivable, plus linked provider evidence. An already-spent wallet is an escalation and risk-management case; it cannot be solved by making the balance silently negative.

**Required check:** No money is credited, paid out or unlocked solely because a browser says success. Verify the independent evidence and preserve an immutable audit trail.

## 8. Typical errors and safe recovery

| Error | Recovery |
| --- | --- |
| 3 identical callbacks = 3 credits | Unique posting + atomic operation, duplicates no-op |
| Only aggregate sums compared | Match each reference, status, currency and amount |
| Refund marked complete after API request | Await provider confirmation and settlement evidence |
| Old ledger row deleted | Append linked reversal journal instead |
| Concurrent callbacks both pass initial check | Enforce unique constraint inside a transaction |
| Provider feed delayed | Record pending reconciliation, do not manufacture success |

## 9. Self-assessment with correct answers

1. What does idempotent mean? **Same logical operation has one financial side effect.**
2. Why compare per reference? **Totals can hide offsetting mistakes.**
3. Provider minus internal total in the worked table? **−₦200.**
4. How are reversals recorded? **New linked compensating journal.**
5. Does refund initiation prove money returned? **No.**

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
**Previous:** [FIN02](FIN02.md), [DBE03](DBE03.md)  
**Next:** [FIN04](FIN04.md)  
**Further reading:** [SQLite transactions](https://www.sqlite.org/lang_transaction.html), [Paystack verify payments](https://paystack.com/docs/payments/verify-payments/)

**Documentation caution:** Provider API behavior and legal duties can change. Follow current official docs and obtain specialist review before a real-money implementation. Authorship is not certification or provider-side execution evidence.
