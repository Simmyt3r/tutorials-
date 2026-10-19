# FIN02: Payment Initiation, Redirects, Webhooks and Server Verification

**Module ID:** FIN02  
**Track / level:** FIN · Financial technology and digital payments · L4  
**Prerequisites:** [FIN01](FIN01.md), [F06](F06.md)  
**Outcome:** Separate payment requests from evidence and design a safe asynchronous event-handling flow.  
**Expected time:** 3–4 hours  
**Access:** Paper/Markdown simulation first; optional SQLite and approved sandbox provider later.  
**Financial safety:** Test mode and invented records only. No real customer funds, live transfers, card numbers, PINs or secrets in a tutorial repository.  
**Status:** Complete authored lesson; independent software, financial-control, accessibility and novice review pending.  
**Verification date:** 2026-10-19 (written examples; not tested against production providers).

## 1. Why this matters and finished outcome

In a bookstore checkout, a browser returns to a "thank you" page before the server has proven the payment succeeded. If the site unlocks a paid download based only on that navigation, anyone could try to imitate the return URL. Webhook processing and verification belong on the server.

**Fictional scenario:** order O-01 for ₦1,200 = 120000 kobo, currency NGN, expected reference LAB-001, initial state PENDING. Use provider **test mode only**.

**Finished deliverable:** Separate payment requests from evidence and design a safe asynchronous event-handling flow.

## 2. Map the process

~~~mermaid
sequenceDiagram
 participant U as Buyer
 participant S as Your server
 participant P as Sandbox provider
 U->>S: Request checkout for order O-01
 S->>S: Create pending intent and reference
 S->>P: Initialize server-side payment
 P-->>U: Hosted checkout link
 U->>P: Complete sandbox payment
 P-->>S: Signed webhook
 S->>S: Validate signature and event shape
 S->>P: Verify reference and amount
 P-->>S: Authoritative verified status
 S->>S: Atomic once-only fulfillment
 S-->>U: Order now paid
~~~

**Text alternative:** The diagram follows a financial action from its original request or verified evidence through durable, checkable outcomes. A request alone never proves that money was received or disbursed.

## 3. Five-minute vocabulary

| Term | Plain meaning | Example |
| --- | --- | --- |
| Intent | A request to collect a specified amount | Pending ₦1200 checkout |
| Reference | Unique identifier for one transaction | LAB-ORDER-001 |
| Callback | Browser navigation after a payment screen | Return to receipt page |
| Webhook | Provider-to-server event message | charge.success event |
| Signature | Cryptographic evidence about sender/content | HMAC signature over raw request bytes |
| Verification | Server checks final state with provider | Reference + success + amount + currency + merchant context |

## 4. Guided worked lesson

1. On the server derive the amount and currency from trusted order prices, not a browser-supplied price. Create a durable intent with order_id, unique reference, expected amount_minor, currency, created_at and status PENDING.
2. Initialize the checkout with the sandbox provider using a **server-only secret key**. Return only the provider checkout URL or permitted public reference to the browser.
3. The buyer may be redirected back. The redirect is a **display event**, not authorization to mark an order paid. Show "Checking payment" until the server has confirmed it.
4. The webhook endpoint must accept requests only over HTTPS. For Paystack, compute HMAC-SHA512 over the **raw incoming request body** with the Paystack secret key and compare with the x-paystack-signature header using a timing-safe comparison. Do not log secrets, signatures, full bodies or card data.
5. Persist a received-event record with a stable event identifier/fingerprint and process it idempotently. Validate event type, merchant context and reference; independently fetch the provider transaction status from the server where appropriate.
6. Before marking paid, compare **provider reference**, **verified success status**, **currency**, **expected exact amount**, and association with the correct order/business account. Paystack API wrapper response.status means **API request success**, while actual transaction success is **response.data.status**.
7. Within a database transaction, check whether this reference was already fulfilled. If no, mark the intent paid and insert exactly one fulfillment/ledger posting guarded by a **unique constraint**. If yes, return the already-paid result; never deliver twice.
8. Acknowledge accepted webhooks promptly. On transient failures, preserve evidence and retry safely; never give a 200 OK for an event that was silently discarded due to internal error. Handle Paystack provider-specific retry rules according to current documentation.

**Pseudocode (illustrative, not drop-in production code):**

~~~text
receive signed event
verify authenticity over raw bytes
lookup unique reference
verify provider-side transaction status
require status == success
require amount_minor == trusted_order.amount_minor
require currency == trusted_order.currency
BEGIN TRANSACTION
  INSERT fulfillment(reference, order_id) IF NOT EXISTS
  if inserted: POST balanced ledger entries, mark order paid
COMMIT
return acknowledgment
~~~

## 5. Practice with support

**Together:** For fictional order O-02 expected ₦900 NGN, provider says reference correct and status success but verified amount is ₦700. What happens? **Hold, do not fulfill**, record mismatch and investigate. An HMAC-valid event does not fix an incorrect amount.

## 6. Independent task

**Independent:** Draw a sequence diagram for an order of ₦2,300 in sandbox mode. Include browser return before webhook, webhook before browser return, duplicate webhook, and a payment marked pending for several minutes. Define server response/state for each and state three non-negotiable checks before value delivery.

**Submission:** One Markdown file, paper worksheet or authorized local sandbox artefact showing the work, money/state checks and evidence status. Explicitly mark simulated versus executed steps.

## 7. Worked solution and verification

Correct: browser returns early → page remains verifying; webhook arrives early → authorized server may show paid after atomic verified fulfillment; duplicate webhook → no new ledger row or duplicate delivery; pending status → not paid, no delivery, optional scheduled server verification. Mandatory checks include reference match, verified provider success and exact amount/currency match.

**Required check:** No money is credited, paid out or unlocked solely because a browser says success. Verify the independent evidence and preserve an immutable audit trail.

## 8. Typical errors and safe recovery

| Error | Recovery |
| --- | --- |
| Redirect URL is treated as success | Keep pending until server verification |
| Provider returns data.status=pending | Do not credit or fulfill; retry later |
| Event signature checked on reformatted JSON | Use provider-documented raw-body bytes and constant-time comparison |
| Duplicate event causes extra top-up | Add database-level unique reference and transactional fulfillment |
| User sends a different amount from UI | Compare against server-stored order price |

## 9. Self-assessment with correct answers

1. Does return URL authorize fulfillment? **No.**
2. What does a webhook do? **Notifies your server of an event.**
3. What does Paystack data.status convey? **Actual transaction status, distinct from wrapper status.**
4. Why check raw bytes for HMAC? **Serialization changes can alter the digest.**
5. Why a unique fulfillment constraint? **To prevent duplicates under concurrency.**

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
**Previous:** [FIN01](FIN01.md), [F06](F06.md)  
**Next:** [FIN03](FIN03.md)  
**Further reading:** [Paystack webhooks](https://paystack.com/docs/payments/webhooks/), [Paystack verify payments](https://paystack.com/docs/payments/verify-payments/)

**Documentation caution:** Provider API behavior and legal duties can change. Follow current official docs and obtain specialist review before a real-money implementation. Authorship is not certification or provider-side execution evidence.
