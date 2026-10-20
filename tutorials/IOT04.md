# IOT04: Sensor Readings, Calibration, Noise and Reliability

**Module ID:** IOT04  
**Track / level:** Hardware, Sensors and Automation · Level 4 core  
**Prerequisites:** [IOT03](IOT03.md), [F04](F04.md)  
**Practical outcome:** Calculate simple measurement error and explain why noisy or missing readings cannot support confident decisions.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Calculator, spreadsheet or printed readings table  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

An everyday farm, school or workshop can benefit from knowing what a sensor signal means. However, a sensible classroom simulation is not the same as a safe physical control system.

**Show the finished result first:** Errors +1,+1,+1 °C; offset correction -1 °C yields 20,25,30 on the three fictional training pairs only.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [IOT03](IOT03.md), [F04](F04.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["State unit/reference"]
  B["List synthetic raw readings"]
  C["Measure bias"]
  D["Apply documented correction"]
  E["Check missing/outlier data"]
  F["Report uncertainty"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. State unit/reference; 2. List synthetic raw readings; 3. Measure bias; 4. Apply documented correction; 5. Check missing/outlier data; 6. Report uncertainty. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Calibration | Compare with reference and adjust | Thermometer against reference |
| Bias | Consistent direction of error | Reads 1° too high |
| Noise | Unpredictable variation | Several readings fluctuate |
| Accuracy | Closeness to reference | 25.0 observed when reference 25.0 |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Calculator, spreadsheet or printed readings table**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** These readings are synthetic and not calibrated instruments. Never use toy accuracy calculations for safety-critical measurement.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Errors +1,+1,+1 °C; offset correction -1 °C yields 20,25,30 on the three fictional training pairs only.

1. Invent reference temperatures 20,25,30 °C and sensor readings 21,26,31 °C. Clearly label illustrative pairs.

2. Compute errors observed minus reference: +1,+1,+1 °C and mean error +1 °C.

3. Suggest a toy correction reading-1 °C; verify corrected values 20,25,30 match *these three* references.

4. Explain why perfect fit to three invented values is not proof of accuracy at all temperatures or in an installed environment.

5. Review a separate noisy set 24,25,27,24,25 and calculate its range 27-24=3 °C.

6. Define sampling interval, timestamps, unit and position. Never average incompatible units such as °C and °F.

7. Introduce one missing reading and one impossible negative time; classify as missing/invalid, not zero measurement.

8. Plan an alert requiring repeated consistent readings or human confirmation, not one possibly noisy spike.

9. Write data dictionary raw_value, corrected_value, reference, unit, method, quality_flag.

10. Create an uncertainty paragraph noting reference-device trust, drift, sample size and conditions.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Reference values 10,20,30 and fictional sensor 12,22,32. Compute offset, corrected values, and one limitation of extending correction beyond measured range.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

Offset is +2 for all pairs; subtract 2 to get 10,20,30; calibration outside test range remains uncertain.

**Guided-work check:** Errors +1,+1,+1 °C; offset correction -1 °C yields 20,25,30 on the three fictional training pairs only.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** These readings are synthetic and not calibrated instruments. Never use toy accuracy calculations for safety-critical measurement.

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
**Reference for deeper, currently verified training:** https://www.nist.gov/calibrations

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
