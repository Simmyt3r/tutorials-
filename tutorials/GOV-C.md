# GOV-C: Capstone: Accessible, Trackable Citizen-Service Demonstration

**Module ID:** GOV-C  
**Track:** GOV civic technology and public-service design · Level 4 capstone  
**Prerequisites:** [GOV01](GOV01.md), [GOV02](GOV02.md), [GOV03](GOV03.md), [GOV04](GOV04.md), [GOV05](GOV05.md)  
**Estimated time:** 8–12 hours  
**Outcome:** Explain and build a safe, accessible, traceable fictional service workflow.  
**Access:** Markdown or paper; no real government credentials or personal IDs necessary.  
**Status:** Authored Markdown; live novice testing, independent software and legal review pending.  
**Ethics:** Only invented users and mock services. No unsupported real public-service status claims.

## 1. Everyday problem and finished example

A public digital service must support applicants through entry, submission, follow-up and correction, including people without reliable internet or devices. A form alone is not the complete service.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[User needs and channels]-->B[Accessible form]
 B-->C[Confirm and track]
 C-->D[Role-based review]
 D-->E[Decision and appeal]
 E-->F[Privacy-safe service metrics]
~~~

**Text alternative:** Follow a fictional service request from initial information through accessible submission, back-office review, notification and possible correction. Staff actions require permitted roles.

## 3. Essential terms

**Applicant** means the person requesting a service; **case** is its unique tracked record; **actor** is a user or staff role; **validation** checks acceptable input; **audit event** records a change; **grievance** is a complaint or appeal.

## 4. Guided practical

1. Create a **fictional community reading-card request**. This is a learning mock-up, not a public authority, real program or official eligibility portal.
2. Define three invented personas: phone-only, keyboard/screen-reader and in-person assisted. Each must understand criteria, apply and track with same case reference.
3. Draw three full pages: landing with criteria/help, a minimal four-field form with errors and review, and a receipt/status page. Include an accessible paper form that enters the same back-office workflow.
4. Design (or implement locally with synthetic records) backend schema: case_id, harmless applicant_alias, channel, state, created_at, reviewer_id (fictional), status_history. Validate ownership and roles on server, never rely on hiding UI buttons.
5. Define statuses DRAFT → SUBMITTED → IN_REVIEW → APPROVED or REJECTED → CLOSED, with a documented correction/appeal route. Each transition logs actor role, time, reason and from/to state.
6. Prepare six test cases: normal submission, missing mandatory field, duplicate click, unauthorized decision change, broken network/retry, rejected application with appeal. Each has expected vs observed/not-run.
7. Write privacy notice, retention/response owner, no unnecessary ID fields, staff least privilege and confidential complaint channel. For all actual legal requirements seek authoritative current review before deployment.
8. Provide five aggregate metrics with denominators: starts, submits, resolved, median resolution days and complaints responded. All sample results are fake; do not present as official data.
9. If implemented as prototype, run keyboard/contrast checks, save evidence and test a clean start. If only a paper interface exists, mark implementation and real user pilot **pending**.
10. Deliver a README, actor/state diagram, three page mockups, fake data, test matrix, assessment rubric, offline route, risk list and version history. No real identity or personal files.

## 5. Guided changed-data exercise

With 50 starts and 35 submitted, submission rate=70%; 21 resolved is not same metric.

## 6. Independent task

Build a different fictitious lost-library-book-help portal including four accessible screens, a desk alternative, six-state workflow, review/appeal route, threat map and an eight-test evidence register.

**Deliver:** A plain Markdown or printable service design, synthetic data samples, answer key, privacy/access route and a test log distinguishing executed from simulated.

## 7. Model answer and checks

Strong result preserves tracking across all channels, uses minimum fields, logs role-limited decisions and does not falsely claim government authorization, legal compliance or a user pilot.

## 8. Common failures and recovery

Only online route -> assisted desk; denial without explanation -> appeal; role check frontend only -> server authorization; invented tests marked pass -> relabel not run.

## 9. Five questions with answers

Is this mock official? No. What is a status reference for? Track case. Does hiding a button authorize? No. Should a denial allow correction? Yes. Can simulated pilot prove adoption? No.

## 10. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Citizen problem and entry routes | 15 |
| Clear form and workflow | 20 |
| Role control and audit | 20 |
| Privacy and accessibility | 20 |
| Evaluation and complaints | 15 |
| Transparent verification record | 10 |
| **Total** | **100** |

**Suggested mastery:** 80/100 with no fabricated user-testing or unauthorized service assertion.

## 11. Offline and accessible practice

Use large-print paper forms, explicit labels and independent human assistance. Provide a text equivalent to the diagram and do not assume a particular disability or device. A mock form on paper is not a deployed service.

## 12. Continue

**Next:** [GOV-T01](GOV-T01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.gov.uk/service-manual

**Verification boundary:** Written teaching example only, not a government-operated service, regulatory opinion or field trial.
