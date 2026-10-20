# GMD-T05: Unity: Inspect a 2D Scene, Test Controls and Export Carefully

**Module ID:** GMD-T05  
**Level/track:** GMD practical software laboratory · Level 4  
**Prerequisites:** [GMD03](GMD03.md), [GMD04](GMD04.md)  
**Tool:** Unity Hub and Unity Editor, hardware/seat/license conditions apply; optional and resource-heavy  
**Outcome:** Create one reproducible, originally authored educational asset or game prototype with checkable result.  
**Estimated time:** 3–5 hours  
**Status:** Fully authored Markdown; actual tool execution and independent novice testing still pending.  
**Ethics/access:** No unlicensed media, real child data or invented claims of software tests; low-resource paper alternative below.

## 1. Why the tool matters

Start by showing the result: a small, readable and safely reusable digital artefact. Teach one program at a time. Introduce buttons and terminology before expecting learners to use them without prompts.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[License and hardware check]-->B[Local 2D project]
 B-->C[Hierarchy and UI objects]
 C-->D[Play-mode test]
 D-->E[Target build]
 E-->F[Fresh launch check]
~~~

**Text description:** Set up a permitted project, construct the asset or controls, test feedback and export, then reopen output and record faults.

## 3. Concepts in plain language

**Input** is what the learner clicks/draws/types. **Project** is the editable source. **Preview/Play** shows a working view inside an editor. **Export** creates a separate deliverable that must be tested independently. **Evidence** is actually observed behavior, not an anticipated result.

## 4. Follow-along practical

1. Check latest official Unity license/eligibility and minimum hardware before installing anything. Free-to-learn does not mean every commercial use or organization is automatically entitled.
2. In Unity Hub, install an authorized compatible editor version and start a local 2D project named LearningScene. Do not add costly asset store packages or hosted services for a beginner lab.
3. Locate the Hierarchy, Scene view, Game view, Inspector, Project window and Console. Describe each one with a simple sentence and identify the current scene in the project.
4. Add one sprite GameObject and name it PracticeSquare. In Inspector set Transform position to (0,0,0) and scale (1,1,1). Confirm visibility and a suitable orthographic camera position.
5. Add a Canvas with title text and two clearly labelled buttons, arranged for readable desktop/touch controls. This step creates UI layout; it does not implement scoring logic.
6. Enter Play mode and inspect the rendered Game view. Write exactly what is interactive and what is decorative. If buttons have no handlers, report that clicks do not yet change quiz state.
7. Outline an honest future script: when a correct answer is chosen, set resolved once, increment score by one; restart resets state; text feedback reports result. Do not claim implementation if script absent.
8. For a permitted build, check Build Profiles/Build Settings, installed target support, render pipeline and licensing. Produce a disposable desktop build and launch it. An Android APK cannot be claimed from a desktop-only build.
9. Save project, sample screenshot without personal data, known limitations and a no-purchase alternative (Godot or paper scene sketch) for low-end computers.

## 5. Repeat with changed details

Add a second sprite and show object hierarchy with transform table. Explain difference between Play mode in Editor and running exported app.

## 6. Independent practical assignment

Design a 2D scene for a two-choice school quiz, with text layout, hierarchy, a scoring pseudocode plan, hardware/license assessment and actual vs planned build record.

**Deliver:** Editable source, exported file if produced, screenshot/text test log, expected outcomes, accessibility solution and rights note. Distinguish NOT RUN from PASS.

## 7. Expected output and answer key

Correct solution separates scene design, gameplay code and export. A blank button with no script is not a functional quiz even if it looks polished.

## 8. Troubleshooting and recovery

Editor freezes → reduce assets or use Godot. Scene invisible → camera and Canvas. Build blocked → inspect target module. License unclear → review official current terms before distribution.

## 9. Five questions and model answers

GameObject is? Component container. Which view for editing? Scene. Does Play equal packaged game? No. Is Unity always free for every business? No. Why test export? Runtime differs.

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

**Next:** [GOV01](GOV01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.unity3d.com/Manual/index.html

**Verification boundary:** Beginner success, device-specific installation and actual builds still require supervised practice and documented evidence.
