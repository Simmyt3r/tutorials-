# DAN-T06: pgAdmin: Query and Explain a Small PostgreSQL Training Database

**Module ID:** DAN-T06  
**Track / level:** Data Analysis and Business Intelligence · Specialist hands-on software practical  
**Audience:** Learners with beginner ICT, files, tables and relevant prerequisites  
**Prerequisites:** [DAN05](DAN05.md), [DBE02](DBE02.md)  
**Outcome:** Produce a correct small practice data or tool artifact, verify it independently and recover from a changed-input failure.  
**Estimated duration:** 4–6 hours of guided demonstration, follow-along and independent practical  
**One primary tool:** PostgreSQL and pgAdmin in an authorized local environment  
**Required access/cost:** Approved device/account where available; paper or fully offline simulated equivalent allowed for conceptual learning.  
**Authored status:** Written tutorial ready for review; independent novice validation and named-tool execution are NOT RUN by the author.  
**Version policy:** Record actual version/date during a real software trial, not invented release numbers.

## 1. Begin with the finished example

A fictional order table has product A sold in two rows (2×₦40, 3×₦40) and product B (1×₦100); totals A ₦200 and B ₦100.

**Expected final output:** Product A total (2+3)×₦40=₦200; B=₦100; overall ₦300. EXPLAIN estimates can differ from actual execution.

In data engineering, the right-looking chart or a green indicator can conceal bad data. A credible learner checks the exact input, the formula or query, the output and every relevant permission.

## 2. Learning objectives

After completing this practical, you should be able to:
1. Explain the tool's job, the source file and the expected result in your own words.
2. Prepare a permitted, fictional practice dataset or test input.
3. Perform the guided workflow or distinguish a paper simulation from real execution.
4. Use a hand calculation or independent check to verify the result.
5. Correct an invalid case without destroying original input or exposing private information.
6. Complete a changed-data assignment independently.

**Prerequisite recovery:** [DAN05](DAN05.md), [DBE02](DBE02.md). Do not skip into database administration or CI execution if file editing, formulas and permission checks are unfamiliar.

## 3. Visual process and an equivalent text route

