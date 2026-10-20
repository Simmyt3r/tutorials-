# SDE03: Organize Data, Files, Modules and Dependencies

**Module ID:** SDE03  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE02](SDE02.md)  
**Practical outcome:** Read a synthetic CSV, validate fields and store a clean summary without destroying raw records.  
**Estimated time:** 5–7 hours  
**Primary tool:** Python 3 standard library and text editor  
**Cost / account / platform:** Free offline Python 3; no third-party package required for the core exercise  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Data organization is a software-engineering decision. A list preserves order, a dictionary maps names to values, and a module separates responsibilities. File I/O must protect existing work.

**See the end product first:** Read a synthetic CSV, validate fields and store a clean summary without destroying raw records. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE02](SDE02.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Inspect file format"]
  B["Choose data structure"]
  C["Parse and validate"]
  D["Compute summary"]
  E["Write separate output"]
  F["Test unexpected rows"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Inspect file format; 2. Choose data structure; 3. Parse and validate; 4. Compute summary; 5. Write separate output; 6. Test unexpected rows. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| List | Ordered collection | [2,4,6] |
| Dictionary | Keys and associated values | {'A01':2} |
| Module | Reusable Python file | report.py |
| CSV | Plain text tabular exchange format | id,copies |
| Dependency | Other code a project relies on | Installed package |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Python 3 standard library and text editor. Free offline Python 3; no third-party package required for the core exercise. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Read a synthetic CSV, validate fields and store a clean summary without destroying raw records.

1. Create project folder with data/orders.csv, main.py, README.md and output/; keep all names simple and no real information.

2. Enter fictional CSV with header order_id,copies and rows A01,2; A02,3; A03,0. Expected total five copies.

3. Explain list of rows versus dictionary keyed by order_id; duplicated IDs must be caught rather than silently overwritten.

4. Use csv.DictReader with newline='' and encoding='utf-8'; for every row check nonblank ID and nonnegative integer copies.

5. Reject duplicate order IDs and empty copied counts with a controlled error message; never assume every source file is clean.

6. Sum counts only after validation and print total. Keep orders.csv unchanged and create output/summary.txt.

7. Explain relative paths and current working directory. Use pathlib.Path(__file__).parent so running from a different folder still finds files.

8. Split the calculation into a small function in another local module only when useful; document input/output contract before extraction.

9. Describe packages vs standard library; pin versions for external dependencies when they are actually needed, and never install an unrelated dependency 'just in case'.

10. Document observed execution, expected totals and an edge case with an extra broken row; remove the broken row only in a new test copy.


### Executable or inspectable practice fragment

~~~python
import csv
from pathlib import Path
base = Path(__file__).parent
seen, total = set(), 0
with (base / 'data' / 'orders.csv').open(newline='', encoding='utf-8') as fh:
    for row in csv.DictReader(fh):
        oid = row['order_id'].strip()
        if not oid or oid in seen or not row['copies'].isdigit():
            raise ValueError('bad or duplicate row')
        seen.add(oid)
        total += int(row['copies'])
(base / 'output').mkdir(exist_ok=True)
(base / 'output' / 'summary.txt').write_text(f'Total copies: {total}\n', encoding='utf-8')
print(total)
~~~

Run code only in a local, personally owned or explicitly approved practice environment. The expected outputs below are reasoned checks; no runtime execution is claimed in this lesson.


## 7. Worked result and checks

A01=2, A02=3, A03=0 => total 5 copies. The original file remains unchanged.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Use a fictional stock CSV P01,4; P02,1; P03,2, detect an injected duplicate P02 and output total for valid unique rows.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Valid total 4+1+2=7; duplicate must raise a validation error before final output is trusted.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Working directory mismatch; duplicate ID overwritten; invalid numeric string; output written over raw file; unreviewed package installation.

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

**Safety boundary:** Use invented identifiers; maintain backups before real file work and avoid executing untrusted package setup scripts.

## 14. References and next step

- **Next in this writing batch:** [SDE04](SDE04.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/library/csv.html

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
