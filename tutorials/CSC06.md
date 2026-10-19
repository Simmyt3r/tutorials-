# CSC06: Operating Systems, Concurrency, Networking and Databases in Context

**Module ID:** CSC06  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [CSC05](CSC05.md), [F05](F05.md) and [F06](F06.md)  
**Outcome:** Trace one web request through application, operating system, network and database components and identify where concurrency can create conflicting state.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper architecture diagram, browser/dev tools optional; no server administration required.  
**Safety/ethics:** Use fictional/local systems. Do not scan or probe networks you do not own or have permission to test.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 19 October 2026

> A web request is a tiny bureaucratic journey through processes, networks and storage, except occasionally the bureaucracy answers in milliseconds.

## 1. Why this matters

Computer science concepts connect in real systems. Applications run as processes managed by operating systems, communicate over networks and coordinate shared data in databases. Multiple simultaneous operations create concurrency problems.

## 2. Learning objectives

1. Explain process, memory and file/system roles conceptually.
2. Trace client/server networking path.
3. Explain database persistence and transactions conceptually.
4. Describe concurrency/race condition.
5. Identify shared-state consistency risks.
6. Draw a real-system request path.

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
| Process | Running instance of a program with resources/state managed by the OS. |
| Thread/task | Unit of execution within/process-managed work, depending on runtime. |
| Concurrency | Multiple tasks making progress during overlapping time. |
| Race condition | Outcome depends incorrectly on timing/interleaving of concurrent operations. |
| Transaction | Database unit of work intended to preserve defined consistency properties. |
| Persistence | State surviving beyond one process/request. |

## 5. Core ideas

### 1. Operating system

Provides process scheduling, memory, files, devices and network interfaces to applications.

### 2. Networking

A browser request traverses DNS/routing/transport/application protocols to reach a server process.

### 3. Database

Persistent shared state is often stored behind a database service rather than only in process memory.

### 4. Concurrency

Two requests can read the same old value and both write conflicting updates.

### 5. Transactions/constraints

Databases provide mechanisms such as transactions, locks/isolation and constraints to preserve intended invariants.

### 6. Failure boundaries

A request can fail in client, DNS/network, server process, dependency or database; diagnosis should identify the layer.

## 6. Guided activity: trace two simultaneous wallet-withdrawal requests

1. Draw browser/app → OS/network → server process → database.
2. Start balance at synthetic ₦10,000.
3. Simulate two requests both reading ₦10,000 before either writes.
4. Each withdraws ₦7,000.
5. Show why naive read-check-write can produce an invalid result.
6. Write the invariant: balance must not go below zero and only one valid withdrawal should commit.
7. Explain transaction/atomic conditional update conceptually.
8. List other failure layers along the request path.

### Expected evidence

The learner explains the race as a timing/shared-state issue and identifies database-level consistency controls rather than relying only on frontend buttons.

## 7. Repeat with different data or structure

Use two users trying to reserve the final seat.

## 8. Independent task: real-request architecture trace

Choose a fictional login, purchase, booking or upload request and trace it through OS, network, server and database, including one concurrency/failure scenario.

### Deliverables
- Architecture diagram.
- Process/storage roles.
- Network path.
- Persistent state.
- Concurrency scenario.
- Invariant/control.
- Failure-layer table.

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

A strong explanation distinguishes process memory from durable storage and recognizes that simultaneous requests can invalidate assumptions made by sequential code.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Frontend disable button treated as concurrency control | Protect shared state server/database side. |
| Database described as just a file | Explain service/transaction behavior conceptually. |
| Network error blamed for every failure | Locate layer. |
| Concurrency means two CPUs only | Overlapping tasks is broader. |
| Process memory assumed persistent across restarts | Use durable storage. |

## 12. Accessibility and low-resource alternatives

Architecture can be shown with tactile cards/text sequence. No command-line networking is required.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| OS/process role | 5 |
| Network path | 5 |
| Database/persistence | 5 |
| Concurrency | 5 |
| Invariant/control | 5 |
| Independent architecture | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner relies only on client-side controls to protect shared-state correctness or cannot distinguish temporary process state from persistent data.

## 14. Quick review
1. What is a process?
2. What is persistence?
3. What is concurrency?
4. What is a race condition?
5. Why use transactions/constraints?
6. Where can a web request fail?

## 15. Next step

**Previous / related:** [CSC05: Decomposition, Recursion, Abstraction and Interfaces](CSC05.md)  
**Next:** [CSC07: Security, Reliability, Testing and Responsible Computing](CSC07.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, checking guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.