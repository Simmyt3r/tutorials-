# HLT-C: Capstone: Safe Synthetic EHR Workflow and Audit

**Module:** HLT-C | **Track:** Health Informatics | **Level:** Specialist  
**Prerequisites:** [HLT01](HLT01.md), [HLT02](HLT02.md), [HLT03](HLT03.md), [HLT04](HLT04.md), [HLT05](HLT05.md)  
**Practical outcome:** Complete and explain an ethical, independently checkable example.  
**Time:** 4–6 hours plus capstone project time.  
**Tool:** Markdown, CSV and diagrams only; free text/paper alternative available.  
**Status:** Complete written draft, NOT novice-tested or validated on a named live application.

## Why this matters and what success looks like

Acceptable packet has two fake identities, ten clearly invented audit rows, three wrong-input branches, downtime reconciliation and human sign-off.

The learner must identify the users, information needed, expected result, error branches and proof. A strong explanation is valuable, but neither a plausible screen nor an exam score establishes operational safety.

## A beginner's vocabulary

| Word | Simple meaning | Check |
| --- | --- | --- |
| Input | Information needed before an action | Is it valid and fictional? |
| Step | One understandable action | Can a novice follow it? |
| Role | Person permitted to carry out a task | Is access appropriate? |
| Validation | Checking a stated rule | Is a blank value handled? |
| Outcome | The result after work is done | Does it match expectation? |
| Evidence | Truthful observation of a result | Was it actually performed? |
| Recovery | Returning safely after a problem | Are original records preserved? |

**Prerequisite help:** [HLT01](HLT01.md), [HLT02](HLT02.md), [HLT03](HLT03.md), [HLT04](HLT04.md), [HLT05](HLT05.md). Describe any forgotten terms in your own words before continuing.

## Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Identify authorized scope"]
  B["Prepare fictional input"]
  C["Follow guided procedure"]
  D["Validate rules and permissions"]
  E["Compare actual with expected"]
  F["Document, correct and assess"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text alternative:** 1. Identify authorized scope; 2. Prepare fictional input; 3. Follow guided procedure; 4. Validate rules and permissions; 5. Compare actual with expected; 6. Document, correct and assess. Reproduce this as labelled paper boxes connected by arrows if Mermaid rendering is unavailable.

## Prepare a safe exercise

Create a folder `practice-hlt-c`. Use only the fake identities, records or files described here. Real clinical records, medical advice, real institutional permissions, credential collection or actual recruitment are never necessary. Only perform software changes in a device/account you own or for which you have explicit approval. Mark any interface you could not open **NOT RUN**.

## Guided practice: I do, we do, you do

**Target:** Acceptable packet has two fake identities, ten clearly invented audit rows, three wrong-input branches, downtime reconciliation and human sign-off.

1. Set imaginary walk-in clinic scope with zero real data.

2. Create fake P101 P102 and three appointments.

3. Draw registration booking clinical note and follow-up boundaries.

4. Specify registrar clinician auditor rights matrix.

5. Build note-sign and amend rules preserving history.

6. Create ten invented audit events with allow/deny and timestamps.

7. Simulate invalid patient ID and wrong unit error.

8. Simulate service outage and protected paper capture.

9. Match downtime record to correct electronic fake record.

10. Create five safety and five accessibility checks.

11. Write README explaining NOT RUN and human oversight.

12. Present independent changed-patient case with threat and recovery table.

### Verification record

| What to check | Expected | Result status |
| --- | --- | --- |
| Preparation | Fictional data / owned test environment | PASS, FAIL or NOT RUN |
| Main process | Stated expected example result | PASS, FAIL or SIMULATED |
| Wrong-input route | Stop and safe recovery | PASS, FAIL or NOT RUN |
| Independent task | New example solved without hints | PASS, FAIL or NOT RUN |

Do not claim a security check, clinical review, clinical software test or usability pilot was run merely because the teaching material contains its instructions.

## Worked answer and interpretation

Acceptable packet has two fake identities, ten clearly invented audit rows, three wrong-input branches, downtime reconciliation and human sign-off.

The workflow must preserve ownership, keep unknown fields unknown, reject invalid inputs and document who is permitted to approve the result. Where clinical care might be affected, a qualified human and institutional policy must make the decision, not this classroom worksheet.

## Independent assignment

Change to fictional mobile outreach clinic with three synthetic visits and repeat roles, audit and safety checklist.

**Submit:** a clearly named practice artifact, diagram and text explanation, changed-input example, two deliberately incorrect cases, safe recovery, source/version or tool-state notes, and completed verification table. A paper response demonstrates conceptual mastery, not execution of a third-party application.

## Troubleshooting

- **Wrong target, user or record:** Stop, compare the fictional identifier and recheck permissions. Never repair actual healthcare data as an exercise.
- **Missing field:** Use an explicit missing/unknown state; do not invent normal values or consent.
- **Unclear button or unsupported tool:** Refer to the current official instructions and record NOT RUN where appropriate.
- **Unexpected result:** Preserve the source, compare with stated acceptance rule and note correction before retrying.
- **Privacy risk:** Use synthetic substitutes, prevent broad sharing and request authorized review.

## Short assessment and solutions

1. What should be verified before handling any record? **Authorized purpose and the correct identity/scope.**
2. Is an unavailable operation a PASS? **No, mark NOT RUN.**
3. Should an unrecorded observation be treated as normal? **No, retain missing status.**
4. Why include another dataset? **To verify generalization beyond copying.**
5. Is a teaching project a certified healthcare system? **No, it needs specialist, safety, regulatory and operational review.**

| Rubric category | Marks |
| --- | ---: |
| Task purpose and new terminology | 5 |
| Workflow diagram plus text description | 5 |
| Correct guided example | 5 |
| Independent varied task | 5 |
| Privacy, permissions, safety and recovery | 5 |
| Reproducibility and honest evidence | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Reassess unsafe behaviour regardless of numerical score.

## Offline/accessibility route and facilitator notes

Use large print, keyboard-friendly editing, accessible text-based diagram descriptions and paper-only mock records. Divide explanation into short demonstrations, group practice and learner-independent work. No health history is requested. Actual participant studies require informed consent and, where applicable, formal ethics review. The facilitator must verify specific software/version behaviour before claiming it is tested.

## References and progression

Official starting resource: https://www.who.int/teams/digital-health-and-innovation.  
**Optional next tool lab:** [HLT-T01](HLT-T01.md) introduces FHIR JSON checks with synthetic records.  
[Curriculum](../tutorial%20graph.md) · [Production TODO](../TODO.md)

**Quality gate:** Draft has instructional content and worked checks; live learner study, actual EHR testing and vendor-UI verification have **not** been conducted here.
