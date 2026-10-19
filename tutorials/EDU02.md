# EDU02: Sequencing Lessons and Reducing Cognitive Load

**Module ID:** EDU02  
**Track:** EDU · Education technology and instructional design · L4  
**Prerequisites:** EDU01.md, I06.md  
**Learning outcome:** Turn a difficult demonstration into small teach-show-do-check steps with gradual removal of hints.  
**Time:** 2–4 hours plus separate learner review where applicable  
**Tools:** Markdown editor or paper; free office editor if relevant; no paid platform needed.  
**Status:** Authored lesson; independent novice classroom and platform-specific tests remain pending.  
**Privacy:** Use fictional names, synthetic exercise files and properly consented real testing only.

## 1. Why the lesson matters

Turn a difficult demonstration into small teach-show-do-check steps with gradual removal of hints. A quality tutorial is built around what someone can actually demonstrate, not the number of menus a trainer explains.

## 2. Process diagram

~~~mermaid
flowchart TD
 A[One clear objective] --> B[Demonstrate one step]
 B --> C[Guided practice]
 C --> D{Learner can repeat}
 D -->|No| E[Simplify and show again]
 E --> C
 D -->|Yes| F[Independent variation]
 F --> G[Delayed retrieval]
~~~

**Text description:** Read the nodes in arrow order; any branch marked as difficulty returns to an earlier step for clearer instruction before the next independent assessment.

## 3. Vocabulary

Chunk = manageable small action; worked example = tutor model with explanations; cognitive load = mental effort required; fading = gradually removing hints; retrieval practice = recalling or doing again after time passes.

## 4. Guided lesson: follow every step

**Finished example:** Build and retrieve a one-page notice in a local word processor.
1. **0–3 minutes:** Show a cluttered and a clear example. Goal: heading, two bullets, saved copy.
2. **3–7:** Open LibreOffice Writer or an equivalent editor. Type "Reading Day". Select the text and apply a heading style. Explain what a heading is; do not show every menu.
3. **7–12:** Learners type two bullets: "Bring a book" and "Arrive at 10 AM". Pause for a check: is the text readable, and are both bullets visible?
4. **12–17:** Choose File → Save As (or local equivalent). Select a clearly named Practice folder and save as reading-day.odt. Point to the folder name before clicking Save.
5. **17–21:** Close and reopen from Practice; verify the heading and bullets. The learner narrates where the file was stored.
6. **21–26:** Remove prompts. Learner creates market-day.odt with a changed heading and three bullets without copying tutor clicks.
7. **26–30:** Exit check: close and reopen market-day.odt independently. If software cannot be opened, label the activity a paper walkthrough rather than practical completion.
**Design rule:** one instruction on screen at a time; readable labels, text alternative for images, and a keyboard/assistive route.

## 5. Guided variation

Teach a two-item packing checklist. Demonstrate entry one, coach entry two, then ask the learner to save and retrieve the result without prompts. Check that the folder and filename are correct.

**Checkpoint:** Ask what finished output must look like and which part is evidence. Label paper-only demonstrations as simulations.

## 6. Independent assignment

Design a 25-minute class on sorting a four-row spreadsheet by Name without separating names from amounts. Original names: Zainab, Ada, Emeka, Bola. New independent names: Dami, Femi, Chika, Bisi. Specify demonstration, pair practice, independent repetition, verification and offline fallback.

**Deliver:** A saved Markdown lesson/design or paper equivalent, a checkable worked task, an explicit evidence-status note, and an accessible alternative.

## 7. Worked answer and success criteria

Valid sequence: 0–4 show goal, 4–8 demo selecting the whole table, 8–14 learners sort original, 14–21 independent second dataset, 21–25 check rows stayed intact. Sorted second names should be Bisi, Chika, Dami, Femi. Selecting only the names column is an error.

**Verify:** Compare every objective to its matching task and check results against the answer key. Record help given versus independent completion.

## 8. Common problems and repair

Too many unfamiliar menus → split into chunks; learner only watches → require repeated action; text too small → enlarge and provide printed steps; unaffordable app → use a free equivalent or paper simulation.

## 9. Five questions with model answers

1. Why chunk? Less competing information. 2. What is fading? Gradual removal of prompts. 3. Is watching mastery? No. 4. Why change the example? It tests transfer. 5. How do you verify save? Close and reopen.

## 10. Marking rubric

| Criterion | Points |
| --- | ---: |
| Knowledge and accurate explanation | 5 |
| Guided practice or correctly labelled simulation | 5 |
| Independent different-data task | 5 |
| Verifiable output and answer | 5 |
| Troubleshooting and feedback | 5 |
| Inclusive, ethical and clear submission | 5 |
| **Total** | **30** |

Suggested mastery 24/30; simulation does not establish live software competence.

## 11. Offline and inclusion route

Write goals on paper cards, place them in the order of dependencies and rehearse the task with invented examples. Provide large print, text equivalents and choice of oral or written explanations when appropriate. A paper design may demonstrate instructional reasoning **but is not proof of device-operation mastery**.

## 12. Next steps and trustworthy reading

**Next:** [EDU03](EDU03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Further reading:** [CAST UDL Guidelines](https://udlguidelines.cast.org/) and [LibreOffice documentation](https://documentation.libreoffice.org/)

**Author verification:** Content and answer examples are drafted for use. Beginner outcomes, software-version checks, assistive-technology testing and actual course effectiveness are **not yet independently evidenced**.
