# SDE-C: Capstone: Build and Document a Tested Fictional Application

**Module ID:** SDE-C  
**Track / level:** Software Engineering · Level 4 capstone  
**Prerequisites:** [SDE01](SDE01.md), [SDE02](SDE02.md), [SDE03](SDE03.md), [SDE04](SDE04.md), [SDE05](SDE05.md), [SDE06](SDE06.md)  
**Practical outcome:** Deliver a reproducible local library-loan tracker with tests, safe inputs and a traceable release checklist.  
**Estimated time:** 10–14 hours  
**Primary tool:** Python 3, Git and standard-library unittest/sqlite3  
**Cost / account / platform:** Free desktop tools; paper design track can earn theory credit, not executed software mastery  
**Content status:** Authored manuscript with scoped local checks described below; independent learner validation pending.  
**Verification scope:** See the targeted verification record; record learner/device execution separately.  

## 1. Start with a familiar problem

A completed app is not a folder of code. A reviewer must be able to follow installation steps, reproduce valid and invalid cases and see recorded evidence.

**See the end product first:** Deliver a reproducible local library-loan tracker with tests, safe inputs and a traceable release checklist. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to:

1. Implement a synthetic local loan tracker with explicit validation and SQLite transactions.
2. Guard stock against underflow and distinguish retries from fresh lending requests.
3. Test normal, invalid, persistence and transaction-failure behavior.
4. Deliver a reproducible command, requirements matrix and honest release record.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE01](SDE01.md), [SDE02](SDE02.md), [SDE03](SDE03.md), [SDE04](SDE04.md), [SDE05](SDE05.md), [SDE06](SDE06.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
  A["Specify scope"]
  B["Implement safe core"]
  C["Persist synthetic data"]
  D["Write tests"]
  E["Review and document"]
  F["Reproduce and present"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Specify scope; 2. Implement safe core; 3. Persist synthetic data; 4. Write tests; 5. Review and document; 6. Reproduce and present. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Acceptance suite | Checks mapped to requirements | Cannot loan zero stock |
| Release candidate | Version under review | Local v0.1 |
| Evidence | Observed output or file | unittest report |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Python 3, Git and standard-library unittest/sqlite3. Free desktop tools; paper design track can earn theory credit, not executed software mastery. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Deliver a reproducible local library-loan tracker with tests, safe inputs and a traceable release checklist.

1. Write scope: manage imaginary titles and available quantities locally; out of scope: real borrower identity, money, public internet deployment.

2. Specify acceptance criteria: accept unique fake title ID, reject negative/noninteger quantity, block lending when stock=0, decrement by one only on confirmed local transaction.

3. Plan at least three layers: CLI interaction, validation/service, SQLite storage. Document error states and access assumptions.

4. Create sample dataset B01=2, B02=0, B03=1; all are invented.

5. Implement lend(book_id) with SQL transaction and parameterized selection/update; update available count with an atomic condition or a transaction appropriate to SQLite.

6. Create tests for available B01, unavailable B02, unknown B99, invalid quantity, repeated operation and simulated DB error. At least one test verifies storage after reopening.

7. Add README explaining setup, command to run, expected outputs, limitations and data reset; include no external secrets.

8. Use Git commits documenting planning, minimal implementation, tests and fix. Avoid inventing execution records if Git unavailable.

9. Check accessibility: clear CLI prompts, meaningful errors and a paper equivalent for workflow comprehension.

10. Execute from a clean directory or second environment if available. Record commands, actual outputs, PASS/FAIL/NOT RUN and any observed environment limits.

11. Prepare five-minute demonstration with example, negative case, observed tests, system diagram and decisions for a hypothetical future multi-user version.



## 7. Worked result and checks

With B01=2, first approved lend leaves 1; second leaves 0; third declines and leaves 0. B02=0 always declines. No real loans are issued.

### Complete local reference implementation

Save as **library.py**. It is a small reference to study and adapt, not a finished multi-user library service.

~~~python
from contextlib import closing
from pathlib import Path
import argparse
import sqlite3

def initialize(path):
    path = Path(path)
    if path.exists():
        raise FileExistsError("choose a new practice database")
    with closing(sqlite3.connect(path)) as con, con:
        con.execute("PRAGMA foreign_keys = ON")
        con.executescript("""
            CREATE TABLE books (
                book_id TEXT PRIMARY KEY,
                available INTEGER NOT NULL
                  CHECK(typeof(available) = 'integer' AND available >= 0)
            );
            CREATE TABLE loans (
                request_id TEXT PRIMARY KEY,
                book_id TEXT NOT NULL REFERENCES books(book_id),
                remaining INTEGER NOT NULL CHECK(remaining >= 0)
            );
        """)
        con.executemany("INSERT INTO books VALUES (?, ?)",
                        [("B01", 2), ("B02", 0), ("B03", 1)])

def connect_existing(path):
    if not Path(path).is_file():
        raise FileNotFoundError("practice database not found")
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    return con

def clean_id(value):
    if type(value) is not str or not value.strip() or len(value) > 40:
        raise ValueError("IDs must be nonblank strings up to 40 characters")
    return value.strip()

def lend(path, book_id, request_id):
    book_id, request_id = clean_id(book_id), clean_id(request_id)
    with closing(connect_existing(path)) as con, con:
        con.execute("BEGIN IMMEDIATE")
        previous = con.execute(
            "SELECT book_id, remaining FROM loans WHERE request_id = ?",
            (request_id,)).fetchone()
        if previous:
            if previous[0] != book_id:
                raise ValueError("request ID already used for another book")
            return "replayed", previous[1]
        row = con.execute(
            "SELECT available FROM books WHERE book_id = ?",
            (book_id,)).fetchone()
        if row is None:
            raise KeyError("unknown book")
        if row[0] == 0:
            return "unavailable", 0
        result = con.execute(
            "UPDATE books SET available = available - 1 "
            "WHERE book_id = ? AND available > 0", (book_id,))
        if result.rowcount != 1:
            raise ValueError("stock not available")
        remaining = con.execute(
            "SELECT available FROM books WHERE book_id = ?",
            (book_id,)).fetchone()[0]
        con.execute("INSERT INTO loans VALUES (?, ?, ?)",
                    (request_id, book_id, remaining))
        return "approved", remaining  # commit succeeds before the return completes

def list_books(path):
    with closing(connect_existing(path)) as con:
        return con.execute(
            "SELECT book_id, available FROM books ORDER BY book_id").fetchall()

def main():
    parser = argparse.ArgumentParser(description="Synthetic local loan practice")
    parser.add_argument("database", type=Path)
    parser.add_argument("action", choices=["init", "list", "lend"])
    parser.add_argument("book_id", nargs="?")
    parser.add_argument("request_id", nargs="?")
    args = parser.parse_args()
    if args.action == "lend" and (args.book_id is None or args.request_id is None):
        parser.error("lend needs book_id and request_id")
    if args.action != "lend" and (args.book_id is not None or args.request_id is not None):
        parser.error("extra IDs are only valid for lend")
    try:
        if args.action == "init":
            initialize(args.database)
            print("Created synthetic practice data")
        elif args.action == "list":
            print(list_books(args.database))
        else:
            print(lend(args.database, args.book_id, args.request_id))
    except sqlite3.Error:
        print("Storage failed; operation not confirmed")
        return 1
    except (ValueError, KeyError, FileNotFoundError, FileExistsError) as error:
        print("Not confirmed:", str(error))
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
~~~

**Run in a new practice directory:**

~~~bash
python library.py practice.db init
python library.py practice.db list
python library.py practice.db lend B01 R1
python library.py practice.db lend B01 R1
python library.py practice.db lend B01 R2
python library.py practice.db lend B01 R3
~~~

**Expected lending outputs:** approved/1; replayed/1; approved/0; unavailable/0. Reusing R1 for another book is a conflict. A replay reports the stored result of the original approval, not the current inventory after other requests. Use list to inspect current stock.

Initialization refuses an existing path. The application opens existing storage for lending, validates identifiers, starts a transaction, checks request replay, performs a guarded decrement and inserts a receipt in the same transaction. A failed receipt insert must roll back the decrement. Do not delete real files to test a storage fault.

### Runnable acceptance tests

Save as **test_library.py** beside library.py, then run python -m unittest -v. Each test creates disposable storage.

~~~python
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest
from library import initialize, lend, list_books, connect_existing

class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = Path(self.temp.name) / "practice.db"
        initialize(self.db)

    def test_stock_boundaries(self):
        self.assertEqual(lend(self.db, "B01", "R1"), ("approved", 1))
        self.assertEqual(lend(self.db, "B01", "R2"), ("approved", 0))
        self.assertEqual(lend(self.db, "B01", "R3"), ("unavailable", 0))
        self.assertEqual(lend(self.db, "B02", "R4"), ("unavailable", 0))
        with self.assertRaises(KeyError):
            lend(self.db, "B99", "R5")

    def test_retry_and_conflict(self):
        self.assertEqual(lend(self.db, "B01", "R1"), ("approved", 1))
        self.assertEqual(lend(self.db, "B01", "R1"), ("replayed", 1))
        with self.assertRaises(ValueError):
            lend(self.db, "B03", "R1")
        self.assertEqual(dict(list_books(self.db))["B01"], 1)

    def test_invalid_ids_and_existing_initialization(self):
        for value in ["", " ", True, 3, "x" * 41]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    lend(self.db, value, "R1")
        with self.assertRaises(FileExistsError):
            initialize(self.db)
        self.assertEqual(dict(list_books(self.db))["B01"], 2)

    def test_reopen_persistence(self):
        lend(self.db, "B03", "R1")
        self.assertEqual(dict(list_books(self.db))["B03"], 0)

    def test_insert_failure_rolls_back_stock(self):
        with closing(connect_existing(self.db)) as con:
            con.execute("""CREATE TRIGGER reject_loan BEFORE INSERT ON loans
                BEGIN SELECT RAISE(ABORT, 'staged failure'); END""")
            con.commit()
        with self.assertRaises(sqlite3.DatabaseError):
            lend(self.db, "B01", "R1")
        self.assertEqual(dict(list_books(self.db))["B01"], 2)
        with closing(connect_existing(self.db)) as con:
            self.assertEqual(con.execute("SELECT COUNT(*) FROM loans").fetchone()[0], 0)

    def test_invalid_stored_quantity(self):
        for value in [-1, 2.5]:
            with self.subTest(value=value):
                with closing(connect_existing(self.db)) as con, con:
                    with self.assertRaises(sqlite3.IntegrityError):
                        con.execute("UPDATE books SET available = ? WHERE book_id = 'B01'",
                                    (value,))
        self.assertEqual(dict(list_books(self.db))["B01"], 2)

if __name__ == "__main__":
    unittest.main()
~~~

The suite has **six test methods**, with subtests inside two methods. The staged trigger tests a failure **after** the stock update but before the receipt is saved, which is stronger than checking only an error before any write.

**Limits:** No real borrower identity, authentication, permission service, book returns, backup system or public API is implemented. Request replay handling here covers successful stored approvals only; unavailable attempts are not stored as durable outcomes. Transaction behavior under actual concurrent load, process crashes and filesystem failures needs separate evaluation.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Build an alternative fictional equipment sign-out tracker with 3 items and two roles; submit README, requirements, CLI code, tests, source diagram, risk register and demo evidence.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Minimum acceptable behavior: items never become negative; invalid requests cannot mutate DB; storage errors do not return confirmed success; tests have observed results or NOT RUN.

**Independent equipment fixture:** EQ01=1, EQ02=0, EQ03=2. Choose and document two local practice roles: operator may sign out; viewer may inspect only the permitted list. The library reference has no role enforcement, so adapting identifiers alone does not complete this assignment. A local role parameter is a simulated trusted context, not proof of user authentication.

**Acceptance matrix:** operator signs out EQ01 once; second fresh request reports unavailable; repeated approved request does not decrement again; viewer sign-out is denied with unchanged stock; invalid/unknown item is rejected; reopened storage shows the committed quantity; staged storage failure rolls back; a conflicting request ID cannot affect a different item. Keep the fixture and expectations separate from observed test results.

**Release rule:** Do not award an executed capstone pass if only diagrams or copied source are supplied. Require a reproducible run, requirement-to-test mapping, actual results, known limits and an independent adaptation. Preserve the 24/30 threshold and essential privacy/authorization conditions; a high score cannot compensate for fabricated evidence.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Only testing normal borrowing; auto-creating borrower identities; claiming deployment; inaccessible source; accidental real records; no rollback.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why use a guarded stock update?** It prevents an approval from driving an available quantity below zero.
2. **Why store request_id with the loan?** To identify a repeated successful request without lending twice.
3. **What does the trigger-failure test establish?** Within the tested environment, a receipt-insert failure rolls back the stock decrement.
4. **Does a replay's remaining value always equal current stock?** No; it is the stored result of that earlier approved operation.
5. **What is missing from the reference?** Real identity/authorization, returns, deployment, backups and broader failure/concurrency validation.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Requirements, scope and architecture contracts | 5 |
| Validated inputs and correct stock/request behavior | 5 |
| Transaction, rollback and persistence evidence | 5 |
| Independent equipment/role adaptation | 5 |
| Meaningful boundary, failure and regression tests | 5 |
| Reproducible setup, release record and disclosed limits | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** Local synthetic data only. A classroom passing grade does not authorize real financial or identity processing.

### Targeted verification — 28 October 2026

Python 3.12.14 passed all six supplied test methods, including replay/conflict, reopened storage, invalid quantities and rollback after a staged receipt-insert failure. Actual CLI runs checked init/list/lend, replay, exhaustion, unknown ID and refusal to reset existing storage. Concurrency, process-crash recovery and role-based independent adaptation remain unverified.

## 14. References and next step

- **Next learning step:** [SDE-T01](SDE-T01.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/library/unittest.html

**Publication note:** Verification covers only the recorded examples and environment. It does not establish independent novice success, deployed-service behavior or a real-world security review.
