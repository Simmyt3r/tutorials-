# SEC03: Harden Configurations, Apply Patches and Review Logs

**Module ID:** SEC03  
**Track / level:** Cybersecurity Fundamentals · Level 4  
**Prerequisites:** [SEC02](SEC02.md), [SEC01](SEC01.md)  
**Practical outcome:** Draft a configuration baseline, safe patch plan and privacy-aware event triage.  
**Estimated time:** 4–6 hours  
**Primary tool:** Local OS update settings and synthetic log worksheet  
**Cost / account / platform:** Free; changes to real managed systems require administrator approval  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Security changes should be planned, reviewed, tested and reversible. A green update screen alone is not evidence that business workflows survived.

**See the end product first:** Draft a configuration baseline, safe patch plan and privacy-aware event triage. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SEC02](SEC02.md), [SEC01](SEC01.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Inventory software"]
  B["Review desired baseline"]
  C["Stage approved patch"]
  D["Observe synthetic events"]
  E["Validate normal task"]
  F["Record recovery evidence"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Inventory software; 2. Review desired baseline; 3. Stage approved patch; 4. Observe synthetic events; 5. Validate normal task; 6. Record recovery evidence. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Patch | Vendor correction/update | Security fix |
| Baseline | Agreed safe settings | Firewall on |
| Rollback | Return to safe prior state | Restored configuration |
| Log | Record of events | Failed sign-in entry |
| False positive | Alarm without real incident | Planned admin sign-in |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Local OS update settings and synthetic log worksheet. Free; changes to real managed systems require administrator approval. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Draft a configuration baseline, safe patch plan and privacy-aware event triage.

1. Create a fictional device inventory with OS, app, owner, patch state, backup state and last-review date. Never invent actual update versions.

2. Choose baseline: standard accounts, locked screens, disk protection where available, enabled firewall, trusted updates and approved software list.

3. Write change request: what to update, why, dependency check, backup plan, business impact, approval owner and rollback method.

4. On your own authorized device, inspect update status without changing settings if permission is unclear. For all unperformed steps write NOT RUN.

5. Practice a patch sequence using paper simulation: verify origin -> backup -> approve -> update -> reboot if required -> run application smoke test -> log result.

6. Use fabricated logs: 08:00 account 'trainer' login succeeded; 08:02 unknown account failed 5 times; 08:04 'trainer' reset password. Do not treat names/times as real events.

7. Tag each fake log as authentication success, failed attempt or credential-management event. Note that repeated failures are a review signal, not proof of compromise.

8. Write an alert condition with false-positive examples and privacy-aware retention: repeated failures within a window need triage, not instant accusation.

9. Document safe response: preserve evidence, verify approval, isolate only if operationally authorized, escalate and test restoration.

10. Prepare before/after checklist recording approved settings, smoke-test expected results and reviewer sign-off; 'patch installed' without validation remains partial.



## 7. Worked result and checks

Five failures for an unknown account suggest a review queue; they are not sufficient to identify an attacker or justify changing other users' devices.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Build a patch plan for a fictional library kiosk and classify six self-invented event lines; include downtime communication, backup validation and failure rollback.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Valid deliverable separates proposed settings from observed changes and logs signals, review actions and ownership without publishing sensitive identifiers.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Patching production without authorization; deleting logs; assuming one failed login is an attack; reporting restore success without test.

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

**Safety boundary:** Only inspect/change systems you own or administer with explicit approval; redact event identifiers before sharing.

## 14. References and next step

- **Next in this writing batch:** [SEC04](SEC04.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.cisa.gov/resources-tools/resources/known-exploited-vulnerabilities-catalog

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
