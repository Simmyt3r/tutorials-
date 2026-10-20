# GMD-T01: Pencil2D: Draw and Export a Bouncing Ball

**Module ID:** GMD-T01  
**Level/track:** GMD practical software laboratory · Level 4  
**Prerequisites:** [GMD01](GMD01.md), [GMD02](GMD02.md)  
**Tool:** Pencil2D free desktop drawing/animation editor  
**Outcome:** Create one reproducible, originally authored educational asset or game prototype with checkable result.  
**Estimated time:** 3–5 hours  
**Status:** Fully authored Markdown; actual tool execution and independent novice testing still pending.  
**Ethics/access:** No unlicensed media, real child data or invented claims of software tests; low-resource paper alternative below.

## 1. Why the tool matters

Start by showing the result: a small, readable and safely reusable digital artefact. Teach one program at a time. Introduce buttons and terminology before expecting learners to use them without prompts.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[New project]-->B[6 bitmap keyframes]
 B-->C[Playback at 6FPS]
 C-->D[Export animation]
 D-->E[Reopen and review]
~~~

**Text description:** Set up a permitted project, construct the asset or controls, test feedback and export, then reopen output and record faults.

## 3. Concepts in plain language

**Input** is what the learner clicks/draws/types. **Project** is the editable source. **Preview/Play** shows a working view inside an editor. **Export** creates a separate deliverable that must be tested independently. **Evidence** is actually observed behavior, not an anticipated result.

## 4. Follow-along practical

1. Download Pencil2D from official website if your device permits. Find drawing canvas, bitmap layer, Timeline and Play controls; version labels vary.
2. Plan an original 6-frame bouncing ball. At 6 FPS, duration = 6/6 = 1 second. Draw a horizontal ground line on its own background layer.
3. Create frame 1 with ball near top; next frame halfway down; frame 3 near ground; frame 4 squash at contact; frame 5 rises; frame 6 returns high. Use the add keyframe control for each distinct drawing, not one static frame copied forever.
4. Enable onion-skin view if available and use it to keep the ball horizontally centred. Do not introduce copyrighted media or animated strobe effects.
5. Press Play; verify frames appear in intended order and at chosen FPS. If ball jumps sideways, correct pivot/alignment. Save an editable project in a safe folder.
6. Export a permitted animation format, such as GIF or an image sequence if available in installed version. Reopen the export in an independent viewer and check all frames. A still PNG does not prove animation was exported.
7. Provide static frame strip and text description as a reduced-motion option; record actual version and output file instead of guessing what was executed.

## 5. Repeat with changed details

Repeat with 8 frames at 4 FPS; result = 2 seconds. Add a pause pose and describe where it occurs.

## 6. Independent practical assignment

Independently animate a blinking book in 6 frames at 3 FPS, export, supply written alt text, state asset licensing and check output duration.

**Deliver:** Editable source, exported file if produced, screenshot/text test log, expected outcomes, accessibility solution and rights note. Distinguish NOT RUN from PASS.

## 7. Expected output and answer key

Expected duration is 2 seconds. Working project has 6 visible keyframes with a verified exported movie/animated image where software ran.

## 8. Troubleshooting and recovery

Blank drawing → inspect layer/frame. Wrong speed → verify FPS. Export still image only → use animation export. Motion jumps → align contact point.

## 9. Five questions and model answers

What is FPS? Frames/second. 6 frames at 3 FPS? 2 seconds. What is onion skin? Adjacent-frame overlay. Must a project be exported and checked? Yes. Is original artwork safest for licensing? Yes.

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

**Next:** [GMD-T02](GMD-T02.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.pencil2d.org/doc/

**Verification boundary:** Beginner success, device-specific installation and actual builds still require supervised practice and documented evidence.
