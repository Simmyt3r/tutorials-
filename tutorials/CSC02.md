# CSC02: Algorithms, Inputs, Outputs, Correctness and Test Cases

**Module ID:** CSC02  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC01](CSC01.md), [F02](F02.md) and beginner programming logic  
**Outcome:** Write and compare two algorithms for the same everyday task, define expected behavior before running them and use test cases to argue whether each is correct.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper/pseudocode, optional Python/JavaScript/Scratch.  
**Safety/ethics:** Use synthetic data. Do not confuse passing a few tests with mathematical proof of correctness for all possible inputs.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 28 October 2026

> An algorithm that works for the one example in the slide is technically a demo, not yet a trustworthy algorithm.

## 1. Why this matters

Algorithms turn inputs into outputs through finite steps. Computer science asks not only whether code runs, but whether the procedure gives the required result for valid inputs and handles invalid/boundary cases as intended.

## 2. Learning objectives

1. Define input, output and precondition.
2. Write finite step-by-step algorithms.
3. Trace state through an algorithm.
4. Create normal, boundary and invalid test cases.
5. Compare two algorithms solving the same problem.
6. Explain evidence for correctness and remaining limits.

## 3. Core model

~~~mermaid
flowchart TD
    P[Problem] --> I[Inputs and assumptions]
    I --> M[Method or representation]
    M --> O[Output]
    O --> T[Test against expected behavior]
    T --> R[Revise or explain trade-offs]
~~~

**Text alternative:** Start with the problem, define inputs and assumptions, choose a method or representation, produce an output, test it against expected behavior, then revise or explain the trade-offs.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Algorithm | Finite unambiguous procedure for solving a class of problems. |
| Input | Data supplied to an algorithm. |
| Output | Result produced. |
| Precondition | Condition assumed true before the algorithm starts. |
| Postcondition | Condition expected after correct completion. |
| Test case | Input plus expected behavior/result. |

## 5. Core ideas

### 1. Specify before coding

State valid inputs and expected outputs before choosing implementation details.

### 2. Finite steps

An algorithm needs a stopping condition; repeated work without progress is not a solution.

### 3. Tracing

Write the changing values/state after each important step to locate errors.

### 4. Test design

Use normal, smallest/largest/boundary, duplicate, empty and invalid cases where relevant.

### 5. Correctness

Passing tests increases confidence but does not prove all inputs are correct unless stronger reasoning/proof is supplied.

### 6. Comparison

Two algorithms can produce the same correct result while differing in clarity, memory, speed or assumptions.

## 6. Guided activity: compare two ways to find the largest number

1. Define input as a non-empty list of numbers and output as the largest value.
2. Algorithm A: start with the first value and scan once, updating best when a larger value appears.
3. Algorithm B: sort a copy in ascending order, then select the last value.
4. Trace both on [4, 9, 2, 9, 1].
5. Write tests for one item, all equal, negative values and invalid empty input.
6. Check each output against expected values.
7. Compare number of repeated operations conceptually.
8. State which algorithm you prefer and why.

### Exact algorithm contract, traces and runnable comparison

For this exercise narrow “numbers” to a **nonempty Python list of integers**; booleans, floats, strings and nested lists are invalid. Empty input raises ValueError; wrong container or element type raises TypeError. Neither algorithm changes the caller's list. Algorithm B specifically sorts a copy; it is not an unspecified repeated comparison routine.

| Processed item | A's current best |
| --- | ---: |
| initial 4 | 4 |
| 9 | 9 |
| 2 | 9 |
| 9 | 9 |
| 1 | 9 |

B's sorted copy is `[1,2,4,9,9]`; its final item is 9. A's invariant: after each processed prefix, best equals the largest value in that prefix. Initialization covers the first item; comparing the next preserves the invariant; the finite list shrinks the unprocessed suffix until all items are covered. This is a correctness argument under the contract, stronger than simply reporting test success.

Save as `largest.py`:

```python
def validate(values):
    if type(values) is not list or any(type(x) is not int for x in values):
        raise TypeError('expected a list of integers')
    if not values:
        raise ValueError('list must not be empty')

def largest_scan(values):
    validate(values)
    best = values[0]
    for index in range(1, len(values)):
        if values[index] > best:
            best = values[index]
    return best

def largest_sorted(values):
    validate(values)
    return sorted(values)[-1]
```

Save as `test_largest.py`, then run `python -m unittest -v` from the same folder:

