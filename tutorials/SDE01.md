# SDE01: Plan Software with Requirements, Flowcharts and Test Cases

**Module ID:** SDE01  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [E02](E02.md), [F07](F07.md)  
**Practical outcome:** Translate a fictional library-loan rule into clear pseudocode and a traceable test table.  
**Estimated time:** 4–6 hours  
**Primary tool:** Paper, Markdown or diagrams.net  
**Cost / account / platform:** Free offline-first task  
**Content status:** Authored manuscript with scoped local checks described below; independent learner validation pending.  
**Verification scope:** See the targeted verification record; record learner/device execution separately.  

## 1. Start with a familiar problem

A program cannot rescue a poorly described requirement. Decide what correct behaviour means, including invalid input and failures, before writing code.

**See the end product first:** Translate a fictional library-loan rule into clear pseudocode and a traceable test table. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to:

1. Write observable acceptance criteria for valid, unavailable and invalid loan cases.
2. Distinguish an input rule from a storage-success requirement.
3. Trace stock changes without allowing negative quantities.
4. Map independent price-calculator tests to stated rules.

**Prerequisite check:** If a term is unfamiliar, revisit [E02](E02.md), [F07](F07.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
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

### Resolve the zero-copy rule before implementation

For this fictional calculator, copies is a non-negative whole-number integer excluding booleans; bound is exactly True or False. The stated formula charges a flat 300 binding fee even for zero copies when bound=True. That is a chosen exercise rule, not a claim about real print-shop pricing. If the stakeholder instead disallows binding an empty job, change the requirement and its tests together.

| Test ID | Copies | Bound | Expected |
| --- | --- | --- | --- |
| Q01 | 0 | False | 0 |
| Q02 | 0 | True | 300 under this declared rule |
| Q03 | 1 | False | 40 |
| Q04 | 3 | True | 420 |
| Q05 | -1 | False | ValueError |
| Q06 | 1.5 | False | ValueError |
| Q07 | "3" | False | ValueError |
| Q08 | True | False | ValueError |
| Q09 | 3 | "yes" | ValueError |

**Traceable loan requirements:** R1 rejects an empty book identifier; R2 rejects invalid stock; R3 leaves zero stock unchanged and reports unavailable; R4 confirms only after a successful stored decrement. Map a test to each. A pseudocode calculation can satisfy a reasoning check but does not prove R4's storage behavior.

**Complete decision skeleton:** Validate identifier and stock; if invalid return invalid with no update; if zero return unavailable; otherwise attempt one atomic stored decrement; return confirmed only after commit succeeds. A write error returns/raises failure with stock unchanged. Do not put “approved” before the failure branch.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Requirements mention only happy path; pseudocode lacks invalid-input branch; test cases have no expected result; negative stock allowed.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why must zero-copy binding be specified?** The formula and stakeholder rule can differ; tests need one declared behavior.
2. **What should a storage failure return?** A failure/not-confirmed result, without falsely approving the loan.
3. **Why test stock 1 and 0?** They lie on either side of the availability boundary.
4. **Can a passing paper trace prove a database commit?** No; it establishes reasoning, not observed persistence.
5. **What links a test to a requirement?** A stable requirement ID, defined input and observable expected result.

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

### Targeted verification — 28 October 2026

Requirements and price-table arithmetic were checked against the SDE02 implementation. This is not a novice review or evidence that the planned loan workflow itself ran.

## 14. References and next step

- **Next learning step:** [SDE02](SDE02.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.python.org/about/gettingstarted/

**Publication note:** Verification covers only the recorded examples and environment. It does not establish independent novice success, deployed-service behavior or a real-world security review.
