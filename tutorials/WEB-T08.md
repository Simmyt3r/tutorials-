# WEB-T08: Style a Responsive Page with Tailwind CSS

**Module ID:** WEB-T08  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [GRA01](GRA01.md), [UX01](UX01.md)  
**Practical outcome:** Complete, verify and explain one safe Tailwind CSS workflow.  
**Estimated time:** 4–6 hours including independent work  
**Required environment:** Tailwind CSS on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

An event notice looks crowded on a phone. Tailwind CSS provides utility classes, small named styling instructions applied directly to HTML elements.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what Tailwind CSS does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare Tailwind CSS environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Utility class | Small single-purpose CSS styling instruction |
| Responsive prefix | Class variation for viewport size |
| Spacing | Room around or inside elements |
| Contrast | Visibility difference between text and background |
| Build plugin | Tool that makes Tailwind classes available in compiled CSS |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t08-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Start with a **local Vite vanilla** practice project (the setup is taught independently in WEB-T06). If that tool lesson is not completed, pair with an instructor or use the offline CSS alternative below. Node and npm must already be available.

2. In an empty practice location use `npm create vite@latest tailwind-notice -- --template vanilla`, `cd tailwind-notice`, then `npm install`. Versions and prompts may change, so verify current official docs if commands differ.

3. Install Tailwind and its Vite integration: `npm install tailwindcss @tailwindcss/vite`.

4. Open `vite.config.js` (or create this file when absent) and configure:

   ~~~js

   import { defineConfig } from 'vite'
   import tailwindcss from '@tailwindcss/vite'
   export default defineConfig({ plugins: [tailwindcss()] })

   ~~~

5. Replace `src/style.css` (or the CSS file imported by `main.js`) with `@import "tailwindcss";`. Then **replace the starter `src/main.js`** with only `import "./style.css";`. This deliberately removes the default Vite demo code that normally writes into `#app`; otherwise it could overwrite the new static card or fail if `#app` was removed.

6. Put this accessible practice card in `index.html` body (preserve the Vite entry script):

   ~~~html

   <main class="mx-auto max-w-3xl p-4 sm:p-8">
     <section class="rounded-xl border border-slate-300 bg-white p-5 shadow-sm">
       <h1 class="text-2xl font-bold text-slate-950 sm:text-3xl">Community Workshop</h1>
       <p class="mt-3 text-base leading-7 text-slate-800">Free beginner ICT practice, Friday 10:00.</p>
       <a class="mt-4 inline-block rounded bg-blue-700 px-4 py-3 font-semibold text-white focus-visible:outline-4 focus-visible:outline-offset-2" href="mailto:training@example.invalid">Contact organizer</a>
     </section>
   </main>

   ~~~

7. Run `npm run dev`, open the local address shown in the terminal. Shrink the browser viewport: padding and heading font size should adapt where the `sm:` breakpoint applies.

8. Tab to the contact link; check visible focus. Check readable contrast and zoom to 200%. Do not assume framework defaults make an inaccessible design accessible.

9. Run `npm run build` and inspect any build failures. Save a screenshot only if the project was actually rendered and redact private file paths.

10. Explain why production code should use a reproducible dependency lockfile and audited dependencies; classes copied from unknown third-party snippets need review.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Create two cards with consistent spacing and a `grid gap-4 sm:grid-cols-2` container. Confirm one column on a narrow view and two on a larger supported view.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Design an accessible fictional clinic-information notice containing operating hours and a contact link but **no patient data**, with mobile-first spacing, a clear `<h1>`, keyboard-visible focus and a 30-point observation record.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

A passing layout uses semantic headings, readable text and clear focus. `sm:` applies at a configured responsive threshold, not necessarily every phone; test at multiple widths rather than describing specific devices as guarantees.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| Classes have no effect | Tailwind not imported or plugin missing | Check Vite config and `@import "tailwindcss";`. |
| Page blank | HTML replaced required script | Restore `<script type="module" src="/src/main.js"></script>` from the Vite template. |
| Text difficult to read | Poor color or sizing | Increase contrast, line height and sensible font sizes. |
| Works only on wide screen | Not mobile-first | Review base utilities and viewport tests. |

Revisit [GRA01](GRA01.md), [UX01](UX01.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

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

1. **Question:** What is `p-4`?
   **Answer:** A padding utility.
2. **Question:** What does `sm:` mean?
   **Answer:** Apply that utility at the configured small breakpoint and larger.
3. **Question:** Can CSS replace semantic HTML?
   **Answer:** No.
4. **Question:** What does a build test?
   **Answer:** Whether the toolchain can produce files, not whether all UI needs are met.
5. **Question:** Why check keyboard focus?
   **Answer:** Keyboard users must know which control is active.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [GRA01](GRA01.md), [UX01](UX01.md).  
**Next in reverse authoring sequence:** WEB-T07 (see the corresponding tool lab).  
**Official documentation:** https://tailwindcss.com/docs/installation/using-vite  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Draw a single card on a phone and two cards on a desktop. Label intended gap, heading, reading order and keyboard focus.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
