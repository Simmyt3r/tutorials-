# HWS-T05: Windows Event Viewer: Create an Evidence Timeline Without Erasing Logs

**Module ID:** HWS-T05  
**Track / level:** Computer Hardware and Technical Support · Guided Windows software lab  
**Prerequisites:** [HWS03](HWS03.md), [HWS-T01](HWS-T01.md)  
**Practical achievement:** Follow an approved safe workflow in Windows Event Viewer (read-only investigation), capture accurate troubleshooting evidence or mark tool NOT RUN.  
**Time:** 3–5 hours including guided investigation and assessment  
**Named tool:** Windows Event Viewer (read-only investigation)  
**Account/device:** Windows owned or explicitly authorized by owner; alternate paper ticket/log provided in this lesson.  
**Content status:** Authored Markdown, live test/actual Windows version and novice pilot NOT RUN.  
**Principle:** Read, verify, document, change only with permission.

## 1. Everyday support request

Fictional help ticket says an application froze at 10:30. Learner must find time-adjacent entries if available and distinguish a log's timestamp from proven root cause.

**Correct finished example:** Fictional entries at 10:28/10:30/10:32 suggest a timeline but cannot establish the 10:30 application error as root cause without reproduction and corroboration.

Help-desk work can make a computer worse surprisingly quickly when somebody clicks a random 'Fix' button. The goal of the training is to observe, test the smallest reversible hypothesis, protect other users and accurately hand the issue over.

## 2. What you can demonstrate by the end

1. Describe the tool's location and what it can inspect.
2. Name the symptoms, user authorization, scope and priority.
3. Follow the safe guided steps without modifying unrelated devices or files.
4. Produce a timeline, file comparison, state table or closed-loop service ticket as appropriate.
5. Complete a separate case with different information.
6. Explain the limit of evidence and the escalation point.

**Prerequisite refresh:** [HWS03](HWS03.md), [HWS-T01](HWS-T01.md).

## 3. Diagram of a safe diagnosis

~~~mermaid
flowchart LR
  A["Observe symptom and check permission"]
  B["Read-only inspection or mock simulation"]
  C["Note status with time and context"]
  D["Cross-check alternative explanation"]
  E["Document decision and safe recovery"]
  A --> B
  B --> C
  C --> D
  D --> E
~~~

**Text alternative:** 1. Observe symptom and check permission; 2. Read-only inspection or mock simulation; 3. Note status with time and context; 4. Cross-check alternative explanation; 5. Document decision and safe recovery. A real decision to reinstall drivers, alter logs or reboot an office PC is *not* authorized by this flow.

## 4. Terms beginners must know

| Term | Plain explanation | Example |
| --- | --- | --- |
| Symptom | What the person reports | Wi-Fi missing |
| Observation | What was actually seen | Device listed in read-only view |
| Hypothesis | Possible explanation, not fact | Driver may be faulty |
| Impact | Who/what is affected | One student practice file |
| Escalation | Hand over to an authorized specialist | Power or system driver issue |
| Evidence | Time, value, state, and where it came from | Ticket with observed error |
| Reversible action | Can undo without harming source | Copy file to new folder |
| Closeout | Confirmed result and record | Requestor accepts verified fix |

## 5. Prepare safely

Use **Windows Event Viewer (read-only investigation)** on a machine with explicit owner permission or only the paper mock data in this lesson. Write a test note `PRACTICE ONLY`; never record actual identifying hardware IDs, Wi-Fi passwords, accounts or somebody else's log contents. Before using any menu, tell the learner how to close the tool without changing anything.

**Specific restriction:** Event logs may contain identifiers and security evidence. Never clear, disable, indiscriminately export or alter system/audit logs.

## 6. Guided demonstration and independent checkpoints

### Step 1

Invent ticket HW-005: 'Practice app freezes at 10:30', with no real student details. State what can and cannot be inferred from logs.

**What to check now:** State the fictional symptom and authorized scope.

### Step 2

Obtain authorized read-only access and open Event Viewer via Windows search; do not run as admin unless owner specifically requires it.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 3

Identify Windows Logs categories such as Application and System and explain distinction without reading private unrelated events.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 4

Inspect Application logs around an actually observed interval if permitted, or use instructor-provided fictional log table.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 5

Record only Event Level, source, event ID, local timestamp and brief sanitized symptom for relevant entries.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 6

