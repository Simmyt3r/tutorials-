# SDE05: Build Safe APIs and Databases with Explicit Error Handling

**Module ID:** SDE05  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE04](SDE04.md), [DBE01](DBE01.md), [F06](F06.md)  
**Practical outcome:** Model an API contract, persist safe synthetic records and test expected errors.  
**Estimated time:** 6–8 hours  
**Primary tool:** Python sqlite3 and standard-library JSON (offline simulation)  
**Cost / account / platform:** Free Python; a networked web framework is optional, not required for safe demonstration  
**Content status:** Authored manuscript with scoped local checks described below; independent learner validation pending.  
**Verification scope:** See the targeted verification record; record learner/device execution separately.  

## 1. Start with a familiar problem

A client request is not automatically trustworthy. The server validates input, checks permission and uses parameterized database operations; a database write must succeed before success is reported.

**See the end product first:** Model an API contract, persist safe synthetic records and test expected errors. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to:

1. Separate offline request validation/authorization contracts from actual HTTP behavior.
2. Use parameterized SQL and report success only after a committed write.
3. Map invalid, duplicate and unavailable-storage cases to a stated response policy.
4. Verify that failed operations leave no unintended database changes.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE04](SDE04.md), [DBE01](DBE01.md), [F06](F06.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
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
from contextlib import closing
from pathlib import Path
import sqlite3

def initialize_orders(path):
    path = Path(path)
    if path.exists():
        raise FileExistsError("choose a new practice database")
    with closing(sqlite3.connect(path)) as con, con:
        con.execute("""CREATE TABLE orders (
            order_id TEXT PRIMARY KEY,
            copies INTEGER NOT NULL
              CHECK(typeof(copies) = 'integer' AND copies >= 0)
        )""")

def create_order(path, payload, trusted_role):
    # trusted_role is a supplied server-context simulation, NOT a JSON field.
    if trusted_role is None:
        return 401, {"error": "authentication required"}
    if trusted_role != "operator":
        return 403, {"error": "not permitted"}
    if type(payload) is not dict or set(payload) != {"order_id", "copies"}:
        return 400, {"error": "expected order_id and copies"}
    oid, copies = payload["order_id"], payload["copies"]
    if (type(oid) is not str or not oid.strip() or len(oid) > 40 or
            type(copies) is not int or copies < 0):
        return 400, {"error": "invalid fields"}
    if not Path(path).is_file():
        return 500, {"error": "storage unavailable"}
    try:
        with closing(sqlite3.connect(path)) as con, con:
            con.execute("INSERT INTO orders VALUES (?, ?)", (oid.strip(), copies))
        # The connection context committed successfully before reaching here.
        return 201, {"order_id": oid.strip(), "copies": copies}
    except sqlite3.IntegrityError:
        return 409, {"error": "conflicting or constrained record"}
    except sqlite3.Error:
        return 500, {"error": "storage failure"}

if __name__ == '__main__':
    db = Path(__file__).with_name("practice.db")
    initialize_orders(db)
    print(create_order(db, {"order_id": "A01", "copies": 3}, "operator"))
    print(create_order(db, {"order_id": "A01", "copies": 3}, "operator"))
~~~

Run code only in a local, personally owned or explicitly approved practice environment. Expected outputs are predictions. See the scoped verification record for author checks; record your own execution separately.


## 7. Worked result and checks

Save the fragment as orders_demo.py in a new practice folder and run python orders_demo.py. On the first run, a new practice.db is created; the two calls return status tuples **201 then 409**. Reopen the database separately and check that exactly one A01 row has copies=3.

This is a **local function-based API simulation**, not an HTTP endpoint. The role argument represents trusted application context for a test; accepting an operator role from arbitrary request JSON would not authenticate anyone. No password/session system is implemented.

Initialization refuses an existing path rather than reset previous work. To repeat from empty state, use another new practice path and retain earlier data for comparison. The transaction context commits before the function returns 201; constraint/storage errors do not return success. Connection closing is explicit: a transaction context alone does not close a SQLite connection.

| Test | Expected simulated status | Database effect |
| --- | ---: | --- |
| New A01, 3, trusted operator | 201 | One row |
| Repeat A01 | 409 | Still one original row |
| copies=-1, "three", 1.5 or True | 400 | No row |
| No trusted identity | 401 | No row |
| Trusted viewer role | 403 | No row |
| Extra payload role field | 400 | No row |
| Missing storage path | 500 | No new database created |

An order_id containing an apostrophe is a value bound through a placeholder, not executable SQL. Test such a synthetic value and confirm the table remains intact. This educational error mapping is not a complete production API contract.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Design a fictional library returns API using book_id, condition and owner role. Specify 5 status cases, 6 tests and one transaction-failure recovery path.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

**Independent return contract, DESIGN ONLY:** book_id identifies an existing fictional loaned book; condition is exactly good or damaged; caller context must be an authorized clerk/owner according to the chosen policy. A trusted identity is not supplied by changing a client-side role field.

| Case | Expected | Change |
| --- | --- | --- |
| Valid permitted return | 200 after commit | Record return/condition once |
| Missing identity | 401 | None |
| Forbidden role | 403 | None |
| Invalid condition | 400 | None |
| Unknown book/loan | 404 | None |
| Already-returned operation | Declared 200 idempotent result or 409 conflict | No second stock increment |
| Storage failure | Declared failure, never success | Roll back partial changes |

Choose and document the repeated-return policy before implementation. Treat “durable” here as committed/readable under the stated local environment, not a guarantee against all hardware or filesystem failures.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Treating frontend checks as security; unsafe SQL string interpolation; returning 200 before commit; exposing traceback/password; double-processing retries.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why use SQL placeholders?** They bind values separately from SQL syntax.
2. **When may the simulator return 201?** After its transaction context commits successfully.
3. **Why is a role in JSON not trusted identity?** An arbitrary caller can change it; real identity/authorization needs trusted enforcement.
4. **What happens on a duplicate ID?** The declared simulator returns 409 and leaves the original record unchanged.
5. **Does with con close the connection?** No; use explicit closing separately from the transaction context.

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

### Targeted verification — 28 October 2026

Python 3.12.14 exercised eleven offline simulator status cases, apostrophe-containing bound data and reopened read-back/no-mutation checks. No HTTP authentication or deployed API was implemented or tested.

## 14. References and next step

- **Next learning step:** [SDE06](SDE06.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/library/sqlite3.html

**Publication note:** Verification covers only the recorded examples and environment. It does not establish independent novice success, deployed-service behavior or a real-world security review.
