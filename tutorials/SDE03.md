# SDE03: Organize Data, Files, Modules and Dependencies

**Module ID:** SDE03  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE02](SDE02.md)  
**Practical outcome:** Read a synthetic CSV, validate fields and store a clean summary without destroying raw records.  
**Estimated time:** 5–7 hours  
**Primary tool:** Python 3 standard library and text editor  
**Cost / account / platform:** Free offline Python 3; no third-party package required for the core exercise  
**Content status:** Authored manuscript with scoped local checks described below; independent learner validation pending.  
**Verification scope:** See the targeted verification record; record learner/device execution separately.  

## 1. Start with a familiar problem

Data organization is a software-engineering decision. A list preserves order, a dictionary maps names to values, and a module separates responsibilities. File I/O must protect existing work.

**See the end product first:** Read a synthetic CSV, validate fields and store a clean summary without destroying raw records. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to:

1. Read an exact CSV schema and validate every row before producing output.
2. Reject missing fields, duplicates and invalid counts with useful errors.
3. Keep raw input unchanged and avoid silently overwriting a previous report.
4. Explain module boundaries and file paths independently of working directory.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE02](SDE02.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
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

def total_copies(source):
    seen, total = set(), 0
    with Path(source).open(newline='', encoding='utf-8') as fh:
        rows = csv.DictReader(fh)
        if rows.fieldnames != ['order_id', 'copies']:
            raise ValueError("expected header order_id,copies")
        for row in rows:
            line = rows.line_num
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"line {line}: expected exactly two fields")
            oid, raw = row['order_id'].strip(), row['copies'].strip()
            if not oid or len(oid) > 40 or oid in seen:
                raise ValueError(f"line {line}: invalid or duplicate ID")
            if not raw or not raw.isascii() or not raw.isdigit():
                raise ValueError(f"line {line}: use nonnegative ASCII integer copies")
            seen.add(oid)
            total += int(raw)
    return total

def write_summary(source, destination):
    source, destination = Path(source), Path(destination)
    if source.resolve() == destination.resolve():
        raise ValueError("output must not be the input file")
    total = total_copies(source)  # validate the entire file first
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open('x', encoding='utf-8') as fh:
        fh.write(f"Total copies: {total}\n")
    return total

if __name__ == '__main__':
    base = Path(__file__).resolve().parent
    print(write_summary(base / 'data' / 'orders.csv',
                        base / 'output' / 'summary.txt'))
~~~

Run code only in a local, personally owned or explicitly approved practice environment. Expected outputs are predictions. See the scoped verification record for author checks; record your own execution separately.


## 7. Worked result and checks

Create data/orders.csv with exactly:

~~~csv
order_id,copies
A01,2
A02,3
A03,0
~~~

Save the Python fragment as main.py. From the project folder run python main.py (or your configured Python command). Expected printed total: **5**; a new output/summary.txt contains “Total copies: 5”. The raw file is unchanged.

**Failure contract:** Header/order must match exactly; missing/extra fields, duplicate/blank IDs, negative/fractional/Unicode-digit counts are rejected with ValueError. Leading/trailing field spaces are trimmed for validation, while raw content is retained. An empty data section with a correct header totals 0; an absent/wrong header is invalid.

The output is opened in exclusive creation mode: running again with an existing summary raises FileExistsError rather than silently replace it. Choose a new report filename for another run. If validation fails, an older report is still an older report, not evidence for this attempt. A later filesystem write failure can leave an incomplete newly created report; treat that run as failed. This small example is not an atomic crash-safe export pipeline.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Use a fictional stock CSV with the same order_id,copies headers and rows P01,4; P02,1; P03,2. Expected clean total: 7. In a separate test copy inject a duplicate P02: reject the whole file before creating a new summary. Do not silently skip the duplicate and present a partial unique-row total as a successful run.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Valid total 4+1+2=7; duplicate must raise a validation error before final output is trusted.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Working directory mismatch; duplicate ID overwritten; invalid numeric string; output written over raw file; unreviewed package installation.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why inspect the CSV header?** A row's keys depend on it; wrong/missing fields must be rejected explicitly.
2. **Why reject duplicate IDs before final output?** Overwriting or skipping them can silently change the meaning of the total.
3. **Does every isdigit string convert under the intended contract?** No; this exercise deliberately requires nonempty ASCII digits.
4. **Why use exclusive output creation?** To avoid silently replacing a previous report.
5. **What does a failed run imply about an old summary?** It remains a previous artifact, not evidence that the new input was processed.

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

### Targeted verification — 28 October 2026

Python 3.12.14 checked three valid and nine malformed CSV fixtures, unchanged raw input, refusal to replace output, same-path rejection and an actual run from another working directory. Crash-safe atomic export and arbitrary file sizes/formats were not validated.

## 14. References and next step

- **Next learning step:** [SDE04](SDE04.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/library/csv.html

**Publication note:** Verification covers only the recorded examples and environment. It does not establish independent novice success, deployed-service behavior or a real-world security review.
