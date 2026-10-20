# DAN-T01: LibreOffice Calc: Clean Sales Data and Build an Accurate Summary

**Module ID:** DAN-T01  
**Track / level:** Data Analysis and Business Intelligence · Specialist hands-on software practical  
**Audience:** Learners with beginner ICT, files, tables and relevant prerequisites  
**Prerequisites:** [DAN01](DAN01.md), [DAN02](DAN02.md), [BUS-T02](BUS-T02.md)  
**Outcome:** Produce a correct small practice data or tool artifact, verify it independently and recover from a changed-input failure.  
**Estimated duration:** 4–6 hours of guided demonstration, follow-along and independent practical  
**One primary tool:** LibreOffice Calc  
**Required access/cost:** Approved device/account where available; paper or fully offline simulated equivalent allowed for conceptual learning.  
**Authored status:** Written tutorial ready for review; independent novice validation and named-tool execution are NOT RUN by the author.  
**Version policy:** Record actual version/date during a real software trial, not invented release numbers.

## 1. Begin with the finished example

A completely fictional shop records Pen ×3 at ₦100, Paper ×2 at ₦150 and Clips ×4 at ₦50. Expected revenue is ₦800.

**Expected final output:** Pen=3×₦100=₦300, Paper=2×₦150=₦300, Clips=4×₦50=₦200; total=₦800. All data invented for training.

In data engineering, the right-looking chart or a green indicator can conceal bad data. A credible learner checks the exact input, the formula or query, the output and every relevant permission.

## 2. Learning objectives

After completing this practical, you should be able to:
1. Explain the tool's job, the source file and the expected result in your own words.
2. Prepare a permitted, fictional practice dataset or test input.
3. Perform the guided workflow or distinguish a paper simulation from real execution.
4. Use a hand calculation or independent check to verify the result.
5. Correct an invalid case without destroying original input or exposing private information.
6. Complete a changed-data assignment independently.

**Prerequisite recovery:** [DAN01](DAN01.md), [DAN02](DAN02.md), [BUS-T02](BUS-T02.md). Do not skip into database administration or CI execution if file editing, formulas and permission checks are unfamiliar.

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

Create a folder `practice-dan-t01` on an owned or instructor-approved device. Make a copy of input before changing it. Never use live student grades, payroll, patient records, payment credentials or a production database or repository. For paid, web-only, server or hardware-dependent tools, verify actual eligibility and provide the paper alternative without pretending the tool was operated.

**Specific safeguard:** Spreadsheets can silently coerce types and aggregate total rows twice. Work only with mock data; retain source copy and show all formulas.

## 6. Guided practical: do one step and check

### Step 1: Define output

Open new Calc workbook and enter row 1 headers Item, Qty, UnitPrice_NGN, Revenue_NGN, Check into A1:E1.

**What to check:** Every learner can state the expected result without opening software.

### Step 2: Prepare fictional input

Add rows Pen,3,100; Paper,2,150; Clips,4,50. Explain that quantities and prices must be numbers, not text strings with the ₦ symbol.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 3: Inspect tool and permissions

In D2 enter =B2*C2 and fill D3:D4. Expected row revenue 300,300,200; manually multiply to verify.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 4: Create sample

In D5 enter =SUM(D2:D4) with label TOTAL in A5. Expected ₦800.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 5: Run initial operation

Check Qty using Data → Validity or an explicit manual rule Qty must be positive whole number, UnitPrice_NGN nonnegative numeric.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 6: Check intermediate values

Create a separate invalid test copy with 'two' text in Qty on row Paper and observe or predict spreadsheet error/incorrect handling.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 7: Try invalid input

Create basic filter/sort on the original three data rows excluding TOTAL; explain why accidentally including total in source can double-count.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 8: Compare with source

Build bar chart Item vs Revenue_NGN, label axis in naira and provide accessible text sentence 'Pen and Paper 300 each, Clips 200'.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 9: Save safe result

Calculate average sale row revenue as 800/3≈266.67, but note this is a row average not average unit price.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 10: Recover or inspect

Save in .ods, close/reopen and verify formulas remain, then export only if appropriate with a note that CSV cannot preserve all workbook formatting/formulas.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 11: Record proof

Write data dictionary and error report for a blank item, a negative quantity and text entry.

**What to check:** Save genuinely observed output or mark named-tool action NOT RUN.



## 7. Worked answer and verification table

**Correct illustrative outcome:** Pen=3×₦100=₦300, Paper=2×₦150=₦300, Clips=4×₦50=₦200; total=₦800. All data invented for training.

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

**Task:** Use fictitious Book×2 at ₦250, Marker×5 at ₦80 and Card×4 at ₦30. Compute each amount, total and maximum item revenue.

**Model answer and grading guide:** Book ₦500, Marker ₦400, Card ₦120; total ₦1,020; Book highest. A chart must have currency units and a human-readable summary.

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

**Additional cautions:** Spreadsheets can silently coerce types and aggregate total rows twice. Work only with mock data; retain source copy and show all formulas.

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

**Official reference:** https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review status:** Authored lesson only. No real financial reporting, production database migration, external Google/Microsoft service activity, CI run, ETL orchestration or Docker build is asserted as executed here.
