# GOV02: Inclusive Forms, Identity, Validation and Eligibility

**Module ID:** GOV02  
**Track:** GOV civic technology and public-service design · Level 4  
**Prerequisites:** [GOV01](GOV01.md), [I09](I09.md)  
**Estimated time:** 3–4 hours  
**Outcome:** Explain and build a safe, accessible, traceable fictional service workflow.  
**Access:** Markdown or paper; no real government credentials or personal IDs necessary.  
**Status:** Authored Markdown; live novice testing, independent software and legal review pending.  
**Ethics:** Only invented users and mock services. No unsupported real public-service status claims.

## 1. Everyday problem and finished example

A public digital service must support applicants through entry, submission, follow-up and correction, including people without reliable internet or devices. A form alone is not the complete service.

## 2. Workflow diagram

~~~mermaid
flowchart TD
 A[Plain-language eligibility]-->B[Minimal fields]
 B-->C[Validate on client and server]
 C-->D{Acceptable?}
 D-->|No|E[Helpful correction]
 E-->B
 D-->|Yes|F[Review and reference]
~~~

**Text alternative:** Follow a fictional service request from initial information through accessible submission, back-office review, notification and possible correction. Staff actions require permitted roles.

## 3. Essential terms

**Applicant** means the person requesting a service; **case** is its unique tracked record; **actor** is a user or staff role; **validation** checks acceptable input; **audit event** records a change; **grievance** is a complaint or appeal.

## 4. Guided practical

1. Continue a fabricated community library-card application. This low-risk demo does not require NIN, biometrics, identity document scans or real people's contact details.
2. State eligibility in one sentence: all invented practice applicants choosing a fictional branch may request a card. Do not present this as a real authority's rules.
3. Build a four-field form: invented_applicant_code, branch_code, preferred_help_channel (optional), and acknowledgment of notice. Describe a purpose and minimal retention for each.
4. Label each control with accessible text and sample format; show error messages in words. For code field: 3–12 letters. Empty code -> "Enter your 3–12-letter practice code".
5. Add server-side validation in a proposed workflow. Client-side checks can improve usability but can be bypassed; trust neither hidden fields nor prices/identity claims in a browser request.
6. Add review screen showing values, Edit link and Submit. Only after accepted logical submission, allocate fictitious reference LAB-001 and a status page.
7. Define duplicate-submit behavior so a double tap returns the same result instead of creating two case records. Consider network interruptions and safe retry.
8. Show an assisted desk worksheet with the same fields and receipt. Add privacy notice explaining fictional purpose, access, change requests and deletion policy.
9. Distinguish verifying who someone is from checking whether they are eligible. Higher-risk services need separate legal, security and identity design.

## 5. Guided changed-data exercise

Deliberately submit a code containing a digit. Show an understandable error and retained unaffected values. Do not publish any real applicant data.

## 6. Independent task

Design a lost-library-item form with at most five fictional fields, three server validation rules, one duplicate-request control, a printed receipt and a privacy explanation.

**Deliver:** A plain Markdown or printable service design, synthetic data samples, answer key, privacy/access route and a test log distinguishing executed from simulated.

## 7. Model answer and checks

Good design minimizes fields, declares eligibility, offers correction and assisted entry, and treats server validation as required. Receipt is a simulation, not issuance of a real benefit.

## 8. Common failures and recovery

Unexplained red outline -> add text; NIN required for unrelated low-risk lab -> remove; back button clears all data -> preserve safe draft; duplicate requests -> use logical idempotency.

## 9. Five questions with answers

What is eligibility? Policy qualification. Server-side validation required? Yes. Does collecting extra identity help by default? No. Why review screen? Correct mistakes. Receipt means official issuance? No.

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

**Next:** [GOV03](GOV03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.w3.org/WAI/tutorials/forms/

**Verification boundary:** Written teaching example only, not a government-operated service, regulatory opinion or field trial.
