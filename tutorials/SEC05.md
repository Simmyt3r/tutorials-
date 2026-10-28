# SEC05: Incident Reporting, Recovery, Authorization and Ethics

**Module ID:** SEC05  
**Track / level:** Cybersecurity Fundamentals · Level 4  
**Prerequisites:** [SEC04](SEC04.md), [SEC01](SEC01.md)  
**Practical outcome:** Prepare a defensible incident ticket and non-destructive recovery checklist from an invented event.  
**Estimated time:** 5–7 hours  
**Primary tool:** Paper incident form and fictional timeline  
**Cost / account / platform:** Free, offline; no incident-response changes on real assets without assignment  
**Content status:** Written lesson with scoped local exercise checks; independent learner and deployed-system validation pending.  
**Last software test:** 28 October 2026, selected offline Python fixtures; see scoped verification record. No real-system or independent learner test claimed.  

## 1. Start with a familiar problem

The first job during a possible incident is not to improvise a 'hack back'. Preserve trustworthy observations, protect people and escalate through authorized channels.

**See the end product first:** Prepare a defensible incident ticket and non-destructive recovery checklist from an invented event. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SEC04](SEC04.md), [SEC01](SEC01.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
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



### Supplied incident packet and checking guide

Case IR-LAB-01 is entirely fictional. Source A (UTC event log): 09:00 five failed sign-ins to demo-17; 09:10 an authenticated session for demo-17 requested export EX01; 09:11 export job marked complete with 12 synthetic records. Source B (instructor note, UTC): noticed alert at 09:20, did not authorize an export personally. Source C (change calendar): routine training exports may occur, but no matching approval is yet located. Preserve each source separately with who supplied it and when; absence from this partial calendar is not proof that approval never existed.

| Ticket field | Model entry |
| --- | --- |
| Detection / first known event | 09:20 / 09:00 UTC, fictional date 28 October 2026 |
| Affected asset / scope | PORTAL-DEMO, demo-17 session and EX01; wider scope unknown |
| Facts | failed-login events, authenticated export request, completion record |
| Hypotheses | account misuse, legitimate scheduled work, or mistaken/incomplete approval record |
| Initial priority | prompt restricted review due to possible export; severity provisional |
| Owner / escalation | fictional incident lead; account admin and data owner assist |
| Next evidence | verify approval, session lifecycle and job audit; avoid exporting additional records |
| Containment decision | authorized responder considers revoking the implicated dummy session while assessing impact |
| Communication | investigation open; unauthorized disclosure not yet confirmed |

Delay from first event to detection is 20 minutes; export request to detection is 10 minutes. Neither is recovery duration. A successful job record does not alone establish who received the data or whether disclosure was unauthorized. Do not assert an attacker's identity, confirmed theft or “all clear.” Classroom reports use synthetic labels; a real incident's restricted originals may require identifiers that should not be copied into a public report.

Recovery acceptance plan: confirm the access issue is corrected, revoke/rotate affected authorized sessions or credentials when warranted, restore only if data recovery is needed and approved, verify expected records and normal access boundaries, observe for recurrence, then obtain the incident owner's closure decision. Restoring an older backup does not undo an exported copy and may discard newer legitimate records.

For an executable isolated file-recovery exercise, save this as `recover_file.py`, run `python recover_file.py`, and retain its console output. It uses temporary synthetic files only; it is not forensic acquisition or organizational incident evidence handling.

```python
import hashlib
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory(prefix='sec05-') as folder:
    root = Path(folder)
    original = b'PRACTICE ONLY\nN01: A note\n'
    live = root / 'live.txt'
    backup = root / 'backup.txt'
    restored = root / 'restored.txt'
    live.write_bytes(original)
    backup.write_bytes(live.read_bytes())
    expected_hash = hashlib.sha256(backup.read_bytes()).hexdigest()
    live.write_bytes(b'PRACTICE ONLY\nchanged for drill\n')
    assert live.read_bytes() != original
    restored.write_bytes(backup.read_bytes())
    assert restored.read_bytes() == original
    assert hashlib.sha256(restored.read_bytes()).hexdigest() == expected_hash
    assert live.read_bytes() != original  # changed source remains available
    print('verified restored content:', restored.read_text().strip())
    print('restored SHA-256:', expected_hash)
    print('changed live file preserved; temporary files removed on exit')
```

Use ordinary Python execution, without `-O` (assertions are teaching checks). Expected: exact original content is recovered to a different path; the changed file is preserved until temporary cleanup. Alter the backup bytes before restoration and confirm the original-content assertion fails. Matching hashes identify equal bytes relative to the recorded digest, not trustworthy origin. Same-machine temporary copying does not prove durable backups, evidence custody, malware eradication or service recovery. Record that scope explicitly.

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

1. **Fact versus hypothesis?** A sourced observation versus a possible explanation needing evidence.
2. **Why preserve originals?** Later authorized review needs provenance and unchanged relevant records.
3. **Does a hash prove trustworthy origin?** No; it identifies bytes relative to a recorded reference.
4. **Does restoring a backup undo disclosure?** No; an exported copy can remain outside the service.
5. **Who decides real containment/closure?** Assigned authorized responders under the organization's procedures.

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



**Scoped verification (28 October 2026):** Executed the eight SEC04 unit tests, a deliberately failing expected result and the reverse-owner variation; executed SEC05 exact-content/hash file recovery and a changed-backup failure; checked SEC03 event counts and its 40-second/61-second alert-window variants. Checked Python syntax and Markdown fences. These are synthetic local exercises. Network controls, actual patching, login/session/CSRF integration, deployed role enforcement, browser rendering and independent learner use remain unverified.
