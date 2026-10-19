# CSC05: Decomposition, Recursion, Abstraction and Interfaces

**Module ID:** CSC05  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC04](CSC04.md), [F07](F07.md) and beginner functions  
**Outcome:** Refactor a large task into small functions/interfaces and explain a simple recursive process with a clear base case.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Pseudocode or beginner programming language.  
**Safety/ethics:** Use synthetic examples; recursion exercises should use small inputs to avoid accidental runaway resource use.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

> Abstraction is hiding irrelevant detail behind a useful boundary, not hiding code until nobody knows what it does.

## 1. Why this matters

Large programs become manageable when responsibilities are decomposed and modules communicate through clear interfaces. Recursion is a useful way to understand self-similar problems and base cases, even when an iterative solution is preferable.

## 2. Learning objectives

1. Decompose a task into responsibilities.
2. Design small function interfaces.
3. Distinguish implementation from interface.
4. Explain base and recursive cases.
5. Trace a small recursive call.
6. Compare recursion and iteration.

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
| Decomposition | Breaking a larger problem into smaller responsibilities. |
| Abstraction | Expose essential behavior while hiding internal detail. |
| Interface | Defined way another component calls/uses a component. |
| Parameter | Input supplied to a function. |
| Recursion | Function/problem definition that refers to a smaller instance of itself. |
| Base case | Condition that stops recursive expansion. |

## 5. Core ideas

### 1. Decomposition

Separate input validation, calculation, storage and presentation where responsibilities differ.

### 2. Interfaces

A function name, parameters, return value and error behavior form a contract for callers.

### 3. Abstraction

Callers should rely on documented behavior rather than internal implementation details.

### 4. Recursion

Solve a problem using a smaller version until a base case is reached.

### 5. Trace

Use a call stack/table to see how recursive calls expand and return.

### 6. Trade-offs

Recursion can clarify tree/divide problems, while loops may be simpler or more memory-efficient for linear repetition.

## 6. Guided activity: refactor a monolithic order calculator

1. Start with pseudocode that reads items, validates prices, calculates total/discount and prints receipt in one block.
2. Identify four responsibilities.
3. Create function interfaces for validateItem, subtotal, discount and formatReceipt.
4. Write parameter/return descriptions.
5. Create a recursive countdown(n) with base case n <= 0.
6. Trace countdown(3) calls and returns.
7. Rewrite countdown iteratively.
8. Compare clarity and resource behavior.

### Expected evidence

The learner separates responsibilities and can state exactly why recursion terminates.

## 7. Repeat with different data or structure

Use a folder-tree count or nested-category example.

## 8. Independent task: refactor and recursion exercise

Refactor one 25–40-line pseudocode/program task into at least four functions, then add/trace one small recursive or nested-structure routine.

### Deliverables
- Before structure summary.
- Responsibility map.
- Function interfaces.
- Refactored version.
- Recursive base/step.
- Trace.
- Iteration comparison.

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

A strong abstraction has a stable caller-facing contract and functions that are understandable/testable independently.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Function created for every line | Group meaningful responsibility. |
| Interface depends on hidden global state | Prefer explicit inputs/outputs. |
| Recursion without base case | Add stop condition. |
| Base case exists but input never moves toward it | Ensure progress. |
| Recursion assumed always better | Compare iteration. |

## 12. Accessibility and low-resource alternatives

Use diagrams/call cards instead of code where needed. Assess conceptual boundaries and traces, not syntax memorization.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Decomposition | 5 |
| Interfaces | 5 |
| Abstraction | 5 |
| Base case | 5 |
| Recursive trace | 5 |
| Iteration comparison | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner cannot explain termination/progress in recursion or the refactor creates unclear hidden dependencies.

## 14. Quick review
1. What is decomposition?
2. What is abstraction?
3. What is an interface?
4. What is a base case?
5. Why must recursive input move toward the base case?
6. When might iteration be simpler?

## 15. Next step

**Previous / related:** [CSC04: Complexity and Performance Intuition](CSC04.md)  
**Next:** [CSC06: Operating Systems, Concurrency, Networking and Databases in Context](CSC06.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, checking guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.