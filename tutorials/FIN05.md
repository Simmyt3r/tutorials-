# FIN05: Sandbox Integration, Failure Injection and Customer Support

**Module ID:** FIN05  
**Track / level:** FIN · Financial technology and digital payments · L4  
**Prerequisites:** [FIN04](FIN04.md), [FIN02](FIN02.md)  
**Outcome:** Build a harmless end-to-end test plan for successful, delayed, failed, duplicated and disputed transactions.  
**Expected time:** 4–5 hours  
**Access:** Paper/Markdown simulation first; optional SQLite and approved sandbox provider later.  
**Financial safety:** Test mode and invented records only. No real customer funds, live transfers, card numbers, PINs or secrets in a tutorial repository.  
**Status:** Complete authored lesson; independent software, financial-control, accessibility and novice review pending.  
**Verification date:** 2026-10-19 (written examples; not tested against production providers).

## 1. Why this matters and finished outcome

The happy-path checkout is the easiest thing to demo. Support failures are where real customers lose trust: a payment page times out, a user retries, and two records appear. This lesson focuses on controlled tests and truthful customer communication.

**Finished deliverable:** Build a harmless end-to-end test plan for successful, delayed, failed, duplicated and disputed transactions.

## 2. Map the process

~~~mermaid
flowchart TD
 A[Sandbox checkout test] --> B{Outcome}
 B -->|Success| C[Verify before fulfillment]
 B -->|Pending| D[Display checking state]
 B -->|Failed| E[No credit, offer retry]
 C --> F[Reconcile and retain audit]
 D --> F
 E --> F
 F --> G[Support case with reference]
 G --> H[Resolution and closure evidence]
~~~

**Text alternative:** The diagram follows a financial action from its original request or verified evidence through durable, checkable outcomes. A request alone never proves that money was received or disbursed.

## 3. Five-minute vocabulary

| Term | Plain meaning | Example |
| --- | --- | --- |
| Sandbox | Non-production provider/testing environment | Test checkout |
| Failure injection | Deliberately simulate a safe fault | Duplicate webhook |
| Timeout | Operation exceeds allowed wait | Verification unavailable |
| Support ticket | Record of customer issue and resolution | 'Payment pending' case |
| Runbook | Repeatable steps for operator | Dispute investigation guide |
| Acceptance criterion | Observable condition for passing test | Exactly one wallet credit |

## 4. Guided worked lesson

1. Prepare an isolated provider test account or wholly local mock; test credentials must never touch production and must never be committed.
2. Define a fictional ₦1,500 NGN order (150000 kobo), server-generated reference LAB-FIN-01, and an empty append-only ledger. Write expected states first.
3. Run the **success** case if authorized, or dry-run on paper. Expected: provider-verified status success, exact amount/currency/reference, one ledger posting, one fulfillment and a useful receipt.
4. Run the **failure** case with a provider-approved test method (or mock). Expected: FAILED, no wallet credit, actionable retry message without exposing raw processor details.
5. Run **pending/timeout** by mock response or controlled test; expected: PENDING with no fulfillment. A later verification may move it to PAID once; do not send indefinite client-side polling without backoff.
6. Send a **duplicate event** only to your local mock/test endpoint using a test reference. Expected: first event may create value once after verification, second is acknowledged with no duplicate ledger effect.
7. Run an **amount mismatch** with fictional 150000 expected but 149000 verified; expected: quarantine review and no release of value.
8. Reconcile synthetic provider list to internal postings. Document rows with missing reference, wrong currency, unconfirmed refund and delayed settlement separately.
9. Draft a customer-facing response: "We can see your order reference LAB-FIN-01 is under verification. Please do not make another payment yet. We will update the status after confirmation." Never promise a refund date or success without evidence.
10. Close the test only when acceptance criteria pass and logs are redacted. A check written down but never executed must show **not run**.

## 5. Practice with support

**Together:** Duplicate success event for LAB-FIN-01 is delivered 3 times. Record one credit and two duplicate no-ops; simulated log rows should include event_received_at, unique ref, dedup_result and verification state but not secrets.

## 6. Independent task

**Independent:** Build a table of at least eight cases covering success, callback-before-webhook, webhook-before-callback, pending, failed, duplicate, incorrect amount, incorrect currency, and refund delay. For each, define expected order state, fulfillment count, evidence, support response and escalation threshold.

**Submission:** One Markdown file, paper worksheet or authorized local sandbox artefact showing the work, money/state checks and evidence status. Explicitly mark simulated versus executed steps.

## 7. Worked solution and verification

Every pending/failed/mismatched case has fulfillment count 0. A successful verified reference has count 1 no matter arrival order or event duplication. Refund pending remains outstanding until provider status and appropriate journal evidence support closure. Error messages should avoid false certainty and direct the user to a real support route.

**Required check:** No money is credited, paid out or unlocked solely because a browser says success. Verify the independent evidence and preserve an immutable audit trail.

## 8. Typical errors and safe recovery

| Error | Recovery |
| --- | --- |
| Test secretly uses live credentials | Stop, rotate key if exposed, return to sandbox |
| All tests pass except callback timing | Browser return never substitutes verification |
| User urged to pay again while pending | Show reference and verification status; avoid duplicate customer action |
| Debug logs leak data | Redact and restrict; do not paste real request bodies |
| Staff closes refund case on request alone | Require provider evidence and resulting entries |

## 9. Self-assessment with correct answers

1. What is a sandbox? **Testing environment not involving real financial transfers.**
2. What is an acceptance criterion? **An observable expected result.**
3. Success arrives three times: allowable credits? **One.**
4. What state for provider timeout? **Pending/unknown, no delivery until verified.**
5. What belongs in a support record? **Minimal reference, evidence, state, actions, owner and next step.**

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
**Previous:** [FIN04](FIN04.md), [FIN02](FIN02.md)  
**Next:** [FIN-C](FIN-C.md)  
**Further reading:** [Paystack test payments](https://paystack.com/docs/payments/test-payments/), [Paystack verify payments](https://paystack.com/docs/payments/verify-payments/), [OWASP API Security](https://owasp.org/API-Security/)

**Documentation caution:** Provider API behavior and legal duties can change. Follow current official docs and obtain specialist review before a real-money implementation. Authorship is not certification or provider-side execution evidence.
