# SDE05: Build Safe APIs and Databases with Explicit Error Handling

**Module ID:** SDE05  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE04](SDE04.md), [DBE01](DBE01.md), [F06](F06.md)  
**Practical outcome:** Model an API contract, persist safe synthetic records and test expected errors.  
**Estimated time:** 6–8 hours  
**Primary tool:** Python sqlite3 and standard-library JSON (offline simulation)  
**Cost / account / platform:** Free Python; a networked web framework is optional, not required for safe demonstration  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A client request is not automatically trustworthy. The server validates input, checks permission and uses parameterized database operations; a database write must succeed before success is reported.

**See the end product first:** Model an API contract, persist safe synthetic records and test expected errors. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE04](SDE04.md), [DBE01](DBE01.md), [F06](F06.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Define API contract"]
  B["Validate input"]
  C["Authorize caller"]
  D["Write parameterized query"]
  E["Handle failure"]
  F["Test response and audit"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Define API contract; 2. Validate input; 3. Authorize caller; 4. Write parameterized query; 5. Handle failure; 6. Test response and audit. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| API | Contract for software exchange | POST /practice-orders |
| HTTP status | Category of server outcome | 400 invalid request |
| Primary key | Unique database identifier | order_id |
| Parameterized query | Values kept separate from SQL syntax | WHERE order_id=? |
| Authorization | May this user perform the action? | Owner-only editing |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Python sqlite3 and standard-library JSON (offline simulation). Free Python; a networked web framework is optional, not required for safe demonstration. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Model an API contract, persist safe synthetic records and test expected errors.

1. Sketch a fictional API: POST /orders with JSON {order_id:'A01',copies:3}; returns success only after approved persistence. Use illustrative shape, not a deployed endpoint.

2. Define schema orders(order_id TEXT PRIMARY KEY, copies INTEGER NOT NULL CHECK(copies>=0)). Work against practice.db created locally.

3. Choose request validation: order_id nonblank short string; copies true integer >=0 (reject booleans); no unexpected access to another user's records.

4. Show expected responses: accepted simulated create 201, malformed 400, unauthenticated 401, unauthorized 403, unknown resource 404, duplicate 409, unexpected failure 500. Framework behaviour must be tested separately.

5. Create SQLite table and use placeholders for user values; never join raw request strings into SQL commands.

6. Wrap writes in a transaction; acknowledge success only after commit. If an error occurs, roll back and record safe error metadata without exposing database secrets.

7. Contrast authentication (who are you?) and authorization (what may you do?). Client-side hiding a button does not enforce permissions.

8. Plan tests: valid A01, duplicate A01, copies=-1, copies='three', untrusted role, DB unavailable and request replay.

9. Read a row back and verify count matches submitted value; track request identifier separately from raw personal details if an audit log is needed.

10. Explain migration and backups: demonstrate with synthetic file only; never run classroom SQL on live institutional databases.


### Executable or inspectable practice fragment

~~~python
import sqlite3
con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE orders (order_id TEXT PRIMARY KEY, copies INTEGER NOT NULL CHECK (copies >= 0))')
con.execute('INSERT INTO orders (order_id, copies) VALUES (?, ?)', ('A01', 3))
con.commit()
assert con.execute('SELECT copies FROM orders WHERE order_id = ?', ('A01',)).fetchone()[0] == 3
con.close()
~~~

Run code only in a local, personally owned or explicitly approved practice environment. The expected outputs below are reasoned checks; no runtime execution is claimed in this lesson.


## 7. Worked result and checks

With in-memory SQLite and order A01=3, read-back returns 3. Duplicate ID would violate PRIMARY KEY; no actual HTTP service is claimed.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Design a fictional library returns API using book_id, condition and owner role. Specify 5 status cases, 6 tests and one transaction-failure recovery path.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Valid authorized update may return 200; missing authentication 401; forbidden role 403; invalid condition 400; non-existent ID 404. No successful update without durable write.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Treating frontend checks as security; unsafe SQL string interpolation; returning 200 before commit; exposing traceback/password; double-processing retries.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why begin with a clear outcome?** It lets you detect whether the exercise actually worked.
2. **Why separate sample evidence from real evidence?** Fictional data cannot support claims about people or an actual deployed system.
3. **How should an unperformed software action be recorded?** As **NOT RUN**, not PASS.
4. **What makes a claim reproducible?** Inputs, assumptions, steps, environment and expected checks are available.
5. **What must a good conclusion contain?** The specific result, correct scope, at least one limitation and an appropriately cautious claim.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains terms and states a measurable target | 5 |
| Follows a logical, labelled process with diagram | 5 |
| Completes guided calculations/actions correctly | 5 |
| Solves changed-data independent task | 5 |
| Checks errors, limitations, data ethics and authorization | 5 |
| Preserves reproducible evidence and communicates clearly | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** Use only invented records and local test databases; do not probe third-party APIs.

## 14. References and next step

- **Next in this writing batch:** [SDE06](SDE06.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/library/sqlite3.html

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
