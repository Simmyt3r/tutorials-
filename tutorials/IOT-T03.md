# IOT-T03: ESP32 in Wokwi: Simulate an LED Status Indicator

**Module ID:** IOT-T03  
**Track:** Internet of Things, Sensors and Automation · Practical Software Lab  
**Prerequisites:** [IOT02](IOT02.md), [IOT03](IOT03.md)  
**Audience:** Beginner who has completed the prerequisites  
**Duration:** 4–6 including independent work  
**Software:** Wokwi ESP32, subject to current availability and permission  
**Safety:** Simulation or supervised, permitted low-voltage hardware only; no mains wiring  
**Status:** Written lesson; actual tool execution and novice assessment NOT RUN.

## 1. Why learn this?

Learn GPIO output and timing on a virtual ESP32. Simulation can help find logical mistakes, but does not certify a physical circuit or authorize mains wiring.

## 2. Practical learning outcomes

Demonstrate or carefully trace the sample, explain the circuit and program, predict state timings, debug a simulated fault, and record what actually ran rather than claiming expected results as observations.

## 3. Process flowchart

~~~mermaid
flowchart TD
 A[New virtual ESP32]-->B[Connect simulated LED plus resistor to GPIO18]
 B-->C[Run sketch]
 C-->D{Blinks as expected?}
 D-->|No|E[Check polarity, pin and code]
 E-->B
 D-->|Yes|F[Change timing and record]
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
const int pin = 18;
void setup() { pinMode(pin, OUTPUT); }
void loop() {
  digitalWrite(pin, HIGH);
  delay(1000);
  digitalWrite(pin, LOW);
  delay(1000);
}
~~~

Expected: one second HIGH, one second LOW. A virtual LED on GPIO18 must be connected through a suitable virtual series resistor, with the cathode returning to GND; the sketch alone does not create wiring.

**Expected is not observed.** Record output only after a permitted simulator/hardware run.

## 7. Guided procedure

1. Review IOT02 and write SIMULATED CIRCUIT at the top of the notebook.

2. Use an approved browser to open a Wokwi ESP32 sample project and verify the current user-interface instructions.

3. Identify GPIO18 and GND labels on the simulator component.

4. Add a virtual LED and a 220-ohm resistor. In the simulator connect GPIO18 to resistor to LED anode, then cathode to GND.

5. Explain LED anode/cathode and why a resistor is used.

6. Replace the example source with the displayed sketch; do not leave duplicate setup or loop functions.

7. Start simulation and observe the virtual LED if access allows. Record the actual tool version and observed result, or NOT RUN.

8. Count three ON/OFF transitions. Compare them with code delays and write the expected one-second interval for each state.

9. Change both delays to 500ms, predict one second per entire cycle, and retry.

10. Temporarily disconnect the virtual LED from GND. Explain why the sketch may run but the lamp remains off.

11. Restore the virtual connection and retest. Record any compiler messages or unexpected behavior.

12. Write limitations: actual current ratings, board voltage, component tolerance and physical deployment were not tested.

**Evidence register:**

| Check | Predicted | Observed | State |
| --- | --- | --- | --- |
| Wiring/logic | Circuit and sketch as explained | Record actual result | PASS / FAIL / NOT RUN |
| Initial run | LED/log follows timing | Record actual result | PASS / FAIL / NOT RUN |
| Fault case | Clearly explained failure | Record actual result | PASS / FAIL / NOT RUN |
| Cleanup | Safe state and saved notes | Record actual result | PASS / FAIL / NOT RUN |

## 8. Guided changed-data problem

Modify the virtual indicator to stay HIGH for 200ms and LOW for 800ms, giving a nominal 1000ms period and 20% HIGH duty cycle. Draw and explain the timing diagram.

Predict the output before editing anything and compare it with observed behavior where accessible.

## 9. Independent project

Adapt the practice task to a fictional school attendance indicator without adding any real person-tracking or high-voltage components. Include a timing calculation, labelled circuit, independent two-case check and a limitation note. Preserve invented names and values only.

## 10. Answer key

HIGH 200/1000 = 20%. Correct program logic alone does not prove a connected virtual LED responded; record the simulated output and wiring separately.

## 11. Troubleshooting

| Problem | Cause | Safe recovery |
| --- | --- | --- |
| LED dark | Open circuit, wrong polarity or wrong pin | Check virtual connection and pin assignment. |
| Compile error | Duplicate setup/loop or typo | Read error, keep one pair of functions. |
| LED stays on | Incorrect delays or loop | Trace HIGH and LOW calls. |
| Hardware proposal includes AC mains | Unsafe scope | Stop and remain in simulator. |

## 12. Knowledge checks and answers

1. **What is GPIO?** General-purpose input/output pin.

2. **Why use a resistor?** Limit LED current.

3. **Does Serial or code output prove light?** No.

4. **What is the cycle of 500ms HIGH + 500ms LOW?** 1000ms.

5. **Is Wokwi proof of electrical safety?** No.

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

On paper draw GPIO18, resistor, anode, cathode and GND. Trace 200ms ON and 800ms OFF. Mark simulation as NOT RUN.

## 15. Further learning and status

**Official help:** https://docs.wokwi.com/guides/esp32  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production tracker](../TODO.md)

- [x] Example, diagram, step-by-step exercise, independent task, answer key and privacy/safety warnings authored.
- [ ] Actually run on named software version.
- [ ] Independent beginner assessment and accessibility check.
- [ ] Specialist review for any future hardware conversion.

**Authorship is not hardware qualification.**
