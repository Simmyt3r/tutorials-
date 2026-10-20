# WEB-T06: Run and Build a Vanilla JavaScript Site with Vite

**Module ID:** WEB-T06  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [I05](I05.md), [QAE01](QAE01.md)  
**Practical outcome:** Complete, verify and explain one safe Vite workflow.  
**Estimated time:** 3–5 hours including independent work  
**Required environment:** Vite on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A beginner has an HTML page and wants a repeatable way to run a local dev server and produce shareable build files. Vite helps with both without requiring React.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what Vite does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare Vite environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Dev server | Local program serving files during editing |
| Scaffold | Starter set of project files |
| Dependency | Package a project needs |
| Build output | Generated files suitable for supported hosting |
| Port | Number identifying a service on a device |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t06-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Confirm Node.js and npm are installed on an approved machine: `node --version` and `npm --version`. If absent, follow current Node installation instructions or use a paper exercise.

2. Open a terminal in a safe practice folder, then run `npm create vite@latest notice-lab -- --template vanilla`. Review the prompt/permissions before accepting.

3. Run `cd notice-lab` and `npm install`. The tool reads `package.json` and creates `node_modules`; do not commit `node_modules`.

4. In the vanilla Vite starter, the visible content is normally inserted by `src/main.js`, **not written as a heading directly in `index.html`**. Keep `index.html`'s `<div id="app"></div>` and module script. Replace `src/main.js` with:

   ~~~js
   import './style.css'
   document.querySelector('#app').innerHTML = `
     <main>
       <h1>Training Notice</h1>
       <p>Today we practise web tools.</p>
     </main>
   `
   ~~~

5. Run `npm run dev` and open the local HTTP URL printed by Vite. Do not assume it will use a particular port if one is busy.

6. Edit the paragraph in `src/main.js` to `Tomorrow we practise independently.` Save the file and observe whether the browser updates via hot reload.

7. Use keyboard navigation and responsive browser widths to verify heading order and legibility. Record exact observations.

8. Stop development mode with Ctrl+C. Run `npm run build` and inspect the generated output directory, normally `dist/` for the vanilla starter; verify actual build configuration.

9. Run `npm run preview` to preview the production build locally when available. Compare text with the development result; this is still local verification, not deployment.

10. Add a README with install, dev, build, preview, expected screen and observed tests. Keep `package-lock.json` so installations can reproduce chosen package versions.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Add an ordered list of three workshop activities and verify it remains readable with JavaScript disabled (provided the markup is static HTML).

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Make a fictional school announcement page using Vite vanilla, build it and write a test matrix checking heading, link, mobile width, preview mode and one intentional typo correction.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

The expected build completes without errors, and the generated HTML assets are available in the configured output folder. Development hot reload differs from publishing online; only an actual observed URL can prove a deployment.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| npm not recognized | Node/npm not available in PATH | Check approved installation and restart terminal. |
| Dev URL not opening | Wrong host/port or server stopped | Use the exact URL logged by the process. |
| Build missing module | Broken import/dependency | Read the error and fix only your practice project. |
| Old output in preview | Build not rerun after edit | Run `npm run build` before preview. |

Revisit [I05](I05.md), [QAE01](QAE01.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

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

1. **Question:** Why use `npm install`?
   **Answer:** To install dependencies defined by the project.
2. **Question:** What does `npm run dev` do?
   **Answer:** Starts local development serving.
3. **Question:** Is `dist/` always the folder?
   **Answer:** No; it can be configured, though it is a common default.
4. **Question:** Why preview a build?
   **Answer:** To check generated output, not just the dev server.
5. **Question:** Does Vite publish to the internet automatically?
   **Answer:** No.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [I05](I05.md), [QAE01](QAE01.md).  
**Next in reverse authoring sequence:** WEB-T05 (see the corresponding tool lab).  
**Official documentation:** https://vite.dev/guide/  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Sketch source `index.html` → Vite development preview → build → output folder → hosting as a separate later step. Circle which is public (none until deployed).

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
