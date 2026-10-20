# WEB-T11: Create and Query a Local PostgreSQL Practice Database

**Module ID:** WEB-T11  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [DBE01](DBE01.md), [DBE02](DBE02.md)  
**Practical outcome:** Complete, verify and explain one safe PostgreSQL (psql) workflow.  
**Estimated time:** 4–6 hours including independent work  
**Required environment:** PostgreSQL (psql) on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

A course manager needs to store workshop registrations instead of repeatedly editing scattered text files. A relational database groups records in tables and enforces rules.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what PostgreSQL (psql) does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare PostgreSQL (psql) environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Database | Organized collection of records |
| Table | Rows of a single structured record type |
| Primary key | Identifier unique to each row |
| Constraint | Rule rejecting invalid records |
| Query | Request to retrieve or change data |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t11-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Use an approved local PostgreSQL installation and the `psql` client. Check `psql --version`. Installation methods differ by Windows, macOS and Linux; follow current official PostgreSQL instructions and use a non-production account.

2. Connect to your **own** local practice server with permission, for example `psql -h 127.0.0.1 -U postgres -d postgres` if this local administrator account actually exists. Never enter somebody else's database credentials.

3. From the `psql` prompt run `CREATE DATABASE training_lab;` using an authorized role. Switch to it with `\c training_lab`. If creation rights are unavailable, request a sanctioned training database instead.

4. Create a table with a unique learner code:

   ~~~sql

   CREATE TABLE attendance (

     learner_code TEXT PRIMARY KEY,

     session_name TEXT NOT NULL,

     attended BOOLEAN NOT NULL

   );

   ~~~

5. Insert entirely fictional records:

   ~~~sql

   INSERT INTO attendance VALUES

   ('L001','Intro to Web',TRUE),

   ('L002','Intro to Web',FALSE),

   ('L003','Intro to Web',TRUE);

   ~~~

6. Retrieve rows with `SELECT learner_code, attended FROM attendance ORDER BY learner_code;`. Expected three ordered rows; verify observed result if the command was run.

7. Count attendance: `SELECT COUNT(*) AS attended_count FROM attendance WHERE attended = TRUE;`. The invented example should return `2`.

8. Try to insert `('L001','Intro to Web',TRUE)` again. Expect a primary-key violation. Explain that constraints protect consistency.

9. Change only your synthetic record with `UPDATE attendance SET attended=TRUE WHERE learner_code='L002';` and recount; result should be `3`.

10. Clean up the practice table only when authorized: `DROP TABLE attendance;`. Do **not** drop real databases or production tables. Exit with `\q` and save a redacted transcript.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Add fictional L004 marked false. Query all absences using `WHERE attended = FALSE`, ordered by learner code.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Design a fictional book-loan table `loan_id`, `book_title`, `returned` and populate four synthetic rows. Show schema, insert statements, a SELECT for not-returned books, count, a constraint test, safe cleanup and annotated evidence.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

One acceptable schema is `loan_id INTEGER PRIMARY KEY, book_title TEXT NOT NULL, returned BOOLEAN NOT NULL`. Insert two `FALSE` rows among four; `SELECT COUNT(*) ... WHERE returned=FALSE` must yield 2 before updates. A duplicated `loan_id` must be rejected.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| psql cannot connect | Server stopped/incorrect host | Check approved local service and port; never try random remote hosts. |
| permission denied | Role cannot create database | Ask the owner for a dedicated practice DB. |
| duplicate key error | Primary key reused | Use a new synthetic identifier; explain constraint. |
| Accidental production target | Wrong connection string | Stop immediately; verify hostname/database before any write. |

Revisit [DBE01](DBE01.md), [DBE02](DBE02.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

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

1. **Question:** What does a primary key enforce?
   **Answer:** A distinct identifier for every row.
2. **Question:** What does COUNT(*) calculate?
   **Answer:** The number of rows matching any WHERE condition.
3. **Question:** Why use synthetic IDs?
   **Answer:** Protects real learners' privacy.
4. **Question:** Is an update without WHERE safe here?
   **Answer:** No; it changes all rows.
5. **Question:** How do SQL parameters help in apps?
   **Answer:** They keep values separate from SQL text to reduce injection risk.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [DBE01](DBE01.md), [DBE02](DBE02.md).  
**Next in reverse authoring sequence:** WEB-T10 (see the corresponding tool lab).  
**Official documentation:** https://www.postgresql.org/docs/current/tutorial-sql.html  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Draw a three-column attendance table for L001, L002, L003. Circle returned TRUE rows and explain what COUNT with WHERE would report.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.
