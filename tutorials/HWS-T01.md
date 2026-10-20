# HWS-T01: Windows Device Manager: Inspect a Device Without Touching Drivers

**Module ID:** HWS-T01  
**Track / level:** Computer Hardware and Technical Support · Guided Windows software lab  
**Prerequisites:** [HWS02](HWS02.md), [HWS04](HWS04.md)  
**Practical achievement:** Follow an approved safe workflow in Windows Device Manager (read-only observation), capture accurate troubleshooting evidence or mark tool NOT RUN.  
**Time:** 3–5 hours including guided investigation and assessment  
**Named tool:** Windows Device Manager (read-only observation)  
**Account/device:** Windows owned or explicitly authorized by owner; alternate paper ticket/log provided in this lesson.  
**Content status:** Authored Markdown, live test/actual Windows version and novice pilot NOT RUN.  
**Principle:** Read, verify, document, change only with permission.

## 1. Everyday support request

A fictional workstation help ticket says 'Wi-Fi is missing'. The learner must identify a network-adapter category and record an observed Device Status, not uninstall or update drivers.

**Correct finished example:** Example decision (not an actual inspection): if adapter appears under Network adapters and status reads 'working properly', this alone does not prove internet access. If unknown, ticket states UNKNOWN.

Help-desk work can make a computer worse surprisingly quickly when somebody clicks a random 'Fix' button. The goal of the training is to observe, test the smallest reversible hypothesis, protect other users and accurately hand the issue over.

## 2. What you can demonstrate by the end

1. Describe the tool's location and what it can inspect.
2. Name the symptoms, user authorization, scope and priority.
3. Follow the safe guided steps without modifying unrelated devices or files.
4. Produce a timeline, file comparison, state table or closed-loop service ticket as appropriate.
5. Complete a separate case with different information.
6. Explain the limit of evidence and the escalation point.

**Prerequisite refresh:** [HWS02](HWS02.md), [HWS04](HWS04.md).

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

Use **Windows Device Manager (read-only observation)** on a machine with explicit owner permission or only the paper mock data in this lesson. Write a test note `PRACTICE ONLY`; never record actual identifying hardware IDs, Wi-Fi passwords, accounts or somebody else's log contents. Before using any menu, tell the learner how to close the tool without changing anything.

**Specific restriction:** Do not uninstall, disable or 'update all' drivers or run unsigned downloads in a training lab. Hardware diagnostics on employer devices require permission.

## 6. Guided demonstration and independent checkpoints

### Step 1

Confirm owner permission to inspect PC. Do not make system changes or claim a listed device is defective without evidence.

**What to check now:** State the fictional symptom and authorized scope.

### Step 2

Write synthetic ticket HW-001: 'Student reports Wi-Fi unavailable after restart' and define safe objective: observe, document, escalate.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 3

Open Windows search and type Device Manager; compare installed Windows 10/11 names rather than assuming same menu.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 4

Identify Network adapters category, expand only; record if it exists or is empty, and avoid opening unrelated sensitive devices.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 5

Open Properties of an appropriate device and inspect General tab Device status. Only if actually observed, note reported status/code.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 6

Inspect Driver tab for provider, date, version only if permission permits; do not treat an older date as proof of fault.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 7

Look for yellow warning icon and distinguish an actual warning from a hypothetical diagram; take sanitized notes not raw device identifiers.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 8

Inspect Properties→Events if available, recording only event type/time relevant to training; private hardware IDs must not be published.

**What to check now:** Pause to predict what an ordinary, fault and unknown state would mean.

### Step 9

Use a decision tree: device listed healthy→check user network settings later; warning status→refer to responsible technician; device absent→check hardware/OEM documentation.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 10

Close without changing device state, disabling adapters, uninstalling drivers or scanning 'fixers'; record actual action as OBSERVED/NOT RUN.

**What to check now:** Write a short evidence note for this stage, including any uncertainty.

### Step 11

Submit ticket update with symptom, Device Manager category, Device Status, evidence, uncertainty and safe recommended next diagnostic.

**What to check now:** Explain whether this was truly observed or only traced on paper.

## 7. Guided worked result and peer check

Example decision (not an actual inspection): if adapter appears under Network adapters and status reads 'working properly', this alone does not prove internet access. If unknown, ticket states UNKNOWN.

Ask a peer to review the case without your explanation. Can they identify the original symptom, facts actually seen, steps actually performed, reversible actions and next responsible owner? Fix missing information before treating the report as complete.

| Record | Sample or actual evidence | Status |
| --- | --- | --- |
| Ticket scope | Named fake HW case | MOCK |
| Device owner approval | Verified if actually granted | VERIFIED / NOT RUN |
| Windows tool execution | Real observed UI only | PASS / FAIL / NOT RUN |
| Root cause | Must have corroborating proof | CONFIRMED / HYPOTHESIS |
| Recovery/closeout | Verified state plus consent | COMPLETED / OPEN |

## 8. Try a different case independently

**Scenario:** For a fictional missing audio device, create observation checklist covering Sound devices, Device Status, driver version and safe next step without disabling hardware.

**Expected reasoning/answer:** Observe Sound/video controllers and Properties, record actual state only if seen, avoid driver reinstall and escalate issues needing elevated privileges.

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

**Safety:** Do not uninstall, disable or 'update all' drivers or run unsigned downloads in a training lab. Hardware diagnostics on employer devices require permission.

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

**Reference:** https://learn.microsoft.com/en-us/windows-hardware/drivers/install/using-device-manager  
**Course:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review boundary:** Authored training material; no live device/driver changes, customer jobs, system updates, log deletion or independent learner test was performed by the writer.
