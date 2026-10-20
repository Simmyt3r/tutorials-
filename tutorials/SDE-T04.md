# SDE-T04: pytest: Write Tests that Detect a Pricing Bug

**Module ID:** SDE-T04  
**Track / level:** Software Engineering · Level 4 practical tool lab  
**Prerequisites:** [SDE04](SDE04.md), [SDE-T03](SDE-T03.md)  
**Practical outcome:** Build a small test suite covering valid, boundary and invalid cases, and interpret an actual test failure.  
**Estimated time:** 4–6 hours  
**Primary tool:** pytest (Python test runner)  
**Cost / account / platform:** Free open-source package; install in a project virtual environment from a verified source  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Good tests state behaviour independently of the implementation. A deliberately introduced defect should make at least one assertion fail.

**See the end product first:** Build a small test suite covering valid, boundary and invalid cases, and interpret an actual test failure. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE04](SDE04.md), [SDE-T03](SDE-T03.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Select behaviour"]
  B["Install test tool safely"]
  C["Write test cases"]
  D["Run and record"]
  E["Introduce safe defect"]
  F["Restore and rerun"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Select behaviour; 2. Install test tool safely; 3. Write test cases; 4. Run and record; 5. Introduce safe defect; 6. Restore and rerun. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Assertion | Expected condition checked | assert quote(...)=420 |
| Fixture | Shared test setup | Synthetic calculator |
| Parametrization | Run one test with many inputs | 0/1/3 copies |
| Failure report | Observed expected-versus-actual difference | 420 != 312 |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: pytest (Python test runner). Free open-source package; install in a project virtual environment from a verified source. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Build a small test suite covering valid, boundary and invalid cases, and interpret an actual test failure.

1. Make a copy of SDE02's printing.py in an isolated folder; do not edit a production application.

2. Within activated .venv, verify pytest installation using python -m pytest --version. If missing, install only after verifying the package source and allowed environment.

3. Create test_printing.py that imports quote and uses pytest.mark.parametrize with valid (0,False,0), (3,False,120), (3,True,420).

4. Add pytest.raises(ValueError) checks for negative and noninteger copies; add a test rejecting boolean copy count.

5. Run python -m pytest -q; record the actual passed/failed count, pytest version, OS and command.

6. Deliberately change multiplier 40 to 4 inside the **practice copy**. Rerun tests; the 3-copy expected-420 case must fail if suite is meaningful.

7. Restore multiplier and rerun. Record before, failure and corrected result; never report PASS before observing output.

8. Explain coverage limits: passing tests do not prove data safety, accessibility, concurrency or production readiness.

9. Run from a clean temporary folder in another location if possible; fix ambiguous imports caused by duplicate files.

10. Submit code, tests, execution log and one paragraph explaining the value of a failing test.


### Executable or inspectable practice fragment

~~~python
import pytest
from printing import quote

@pytest.mark.parametrize('copies,bound,expected', [
    (0, False, 0), (3, False, 120), (3, True, 420)
])
def test_quote(copies, bound, expected):
    assert quote(copies, bound) == expected

def test_invalid():
    with pytest.raises(ValueError):
        quote(-1, False)
~~~

Run code only in a local, personally owned or explicitly approved practice environment. The expected outputs below are reasoned checks; no runtime execution is claimed in this lesson.


## 7. Worked result and checks

Using the validated quote function, 3 parameterized cases plus 1 invalid case are expected to pass. The intentionally broken multiplier should fail two 3-copy cases; observed outcome must be recorded by learner.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Test a separate late-fee function with days 0,3,4,7 and -1; show test that fails when threshold incorrectly becomes 2 days.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Expected fees 0,0,25,100, and ValueError; a threshold defect should be detected by the day-3 boundary test.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: pytest installed into wrong interpreter; naming collision with pytest.py; fixing tests to match a bug; claiming CI means production behavior tested.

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

**Safety boundary:** Do not run unreviewed third-party test suites or test production data without permission.

## 14. References and next step

- **Next in this writing batch:** [SDE-T05](SDE-T05.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.pytest.org/en/stable/

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.
