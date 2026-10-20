# MAT03: Basic Probability, Conditional Probability and Honest Inference

**Module ID:** MAT03  
**Track / level:** Applied Mathematics · Level 4 core  
**Prerequisites:** [MAT02](MAT02.md), [F03](F03.md)  
**Practical outcome:** Compute simple rates and two different conditional probabilities without confusing their denominators.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Paper contingency table, calculator or spreadsheet  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

A shop calculation, data table or AI model becomes easier to reason about when learners can see the numbers, the units and the assumptions before running software.

**Show the finished result first:** Within trained, 6 of 8 passed (75%). Among those who passed, 6 of 7 were trained (≈85.7%). Both are internally consistent but answer different questions.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [MAT02](MAT02.md), [F03](F03.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Write outcomes and groups"]
  B["Create 2×2 table"]
  C["Choose denominator"]
  D["Calculate conditional rate"]
  E["Compare reverse condition"]
  F["State sample limits"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Write outcomes and groups; 2. Create 2×2 table; 3. Choose denominator; 4. Calculate conditional rate; 5. Compare reverse condition; 6. State sample limits. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Probability | Rate between 0 and 1 | 6/8 |
| Conditional | Probability within specified subset | P(pass|trained) |
| Base rate | How common a condition is overall | 8/12 trained |
| Distribution | Possible values and their probabilities | 0/1 result |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Paper contingency table, calculator or spreadsheet**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** Do not use made-up class proportions to assert individual capabilities or causation.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Within trained, 6 of 8 passed (75%). Among those who passed, 6 of 7 were trained (≈85.7%). Both are internally consistent but answer different questions.

1. Create entirely invented class table: trained pass 6, trained fail 2, untrained pass 1, untrained fail 3.

2. Compute row totals trained 8, untrained 4 and all learners 12; column totals pass 7, fail 5.

3. Find P(pass|trained)=6/8=0.75 or 75%.

4. Find P(trained|pass)=6/7≈0.857 or 85.7%; note it has a different denominator.

5. Compute P(pass)=7/12≈58.3% and P(trained)=8/12≈66.7%.

6. Sketch the four table cells and arrows showing conditioning population before numerator.

7. Explain why P(pass|trained) is not the same as P(trained|pass); this is a common reasoning error.

8. Compare trained and untrained pass rates: 6/8=75% versus 1/4=25%; do not claim training caused outcome because assignment and confounders are unknown.

9. Create denominator check rule: zero denominator means the conditional probability is undefined in the supplied table, not zero.

10. Describe why 12 artificial rows are too few and not real evidence of any instructional intervention.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** For fake cases group A 4 successes 1 failure; group B 2 successes 3 failures, compute P(success|A), P(A|success) and overall success rate.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

P(success|A)=4/5=80%; P(A|success)=4/6≈66.7%; overall success=6/10=60%.

**Guided-work check:** Within trained, 6 of 8 passed (75%). Among those who passed, 6 of 7 were trained (≈85.7%). Both are internally consistent but answer different questions.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** Do not use made-up class proportions to assert individual capabilities or causation.

## 10. Knowledge-check questions with solutions

1. **What is the task's input?** The explicitly labelled numerical values, states or fictional readings.
2. **What makes the output reproducible?** A clear formula/rule, units, original inputs and an explicit expected result.
3. **Why provide a diagram and text description?** So learners can trace the process with different devices and accessibility needs.
4. **What must happen if a sensor or dataset is missing a value?** Flag it, apply a documented missingness rule and never silently claim normal.
5. **What does a successful paper answer prove?** Conceptual competence on this example; no actual physical/device/software test.

## 11. Assessment rubric: 30 marks

| Criterion | Marks |
| --- | ---: |
| Defines outcome and key terms clearly | 5 |
| Uses correct diagram, units and inputs | 5 |
| Completes guided worked example accurately | 5 |
| Solves changed-data independent task | 5 |
| Handles errors, limitations and safety | 5 |
| Records reproducible evidence and explanation | 5 |
| **Total** | **30** |

**Mastery target:** 24/30. Real equipment and any safety-sensitive field use require separate supervised competence review.

## 12. Offline, accessibility and teaching notes

Use readable print, a calculator, labelled boxes, large text, verbal diagrams and repeated 10–20 minute demonstrations. For learners using an Android-only device, let them work on paper or with a basic calculator rather than requiring desktop installation. The teacher should record confusion during an actual novice pilot, not infer success from a lesson's existence.

## 13. What to study next and reference

**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).  
**Reference for deeper, currently verified training:** https://openstax.org/details/books/introductory-statistics-2e

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
