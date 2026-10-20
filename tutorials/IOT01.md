# IOT01: Electricity, Components and Safe Low-Voltage Thinking

**Module ID:** IOT01  
**Track / level:** Hardware, Sensors and Automation · Level 4 core  
**Prerequisites:** [E12](E12.md), [F07](F07.md)  
**Practical outcome:** Identify power source, resistor, LED, switch and ground and explain why a resistor protects an LED.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Paper circuit cards or virtual circuit simulator  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

An everyday farm, school or workshop can benefit from knowing what a sensor signal means. However, a sensible classroom simulation is not the same as a safe physical control system.

**Show the finished result first:** Illustrative resistor calculation: a 1 V resistor drop / 220 Ω = 0.004545 A ≈ 4.55 mA. This is not a claim that a real 3 V LED circuit has exactly that drop.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [E12](E12.md), [F07](F07.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Check low-voltage safety"]
  B["Name each component"]
  C["Trace proposed current path"]
  D["Estimate resistance effect"]
  E["Simulate only"]
  F["Write safety assessment"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Check low-voltage safety; 2. Name each component; 3. Trace proposed current path; 4. Estimate resistance effect; 5. Simulate only; 6. Write safety assessment. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Voltage (V) | Difference that pushes charge | 3 V demo supply |
| Current (A) | Rate of charge flow | 0.005 A = 5 mA |
| Resistance (Ω) | Opposition to current | 220 Ω |
| Closed circuit | Complete current path | Switch ON |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Paper circuit cards or virtual circuit simulator**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** Mains power, swollen batteries and exposed circuitry are outside beginner practice. Use diagrams or qualified-supervised low-voltage simulators only.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Illustrative resistor calculation: a 1 V resistor drop / 220 Ω = 0.004545 A ≈ 4.55 mA. This is not a claim that a real 3 V LED circuit has exactly that drop.

1. Label a drawing Battery 3 V, switch, 220 Ω resistor, LED and return path. This is a thought experiment; no mains or physical wiring required.

2. Mark plus/minus on the symbolic source; explain voltage as a potential difference, not the same as current.

3. Trace intended closed loop battery positive → switch → resistor → LED → return. An open switch breaks the path.

4. State the simple Ohm relationship I = V/R for an *ideal resistor*; do not assume an LED follows this linear model.

5. For an illustrative 1 V across a 220 Ω resistor, calculate 1/220 A ≈ 0.00455 A or 4.55 mA. The resistor's actual drop must be measured or derived from a proper component model.

6. Explain why a bare LED attached directly to a supply may draw excessive current; component specifications, polarity, safe source limits and current limiting matter.

7. Draw open-switch and closed-switch cases. Label expected LED OFF or potentially ON in a suitably designed simulated circuit.

8. Compare real hardware with a classroom paper diagram: no physical operation, component tolerance, polarity and battery behaviour cannot be validated from the diagram.

9. Complete a risk table: mains power, exposed terminals, swollen lithium battery and wet electronics are stop-and-escalate situations.

10. Teach back the difference among voltage, current and resistance and submit a circuit drawing with a text explanation.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Draw a different **virtual-only** 5 V source circuit with a switch, 330 Ω resistor and an unspecified LED. Explain why current cannot be determined precisely without LED voltage data; calculate resistor current *only if* its drop is specified as 2 V.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

Given an actual 2 V drop across 330 Ω, I=2/330≈0.00606 A=6.06 mA. No real assembly or power testing authorized.

**Guided-work check:** Illustrative resistor calculation: a 1 V resistor drop / 220 Ω = 0.004545 A ≈ 4.55 mA. This is not a claim that a real 3 V LED circuit has exactly that drop.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** Mains power, swollen batteries and exposed circuitry are outside beginner practice. Use diagrams or qualified-supervised low-voltage simulators only.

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
**Reference for deeper, currently verified training:** https://learn.adafruit.com/

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
