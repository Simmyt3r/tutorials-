# QAE01: User Expectations, Acceptance Criteria and Manual Test Cases

**Module ID:** QAE01  
**Track:** Software Quality Assurance and Testing · Level 4  
**Prerequisites:** [PM02](PM02.md), [F07](F07.md)  
**Outcome:** Produce a reproducible test or transparent QA plan against a small authorized application.  
**Time:** 3–5 hours  
**Status:** Authored Markdown; live suite/classroom execution not yet independently validated.  
**Safety:** Synthetic examples and authorized local test resources only. Do not send live payments or expose private users.

## 1. Why this skill matters

Software can look finished while silently losing data. Testing makes behavior observable and separates a developer's intention from a result a learner can independently reproduce.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[User goal]-->B[Observable requirement]
 B-->C[Given When Then]
 C-->D[Input and expected output]
 D-->E[Execute and record]
 E-->F[Report gap]
~~~

**Text alternative:** Begin with a clear user task and expected behavior; create safe inputs; run bounded checks; report true observations; reproduce and correct defects; make a release decision grounded in evidence.

## 3. Beginner definitions

Acceptance criterion is a rule that must be true for work to be accepted. Test case contains setup, actions and expected result. Test evidence is an actual observation; assertion is the check made; happy path is normal success, negative case is an expected failure.

## 4. Guided practical from zero

1. Use fictional Practice Checklist with three tasks A, B and C; user wants to select A and reopen later. No real student data.
2. Write requirement R1: Given the list has unchecked A, when user selects it, then progress displays 1 of 3. Requirement R2: after successful save and reload, selected state remains.
3. Make test table with ID, requirement, setup, action, expected, observed, result PASS/FAIL/NOT RUN, environment, evidence.
4. Test TC01 normal: open page, check A, observe 1 of 3; TC02 uncheck A, observe 0 of 3; TC03 reopen after saving, observe persisted result.
5. Write negative tests TC04 storage denied, should show not saved; TC05 empty list, should show an action to add sample items; TC06 a task with long text, should remain readable.
6. Distinguish expected versus observed. If no app exists, put NOT RUN under result, never PASS just because expected output was written.
7. Show boundary values: 0 of 3, 3 of 3; progress never 4 of 3. State formula selected/total ×100, e.g. 2/3≈66.7%, but display counts to avoid rounding confusion.
8. Make traceability matrix linking R1 to TC01/TC02 and R2 to TC03. A requirement without any test has a coverage gap, even if app seems usable.
9. Explain difference between reproducible test evidence and a subjective opinion. A screenshot can support a UI state but not always demonstrate a completed persistence/reload sequence.
10. Prepare a defect note for a hypothetical TC03 failure: after reload shows 0 of 3. Provide exact reproduction preconditions and expected vs actual without claiming it happened.

## 5. Guided repeat

A test says Check the app works. Rewrite as Given/When/Then with exact synthetic input and outcome.

## 6. Independent exercise

Write 10 traceable cases for an invented book-request form: required fields, submit, cancel, bad input, double submission and status, with at least three negative cases.

**Submit:** Case IDs, clear expected/observed values, source/test files if actually produced, environment, status PASS/FAIL/NOT RUN and an accessible defect description.

## 7. Worked answer

Selecting one of three results in 1 of 3. A reload test must actually be run before a persistence PASS; writing expected output does not qualify.

## 8. Troubleshooting

Unclear expected outcome → precise number/state; no test data → define; requirements untested → traceability; test cases mislabelled PASS → NOT RUN.

## 9. Five questions and model answers

What is acceptance criterion? Observable success rule. What is test precondition? Starting state. 2/3 percent? ~66.7%. Is expectation an observation? No. Why negative cases? Test failure handling.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Define test concept and scope | 5 |
| Guided work or labelled simulation | 5 |
| Independent different-data case | 5 |
| Precise expected/observed results | 5 |
| Fault reporting and safe recovery | 5 |
| Evidence, ethics and accessibility | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. A proposed test suite earns design marks, not executed-testing marks.

## 11. Offline and accessibility alternative

Use an invented state table and hand-check assertions. Draw focus order and state messages on paper. Record physical device, screen-reader or automated CI operations as NOT RUN when tools are not available.

## 12. Continue learning

**Next:** [QAE02](QAE02.md)  
**Tutorial Graph:** [Curriculum](../tutorial%20graph.md)  
**Documentation:** https://playwright.dev/docs/writing-tests

**Quality boundary:** Tutorial authorship is not proof that the test was executed or that any live product is defect-free.
