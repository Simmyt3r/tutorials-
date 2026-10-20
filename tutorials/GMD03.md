# GMD03: 3D Basics: Objects, Meshes, Transforms, Camera and Lighting

**Module ID:** GMD03  
**Track/level:** GMD · 2D/3D animation and game design · Level 4  
**Prerequisites:** [GMD01](GMD01.md), [F03](F03.md)  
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
 A[3D scene]-->B[Meshes and objects]
 B-->C[Location rotation scale]
 C-->D[Materials and light]
 D-->E[Camera perspective]
 E-->F[Render and verify]
~~~

**Text description:** Follow the arrows from brief and starting skills to creation, a clearly measured or visible outcome, feedback, and a review stage before presenting the work.

## 3. New terminology

Mesh = vertices/edges/faces defining surface; object = scene instance with transforms; XYZ axes = 3D directions; transform = position, rotation and scale; camera = viewpoint; light = simulated illumination; render = image calculated from scene.

## 4. Guided worked practical

1. Start with a paper **cube** drawing showing X, Y, Z axes and label the front/top/side faces. Explain that a 3D object's projected screen size depends on camera view.
2. In Blender if available, choose **File → New → General** to open the standard scene. Identify default Cube, Camera, Light and the Outliner. Record Blender version; keyboard shortcuts may vary by keymap and version.
3. Select Cube. In the Transform panel note location (0,0,0), rotation 0 and scale 1 for an unmodified startup cube. If startup scene differs, add a new cube explicitly and set these values.
4. Move the cube +2 along X via the Transform fields. Rotate 45 degrees about Z and set scale 1 on all axes. This is a numerical reproducible target independent of mouse gestures.
5. Add a second mesh such as UV Sphere. Rename Cube → TrainingCube and sphere → TrainingSphere. Notice mesh data differs from object transform; changing object position does not rewrite all mesh vertices.
6. Position camera so both objects can be seen and add/position a light. Rather than guessing brightness, render a test frame and inspect for clipped or invisible objects.
7. Save the blend project using a practice filename; **render and save an image** if available. The image is not a 3D model export. When sharing an actual model, verify format/license/texture links.
8. Keep total polygon complexity small on weak PCs. If rendering takes too much time, demonstrate composition in solid viewport and label render pending.

## 5. Small guided variation

On paper, a cube translated from origin to X=+2 has not moved its mesh relative coordinates when moved in object mode. Describe difference between object mode and editing vertex positions.

## 6. Independent exercise

Design a 3D icon for a fictional school: one cube and one cylinder, with exact transform table, camera view description, one light, output-file checklist and two likely error cases.

**Hand in:** A documented asset/diagram/source project or paper prototype, tested outcomes if available, and accurate status of any skipped software steps.

## 7. Model solution and checks

A valid design specifies object names, locations, rotations, scales, camera and light, source rights, evidence of actual render if performed, and clear 2D fallback.

## 8. Frequent problems and recovery

Black image → camera/light positioning; object unexpectedly huge → inspect scale; missing texture on another PC → pack/link assets; blurry export → adjust render resolution; low-end GPU → reduce complexity.

## 9. Knowledge checks with answers

XYZ stands for? Three scene axes. What is a mesh? Geometry surface. What changes if move object? Transform location. Does saving .blend export PNG? No. Render needs what? Suitable camera/light/settings.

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

**Next:** [GMD04](GMD04.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://docs.blender.org/manual/en/latest/getting_started/

**Verification note:** The author has not observed a novice executing this lesson. Interface versions, export options and accessibility should be checked in the classroom before awarding practical proficiency.
