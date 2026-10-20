# HWS04: Troubleshoot Printers, Scanners and Everyday Peripherals

**Module ID:** HWS04  
**Path:** Computer Hardware and Technical Support · Specialist level   
**Prerequisites:** [HWS03](HWS03.md)  
**Outcome:** Safely inspect a fictional device support problem, explain its possible causes and demonstrate a reproducible outcome.  
**Learning time:** 4–6 hours  
**Tools:** Paper printer and connection simulator or approved office printer.  
**Access and cost:** Low-cost paper/photo simulation accepted where equipment is unavailable. No paid service, dangerous electrical work or customer records required.  
**Lesson status:** Authored text only. Vendor procedures, real repairs and novice outcomes NOT independently verified.

## 1. Start from an everyday service problem

A 'printer offline' message requires queue, selected device, cable/network and driver checks before declaring hardware defective; no actual printing is claimed.

An office worker needs their tool to work safely. Help desks should diagnose before selling replacements. Start with the result the user needs, then check the simplest safe possibilities before proposing expensive work.

**After this lesson you can:** explain the difference between a symptom and a cause, draw a logical check sequence, respect device ownership, document an observed or simulated check, and repeat the process on a different scenario.

## 2. The words you will need

| Word | Plain-English meaning | Example |
| --- | --- | --- |
| Symptom | What appears to go wrong | Printer says offline |
| Cause | What actually makes it happen | Wrong selected printer |
| Peripheral | Added input/output device | Keyboard, monitor, scanner |
| Driver | Software connecting OS and device | Printer driver |
| Backup | Protected second copy | Dummy file on other medium |
| Restore test | Proof a copy can be recovered | Reopen the dummy report |
| Service ticket | Traceable problem and support record | HWS-TRAIN-001 |
| Escalation | Refer to qualified authorized personnel | Swollen battery |

**Prerequisite recovery:** [HWS03](HWS03.md). If uncertain about device settings, navigation or networking, review the relevant foundational lesson before going further.

## 3. Labelled process diagram

~~~mermaid
flowchart LR
  A["Receive authorized request"]
  B["Check safe handling and context"]
  C["Observe synthetic symptom"]
  D["Choose lowest-risk test"]
  E["Compare expected to observed"]
  F["Document evidence and handover"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Accessible text equivalent:** 1. Receive authorized request; 2. Check safe handling and context; 3. Observe synthetic symptom; 4. Choose lowest-risk test; 5. Compare expected to observed; 6. Document evidence and handover. Never infer a hardware fault from one screen message; verify each reversible test and leave dangerous components untouched.

## 4. Safety before tools

Get permission from the owner. Use an unpowered external inspection, instructional photographs, manufacturer documentation or a totally fictional ticket when you do not have equipment. Do not open power supplies, charged capacitors, damaged battery packs or printer high-voltage/hot sections. Never work with mains electricity as a class exercise. Do not disable security software, delete someone else's files, circumvent firmware protections, or claim an operational repair was completed when only a worksheet was written.

Create `practice-hws04` and log current equipment/OS details only if permitted and actually seen.

## 5. Guided practical: one step and one check at a time

**Example scenario:** A 'printer offline' message requires queue, selected device, cable/network and driver checks before declaring hardware defective; no actual printing is claimed.

1. Start with synthetic incident: printer ready but test page not delivered.

2. Verify queue status and correct printer selection without changing shared policies.

3. Check power, paper and externally visible cable connections safely.

4. Confirm device network path only if approved.

5. Identify driver and print-service as possible causes, not certain fault.

6. Distinguish paper jam warning, low toner and offline state.

7. Follow manufacturer's safe accessible jam-clearing instruction only with permission.

8. Avoid opening hot fuser or bypassing safety interlocks.

9. Use fictional test page and record print result or NOT RUN.

10. Compare scanner preview and final PDF readability.

11. Write concise ticket describing next action and authorized handover. **Checkpoint:** Classify evidence as PASS, FAIL, NOT RUN or SIMULATED.

## 6. Check the example: what should be true?

A 'printer offline' message requires queue, selected device, cable/network and driver checks before declaring hardware defective; no actual printing is claimed.

Evidence table:

| Stage | What should be checked | Status |
| --- | --- | --- |
| Authorization | Device owner's permission / practice-only scenario | PASS / NOT RUN |
| Safe inspection | No hot, electrical or privacy-risk handling | PASS / FAIL / NOT RUN |
| Diagnostic branch | Symptom linked to one reversible check | PASS / FAIL / SIMULATED |
| Outcome | Expected state observed or unverified clearly marked | PASS / FAIL / NOT RUN |
| Handover | Owner and recovery steps documented | PASS / FAIL / SIMULATED |

A diagnostic hypothesis is not a proven cause. An exported screenshot is not evidence that a printer printed. A file copied but never restored is not a verified backup.

## 7. Independent assessment

Diagnose imaginary scanner that saves blank image and keyboard with stuck key using a safe decision table.

Hand in a labelled diagram, basic device or fault inventory, symptom table, diagnostic steps, predicted output, two failure/stop cases, customer handover note and genuine or simulation-labelled evidence. Include the equipment/platform version only when observed.

**Model-answer expectations:** Explain a reasonable sequence of authorized, reversible checks, separate uncertainty from verified fault, apply correct arithmetic if used and document recovery/stop-work decisions. No learner should receive practical repair certification based on a paper-only exercise.

## 8. Troubleshooting and recovery

- **Evidence is missing:** Use NOT RUN or UNKNOWN, not invented PASS.
- **A fault continues after simple checks:** Escalate with the preserved ticket and notes. Do not improvise unsafe repair.
- **Driver or application mismatch:** Consult the supported official source for the actual OS and manufacturer; avoid download sites offering unverified drivers.
- **Sensitive customer files appear:** Stop and limit exposure; never copy contents into a classroom report.
- **Heat, smoke, liquid, bulging battery or exposed electrical parts:** Stop, isolate from use safely where possible and refer to qualified personnel.

## 9. Short knowledge check and answers

1. **Is the first symptom necessarily the cause?** No, several faults share similar symptoms.
2. **Why start with simple reversible steps?** To minimize cost and risk.
3. **Can a copied backup be called restored successfully?** Not until a recoverability check was actually performed.
4. **When should a learner stop?** At unsafe components, unauthorized tasks or unknown data risks.
5. **Can a fictional checklist justify real customer repairs?** No, real work needs authorization and qualified review.

## 10. Marking rubric

| Performance measure | Points |
| --- | ---: |
| Describes device and problem accurately | 5 |
| Follows safe scope and explains diagram | 5 |
| Writes logical diagnostic steps | 5 |
| Handles independent different-data case | 5 |
| Names risky situations and recoveries | 5 |
| Provides evidence and clear handover | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30 with no unsafe conduct. Keep theoretical mastery separate from supervised hands-on competence.

## 11. Offline and accessibility choices

Use labelled large-print pictures, unplugged exterior replicas, keyboard-accessible document templates, step cards and diagrams with full text equivalents. Phone-only learners can complete decisions and arithmetic on paper. Actual device operation must be assessed separately using approved safe equipment. Provide extra time and a repeat demonstration without penalizing disability or limited prior access.

## 12. Next and reference

**Next lesson:** [HWS05](HWS05.md).  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).  
**Relevant public guidance:** https://support.microsoft.com/windows.

**Validation note:** The written tutorial is authored; no named device, dangerous component, real customer information, or technician qualification was independently tested or certified.
