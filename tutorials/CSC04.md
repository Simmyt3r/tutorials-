# CSC04: Time and Space Complexity and Performance Intuition

**Module ID:** CSC04  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC03](CSC03.md); MAT01 helpful but not mandatory  
**Outcome:** Measure how a simple search process grows with input size and explain constant, linear and quadratic growth without advanced mathematics.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper counts, spreadsheet or optional timing script.  
**Safety/ethics:** Use local synthetic data and modest input sizes; do not benchmark by overwhelming shared systems.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 28 October 2026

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

### Exact operation counts and reproducible timing route

Define n as the number of candidate IDs. Count only equality comparisons inside search, excluding input creation, validation and the loop's own control operations. For an end hit or missing target, the linear scan performs n comparisons; for a first-item hit it performs one when n>0. Empty input performs zero. These are different cases of the same algorithm.

| n | End-hit/miss comparisons | First-hit comparisons | Distinct-pair duplicate baseline comparisons |
| --- | ---: | ---: | ---: |
| 10 | 10 | 1 | 45 |
| 20 | 20 | 1 | 190 |
| 40 | 40 | 1 | 780 |
| 100 | 100 | 1 | 4950 |
| 1000 | 1000 | 1 | 499500 |
| 2000 | 2000 | 1 | 1999000 |

The pair baseline compares each unordered pair once on all-distinct input: `(n−1)+(n−2)+…+1 = n(n−1)/2`, hence quadratic growth. n² is a growth description, not the exact count for this loop. A set-based duplicate detector has expected linear work under ordinary hashing assumptions with O(n) additional storage; comparison counts and hash operations are not interchangeable units.

Save as `growth.py` and run `python growth.py`. It prints actual measurements rather than supplied “expected milliseconds.” Use default modest sizes; report environment and retain the operation-count table even when timings are noisy.

```python
import platform
import statistics
import timeit

def scan(values, target):
    checks = 0
    for value in values:
        checks += 1
        if value == target:
            return True, checks
    return False, checks

def pair_checks(values):
    checks = 0
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            checks += 1
            if values[i] == values[j]:
                return True, checks
    return False, checks

print(platform.python_implementation(), platform.python_version())
for n in (10, 100, 1000):
    values = list(range(n))
    index = set(values)  # construction excluded from repeated query timings
    assert scan(values, n - 1) == (True, n)
    assert scan(values, -1) == (False, n)
    assert scan(values, 0) == (True, 1)
    scan_times = timeit.repeat(lambda: scan(values, -1), number=100, repeat=5)
    set_times = timeit.repeat(lambda: -1 in index, number=100, repeat=5)
    print(n, 'miss checks', n, 'median seconds/query:',
          statistics.median(scan_times)/100, statistics.median(set_times)/100)
for n in (10, 20, 40):
    assert pair_checks(list(range(n))) == (False, n*(n-1)//2)
assert scan([], 1) == (False, 0)
print('operation-count checks passed')
```

The scan includes Python counting/tuple-return overhead while set membership uses a built-in implementation, so this is an illustrative repeated-query comparison, not a controlled proof of equal per-operation costs. Both time series exclude list/set construction; if there is only one query, building the set can dominate and must be included in an end-to-end comparison. The set consumes additional storage; this script does not measure bytes or prove all lookups take constant time. Never assert that every measured set lookup must be faster on every machine. Keep count reasoning distinct from timing evidence and rerun correctness after any optimization.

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

### Review answer key

Input size states what n measures. O(n) is a growth upper bound, not n seconds. Quadratic work grows proportionally to n² in the stated case. Timing noise comes from runtime, scheduling, hardware and measurement overhead. Indexes can trade memory/preparation for faster repeated lookup. A faster wrong result is still incorrect.

## 15. Next step

**Previous / related:** [CSC03: Data Structures and Representations](CSC03.md)  
**Next:** [CSC05: Decomposition, Recursion, Abstraction and Interfaces](CSC05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, checking guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.


**Scoped verification (28 October 2026):** Executed UTF-8/binary/image checks; the three largest-value test methods, deliberate failure and both algorithms against all 3,905 lists of lengths 1–5 with integer values −2 through 2; queue/stack/map checks; and operation-count/timing code on CPython 3.12.14. Checked Python syntax and Markdown fences. Bounded enumeration is not proof for every input, and local timing is not a universal performance claim. Independent learner use and alternate runtimes/platforms remain unvalidated.
