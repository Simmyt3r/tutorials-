# GOV03: Case Tracking, Workflow Permissions and Audit Records

**Module ID:** GOV03  
**Track:** GOV civic technology and public-service design · Level 4  
**Prerequisites:** [GOV02](GOV02.md), [F05](F05.md)  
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
 A[Submitted]-->B[Triage]
 B-->C[Assigned review]
 C-->D{Decision}
 D-->|Approve|E[Notify and close]
 D-->|Reject|F[Reason and correction]
 F-->G[Appeal review]
~~~

**Text alternative:** Follow a fictional service request from initial information through accessible submission, back-office review, notification and possible correction. Staff actions require permitted roles.

## 3. Essential terms

**Applicant** means the person requesting a service; **case** is its unique tracked record; **actor** is a user or staff role; **validation** checks acceptable input; **audit event** records a change; **grievance** is a complaint or appeal.

## 4. Guided practical

1. Use a fictional community-hall reservation **enquiry**, not a legal permit. List states DRAFT, SUBMITTED, IN_REVIEW, APPROVED, REJECTED, CANCELLED and CLOSED.
2. For each state define allowed incoming/outgoing transitions. Example SUBMITTED -> IN_REVIEW by assigned intake officer; APPROVED -> CLOSED by authorized reviewer after notice.
3. Make an actor matrix: applicant can submit/view own request; desk clerk may record assisted submissions; reviewer can decide assigned cases; auditor reads an authorized event log.
4. Reject unauthorized state changes: an applicant cannot edit URL or hidden form to approve a case. Every transition is validated on server and logged.
5. Create synthetic case LAB-051 with event list: created, submitted, assigned, reviewed, approved/declined, notification sent. Include who, what, when, reason and previous/current state; no actual personal details.
6. Write two plain messages: approval explains next step; rejection specifies a *fictional* reason and correction/appeal instructions. Don't display unsupported legal claims.
7. Separate procurement from service casework. If the workflow eventually purchases equipment, a controlled purchasing process should keep specification, procurement authority, approvals and payments independently traceable.
8. Introduce an internal target (e.g. five business days, **not** a real legal SLA). Create an escalation if overdue rather than automatically marking a request approved.
9. Reversing an erroneous decision must create a new event, not erase old audit records. Retention and correction follow actual governance requirements when operational.

## 5. Guided changed-data exercise

If new evidence arrives after closure, do you delete the decision? No, apply authorized review/reopen with an append-only event.

## 6. Independent task

Create a six-state fictional school-resource request with transition/actor table, three prohibited transitions, audit schema and appeal path.

**Deliver:** A plain Markdown or printable service design, synthetic data samples, answer key, privacy/access route and a test log distinguishing executed from simulated.

## 7. Model answer and checks

Correct workflow has role-limited state moves, reasons, reference and auditable history. A frontend status display alone does not enforce authorization.

## 8. Common failures and recovery

No owner for unresolved cases -> assign; clerks can approve their own spending -> separate duties; log overwriting -> append; expired request silently closed -> escalation.

## 9. Five questions with answers

What is audit trail? Chronological attributable events. Does UI hiding grant security? No. Who may change status? Authorized role. What if deadline missed? Escalate. Is example SLA statutory? No.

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

**Next:** [GOV04](GOV04.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.gov.uk/service-manual

**Verification boundary:** Written teaching example only, not a government-operated service, regulatory opinion or field trial.
