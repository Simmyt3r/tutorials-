# GOV04: Privacy Threats, Secure Roles, Complaints and Remediation

**Module ID:** GOV04  
**Track:** GOV civic technology and public-service design · Level 4  
**Prerequisites:** [GOV03](GOV03.md), [I10](I10.md)  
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
 A[Inventory minimum data]-->B[Assess collection risks]
 B-->C[Role/access controls]
 C-->D[Protect log and storage]
 D-->E[Complaint and correction]
 E-->F[Incident response and review]
~~~

**Text alternative:** Follow a fictional service request from initial information through accessible submission, back-office review, notification and possible correction. Staff actions require permitted roles.

## 3. Essential terms

**Applicant** means the person requesting a service; **case** is its unique tracked record; **actor** is a user or staff role; **validation** checks acceptable input; **audit event** records a change; **grievance** is a complaint or appeal.

## 4. Guided practical

1. Design only with synthetic library card application records. Build a field inventory with purpose, responsible role, sensitivity and retention/removal plan.
2. Identify six risks: public applicant list, staff viewing unrelated cases, lost printed forms, login/session compromise, accidental export of identity data, and developer logs leaking sensitive content.
3. Use a simple 1–3 likelihood × 1–3 impact fictional matrix. Highlight priority risks, but do not pretend it is a real penetration test or regulatory assessment.
4. Define roles: applicant can see own case; staff can view assigned cases; complaints reviewer can inspect authorized evidence; privileged admin actions require audit.
5. Limit logs to case reference, actor role, event time, action, decision and outcome. Never store passwords, PIN, OTP, raw identity documents or full form submissions in general logs.
6. Draft an assisted correction or appeal form with a private reply route. Never force a person to complain publicly on social media or reveal private medical or home data.
7. Draft incident steps: contain exposure, preserve logs, notify designated security/privacy officer, investigate scope, evaluate legal notification duties using current applicable law, remediate and review.
8. For Nigeria or another jurisdiction, refer uncertain legal duties to current regulator guidance and qualified legal advice. A tutorial does not license a data controller or certify compliance.
9. Document accessibility of complaint channel and state exactly who will process it in the fictional service.

## 5. Guided changed-data exercise

An intake user can read another district's cases. Immediate response is access restriction, evidence preservation and escalation, not deleting the log.

## 6. Independent task

Write five-threat matrix for a mock scholarship-interest form, with preventive controls, detection, response owner, complaint channel and minimum data fields.

**Deliver:** A plain Markdown or printable service design, synthetic data samples, answer key, privacy/access route and a test log distinguishing executed from simulated.

## 7. Model answer and checks

Protect personal data by minimizing it, restricting access, preserving evidence, and offering a confidential correction path. No paper worksheet proves an app secure.

## 8. Common failures and recovery

Login considered authorization -> check owner per resource; full NIN in logs -> remove and remediate; everyone sees grievances -> private access; undefined retention -> set policy ownership.

## 9. Five questions with answers

Authentication same as authorization? No. Can logs hold OTP? No. Should complaint route be public only? No. What is least privilege? Minimum permission. Does risk worksheet certify law compliance? No.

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

**Next:** [GOV05](GOV05.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.w3.org/TR/WCAG22/

**Verification boundary:** Written teaching example only, not a government-operated service, regulatory opinion or field trial.
