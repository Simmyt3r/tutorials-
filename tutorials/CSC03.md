# CSC03: Lists, Stacks, Queues, Maps, Graphs and Data Representations

**Module ID:** CSC03  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC02](CSC02.md)  
**Outcome:** Choose and use a data representation for a small queue/catalog/relationship problem based on the operations the program needs.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper cards or beginner code; optional Python/JavaScript.  
**Safety/ethics:** Use synthetic records only.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

> The correct data structure is mostly a question of what you need to do with the data, not which vocabulary word sounds most computer-science-shaped.

## 1. Why this matters

Programs organize data so common operations are clear and efficient. Lists, stacks, queues, maps and graphs model different kinds of order, lookup and relationship.

## 2. Learning objectives

1. Explain list, stack, queue, map and graph.
2. Choose structures from required operations.
3. Trace insert/remove/lookup behavior.
4. Represent a small graph.
5. Recognize duplicate/key constraints.
6. Implement or simulate one small structure.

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
| List | Ordered collection, often allowing access by position. |
| Stack | Last-in, first-out collection. |
| Queue | First-in, first-out collection. |
| Map/dictionary | Key-to-value association for lookup by key. |
| Graph | Vertices/nodes connected by edges. |
| Invariant | Condition intended to remain true as operations occur. |

## 5. Core ideas

### 1. Operations drive choice

Ask whether the task needs ordering, recent-first removal, arrival order, direct lookup or arbitrary relationships.

### 2. Lists

Useful for sequences, but searching may require checking many elements unless additional indexing exists.

### 3. Stacks

Push/pop support undo histories, expression evaluation and nested processing.

### 4. Queues

Enqueue/dequeue model arrival order for jobs, customers or messages.

### 5. Maps

Keys support direct conceptual lookup; key uniqueness and missing-key behavior must be defined.

### 6. Graphs

Model networks, roads, dependencies and social relationships; edges can be directed/undirected and may carry weights.

## 6. Guided activity: model a digital-café job queue and customer catalog

1. Create five fictional print jobs with IDs.
2. Store jobs in arrival order using a queue.
3. Enqueue two more and dequeue the first two.
4. Create a map from job ID to customer/request summary.
5. Attempt a duplicate job ID and decide the rule.
6. Draw a graph of four services where arrows show dependency, such as scan → edit → print.
7. State the invariant for queue order and unique IDs.

### Expected evidence

The learner preserves FIFO queue behavior, uses job IDs as stable map keys and can distinguish sequence from arbitrary relationship.

## 7. Repeat with different data or structure

Use a browser-back stack plus a route graph.

## 8. Independent task: structure selection exercise

Model a small library, task scheduler or transport network using at least three data structures and explain why each fits its operations.

### Deliverables
- Operation requirements.
- Three chosen structures.
- Sample data.
- Operation trace.
- Graph/diagram.
- Invariants.
- Alternative structure note.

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

A strong answer does not choose a graph merely because data is complex; it uses a graph only when relationships between entities are central.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Stack and queue treated alike | LIFO versus FIFO. |
| Position used as permanent identifier | Use stable ID. |
| Map duplicate key silently ignored | Define behavior. |
| Graph used for simple ordered sequence | Choose simpler structure. |
| Structure named but operations unexplained | Trace them. |

## 12. Accessibility and low-resource alternatives

Use physical cards, tables and tactile node/edge diagrams. Code is optional for conceptual mastery.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Structure concepts | 5 |
| Operation-based choice | 5 |
| Queue/stack trace | 5 |
| Map/key handling | 5 |
| Graph representation | 5 |
| Independent model | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner cannot predict basic push/pop or enqueue/dequeue behavior or cannot justify the chosen representation.

## 14. Quick review
1. What is FIFO?
2. What is LIFO?
3. When is a map useful?
4. What is a graph edge?
5. What is an invariant?
6. Why should operations guide structure choice?

## 15. Next step

**Previous / related:** [CSC02: Algorithms, Inputs, Outputs, Correctness and Test Cases](CSC02.md)  
**Next:** [CSC04: Time and Space Complexity and Performance Intuition](CSC04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, checking guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.