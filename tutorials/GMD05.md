# GMD05: Playtesting, Performance, Accessibility and Safe Export

**Module ID:** GMD05  
**Track/level:** GMD · 2D/3D animation and game design · Level 4  
**Prerequisites:** [GMD04](GMD04.md), [ACC02](ACC02.md)  
**Learning outcome:** Design and check one small, accessible creative game/animation artefact.  
**Estimated time:** 3–5 hours.  
**Access:** Begin on paper; named free/optional editors later. Licenses, GPU, installations and account policies vary.  
**Ethics:** Original/permitted artwork, no unconsented recordings or real child data, and clearly identified simulated tests.  
**Status:** Authored lesson; independent novice tests and any platform-specific executions pending.

## 1. Everyday example and intended result

A learning game should teach a small skill rather than overwhelm a first-time player with effects and buttons. This lesson provides a repeatable method for developing and checking one component at a time. **Finished result:** An inspectable design, actual output if software was used, and transparent evidence of what was tested.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Define playtest goals]-->B[Test controls and logic]
 B-->C[Check accessibility and speed]
 C-->D[Log defects with evidence]
 D-->E[Fix and retest]
 E-->F[Build for target platform]
 F-->G[Fresh-device smoke test]
~~~

**Text description:** Follow the arrows from brief and starting skills to creation, a clearly measured or visible outcome, feedback, and a review stage before presenting the work.

## 3. New terminology

Playtest = observe how game behaves; bug report = reproducible unexpected result; frame rate = rendered frames per second; regression = old bug reappears; build/export = package game for users; crash log = evidence of failure.

## 4. Guided worked practical

1. Create a test plan for fictional **Sort the Seeds**, with requirements: start, three questions, single credit for each, final score and replay. Write expected results before testing.
2. Build table: test_id, steps, expected, observed, pass/fail/not-run, evidence and fix owner. Never mark an unexecuted test passed.
3. Simulate duplicate-click defect: question resolved, user double-taps correct answer. Expected score +1 once. Observed example for teaching: score +2 means failure; record reproduction steps and change guard.
4. Make a keyboard-only walkthrough: start via Enter, choose via arrows/Tab/Enter if the interface supports it, read labelled progress and complete all rounds. Add touchscreen controls large enough for intended audience, but do not claim accessibility testing without real checks.
5. Test readable contrast, text scaling, absence of flashing, optional sound, pause/resume and error messaging. A game with inaccessible timers must offer a suitable untimed alternative where practical.
6. Choose a modest performance target appropriate to actual hardware; record device, resolution, engine version, frame time and measured FPS. A hypothetical target of 30 FPS is not proof it was achieved.
7. Follow engine's current official export/template workflow for your permitted target (desktop or web). Some export presets need templates and platform-specific tools; do not promise a working APK without an actual signed build/install test.
8. Reopen the exported application from a fresh directory/device and test all controls. Check save paths, fonts, credits, broken links and keyboard focus. Record any result not measured as pending.
9. For minors or classroom pilots, get consent/approval; never collect face recordings or chat logs casually.

## 5. Small guided variation

Draft a bug report: pressing Replay twice resets score to 1 instead of 0. Include exact reproduction, expected 0, observed 1, severity and retest check.

## 6. Independent exercise

Design an eight-case test matrix for a fictional 5-round quiz game, spanning happy path, zero score, double clicks, focus, pause/resume, reduced motion, low memory and export/reopen. Give a rubric for pass decisions.

**Hand in:** A documented asset/diagram/source project or paper prototype, tested outcomes if available, and accurate status of any skipped software steps.

## 7. Model solution and checks

Valid test plan separates design from execution and includes action-by-action expected outcomes, observed data or NOT RUN. Without a real export, packaged-build verification remains pending.

## 8. Frequent problems and recovery

Build works only in editor → smoke-test export; score reset wrong → reset state once; frame drop → reduce textures/particle effects; missing control labels → accessibility audit; invented test logs → mark simulation.

## 9. Knowledge checks with answers

What is regression? Reintroduced defect. Does editor run prove export? No. Why record device specs? Reproducibility. Is NOT RUN a pass? No. What proves installed build? Actual launch and checks.

## 10. Assessment rubric

| Assessment | Points |
| --- | ---: |
| Terms and goal are clear | 5 |
| Guided reasoning or actual task | 5 |
| Different-data independent task | 5 |
| Correct answer and verification | 5 |
| Troubleshooting | 5 |
| Accessibility, ethics and communication | 5 |
| **Total** | **30** |

Suggested mastery 24/30.

## 11. Low-data / accessible route

Draw and label a storyboard, use paper cards for button inputs, explain every animation in prose and offer reduced-motion/text options. This assesses design thinking only; any software-specific mastery requires actual execution.

## 12. Suggested progression and reference

**Next:** [GMD-C](GMD-C.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://docs.godotengine.org/en/stable/tutorials/export/

**Verification note:** The author has not observed a novice executing this lesson. Interface versions, export options and accessibility should be checked in the classroom before awarding practical proficiency.
