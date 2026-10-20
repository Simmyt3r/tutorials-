# SEC05: Incident Reporting, Recovery, Authorization and Ethics

**Module ID:** SEC05  
**Track / level:** Cybersecurity Fundamentals · Level 4  
**Prerequisites:** [SEC04](SEC04.md), [SEC01](SEC01.md)  
**Practical outcome:** Prepare a defensible incident ticket and non-destructive recovery checklist from an invented event.  
**Estimated time:** 5–7 hours  
**Primary tool:** Paper incident form and fictional timeline  
**Cost / account / platform:** Free, offline; no incident-response changes on real assets without assignment  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

The first job during a possible incident is not to improvise a 'hack back'. Preserve trustworthy observations, protect people and escalate through authorized channels.

**See the end product first:** Prepare a defensible incident ticket and non-destructive recovery checklist from an invented event. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SEC04](SEC04.md), [SEC01](SEC01.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Notice signal"]
  B["Check authorization and urgency"]
  C["Preserve relevant records"]
  D["Report and triage"]
  E["Contain and recover"]
  F["Document lessons and notifications"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Notice signal; 2. Check authorization and urgency; 3. Preserve relevant records; 4. Report and triage; 5. Contain and recover; 6. Document lessons and notifications. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Incident | Event affecting security objectives | Account data exposure |
| Containment | Limit potential harm | Revoke compromised test token |
| Evidence | Preserved facts | Timestamped sanitized log |
| Escalation | Send to designated responder | Contact security lead |
| Postmortem | Learning review after recovery | Update procedure |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Paper incident form and fictional timeline. Free, offline; no incident-response changes on real assets without assignment. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Prepare a defensible incident ticket and non-destructive recovery checklist from an invented event.

1. Read fictional alert: 09:00 multiple failed sign-ins; 09:10 a demo account created an unexpected export; 09:20 instructor noticed. None describes an observed real breach.

2. Distinguish facts from assumptions. A log event is not proof of a specific attacker's identity.

3. Create incident ticket with fictional ID, detection time, system, observed behavior, affected synthetic data, initial severity and owner.

4. Write exact evidence-handling plan: preserve original logs securely, note source/time zone and access, hash copies only if appropriately trained, redact personal identifiers in classroom report.

5. Define escalation: who can disable accounts, who contacts affected users, who checks legal/reporting obligations and who approves restoration.

6. Plan authorized containment, such as temporarily locking a dummy test account or revoking a known compromised practice credential, but do not perform it outside your own lab.

7. Define recovery: verified backup, integrity checks, rotation of authorized secrets, function tests and monitoring after restore.

8. Separate communication for customers, technical responders and management; avoid falsely declaring confirmed breach or clearance.

9. Write a short blameless retrospective describing contributing gaps, controls and an assigned follow-up with review deadline.

10. Explain professional ethics: written scope, necessity and proportionality; no revenge scans, interception, unauthorized account access or public exposure of victim data.



## 7. Worked result and checks

The observed fictional sequence justifies investigation and protective controls but not a public claim that a named person stole data.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Make a complete response packet for an imaginary lost training laptop with only fake files: chronology, triage, containment decision, recovery test and learning actions.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Correct response records time, owner, approved scope, likely impact, access revocation, encryption/backup checks and escalation without exaggeration.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Destroying evidence; naming an attacker without proof; reporting investigation as confirmed breach; sharing logs publicly; restoring before testing backup integrity.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why begin with a clear outcome?** It lets you detect whether the exercise actually worked.
2. **Why separate sample evidence from real evidence?** Fictional data cannot support claims about people or an actual deployed system.
3. **How should an unperformed software action be recorded?** As **NOT RUN**, not PASS.
4. **What makes a claim reproducible?** Inputs, assumptions, steps, environment and expected checks are available.
5. **What must a good conclusion contain?** The specific result, correct scope, at least one limitation and an appropriately cautious claim.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains terms and states a measurable target | 5 |
| Follows a logical, labelled process with diagram | 5 |
| Completes guided calculations/actions correctly | 5 |
| Solves changed-data independent task | 5 |
| Checks errors, limitations, data ethics and authorization | 5 |
| Preserves reproducible evidence and communicates clearly | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** For real incidents, follow employer and applicable legal/notification requirements and escalate to qualified responders. Never take unauthorized investigative actions.

## 14. References and next step

- **Next in this writing batch:** [SEC-C](SEC-C.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://csrc.nist.gov/pubs/sp/800/61/r3/final

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
