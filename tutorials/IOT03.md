# IOT03: Simulate a Microcontroller Decision with a Simple Program

**Module ID:** IOT03  
**Track / level:** Hardware, Sensors and Automation · Level 4 core  
**Prerequisites:** [IOT02](IOT02.md), [F07](F07.md)  
**Practical outcome:** Write, trace and test a threshold function using a fixed list of invented sensor readings.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Python 3 interpreter or paper tracing; microcontroller simulator optional  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

An everyday farm, school or workshop can benefit from knowing what a sensor signal means. However, a sensible classroom simulation is not the same as a safe physical control system.

**Show the finished result first:** The expected simulated result is ['NORMAL', 'NORMAL', 'ALERT', 'ALERT']. No physical sensor data or real alarm was tested.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [IOT02](IOT02.md), [F07](F07.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Define simulated sensor values"]
  B["Write threshold rule"]
  C["Trace four readings"]
  D["Compute alert outputs"]
  E["Test boundary"]
  F["Explain hardware gap"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Define simulated sensor values; 2. Write threshold rule; 3. Trace four readings; 4. Compute alert outputs; 5. Test boundary; 6. Explain hardware gap. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Microcontroller | Small computer for device control | Demo board |
| Loop | Repeat instructions | Check each reading |
| Condition | Select action when rule true | If temperature >= 30 |
| Simulation | Model rather than physical measurement | Invented readings |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Python 3 interpreter or paper tracing; microcontroller simulator optional**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** Never connect a board to mains electricity or flash unknown firmware. No automation controls a real machine in this lesson.

## 6. Guided lesson: I do, we do, you do

**Expected result:** The expected simulated result is ['NORMAL', 'NORMAL', 'ALERT', 'ALERT']. No physical sensor data or real alarm was tested.

1. Use synthetic readings [24,29,30,31] °C; do not treat them as real temperatures from a device.

2. Write rule Alert if reading ≥30; otherwise Normal, and state what should happen at exactly 30.

3. Use Python standard library in a training folder or trace on paper; no USB board, firmware flashing or physical wiring is required.

4. Create function status(t): return 'ALERT' if t >= 30 else 'NORMAL'. Validate accepted input type if adapting for real input.

5. Loop through the four readings and write each output on its own line. Expected NORMAL,NORMAL,ALERT,ALERT.

6. Create test table for 29.9, 30 and 30.1, with outputs NORMAL,ALERT,ALERT.

7. Sketch real architecture: sensor→analog/digital input→program→display; note real sensors need power, calibration and safe handling.

8. Explain that treating corrupt or missing readings as 0 could hide failures. Specify ERROR for missing/invalid input.

9. Change rule temporarily to >30 and observe a boundary bug on the *invented* reading 30; restore the ≥30 rule.

10. Document observed interpreter execution as PASS/FAIL only if actually run, else NOT RUN, and describe difference from a flashed microcontroller.

### Optional Python example (run only in approved local environment)

~~~python
def status(t):
    if isinstance(t, bool) or not isinstance(t, (int, float)):
        return 'ERROR'
    return 'ALERT' if t >= 30 else 'NORMAL'

readings = [24, 29, 30, 31]
print([status(t) for t in readings])
~~~

**Expected output or logic:** The expected simulated result is ['NORMAL', 'NORMAL', 'ALERT', 'ALERT']. No physical sensor data or real alarm was tested. A code fragment is not evidence it was run; record PASS/FAIL/NOT RUN after attempting.


### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Change the imaginary alert threshold to 25 °C and test [24.9,25,28,None]. Return ERROR for None.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

Expected NORMAL, ALERT, ALERT, ERROR, using a function that rejects missing values rather than converting them to zero.

**Guided-work check:** The expected simulated result is ['NORMAL', 'NORMAL', 'ALERT', 'ALERT']. No physical sensor data or real alarm was tested.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** Never connect a board to mains electricity or flash unknown firmware. No automation controls a real machine in this lesson.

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
**Reference for deeper, currently verified training:** https://docs.python.org/3/tutorial/controlflow.html

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
