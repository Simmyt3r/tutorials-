# GMD-C: Capstone: Build and Evaluate a Small Learning Game

**Module ID:** GMD-C  
**Track/level:** GMD · 2D/3D animation and game design · Level 4 capstone  
**Prerequisites:** [GMD01](GMD01.md), [GMD02](GMD02.md), [GMD04](GMD04.md), [GMD05](GMD05.md)  
**Learning outcome:** Design and check one small, accessible creative game/animation artefact.  
**Estimated time:** 8–12 hours.  
**Access:** Begin on paper; named free/optional editors later. Licenses, GPU, installations and account policies vary.  
**Ethics:** Original/permitted artwork, no unconsented recordings or real child data, and clearly identified simulated tests.  
**Status:** Authored lesson; independent novice tests and any platform-specific executions pending.

## 1. Everyday example and intended result

A learning game should teach a small skill rather than overwhelm a first-time player with effects and buttons. This lesson provides a repeatable method for developing and checking one component at a time. **Finished result:** An inspectable design, actual output if software was used, and transparent evidence of what was tested.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Learning objective]-->B[Asset inventory and permissions]
 B-->C[Scene and state design]
 C-->D[Playable prototype]
 D-->E[Functional and accessibility test]
 E-->F[Export and documentation]
 F-->G[Iteration log]
~~~

**Text description:** Follow the arrows from brief and starting skills to creation, a clearly measured or visible outcome, feedback, and a review stage before presenting the work.

## 3. New terminology

Game design document = scope and rules; prototype = small playable build; scene = structured screen/content; asset manifest = filenames/licenses; acceptance test = proof a requirement works; capstone = largely independent project.

## 4. Guided worked practical

1. Design a small **three-round** fictional learning game with no live backend and no personal data: sort images into two labelled bins. Audience is beginners; state a single observable learning goal and age/access assumptions.
2. Prepare a two-page design document containing learner persona, story, screen flow, input controls, scoring rule, feedback messages, restart behavior and three measurable success criteria.
3. Create an asset manifest: at least five original or permitted resources, sizes, license and author, and alternatives for sound, colour and animation. Use a simple art tool or paper if not yet skilled with software.
4. Implement or design MENU → QUESTION → FEEDBACK → RESULT using GMD04 state rules, with a resolved flag so duplicate events cannot award extra points.
5. Define exactly three practice questions with unambiguous correct responses, max score=3, and score never below 0. Include a progress indicator and readable text-based feedback for each choice.
6. If using Godot, Scratch or another permitted free tool, run the game from a clean start, intentionally answer all correctly, all incorrectly, then double-tap and replay; save actual logs.
7. Write a seven-test matrix: navigation, scoring, duplicate event, keyboard, text contrast, feedback, reset/export. Separate PASS, FAIL and NOT RUN.
8. Export to a permitted target and reopen from a fresh folder if actually implemented. If only planning on paper, submit the blueprint without claiming a playable build or deployment.
9. Produce README with setup and controls, user guide for first-time players, asset rights, test evidence, known limitations, a printable activity alternative and reviewer signoff status.
10. End with a brief 100-word reflection explaining what a novice pilot might find, and clearly mark learner-testing status pending unless genuinely conducted.

## 5. Small guided variation

Independent calculation: if 3 questions each worth 1 point, scores for correct, wrong, correct = 2; duplicate tapping first must still yield 2, not 3.

## 6. Independent exercise

Build a **different** interactive or paper-prototyped game with four rounds on file-organizing skills. Deliver whole design, state/score logic, five original/authorized assets, accessibility strategy, answer key, real vs simulated tests and an honest release decision.

**Hand in:** A documented asset/diagram/source project or paper prototype, tested outcomes if available, and accurate status of any skipped software steps.

## 7. Model solution and checks

Strong answer has max score 4, exactly one credit per answered round, visible progress, printable alternative, clean source rights and a test log. Only an executed playable/exported build can justify an operational pass.

## 8. Frequent problems and recovery

No playable build → label authored prototype; borrowed artwork without rights → replace; wrong scoring after replays → reset all state; does not run on low-end laptop → optimize and test or provide alternate route.

## 9. Knowledge checks with answers

What proves a playable game? Actual running build. Does 3 rounds allow score 4? No. Must accessible feedback include text? Yes. Is asset attribution optional for licensed art? Depends on license. Paper mock counts as software run? No.

## 10. Assessment rubric

| Assessment | Points |
| --- | ---: |
| Learner-focused objective and design plan | 15 |
| Correct logic/assets and rights | 20 |
| Actual or honestly simulated working prototype | 20 |
| Test cases, feedback and bug remediation | 20 |
| Accessibility and low-spec alternative | 15 |
| Reproducible documentation and truthful review | 10 |
| **Total** | **100** |

Suggested capstone threshold 80/100 with critical ethics and evidence checks.

## 11. Low-data / accessible route

Draw and label a storyboard, use paper cards for button inputs, explain every animation in prose and offer reduced-motion/text options. This assesses design thinking only; any software-specific mastery requires actual execution.

## 12. Suggested progression and reference

**Next:** [GMD-T01](GMD-T01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://docs.godotengine.org/en/stable/getting_started/first_2d_game/index.html

**Verification note:** The author has not observed a novice executing this lesson. Interface versions, export options and accessibility should be checked in the classroom before awarding practical proficiency.
