# SDE-T01: Python Interpreter and Thonny: First Debugging Session

**Module ID:** SDE-T01  
**Track / level:** Software Engineering · Level 4 practical tool lab  
**Prerequisites:** [SDE02](SDE02.md)  
**Practical outcome:** Run and step through a tiny calculator while recording real observed values.  
**Estimated time:** 3–5 hours  
**Primary tool:** Thonny IDE (with Python interpreter)  
**Cost / account / platform:** Free desktop IDE, offline after installation; IDLE fallback if Thonny unavailable  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

An IDE reduces the friction of writing and debugging but the language rules stay the same. Inspect the values flowing through each line.

**See the end product first:** Run and step through a tiny calculator while recording real observed values. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE02](SDE02.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Install/open IDE"]
  B["Create Python file"]
  C["Run known input"]
  D["Step through function"]
  E["Fix deliberate mistake"]
  F["Save evidence"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Install/open IDE; 2. Create Python file; 3. Run known input; 4. Step through function; 5. Fix deliberate mistake; 6. Save evidence. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| IDE | Editor plus run/debug tools | Thonny |
| Variable inspector | Shows current values | copies=3 |
| Breakpoint | Pause point | Before return |
| Traceback | Python error path | Line with exception |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Thonny IDE (with Python interpreter). Free desktop IDE, offline after installation; IDLE fallback if Thonny unavailable. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Run and step through a tiny calculator while recording real observed values.

1. Install Thonny from the official source where permitted, or use an instructor-provided offline installer; record actual installed version.

2. Open new script, save printing_practice.py in your own folder and type the quote function from SDE02.

3. Press Run in Thonny; input calls quote(3,True) and quote(3,False) should show 420 and 120.

4. Set a breakpoint or use Thonny's step-by-step debugging feature before the return statement. Observe values of copies and bound.

5. Temporarily introduce mistake copies * 4 instead of copies * 40; expected incorrect bound quote for 3 becomes 312.

6. Use debugger and test expectation 420 to find the mistake, restore 40 and re-run.

7. Enter -1 and confirm the controlled validation error if the SDE02 version with validation was copied.

8. Explain differences between editing file, executing in the shell and inspecting stale variables from previous runs.

9. Save exact source file and text record of observed output. If the IDE could not run, mark NOT RUN and submit a hand-traced table.

10. Teach back the value of one variable at each step to another beginner.



## 7. Worked result and checks

Correct quote(3,True)=420; deliberate bug 3×4+300=312; correcting multiplier restores 420.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Create fee(days) charging ₦25 per day after day 3; debug days=7 to show output ₦100 and trace the intermediate overdue days value.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

overdue_days=max(7-3,0)=4, fee=4×25=100; incorrect nonzero fee for day 3 indicates boundary bug.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Wrong Python interpreter configured; unsaved file; breakpoint in uncalled function; confusion between shell and script; relying on screenshots without actual output.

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

**Safety boundary:** Only run code you typed or inspected. Use local synthetic inputs.

## 14. References and next step

- **Next in this writing batch:** [SDE-T02](SDE-T02.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://thonny.org/

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
