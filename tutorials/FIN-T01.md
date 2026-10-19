# FIN-T01: Payment Provider Test Mode: Initiate, Verify and Audit a Checkout

**Module ID:** FIN-T01  
**Track / level:** FIN · Financial technology tools · L4 laboratory  
**Prerequisites:** [FIN02](FIN02.md), [FIN05](FIN05.md)  
**Target skill:** Complete a safe, auditable exercise with Paystack test-mode dashboard (optional, authorized access); paper/local mock alternative.  
**Estimated time:** 3–5 hours  
**Status:** Authored lab instructions; independent learner/environment-specific validation is pending.  
**Safety:** Only fake identities, harmless fixtures, test mode, and authorized accounts. Never use live funds, genuine card details or credentials in tutorial repositories.

## 1. Tool and finished result

This tutorial uses **no live money**. Provider registration, availability of test keys, supported test instruments and callback setup vary by account and can change. A valid test workspace may require an authorized user to complete provider registration.

**Goal:** Use an authorized test account to verify one fictional ₦1,200 NGN order while leaving all keys and personal records out of GitHub. Where provider access is absent, execute the local mock path in [FIN-T03](FIN-T03.md) and label it mock-only.

**Result to produce:** working simulation or actual authorized local/sandbox exercise, traceable checklist, corrected answer and truthful status labels.

## 2. Flow diagram

~~~mermaid
sequenceDiagram
 participant Student as Fictional shopper
 participant App as Sandbox app
 participant PSP as Provider test mode
 Student->>App: Select ₦1,200 item
 App->>App: Store order amount = 120000 kobo
 App->>PSP: Server initializes reference and test checkout
 PSP-->>Student: Test checkout authorization URL
 Student->>PSP: Follow documented test procedure
 PSP-->>App: Test webhook/verification information
 App->>PSP: Server checks reference and outcome
 App->>App: Atomic one-time fulfillment
~~~

**Text equivalent:** The learner creates or imports fake transaction data, checks evidence against expected money/state values, handles rejected or duplicated outcomes, then reports discrepancies without fabricating execution.

## 3. Useful words

| Term | Meaning | Example |
| --- | --- | --- |
| Provider test mode | Environment for simulated transactions, not live collections | Test dashboard |
| Public key | Provider-designated non-secret identifier | Browser configuration, where permitted |
| Secret key | Server-only API credential | Environment secret store |
| Minor unit | Integer part of a currency | 120000 kobo = ₦1200 |
| Callback | Browser return | Not proof of success |
| Verify API | Server asks provider for recorded outcome | Actual status and amount |

## 4. Guided software practical

1. Obtain permission to use a **test-mode account**. In the provider's developer dashboard locate its test settings and read the current official sandbox instructions. Never switch to live mode for this exercise.
2. Draw two boxes labelled **browser** and **server**. Write PUBLIC TEST KEY (only if provider permits frontend use) in browser; write SECRET TEST KEY in server-side environment only. Do **not** paste even test keys into an issue, repository, screenshot or tutorial submission.
3. Create an invented order O-T1 with item "Practice Notes", amount 120000 minor units, NGN, state PENDING and a unique internal ID. The browser can request checkout but cannot select a different authoritative price.
4. From an authorized development server, initialize through the documented provider API using the stored server-side amount and proper credentials. Never place a secret in query parameters or static HTML. Record only the **reference** in the worksheet.
5. Open the provider-hosted **test payment** page and follow its **current documented test instrument or scenario**. Do not invent test-card numbers or enter any actual card details. If no usable test instrument is provided, stop and use FIN-T03's local mock.
6. After return, keep the order at PENDING until server-side verification confirms the reference, account context, exact amount, currency and success. With Paystack, the transaction's final state is in the API response **data.status**, not the wrapper response status.
7. If the provider supports webhooks, use an HTTPS endpoint with properly verified origin/signature, deduplication and a once-only fulfillment transaction; use [FIN02](FIN02.md) for the design. No publicly exposed unsigned local listener should be treated as production-ready.
8. Inspect the test provider statement/reference and your own pretend ledger. Expected if verified success: a single credit/fulfillment for 120000 kobo. If failed/pending: zero credits.
9. Exercise a repeated server verification and ensure it does **not** cause a second credit. If retrying a browser payment creates a *new* provider reference, follow the platform's documented order-level deduplication policy, not a careless assumption that same order always equals one provider attempt.
10. Create a test log with order ID, reference, expected amount/currency, verified status, attempt count, fulfillment count, evidence redacted, unresolved issues and exact actions actually performed. Do not include raw response bodies containing personal data.

## 5. Repeat the work together

Change the fictional item to a ₦950 course handout. The authorized charge is 95000 kobo. Even if a callback includes a claimed ₦1500 amount, the server must compare against 95000 and provider verification.

## 6. Independent task with different numbers

Draft and, if authorized, run three test references: A verified successful ₦1200, B pending ₦1200, C provider reports ₦1100 against expected ₦1200. Complete state and fulfillment tables, distinguish verified test outcomes from paper simulations, and show how duplicate webhook handling would be checked.

**Deliverable:** The actual local source/workbook or redacted sandbox documentation if executed, plus test output and limitations. A paper-only route is valid for concepts but not certified software use.

## 7. Check your answer

A can be marked paid with exactly one fulfillment if verification and transactional posting pass; B remains pending with zero fulfillment; C remains held for investigation with zero fulfillment. A signed event without exact amount match cannot override the order price.

## 8. Troubleshooting table

| Symptom | Recovery |
| --- | --- |
| No authorized test account | Use FIN-T03 local mock and label it clearly |
| Payment shows 'success' on return page | Await server verification |
| API call returns wrapper status true, data.status pending | Do not fulfill |
| Credentials leaked into repository | Revoke/rotate and remove using approved incident process; check history |
| Test reference posted twice | Enforce unique reference and atomic posting |

## 9. Knowledge check and answers

1. What funds may be involved? **Only simulated provider test transactions.** 2. Which key stays on server? **Secret key.** 3. Is redirect sufficient? **No.** 4. What amount does ₦1200 mean in kobo? **120000.** 5. How many wallet credits for one verified reference? **At most one.**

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

**Prerequisites:** [FIN02](FIN02.md), [FIN05](FIN05.md)  
**Next:** [FIN-T02](FIN-T02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official references:** [Paystack test payments](https://paystack.com/docs/payments/test-payments/), [Paystack verify payments](https://paystack.com/docs/payments/verify-payments/), [Paystack webhooks](https://paystack.com/docs/payments/webhooks/)

**Author verification:** Financial math and step descriptions were reviewed while writing; third-party sandbox credentials, desktop installs, learner assistive technology and independent end-to-end exercises have **not been executed or certified** by this authoring step.
