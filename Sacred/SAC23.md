# SAC23: How Mail Providers Queue, Relay and Deliver Email

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** SMTP providers, Mailpit and email delivery platforms  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

Email delivery uses distinct steps: composing a message, accepting it into a queue, relaying via SMTP, resolving recipient delivery hosts and reporting bounce/complaints. Providers manage reputation, rate limits, spam controls, DKIM/SPF/DMARC alignment, TLS where applicable, unsubscribes and suppression lists. SAC23 is an **outbox file sink** and never sends mail.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart LR
 A[App creates message]-->B[Outgoing queue]
 B-->C[SMTP relay]
 C-->D[DNS MX lookup]
 D-->E[Recipient mail server]
 E-->F[Delivery/bounce feedback]
~~~

**Text equivalent:** A App creates message  then B Outgoing queue  ; B then C SMTP relay  ; C then D DNS MX lookup  ; D then E Recipient mail server  ; E then F Delivery/bounce feedback . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC23
python Sacred/lab.py check SAC23
~~~

**Result location:** `Sacred/_work/SAC23/`. Inspect `outbox/message.eml and mail.json`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.


## 4. What successful verification means

One fictional `.eml` file exists. `mail.json` confirms nothing was sent; there are no external connections.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Open `outbox/message.eml` and inspect From, To, Subject and dummy body. The `.test` addresses are fictional and no external delivery occurs.
2. Read `mail.json`: `sent` is explicitly false. An `.eml` file is a message representation, not evidence an SMTP server accepted it.
3. Identify envelope sender versus visible From, recipients, MIME multipart bodies and attachments. These fields have different transport and display roles.
4. Draw SMTP submission → provider queue → remote MX → accept/defer/reject → bounce/complaint. Explain how 'accepted for delivery' can differ from 'placed in inbox'.
5. Design queue fields: message ID, recipient, template, attempt, next retry time, provider accepted state, delivered/bounced state and privacy-safe event log.
6. Write an idempotency requirement: repeated payment-webhook callbacks should not trigger duplicate notification emails. Do not send payment confirmation if settlement has not been independently verified.
7. For a real **safe local SMTP sink**, run a supported Mailpit installation/container on loopback, configure your test app SMTP to that sink and inspect messages in its local UI; never configure a real recipient for a dry run.
8. Explain SPF, DKIM and DMARC as domain authentication and policy mechanisms, not as magic guarantees that messages avoid spam.
9. Make error plan: SMTP timeout, wrong credentials, invalid recipient, rate limit, transient 4xx and permanent 5xx. Use bounded retries and suppression safeguards.
10. Avoid collecting real client addresses or exposing message content in training logs and screenshots.

## 6. Common problems and how to recover

If a tester calls the `.eml` a delivered message, correct the state. Real-provider acceptance and final mailbox delivery need separate evidence.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC23` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No SMTP listener, remote delivery, DNS MX routing, bounce webhooks, DMARC/DKIM, provider reputation, retry queue, complaints or message encryption.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Design a mail-center dry run for fictional course reminders with template, opt-out, allowed recipient, idempotency, retries and no-real-mail acceptance tests.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Why does HTTP 200 from an email provider's API not prove the recipient saw the email in their inbox?

**Model answer direction:** Identify the security, scale, persistence and operational boundaries. Distinguish storing bytes or displaying JSON from a production service with customers, promises and consequences.

## 10. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Explain real platform architecture | 5 |
| Follow correct mini implementation | 5 |
| Independently change/test synthetic example | 5 |
| Inspect and report actual verification evidence | 5 |
| Identify production gaps and failures | 5 |
| Privacy, ethics, operations and documentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. No production capability or hosted vendor equivalence is certified.

## 11. Official reference and continuation

**Documentation:** https://mailpit.axllent.org/  
**Next:** [SAC24](SAC24.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.
