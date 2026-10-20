# DBE-T04: Apache Airflow: Plan a Restartable Local ETL DAG Without Cloud Data

**Module ID:** DBE-T04  
**Track / level:** Database Engineering · Specialist hands-on software practical  
**Audience:** Learners with beginner ICT, files, tables and relevant prerequisites  
**Prerequisites:** [DBE05](DBE05.md), [DBE-T03](DBE-T03.md), [DEV01](DEV01.md)  
**Outcome:** Produce a correct small practice data or tool artifact, verify it independently and recover from a changed-input failure.  
**Estimated duration:** 4–6 hours of guided demonstration, follow-along and independent practical  
**One primary tool:** Apache Airflow standalone development environment where supported; Python scheduled-workflow paper fallback  
**Required access/cost:** Approved device/account where available; paper or fully offline simulated equivalent allowed for conceptual learning.  
**Authored status:** Written tutorial ready for review; independent novice validation and named-tool execution are NOT RUN by the author.  
**Version policy:** Record actual version/date during a real software trial, not invented release numbers.

## 1. Begin with the finished example

A miniature daily learning pipeline validates a four-row synthetic CSV, rejects two invalid/duplicate records and writes a local summary. A failed validation must not mark downstream output successful.

**Expected final output:** DAG tasks must preserve order; input 4 records, 2 accepted, total ₦350 from DBE-T03. Invalid data should make validation fail and prevent a misleading successful summary.

In data engineering, the right-looking chart or a green indicator can conceal bad data. A credible learner checks the exact input, the formula or query, the output and every relevant permission.

## 2. Learning objectives

After completing this practical, you should be able to:
1. Explain the tool's job, the source file and the expected result in your own words.
2. Prepare a permitted, fictional practice dataset or test input.
3. Perform the guided workflow or distinguish a paper simulation from real execution.
4. Use a hand calculation or independent check to verify the result.
5. Correct an invalid case without destroying original input or exposing private information.
6. Complete a changed-data assignment independently.

**Prerequisite recovery:** [DBE05](DBE05.md), [DBE-T03](DBE-T03.md), [DEV01](DEV01.md). Do not skip into database administration or CI execution if file editing, formulas and permission checks are unfamiliar.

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

Create a folder `practice-dbe-t04` on an owned or instructor-approved device. Make a copy of input before changing it. Never use live student grades, payroll, patient records, payment credentials or a production database or repository. For paid, web-only, server or hardware-dependent tools, verify actual eligibility and provide the paper alternative without pretending the tool was operated.

**Specific safeguard:** Airflow development standalone must not be exposed as an open server. Do not deploy or claim an operational schedule without tested version, protected credentials, monitoring and restart checks.

## 6. Guided practical: do one step and check

### Step 1: Define output

Sketch DAG with three named tasks: read_dummy_source → validate_and_clean → summarize_and_store; use arrows and define what each task returns.

**What to check:** Every learner can state the expected result without opening software.

### Step 2: Prepare fictional input

Prepare fully fictional records and expected count/revenue from DBE-T03; avoid personal, payment or provider data.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 3: Inspect tool and permissions

Review official Airflow installation docs for current Python compatibility and available memory. Standalone is for local development, not a public production scheduler.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 4: Create sample

Choose approved disposable local machine/VM and unique airflow home/workspace. Airflow may create a local admin user/password; treat them as secrets and never commit or screenshot.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 5: Run initial operation

Install the version using official constraints/package method supported by actual environment; or use the official documented standalone quickstart if permitted.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 6: Check intermediate values

Create minimal DAG Python file using supported Airflow 3 SDK imports after checking installed version; use explicit no-schedule or manual-trigger mode to prevent runaway tasks.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 7: Try invalid input

Implement read, validate and sum operations using fake in-memory items, with validation raising an error for an invalid row rather than claiming success.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 8: Compare with source

Start local Airflow interface if resources allow, restrict to loopback, and inspect the DAG graph: arrows must be read→validate→sum.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 9: Save safe result

Run one authorized manual execution, inspect logs for task state and count, and record observed results or NOT RUN.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 10: Recover or inspect

Change one input in disposable copy to missing qty, predict validation failure and verify downstream task is not marked successful; record observed state.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 11: Record proof

Stop standalone service, protect local password file, remove practice resources safely and create a retry/idempotency checklist.

**What to check:** Save genuinely observed output or mark named-tool action NOT RUN.



## 7. Worked answer and verification table

**Correct illustrative outcome:** DAG tasks must preserve order; input 4 records, 2 accepted, total ₦350 from DBE-T03. Invalid data should make validation fail and prevent a misleading successful summary.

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

**Task:** Design separate library-books ETL with one duplicate book ID and one blank title, plus read→validate→report tasks. Specify expected acceptance and failed-branch state.

**Model answer and grading guide:** Given four rows with one duplicate and one blank, two valid distinct rows remain if examples are constructed consistently; report must not run on failed validation.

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

**Additional cautions:** Airflow development standalone must not be exposed as an open server. Do not deploy or claim an operational schedule without tested version, protected credentials, monitoring and restart checks.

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

**Official reference:** https://airflow.apache.org/docs/apache-airflow/stable/start.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review status:** Authored lesson only. No real financial reporting, production database migration, external Google/Microsoft service activity, CI run, ETL orchestration or Docker build is asserted as executed here.
