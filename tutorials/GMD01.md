# GMD01: Visual Assets, Frames, Layers and Raster versus Vector

**Module ID:** GMD01  
**Track/level:** GMD · 2D/3D animation and game design · Level 4  
**Prerequisites:** [E04](E04.md), [F08](F08.md)  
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
 A[Brief and audience]-->B[Sketch assets]
 B-->C{Raster or vector?}
 C-->D[Choose canvas scale]
 D-->E[Separate layers]
 E-->F[Create numbered frames]
 F-->G[Review legibility and ownership]
~~~

**Text description:** Follow the arrows from brief and starting skills to creation, a clearly measured or visible outcome, feedback, and a review stage before presenting the work.

## 3. New terminology

Asset = picture/sound used in work; raster = pixels; vector = shapes and paths; frame = one animation image; FPS = frames per second; layer = independently editable element; sprite = image used for 2D scene object.

## 4. Guided worked practical

1. Describe an invented 2D learning game called **Sort the Seeds**. The learner drags illustrations into two bins; no real child data or copyrighted art is needed.
2. On paper draw a square 64×64 pixel seed sprite, an 8-frame blink animation, and two labelled bins. Explain why raster sprites can blur when greatly enlarged while vectors can be resized more flexibly.
3. For each asset create a table: name, size, file extension, background/transparency, author/license and role. Example: seed_idle.png, 64×64, transparent, self-drawn.
4. Calculate duration: at 8 FPS, 8 frames last **1 second**; at 4 FPS, 8 frames last **2 seconds**. Explain FPS is playback rate, not a quality guarantee.
5. Sketch a layer stack: Background behind Bin behind Seed behind UI text. Put character and interface labels on separate layers to edit independently.
6. Choose file formats: PNG for pixel art/transparency, SVG for simple scalable icons when tool can handle it, JPG for photographic texture without transparency, WAV/OGG for original sound if legally permitted.
7. Create a contact sheet with frames numbered 01–08. Change only one meaningful part per frame. Compare adjacent poses for consistent placement and size to avoid unwanted jitter.
8. Write alt text and non-colour cues: "Seed moves into labelled Grain bin" rather than green flash alone. Record asset rights, file backups and expected export dimensions.

## 5. Small guided variation

Make 12 frames at 6 FPS. Duration is 2 seconds. Identify one object that should remain on a background layer instead of moving in all 12 frames.

## 6. Independent exercise

Create a complete asset inventory for a fictional health-awareness quiz game with five named assets, format choices, two layers and 10-frame animation at 5 FPS. Produce visual frame storyboard and licensing notes.

**Hand in:** A documented asset/diagram/source project or paper prototype, tested outcomes if available, and accurate status of any skipped software steps.

## 7. Model solution and checks

10 / 5 FPS = 2 seconds. A strong asset inventory identifies authorship or valid license, dimensions, layers, export targets, text labels and accessible feedback; real assets are not inferred from drawings.

## 8. Frequent problems and recovery

Animation jumps → align frames; SVG imported as raster → verify export type; unlicensed image → replace with original or permitted content; text unreadable → improve contrast/size.

## 9. Knowledge checks with answers

Raster is? Pixel grid. Vector is? Mathematical paths. Frames/second for 8 frames in 1 sec? 8. What is a layer? Separate editable element. Can free-to-view image always be reused? No.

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

**Next:** [GMD02](GMD02.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://docs.blender.org/manual/en/latest/;https://www.pencil2d.org/doc/

**Verification note:** The author has not observed a novice executing this lesson. Interface versions, export options and accessibility should be checked in the classroom before awarding practical proficiency.
