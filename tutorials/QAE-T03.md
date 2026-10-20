# QAE-T03: pytest: Run Parameterized Checks and Isolate External Calls

**Module ID:** QAE-T03  
**Track:** Software QA practical tool labs · Level 4  
**Prerequisites:** [QAE04](QAE04.md), [DSC01](DSC01.md)  
**Practical outcome:** Create an inspectable, privacy-safe QA artifact and demonstrate or plan a valid tool operation.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Live tool and novice classroom execution pending.  
**Tool policy:** Only self-owned or explicitly authorized practice accounts and test projects.

## 1. Familiar testing problem

A report that simply says 'it works' cannot be reproduced. The goal here is a small traceable test, whether in a spreadsheet, a local browser runner, Python or a defect tracker.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Write small function]-->B[Define input cases]
 B-->C[pytest assertions]
 C-->D[Use stub for dependency]
 D-->E[Run and inspect failures]
 E-->F[Add regression case]
~~~

**Text alternative:** Begin with a clear requirement, create or operate a small test safely, check actual outcome, record the environment, and report faults without leaking sensitive data.

## 3. New vocabulary

pytest discovers tests named test_*; assert checks equality; parametrization runs one function across multiple examples; fixture creates controlled setup; monkeypatch substitutes behavior; virtual environment isolates dependencies.

## 4. Step-by-step software lab

1. Use authorized Python environment, not a production server. Make disposable folder test_lab and initialize an isolated virtual environment if possible.
2. Create calculator.py with a tiny **fictional** amount calculator:
3. 
~~~python
def line_total(quantity, unit_price):
    if not isinstance(quantity, int) or quantity < 0:
        raise ValueError('quantity must be a nonnegative integer')
    if unit_price < 0:
        raise ValueError('unit price cannot be negative')
    return quantity * unit_price
~~~
4. Create test_calculator.py with cases including a negative-input assertion:
5. 
~~~python
import pytest
from calculator import line_total

@pytest.mark.parametrize('quantity,price,expected', [
    (3, 40, 120), (2, 300, 600), (0, 50, 0)
])
def test_line_total(quantity, price, expected):
    assert line_total(quantity, price) == expected

def test_negative_quantity():
    with pytest.raises(ValueError):
        line_total(-1, 40)
~~~
6. Install pytest in permitted venv with python -m pip install pytest and run python -m pytest -q from project folder. Keep output log with actual tests and version, if run.
7. Expected independent cases are 120, 600, 0 and ValueError for negative quantity. Parameterized test accounts for three separate cases; the second test is one more, so **four** cases are expected.
8. Add test for price -5 raising ValueError; note current function rejects numeric negative price but has not established correct behavior for strings or floating amounts.
9. Explain why money calculations in real systems should use integer smallest units or Decimal and independent payment-provider reconciliation; toy int function is not production ledger code.
10. Demonstrate external calls only conceptually: a fake notification sender collecting an in-memory list must never claim real email dispatch. Integrations need authorized sandbox tests.
11. Use pytest -q failure diff to diagnose actual defect. Never delete a legitimate failing test solely to make a badge green.
12. Record which parts ran, what package versions were installed, expected vs observed and why a passing four-case demo is not proof a complex system is secure.

## 5. Guided exercise with a change

Change quantity from 3 to 4 while price stays ₦40. Expected =160. Update one parameter row and rerun or mark NOT RUN.

## 6. Independent practice

Extend the module with invalid type check, zero quantity, two positive cases and a fake sender to collect one invented message; produce a five-case test plan with honest evidence.

**Submit:** Actual code/spreadsheet/issue reference if created, or explicitly labelled paper simulation; command and output record, test statuses PASS/FAIL/NOT RUN, and privacy/permissions checklist.

## 7. Model answer and expected check

Expected positive outputs 120, 600 and 0; negative qty must raise ValueError. Four tests are discovered from 3 parameter sets + one negative test when pytest actually executes.

## 8. Troubleshooting

pytest not installed -> use venv/approved install; module import fails -> workdir; false green because no tests collected -> inspect count; string input bug -> validate types before claims.

## 9. Five questions and worked answers

Parametrization does what? Repeats cases. 3 parameter rows plus negative? Four. Does pytest prove production financial correctness? No. What is assert? Outcome check. Can test status be copied from example? No.

## 10. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Tool setup and ethical scope | 5 |
| Guided operations or clear simulation | 5 |
| Independent changed-data attempt | 5 |
| Measurable assertions and evidence | 5 |
| Troubleshooting and reproducibility | 5 |
| Data protection and clear explanation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; paper-only submissions do not certify proficiency with Playwright, pytest or GitHub.

## 11. Offline and accessibility route

Use manual expected/output tables with accessible labels and diagrams described in text. Do not require paid accounts; record unavailable command/browser execution as NOT RUN rather than inventing a screenshot.

## 12. Next tutorial and documentation

**Next:** [QAE-T04](QAE-T04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://docs.pytest.org/en/stable/

**Author QA:** Tutorial directions are authored; any application-specific success must be observed by the learner or a supervised tester.

## Author-executed toy example verification (2026-10-20)

The sample function and parametrized tests were recreated in a disposable local directory with **pytest 9.0.2**. Observed: **4 passed** (three parameter rows plus one ValueError assertion). The QAE04 toy tests also ran (3 passed), so both examples yielded seven passing cases in this local run. This is not a live integration, security or novice classroom audit.
