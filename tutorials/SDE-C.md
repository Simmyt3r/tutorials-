# SDE-C: Capstone: Build and Document a Tested Fictional Application

**Module ID:** SDE-C  
**Track / level:** Software Engineering · Level 4 capstone  
**Prerequisites:** [SDE01](SDE01.md), [SDE02](SDE02.md), [SDE03](SDE03.md), [SDE04](SDE04.md), [SDE05](SDE05.md), [SDE06](SDE06.md)  
**Practical outcome:** Deliver a reproducible local library-loan tracker with tests, safe inputs and a traceable release checklist.  
**Estimated time:** 10–14 hours  
**Primary tool:** Python 3, Git and standard-library unittest/sqlite3  
**Cost / account / platform:** Free desktop tools; paper design track can earn theory credit, not executed software mastery  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A completed app is not a folder of code. A reviewer must be able to follow installation steps, reproduce valid and invalid cases and see recorded evidence.

**See the end product first:** Deliver a reproducible local library-loan tracker with tests, safe inputs and a traceable release checklist. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE01](SDE01.md), [SDE02](SDE02.md), [SDE03](SDE03.md), [SDE04](SDE04.md), [SDE05](SDE05.md), [SDE06](SDE06.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Specify scope"]
  B["Implement safe core"]
  C["Persist synthetic data"]
  D["Write tests"]
  E["Review and document"]
  F["Reproduce and present"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Specify scope; 2. Implement safe core; 3. Persist synthetic data; 4. Write tests; 5. Review and document; 6. Reproduce and present. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Acceptance suite | Checks mapped to requirements | Cannot loan zero stock |
| Release candidate | Version under review | Local v0.1 |
| Evidence | Observed output or file | unittest report |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Python 3, Git and standard-library unittest/sqlite3. Free desktop tools; paper design track can earn theory credit, not executed software mastery. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Deliver a reproducible local library-loan tracker with tests, safe inputs and a traceable release checklist.

1. Write scope: manage imaginary titles and available quantities locally; out of scope: real borrower identity, money, public internet deployment.

2. Specify acceptance criteria: accept unique fake title ID, reject negative/noninteger quantity, block lending when stock=0, decrement by one only on confirmed local transaction.

3. Plan at least three layers: CLI interaction, validation/service, SQLite storage. Document error states and access assumptions.

4. Create sample dataset B01=2, B02=0, B03=1; all are invented.

5. Implement lend(book_id) with SQL transaction and parameterized selection/update; update available count with an atomic condition or a transaction appropriate to SQLite.

6. Create tests for available B01, unavailable B02, unknown B99, invalid quantity, repeated operation and simulated DB error. At least one test verifies storage after reopening.

7. Add README explaining setup, command to run, expected outputs, limitations and data reset; include no external secrets.

8. Use Git commits documenting planning, minimal implementation, tests and fix. Avoid inventing execution records if Git unavailable.

9. Check accessibility: clear CLI prompts, meaningful errors and a paper equivalent for workflow comprehension.

10. Execute from a clean directory or second environment if available. Record commands, actual outputs, PASS/FAIL/NOT RUN and any observed environment limits.

11. Prepare five-minute demonstration with example, negative case, observed tests, system diagram and decisions for a hypothetical future multi-user version.



## 7. Worked result and checks

With B01=2, first approved lend leaves 1; second leaves 0; third declines and leaves 0. B02=0 always declines. No real loans are issued.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Build an alternative fictional equipment sign-out tracker with 3 items and two roles; submit README, requirements, CLI code, tests, source diagram, risk register and demo evidence.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Minimum acceptable behavior: items never become negative; invalid requests cannot mutate DB; storage errors do not return confirmed success; tests have observed results or NOT RUN.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Only testing normal borrowing; auto-creating borrower identities; claiming deployment; inaccessible source; accidental real records; no rollback.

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

**Safety boundary:** Local synthetic data only. A classroom passing grade does not authorize real financial or identity processing.

## 14. References and next step

- **Next in this writing batch:** [SDE-T01](SDE-T01.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/library/unittest.html

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
