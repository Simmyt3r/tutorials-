# SEC-C: Cybersecurity Capstone: Defend an Authorized Fictional System

**Module ID:** SEC-C  
**Track / level:** Cybersecurity Fundamentals · Level 4 capstone  
**Prerequisites:** [SEC01](SEC01.md), [SEC02](SEC02.md), [SEC03](SEC03.md), [SEC04](SEC04.md), [SEC05](SEC05.md)  
**Practical outcome:** Create a complete defensive security review and response plan for an imaginary school portal.  
**Estimated time:** 8–12 hours  
**Primary tool:** Paper/Markdown, optional own local training machine  
**Cost / account / platform:** No paid tools or attack activity required  
**Content status:** Written lesson with scoped local exercise checks; independent learner and deployed-system validation pending.  
**Last software test:** 28 October 2026, selected offline Python fixtures; see scoped verification record. No real-system or independent learner test claimed.  

## 1. Start with a familiar problem

Useful security work produces an inventory, justified risks, practical controls and evidence that normal operations still work. A vulnerability list without an owner and follow-up is not a defence plan.

**See the end product first:** Create a complete defensive security review and response plan for an imaginary school portal. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SEC01](SEC01.md), [SEC02](SEC02.md), [SEC03](SEC03.md), [SEC04](SEC04.md), [SEC05](SEC05.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
  A["Approve scope"]
  B["Inventory assets"]
  C["Map boundaries and threats"]
  D["Prioritize safe controls"]
  E["Design validation checks"]
  F["Write incident and recovery drill"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Approve scope; 2. Inventory assets; 3. Map boundaries and threats; 4. Prioritize safe controls; 5. Design validation checks; 6. Write incident and recovery drill. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Risk register | Risks with owner/severity/control | Portal exposure R-01 |
| Control evidence | Observed or planned check | Permission review |
| Residual risk | What remains after mitigation | Social engineering |
| Recovery objective | Target for restored service | Agreed outage tolerance |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Paper/Markdown, optional own local training machine. No paid tools or attack activity required. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Create a complete defensive security review and response plan for an imaginary school portal.

1. Select a fictional learning portal containing dummy assignments, test accounts and local sample files; write scope statement: no public targets, no real student records.

2. Inventory at least six assets with owner, confidentiality and uptime significance.

3. Create data-flow diagram: learner browser -> public app -> authorization -> database; backups and event-log store are separate components.

4. Define three roles and permission matrix; add explicit deny checks for ordinary learner attempting admin actions.

5. Create five threat scenarios covering credentials, over-permissioned sharing, unpatched app, data loss and web input abuse. Rank impact/likelihood with assumptions.

6. Recommend at least eight proportionate controls: MFA, secure sessions, owner checks, parameterized SQL, output encoding, updates, logging, validated restore and change approvals.

7. Design 10 non-destructive verification cases: four role boundaries, two input validation, two backup/recovery checks and two failure-logging checks.

8. Write a simulated incident timeline, reporting form and escalation contacts by fictional role rather than actual personal information.

9. Write restoration drill: fake file changed, approved backup restored, content compared to expected, service operation retested; mark test NOT RUN unless actually executed.

10. Prepare 6-slide briefing and one-page handover showing priorities, cost assumptions, unresolved risks, owner, proposed deadline and measurable evidence.

11. Use rubric to separate reasoning, written plans and observed authorized action. Never use 'penetration tested' unless a permitted test was actually conducted.



### Supplied portal review pack

Use the seven assets in [SEC02](SEC02.md), PATCH-LAB-01 and event fixture in [SEC03](SEC03.md), N01/N02 and local functions in [SEC04](SEC04.md), and IR-LAB-01 in [SEC05](SEC05.md). They are teaching components, not evidence that a complete portal was deployed. Scope: review supplied synthetic records; execute only the supplied in-memory Python and temporary-file drills. No external endpoints, real account tests or device changes are needed.

Three fictional roles: learner reads only own notes and submits own work; instructor reviews assigned coursework only; operator maintains service/configuration but has no routine coursework-reading privilege. Operator emergency access, if ever needed, requires a separately approved, logged process. Deny unspecified actions by default.

| Action | Learner | Instructor | Operator |
| --- | --- | --- | --- |
| Read own note | allow | deny unless separately assigned | deny by default |
| Read another learner's private note | deny | deny unless explicitly within assigned coursework policy | deny by default |
| Review assigned submission | deny unless own | allow within assignment | deny by default |
| Change service configuration | deny | deny | allow under change approval |
| Restore backup | deny | deny | allow under recovery approval; restricted data access |

Do not treat the two learner identities in SEC04's function as an implementation of this full matrix: instructor/operator permissions remain planned tests until implemented.

For prioritization, use impact and likelihood scores 1=low, 2=medium, 3=high; multiply for an ordinal review queue (not a probability or expected monetary loss). Supplied assumptions are fictional: short-lived training data, one lab cohort and limited operator time. Explain any changed scores rather than presenting them as measured risk.

| ID / scenario | Impact × likelihood | Initial priority | Proposed control / owner | Remaining uncertainty |
| --- | --- | ---: | --- | --- |
| R1 stolen session reads notes | 3 × 2 | 6 | MFA, secure session lifecycle / identity owner | login/session behavior unimplemented |
| R2 cross-owner object read | 3 × 3 | 9 | enforce owner on each query / app owner | deployed integration not tested |
| R3 unsupported app build | 2 × 2 | 4 | inventory, trusted patch and smoke tests / operator | no actual vendor/advisory match |
| R4 lost or unusable backup | 3 × 2 | 6 | separate protected storage and restore drill / recovery owner | durability and schedules untested |
| R5 untrusted text rendered as markup | 2 × 2 | 4 | context-appropriate output encoding, bound SQL values / app owner | browser contexts/session controls not tested |

Worked priority: R2 first because of explicit cross-user confidentiality impact and the assumed likelihood. Passing SEC04 local tests reduces uncertainty about that function; it does not justify automatically reducing the score for an unseen production portal. Add controls for permission review, minimal audit logging and reviewed change approval to reach at least eight justified controls, each linked to an owner and check.

Ten verification cases (record actual result separately):

| ID | Check and expected result | Starting evidence route |
| --- | --- | --- |
| V1 | learner A reads N01 → A note only | SEC04 own-note unit test |
| V2 | learner A reads N02 → same denial as missing ID | SEC04 cross-owner test |
| V3 | learner cannot change configuration | planned, no admin endpoint supplied |
| V4 | operator cannot routinely read private notes | planned, full role system not supplied |
| V5 | blank/overlong comment → reject | SEC04 validation test |
| V6 | markup-like comment → encoded HTML text | SEC04 encoding test; browser rendering remains pending |
| V7 | backup copy recovers exact synthetic content | SEC05 file-recovery drill |
| V8 | changed backup fails expected-content check | SEC05 changed-input variation |
| V9 | failed-login events retained without passwords | SEC03 fixture review; real logger NOT RUN |
| V10 | failed update/smoke check produces restricted error evidence | planned integration, no updater/logger supplied |

Include all ten cases, even when NOT RUN; do not hide unimplemented boundaries. Local unit tests may be PASS **for local functions**, while full-system cases remain NOT RUN. The recovery drill demonstrates file content recovery, not database or portal service restoration. Add timestamped outputs and tool versions for execution evidence; invented scenario chronology must remain labelled SIMULATED.

Handover outline: scope/assets; roles/boundaries; prioritized risks; controls/tests; incident/recovery; unresolved work/owners. Six Markdown sections can serve as the six-slide briefing outline when presentation software is unavailable. For each unresolved item supply a proposed due date, acceptance check and resource assumption (for example, one lab review session; no claimed commercial quote). Preserve the 30-point rubric below and require independent café adaptation; copying the supplied pack alone is insufficient mastery.

## 7. Worked result and checks

Example role test: learner A requesting learner B's note should be denied server-side, regardless of whether a URL exists. A description alone is a test plan, not proof.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Complete an alternative defensive assessment for a fictional three-device digital café with a web booking form. Deliver scope, DFD, asset list, roles, risk matrix, 10 tests, mock incident and restore plan.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Reviewers should be able to identify what is protected, how each risk is treated, who may act, how normal features are checked and which checks are unverified.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Testing real websites without permission; no restore plan; tools mistaken for outcomes; security restrictions block accessibility without alternatives; invented PASS labels.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why define scope first?** It sets allowed assets, actions, evidence and stop conditions.
2. **What makes a risk actionable?** An asset-specific scenario with assumptions, priority, owner, control and measurable follow-up.
3. **What does a role matrix need?** Explicit allowed/denied actions including cross-owner and privileged boundaries.
4. **Can a written test plan be marked PASS?** No; record NOT RUN or SIMULATED until execution supports the result.
5. **What remains after passing local tests?** Untested integration, operational and human risks must remain explicit.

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

**Safety boundary:** No offensive testing, credential collection, scanning or access to real private systems is part of this capstone. All active verification must be owned/approved.

## 14. References and next step

- **Next in this writing batch:** [SEC-T01 roadmap node](../tutorial%20graph.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.nist.gov/cyberframework

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.



**Scoped verification (28 October 2026):** Executed the eight SEC04 unit tests, a deliberately failing expected result and the reverse-owner variation; executed SEC05 exact-content/hash file recovery and a changed-backup failure; checked SEC03 event counts and its 40-second/61-second alert-window variants. Checked Python syntax and Markdown fences. These are synthetic local exercises. Network controls, actual patching, login/session/CSRF integration, deployed role enforcement, browser rendering and independent learner use remain unverified.
