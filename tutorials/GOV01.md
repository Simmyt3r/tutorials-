# GOV01: Accessible Citizen Journeys and Public-Service Basics

**Module ID:** GOV01  
**Track:** GOV civic technology and public-service design · Level 4  
**Prerequisites:** [F09](F09.md), [F12](F12.md)  
**Estimated time:** 3–4 hours  
**Outcome:** Explain and build a safe, accessible, traceable fictional service workflow.  
**Access:** Markdown or paper; no real government credentials or personal IDs necessary.  
**Status:** Authored Markdown; live novice testing, independent software and legal review pending.  
**Ethics:** Only invented users and mock services. No unsupported real public-service status claims.

## 1. Everyday problem and finished example

A public digital service must support applicants through entry, submission, follow-up and correction, including people without reliable internet or devices. A form alone is not the complete service.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Citizen need]-->B[Learn eligibility]
 B-->C[Online or assisted entry]
 C-->D[Submit and get reference]
 D-->E[Track and resolve]
 E-->F[Correction or appeal]
~~~

**Text alternative:** Follow a fictional service request from initial information through accessible submission, back-office review, notification and possible correction. Staff actions require permitted roles.

## 3. Essential terms

**Applicant** means the person requesting a service; **case** is its unique tracked record; **actor** is a user or staff role; **validation** checks acceptable input; **audit event** records a change; **grievance** is a complaint or appeal.

## 4. Guided practical

1. Design a **fictional** public library-card request, not an actual government application. State the outcome: obtain a receipt and know if the request was decided.
2. Write personas: (A) shared basic Android/data limits, (B) keyboard/screen-reader user, (C) no reliable internet but assisted desk available. These are invented personas, not real observations.
3. Create a user journey in eight stages: find service, read criteria, choose channel, prepare information, fill form, review submission, obtain tracking reference, receive result/correction route.
4. On paper divide the service into two swimlanes: Citizen visible steps and Service staff/back-office steps. Draw where a request moves between them and which staff role can act.
5. For each stage write an exclusion risk and remedy. Example: unreadable small text -> larger accessible headings; intermittent network -> paper/assisted submission; confusing eligibility -> plain-language examples.
6. Draft a first-page mock with service title, what you need, time to complete, start button, get help and accessible alternative. Mark any time target a *proposed example*, not a statutory deadline.
7. Ensure online and paper requests both receive unique references and a way to check status. A pretty form that loses applications is not a complete service.
8. Rehearse the process with paper cards and mark it as simulation; real usability observation requires participants and permission.

## 5. Guided changed-data exercise

Change entry route from mobile to assisted counter service: what is the same unique tracking state and confirmation?

## 6. Independent task

Design a fictional community meeting-hall enquiry with 3 personas, 2 entry routes, 4 actor responsibilities, 3 errors and recoveries, and an accessible printable handout.

**Deliver:** A plain Markdown or printable service design, synthetic data samples, answer key, privacy/access route and a test log distinguishing executed from simulated.

## 7. Model answer and checks

A complete journey covers application plus confirmation, tracking, denial explanation and appeal, with equivalent access channels; a mere form screenshot is insufficient.

## 8. Common failures and recovery

No offline alternative -> design assisted desk; no request ID -> generate receipt; legal time limit invented -> mark practice-only; users cannot request corrections -> add review route.

## 9. Five questions with answers

What is a service journey? Full user pathway. Why a receipt? Tracking. What is assisted digital? Human-supported online access. Can a screen-only design pass accessibility? No. Is the mock official? No.

## 10. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Concepts and user needs | 5 |
| Guided task or honest simulation | 5 |
| Independent changed-data exercise | 5 |
| Correct evidence and reasoning | 5 |
| Error/complaint recovery | 5 |
| Accessibility, privacy and clarity | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no fabricated user-testing or unauthorized service assertion.

## 11. Offline and accessible practice

Use large-print paper forms, explicit labels and independent human assistance. Provide a text equivalent to the diagram and do not assume a particular disability or device. A mock form on paper is not a deployed service.

## 12. Continue

**Next:** [GOV02](GOV02.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.gov.uk/service-manual

**Verification boundary:** Written teaching example only, not a government-operated service, regulatory opinion or field trial.
