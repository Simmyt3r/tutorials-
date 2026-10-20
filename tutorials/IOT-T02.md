# IOT-T02: Arduino IDE: Verify a Blink Sketch and Read Compiler Feedback

**Module ID:** IOT-T02  
**Track:** Internet of Things, Sensors and Automation · Practical Software Lab  
**Prerequisites:** [IOT01](IOT01.md), [IOT02](IOT02.md)  
**Audience:** Beginner who has completed the prerequisites  
**Duration:** 4–6 including independent work  
**Software:** Arduino IDE, subject to current availability and permission  
**Safety:** Simulation or supervised, permitted low-voltage hardware only; no mains wiring  
**Status:** Written lesson; actual tool execution and novice assessment NOT RUN.

## 1. Why learn this?

Arduino beginners must distinguish writing code, checking compilation, uploading to a board and observing a real device. These are separate milestones, and only approved USB-powered low-voltage training boards may be used.

## 2. Practical learning outcomes

Demonstrate or carefully trace the sample, explain the circuit and program, predict state timings, debug a simulated fault, and record what actually ran rather than claiming expected results as observations.

## 3. Process flowchart

~~~mermaid
flowchart TD
 A[Open Arduino IDE on approved PC]-->B[Choose supported board]
 B-->C[Write Blink]
 C-->D[Verify compile]
 D-->E{Approved physical board available?}
 E-->|No|F[Upload NOT RUN]
 E-->|Yes|G[Confirm device and port, upload]
 G-->H[Observe built-in LED]
 F-->I[Document timing]
 H-->I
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
void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
}
void loop() {
  digitalWrite(LED_BUILTIN, HIGH);
  delay(1000);
  digitalWrite(LED_BUILTIN, LOW);
  delay(1000);
}
~~~

Expected logical HIGH/LOW duration is one second each; actual built-in LED lighting depends on the chosen board and its active-high/active-low behavior.

**Expected is not observed.** Record output only after a permitted simulator/hardware run.

## 7. Guided procedure

1. Read the current Arduino IDE installation requirements and use an approved computer, or follow the printed alternative.

2. Locate new Sketch, board selector, Verify, Upload and output/messages area in the installed interface.

3. Make a new sketch named PracticeBlink and paste the complete code.

4. Identify setup, loop, LED_BUILTIN and delay and explain each in your own words.

5. Select a supported board definition in the IDE if installed, for example Arduino Uno.

6. Run Verify and record the actual compiler output. If no IDE is available, state NOT RUN.

7. Create a paper timeline for 0s, 1s, 2s, 3s, showing alternating HIGH and LOW.

8. If an approved USB-powered classroom board exists, verify its exact model and serial port before uploading; otherwise do not upload.

9. When authorized and supported, upload and observe the LED. Explain why Verify success is not an observed blink.

10. Change both delays to 250ms and rerun Verify, predicting a 500ms full cycle.

11. Make one intentional harmless syntax typo in a disposable copy, read the compiler error, then fix it.

12. Record target board, IDE version if observed, Verify status, Upload status, actual physical observations and limitations.

**Evidence register:**

| Check | Predicted | Observed | State |
| --- | --- | --- | --- |
| Wiring/logic | Circuit and sketch as explained | Record actual result | PASS / FAIL / NOT RUN |
| Initial run | LED/log follows timing | Record actual result | PASS / FAIL / NOT RUN |
| Fault case | Clearly explained failure | Record actual result | PASS / FAIL / NOT RUN |
| Cleanup | Safe state and saved notes | Record actual result | PASS / FAIL / NOT RUN |

## 8. Guided changed-data problem

Create a sketch using 500ms HIGH and 1500ms LOW. Predict a two-second period and 25% nominal HIGH duty cycle; verify compilation only on a supported installed target.

Predict the output before editing anything and compare it with observed behavior where accessible.

## 9. Independent project

Adapt the practice task to a fictional school attendance indicator without adding any real person-tracking or high-voltage components. Include a timing calculation, labelled circuit, independent two-case check and a limitation note. Preserve invented names and values only.

## 10. Answer key

500+1500=2000ms, and 500/2000=25%. Compiling does not demonstrate an electrical output, and LED_BUILTIN polarity must be checked for the actual target.

## 11. Troubleshooting

| Problem | Cause | Safe recovery |
| --- | --- | --- |
| Board target missing | Support package unavailable | Use a permitted supported target or paper plan. |
| Port missing | No attached board | Mark Upload NOT RUN; never guess a port. |
| Compile fails | Syntax error | Read actual error and fix only the practice sketch. |
| LED behavior inverted | Board may be active-low | Review board-specific LED logic. |

## 12. Knowledge checks and answers

1. **What is Verify?** Compilation without uploading.

2. **What is Upload?** Transfer compiled program to target.

3. **Does compiling prove LED works?** No.

4. **What is 250ms on plus 250ms off?** 500ms period.

5. **Is mains wiring permitted here?** No.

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

Annotate the supplied code and trace four transitions on paper. This does not demonstrate IDE operation.

## 15. Further learning and status

**Official help:** https://docs.arduino.cc/software/ide-v2/tutorials/getting-started-ide-v2/  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production tracker](../TODO.md)

- [x] Example, diagram, step-by-step exercise, independent task, answer key and privacy/safety warnings authored.
- [ ] Actually run on named software version.
- [ ] Independent beginner assessment and accessibility check.
- [ ] Specialist review for any future hardware conversion.

**Authorship is not hardware qualification.**
