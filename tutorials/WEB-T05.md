# WEB-T05: Use Node.js and npm for a Reproducible Mini-project

**Module ID:** WEB-T05  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [I05](I05.md), [NET02](NET02.md)  
**Practical outcome:** Complete, verify and explain one safe Node.js and npm workflow.  
**Estimated time:** 4–5 hours including independent work  
**Required environment:** Node.js and npm on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A club wants to total fictional donations using a small script. Node.js runs JavaScript outside the browser, while npm manages project packages and scripts.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what Node.js and npm does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare Node.js and npm environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Runtime | Program executing code outside the browser |
| Package | Reusable code distributed to projects |
| package.json | Project metadata and npm task definitions |
| Lockfile | Recorded resolved dependency versions |
| Exit code | Result value that can signal success or failure |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t05-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Use a supported Node.js LTS installation from an approved source. Check `node --version` and `npm --version` before writing code.

2. Create a folder `node-budget-practice` and run `npm init -y` inside. Open the generated `package.json` and identify `name`, `version` and `scripts`.

3. Create `total.js`:

   ~~~js

   const amounts = [1200, 800, 500]

   const sum = amounts.reduce((total, value) => total + value, 0)

   console.log(`Total fictional donations: NGN ${sum}`)

   if (sum !== 2500) process.exitCode = 1

   ~~~

4. Run `node total.js`. Expected output: `Total fictional donations: NGN 2500`. This is synthetic practice data, not a payment ledger.

5. Add a valid npm script in `package.json`, for example under `scripts`: `"start": "node total.js"`. Take care with commas and double quotes in JSON.

6. Run `npm run start`. Compare the output with direct Node execution.

7. Change 500 to 600; expected sum becomes 2600, and the sample's fixed `sum !== 2500` assertion deliberately marks a failing condition. Explain why an updated independent requirement should change its test expectation too.

8. Restore sample amounts; verify a successful zero exit status using your terminal's documented method. Record PASS/FAIL/NOT RUN rather than claiming the tool was executed when it was not.

9. Add `.gitignore` with `node_modules/`, `.env` and log files. Do not publish tokens or local dependency folders.

10. Write a README listing the Node version actually used, how to run the script, expected output and why fixed-value checks need to match task requirements.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Use fictional figures `[950, 1050, 500]`; the sum is still 2500. Explain why equal total does not imply equal individual entries.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Create `expenses.js` that totals four fictional office supply amounts 300, 600, 150, 450, prints `NGN 1500`, and exits nonzero when computed sum differs from expected. Add a working npm script and record observed output.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

The independent sum is 300 + 600 + 150 + 450 = 1500. One acceptable check is `if (sum !== 1500) process.exitCode = 1` with `console.log('NGN ' + sum)`.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| Unexpected token in package.json | Invalid JSON comma/quotes | Restore valid JSON and rerun. |
| Cannot find module | Wrong path or missing package | Check filename and local dependencies; do not blindly install unknown packages. |
| Old amount displayed | Unsaved file or wrong working directory | Save and verify `pwd`/current path. |
| Secret committed | Missing ignore or already tracked file | Stop, remove tracked secret and rotate affected credentials. |

Revisit [I05](I05.md), [NET02](NET02.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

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

1. **Question:** What runs `total.js`?
   **Answer:** The Node.js runtime.
2. **Question:** What does npm run start do?
   **Answer:** Executes the named script in package.json.
3. **Question:** What is a lockfile for?
   **Answer:** Recording resolved package versions and dependency graph.
4. **Question:** Why exclude node_modules?
   **Answer:** Dependencies can be regenerated; repository stays smaller.
5. **Question:** Is the fictional sum a real account?
   **Answer:** No.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [I05](I05.md), [NET02](NET02.md).  
**Next in reverse authoring sequence:** WEB-T04 (see the corresponding tool lab).  
**Official documentation:** https://nodejs.org/en/learn/getting-started/introduction-to-nodejs  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Calculate 1200 + 800 + 500 and then 300 + 600 + 150 + 450 without a device; circle expected printed totals.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
