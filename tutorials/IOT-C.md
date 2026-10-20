# IOT-C: Capstone: A Safe Simulated Greenhouse Sensor Alert

**Module ID:** IOT-C  
**Track / level:** Hardware, Sensors and Automation · Level 4 capstone  
**Prerequisites:** [IOT01](IOT01.md), [IOT02](IOT02.md), [IOT03](IOT03.md), [IOT04](IOT04.md), [IOT05](IOT05.md)  
**Practical outcome:** Deliver a completely simulated low-voltage greenhouse alert proposal with rule, sensor quality checks and transparent test evidence.  
**Time:** 3–5 hours teaching + guided + independent practice, plus capstone project time.  
**Primary tool:** Paper, Python standard library or free offline spreadsheet  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

An everyday farm, school or workshop can benefit from knowing what a sensor signal means. However, a sensible classroom simulation is not the same as a safe physical control system.

**Show the finished result first:** Given start OFF and synthetic [28,30,29,27,31], indicator states are OFF,ON,ON,OFF,ON; missing data must be visibly ERROR.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [IOT01](IOT01.md), [IOT02](IOT02.md), [IOT03](IOT03.md), [IOT04](IOT04.md), [IOT05](IOT05.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Specify scope and safety"]
  B["Draw device block architecture"]
  C["Simulate temperature dataset"]
  D["Apply threshold/state logic"]
  E["Check failure and uncertainty"]
  F["Assess and document"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Specify scope and safety; 2. Draw device block architecture; 3. Simulate temperature dataset; 4. Apply threshold/state logic; 5. Check failure and uncertainty; 6. Assess and document. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Requirement | Observable rule | Warning at threshold |
| Simulation | Modelled values without actual device | Invented readings |
| Acceptance test | Pass/fail scenario | Alert at 30 |
| Fail-safe analysis | Explicit handling of failed input | ERROR not false normal |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Paper, Python standard library or free offline spreadsheet**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** Do not present classroom simulations as qualified electrical, agricultural or safety systems. No unapproved physical assembly.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Given start OFF and synthetic [28,30,29,27,31], indicator states are OFF,ON,ON,OFF,ON; missing data must be visibly ERROR.

1. Define a hypothetical greenhouse owner wanting an advisory temperature indicator; exclude automated heating, irrigation and safety-critical hardware.

2. Write scope with no mains work, no actual board installation and no verified agricultural performance.

3. Draw sensor→data validation→threshold/hysteresis→warning display→user review, plus a missing-data error path.

4. Use entirely invented sensor readings 28,30,29,27,31 °C, with starting state OFF and rule ON ≥30, OFF ≤27.

5. Trace expected states OFF,ON,ON,OFF,ON using the two-threshold logic.

6. Prepare hypothetical calibration check with reference 20,25 and measured 21,26; report consistent +1 bias only for these invented pairs.

7. Create six tests: normal below threshold, ON boundary, hold-state, OFF boundary, missing value, invalid unit.

8. Describe test input and expected output before evaluating; do not mark simulator PASS unless actually executed.

9. Write 1-page risk register for lost power, bad sensor, disconnected data, misleading notification, inaccessible display and device sharing.

10. Add independent changed-data scenario and source file or paper worksheet, diagrams, data dictionary, worked table, lessons learned and 30-point self-rubric.

11. Explain how a real-life version would need qualified safe electrical design, field calibration, user testing and independent safeguards before deployment.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Redesign with ON ≥32, OFF ≤29, readings 30,32,31,29,33, plus an invalid None; show states and error action.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

OFF,ON,ON,OFF,ON then ERROR. The missing reading is not a valid temperature; preserve the previous valid state separately.

**Guided-work check:** Given start OFF and synthetic [28,30,29,27,31], indicator states are OFF,ON,ON,OFF,ON; missing data must be visibly ERROR.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** Do not present classroom simulations as qualified electrical, agricultural or safety systems. No unapproved physical assembly.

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
