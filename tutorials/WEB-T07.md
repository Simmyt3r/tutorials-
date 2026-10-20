# WEB-T07: Create an Interactive React Task List

**Module ID:** WEB-T07  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [UX01](UX01.md), [QAE01](QAE01.md)  
**Practical outcome:** Complete, verify and explain one safe React workflow.  
**Estimated time:** 4–6 hours including independent work  
**Required environment:** React on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A handwritten checklist can show tasks but does not automatically update a count. React displays interface state, then updates the view after state changes.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what React does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare React environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Component | Reusable function that describes interface content |
| State | Information that changes while an interface runs |
| Event handler | Code called after a user action |
| Render | React creating/updating the visible interface |
| Key | Stable identifier used when listing items |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t07-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Install an authorized current Node.js LTS release and use a laptop/desktop with a code editor. The lesson assumes you can run terminal commands; if not, follow the separate foundational lab or an offline simulation.

2. Create a React practice project via Vite: `npm create vite@latest react-tasks -- --template react`, `cd react-tasks`, `npm install`. Use current official React/Vite documentation if the scaffolding prompt changes.

3. Open `src/App.jsx` and replace its contents with:

   ~~~jsx

   import { useState } from 'react'

   const starter = [

     { id: 'a', label: 'Read instructions' },

     { id: 'b', label: 'Complete example' }

   ]

   export default function App() {

     const [done, setDone] = useState([])

     function toggle(id) {

       setDone(old => old.includes(id) ? old.filter(x => x !== id) : [...old, id])

     }

     return <main>

       <h1>Practice checklist</h1>

       <p>{done.length} of {starter.length} finished</p>

       <ul>{starter.map(task => <li key={task.id}>

         <label><input type="checkbox" checked={done.includes(task.id)} onChange={() => toggle(task.id)} /> {task.label}</label>

       </li>)}</ul>

     </main>

   }

   ~~~

4. Run `npm run dev` and open the URL printed by Vite (often localhost port 5173, but use the real output).

5. At first expected count is `0 of 2 finished`. Select first checkbox: count should become `1 of 2 finished`. Select the second: `2 of 2 finished`.

6. Uncheck the first. Expect `1 of 2 finished`. Explain that `setDone` uses an updater function so the new state is based on previous state.

7. Refresh the page. It resets to `0 of 2` because no persistence was implemented. This is a limitation, not a bug to conceal.

8. Use only synthetic task names. Check both checkbox labels can be clicked and reached by keyboard.

9. Run `npm run build`, inspect build output and record PASS/FAIL/NOT RUN. A successful build does not establish accessibility or user acceptance.

10. Write down one future enhancement, such as local storage, but do not claim persistence exists in this lesson.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Add task `Explain a diagram` with stable ID `c`. Expect `0 of 3` before checking items and `3 of 3` only after all are selected.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Build a three-step library registration checklist with meaningful labels, toggles and live completed count. Produce changed-data screenshots only if observed, plus a test matrix for checking/unchecking/refreshed state and a note on limitations.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

A model three-item implementation adds `{ id:'c', label:'Confirm borrowing rules' }` to `starter`. The count derives from `done.length`, not a separate counter that can drift. Refresh resets if persistence is absent.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| Invalid hook call | Wrong React setup or hook location | Keep `useState` inside component and verify dependencies. |
| Nothing changes on click | Handler not wired | Check `onChange` and `checked` are correctly bound. |
| List warning about keys | Missing stable `key` | Use each task's unique ID. |
| Refresh loses state | No persistent storage | Record the limitation; do not claim auto-save. |

Revisit [UX01](UX01.md), [QAE01](QAE01.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

## 11. Transfer mini-project

Imagine a **fictional training centre** adopting this workflow for one small, clearly bounded service. Change names and task values, draw the process, identify one failure that could harm users, state one privacy safeguard, and write two observable acceptance tests. Submit a working artifact when available; otherwise label the work as design-only.

## 12. Assessment rubric (30 marks)

| Criterion | Points | Evidence |
| --- | ---: | --- |
| Accurate tool purpose and vocabulary | 5 | Explains five terms with examples |
| Safe setup and permission boundaries | 5 | Documents device/access and scope |
| Guided workflow | 5 | Reproducible steps with honest run status |
| Independent variation | 5 | Changed inputs, predicted and checked outputs |
| Testing and troubleshooting | 5 | Error case, cause, recovery and evidence |
| Clear, accessible documentation | 5 | Diagram text alternative, privacy and organized files |
| **Total** | **30** | **Suggested written mastery: 24/30** |

**Important:** A paper-only submission can demonstrate conceptual readiness but **cannot** earn a verified practical tool-operation badge. An unsafe exercise fails the essential safety gate regardless of numeric score.

## 13. Five quick questions with answers

1. **Question:** What is state?
   **Answer:** Information that can change and drive the rendered UI.
2. **Question:** Why not mutate the array directly?
   **Answer:** React needs a state update to schedule a new render reliably.
3. **Question:** What is a key for?
   **Answer:** To track list item identity.
4. **Question:** Does refreshing preserve this demo?
   **Answer:** No.
5. **Question:** Does build success mean usable?
   **Answer:** No, interaction and accessibility must be checked.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [UX01](UX01.md), [QAE01](QAE01.md).  
**Next in reverse authoring sequence:** WEB-T06 (see the corresponding tool lab).  
**Official documentation:** https://react.dev/learn  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Trace `done` values [] → ['a'] → ['a','b'] → ['b'] and write displayed counts 0,1,2,1.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