Discuss why one error icon near a freeze is correlation, not verified cause; check repeatability and app logs before attributing blame.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 7

Use Filter Current Log only when supported and safe; avoid changing retention settings or clearing records.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 8

Draw an event timeline user symptom→log event→hypothesis→non-destructive test→review outcome.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 9

Create paper example: 10:28 information; 10:30 application error; 10:32 warning. State one plausible but unverified hypothesis.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 10

Save anonymized short findings or approved custom view if allowed, without exporting full event logs with device/user identifiers.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 11

Close Event Viewer and document no changes, no deletion, actual observations and escalation owner.

**What to check now:** Explain whether this was truly observed or only traced on paper.

## 7. Guided worked result and peer check

Fictional entries at 10:28/10:30/10:32 suggest a timeline but cannot establish the 10:30 application error as root cause without reproduction and corroboration.

Ask a peer to review the case without your explanation. Can they identify the original symptom, facts actually seen, steps actually performed, reversible actions and next responsible owner? Fix missing information before treating the report as complete.

| Record | Sample or actual evidence | Status |
| --- | --- | --- |
| Ticket scope | Named fake HW case | MOCK |
| Device owner approval | Verified if actually granted | VERIFIED / NOT RUN |
| Windows tool execution | Real observed UI only | PASS / FAIL / NOT RUN |
| Root cause | Must have corroborating proof | CONFIRMED / HYPOTHESIS |
| Recovery/closeout | Verified state plus consent | COMPLETED / OPEN |

## 8. Try a different case independently

**Scenario:** Given mock events 14:01 information, 14:03 warning, 14:05 application error and complaint at 14:04, write a careful incident note and two follow-up checks.

**Expected reasoning/answer:** Document warning before complaint, error after complaint, uncertainty; review application log and repeat safely; do not erase or attribute cause from timestamps alone.

**Deliver:** Screenshot only if privacy-safe and genuinely taken; otherwise structured paper log. Include version of Windows if observed, step chronology, error/unknown branch, final state and next responsible action.

## 9. Frequent mistakes and safe recovery

| Problem | Likely cause | Correct response |
| --- | --- | --- |
| Cannot find exact Windows menu | OS version or organization policy differs | Search for tool name; consult official version help |
| A yellow warning or red event appears | Could reflect many unrelated conditions | Record details, reproduce and corroborate |
| Need administrator rights | Privileges deliberately restricted | Do not bypass; escalate to authorized technician |
| Work might affect other people | Shared queue/device/system | Stop and seek permission before action |
| Status says success but user's issue persists | Test was incomplete | Keep ticket open; review acceptance |
| Evidence contains identity or secrets | Logging too broadly | Keep minimum authorized technical data and redact |

**Safety:** Event logs may contain identifiers and security evidence. Never clear, disable, indiscriminately export or alter system/audit logs.

## 10. Knowledge questions and solutions

1. **Why not change drivers immediately?** A diagnosis requires evidence and permission; careless changes create new faults.
2. **Does a timestamp prove root cause?** No, timing is a clue requiring reproduction and corroboration.
3. **Is a backup successful because files were copied?** Only when a restore is verified.
4. **Who closes a ticket?** The authorized support process after documented resolution and appropriate requester confirmation.
5. **How are paper-only tasks recorded?** SIMULATED, not as observed Windows work.

## 11. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Problem explanation and terminology | 5 |
| Scope, authorization and safe preparation | 5 |
| Accurate investigation and diagram | 5 |
| Independent changed case | 5 |
| Recovery, evidence limits and escalation | 5 |
| Accessible documentation and handover | 5 |
| **Total** | **30** |

Suggested target 24/30. Hands-on tool proficiency and real hardware support competence require an observed supervised practical.

## 12. Offline, accessible and assessment alternatives

Provide a paper ticket and sample screenshot description for learners without a Windows PC. For assistive technology, navigate using Windows Search, keyboard focus and read-aloud notes as appropriate. Do not assume a screenshot is an accessible explanation. Use large labels, short decision trees and learner repeat-back before giving the independent case.

## 13. Official help and lesson status

**Reference:** https://learn.microsoft.com/en-us/windows/win32/eventlog/event-logging  
**Course:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review boundary:** Authored training material; no live device/driver changes, customer jobs, system updates, log deletion or independent learner test was performed by the writer.
