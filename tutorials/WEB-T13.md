# WEB-T13: Deploy a Static Website to Vercel Safely

**Module ID:** WEB-T13  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [NET03](NET03.md), [NET05](NET05.md)  
**Practical outcome:** Complete, verify and explain one safe Vercel workflow.  
**Estimated time:** 3–5 hours including independent work  
**Required environment:** Vercel on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A small shop has a local HTML page but customers cannot open it. Deployment places an approved build on a public address. A successful upload is not the same as a usable or secure release.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what Vercel does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare Vercel environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Deploy | Make a tested build available online |
| Production | The version visitors can reach |
| Build | Generated files prepared for hosting |
| Domain | Human-readable address for a website |
| Rollback | Return to a previously working release |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t13-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Create a folder named `practice-shop` on a computer. Put the following two files inside; replace no real business website.

2. Save `index.html` with the following valid minimal page:

   ~~~html

   <!doctype html>

   <html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Practice Shop</title></head>

   <body><main><h1>Practice Shop</h1><p>Open Monday to Friday.</p><a href="mailto:hello@example.invalid">Contact example</a></main></body></html>

   ~~~

3. Open `index.html` locally. Confirm heading, contact label and mobile viewport; the `.invalid` address is deliberately unusable and must be replaced before a real release.

4. Create a new GitHub repository containing this practice folder. Commit `index.html` and a README that explains the imaginary business. Never commit `.env`, tokens, password files or customer data.

5. Sign in to Vercel using an account you are authorized to use. Check the platform's current account limits and pricing before you deploy; free-plan features and Git integration rules can change.

6. Use **Add New → Project → Import Git Repository** (wording may vary). Select only the practice repository. For an HTML-only root, choose the plain static/Other framework setting if prompted, set root directory to the folder containing `index.html`, and use no secrets or environment variables.

7. Review the preview/build settings, then deploy. Record the actual assigned preview or production URL only after deployment succeeds. Do not assume a guessed URL exists.

8. Open the generated URL on desktop and phone or use browser responsive mode. Check the heading, a navigation action and the contact link. Mark each PASS/FAIL/NOT RUN with observed evidence.

9. Change the opening message to `Practice Shop: new opening times` in a new Git commit. Observe whether Vercel creates a new deployment; compare its commit to the prior one.

10. If a release fails, inspect deployment logs and the selected root directory. Redeploy a known-good previous build or follow Vercel's current rollback procedure only on a site you control. Confirm what version is actually public.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Change the shop name to `Training Print Desk` and add a clearly labelled opening-hours list. Check that the deployed HTML changes and screen-reader headings remain ordered.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Publish a fictional community-event information page with one `<h1>`, a two-item agenda, a readable contact method and a privacy note. Provide the repository path, actual deployed URL if run, revision commit, device-test checklist and a rollback plan. A paper deployment plan must be labelled NOT RUN.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

The hosted page must actually load by HTTPS, show the event details from the committed file, have exactly one meaningful main heading and pass at least three manual checks. An invalid root-directory setting is a build/configuration problem, not proof that the HTML itself failed.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| Build succeeds but page is 404 | Wrong output/root directory | Inspect the location of `index.html`, deployment settings and logs. |
| Secret shown in repository | Tracked configuration file | Stop release, remove exposure, rotate affected secrets and report incident. |
| Old page still visible | Wrong URL or revision, possible cache | Compare deployment commit and exact URL before changing cache settings. |
| Site unresponsive on phone | Missing responsive layout | Test viewport and adjust CSS; see foundational HTML/CSS plan. |

Revisit [NET03](NET03.md), [NET05](NET05.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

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

1. **Question:** What is a deployment?
   **Answer:** Publishing a verified build to a host.
2. **Question:** Is a preview URL proof of production readiness?
   **Answer:** No; it is a testing location.
3. **Question:** What should you do with a leaked API key?
   **Answer:** Rotate it and report exposure; deleting a commit alone is insufficient.
4. **Question:** Why test the public URL?
   **Answer:** Local files and hosted paths behave differently.
5. **Question:** What is a rollback?
   **Answer:** Restoring an earlier known-good release.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [NET03](NET03.md), [NET05](NET05.md).  
**Next in reverse authoring sequence:** WEB-T12 (see the corresponding tool lab).  
**Official documentation:** https://vercel.com/docs/deployments/overview  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Draw four boxes: local `index.html` → GitHub commit → Vercel build → browser check. Write PASS/FAIL/NOT RUN next to three imagined tests.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
