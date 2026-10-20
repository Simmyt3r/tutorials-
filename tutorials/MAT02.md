# MAT02: Vectors, Matrices and How They Organize Quantities

**Module ID:** MAT02  
**Track / level:** Applied Mathematics · Level 4 core  
**Prerequisites:** [MAT01](MAT01.md)  
**Practical outcome:** Add a two-component vector, calculate magnitude, and multiply a small matrix by a price vector.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Squared paper or calculator  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

A shop calculation, data table or AI model becomes easier to reason about when learners can see the numbers, the units and the assumptions before running software.

**Show the finished result first:** v=(3,4) has magnitude 5. Qp gives [380,940] naira for the two invented orders.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [MAT01](MAT01.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Describe vector direction"]
  B["Compute magnitude"]
  C["Set matrix dimensions"]
  D["Multiply row and column"]
  E["Interpret units"]
  F["Check orientation"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Describe vector direction; 2. Compute magnitude; 3. Set matrix dimensions; 4. Multiply row and column; 5. Interpret units; 6. Check orientation. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Vector | Ordered list of numbers | (3,4) |
| Magnitude | Length/size of vector | √(3²+4²)=5 |
| Matrix | Rectangular grid of values | 2×2 table |
| Matrix product | Row-by-column weighted combination | Quantity×unit price |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Squared paper or calculator**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** Always label units, rows and columns. A matrix calculation cannot establish any actual payment or demand.

## 6. Guided lesson: I do, we do, you do

**Expected result:** v=(3,4) has magnitude 5. Qp gives [380,940] naira for the two invented orders.

1. Draw a displacement of 3 metres east and 4 metres north as vector v=(3,4).

2. Calculate |v|=√(3²+4²)=5 metres. Compare with the path distance of walking east then north (7 metres), which is different.

3. Add w=(1,-2) metres componentwise: v+w=(4,2) metres.

4. Explain that vectors may store physical components or features; meaning comes from units and agreed coordinate basis.

5. Set fictional quantities matrix Q with two orders: [[2,1],[1,3]] (columns pages, bindings).

6. Set price column p=[[40],[300]] naira per unit. Dimensions Q 2×2 and p 2×1 allow product 2×1.

7. Multiply Qp: order A cost 2×40+1×300=380; B cost 1×40+3×300=940.

8. Check that switching columns without changing price vector would cause a logically wrong, though calculable, answer.

9. Create diagram arrows from quantity rows and unit costs to total; write the full row-by-column arithmetic.

10. Explain limitations: this is a linear price model, not a real payment or tax statement.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Take Q=[[3,0],[2,2]] and p=[50,200] naira; compute both order totals. Separately calculate magnitude of (5,12).

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

Totals 3×50=₦150 and 2×50+2×200=₦500; magnitude √(25+144)=13.

**Guided-work check:** v=(3,4) has magnitude 5. Qp gives [380,940] naira for the two invented orders.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** Always label units, rows and columns. A matrix calculation cannot establish any actual payment or demand.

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