```python
import unittest
from largest import largest_scan, largest_sorted

class LargestTests(unittest.TestCase):
    def test_valid_inputs_and_preservation(self):
        cases = [([4,9,2,9,1],9), ([7],7), ([3,3],3),
                 ([-8,-2,-5],-2), ([0,-1],0), ([2,1],2)]
        for function in (largest_scan, largest_sorted):
            for values, expected in cases:
                with self.subTest(function=function.__name__, values=values):
                    before = values.copy()
                    self.assertEqual(function(values), expected)
                    self.assertEqual(values, before)

    def test_empty(self):
        for function in (largest_scan, largest_sorted):
            with self.subTest(function=function.__name__), self.assertRaises(ValueError):
                function([])

    def test_invalid_types(self):
        for function in (largest_scan, largest_sorted):
            for values in (None, (1,2), [True], [1.5], ['2'], [[2]]):
                with self.subTest(function=function.__name__, values=values), self.assertRaises(TypeError):
                    function(values)

if __name__ == '__main__':
    unittest.main()
```

Expected: **three test methods**, containing multiple subcases, pass. Temporarily change the sample's expected 9 to 8 and confirm failure; restore the original expected value afterward. A common broken algorithm initializes best=0: the all-negative case exposes it. A does n−1 maximum comparisons plus input validation; B adds sorting work and a copied list. A's index loop avoids a slice allocation, but exact runtime depends on implementation/input. These tests are evidence, not a universal proof.

### Expected evidence

The learner defines the empty-list policy explicitly, gets 9 for the sample and compares algorithms using evidence rather than familiarity.

## 7. Repeat with different data or structure

Compare two algorithms for checking whether a name appears in a list.

## 8. Independent task: everyday algorithm comparison

Design two algorithms for one task such as finding the cheapest item, checking duplicates or counting passed scores. Test both with at least six cases.

### Deliverables
- Problem specification.
- Two algorithms/pseudocode.
- Trace table.
- Six test cases with expected results.
- Observed results.
- Correctness/limitations note.
- Comparison.

## 9. Debugging / verification flow

~~~mermaid
flowchart TD
    Start[Run or trace] --> Match{Matches expected result?}
    Match -->|Yes| Edge[Test boundary and different cases]
    Match -->|No| Locate[Locate the first wrong state or assumption]
    Locate --> Fix[Change one justified thing]
    Fix --> Retry[Retry]
    Retry --> Match
    Edge --> Record[Record correctness and limits]
~~~

**Text alternative:** Run or trace the work. If the result differs from the expected result, find the first wrong state or assumption, change one justified thing and retry. When it works, test boundaries and different cases before recording the result.

## 10. Model answer / checking guidance

A strong submission writes expected results before execution and includes at least one case designed to break an incorrect implementation.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Coding before defining valid input | Specify first. |
| Only happy-path test | Add boundaries/invalid cases. |
| Algorithm never stops | Define progress and termination. |
| Actual result used as expected result | Write expectation first. |
| One passing example called proof | State limits. |

## 12. Accessibility and low-resource alternatives

Algorithms can be represented through numbered steps, flowcharts, cards or pseudocode. Typing speed is irrelevant.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Specification | 5 |
| Algorithm A | 5 |
| Algorithm B | 5 |
| Trace/tests | 5 |
| Correctness reasoning | 5 |
| Comparison | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if expected outputs are retroactively changed to match incorrect results or the learner cannot explain why the algorithm terminates on valid input.

## 14. Quick review
1. What is an algorithm?
2. Input versus output?
3. What is a precondition?
4. Why write expected results first?
5. Does six passing tests prove all cases?
6. Why compare two correct algorithms?

### Review answer key

An algorithm is a finite unambiguous procedure. Inputs are supplied values; outputs are produced results. A precondition defines assumed valid starting conditions. Expected results written first provide an independent target. Six passing tests do not prove every possible case. Compare correct algorithms for clarity, work, memory and assumptions.

## 15. Next step

**Previous / related:** [CSC01: Information Representation](CSC01.md)  
**Next:** [CSC03: Lists, Stacks, Queues, Maps, Graphs and Data Representations](CSC03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, checking guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.


**Scoped verification (28 October 2026):** Executed UTF-8/binary/image checks; the three largest-value test methods, deliberate failure and both algorithms against all 3,905 lists of lengths 1–5 with integer values −2 through 2; queue/stack/map checks; and operation-count/timing code on CPython 3.12.14. Checked Python syntax and Markdown fences. Bounded enumeration is not proof for every input, and local timing is not a universal performance claim. Independent learner use and alternate runtimes/platforms remain unvalidated.
