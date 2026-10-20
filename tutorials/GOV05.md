# GOV05: Service Completion Metrics, Ethical Open Data and Pilot Evaluation

**Module ID:** GOV05  
**Track:** GOV civic technology and public-service design · Level 4  
**Prerequisites:** [GOV04](GOV04.md), [F04](F04.md)  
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
 A[Define service goal]-->B[Choose denominators]
 B-->C[Measure outcomes]
 C-->D[Check excluded users]
 D-->E[Aggregate safely]
 E-->F[Test improvement without overclaiming]
~~~

**Text alternative:** Follow a fictional service request from initial information through accessible submission, back-office review, notification and possible correction. Staff actions require permitted roles.

## 3. Essential terms

**Applicant** means the person requesting a service; **case** is its unique tracked record; **actor** is a user or staff role; **validation** checks acceptable input; **audit event** records a change; **grievance** is a complaint or appeal.

## 4. Guided practical

1. Create a fictional weekly service report: 100 application starts, 70 successful submissions, 60 fully resolved requests.
2. Calculate submission rate=70/100=**70%**. Do not report 60/100 as the form submission rate: that measures a different stage of the journey.
3. If 48 of 60 resolutions meet an internally defined five-day target, attainment=48/60=**80%**; the target is fictional, not a statutory rule.
4. With invented completion times [1,2,3,3,10] days, sorted median=3 and mean=(1+2+3+3+10)/5=3.8. Explain why an extreme duration raises mean.
5. Build a five-metric dashboard outline: submissions, resolved cases, median time-to-decision, assisted-channel completion, and complaint follow-up. Specify denominator/source for each.
6. Identify invisible users: those who never reach online Start, those using assisted forms and those who abandon due to poor accessibility. Page clicks do not measure fairness or accuracy.
7. Design a safe public report with aggregated data, time span, limitations, methods, denominator, missingness and small-cell privacy/suppression.
8. Define a hypothetical pilot improvement: add a clear attachment-help screen, compare later completions with careful sample/season selection, and avoid claiming causation without proper evaluation.
9. Mark every number as invented example, not real public-service performance.

## 5. Guided changed-data exercise

Week two has 120 starts and 90 submitted: 75%. Improvement is **5 percentage points** from 70%, not necessarily 5% relative.

## 6. Independent task

Using weeks A=35/50, B=64/80, C=75/100, calculate completion rates, write one honest observation and specify one research test without claiming causality.

**Deliver:** A plain Markdown or printable service design, synthetic data samples, answer key, privacy/access route and a test log distinguishing executed from simulated.

## 7. Model answer and checks

Rates A=70%, B=80%, C=75%. Different user mixes, channel effects or changed cases may explain variation; measure actual user outcomes, not only clicks.

## 8. Common failures and recovery

No denominator -> cannot interpret; in-person activity omitted -> biased metric; tiny group revealed -> suppress; target labelled law -> correct to proposed internal target.

## 9. Five questions with answers

70/100? 70%. 48/60? 80%. Median [1,2,3,3,10]? 3. Does view count prove success? No. Why small-cell suppression? Privacy.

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

**Next:** [GOV-C](GOV-C.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.gov.uk/service-manual/measuring-success

**Verification boundary:** Written teaching example only, not a government-operated service, regulatory opinion or field trial.
