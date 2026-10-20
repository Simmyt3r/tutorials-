# WEB-T09: Start a Small Flask JSON Service

**Module ID:** WEB-T09  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [NET01](NET01.md), [QAE01](QAE01.md)  
**Practical outcome:** Complete, verify and explain one safe Flask workflow.  
**Estimated time:** 4–6 hours including independent work  
**Required environment:** Flask on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A school tool needs a server that gives a health result and a small list of fictional course topics. Flask maps paths to Python functions and can return JSON to a browser or test client.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what Flask does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare Flask environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Framework | Reusable tools for building an application |
| Route | URL path mapped to a handler |
| JSON response | Structured data returned over HTTP |
| Virtual environment | Project-isolated Python packages |
| Development server | Local testing server, not a hardened public service |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t09-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Install Python 3 from an approved source and check `python --version` (Windows may use `py --version`). Work in a fresh folder `flask-lab`.

2. Create a virtual environment with `python -m venv .venv`. Activate on Windows PowerShell using `.venv\Scripts\Activate.ps1` where scripts are permitted; on macOS/Linux use `source .venv/bin/activate`. You may instead call `.venv`'s Python executable directly when activation is restricted.

3. Install Flask with `python -m pip install flask` inside the active environment. Save installed versions with `python -m pip freeze > requirements.txt`. Never commit the `.venv` folder.

4. Save this file as `app.py`:

   ~~~python

   from flask import Flask, jsonify

   app = Flask(__name__)

   TOPICS = [{'id': 1, 'name': 'HTML'}, {'id': 2, 'name': 'CSS'}]

   @app.get('/health')

   def health():

       return jsonify(status='ok')

   @app.get('/topics')

   def topics():

       return jsonify(TOPICS)

   ~~~

5. Run locally using `python -m flask --app app run --host 127.0.0.1 --port 5000`. Leave this terminal open.

6. Open `http://127.0.0.1:5000/health`. Expected JSON `{"status":"ok"}` (spacing may differ). Then open `/topics`; expected two fictional topics.

7. Try `/unknown`; the Flask development server should respond 404. Record actual status only if checked.

8. Write an optional small test using Flask's built-in test client:

   ~~~python

   from app import app

   with app.test_client() as client:

       response = client.get('/health')

       assert response.status_code == 200

       assert response.get_json() == {'status': 'ok'}

   ~~~

9. Stop Flask using Ctrl+C. Never expose `--debug` in a publicly reachable environment or rely on the dev server for deployment.

10. Write a short README describing installation, local URLs, route names and known limitations: no database, no login, no persistence, no public hosting and no claim of production security.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Add `/count` returning `{"total": 2}`. Change the list to include `JavaScript`, then update expected count to `3` and repeat the test.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Create `/resources` returning three invented learning resources with `id` and `title`. Add `/health`, one automated test, a 404 check and a reproducible setup README. Keep the server bound to localhost.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

An acceptable `resources()` route returns `jsonify([{'id':1,'title':'Keyboard Basics'}, ...])`. A valid independent test asserts status 200 and a list of exactly three records; a missing path is expected to be 404.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| No module named flask | Wrong interpreter/environment | Install Flask in the project environment and verify `python -m pip --version`. |
| Port already in use | Existing local service | Select an unused localhost port. |
| 404 on /topics | Typo in route or URL | Check route spelling and trailing path. |
| Debug exposed publicly | Unsafe server setting | Stop server; bind to loopback and use production deployment guidance separately. |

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

1. **Question:** What is a route?
   **Answer:** A path connected to a Python handler.
2. **Question:** Why a virtual environment?
   **Answer:** Keeps project dependencies isolated.
3. **Question:** What is returned by `jsonify`?
   **Answer:** An HTTP response with JSON data.
4. **Question:** Does `app.run` make a secure production server?
   **Answer:** No.
5. **Question:** Why test 404?
   **Answer:** Confirms unknown paths do not return misleading success.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [NET01](NET01.md), [QAE01](QAE01.md).  
**Next in reverse authoring sequence:** WEB-T08 (see the corresponding tool lab).  
**Official documentation:** https://flask.palletsprojects.com/en/stable/quickstart/  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Draw browser GET `/topics` → Flask route → JSON list. Write what status code each of `/health` and `/not-there` should have.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
