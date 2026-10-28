# WEB05: Understand Web Backends, HTTP, Databases and Access

**Module ID:** WEB05  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [WEB04](WEB04.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Run a loopback-only health endpoint, inspect success/error responses and separate a working demo from a backend design.
**Tool/version:** Record the installed environment and the specific checks actually performed; browser, assistive-technology and novice validation remain separate.
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

A page may accept a form without storing it anywhere. The browser is not the server. Learn where HTTP requests go, how backends return data and why databases and server-side access checks matter.

**Completed example:** After the guided exercise you should have a specific reproducible artifact, plus an evidence table showing what actually happened. Do not mistake expected output for an observed result.

## 2. Learning outcomes

After this lesson the learner should be able to:
1. Start and stop the supplied loopback HTTP server.
2. Check JSON body, HTTP status and route/query behavior.
3. Explain why an unimplemented method does not create a record.
4. Design a library schema and server-side access checks separately.
5. Record which endpoint behavior was run versus designed only.

## 3. Visual workflow

~~~mermaid
flowchart LR
 A["Safe starting information"] --> B["Prepare Python local HTTP demo"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| Frontend | Browser interface |
| Backend | Server program and rules |
| HTTP | Request-response communication |
| API | Agreed interface for requests |
| Database | Persistent collection of records |
| Authorization | Check whether action is permitted |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web05-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

~~~python
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        found = path == '/health'
        payload = {'status': 'ok'} if found else {'error': 'not found'}
        body = json.dumps(payload).encode('utf-8')
        self.send_response(200 if found else 404)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

def main():
    with HTTPServer(('127.0.0.1', 8766), Handler) as server:
        print('Practice server: http://127.0.0.1:8766/health')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == '__main__':
    main()
~~~

**Database schema example, not used by the server:**
~~~sql
CREATE TABLE courses (course_id INTEGER PRIMARY KEY, title TEXT NOT NULL);
SELECT course_id, title FROM courses ORDER BY course_id;
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Draw browser → backend → optional database → backend → response. Distinguish interface from persistent storage.
2. Define GET as retrieving, POST as typically submitting, HTTP 200 as success and HTTP 404 as route not found. Do not test endpoints on systems you do not own.
3. If Python 3 is available, save the code above as server.py in an isolated practice folder. Otherwise use the paper transcript without claiming execution.
4. Run python server.py (or py server.py where configured). It binds to local 127.0.0.1, port 8766, not to the public internet.
5. Open http://127.0.0.1:8766/health and verify the returned JSON status ok with HTTP 200 if observable.
6. Open /not-here and expect a 404 with an error JSON object. Compare /health?probe=1 and /health/ using the checking table. Record precise behavior instead of inventing screenshots.
7. Stop the server with Ctrl+C; inspect what happens when you attempt a request afterward.
8. Study the separate synthetic SQL design and explain why the sample HTTP server does **not** create that table or store anything.
9. Contrast authentication (who are you?) and authorization (can you access this record?). Server-side permission checks and parametrized SQL are necessary for real applications.
10. Document HTTPS, secrets handling, input validation, least privilege and data minimization as future production controls, not features already provided by the demo.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Modify GET /health to return status ready, restart the local server and verify the changed JSON. Add a conceptual /courses endpoint to your system diagram, but do not claim storage exists.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Design a fictional library backend: GET /health, GET /books and POST /loan; define expected responses, record owners, permission checks and a database table. Implement read-only health if the device permits.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

The example replies 200 JSON on /health, 404 for other GET paths, and has no login, database or POST implementation. Authentication is identity, authorization is access rights.

### Exact endpoint checks

| Request | Expected status/body | Meaning |
| --- | --- | --- |
| GET /health | 200, {"status":"ok"} | Implemented health route |
| GET /health?probe=1 | 200, same status object | urlsplit separates the path from query |
| GET /health/ | 404, {"error":"not found"} | Trailing slash is a different route here |
| GET /not-here | 404, error object | Route not implemented |
| POST /loan | 501 from the base handler | Method not implemented; no loan created |

The base handler's unsupported-method response is not necessarily JSON. Do not infer a uniform API or access-control system from a health-only demo. Stop with Ctrl+C and close the server before ending practice. If port 8766 is already in use, stop this attempt and inspect your own prior process; do not kill an unrelated service.

**Scope of the server:** It binds only to loopback, does not process POST data and does not implement HTTPS, authentication or production hardening. Python's [http.server documentation](https://docs.python.org/3/library/http.server.html) describes its limits.

### Concrete independent library design

**DESIGN ONLY:** GET /books could return fictional B01 “Practice Handbook” and B02 “Reading Guide”. POST /loan would need authenticated identity, book availability and permission checks before an atomic record change. A malformed request must not create a loan; a user requesting another user's private loan must be denied. A public read route and a private write route need different policies.

A possible minimal data model is Books(book_id primary key, title) and Loans(loan_id primary key, book_id reference, borrower_reference, status). Repeated requests and unavailable books need explicit handling. Choosing table names does not make the current server store records.

**Five design tests:** valid permitted request, invalid book identifier, unauthenticated write, another borrower's record, and repeated submission after uncertain response. For each, state whether any record should change and how the caller would learn the outcome. All remain NOT RUN until implemented in an authorized sandbox.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| Connection refused | Server stopped/wrong port | Run only local owned server and use exact URL. |
| Unexpected 404 | Wrong route | Request /health. |
| SQL not executed | Table is only a conceptual sample | Record it as DESIGN ONLY. |
| Sensitive data requested | Exercise using real identities | Replace with fictional data. |

**Prerequisite recovery:** Revisit [WEB04](WEB04.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

## 12. Transfer to a realistic mini-project

A fictional community training centre asks you to perform the same type of task with new sample information. Identify a user goal, a measurable expected result, one error case, one accessibility adjustment and one privacy safeguard. Produce a short acceptance checklist. If the actual software is unavailable, mark the mini-project as conceptual rather than completed.

## 13. Assessment rubric: 30 points

| Observable criterion | Points |
| --- | ---: |
| Correctly explains tool and vocabulary | 5 |
| Follows safe setup and permission requirements | 5 |
| Completes guided example or labels simulation | 5 |
| Independently adapts to new data | 5 |
| Documents expected/observed tests and a repair | 5 |
| Submits readable, accessible, privacy-safe evidence | 5 |
| **Total** | **30** |

**Suggested written mastery:** 24/30. Essential privacy/authorization failures prevent clearance regardless of score. A paper-only learner can show conceptual readiness but cannot claim a verified application skills badge.

## 14. Five questions with model answers

1. **Does frontend JS guarantee data is stored?** No.
2. **What is HTTP 404?** Resource/route not found.
3. **Is the example a database server?** No.
4. **Authentication versus authorization?** Identity versus allowed access.
5. **Why avoid string-built SQL?** It risks injection; use parameters.

## 15. Printable, low-data and accessibility adaptation

Draw a request-response sequence and a separate optional database box. Mark which components are executed versus illustrative.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [WEB04](WEB04.md).  
**Next learning step:** [WEB06: Git and release checks](WEB06.md)
**Official reading:** https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Targeted verification, 28 October 2026:** The supplied Handler was imported under Python 3.12.14 and served five actual requests on an ephemeral loopback test port: health and health/query returned 200 JSON; trailing-slash/missing paths returned 404; unsupported POST returned 501. This does not establish database, authentication, production or browser behavior.

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.
