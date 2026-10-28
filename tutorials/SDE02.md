# SDE02: First Python Program: Variables, Functions and Debugging

**Module ID:** SDE02  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE01](SDE01.md), [F07](F07.md)  
**Practical outcome:** Write and debug a correct price calculator using functions and controlled inputs.  
**Estimated time:** 5–7 hours  
**Primary tool:** Python 3 interpreter or a plain text editor  
**Cost / account / platform:** Free Python; desktop preferred; on phone use paper tracing or a trusted classroom interpreter  
**Content status:** Authored manuscript with scoped local checks described below; independent learner validation pending.  
**Verification scope:** See the targeted verification record; record learner/device execution separately.  

## 1. Start with a familiar problem

Programs are precise instructions. When a function returns the wrong total, inspect input types, intermediate values and tests instead of randomly changing lines.

**See the end product first:** Write and debug a correct price calculator using functions and controlled inputs. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to:

1. Implement a function with explicit parameter/type contracts.
2. Reject booleans, fractional counts and invalid argument types.
3. Trace arithmetic and distinguish return values from printed output.
4. Build and test an independent late-fee function.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE01](SDE01.md), [F07](F07.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
  A["Describe a calculation"]
  B["Define parameters"]
  C["Validate input"]
  D["Write function"]
  E["Test outputs"]
  F["Fix observed defects"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Describe a calculation; 2. Define parameters; 3. Validate input; 4. Write function; 5. Test outputs; 6. Fix observed defects. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Variable | Named value | copies=3 |
| Function | Reusable calculation | price(copies,binding) |
| Integer | Whole number | 3 copies |
| Return | Function output | 420 |
| Exception | Error a program can report | ValueError |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Python 3 interpreter or a plain text editor. Free Python; desktop preferred; on phone use paper tracing or a trusted classroom interpreter. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Write and debug a correct price calculator using functions and controlled inputs.

1. Install or open an approved Python 3 environment. Confirm an interpreter launches; the exact release is recorded by the learner, not assumed by this written lesson.

2. Create file printing.py in a safe folder, separate from downloaded code and system directories.

3. Write function quote(copies,bound): it checks that copies is a nonnegative integer (but not bool), bound is boolean, then returns copies*40+(300 if bound else 0).

4. Print quote(3,True), quote(3,False), and quote(0,False). Expected 420,120,0.

5. Change 3 to -2 and inspect ValueError rather than allowing a negative price.

6. Use print statements or debugger breakpoints to observe copies and bound; remove debug prints after checking logic.

7. Add a beginner-friendly command-line wrapper only after the function is correct; when parsing input, catch ValueError and show a clear error rather than a crash.

8. Write four assert statements for valid totals and one test that expects invalid input to raise ValueError.

9. Explain why True must not be accepted as a copy count: in Python bool is an integer subclass. Show the explicit type check.

10. Ask another beginner to run only the documented command and compare their observed output with the expected result.


### Executable or inspectable practice fragment

~~~python
def quote(copies: int, bound: bool) -> int:
    if type(copies) is not int or copies < 0:
        raise ValueError('copies must be a nonnegative integer')
    if type(bound) is not bool:
        raise ValueError('bound must be True or False')
    return copies * 40 + (300 if bound else 0)

if __name__ == '__main__':
    assert quote(3, True) == 420
    assert quote(3, False) == 120
    assert quote(0, False) == 0
    print(quote(3, True))
~~~

Run code only in a local, personally owned or explicitly approved practice environment. Expected outputs are predictions. See the scoped verification record for author checks; record your own execution separately.


## 7. Worked result and checks

Expected printed value 420; zero copies without binding costs 0. Invalid copy count produces a controlled ValueError.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Make a separate library late-fee function where days 0–3 cost ₦0, each additional day costs ₦25 and invalid days are rejected. Supply tests for 0,3,4,7,-1.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

### Complete independent late-fee function

Save in late_fee.py. Input is a non-negative integer count of days; booleans and strings are rejected rather than silently converted.

~~~python
def late_fee(days):
    if type(days) is not int or days < 0:
        raise ValueError("days must be a nonnegative integer")
    return max(0, days - 3) * 25

if __name__ == '__main__':
    for days in (0, 3, 4, 7):
        print(days, late_fee(days))
~~~

**Expected lines:** 0 0; 3 0; 4 25; 7 100. The grace period is subtracted before multiplication.

**Trace for day 4:** days-3=1; max(0,1)=1; fee=25. A mistaken days*25 would charge during the grace period. Test -1, 1.5, True and "4" as invalid.

**Import behavior:** Put demonstration prints/assertions under an if __name__ == '__main__' guard when using printing.py as a module in SDE04. Importing quote should define the function without unexpectedly printing a demo result. A return value can be checked by a test; print only sends text to the console.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Mixing strings with integers; forgetting return; indent errors; accepting bool as a numeric count; testing only one input.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why use type(copies) is int here?** The contract rejects booleans and other numeric types; bool is an int subclass.
2. **Does a type annotation validate inputs automatically?** No; the explicit checks enforce this function's contract.
3. **Return versus print?** Return supplies a value to the caller; print emits console text.
4. **What is late_fee(4)?** 25: only one day exceeds the three-day grace period.
5. **Why guard demonstration calls with __name__?** So importing the function for tests does not execute the demonstration.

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

**Safety boundary:** No external network or user data required; avoid executing unknown downloaded scripts.

### Targeted verification — 28 October 2026

Python 3.12.14 executed ten quote input/contract cases; the independent late-fee cases also passed in the supplied unittest project. Importing printing.py no longer prints its demonstration.

## 14. References and next step

- **Next learning step:** [SDE03](SDE03.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/tutorial/

**Publication note:** Verification covers only the recorded examples and environment. It does not establish independent novice success, deployed-service behavior or a real-world security review.
