# HWS-T02: Windows Update: Evaluate a Safe Patch and Recovery Plan

**Module ID:** HWS-T02  
**Track / level:** Computer Hardware and Technical Support · Guided Windows software lab  
**Prerequisites:** [HWS03](HWS03.md), [HWS-T01](HWS-T01.md)  
**Practical achievement:** Follow an approved safe workflow in Windows Settings → Windows Update; System Protection where available, capture accurate troubleshooting evidence or mark tool NOT RUN.  
**Time:** 3–5 hours including guided investigation and assessment  
**Named tool:** Windows Settings → Windows Update; System Protection where available  
**Account/device:** Windows owned or explicitly authorized by owner; alternate paper ticket/log provided in this lesson.  
**Content status:** Authored Markdown, live test/actual Windows version and novice pilot NOT RUN.  
**Principle:** Read, verify, document, change only with permission.

## 1. Everyday support request

A fictional lab PC has a pending routine update. The learner must write a backup, power, storage and rollback checklist before installing anything.

**Correct finished example:** Valid update decision tree has verified backup and power+space before owner approval; action marked PENDING until approved. No 'installed successfully' claim without observed evidence.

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

Use **Windows Settings → Windows Update; System Protection where available** on a machine with explicit owner permission or only the paper mock data in this lesson. Write a test note `PRACTICE ONLY`; never record actual identifying hardware IDs, Wi-Fi passwords, accounts or somebody else's log contents. Before using any menu, tell the learner how to close the tool without changing anything.

**Specific restriction:** Never force reboot, disable security updates, remove patches or edit registry for someone else's computer based on a classroom worksheet.

## 6. Guided demonstration and independent checkpoints

### Step 1

Prepare hypothetical update request HW-002. Define what success means: data intact, desktop launches, networking works and update state is documented.

**What to check now:** State the fictional symptom and authorized scope.

### Step 2

Obtain owner/admin authorization, check installed Windows edition, support status and current update policy; do not override organizational management.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 3

Open Settings and locate Windows Update; only inspect update status and pending actions.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 4

Record update identifiers, download size or restart notice only if the UI actually displays them.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 5

Check battery/power, available storage, internet cost and planned downtime. Explain why an interrupted update may create support work.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 6

Ensure a verified backup of practice files exists; discuss restore-point limitations and that restore points are not substitutes for backups.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 7

Write separate pre-update and post-update checklists using a fake document named PracticeNote.txt.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 8

Do not press Install/Restart or modify policy without explicit signed-off owner approval. Paper simulation is sufficient for the lesson.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 9

If updates are approved by instructor in an isolated noncritical PC, apply only a supported official update and document actual outcome; never force-restart another user.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 10

Compare practice-file readability and device status afterward; if failure, stop and follow system's supported recovery path rather than random registry tweaks.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 11

Complete a change record with title, identifier, timing, reviewer, actual version before/after or NOT RUN, and recovery owner.

**What to check now:** Explain whether this was truly observed or only traced on paper.

## 7. Guided worked result and peer check

Valid update decision tree has verified backup and power+space before owner approval; action marked PENDING until approved. No 'installed successfully' claim without observed evidence.

Ask a peer to review the case without your explanation. Can they identify the original symptom, facts actually seen, steps actually performed, reversible actions and next responsible owner? Fix missing information before treating the report as complete.

| Record | Sample or actual evidence | Status |
| --- | --- | --- |
| Ticket scope | Named fake HW case | MOCK |
| Device owner approval | Verified if actually granted | VERIFIED / NOT RUN |
| Windows tool execution | Real observed UI only | PASS / FAIL / NOT RUN |
| Root cause | Must have corroborating proof | CONFIRMED / HYPOTHESIS |
| Recovery/closeout | Verified state plus consent | COMPLETED / OPEN |

## 8. Try a different case independently

**Scenario:** Write change checklist for imaginary Windows laptop on battery 10% and insufficient disk space. Decide whether to restart for an optional update and list safer prerequisites.

**Expected reasoning/answer:** Defer update/restart, connect reliable power, clear space only via approved action, make verified backup, schedule approval. Do not bypass support policy.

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

**Safety:** Never force reboot, disable security updates, remove patches or edit registry for someone else's computer based on a classroom worksheet.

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

**Reference:** https://support.microsoft.com/en-us/windows/windows-update-faq-8a903416-6f45-4e20-a054-36f3e1e4e2be  
**Course:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review boundary:** Authored training material; no live device/driver changes, customer jobs, system updates, log deletion or independent learner test was performed by the writer.
