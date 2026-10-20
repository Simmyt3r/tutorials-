# GMD04: Game Interactions, Scoring, State and Accessible Feedback

**Module ID:** GMD04  
**Track/level:** GMD · 2D/3D animation and game design · Level 4  
**Prerequisites:** [GMD02](GMD02.md), [F07](F07.md)  
**Learning outcome:** Design and check one small, accessible creative game/animation artefact.  
**Estimated time:** 3–5 hours.  
**Access:** Begin on paper; named free/optional editors later. Licenses, GPU, installations and account policies vary.  
**Ethics:** Original/permitted artwork, no unconsented recordings or real child data, and clearly identified simulated tests.  
**Status:** Authored lesson; independent novice tests and any platform-specific executions pending.

## 1. Everyday example and intended result

A learning game should teach a small skill rather than overwhelm a first-time player with effects and buttons. This lesson provides a repeatable method for developing and checking one component at a time. **Finished result:** An inspectable design, actual output if software was used, and transparent evidence of what was tested.

## 2. Workflow diagram

~~~mermaid
flowchart TD
 A[Start screen]-->B[Show challenge]
 B-->C[Player chooses item]
 C-->D{Match rule?}
 D-->|Yes|E[Increment score once]
 D-->|No|F[Explain and allow retry]
 E-->G[Next round]
 F-->B
 G-->H{All rounds complete?}
 H-->|No|B
 H-->|Yes|I[Summary and replay option]
~~~

**Text description:** Follow the arrows from brief and starting skills to creation, a clearly measured or visible outcome, feedback, and a review stage before presenting the work.

## 3. New terminology

State = current game condition; input = click, key or tap; collision = overlap interpreted by engine; signal/event = notification of action; scoring rule = verified increment condition; feedback = explanation and response; game loop = input/update/render cycle.

## 4. Guided worked practical

1. Define **Sort the Seeds**, a fictional 3-round quiz. Each round has a label and two options. Store state: current_round=1, score=0, round_resolved=false.
2. Make a rule table: Round 1 maize→Cereal; Round 2 cowpea→Legume; Round 3 tomato→Fruit (culinary/classification context must be stated to avoid ambiguous answers).
3. Write pseudocode: when answer selected, first check that round_resolved is false; if answer correct, score += 1; mark resolved; show label; then move to next round. If an answer is clicked twice, do not award two points.
4. Draw a state diagram for MENU → QUESTION → FEEDBACK → QUESTION or RESULT. A Pause state must return safely without accidentally replaying the scoring event.
5. Use signals/events for input actions rather than reading unrelated object internals directly. A question button should send its chosen answer; one centralized function checks the rule and updates score.
6. Ensure progress and scoring text is readable: **Round 2 of 3; Score 1**. Avoid colour- or sound-only success indicators. Ensure keyboard access and an option to replay the instructions.
7. Define boundary tests: zero score, three correct, repeat same click, back navigation, no input, quit mid-round, restart after finish. Check all scores in [0,3].
8. Use only original, simple graphics and fonts with valid reuse rights. Store anonymous practice results locally or not at all; avoid collecting child identity without proper safeguarding.

## 5. Small guided variation

Simulate correct, incorrect, correct answers with mistakes not penalized beyond lack of score. Result should be 2 of 3. Explain why duplicate click should not yield a fourth point.

## 6. Independent exercise

Design a four-question quiz game with score=0 initially and max score=4. Provide state diagram, table of correct answers, a duplicate-input guard, one assistive option and a five-test QA checklist.

**Hand in:** A documented asset/diagram/source project or paper prototype, tested outcomes if available, and accurate status of any skipped software steps.

## 7. Model solution and checks

Correct solution has exactly one scoring event per resolved round, independent progression and score within 0..4. UI cannot claim 5/4 or display 100% after two of four rounds.

## 8. Frequent problems and recovery

Double scoring → guard resolved state; keyboard input ignored → map alternative input; ambiguous answer → clarify lesson objective; progress not saved → define reset or resumability; rapid animation overwhelms → reduced motion.

## 9. Knowledge checks with answers

What is state? Current status. Max score for 3 rounds? 3. Two correct out of 3 =? 2. Can duplicate event add extra? No. Is sound-only feedback sufficient? No.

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

**Next:** [GMD05](GMD05.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html

**Verification note:** The author has not observed a novice executing this lesson. Interface versions, export options and accessibility should be checked in the classroom before awarding practical proficiency.
