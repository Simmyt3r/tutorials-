# QAE04: Unit and Integration Tests With Isolated Dependencies

**Module ID:** QAE04  
**Track:** Software Quality Assurance and Testing · Level 4  
**Prerequisites:** [QAE03](QAE03.md), [DEV02](DEV02.md)  
**Outcome:** Produce a reproducible test or transparent QA plan against a small authorized application.  
**Time:** 3–5 hours  
**Status:** Authored Markdown; live suite/classroom execution not yet independently validated.  
**Safety:** Synthetic examples and authorized local test resources only. Do not send live payments or expose private users.

## 1. Why this skill matters

Software can look finished while silently losing data. Testing makes behavior observable and separates a developer's intention from a result a learner can independently reproduce.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Define tiny function]-->B[Write known cases]
 B-->C[Run unit tests]
 C-->D[Use fake external dependency]
 D-->E[Verify integration contract]
 E-->F[Record coverage limits]
~~~

**Text alternative:** Begin with a clear user task and expected behavior; create safe inputs; run bounded checks; report true observations; reproduce and correct defects; make a release decision grounded in evidence.

## 3. Beginner definitions

Unit test checks an isolated behavior; integration test checks connected components; mock/fake substitutes a dependency; assertion compares observed to expected; fixture provides repeatable setup; deterministic test gives same result under equivalent conditions.

## 4. Guided practical from zero

1. Create a local Python-only practice project, with fictional prices and no live bank/provider calls. If Python or pytest unavailable, write expected inputs/outputs and mark test execution NOT RUN.
2. Create file office_math.py with the following safe implementation:
3. 
~~~python
def completed_total(rows):
    return sum(r['qty'] * r['unit_price'] for r in rows if r['status'] == 'completed')

def send_receipt(ref, sender):
    return sender({'reference': ref, 'kind': 'practice'})
~~~
4. Create file test_office_math.py containing two unit tests and one fake dependency test:
5. 
~~~python
from office_math import completed_total, send_receipt

def test_completed_total_excludes_cancelled():
    data = [
        {'qty': 3, 'unit_price': 40, 'status': 'completed'},
        {'qty': 2, 'unit_price': 300, 'status': 'completed'},
        {'qty': 1, 'unit_price': 40, 'status': 'cancelled'},
    ]
    assert completed_total(data) == 720

def test_empty_total():
    assert completed_total([]) == 0

def test_sender_is_stubbed():
    calls = []
    def fake_sender(payload):
        calls.append(payload)
        return {'accepted': True}
    assert send_receipt('LAB-01', fake_sender) == {'accepted': True}
    assert calls == [{'reference': 'LAB-01', 'kind': 'practice'}]
~~~
6. Run python -m pytest -q in the project using an authorized virtual environment with pytest installed from trusted source. Record real output, package version and any failure; writing test text does not prove tests ran.
7. Explain 3×40+2×300=720, while a cancelled 1×40 remains excluded. The code is toy arithmetic, not financial settlement logic.
8. Note that the fake sender is a **unit boundary contract check**, not proof an actual email/SMS gateway accepted a message. A real integration test would require an authorized sandbox and different evidence.
9. Add negative inputs such as missing qty or nonnumeric price: decide whether production input validation should reject data and add tests accordingly. Do not simply let malformed records silently become zero.
10. Explain deterministic test input, small unit responsibilities, cleanup of temporary files and why real secrets must not be embedded in fixtures.
11. Provide result log with test names, expected, actual, PASS/FAIL/NOT RUN. State code coverage, if measured, is not a guarantee of correct behavior.

## 5. Guided repeat

Change first completed quantity from 3 to 4; new expected amount 4×40+2×300=760. Update exactly one assertion and explain why cancelled still excluded.

## 6. Independent exercise

Write 4 tests for a fictional fee calculator including completed, cancelled, empty and invalid quantity, plus one fake notification sender and real/unrun evidence.

**Submit:** Case IDs, clear expected/observed values, source/test files if actually produced, environment, status PASS/FAIL/NOT RUN and an accessible defect description.

## 7. Worked answer

Expected test_completed_total=720, empty=0, fake sender called once with synthetic payload. Actual pytest pass status requires running on installed environment.

## 8. Troubleshooting

pytest missing → install in owned venv; wrong module location → check project path; fake counted as live sending → clarify; warning suppressed → investigate; real API used → stop.

## 9. Five questions and model answers

720 calculated how? 120+600. Unit vs integration? Component vs connection. Is fake sender live email? No. Why deterministic? Reproducibility. Does 100% coverage mean zero bugs? No.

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

**Next:** [QAE05](QAE05.md)  
**Tutorial Graph:** [Curriculum](../tutorial%20graph.md)  
**Documentation:** https://docs.pytest.org/en/stable/

**Quality boundary:** Tutorial authorship is not proof that the test was executed or that any live product is defect-free.

## Author-executed toy example verification (2026-10-20)

The two Python snippets shown above were recreated in a disposable local directory and executed with **pytest 9.0.2**. Observed: **3 passed** (exclude cancelled, empty total and fake sender). The fake sender made no external request. This only verifies those three examples in that environment, not actual billing integrity, outside API behavior or classroom proficiency.
