# DBE02: SQL Create, Read, Update, Delete and Joins on Invented Practice Data

**Module ID:** DBE02  
**Field / stage:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DBE01](DBE01.md) and [DAN05](DAN05.md)  
**Outcome:** Create a small local practice schema, insert invented records, query/join them, and perform safe update/delete operations inside a sandbox transaction or disposable database.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** SQLite/PostgreSQL/MySQL local sandbox or browser playground; disposable invented data.  
**Safety/ethics:** Never practise destructive SQL on production data. Back up or use disposable databases; write WHERE clauses and previews before UPDATE/DELETE.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> DELETE without WHERE is a wonderfully concise way to discover whether your backup process was merely aspirational.

## 1. Why this matters

Database engineers need more than SELECT. Safe data modification requires constraints, transactions, previews and clear understanding of which rows a command will affect.

## 2. Learning objectives

1. Create tables with basic constraints.
2. Insert valid practice records.
3. Read/filter/join data.
4. Update records safely.
5. Delete records safely.
6. Use transaction/preview habits for destructive changes.

## 3. Core model

~~~mermaid
flowchart TD
    Q[Question or requirement] --> E[Evidence and assumptions]
    E --> M[Method]
    M --> O[Output]
    O --> V[Verify]
    V --> C[Communicate result and limits]
~~~

**Text alternative:** Start with a clear question or requirement, identify evidence and assumptions, choose a method, produce an output, verify it, then communicate the result and its limitations.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| CREATE TABLE | Defines a table/schema. |
| INSERT | Adds rows. |
| UPDATE | Changes existing rows. |
| DELETE | Removes rows. |
| Constraint | Rule enforced by the database such as NOT NULL, UNIQUE or foreign key. |
| Transaction | Group of operations committed or rolled back together. |

## 5. Core ideas

### 1. Constraints

Put important integrity rules in the database, not only in application forms.

### 2. CRUD

Create/read/update/delete are basic state operations, but production changes require authorization and review.

### 3. Preview first

Run the equivalent SELECT with the intended WHERE before UPDATE/DELETE.

### 4. Transactions

Use BEGIN/ROLLBACK/COMMIT where supported to make practice changes recoverable.

### 5. Joins

Join using declared keys and inspect cardinality.

### 6. Affected rows

Confirm expected row count after a change; unexpected counts should stop the workflow.

## 6. Guided activity: build and modify a disposable order database

1. Create Customers and Orders with primary/foreign keys.
2. Insert three customers and five synthetic orders.
3. Query completed orders.
4. Join orders to customer names.
5. Preview one UPDATE using SELECT with its WHERE.
6. Run the UPDATE inside a transaction and inspect affected rows.
7. Roll it back, verify restoration, then repeat and commit if correct.
8. Preview/delete one cancelled synthetic order in the same safe pattern.

### Expected evidence

The learner can modify data deliberately and demonstrates preview/transaction/affected-row checks.

## 7. Repeat with different data or assumptions

Add a Product and OrderItem table, then perform one constrained insert/update.

## 8. Independent task: sandbox CRUD lab

Create a disposable three-table database with at least 15 rows and demonstrate safe CRUD plus two joins.

### Deliverables
- Schema SQL.
- Seed data.
- Read queries.
- Two joins.
- Safe UPDATE evidence.
- Safe DELETE evidence.
- Constraint failures.
- Transaction/rollback note.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Inspect result] --> Good{Evidence supports it?}
    Good -->|Yes| Limits[Check scope assumptions and limits]
    Good -->|No| Diagnose[Find data method logic or query problem]
    Diagnose --> Fix[Correct one justified issue]
    Fix --> Retry[Re-run and re-check]
    Retry --> Good
    Limits --> Record[Record result and next action]
~~~

**Text alternative:** Inspect the result. If evidence does not support it, locate the data, method, logic or query problem, correct one justified issue and rerun. If it is supported, still check assumptions and limits before recording the result.

## 10. Model answer / checking guidance

A strong lab intentionally triggers at least one constraint failure and shows that the database rejects invalid state.

### Complete SQLite seed: three tables, fifteen rows

Save as seed.sql and run once against a new disposable database. Prices are whole fictional naira. line_label is a sale-description snapshot for this small exercise; a Product catalogue can be added in the extension.

~~~sql
PRAGMA foreign_keys = ON;
CREATE TABLE customers (
  customer_id TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL
);
CREATE TABLE orders (
  order_id TEXT PRIMARY KEY NOT NULL,
  customer_id TEXT NOT NULL REFERENCES customers(customer_id),
  status TEXT NOT NULL CHECK(status IN ('new','complete','cancelled'))
);
CREATE TABLE order_items (
  order_id TEXT NOT NULL REFERENCES orders(order_id),
  line_no INTEGER NOT NULL,
  line_label TEXT NOT NULL,
  qty INTEGER NOT NULL CHECK(typeof(qty)='integer' AND qty>0),
  unit_price INTEGER NOT NULL CHECK(typeof(unit_price)='integer' AND unit_price>=0),
  PRIMARY KEY(order_id,line_no)
);
INSERT INTO customers VALUES ('C01','Learner A'),('C02','Learner B'),('C03','Learner C');
INSERT INTO orders VALUES
 ('O01','C01','complete'),('O02','C01','new'),('O03','C02','complete'),
 ('O04','C02','cancelled'),('O05','C03','new');
