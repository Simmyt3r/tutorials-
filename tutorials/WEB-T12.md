# WEB-T12: Test an HTTP API with curl

**Module ID:** WEB-T12  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [NET01](NET01.md), [QAE01](QAE01.md)  
**Practical outcome:** Complete, verify and explain one safe curl workflow.  
**Estimated time:** 3–4 hours including independent work  
**Required environment:** curl on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A student portal shows an error. Is the problem the browser, the request or the server? An HTTP client makes the exchange inspectable. This lesson uses only an API you start locally or have explicit permission to test.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what curl does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare curl environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| HTTP | Protocol by which a client asks a server for resources |
| GET | Method for reading a resource |
| POST | Method commonly used to submit data |
| Status code | Number describing response result |
| JSON | Text format for structured data |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t12-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Use a computer terminal (Windows PowerShell, macOS Terminal or Linux shell). Check `curl --version`; in PowerShell use `curl.exe` to avoid aliases on older Windows systems.

2. Create a local mock server with Python 3. Save `api.py` in an empty practice folder:

   ~~~python

   from http.server import BaseHTTPRequestHandler, HTTPServer

   import json

   class Handler(BaseHTTPRequestHandler):

       def do_GET(self):

           if self.path == '/health':

               body=json.dumps({'status':'ok'}).encode()

               self.send_response(200)

           else:

               body=json.dumps({'error':'not found'}).encode()

               self.send_response(404)

           self.send_header('Content-Type','application/json')

           self.send_header('Content-Length',str(len(body)))

           self.end_headers(); self.wfile.write(body)

   HTTPServer(('127.0.0.1',8765),Handler).serve_forever()

   ~~~

3. Run `python api.py` (or `py api.py` on an installed Windows launcher). Leave this terminal open. The server listens only on your local computer, port 8765.

4. In a second terminal enter `curl -i http://127.0.0.1:8765/health`. Confirm HTTP 200 and a JSON body containing `"status": "ok"`. Copy observed status and body to a test log.

5. Request an invalid path: `curl -i http://127.0.0.1:8765/missing`. Expected HTTP 404 and JSON error. Record what actually appears.

6. Compare the two requests: scheme `http`, host `127.0.0.1`, port `8765`, path `/health` or `/missing`. Explain which piece chooses the route.

7. Try `curl -I http://127.0.0.1:8765/health`. This tiny server does not implement HEAD explicitly, so a 501 response is possible and is an expected limitation of the example, not evidence that GET failed.

8. Stop your own practice server using Ctrl+C in its terminal. Verify that repeating the GET now fails to connect, rather than pretending it should return JSON.

9. Write a two-row test matrix with request, expected status/body, observed status/body, environment and PASS/FAIL/NOT RUN. Do not publish real authentication headers or tokens.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Change the valid endpoint from `/health` to `/ready`. Update and restart the mock server. Demonstrate that `/ready` succeeds while `/health` now returns 404.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Document four read-only tests for a tiny local library catalogue: `/health` should be 200; `/unknown` should be 404; unsupported HEAD should have a documented outcome; after shutdown connection should fail. Run locally or label every step NOT RUN if using a printed transcript.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

The baseline output contains status 200 for `/health`, 404 for `/missing`, likely 501 for unsupported HEAD and connection failure after stopping. Status/body assertions must be based on actual output if executed.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| Connection refused | Server not started or wrong port | Confirm the local process and exact port. |
| Command not found | curl missing or PATH issue | Use `curl.exe` on Windows or permitted alternative; do not install unsanctioned software. |
| Unexpected 501 on HEAD | Demo implements GET only | Describe method difference; do not mark GET broken. |
| Sensitive header in screenshot | Private token copied | Redact and revoke exposed credentials. |

Revisit [NET01](NET01.md), [QAE01](QAE01.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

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

1. **Question:** What does HTTP 200 mean?
   **Answer:** The server reported successful handling of the request.
2. **Question:** What is 404?
   **Answer:** The requested resource/route was not found.
3. **Question:** Is 200 proof that data is correct?
   **Answer:** No, inspect the response body and business expectation.
4. **Question:** What does `-i` show?
   **Answer:** Response headers together with body.
5. **Question:** What is safe to test?
   **Answer:** Only local or explicitly authorized endpoints.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [NET01](NET01.md), [QAE01](QAE01.md).  
**Next in reverse authoring sequence:** WEB-T11 (see the corresponding tool lab).  
**Official documentation:** https://curl.se/docs/manual.html  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

With no computer, label each response in this mock log: `/health` 200, `/nope` 404, `POST /health` 501, stopped server connection failure.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