~~~mermaid
flowchart LR
  A["Prepare owned synthetic source"]
  B["Open correct tool and version"]
  C["Enter or import input"]
  D["Transform or run checks"]
  E["Compare exact expected output"]
  F["Save evidence and safe handover"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text version:** 1. Prepare owned synthetic source; 2. Open correct tool and version; 3. Enter or import input; 4. Transform or run checks; 5. Compare exact expected output; 6. Save evidence and safe handover. The output must still be assessable when Mermaid, images or internet access are unavailable.

## 4. New vocabulary for beginners

| Word | Meaning | Example |
| --- | --- | --- |
| Input | Source values entered into tool | Invented CSV row |
| Schema | Column names and data types | qty integer |
| Transformation | Calculation or change to a dataset | qty × price |
| Validation | Check rules and errors | Reject negative quantity |
| Evidence | What was actually observed | File, log or NOT RUN |
| Rollback | Restore previous safe state | Copy/revert without deleting source |
| Access scope | Who can operate or see data | Own practice account |

**Micro-check:** Explain the difference between an invented worked answer, an actually observed application result and a tested real-world conclusion.

## 5. Set up a safe practice area

Create a folder `practice-dan-t06` on an owned or instructor-approved device. Make a copy of input before changing it. Never use live student grades, payroll, patient records, payment credentials or a production database or repository. For paid, web-only, server or hardware-dependent tools, verify actual eligibility and provide the paper alternative without pretending the tool was operated.

**Specific safeguard:** PostgreSQL is often shared with real applications. Use only instructor-owned training schema/database, no role escalation or destructive production statements.

## 6. Guided practical: do one step and check

### Step 1: Define output

Use an approved PostgreSQL local database that contains no production data. Get credentials via instructor-managed setup, never hard-code them in lesson.

**What to check:** Every learner can state the expected result without opening software.

### Step 2: Prepare fictional input

Open pgAdmin if installed and connect to the instructor-provided local database; record version only if actually seen.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 3: Inspect tool and permissions

Create a uniquely named schema or database practice namespace only if your role explicitly permits DDL; otherwise instructor supplies prepared tables.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 4: Create sample

In Query Tool create sample_order(id,product,qty,price_ngn) with appropriate integer types and CHECK constraints.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 5: Run initial operation

Insert (1,'A',2,40), (2,'A',3,40), (3,'B',1,100) and verify exactly three rows.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 6: Check intermediate values

Run SELECT product,SUM(qty*price_ngn) AS revenue FROM sample_order GROUP BY product; A should be 200, B 100.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 7: Try invalid input

Use EXPLAIN on a SELECT query only to view its planned operation; explain that a query plan is not a performance test.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 8: Compare with source

Create one invalid qty=-1 row in a transaction and ROLLBACK when constraint rejects it; never mutate shared data.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 9: Save safe result

Discuss basic differences between per-user PostgreSQL permissions and a desktop SQLite database; do not grant admin rights as a workaround.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 10: Recover or inspect

Export only practice result table as CSV, and document whether save/commit and UI actions were observed.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 11: Record proof

Write role/access table, query text, expected output, version and troubleshooting for connection refused vs bad authentication.

**What to check:** Save genuinely observed output or mark named-tool action NOT RUN.

### Example training file or commands

~~~sql
CREATE TABLE sample_order (id integer PRIMARY KEY, product text NOT NULL, qty integer NOT NULL CHECK(qty > 0), price_ngn integer NOT NULL CHECK(price_ngn >= 0));
INSERT INTO sample_order VALUES (1,'A',2,40),(2,'A',3,40),(3,'B',1,100);
SELECT product, SUM(qty*price_ngn) AS revenue FROM sample_order GROUP BY product ORDER BY product;
~~~

When the block shows content for different filenames, put each section into the appropriate named file. Run only on owned isolated resources. The code/SQL/YAML block is instructional source, not a claim that the tool was executed.


## 7. Worked answer and verification table

**Correct illustrative outcome:** Product A total (2+3)×₦40=₦200; B=₦100; overall ₦300. EXPLAIN estimates can differ from actual execution.

| Evidence item | Expected | Actual / status |
| --- | --- | --- |
| Source rights | Invented, permission-cleared sample | PASS / FAIL / NOT RUN |
| Data shape | Correct columns/types and count | PASS / FAIL / SIMULATED |
| Calculations / queries | Same as hand-checked result | PASS / FAIL / NOT RUN |
| Invalid case | Rejected or safely explained | PASS / FAIL / NOT RUN |
| Tool run | Output observed in named software | PASS / FAIL / NOT RUN |
| Handover | Reopenable source and limitations | PASS / FAIL / SIMULATED |

An illustration may present a worked result, but real acceptance requires the actual environment and output. Never create a fictitious screenshot or success log.

## 8. Independent learner exercise

**Task:** Build independent orders X: 2×₦75 plus 1×₦75, Y: 4×₦20. Query group totals and compare full sum.

**Model answer and grading guide:** X ₦225, Y ₦80, overall ₦305. Invalid negative quantity should fail under CHECK(qty>0).

Submit your source or paper worksheet, actual query/formula/workflow, safe folder or repository path (no identifying information), changed-data answer, error case, diagram text alternative, evidence states and short reflection.

**Challenge extension:** Change a single numeric input so that a previously correct result becomes different. Predict the direction of change first; perform a separate verification rather than copying the teacher's figures.

## 9. Common failure and recovery

| Symptom | Possible reason | Safe correction |
| --- | --- | --- |
| Incorrect totals | Text treated as numbers, duplicated rows, bad formula | Review source types and recompute by hand |
| Tool cannot start | Unsupported system, permissions, quota | Use documented alternative; mark NOT RUN |
| Query/update failed | Type/constraint or transaction state | Preserve source, inspect error and roll back practice change |
| Data or access changed unexpectedly | Wrong permissions, branch or database | Stop, verify owner/scope, restore approved sample |
| Export lost important content | File format doesn't preserve formulas/links | Retain editable original and recheck export |
| Result looks impressive but is unverified | Missing comparison source | Mark hypothetical/UNVERIFIED; retest before claims |

**Additional cautions:** PostgreSQL is often shared with real applications. Use only instructor-owned training schema/database, no role escalation or destructive production statements.

## 10. Five practice questions with answers

1. **What is the main success check?** It matches the explicitly calculated or specified result using approved inputs.
2. **Why label synthetic figures?** To avoid fabricating sales, research or engineering evidence.
3. **What if an external platform is not available?** Complete an accessible conceptual route and record NOT RUN for the product operation.
4. **Why preserve the raw data?** It permits correction, recovery and independent audit.
5. **Can you safely run an unfamiliar query against a real database?** No; use owned local sandbox and explicit authorization.

## 11. Assessment rubric (30 marks)

| Criterion | Points |
| --- | ---: |
| Understands tool, data and terminology | 5 |
| Correct setup, diagram and safe input | 5 |
| Guided procedure accurate | 5 |
| Independent changed-data calculation | 5 |
| Troubleshooting, ethics and rollback | 5 |
| Verifiable evidence and clear writing | 5 |
| **Total** | **30** |

**Mastery standard:** 24/30 without a critical privacy or permission violation. Actual named-software proficiency must be assessed on a functioning authorized environment.

## 12. Accessibility, low connectivity and instructor checks

Provide text descriptions of charts, numbered commands, large readable data tables and a paper dataset with every expected figure. Students with Android-only access can hand-check the arithmetic or design the SQL/workflow in writing, but should not be certified as having run Power BI, Docker or database software. A real beginner pilot and actual version-specific execution test remain prerequisites to a validated teaching release.

## 13. Official documentation and course progression

**Official reference:** https://www.postgresql.org/docs/current/tutorial.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review status:** Authored lesson only. No real financial reporting, production database migration, external Google/Microsoft service activity, CI run, ETL orchestration or Docker build is asserted as executed here.
