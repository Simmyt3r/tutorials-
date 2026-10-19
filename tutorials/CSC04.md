# CSC04: Time and Space Complexity and Performance Intuition

**Module ID:** CSC04  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC03](CSC03.md); MAT01 helpful but not mandatory  
**Outcome:** Measure how a simple search process grows with input size and explain constant, linear and quadratic growth without advanced mathematics.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper counts, spreadsheet or optional timing script.  
**Safety/ethics:** Use local synthetic data and modest input sizes; do not benchmark by overwhelming shared systems.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

> A program being fast on five items proves mainly that five is a small number.

## 1. Why this matters

Performance matters when input grows. Complexity gives a language for how work or memory changes with problem size, while measurement shows how implementation and hardware affect real runtime.

## 2. Learning objectives

1. Define input size.
2. Count dominant operations.
3. Recognize constant, linear and quadratic growth.
4. Compare theoretical growth with measured timing.
5. Explain time/space trade-offs.
6. Avoid overclaiming from tiny benchmarks.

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
| Input size n | Quantity used to describe how large a problem instance is. |
| Time complexity | How required work grows with input size. |
| Space complexity | How memory/storage use grows with input size. |
| Big O | Notation describing an upper growth class, ignoring constant factors for asymptotic reasoning. |
| Linear search | Checks candidates sequentially until found/end. |
| Benchmark | Measured performance experiment under stated conditions. |

## 5. Core ideas

### 1. Count work

For linear search, worst-case checks grow roughly with n.

### 2. Constant growth

Direct indexed/map-like lookup may behave roughly constant in common models, though real implementations have assumptions.

### 3. Quadratic intuition

Comparing every item with every other item can grow roughly n².

### 4. Big O is not seconds

O(n) describes growth, not an exact runtime.

### 5. Space trade-off

Faster lookup can require extra indexing/memory.

### 6. Measure honestly

Record environment, sizes, repetitions and noise; do not turn one timing into a universal law.

## 6. Guided activity: measure linear search growth

1. Create lists of 10, 100 and 1,000 synthetic IDs.
2. Search for an item at the end using a linear scan.
3. Count comparisons for each size.
4. Predict comparisons for 2,000 items.
5. Optionally time repeated runs with a simple script.
6. Create a map/index and compare conceptual lookup work plus extra storage.
7. Write what the measurement supports and what it does not.

### Expected evidence

The learner identifies worst-case linear growth and distinguishes operation count from elapsed time.

## 7. Repeat with different data or structure

Count comparisons in a nested duplicate-check algorithm for 10, 20 and 40 items.

## 8. Independent task: performance growth note

Compare two approaches to the same small task across at least three input sizes and explain time/space behavior.

### Deliverables
- Input-size definition.
- Operation counts.
- Table or chart.
- Complexity labels.
- Measured timing if available.
- Space trade-off.
- Limitations.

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

A strong note may report noisy timings but still uses operation counts to explain growth and avoids claiming Big O predicts exact milliseconds.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| O(n) called n seconds | Growth class, not time unit. |
| Tiny input used for universal conclusion | Test growth. |
| Average and worst case confused | Name case. |
| Memory ignored | Discuss space. |
| Optimization before correctness | Get correct baseline first. |

## 12. Accessibility and low-resource alternatives

Operation counting on paper is sufficient. Charts require table/text alternatives.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Input size | 5 |
| Operation counting | 5 |
| Growth intuition | 5 |
| Measurement | 5 |
| Space trade-off | 5 |
| Limitations | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if fabricated benchmark results are used or the learner cannot distinguish asymptotic growth from exact elapsed time.

## 14. Quick review
1. What is input size?
2. What does O(n) describe?
3. What is quadratic growth?
4. Why can timings be noisy?
5. What is a time/space trade-off?
6. Why start with a correct baseline?

## 15. Next step

**Previous / related:** [CSC03: Data Structures and Representations](CSC03.md)  
**Next:** [CSC05: Decomposition, Recursion, Abstraction and Interfaces](CSC05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, checking guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.