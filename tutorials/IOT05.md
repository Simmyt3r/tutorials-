# IOT05: Automation Rules, Hysteresis, Documentation and Test Plans

**Module ID:** IOT05  
**Track / level:** Hardware, Sensors and Automation · Level 4 core  
**Prerequisites:** [IOT04](IOT04.md), [IOT02](IOT02.md)  
**Practical outcome:** Model a non-safety-critical fan indicator that avoids rapid switching near a threshold.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Paper state-machine diagram or Python simulation  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

An everyday farm, school or workshop can benefit from knowing what a sensor signal means. However, a sensible classroom simulation is not the same as a safe physical control system.

**Show the finished result first:** Initial OFF through [28,30,29,28,27,30] returns OFF, ON, ON, ON, OFF, ON.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [IOT04](IOT04.md), [IOT02](IOT02.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Choose device state"]
  B["Define ON/OFF thresholds"]
  C["Specify missing-data behaviour"]
  D["Trace readings and state"]
  E["Test boundary and recovery"]
  F["Publish decision table"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Choose device state; 2. Define ON/OFF thresholds; 3. Specify missing-data behaviour; 4. Trace readings and state; 5. Test boundary and recovery; 6. Publish decision table. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| State | Current mode of a system | ON/OFF |
| Hysteresis | Different thresholds for turning on/off | ON at 30, OFF at 27 |
| Debounce | Prevent accidental rapid toggles | Wait for stable input |
| Test oracle | Expected outcome for input | 31°C => ON |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Paper state-machine diagram or Python simulation**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** No actual fans, heaters, motors or safety alarms are operated. Real controls require expert safeguards and hardware testing.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Initial OFF through [28,30,29,28,27,30] returns OFF, ON, ON, ON, OFF, ON.

1. Use entirely simulated cooling *indicator*, not electrical or fire-safety control.

2. Define states OFF and ON. Start OFF; turn ON at temperature ≥30 °C; turn OFF when ON and temperature ≤27 °C.

3. Draw transitions: OFF→ON if ≥30; ON→OFF if ≤27; otherwise retain prior state.

4. Trace invented readings [28,30,29,28,27,30]. Outputs from initial OFF: OFF,ON,ON,ON,OFF,ON.

5. Explain that a single-threshold rule would chatter near 30 if readings alternated 29.9 and 30.1; separate thresholds reduce it.

6. Add missing reading state: flag ERROR and choose explicit safe-for-context human-review action. Do not silently set missing to 0.

7. Create a decision table for OFF at 29, OFF at 30, ON at 28, ON at 27, ON at 31.

8. Sketch test cases for startup at 30, data missing, rapid updates, inconsistent units and power restoration.

9. Explain why a demo control scheme cannot establish suitability for a real appliance, actuator or medical system.

10. Write README with diagram, test states, simulated results, limitations and explicit no-hardware claim.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Choose ON ≥35 and OFF ≤32 for a fictional greenhouse indicator. Start OFF, trace 34,35,33,32,36 and give resulting states.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

OFF,ON,ON,OFF,ON. At 33 after ON, state remains ON; a missing value must not silently trigger OFF.

**Guided-work check:** Initial OFF through [28,30,29,28,27,30] returns OFF, ON, ON, ON, OFF, ON.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** No actual fans, heaters, motors or safety alarms are operated. Real controls require expert safeguards and hardware testing.

## 10. Knowledge-check questions with solutions

1. **What is the task's input?** The explicitly labelled numerical values, states or fictional readings.
2. **What makes the output reproducible?** A clear formula/rule, units, original inputs and an explicit expected result.
3. **Why provide a diagram and text description?** So learners can trace the process with different devices and accessibility needs.
4. **What must happen if a sensor or dataset is missing a value?** Flag it, apply a documented missingness rule and never silently claim normal.
5. **What does a successful paper answer prove?** Conceptual competence on this example; no actual physical/device/software test.

## 11. Assessment rubric: 30 marks

| Criterion | Marks |
| --- | ---: |
| Defines outcome and key terms clearly | 5 |
| Uses correct diagram, units and inputs | 5 |
| Completes guided worked example accurately | 5 |
| Solves changed-data independent task | 5 |
| Handles errors, limitations and safety | 5 |
| Records reproducible evidence and explanation | 5 |
| **Total** | **30** |

**Mastery target:** 24/30. Real equipment and any safety-sensitive field use require separate supervised competence review.

## 12. Offline, accessibility and teaching notes

Use readable print, a calculator, labelled boxes, large text, verbal diagrams and repeated 10–20 minute demonstrations. For learners using an Android-only device, let them work on paper or with a basic calculator rather than requiring desktop installation. The teacher should record confusion during an actual novice pilot, not infer success from a lesson's existence.

## 13. What to study next and reference

**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).  
**Reference for deeper, currently verified training:** https://docs.arduino.cc/

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
