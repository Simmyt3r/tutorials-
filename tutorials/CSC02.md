# CSC02: Algorithms, Inputs, Outputs, Correctness and Test Cases

**Module ID:** CSC02  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC01](CSC01.md), [F02](F02.md) and beginner programming logic  
**Outcome:** Write and compare two algorithms for the same everyday task, define expected behavior before running them and use test cases to argue whether each is correct.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper/pseudocode, optional Python/JavaScript/Scratch.  
**Safety/ethics:** Use synthetic data. Do not confuse passing a few tests with mathematical proof of correctness for all possible inputs.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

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
flowchart LR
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
3. Algorithm B: repeatedly compare all candidates or sort first, then select the last value.
4. Trace both on [4, 9, 2, 9, 1].
5. Write tests for one item, all equal, negative values and invalid empty input.
6. Check each output against expected values.
7. Compare number of repeated operations conceptually.
8. State which algorithm you prefer and why.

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

## 15. Next step

**Previous / related:** [CSC01: Information Representation](CSC01.md)  
**Next:** [CSC03: Lists, Stacks, Queues, Maps, Graphs and Data Representations](CSC03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, checking guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.