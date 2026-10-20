# IOT02: Inputs, Outputs, Switch Logic and Device Block Diagrams

**Module ID:** IOT02  
**Track / level:** Hardware, Sensors and Automation · Level 4 core  
**Prerequisites:** [IOT01](IOT01.md), [F02](F02.md)  
**Practical outcome:** Draw a sensor-to-decision-to-alarm block diagram and predict output from a truth table.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Paper state table or digital logic simulator  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

An everyday farm, school or workshop can benefit from knowing what a sensor signal means. However, a sensible classroom simulation is not the same as a safe physical control system.

**Show the finished result first:** Truth table AND gives only one ON output, for D=1 and E=1. Signals are fictional logic values.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [IOT01](IOT01.md), [F02](F02.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["List inputs and outputs"]
  B["Specify rule in words"]
  C["Draw block diagram"]
  D["Build truth table"]
  E["Check edge cases"]
  F["Compare physical limitations"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. List inputs and outputs; 2. Specify rule in words; 3. Draw block diagram; 4. Build truth table; 5. Check edge cases; 6. Compare physical limitations. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Input | A measured or pressed signal | Button state |
| Output | Observable system action | Indicator ON |
| AND | Both conditions must be true | door AND enable |
| OR | Either condition is enough | button A OR button B |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Paper state table or digital logic simulator**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** This is logic, not a life-safety circuit. Do not rely on toy alarm design for smoke, fire or medical detection.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Truth table AND gives only one ON output, for D=1 and E=1. Signals are fictional logic values.

1. Define an imaginary cabinet warning system with input D (door open) and E (alarm enabled); each is 0 or 1.

2. Write rule A = D AND E, where A controls a *simulated* warning indicator.

3. Draw labelled blocks Door sensor → Logic gate, Enable toggle → Logic gate, Logic gate → Alarm icon.

4. Build truth table rows (D,E) 00, 01, 10, 11 and compute A for each.

5. Predict 00→0, 01→0, 10→0, 11→1; explain why open door without enable does not warn.

6. Compare OR: for inputs 01,10,11 output would be 1; do not silently substitute the two behaviours.

7. Add failure scenarios: disconnected sensor might report 0 falsely; '0' means signal low, not guaranteed physical safety.

8. Define startup behaviour, input bounce and the need for human alert in real deployments.

9. Using paper arrows, identify where authentication, power and status visibility might enter a wider device architecture.

10. Repeat with two different light switches and ask peer to trace both rule choices.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Design virtual fan request F = HOT OR MANUAL, with HOT and MANUAL Boolean. Produce all four rows and describe sensor-offline behaviour.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

F outputs 0,1,1,1 for rows 00,01,10,11. Missing sensor is not necessarily false; flag an unknown/error state.

**Guided-work check:** Truth table AND gives only one ON output, for D=1 and E=1. Signals are fictional logic values.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** This is logic, not a life-safety circuit. Do not rely on toy alarm design for smoke, fire or medical detection.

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
**Reference for deeper, currently verified training:** https://www.arduino.cc/education/

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
