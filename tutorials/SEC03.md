# SEC03: Harden Configurations, Apply Patches and Review Logs

**Module ID:** SEC03  
**Track / level:** Cybersecurity Fundamentals · Level 4  
**Prerequisites:** [SEC02](SEC02.md), [SEC01](SEC01.md)  
**Practical outcome:** Draft a configuration baseline, safe patch plan and privacy-aware event triage.  
**Estimated time:** 4–6 hours  
**Primary tool:** Local OS update settings and synthetic log worksheet  
**Cost / account / platform:** Free; changes to real managed systems require administrator approval  
**Content status:** Written lesson with scoped local exercise checks; independent learner and deployed-system validation pending.  
**Last software test:** 28 October 2026, selected offline Python fixtures; see scoped verification record. No real-system or independent learner test claimed.  

## 1. Start with a familiar problem

Security changes should be planned, reviewed, tested and reversible. A green update screen alone is not evidence that business workflows survived.

**See the end product first:** Draft a configuration baseline, safe patch plan and privacy-aware event triage. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SEC02](SEC02.md), [SEC01](SEC01.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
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



### Supplied baseline, patch card and event evidence

This fictional kiosk baseline is a policy worksheet, not an instruction to change the learner's computer.

| Setting | Required baseline | Supplied current record | Action / owner |
| --- | --- | --- | --- |
| Interactive account | standard user | administrator | plan least-privilege change / kiosk owner |
| Screen lock | after 5 minutes idle | disabled | stage lock and accessibility checks / facilitator |
| Firewall | enabled, approved inbound exceptions only | enabled, exceptions unreviewed | review exceptions / administrator |
| Updates | trusted vendor source, reviewed applicability | review date missing | inventory first / administrator |
| Backups | separate restore-verified copy | job reports success only | isolated restore drill / recovery owner |

Patch card PATCH-LAB-01: a **fictional** vendor bulletin says DemoReader's installed training build is affected and its replacement addresses the issue. No actual product/version/CVE is asserted. Dependencies: kiosk document opening and printer workflow. Approver: fictional kiosk owner; maintenance window: 30 minutes; stop condition: failed normal-user document open, failed printing or unexpected privilege demand. Preserve approved configuration and backup first, stage the update, run the same smoke checks before/after, then approve promotion or a reviewed recovery path. If rollback would restore a known vulnerable build, document temporary isolation/compensating controls and obtain the owner's decision rather than silently declaring it safe.

Copy the six synthetic events below into `events.csv`. UTC is explicit; every row is one event, not a count inferred from another row.

```csv
time_utc,event_id,account,event,result,change_id
2026-10-28T08:00:00Z,E01,trainer,login,success,
2026-10-28T08:02:00Z,E02,unknown,login,failure,
2026-10-28T08:02:20Z,E03,unknown,login,failure,
2026-10-28T08:02:40Z,E04,unknown,login,failure,
2026-10-28T08:03:00Z,E05,trainer,update,success,PATCH-LAB-01
2026-10-28T08:04:00Z,E06,trainer,password_reset,success,
```

The earlier three-line example and this six-row fixture are separate scenarios. This fixture contains three failed logins, one successful login, one update event and one credential-management event. Illustrative rule: review at least three failed logins for the same account in any 60-second inclusive window. E02–E04 trigger review at 08:02:40. Shared account labels do not identify a person; typing mistakes, stale saved credentials and automated activity are alternative explanations. E05's change ID permits comparison to a change record but does not prove approval or successful business smoke tests. E06 requires context, not an automatic compromise label.

Preserve the raw fixture, record source/time zone and keep a sanitized review copy. In a real system use approved retention and access policies; do not invent a universal legal retention period. A minimal review note includes event IDs, rule/window, observed count, alternatives, owner, next evidence and decision. Repeat with E04 moved to 08:03:01: the three failures no longer fit a 60-second window, so that particular rule must not trigger. Do not change the rule retrospectively to force an alert.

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

1. **What is a baseline?** An agreed desired configuration, distinct from observed current state.
2. **Does patch installation complete validation?** No; check ordinary user workflows and dependencies afterward.
3. **Do failed logins prove compromise?** No; triage contextual evidence and plausible benign causes.
4. **When can rollback be risky?** When it restores a vulnerable version or conflicts with changed data/configuration.
5. **What belongs in an alert record?** Event IDs, time zone/window, rule, observations, alternatives, owner and next action.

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



**Scoped verification (28 October 2026):** Executed the eight SEC04 unit tests, a deliberately failing expected result and the reverse-owner variation; executed SEC05 exact-content/hash file recovery and a changed-backup failure; checked SEC03 event counts and its 40-second/61-second alert-window variants. Checked Python syntax and Markdown fences. These are synthetic local exercises. Network controls, actual patching, login/session/CSRF integration, deployed role enforcement, browser rendering and independent learner use remain unverified.
