# GMD-T03: Godot Engine: One-Question Interactive Quiz with Signals

**Module ID:** GMD-T03  
**Level/track:** GMD practical software laboratory · Level 4  
**Prerequisites:** [GMD04](GMD04.md), [F07](F07.md)  
**Tool:** Godot open-source desktop engine; export templates may be needed  
**Outcome:** Create one reproducible, originally authored educational asset or game prototype with checkable result.  
**Estimated time:** 3–5 hours  
**Status:** Fully authored Markdown; actual tool execution and independent novice testing still pending.  
**Ethics/access:** No unlicensed media, real child data or invented claims of software tests; low-resource paper alternative below.

## 1. Why the tool matters

Start by showing the result: a small, readable and safely reusable digital artefact. Teach one program at a time. Introduce buttons and terminology before expecting learners to use them without prompts.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[New 2D project]-->B[Control scene]
 B-->C[Answer button signals]
 C-->D[Check score once]
 D-->E[Restart and export smoke test]
~~~

**Text description:** Set up a permitted project, construct the asset or controls, test feedback and export, then reopen output and record faults.

## 3. Concepts in plain language

**Input** is what the learner clicks/draws/types. **Project** is the editable source. **Preview/Play** shows a working view inside an editor. **Export** creates a separate deliverable that must be tested independently. **Evidence** is actually observed behavior, not an anticipated result.

## 4. Follow-along practical

1. Create a new empty Godot 2D project **PracticeQuiz** with a Control root scene. Add Label titled "Which extension indicates a PDF file?", two Button nodes labelled ".pdf" and ".jpg", and a Feedback Label.
2. Rename nodes clearly in the Scene tree. Attach a controller GDScript to the root; add two variables named score initially 0 and resolved initially false. Record engine version.
3. Connect the **pressed** signal from each answer button to its own handler or shared answer-check function in the controller. Godot's Signals panel allows connection; current UI may vary.
4. On button press, first check whether resolved is already true. If so return. Otherwise set resolved=true; if ".pdf", increment score by 1; set feedback text to "Correct, score 1" or "Not correct, score 0". Disable buttons until restart.
5. Test by clicking correct answer twice rapidly. Score should remain **1**. Run again and click incorrect answer: score **0** and a clear explanation. Avoid red/green-only indication.
6. Add a Restart button; when pressed reset score=0, resolved=false, feedback and enabled state. Verify a replay starts clean even after incorrect attempt.
7. Set keyboard focus order so the question can be answered without mouse; use readable font and reduce animation needs. Save scene and main-scene setting.
8. If desired, use Project → Export and the required official templates for a compatible target. Launch exported build from fresh folder and mark actual test result; a working editor scene alone does not prove export.
9. Save source project and user instructions including keyboard controls and answer-key behaviour.

## 5. Repeat with changed details

Add second question with distinct variable current_round. Max score 2; an already resolved first round cannot be scored again.

## 6. Independent practical assignment

Create a two-round file-organization quiz with four possible answer labels, score Label, restart and six tests. Submit executable scene/script if run, otherwise an honestly labelled design.

**Deliver:** Editable source, exported file if produced, screenshot/text test log, expected outcomes, accessibility solution and rights note. Distinguish NOT RUN from PASS.

## 7. Expected output and answer key

Double-clicking correct answer yields 1 not 2; restart yields score 0; score never exceeds questions. Signal must connect once per event.

## 8. Troubleshooting and recovery

No pressed reaction → connect signal. Score doubles → guard resolved. Keyboard cannot reach choice → focus settings. Export error → install proper template.

## 9. Five questions and model answers

What is node? Scene element. What is pressed? Button signal. Correct twice same question scores? One. Can editor test prove exported app? No. Why text feedback? Accessibility.

## 10. Assessment rubric

| Area | Points |
| --- | ---: |
| Tool purpose, prerequisites and rights | 5 |
| Guided task or honest simulation | 5 |
| Independent changed-data result | 5 |
| Verified output and correct solution | 5 |
| Troubleshooting/retest | 5 |
| Accessibility, ethical conduct, communication | 5 |
| **Total** | **30** |

Mastery suggestion 24/30 with essential evidence/rights conditions passed. Paper-only work cannot be labelled hands-on software proficiency.

## 11. Offline, accessibility and low-hardware alternative

Sketch the UI frames, animation sequence, hierarchy or block arrangement on paper. Provide numbered steps and an audible/visual-text alternative. This proves comprehension of the design but **not** actual use of the program.

## 12. Next lesson and official docs

**Next:** [GMD-T04](GMD-T04.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html

**Verification boundary:** Beginner success, device-specific installation and actual builds still require supervised practice and documented evidence.
