# IOT-T01: Wokwi: Simulate an Arduino LED and Resistor Circuit

**Module ID:** IOT-T01  
**Track:** Internet of Things, Sensors and Automation · Practical Software Lab  
**Prerequisites:** [IOT01](IOT01.md), [IOT02](IOT02.md)  
**Audience:** Beginner who has completed the prerequisites  
**Duration:** 4–6 including independent work  
**Software:** Wokwi Arduino Uno, subject to current availability and permission  
**Safety:** Simulation or supervised, permitted low-voltage hardware only; no mains wiring  
**Status:** Written lesson; actual tool execution and novice assessment NOT RUN.

## 1. Why learn this?

A virtual circuit is a controlled way to learn that current needs a complete path and that source code alone does not power an LED. This lab stays virtual and uses a series resistor and output pin.

## 2. Practical learning outcomes

Demonstrate or carefully trace the sample, explain the circuit and program, predict state timings, debug a simulated fault, and record what actually ran rather than claiming expected results as observations.

## 3. Process flowchart

~~~mermaid
flowchart TD
 A[Start virtual Arduino Uno]-->B[Add virtual LED and resistor]
 B-->C[Connect D8 through resistor to LED then GND]
 C-->D[Run Blink sketch]
 D-->E{LED blinks?}
 E-->|No|F[Inspect orientation and pin]
 F-->C
 E-->|Yes|G[Change delay and record]
~~~

**Text alternative:** Prepare the practice software and circuit, enter the specified code, verify or simulate, inspect the decision/output, recover from an error and document the final result. The diagram alone does not prove any physical operation.

## 4. Vocabulary in everyday language

| Term | Beginner meaning |
| --- | --- |
| Microcontroller | Small programmable computer controlling attached signals |
| GPIO / pin | Input or output connection on a board |
| HIGH and LOW | Logical states controlled by a program |
| LED | Indicator diode that lights under suitable conditions |
| Series resistor | Component that limits current when appropriate |
| Period | Time for one complete repeating pattern |

## 5. Safe setup and access

Use only a disposable simulated circuit or a supervised approved board where the lesson specifically allows it. Never open mains-powered devices, wire AC, connect unknown batteries or override installation permissions. Create an original practice project folder and a test-results note. If the tool requires a license/account, check current provider guidance before use.

## 6. Full worked example

~~~cpp
const int ledPin = 8;
void setup() { pinMode(ledPin, OUTPUT); }
void loop() {
 digitalWrite(ledPin, HIGH);
 delay(500);
 digitalWrite(ledPin, LOW);
 delay(500);
}
~~~

Expected: virtual Uno D8 to 220-ohm series resistor to LED anode, LED cathode to GND. One second per full cycle, half on and half off.

**Expected is not observed.** Record output only after a permitted simulator/hardware run.

## 7. Guided procedure

1. Write down the safety boundary: virtual simulator only, no household power connections.

2. Open Wokwi's Arduino Uno simulator on an authorized browser or supported local classroom environment.

3. Locate board digital pin D8 and a GND connection on the simulator.

4. Add a virtual LED; identify anode and cathode using the simulator's component labels.

5. Add a virtual 220-ohm resistor. Connect Uno D8 to resistor to LED anode, then LED cathode to GND.

6. Draw the exact circuit on paper before running code.

7. Replace the example sketch with the supplied sample, using a single setup and loop function.

8. Start simulation and observe on/off state. If the simulator cannot run, mark NOT RUN, not PASS.

9. Calculate 500+500=1000ms and use this to predict one-second cycles.

10. Change to 1000ms on and 1000ms off, predicting a two-second period.

11. Disconnect LED cathode virtually, observe the result if possible, then reconnect without touching any physical wiring.

12. Document actual simulated result, compiler output, two troubleshooting checks and the distinction between simulation and physical validation.

**Evidence register:**

| Check | Predicted | Observed | State |
| --- | --- | --- | --- |
| Wiring/logic | Circuit and sketch as explained | Record actual result | PASS / FAIL / NOT RUN |
| Initial run | LED/log follows timing | Record actual result | PASS / FAIL / NOT RUN |
| Fault case | Clearly explained failure | Record actual result | PASS / FAIL / NOT RUN |
| Cleanup | Safe state and saved notes | Record actual result | PASS / FAIL / NOT RUN |

## 8. Guided changed-data problem

Write a new virtual blink sequence: on for 2 seconds, off for 1 second. Calculate cycle duration and nominal duty cycle, and describe the connections.

Predict the output before editing anything and compare it with observed behavior where accessible.

## 9. Independent project

Adapt the practice task to a fictional school attendance indicator without adding any real person-tracking or high-voltage components. Include a timing calculation, labelled circuit, independent two-case check and a limitation note. Preserve invented names and values only.

## 10. Answer key

The independent exercise has a 3000ms period, with HIGH time 2000/3000 or approximately 66.7%. A correct circuit has a series resistor and return to GND.

## 11. Troubleshooting

| Problem | Cause | Safe recovery |
| --- | --- | --- |
| LED off | Reversed LED or open ground | Check virtual anode and cathode path. |
| Sketch not compiled | Syntax or duplicate functions | Fix and rerun in own project. |
| Pin mismatch | Wrong digital output | Match D8 and ledPin variable. |
| User proposes mains power | Unsafe exercise | Remain virtual; no physical mains. |

## 12. Knowledge checks and answers

1. **What does LED stand for?** Light-emitting diode.

2. **Why a series resistor?** To limit current.

3. **What is D8?** Digital pin 8 on the virtual board.

4. **What is period 500ms+500ms?** 1000ms.

5. **Is a virtual working circuit a deployment safety certificate?** No.

## 13. Mastery rubric (30 marks)

| Evidence | Marks |
| --- | ---: |
| Explains purpose and components | 5 |
| Safe scope and permission | 5 |
| Guided sketch/circuit or transparent paper plan | 5 |
| Changed-data calculation | 5 |
| Reports errors and expected-versus-observed | 5 |
| Accessible documentation and ethics | 5 |
| **Total** | **30** |

Suggested threshold: 24/30 with essential safety gates. Paper planning never certifies operation of named software or real electronics.

## 14. Offline alternative

Draw labelled Uno D8 → resistor → LED anode → LED cathode → GND. Trace 500ms ON/OFF and one error case; mark tool execution NOT RUN.

## 15. Further learning and status

**Official help:** https://docs.wokwi.com/guides/arduino  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production tracker](../TODO.md)

- [x] Example, diagram, step-by-step exercise, independent task, answer key and privacy/safety warnings authored.
- [ ] Actually run on named software version.
- [ ] Independent beginner assessment and accessibility check.
- [ ] Specialist review for any future hardware conversion.

**Authorship is not hardware qualification.**
