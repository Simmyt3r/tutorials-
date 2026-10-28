# SEC01: Know Assets, Threats, Access and Recovery

**Module ID:** SEC01  
**Track / level:** Cybersecurity Fundamentals · Level 4  
**Prerequisites:** [I04](I04.md), [I10](I10.md), [F05](F05.md)  
**Practical outcome:** Write a proportionate threat model for a synthetic school-file portal.  
**Estimated time:** 4–6 hours  
**Primary tool:** Paper or Markdown security worksheet  
**Cost / account / platform:** Free offline exercise; no probing or real credentials  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Cybersecurity is primarily about protecting valuable systems and people while keeping services useful. Start by identifying what needs protection before choosing tools.

**See the end product first:** Write a proportionate threat model for a synthetic school-file portal. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [I04](I04.md), [I10](I10.md), [F05](F05.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["List assets"]
  B["Identify permitted users"]
  C["Imagine plausible threats"]
  D["Rate impact and likelihood"]
  E["Select controls"]
  F["Plan response and recovery"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. List assets; 2. Identify permitted users; 3. Imagine plausible threats; 4. Rate impact and likelihood; 5. Select controls; 6. Plan response and recovery. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Asset | Something worth protecting | Student practice files |
| Threat | Event that could cause harm | Account takeover |
| Vulnerability | Weakness that could be misused | Shared password |
| Likelihood | Estimated chance of threat | Low/medium/high |
| Least privilege | Only needed rights | Viewer cannot delete |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Paper or Markdown security worksheet. Free offline exercise; no probing or real credentials. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Write a proportionate threat model for a synthetic school-file portal.

1. Invent a school portal with practice assignments and dummy accounts; name assets: learning files, login identities, backups, audit history and availability.

2. Classify illustrative data: public practice files, internal drafts, and restricted records. No actual student records are needed.

3. Map roles: learner views own practice files, teacher reviews assigned submissions, administrator manages accounts. Deny all unexplained permissions.

4. Write four threat scenarios: reused password, accidental public sharing, lost laptop and ransomware affecting copies. Identify actors and possible impact without attack instructions.

5. Rank each in a simple qualitative risk table; explain why uncertainty is high and context may change ranking.

6. Choose layered protections: unique passwords/passkeys, MFA, restricted sharing, device encryption, timely updates and backups with restore drills.

7. Define password recovery with trusted provider workflow and avoid collecting passwords in a teacher spreadsheet.

8. Model a backup schedule and test one fake file restoration on paper or authorized storage. A copy is not a validated restore.

9. Decide early-warning events: unusual sign-ins, bulk deletions, permissions changed. Define responsible reviewer and privacy limits of logs.

10. Create one-page threat model listing owner, severity rationale, control, expected test, response and unresolved risk.



## 7. Worked result and checks

### A completed synthetic portal model

**Scope:** A fictional school portal stores practice assignments. Learners access their own files; teachers review assigned work. The model covers the portal and its backups, not every device in a school.

| Asset | Why protect it? | Example owner |
| --- | --- | --- |
| Practice files | Prevent unauthorized reading or alteration | Teacher |
| Login identities | Prevent impersonation | Account administrator |
| Backups | Recover deleted or damaged work | Backup custodian |
| Audit history | Investigate changes without exposing unnecessary personal data | Authorized reviewer |
| Service availability | Keep lessons usable | Service operator |

**Example permissions matrix:** “Assigned” means only the class/submissions allocated to that teacher. A technical administrator's account-management role does not automatically justify reading all file contents.

| Action | Learner | Teacher | Account administrator |
| --- | --- | --- | --- |
| Read practice submission | Own only | Assigned only | No routine content access |
| Edit submission | Own, before submission closes | Feedback only | No routine content edit |
| Change another user's role | No | No | Approved role changes |
| Review audit events | No | Relevant classroom events only | Authorized account/security events |
| Restore a backup | Request only | Request only | Approved operator procedure |

If one person holds several roles, document each separately. Real services may need different permissions; verify the available controls rather than assume this worksheet configures them.

### Worked qualitative risk register

Use Low, Medium and High as discussion categories, not measured probabilities. In this example, **High impact + Medium likelihood** is treated as a high review priority. Explain rankings; do not multiply category labels or report invented percentages.

| Scenario | Vulnerability and effect | Initial likelihood / impact | Control and owner | Expected verification | Residual risk |
| --- | --- | --- | --- | --- | --- |
| Account takeover | Reused password permits impersonation and altered submissions | Medium / High | Unique credentials and MFA; account administrator | In a sandbox, a learner account cannot change another learner's file | Session theft and recovery mistakes remain possible |
| Public draft exposure | Broad share setting exposes an internal draft | Medium / High | Restricted sharing and access review; teacher | An unauthorized test identity is denied; intended teacher can still read | A permitted reader can copy content |
| Lost laptop | Unlocked or unencrypted local files can be read | Medium / Medium | Encryption, locking and minimal local copies; device custodian | Record lock/encryption settings on an authorized device; do not lose a device as a test | An already unlocked session may remain exposed |
| Ransomware damages copies | Writable online backups share the same failure path | Medium / High | Separated backup access and restore drills; backup custodian | Restore one fictional file to a separate location and compare contents | Recent work since last backup may be lost |

These are **expected tests**, not observed outcomes. Fill in the evidence record only after execution.

### Response and recovery example: wrong sharing permission

1. Stop sharing the affected practice file using the authorized owner's controls.
2. Record the file, permission change and discovery time without copying sensitive contents into the incident log.
3. Notify the designated responsible person using the school's approved procedure.
4. Review who had access and what logs can establish. Lack of a download event is not proof that nobody copied the file.
5. Correct the permission, test with intended and unintended identities, and preserve evidence.
6. Review why the broad permission was possible and assign a follow-up action.

Revoking access prevents later access through that permission; it does not recall copies already made. A backup can help recover damaged content but cannot undo a confidentiality breach.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Make a threat model for a fictional digital café with 5 assets, 4 risks, roles matrix and restoration plan. Do not mention any real customer's data.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

One defensible fictional digital-café answer contains:

- **Five assets:** practice customer documents, till records, workstation configurations, router configuration and backup copies.
- **Four risks:** previous user's file left visible, accidental deletion, unauthorized router-setting change and malware damaging local files.
- **Roles:** customer can access only their own practice session; attendant manages printing and session cleanup; manager approves configuration and restore work. An ordinary customer cannot administer the router.
- **Restore plan:** choose a fictional file, keep an untouched reference, restore a backup to a different folder, compare its contents and record the recovery time. Document which recent changes were absent from that backup.

For the “previous user's file” risk, distinguish the **asset** (document), **threat** (another customer reads it), **vulnerability** (session data was retained) and **control** (isolated sessions with verified cleanup). A shared password is not a complete solution.

**Four minimum verification checks:** a customer cannot open another customer's practice file; a customer cannot change router settings; session cleanup removes only the intended fictional data; and a restored practice file matches its saved reference. Record each as an expected check until actually performed.

Other justified answers are acceptable. A role matrix that grants every user administrator access, or a restore plan that only says “make backups,” fails the least-privilege or recovery requirement.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Calling a threat a vulnerability; believing MFA prevents every incident; treating backup as verified restoration; sharing actual passwords for demonstration.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **A teacher's draft is the asset. What are a threat and a vulnerability?** Unauthorized reading is a threat; an overly broad share permission is a vulnerability that makes it possible.
2. **Should a learner receive administrator rights to submit homework?** No. Grant only the actions and file scope required for submission.
3. **Does MFA eliminate account takeover?** No. It reduces some credential risks; session theft and unsafe recovery can still undermine access.
4. **Why restore a fictional file instead of only checking that a backup exists?** Existence does not establish that the copy is readable, complete enough or recoverable.
5. **Does revoking a public link erase downloaded copies?** No. Restriction limits future access through that link, while earlier disclosure may remain.
6. **Can a paper risk table prove a permission setting works?** No. It explains the plan; verifying enforcement requires an actual authorized test and observed result.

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

**Safety boundary:** Authorized planning only. Security exercises never justify accessing other people's accounts, files or networks.

## 14. References and next step

- **Next in this writing batch:** [SEC02](SEC02.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.cisa.gov/secure-our-world

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
