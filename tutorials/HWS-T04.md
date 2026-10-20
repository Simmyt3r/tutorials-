# HWS-T04: Windows File History or Manual Backup: Verify a Real Restore from Practice Files

**Module ID:** HWS-T04  
**Track / level:** Computer Hardware and Technical Support · Guided Windows software lab  
**Prerequisites:** [HWS06](HWS06.md), [HWS-T02](HWS-T02.md)  
**Practical achievement:** Follow an approved safe workflow in Windows File Explorer and approved local/removable backup location, capture accurate troubleshooting evidence or mark tool NOT RUN.  
**Time:** 3–5 hours including guided investigation and assessment  
**Named tool:** Windows File Explorer and approved local/removable backup location  
**Account/device:** Windows owned or explicitly authorized by owner; alternate paper ticket/log provided in this lesson.  
**Content status:** Authored Markdown, live test/actual Windows version and novice pilot NOT RUN.  
**Principle:** Read, verify, document, change only with permission.

## 1. Everyday support request

Practice folder has notes.txt containing 'v1' and tasks.csv with 2 fictional rows. A backup should restore both files without overwriting current work.

**Correct finished example:** Original backed-up notes=v1; live modified notes=v2; restored notes in separate RestoreTest folder must say v1 and tasks.csv still has 2 sample records.

Help-desk work can make a computer worse surprisingly quickly when somebody clicks a random 'Fix' button. The goal of the training is to observe, test the smallest reversible hypothesis, protect other users and accurately hand the issue over.

## 2. What you can demonstrate by the end

1. Describe the tool's location and what it can inspect.
2. Name the symptoms, user authorization, scope and priority.
3. Follow the safe guided steps without modifying unrelated devices or files.
4. Produce a timeline, file comparison, state table or closed-loop service ticket as appropriate.
5. Complete a separate case with different information.
6. Explain the limit of evidence and the escalation point.

**Prerequisite refresh:** [HWS06](HWS06.md), [HWS-T02](HWS-T02.md).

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

Use **Windows File Explorer and approved local/removable backup location** on a machine with explicit owner permission or only the paper mock data in this lesson. Write a test note `PRACTICE ONLY`; never record actual identifying hardware IDs, Wi-Fi passwords, accounts or somebody else's log contents. Before using any menu, tell the learner how to close the tool without changing anything.

**Specific restriction:** A backup is not verified until tested restore succeeds. Never overwrite real work in place or place private files on unapproved unencrypted storage.

## 6. Guided demonstration and independent checkpoints

### Step 1

Create two harmless practice files in desktop or documents folder, and write original text/row counts on paper.

**What to check now:** State the fictional symptom and authorized scope.

### Step 2

Select a separate approved backup destination; make sure it is a different folder or preferably different physical device, not merely same-file rename.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 3

Explain copy, sync, backup, restore and why one unverified file copy is not a complete disaster-recovery strategy.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 4

If using File History, verify whether this specific Windows build/device enables it and which folders are included; otherwise use documented manual backup.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 5

Copy practice folder to backup destination named PracticeBackup_v1 without containing personal notes, credentials or private university records.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 6

Compare filename, file size and contents of backup files to originals. Optional SHA-256 hash on copies can be used if actually available.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 7

Modify source notes.txt to 'v2' after backup. Observe that backup remains 'v1' if it is a versioned snapshot.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 8

Create a separate empty RestoreTest folder; restore the two backup files there, never overwriting live source.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 9

Open restored notes.txt and tasks.csv: expect v1 note and two fake rows; mark restore PASS only if observed.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 10

Simulate missing-file incident with a paper scenario and describe whether owner permission and restore-point history are sufficient.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 11

Log backup location, timestamp, version, two-file validation, recoverable gap and where sensitive backup encryption would be required.

**What to check now:** Explain whether this was truly observed or only traced on paper.

## 7. Guided worked result and peer check

Original backed-up notes=v1; live modified notes=v2; restored notes in separate RestoreTest folder must say v1 and tasks.csv still has 2 sample records.

Ask a peer to review the case without your explanation. Can they identify the original symptom, facts actually seen, steps actually performed, reversible actions and next responsible owner? Fix missing information before treating the report as complete.

| Record | Sample or actual evidence | Status |
| --- | --- | --- |
| Ticket scope | Named fake HW case | MOCK |
| Device owner approval | Verified if actually granted | VERIFIED / NOT RUN |
| Windows tool execution | Real observed UI only | PASS / FAIL / NOT RUN |
| Root cause | Must have corroborating proof | CONFIRMED / HYPOTHESIS |
| Recovery/closeout | Verified state plus consent | COMPLETED / OPEN |

## 8. Try a different case independently

**Scenario:** Create three fictional files A.txt, B.csv, C.md; back up before editing B. Restore to fresh path and show what should match the original inventory.

**Expected reasoning/answer:** All 3 restored originals should match snapshot, including B's previous content, without deleting current source; record actual/NOT RUN evidence.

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

**Safety:** A backup is not verified until tested restore succeeds. Never overwrite real work in place or place private files on unapproved unencrypted storage.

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

**Reference:** https://support.microsoft.com/en-us/windows/backup-and-restore-with-file-history-7bf065bf-f1ea-0a78-c1cf-7dcf51cc8a70  
**Course:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review boundary:** Authored training material; no live device/driver changes, customer jobs, system updates, log deletion or independent learner test was performed by the writer.
