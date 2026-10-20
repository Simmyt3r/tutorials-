# SDE01: Plan Software with Requirements, Flowcharts and Test Cases

**Module ID:** SDE01  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [E02](E02.md), [F07](F07.md)  
**Practical outcome:** Translate a fictional library-loan rule into clear pseudocode and a traceable test table.  
**Estimated time:** 4–6 hours  
**Primary tool:** Paper, Markdown or diagrams.net  
**Cost / account / platform:** Free offline-first task  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A program cannot rescue a poorly described requirement. Decide what correct behaviour means, including invalid input and failures, before writing code.

**See the end product first:** Translate a fictional library-loan rule into clear pseudocode and a traceable test table. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [E02](E02.md), [F07](F07.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Explain user need"]
  B["Write acceptance rule"]
  C["Draw decisions"]
  D["Translate to pseudocode"]
  E["Exercise edge cases"]
  F["Revise requirement"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Explain user need; 2. Write acceptance rule; 3. Draw decisions; 4. Translate to pseudocode; 5. Exercise edge cases; 6. Revise requirement. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Requirement | Observable rule system must meet | Reject negative book counts |
| Pseudocode | Plain-language program steps | IF available THEN issue |
| Flowchart | Visual sequence/decision map | Book available? |
| Acceptance test | Example verifying a requirement | Zero stock returns unavailable |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Paper, Markdown or diagrams.net. Free offline-first task. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Translate a fictional library-loan rule into clear pseudocode and a traceable test table.

1. Write user story: As a librarian using fictional training data, I want to check whether a book is available before confirming a loan.

2. State acceptance rules: book ID must be provided, quantity must be a nonnegative integer, confirmed loan only if quantity > 0, and quantity drops by one after confirmation.

3. Write three examples: quantity=2 -> approve, remaining=1; quantity=0 -> decline; quantity=-1 -> invalid input.

4. Define inputs (book_id, stock), output (status, revised_stock), and what data persist. Clarify that no physical inventory system is connected.

5. Draw a flowchart with decisions: valid quantity? available? Then approved/decreased or unavailable. Never make stock negative.

6. Write pseudocode: READ stock; IF not integer OR stock<0 -> invalid; ELSE IF stock==0 -> unavailable; ELSE -> approve and subtract one.

7. Trace quantity 1, 0, -1, 2. Record branching path and returned value for each, not just the final happy path.

8. Add failure requirement: if storage write fails, do not tell user that loan is confirmed. Explain difference between a simulated result and a committed transaction.

9. Create test table with requirement ID, input, expected status, expected remaining quantity and observed field (NOT RUN until executable implementation).

10. Ask a peer to explain the decision branches using the diagram's text alternative and refine any ambiguous terms.



## 7. Worked result and checks

stock=1 -> approved, remaining=0; stock=0 -> unavailable, remaining=0; stock=-1 -> invalid, no quantity update.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Plan an invented print-order fee calculator with copies at ₦40 each and optional ₦300 binding; reject negative or fractional copy counts. Write seven tests including zero, one, three and invalid string.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Three copies with binding cost 3×₦40+₦300=₦420; without binding ₦120; negative and noninteger counts must be rejected.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Requirements mention only happy path; pseudocode lacks invalid-input branch; test cases have no expected result; negative stock allowed.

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

**Safety boundary:** Practice with synthetic business rules and never infer user authorization from a form field alone.

## 14. References and next step

- **Next in this writing batch:** [SDE02](SDE02.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.python.org/about/gettingstarted/

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
