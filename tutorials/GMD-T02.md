# GMD-T02: Blender: Create and Render a Simple 3D Badge

**Module ID:** GMD-T02  
**Level/track:** GMD practical software laboratory · Level 4  
**Prerequisites:** [GMD03](GMD03.md), [F08](F08.md)  
**Tool:** Blender 3D editor (free, but device hardware dependent)  
**Outcome:** Create one reproducible, originally authored educational asset or game prototype with checkable result.  
**Estimated time:** 3–5 hours  
**Status:** Fully authored Markdown; actual tool execution and independent novice testing still pending.  
**Ethics/access:** No unlicensed media, real child data or invented claims of software tests; low-resource paper alternative below.

## 1. Why the tool matters

Start by showing the result: a small, readable and safely reusable digital artefact. Teach one program at a time. Introduce buttons and terminology before expecting learners to use them without prompts.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[New scene]-->B[Mesh and transforms]
 B-->C[Material light camera]
 C-->D[Render]
 D-->E[Reopen image and source]
~~~

**Text description:** Set up a permitted project, construct the asset or controls, test feedback and export, then reopen output and record faults.

## 3. Concepts in plain language

**Input** is what the learner clicks/draws/types. **Project** is the editable source. **Preview/Play** shows a working view inside an editor. **Export** creates a separate deliverable that must be tested independently. **Evidence** is actually observed behavior, not an anticipated result.

## 4. Follow-along practical

1. Install Blender from an official source only on a supported device. On a low-spec computer, plan on paper instead of claiming a render ran.
2. Choose File → New → General. Identify 3D Viewport, Outliner, Inspector/Properties, Cube, Camera and Light. Record version and verify actual startup scene.
3. Select cube; rename PracticeBadge. Set location (0,0,0), rotation (0,0,0), and scale (2,2,0.2) to form a wide shallow badge. Confirm the actual dimensions shown; mesh and object transform are different.
4. Add a second mesh object (for example a small cylinder) called BadgeMark. Position it just above the front face and ensure it is visible from the camera.
5. Assign a simple material to each mesh and position camera and one light to frame both objects. Material colour in solid viewport may differ from rendered output.
6. Set conservative render resolution/samples appropriate to the hardware. Choose Render → Render Image. Inspect cropped shapes, overexposure and shadows.
7. Save rendered image if actual render completed. Save editable source project as practice_badge.blend and reopen it to verify both objects and camera. Do not call a saved PNG an editable 3D model.
8. Document actual render time only if measured, file attribution, and an accessible text description of the badge.

## 5. Repeat with changed details

Change width scale from 2 to 1.5; explain why camera framing may change while camera stays in place.

## 6. Independent practical assignment

Make a separate two-object badge and deliver transform table, material choices, one light/camera view, executed render if possible and verification sheet.

**Deliver:** Editable source, exported file if produced, screenshot/text test log, expected outcomes, accessibility solution and rights note. Distinguish NOT RUN from PASS.

## 7. Expected output and answer key

Successful model lists object names and scale; evidence includes actual image if rendered and source project if saved. Paper plan is theory only.

## 8. Troubleshooting and recovery

Black render → check light/camera. Missing object → Outliner visibility. Unusable laptop → lower resolution or alternate paper route. Missing textures → pack/attribute.

## 9. Five questions and model answers

What is a mesh? Vertices/edges/faces. What frames render? Camera. Does blend file store scene? Yes. Is PNG a 3D object file? No. Can low-powered PC use paper? Yes.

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

**Next:** [GMD-T03](GMD-T03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.blender.org/manual/en/latest/getting_started/

**Verification boundary:** Beginner success, device-specific installation and actual builds still require supervised practice and documented evidence.