INSERT INTO order_items VALUES
 ('O01',1,'Notebook',2,100),('O01',2,'Pen',3,50),
 ('O02',1,'Folder',1,80),('O03',1,'Pen',4,50),
 ('O03',2,'Notebook',1,100),('O04',1,'Folder',1,80),
 ('O05',1,'Notebook',2,100);
~~~

**No SQLite shell available?** Python's sqlite3 module can run the seed. Save this as lab.py beside seed.sql and run **python -i lab.py** to keep the connection available for practice:

~~~python
from pathlib import Path
import sqlite3
con = sqlite3.connect(':memory:')
con.executescript(Path('seed.sql').read_text(encoding='utf-8'))
assert con.execute('PRAGMA foreign_keys').fetchone()[0] == 1
print(con.execute('SELECT COUNT(*) FROM orders').fetchone()[0])
~~~

Expected printed count: 5. In the interactive session, execute one SQL statement with con.execute("SQL text").fetchall() for a query; use con.executescript("""SQL transcript""") for the complete BEGIN/ROLLBACK practice block. Keep pending work committed/rolled back before starting another transcript because executescript has its own transaction behavior. executescript executes its SELECT statements but does not display every intermediate result. To observe each step, call con.execute one statement at a time, inspect the returned cursor/rows immediately, and use con.rollback() or con.commit() deliberately. Finish with con.close(). A file-backed disposable connection can replace :memory: when practising DBE04 backups.

**Join 1, expected 5 order/customer rows:**

~~~sql
SELECT o.order_id, c.name, o.status
FROM orders AS o JOIN customers AS c ON c.customer_id=o.customer_id
ORDER BY o.order_id;
~~~

**Join 2, expected order totals 350,80,300,80,200:**

~~~sql
SELECT o.order_id, SUM(i.qty*i.unit_price) AS total_naira
FROM orders AS o JOIN order_items AS i ON i.order_id=o.order_id
GROUP BY o.order_id ORDER BY o.order_id;
~~~

### Safe modification transcripts

Run the UPDATE sequence separately after seed data is committed:

~~~sql
SELECT order_id,status FROM orders WHERE order_id='O02';
BEGIN;
UPDATE orders SET status='complete' WHERE order_id='O02' AND status='new';
SELECT changes(); -- expected 1 in this SQLite connection
SELECT order_id,status FROM orders WHERE order_id='O02';
ROLLBACK;
SELECT order_id,status FROM orders WHERE order_id='O02'; -- back to new
~~~

For a committed change, repeat that exact transaction and use COMMIT only after confirming the intended one-row effect.

**Parent/child deletion:** O04 has a line item. With foreign keys enabled, deleting its parent alone should fail. In a fresh transaction, preview and delete its one child row first, then delete the cancelled parent using a restrictive WHERE. Check changes() immediately after each operation; both should be 1. Roll back and verify that both rows return. This is a disposable exercise, not advice to delete real audit history.

**Constraint tests:** Duplicate customer ID, unknown customer reference, invalid order status, fractional/negative quantity and duplicate item key must fail. An INNER JOIN omits unmatched rows, so compare expected counts and foreign-key checks instead of assuming every source row survived.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| UPDATE without WHERE | Preview target rows. |
| DELETE tested on important data | Use disposable DB. |
| No constraints | Encode integrity. |
| Affected rows ignored | Check count. |
| Foreign key disabled/ignored unknowingly | Verify behavior. |

## 12. Accessibility and low-resource alternatives

Provide SQL scripts and text outputs. A paper transaction trace is acceptable where database software is unavailable.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Schema/constraints | 5 |
| Inserts/reads | 5 |
| Joins | 5 |
| Safe updates | 5 |
| Safe deletes | 5 |
| Transactions/verification | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if destructive queries are run against non-disposable/production data or the learner cannot explain how to restrict affected rows.

## 14. Quick review
1. What does INSERT do?
2. Why preview UPDATE/DELETE?
3. What is a constraint?
4. What is a transaction?
5. What does rollback do?
6. Why check affected-row count?

### Review answers

1. Adds rows subject to declared constraints.
2. To inspect exactly which rows the intended WHERE targets before mutation.
3. A rule enforced by the database such as required value, key or relationship.
4. A unit of changes committed or rolled back together.
5. Undoes uncommitted transactional changes; it does not undo arbitrary earlier commits.
6. An unexpectedly broad or empty change must be detected, not silently accepted.

### Targeted verification — 28 October 2026

The fifteen-row SQLite seed, both joins, restrictive UPDATE/DELETE rollback and six invalid constraint cases were exercised locally. Foreign-key enforcement was explicitly enabled. Other database dialects and user-operated GUI workflows were not tested.

## 15. Next step

**Previous / related:** [DBE01: Entities, Tables, Keys, Relationships and Normalization](DBE01.md)  
**Next:** [DBE03: Import, Clean, Transform and Validate Datasets](DBE03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.