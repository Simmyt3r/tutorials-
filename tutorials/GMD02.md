# GMD02: Sprites, Character Sheets, Animation and Responsive Feedback

**Module ID:** GMD02  
**Track/level:** GMD · 2D/3D animation and game design · Level 4  
**Prerequisites:** [GMD01](GMD01.md), [E04](E04.md)  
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
 A[Define action states]-->B[Draw key poses]
 B-->C[Make numbered frames]
 C-->D[Loop preview]
 D-->E{Motion and feedback clear?}
 E-->|No|F[Correct timing and alignment]
 F-->D
 E-->|Yes|G[Export sprite sheet with metadata]
~~~

**Text description:** Follow the arrows from brief and starting skills to creation, a clearly measured or visible outcome, feedback, and a review stage before presenting the work.

## 3. New terminology

Sprite sheet = one image containing many animation frames; key pose = important part of movement; onion skin = nearby frames displayed translucently; loop = repeating cycle; anchor/pivot = alignment point; frame duration = playback time.

## 4. Guided worked practical

1. Give the imaginary character **Book Buddy** two states: IDLE and HAPPY. Draw IDLE at two poses and HAPPY as four progressively moving poses.
2. Use a small common frame rectangle, e.g. **64×64 pixels**; mark centre pivot at (32,32). If some frames use a different pivot, the on-screen character will appear to jump.
3. Sketch four Happy frames: neutral; slight raise; full raise; return. At 4 FPS the cycle lasts 1 second. Add arrows showing the changing part and keep background separate.
4. Create a 2-column by 2-row sprite sheet using four 64×64 frames. Dimensions must be **128×128 pixels** if no padding or gutters are used.
5. Name files consistently such as buddy_happy_f01.png and buddy_sheet.png. Record frame dimensions, rows, columns, duration, pivot and intended playback direction in a Markdown metadata table.
6. Demonstrate an onion-skin-style process by placing tracing paper over the last pose, or use an animation app when installed. Make only small deliberate movements instead of replacing the entire silhouette.
7. Ensure an event has redundant accessible feedback: text **Correct: 1 point earned**, an optional sound and a change in sprite. A learner who cannot hear or perceive colour must still understand the event.
8. Check IP rights and that animation speed is not required to complete a timed task; provide reduced motion where feasible.

## 5. Small guided variation

Create a 3-frame wave at 3 FPS and identify expected 1-second duration. Propose a reduced-motion still image alternative.

## 6. Independent exercise

Design a 6-frame 48×48 sprite sheet in three columns and two rows without padding. Calculate sheet dimensions and write an accessible success feedback message independent of animation.

**Hand in:** A documented asset/diagram/source project or paper prototype, tested outcomes if available, and accurate status of any skipped software steps.

## 7. Model solution and checks

Dimensions 144×96 pixels. Correct reasoning ties frame indexing to rows/columns and includes a stationary feedback alternative.

## 8. Frequent problems and recovery

Sheet frames misaligned → consistent pivot; transparent background turns white → export PNG with transparency; jagged edge unwanted → inspect pixel-art scaling; seizures/motion concerns → reduce flashing and offer static alternative.

## 9. Knowledge checks with answers

What is pivot? Alignment anchor. 4 frames at 4 FPS? 1 sec. 3 columns of 48 pixels? 144 pixels. Should feedback rely only on sound? No. Why consistent file names? Reproducibility.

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

**Next:** [GMD03](GMD03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://www.pencil2d.org/doc/

**Verification note:** The author has not observed a novice executing this lesson. Interface versions, export options and accessibility should be checked in the classroom before awarding practical proficiency.
