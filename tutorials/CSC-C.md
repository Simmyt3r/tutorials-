# CSC-C: Computer Science Capstone — Build and Explain a Small Algorithmically Interesting Program

**Module ID:** CSC-C  
**Field:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** CSC01–CSC07. CSC02–CSC07 remain required before this capstone can be taken.  
**Assessment type:** Small program + correctness tests + performance notes + written explanation  
**Estimated time:** 6–12 hours  
**Outcome:** Implement a small program whose central value is an algorithm/data representation, demonstrate correctness with tests, discuss performance and defend design trade-offs  
**Tools:** Python, JavaScript or another approved beginner language; tests and simple benchmark tools where available  
**Safety:** Use synthetic/public-safe data. No malware, credential collection, unauthorized scraping or destructive system operations.  
**Status:** Complete written capstone specification; CSC02–CSC07 remain required prerequisites and live learner validation is pending  
**Reviewed:** 19 October 2026

> The capstone should contain an idea worth explaining, not merely a user interface wrapped around a list of if-statements.

## 1. Suitable projects

Examples:

- searchable catalog using a map/index;
- route finder on a tiny graph;
- queue/scheduling simulator;
- duplicate detector;
- word-frequency/indexing tool;
- small parser/validator;
- simple compression/encoding experiment;
- comparison of linear versus binary search on sorted data.

## 2. Required problem statement

State:

- input;
- expected output;
- valid/invalid cases;
- constraints;
- why the problem is algorithmically interesting;
- what simpler baseline exists.

## 3. Correctness evidence

Create tests for:

- normal cases;
- empty/minimum input;
- boundary values;
- duplicates where relevant;
- invalid input;
- one adversarial or tricky case.

Expected results must be written before claiming the program is correct.

## 4. Program flow

~~~mermaid
flowchart LR
    Input[Input] --> Validate[Validate]
    Validate --> Represent[Choose data representation]
    Represent --> Algorithm[Run algorithm]
    Algorithm --> Output[Produce output]
    Output --> Test[Compare with expected result]
~~~

**Text alternative:** Validate input, choose an appropriate data representation, run the algorithm, produce output and compare it with expected results.

## 5. Performance evidence

At minimum:

- explain how work changes as input size grows;
- identify the dominant repeated operation;
- measure small/medium/larger inputs where feasible;
- distinguish measured timing from theoretical reasoning;
- state memory/storage trade-offs.

## 6. Design explanation

Explain:

- chosen data structure;
- algorithm steps;
- correctness reasoning;
- alternatives rejected;
- performance trade-offs;
- error handling;
- security/responsible-computing considerations.

## 7. Improvement loop

~~~mermaid
flowchart TD
    Baseline[Simple working version] --> Tests[Correctness tests]
    Tests --> Fail{Any failure?}
    Fail -->|Yes| Fix[Diagnose and fix]
    Fix --> Tests
    Fail -->|No| Measure[Measure performance]
    Measure --> Improve[Improve only with evidence]
    Improve --> Recheck[Re-run correctness and performance]
~~~

**Text alternative:** Build a simple baseline, run correctness tests, fix failures, then measure performance. Improve only when evidence supports it and re-run both correctness and performance checks after changes.

## 8. Required deliverables

- Source code
- README / problem statement
- Data representation diagram
- Algorithm/pseudocode
- Test cases and results
- Performance note
- Error/edge-case handling
- Responsible-computing note
- Before/after evidence for one improvement

## 9. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Problem and inputs/outputs | 10 |
| Data representation | 15 |
| Algorithm correctness | 20 |
| Test quality | 15 |
| Performance reasoning/measurement | 15 |
| Decomposition/abstraction | 10 |
| Explanation and responsible computing | 15 |
| **Total** | **100** |

**Suggested mastery:** 75/100 with all critical conditions passed.

## 10. Critical conditions

Do not pass if:

- expected outputs are changed to match bugs;
- substantial code is copied without attribution/understanding;
- tests cover only the one demo case;
- the program performs unauthorized or harmful actions;
- performance claims are fabricated;
- the learner cannot explain the core algorithm/data representation.

## 11. Completion

**Previous required modules:** [CSC01](CSC01.md) → [CSC02](CSC02.md) → [CSC03](CSC03.md) → [CSC04](CSC04.md) → [CSC05](CSC05.md) → [CSC06](CSC06.md) → [CSC07](CSC07.md)  
**Next:** Advanced software, data, algorithms or systems specialization  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written CSC capstone specification with correctness, data representation, testing, performance and explanation requirements plus a 100-point rubric. Live learner validation remains pending.