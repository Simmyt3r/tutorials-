# FIN04: Payment Authentication, Fraud Prevention, Privacy and Compliance Boundaries

**Module ID:** FIN04  
**Track / level:** FIN · Financial technology and digital payments · L4  
**Prerequisites:** [FIN03](FIN03.md), [I04](I04.md), [I10](I10.md)  
**Outcome:** Design layered controls for payment and withdrawal flows without collecting unnecessary financial secrets.  
**Expected time:** 3–4 hours  
**Access:** Paper/Markdown simulation first; optional SQLite and approved sandbox provider later.  
**Financial safety:** Test mode and invented records only. No real customer funds, live transfers, card numbers, PINs or secrets in a tutorial repository.  
**Status:** Complete authored lesson; independent software, financial-control, accessibility and novice review pending.  
**Verification date:** 2026-10-19 (written examples; not tested against production providers).

## 1. Why this matters and finished outcome

A valid logged-in student must not be able to alter another student's wallet by changing a URL identifier. Likewise, a payout destination that was modified five seconds ago should not immediately receive a large transfer without review. Security is a **layered process**, not a CAPTCHA glued onto the checkout.

**Finished deliverable:** Design layered controls for payment and withdrawal flows without collecting unnecessary financial secrets.

## 2. Map the process

~~~mermaid
flowchart TD
 A[Request payment or payout] --> B[Authenticate actor]
 B --> C[Authorize exact action and owner]
 C --> D[Validate amount and destination]
 D --> E[Apply rate and risk controls]
 E --> F[Require approval when policy says so]
 F --> G[Record minimal audit evidence]
 G --> H[Verify provider outcome]
~~~

**Text alternative:** The diagram follows a financial action from its original request or verified evidence through durable, checkable outcomes. A request alone never proves that money was received or disbursed.

## 3. Five-minute vocabulary

| Term | Plain meaning | Example |
| --- | --- | --- |
| Authentication | Establish who is acting | Login + phishing-resistant MFA where possible |
| Authorization | Check what that person may do | Only own withdrawal request |
| Step-up verification | Extra check for a sensitive action | Reauthentication before changing payout details |
| Velocity limit | Limit unusually frequent actions | Number of payout attempts per period |
| Tokenization | Replace raw payment details with provider-issued token | Provider-managed payment method token |
| PCI DSS | Card-payment data security standard | Rules for handling card information |

## 4. Guided worked lesson

1. Classify assets: wallet balance, customer identity, payout destination, event signing keys and audit trail.
2. Draw actors and permissions: student may view own balances and request eligible payout; finance reviewer may approve within policy; support may investigate but cannot silently create credits; system worker may post verified provider events only.
3. For each money-changing API operation, require server-side authentication and ownership checks. Reject negative/zero amounts if inappropriate; enforce currency, limit, account state and rate controls.
4. Keep test and live provider credentials separate. Secret keys exist only in secret storage or server environment variables, never public JavaScript, mobile applications, screenshots or GitHub.
5. Handle card data through a trusted payment provider's hosted/tokenized workflow where possible. **Do not store CVV/PIN or sensitive authentication data after authorization**; never ask students to share OTPs in a helpdesk ticket. Assess the exact PCI DSS obligations with relevant qualified parties.
6. Detect unusual behavior proportionately: repeated payment reference reuse, rapid payout destination change, unusually high value, repeated failed authorizations and disputes. Generate review flags rather than automatically accusing a person of fraud.
7. Add audit metadata: case_id, authorized actor_id, action, target_ref, timestamp, before/after **non-sensitive** status, outcome and reason. Restrict viewing and deletion.
8. Add a withdrawal approval gate for high-risk cases with segregation of duties and a state such as REQUESTED → APPROVED → PROVIDER_SUBMITTED → CONFIRMED. Do not decrement liability as settled when merely approved.
9. Assess compliance scope: payment-services licensing, consumer disclosures, privacy, AML/KYC thresholds, cross-border rules, taxes and record retention depend on **jurisdiction, product role and partner agreements**. A tutorial cannot declare a specific startup automatically licensed or exempt. For Nigeria, confirm current requirements with CBN, NITDA/NDPC and legal/compliance professionals as applicable before real-money deployment.

## 5. Practice with support

**Together:** A requester changes payout destination on a fictional account, then requests ₦85,000. Write controls: reauthentication, delay or risk review under a documented policy, independently verify destination, dual approval where appropriate, and audit trail. Explain why a password alone is insufficient authorization.

## 6. Independent task

**Independent:** Design a threat table for fictional campus wallets with five misuse cases: another user's account ID, stolen session, leaked sandbox key, repeated payout attempts, and impersonated support agent. Provide prevention, detection, response and data minimized for each; classify which actions are authentication versus authorization.

**Submission:** One Markdown file, paper worksheet or authorized local sandbox artefact showing the work, money/state checks and evidence status. Explicitly mark simulated versus executed steps.

## 7. Worked solution and verification

ID swapping requires server-side owner checks even for signed-in users; stolen session calls for limited-life sessions and step-up on sensitive actions; leaked test key requires revocation/rotation and audit; high-velocity payout retries require per-user/action rate controls plus idempotency; fake support requests require trained staff, verified official channels and never sharing codes. All cases need specific authorization and audit boundaries.

**Required check:** No money is credited, paid out or unlocked solely because a browser says success. Verify the independent evidence and preserve an immutable audit trail.

## 8. Typical errors and safe recovery

| Error | Recovery |
| --- | --- |
| Client controls hide an admin button | Server still must enforce authorization |
| Signature key included in frontend | Rotate and move to server-only secret storage |
| Collecting card CVV in platform logs | Stop collection, secure incident response and follow PCI obligations |
| Risk score automatically bans without review | Include appeal and human escalation |
| Compliance claims made from tutorial alone | Identify applicable regulator, product type and professional review |

## 9. Self-assessment with correct answers

1. Authentication vs authorization? **Who you are vs what you can do.**
2. Is a disabled UI button access control? **No.**
3. Can a merchant store CVV after authorization? **No under PCI DSS.**
4. Is fraud alert equal to proven fraud? **No.**
5. Why separate duties? **Reduce single-person abuse and errors.**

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
**Previous:** [FIN03](FIN03.md), [I04](I04.md), [I10](I10.md)  
**Next:** [FIN05](FIN05.md)  
**Further reading:** [OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/), [PCI SSC sensitive authentication data FAQ](https://www.pcisecuritystandards.org/faqs/1533/), [CBN](https://www.cbn.gov.ng/)

**Documentation caution:** Provider API behavior and legal duties can change. Follow current official docs and obtain specialist review before a real-money implementation. Authorship is not certification or provider-side execution evidence.
