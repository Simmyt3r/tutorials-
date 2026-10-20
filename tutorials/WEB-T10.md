# WEB-T10: Build and Validate a Simple PHP Form

**Module ID:** WEB-T10  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [I05](I05.md), [QAE01](QAE01.md)  
**Practical outcome:** Complete, verify and explain one safe PHP workflow.  
**Estimated time:** 4–5 hours including independent work  
**Required environment:** PHP on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A print shop wants visitors to enter a job title and select a copy count. PHP can process form data on a server; HTML output must be escaped to avoid treating arbitrary user input as code.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what PHP does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare PHP environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Server-side code | Code executed on the server rather than visitor's browser |
| POST | HTTP method used to send form fields |
| Validation | Checking whether input meets rules |
| Escaping | Making text safe for an HTML output context |
| Localhost | Your own device's network address |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t10-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Use an approved PHP 8+ installation on a computer. In a terminal run `php -v`. The bundled PHP web server is for local development, not public production hosting.

2. Create a folder `php-order-lab`, then create `index.php` with the complete example below:

   ~~~php

   <?php
   $title = trim((string) ($_POST['title'] ?? ''));
   $copies = filter_var($_POST['copies'] ?? null, FILTER_VALIDATE_INT,
       ['options' => ['min_range' => 1, 'max_range' => 50]]);
   $submitted = $_SERVER['REQUEST_METHOD'] === 'POST';
   $valid = $submitted && $title !== '' && mb_strlen($title) <= 40 && $copies !== false && $copies !== null;
   ?>
   <!doctype html><html lang="en"><head><meta charset="utf-8"><title>Practice Print Order</title></head>
   <body><main><h1>Practice Print Order</h1>
   <form method="post"><label>Job title <input name="title" maxlength="40" required></label>
   <label>Copies <input name="copies" type="number" min="1" max="50" required></label>
   <button type="submit">Check order</button></form>
   <?php if ($submitted): ?>
   <p role="status"><?php if ($valid): ?>Order checked: <?= htmlspecialchars($title, ENT_QUOTES, 'UTF-8') ?>; copies: <?= (int) $copies ?>
   <?php else: ?>Please enter a title and 1–50 whole-number copies.<?php endif; ?></p>
   <?php endif; ?></main></body></html>

   ~~~

3. If `mb_strlen` is unavailable because the optional mbstring extension is missing, use `strlen` for an ASCII-only teaching version, noting that it counts bytes rather than user-perceived characters. Do not silently misrepresent multilingual length validation.

4. From the folder run `php -S 127.0.0.1:8000`. Open `http://127.0.0.1:8000/` only on your own machine.

5. Enter `Course Notes`, copies `3`, then submit. Expected visible message: `Order checked: Course Notes; copies: 3`.

6. Try copies `0`, `51` and a blank title. Browser validation may prevent submission; also explain that malicious clients can bypass browser checks, so PHP's own validation remains essential.

7. Try the synthetic title `<script>alert(1)</script>` using a client able to submit it. The output must display it as text, not execute as script; do not paste this test into other people's sites.

8. Stop the local server with Ctrl+C. Document which cases were actually observed and which are expected only.

9. Describe the next production requirements: CSRF protection, persistence, authentication if needed, rate limits, secure hosting, error handling and consent. The example does not implement them.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Add a `category` dropdown with two allowed values `Print` and `Bind`. Validate the allowed values server-side before displaying them.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Create a fictional tutoring booking checker: `topic` (1–40 characters) and `sessions` (integer 1–8). Provide a working or explicitly unrun PHP file, four boundary tests and a note on escaping and missing production controls.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

A passing 1–8 input is accepted, while 0, 9, empty or invalid integer is rejected server-side. HTML output must use `htmlspecialchars(..., ENT_QUOTES, 'UTF-8')` for user-controlled text.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| php command not found | PHP unavailable | Follow institution-approved install or paper trace. |
| Address already in use | Port 8000 occupied | Use another unoccupied localhost port. |
| mb_strlen undefined | mbstring absent | Enable approved extension or use ASCII-only byte-count fallback. |
| HTML injection risk | Raw input printed | Escape output; validation alone is not sufficient. |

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

1. **Question:** Where does PHP run?
   **Answer:** On the server.
2. **Question:** Is client-side `required` enough?
   **Answer:** No; server-side validation is mandatory.
3. **Question:** Why escape HTML?
   **Answer:** To prevent input becoming markup or executable script.
4. **Question:** Does this demo process payments?
   **Answer:** No, it only checks practice values.
5. **Question:** Is the built-in PHP server production-ready?
   **Answer:** No; it is development-only.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [I05](I05.md), [QAE01](QAE01.md).  
**Next in reverse authoring sequence:** WEB-T09 (see the corresponding tool lab).  
**Official documentation:** https://www.php.net/manual/en/features.commandline.webserver.php  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Create a table for copies 0, 3, 51, 1. Label accepted/rejected and explain why a submitted title needs output escaping.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
